#!/usr/bin/env python3
"""Recover exact schema resources from an official Desktop archive; never install it.

Windows, Python 3.10+, Node 20+ and 7-Zip with CAB/MSI support are required.
The output directory must not exist. All inputs come from public Microsoft URLs.
"""
import argparse
import hashlib
import json
import mmap
import os
from pathlib import Path
import re
import shutil
import struct
import subprocess
import sys
import urllib.request
from urllib.parse import urlparse
import xml.etree.ElementTree as ET


def digest(file, algorithm='sha256'):
    h = hashlib.new(algorithm)
    with Path(file).open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def trusted_url(url, host):
    u = urlparse(url)
    if u.scheme != 'https' or u.hostname != host or u.username or u.password or u.port or u.query or u.fragment:
        raise ValueError('Unapproved Microsoft download URL: ' + url)
    return url


class MicrosoftRedirects(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        trusted_url(newurl, urlparse(req.full_url).hostname)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def download(url, destination, host, limit):
    trusted_url(url, host)
    opener = urllib.request.build_opener(MicrosoftRedirects())
    request = urllib.request.Request(url, headers={'User-Agent': 'ZoomCharts-PBIR-schema-recovery'})
    with opener.open(request, timeout=60) as response, Path(destination).open('xb') as output:
        trusted_url(response.url, host)
        count = 0
        for block in iter(lambda: response.read(1024 * 1024), b''):
            count += len(block)
            if count > limit:
                raise ValueError('Download exceeds supported size limit.')
            output.write(block)


def manifest_installer(text, version):
    # Deliberately support only the simple official x64 Burn manifest layout.
    # Reject other layouts rather than guessing YAML or silently choosing a URL.
    def field(source, key):
        matches = re.findall(r'^\s*' + re.escape(key) + r':\s*([^\r\n]+?)\s*$', source, re.M)
        if len(matches) != 1:
            raise ValueError('Unsupported/ambiguous WinGet manifest field: ' + key)
        return matches[0]
    if field(text, 'PackageIdentifier') != 'Microsoft.PowerBI' or field(text, 'PackageVersion') != version:
        raise ValueError('Microsoft manifest package/version mismatch.')
    if field(text, 'InstallerType') != 'burn':
        raise ValueError('Only Microsoft Desktop Burn archives are supported.')
    blocks = re.findall(r'^- Architecture: x64\s*\r?\n(.*?)(?=^- Architecture:|\Z)', text, re.M | re.S)
    if len(blocks) != 1:
        raise ValueError('Expected exactly one x64 installer.')
    url = trusted_url(field(blocks[0], 'InstallerUrl'), 'download.microsoft.com')
    expected = field(blocks[0], 'InstallerSha256')
    if not re.fullmatch(r'[a-fA-F0-9]{64}', expected):
        raise ValueError('Invalid manifest SHA-256.')
    return url, expected.lower()


def cabinet_ranges(file):
    found = []
    with Path(file).open('rb') as stream, mmap.mmap(stream.fileno(), 0, access=mmap.ACCESS_READ) as data:
        pos = data.find(b'MSCF')
        while pos >= 0:
            if pos + 36 <= len(data):
                size = struct.unpack_from('<I', data, pos + 8)[0]
                if data[pos+4:pos+8] == b'\0'*4 and data[pos+24:pos+26] == b'\x03\x01' and size >= 36 and pos+size <= len(data):
                    found.append((pos, size))
            pos = data.find(b'MSCF', pos + 4)
    if len(found) < 2:
        raise ValueError('Unsupported Burn archive: bootstrap and attached cabinets not found.')
    return found


def copy_range(source, destination, offset, size):
    with Path(source).open('rb') as stream, Path(destination).open('xb') as output:
        stream.seek(offset)
        while size:
            block = stream.read(min(size, 1024 * 1024))
            if not block:
                raise ValueError('Truncated cabinet.')
            output.write(block)
            size -= len(block)


def safe_key(value):
    if not re.fullmatch(r'[A-Za-z_][A-Za-z0-9_.]*', value):
        raise ValueError('Unsafe or unsupported MSI cabinet key: ' + value)
    return value


SIGNATURE = r'''
$ErrorActionPreference='Stop'
Import-Module (Join-Path $PSHOME 'Modules\Microsoft.PowerShell.Security\Microsoft.PowerShell.Security.psd1') -ErrorAction Stop
$sig=Get-AuthenticodeSignature -LiteralPath $env:ZC_RECOVERY_FILE
if ($sig.Status.ToString() -ne 'Valid' -or $sig.SignerCertificate.Subject -notmatch '(CN|O)=Microsoft Corporation(,|$)') { throw 'A valid Microsoft Authenticode signature is required.' }
$info=[Diagnostics.FileVersionInfo]::GetVersionInfo($env:ZC_RECOVERY_FILE)
@{status=$sig.Status.ToString();signer=$sig.SignerCertificate.Subject;product=$info.ProductName;version=$info.ProductVersion} | ConvertTo-Json -Compress
'''

MSI_FILES = r'''
$ErrorActionPreference='Stop'
$installer=New-Object -ComObject WindowsInstaller.Installer
$db=$installer.OpenDatabase($env:ZC_RECOVERY_FILE,0)
$view=$db.OpenView('SELECT `File`, `FileName` FROM `File`')
$view.Execute();$rows=@()
while ($row=$view.Fetch()) {
  $name=$row.StringData(2).Split('|')[-1]
  if ($name -eq 'PBIDesktop.exe' -or $name -match '^desktop\.schema\.json\.\d+\.min\.js$') {
    $rows+=@{key=$row.StringData(1);name=$name}
  }
}
$view.Close()
ConvertTo-Json -InputObject @($rows) -Compress
'''

CHECK_SCHEMA = r'''
import {pathToFileURL} from 'node:url';
const {extractSchemas,allowedSchemaUrl}=await import(pathToFileURL(process.env.ZC_RECOVERY_HELPER).href);
const id=process.env.ZC_RECOVERY_SCHEMA;
if(!allowedSchemaUrl(id))throw new Error('Unapproved requested schema ID');
const schemas=extractSchemas(process.env.ZC_RECOVERY_RESOURCES,{kind:'verified-Microsoft-archive',installerSHA256:process.env.ZC_RECOVERY_INSTALLER_SHA256});
if(!schemas.has(id))throw new Error('Requested exact schema is absent from this release: '+id);
console.log(JSON.stringify({exactSchema:id,schemas:schemas.size,source:schemas.get(id).source}));
'''


class Commands:
    def __init__(self, root):
        self.root, self.logs = root, []

    def run(self, label, args, env=None):
        try:
            result = subprocess.run([str(a) for a in args], env={**os.environ, **(env or {})},
                                    capture_output=True, encoding='utf-8', errors='replace', timeout=180,
                                    creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0)
        except subprocess.TimeoutExpired as error:
            def decoded(value):
                return value.decode('utf-8', errors='replace') if isinstance(value, bytes) else value or ''
            self.logs.append({'stage': label, 'command': [str(a) for a in args], 'exitCode': None,
                              'timedOut': True, 'stdout': decoded(error.stdout), 'stderr': decoded(error.stderr)})
            (self.root/'commands.json').write_text(json.dumps(self.logs, indent=2)+'\n', encoding='utf-8')
            raise ValueError(f'{label} timed out; partial tool output is retained in commands.json.') from error
        self.logs.append({'stage': label, 'command': [str(a) for a in args], 'exitCode': result.returncode,
                          'stdout': result.stdout, 'stderr': result.stderr})
        (self.root/'commands.json').write_text(json.dumps(self.logs, indent=2)+'\n', encoding='utf-8')
        # Preserve tool messages. Archive warnings are not accepted as successful extraction.
        if result.returncode or result.stderr.strip() or re.search(r'^\s*(?:WARNINGS:|Warnings:)', result.stdout, re.M):
            raise ValueError(f'{label} returned an error or warning; see commands.json. ' + result.stderr.strip())
        return result.stdout.strip().lstrip('\ufeff')


def recover(args, root):
    if os.name != 'nt':
        raise ValueError('Archive recovery requires Windows signature verification and read-only MSI COM. Online schema validation remains available elsewhere.')
    seven = args.seven_zip or shutil.which('7z') or str(Path(os.environ.get('ProgramFiles', 'C:/Program Files'))/'7-Zip/7z.exe')
    if not Path(seven).is_file():
        raise ValueError('7-Zip with CAB/MSI support is required; pass --seven-zip <7z.exe>.')
    node = shutil.which(args.node)
    if not node:
        raise ValueError('Node.js 20+ is required; add node to PATH or pass --node <node.exe>.')
    powershell = Path(os.environ['SystemRoot'])/'System32/WindowsPowerShell/v1.0/powershell.exe'
    commands = Commands(root)
    node_version = commands.run('Node version', [node, '--version'])
    major = re.match(r'^v(\d+)\.', node_version)
    if not major or int(major.group(1)) < 20:
        raise ValueError('Node.js 20+ is required.')
    def ps(label, script, file):
        return json.loads(commands.run(label, [powershell, '-NoProfile', '-NonInteractive', '-Command', script],
                                       {'ZC_RECOVERY_FILE': str(file)}))
    manifest_url = f'https://raw.githubusercontent.com/microsoft/winget-pkgs/master/manifests/m/Microsoft/PowerBI/{args.version}/Microsoft.PowerBI.installer.yaml'
    manifest = root/'Microsoft.PowerBI.installer.yaml'
    download(manifest_url, manifest, 'raw.githubusercontent.com', 1024*1024)
    url, expected = manifest_installer(manifest.read_text(encoding='utf-8-sig'), args.version)
    installer = root/'PBIDesktopSetup_x64.exe'
    download(url, installer, 'download.microsoft.com', 2*1024**3)
    if digest(installer) != expected:
        raise ValueError('Installer SHA-256 differs from the Microsoft manifest.')
    signature = ps('Installer publisher verification', SIGNATURE, installer)
    ranges = cabinet_ranges(installer)
    bootstrap = root/'bootstrap.cab'
    copy_range(installer, bootstrap, *ranges[0])
    commands.run('Bootstrap cabinet extraction', [seven, 'x', bootstrap, '0', '-o'+str(root/'bootstrap'), '-y', '-bd'])
    xml = ET.parse(root/'bootstrap/0').getroot()
    ns = '{http://schemas.microsoft.com/wix/2008/Burn}'
    containers = [c for c in xml.findall(ns+'Container') if c.get('Id') == 'WixAttachedContainer']
    payloads = [p for p in xml.findall(ns+'Payload') if p.get('Id') == 'ProductMSI' and p.get('Container') == 'WixAttachedContainer']
    if len(containers) != 1 or len(payloads) != 1:
        raise ValueError('Unsupported signed Burn payload manifest.')
    container, payload = containers[0], payloads[0]
    candidates = [r for r in ranges[1:] if r[1] == int(container.get('FileSize', '0'))]
    if len(candidates) != 1:
        raise ValueError('Attached payload cabinet is missing or ambiguous.')
    attached = root/'attached.cab'
    copy_range(installer, attached, *candidates[0])
    if digest(attached, 'sha1').upper() != container.get('Hash'):
        raise ValueError('Attached cabinet differs from the signed bundle manifest.')
    key = safe_key(payload.get('SourcePath', ''))
    commands.run('MSI payload extraction', [seven, 'x', attached, key, '-o'+str(root/'payload'), '-y', '-bd'])
    msi = root/'payload'/key
    if msi.stat().st_size != int(payload.get('FileSize', '0')) or digest(msi, 'sha1').upper() != payload.get('Hash'):
        raise ValueError('MSI differs from the signed bundle manifest.')
    rows = ps('Read-only MSI file table', MSI_FILES, msi)
    names = [r['name'] for r in rows]
    if names.count('PBIDesktop.exe') != 1 or len(names) != len(set(names)) or len(rows) < 2:
        raise ValueError('Missing or ambiguous executable/schema file mapping.')
    keys = [safe_key(r['key']) for r in rows]
    if len(keys) != len(set(keys)):
        raise ValueError('Duplicate MSI cabinet keys.')
    keyfile = root/'extract-keys.txt'
    keyfile.write_text('\n'.join(keys)+'\n', encoding='utf-8')
    commands.run('Schema resource extraction', [seven, 'x', msi, '@'+str(keyfile), '-o'+str(root/'selected'), '-y', '-bd'])
    binary = root/'source/bin'
    resources = binary/'WebView2Resources/minerva/scripts'
    resources.mkdir(parents=True)
    hashes = {}
    for row in rows:
        if row['name'] != 'PBIDesktop.exe' and not re.fullmatch(r'desktop\.schema\.json\.\d+\.min\.js', row['name']):
            raise ValueError('Unsafe schema filename.')
        dest = (binary if row['name'] == 'PBIDesktop.exe' else resources)/row['name']
        shutil.copyfile(root/'selected'/row['key'], dest)
        hashes[dest.relative_to(root).as_posix()] = digest(dest)
    exe = binary/'PBIDesktop.exe'
    exe_signature = ps('Recovered executable verification', SIGNATURE, exe)
    if not re.search(r'Power\s*BI', exe_signature['product'], re.I) or exe_signature['version'].split(' ', 1)[0] != args.version:
        raise ValueError('Recovered executable product/version differs from the requested release.')
    exact = json.loads(commands.run('Exact schema identity', [node, '--input-type=module', '-e', CHECK_SCHEMA],
        {'ZC_RECOVERY_HELPER': str(Path(__file__).with_name('validate-pbir.mjs').resolve()),
         'ZC_RECOVERY_SCHEMA': args.schema, 'ZC_RECOVERY_RESOURCES': str(resources), 'ZC_RECOVERY_INSTALLER_SHA256': expected}))
    return {'status': 'succeeded', 'warnings': [], 'version': args.version, 'requestedSchema': args.schema,
            'manifestUrl': manifest_url, 'manifestSHA256': digest(manifest), 'installerUrl': url,
            'installerSHA256': expected, 'installerSignature': signature, 'executableSignature': exe_signature,
            'attachedCabinetSHA1': digest(attached, 'sha1'), 'msiSHA1': digest(msi, 'sha1'),
            'msiFileMapping': rows, 'sourceHashes': hashes, 'exactSchema': exact, 'desktopExe': str(exe),
            'installerExecuted': False, 'msiActionsInvoked': False, 'DesktopRegistrationRequired': False,
            'nextStep': 'Run validate-pbir.mjs with your report and --desktop-exe set to desktopExe. Preserve its upstream warnings; recovery alone is not report validation.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--version', required=True, help='Exact four-part Microsoft Desktop archive version')
    parser.add_argument('--schema', required=True, help='Exact Microsoft schema URL required by the report')
    parser.add_argument('--output', type=Path, required=True, help='New recovery directory; never an installed skill directory')
    parser.add_argument('--seven-zip', help='7z.exe path; defaults to PATH or the standard installation')
    parser.add_argument('--node', default='node', help='Node executable name or path')
    args = parser.parse_args()
    if not re.fullmatch(r'\d+\.\d+\.\d+\.\d+', args.version):
        parser.error('--version must be a four-part numeric release version')
    try:
        trusted_url(args.schema, 'developer.microsoft.com')
        if not urlparse(args.schema).path.startswith('/json-schemas/'):
            raise ValueError('Expected a Microsoft /json-schemas/ URL.')
    except ValueError as error:
        parser.error(str(error))
    root = args.output.resolve()
    if root.exists():
        parser.error('--output must be a new directory; existing content is never reused or removed')
    root.mkdir(parents=True)
    try:
        result = recover(args, root)
    except Exception as error:
        result = {'status': 'failed', 'error': str(error), 'warnings': [],
                  'recoveryDirectory': str(root), 'nextStep': 'Do not use partial output as schema coverage. Inspect commands.json when present and retry in a new directory after resolving the failure.'}
    (root/'recovery.json').write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(result, indent=2))
    return 0 if result['status'] == 'succeeded' else 2


if __name__ == '__main__':
    sys.exit(main())
