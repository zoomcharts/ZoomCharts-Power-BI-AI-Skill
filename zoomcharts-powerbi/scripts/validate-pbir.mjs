#!/usr/bin/env node
/** Complete PBIR validation using exact schemas; never edit a report or run bundle code. */
import fs from 'node:fs';
import path from 'node:path';
import { createHash } from 'node:crypto';
import { createRequire } from 'node:module';
import { spawnSync } from 'node:child_process';
import { pathToFileURL } from 'node:url';

const hash = text => createHash('sha256').update(text).digest('hex');
const readJson = file => JSON.parse(fs.readFileSync(file, 'utf8').replace(/^\uFEFF/, ''));
export function sameSchemaIdentity(requested, declared) {
  // Microsoft publishes this exact-version endpoint with a hyphen URL and a
  // dot in its declared $id. This is a spelling alias, not a version fallback.
  const canonical = url => url.replace(/\/schema-embedded\.json$/, '/schema.embedded.json');
  return requested === declared || canonical(requested) === canonical(declared);
}
export function allowedSchemaUrl(value) {
  try {
    const url = new URL(value);
    return url.protocol === 'https:' && !url.username && !url.password && !url.port && !url.search && !url.hash && (
      url.hostname === 'developer.microsoft.com' && url.pathname.startsWith('/json-schemas/') ||
      url.hostname === 'raw.githubusercontent.com' && url.pathname.startsWith('/microsoft/json-schemas/'));
  } catch { return false; }
}

// Decode only a JavaScript string literal containing JSON, not its surrounding
// webpack module. No eval, VM, import or execution of Desktop bundle code.
export function decodeQuoted(source, start) {
  const quote = source[start];
  if (!['"', "'"].includes(quote)) throw new Error('Expected a quoted JSON.parse argument.');
  let out = '';
  for (let i = start + 1; i < source.length; i++) {
    const ch = source[i];
    if (ch === quote) return { text: out, end: i + 1 };
    if (ch === '\n' || ch === '\r') throw new Error('Unescaped newline in string literal.');
    if (ch !== '\\') { out += ch; continue; }
    const esc = source[++i];
    const simple = { '\\': '\\', "'": "'", '"': '"', '/': '/', n: '\n', r: '\r', t: '\t', b: '\b', f: '\f', v: '\v' };
    if (Object.hasOwn(simple, esc)) { out += simple[esc]; continue; }
    const length = esc === 'u' ? 4 : esc === 'x' ? 2 : 0;
    const digits = source.slice(i + 1, i + 1 + length);
    if (!length || digits.length !== length || !/^[a-f0-9]+$/i.test(digits)) throw new Error('Unsupported bundle string escape.');
    out += String.fromCharCode(parseInt(digits, 16)); i += length;
  }
  throw new Error('Unterminated bundle string.');
}

export function extractSchemas(directory, provenance = {}) {
  const schemas = new Map();
  if (!directory || !fs.existsSync(directory)) return schemas;
  for (const filename of fs.readdirSync(directory).filter(n => /^desktop\.schema\.json\.\d+\.min\.js$/.test(n)).sort()) {
    const file = path.join(directory, filename), bytes = fs.readFileSync(file), source = bytes.toString('utf8');
    const pattern = /JSON\.parse\(/g;
    for (let match; (match = pattern.exec(source));) {
      const decoded = decodeQuoted(source, pattern.lastIndex);
      if (source[decoded.end] !== ')') throw new Error(`Nonliteral schema argument: ${filename}`);
      const schema = JSON.parse(decoded.text);
      if (!schema || typeof schema !== 'object' || !allowedSchemaUrl(schema.$id)) throw new Error(`Invalid schema identity: ${filename}`);
      if (schemas.has(schema.$id) && JSON.stringify(schemas.get(schema.$id).schema) !== JSON.stringify(schema)) throw new Error(`Conflicting schema identity: ${schema.$id}`);
      schemas.set(schema.$id, { schema, source: { kind: 'installed-Microsoft-Desktop', file, sha256: hash(bytes), ...provenance } });
      pattern.lastIndex = decoded.end + 1;
    }
  }
  return schemas;
}

// Static, read-only discovery. Explicit paths enter through an environment value,
// never interpolation into PowerShell source. No app is started or policy changed.
export const desktopDiscoveryCommand = String.raw`
$ErrorActionPreference = 'Stop'
# Redirected Windows PowerShell output defaults to a legacy code page. Preserve
# non-ASCII install/extraction paths in the JSON consumed as UTF-8 by Node.
[Console]::OutputEncoding = [Text.UTF8Encoding]::new($false)
$OutputEncoding = [Console]::OutputEncoding
$sources = @(); $warnings = @(); $candidates = @{}
function Add-Candidate($value) {
  if (-not [string]::IsNullOrWhiteSpace($value)) {
    $value = [Environment]::ExpandEnvironmentVariables($value.Trim().Trim('"'))
    $candidates[$value.ToLowerInvariant()] = $value
  }
}
if ($env:ZC_PBIR_DESKTOP_EXE) {
  Add-Candidate $env:ZC_PBIR_DESKTOP_EXE
} else {
  try {
    foreach ($pkg in @(Get-AppxPackage -Name 'Microsoft.MicrosoftPowerBIDesktop')) {
      if ($pkg.SignatureKind.ToString() -eq 'Store') {
        $sources += @{ kind='Store'; package=$pkg.Name; packageVersion=$pkg.Version.ToString(); signatureKind='Store'; resources=(Join-Path $pkg.InstallLocation 'bin\WebView2Resources\minerva\scripts') }
      } else { $warnings += 'A registered Desktop package is not Store-signed; its schemas were not used.' }
    }
  } catch { $warnings += ('Store discovery unavailable: ' + $_.Exception.Message) }
  foreach ($hive in @('HKCU:','HKLM:')) {
    foreach ($branch in @('SOFTWARE','SOFTWARE\WOW6432Node')) {
      $appPath = "$hive\$branch\Microsoft\Windows\CurrentVersion\App Paths\PBIDesktop.exe"
      if (Test-Path -LiteralPath $appPath) { try { Add-Candidate (Get-Item -LiteralPath $appPath).GetValue('') } catch { $warnings += 'Could not read a Desktop App Paths entry.' } }
      $uninstall = "$hive\$branch\Microsoft\Windows\CurrentVersion\Uninstall"
      foreach ($entry in @(Get-ItemProperty -Path "$uninstall\*" -ErrorAction SilentlyContinue | Where-Object { $_.DisplayName -match 'Power BI Desktop' })) {
        if ($entry.InstallLocation) {
          Add-Candidate (Join-Path $entry.InstallLocation 'bin\PBIDesktop.exe')
          Add-Candidate (Join-Path $entry.InstallLocation 'PBIDesktop.exe')
        }
        if ($entry.DisplayIcon) { Add-Candidate ($entry.DisplayIcon -replace ',\s*\d+$','') }
      }
    }
  }
  foreach ($folder in @($env:ProgramFiles,[Environment]::GetEnvironmentVariable('ProgramFiles(x86)'))) {
    if ($folder) { Add-Candidate (Join-Path $folder 'Microsoft Power BI Desktop\bin\PBIDesktop.exe') }
  }
  foreach ($command in @(Get-Command PBIDesktop.exe -ErrorAction SilentlyContinue)) { Add-Candidate $command.Source }
}
foreach ($exe in $candidates.Values) {
  if (-not (Test-Path -LiteralPath $exe -PathType Leaf)) {
    if ($env:ZC_PBIR_DESKTOP_EXE) { $warnings += 'The explicitly selected Desktop executable does not exist.' }
    continue
  }
  try {
    $info = [Diagnostics.FileVersionInfo]::GetVersionInfo($exe)
    # PowerShell 7 may be the caller. Use this Windows PowerShell process's own
    # security module rather than an incompatible inherited PSModulePath entry.
    Import-Module (Join-Path $PSHOME 'Modules\Microsoft.PowerShell.Security\Microsoft.PowerShell.Security.psd1') -ErrorAction Stop
    $signature = Get-AuthenticodeSignature -LiteralPath $exe
    if ([IO.Path]::GetFileName($exe) -ine 'PBIDesktop.exe' -or $info.ProductName -notmatch 'Power BI' -or $signature.Status.ToString() -ne 'Valid' -or $signature.SignerCertificate.Subject -notmatch '(CN|O)=Microsoft Corporation(,|$)') {
      $warnings += ('Unverified Desktop executable; schemas not used: ' + $exe)
      continue
    }
    $sources += @{ kind='Microsoft-signed-executable'; executable=$exe; packageVersion=$info.ProductVersion; signatureKind='Authenticode Valid'; signer=$signature.SignerCertificate.Subject; resources=(Join-Path ([IO.Path]::GetDirectoryName($exe)) 'WebView2Resources\minerva\scripts') }
  } catch { $warnings += ('Desktop executable verification failed: ' + $exe + ': ' + $_.Exception.Message) }
}
@{sources=@($sources);warnings=@($warnings)} | ConvertTo-Json -Depth 5 -Compress
`;

const discoveryWarning = message => ({ level: 'warning', code: 'PBIR_DESKTOP_SCHEMA_DISCOVERY', message });
const stable = value => JSON.stringify(value, (key, child) => child && typeof child === 'object' && !Array.isArray(child) ? Object.fromEntries(Object.entries(child).sort(([a],[b]) => a.localeCompare(b))) : child);

export function collectDesktopSchemas({ desktopExe, platform = process.platform, run = spawnSync, extract = extractSchemas } = {}) {
  const result = { schemas: new Map(), sources: [], warnings: [] };
  if (platform !== 'win32') {
    if (desktopExe) result.warnings.push(discoveryWarning('--desktop-exe requires Windows verification; using official schema URLs instead.'));
    return result;
  }
  try {
    const proc = run('powershell.exe', ['-NoProfile', '-NonInteractive', '-Command', desktopDiscoveryCommand], {
      encoding: 'utf8', windowsHide: true, timeout: 30000,
      env: { ...process.env, ZC_PBIR_DESKTOP_EXE: desktopExe ? path.resolve(desktopExe) : '' },
    });
    if (proc.error || proc.status !== 0) throw new Error(proc.error?.message || proc.stderr?.trim() || 'PowerShell discovery failed.');
    const inventory = JSON.parse(proc.stdout.replace(/^\uFEFF/, '').trim());
    if (!Array.isArray(inventory.sources) || !Array.isArray(inventory.warnings)) throw new Error('Invalid Desktop discovery result.');
    result.warnings.push(...inventory.warnings.map(discoveryWarning));
    const conflicts = new Set();
    for (const source of inventory.sources) {
      try {
        if (!source.resources || !fs.existsSync(source.resources)) throw new Error('Desktop schema resources are unavailable.');
        const schemas = extract(source.resources, source);
        if (!schemas.size) throw new Error('No supported embedded schema JSON was found.');
        result.sources.push(source);
        for (const [id, entry] of schemas) {
          if (conflicts.has(id)) continue;
          if (result.schemas.has(id) && stable(result.schemas.get(id).schema) !== stable(entry.schema)) {
            result.schemas.delete(id); conflicts.add(id);
            result.warnings.push(discoveryWarning(`Installed Desktop sources disagree on ${id}; using its official URL. Select one installation with --desktop-exe if needed.`));
          } else if (!result.schemas.has(id)) result.schemas.set(id, entry);
        }
      } catch (error) { result.warnings.push(discoveryWarning(`${source.resources}: ${error.message} Official URL validation remains enabled.`)); }
    }
  } catch (error) { result.warnings.push(discoveryWarning(`${error.message} Official URL validation remains enabled.`)); }
  return result;
}

export function desktopSchemas(options) { return collectDesktopSchemas(options).schemas; }

export function externalRefs(node, base, result = new Set()) {
  if (!node || typeof node !== 'object') return result;
  if (typeof node.$id === 'string') base = new URL(node.$id, base).href;
  if (typeof node.$ref === 'string' && !node.$ref.startsWith('#')) result.add(new URL(node.$ref, base).href.split('#')[0]);
  for (const value of Object.values(node)) if (value && typeof value === 'object') externalRefs(value, base, result);
  return result;
}

export async function fetchOfficial(url, redirects = 5) {
  if (!allowedSchemaUrl(url)) throw new Error(`Unapproved schema source: ${url}`);
  const response = await fetch(url, { redirect: 'manual', signal: AbortSignal.timeout(15000) });
  if ([301,302,303,307,308].includes(response.status)) {
    if (!redirects || !response.headers.get('location')) throw new Error('Schema redirect could not be resolved.');
    return fetchOfficial(new URL(response.headers.get('location'), url).href, redirects - 1);
  }
  if (!response.ok) throw new Error(`Schema HTTP ${response.status}: ${url}`);
  const text = await response.text(), schema = JSON.parse(text);
  if (schema.$id && !sameSchemaIdentity(url, schema.$id)) throw new Error(`Schema identity differs from requested version: ${url}`);
  return { schema, source: { kind: 'official-Microsoft-URL', url, sha256: hash(text) } };
}

export async function schemaTree(root, bundled, fetcher = fetchOfficial) {
  const tree = new Map(), queue = [root];
  while (queue.length) {
    const url = queue.shift();
    if (tree.has(url)) continue;
    if (!allowedSchemaUrl(url)) throw new Error(`Unapproved schema reference: ${url}`);
    const entry = bundled.get(url) ?? await fetcher(url);
    if (!entry?.schema || entry.schema.$id && !sameSchemaIdentity(url, entry.schema.$id)) throw new Error(`Missing or mismatched exact schema: ${url}`);
    tree.set(url, entry);
    for (const ref of externalRefs(entry.schema, url)) if (!tree.has(ref)) queue.push(ref);
  }
  return tree;
}

export function compileSchema(root, tree, Ajv, addFormats) {
  const ajv = new Ajv({ allErrors: true, strict: false }); addFormats(ajv);
  for (const [url, entry] of tree) if (url !== root) ajv.addSchema(entry.schema, url);
  return ajv.compile(tree.get(root).schema);
}

export function cliPackageNear(executable) {
  let folder;
  try { folder = path.dirname(fs.realpathSync(executable)); } catch { return null; }
  while (true) {
    for (const candidate of [folder, path.join(folder, 'node_modules', '@microsoft', 'powerbi-report-authoring-cli')]) {
      try {
        if (readJson(path.join(candidate, 'package.json')).name === '@microsoft/powerbi-report-authoring-cli' && fs.existsSync(path.join(candidate, 'dist', 'index.js'))) return candidate;
      } catch { /* Continue to another installation location; never execute a shim. */ }
    }
    const parent = path.dirname(folder);
    if (parent === folder) return null;
    folder = parent;
  }
}

export function findCliPackage(explicit) {
  if (explicit) return path.resolve(explicit);
  const result = spawnSync(process.platform === 'win32' ? 'where.exe' : 'which',
    [process.platform === 'win32' ? 'powerbi-report-author.cmd' : 'powerbi-report-author'], { encoding: 'utf8', windowsHide: true });
  if (result.status !== 0) throw new Error('Authoring CLI not found. Add it to PATH or pass --cli-package <installed-package-directory>.');
  for (const executable of result.stdout.trim().split(/\r?\n/)) {
    const found = cliPackageNear(executable);
    if (found) return found;
  }
  throw new Error('Could not locate the package behind the CLI shim. Pass --cli-package <installed-package-directory>.');
}

function reportDocuments(location) {
  const candidates = [path.join(location.reportDir, '.platform'), path.join(location.reportDir, 'definition.pbir')];
  if (location.pbipPath) candidates.push(location.pbipPath);
  function visit(dir) {
    for (const item of fs.readdirSync(dir, { withFileTypes: true })) {
      const file = path.join(dir, item.name);
      if (item.isDirectory()) visit(file); else if (item.isFile() && item.name.endsWith('.json')) candidates.push(file);
    }
  }
  visit(location.defDir);
  const result = [];
  for (const file of candidates.filter(fs.existsSync)) {
    const document = readJson(file);
    if (typeof document?.$schema === 'string') result.push({ file, document, url: document.$schema });
  }
  return result;
}

export function warningSummary(structural, resolvedSchemaWarnings, discoveryWarnings) {
  if (!Number.isInteger(structural.warningCount) || structural.warningCount < 0) throw new Error('Invalid upstream CLI warning count; validation cannot establish a complete result.');
  const details = [];
  for (const [code, group] of Object.entries(structural.diagnostics ?? {})) {
    if (group.severity !== 'warning') continue;
    for (const item of group.items ?? []) details.push({ level: 'warning', code, ...item,
      exactSchemaCoverageResolved: code === 'PBIR_SCHEMA_UNREACHABLE' && resolvedSchemaWarnings.some(resolved => resolved.original.message === item.message) });
  }
  return { warnings: Math.max(structural.warningCount, details.length) + discoveryWarnings.length,
    warningDetails: [...details, ...discoveryWarnings] };
}

export async function validateReport(input, cliPackage, options = {}) {
  const pkg = findCliPackage(cliPackage), metadata = readJson(path.join(pkg, 'package.json'));
  if (metadata.name !== '@microsoft/powerbi-report-authoring-cli') throw new Error('Incorrect CLI package identity.');
  const api = await import(pathToFileURL(path.join(pkg, 'dist', 'index.js')).href);
  const require = createRequire(path.join(pkg, 'package.json'));
  const Ajv = require('ajv'), addFormats = require('ajv-formats');
  const location = api.locateReport(input);
  // Run the full official validator, including custom-theme validation. Preserve
  // every original warning. Mark exact-schema coverage as resolved only after
  // every affected document has been checked against that exact schema below.
  const structural = await api.runReportValidation({ ...location, provider: await api.getMetadataProvider(), skipSchema: false });
  if (!Number.isInteger(structural.errorCount) || structural.errorCount < 0) throw new Error('Invalid upstream CLI error count; validation cannot establish a complete result.');
  const discovery = collectDesktopSchemas({ desktopExe: options.desktopExe });
  const bundled = discovery.schemas, cache = new Map(), coverage = [], findings = [];
  let validated = 0, incomplete = 0;
  const documents = reportDocuments(location);
  for (const url of new Set(documents.map(d => d.url))) {
    const group = documents.filter(d => d.url === url);
    try {
      const tree = await schemaTree(url, bundled, async ref => {
        if (!cache.has(ref)) cache.set(ref, await fetchOfficial(ref)); return cache.get(ref);
      });
      const check = compileSchema(url, tree, Ajv, addFormats);
      for (const item of group) {
        validated++;
        if (!check(item.document)) findings.push(...check.errors.map(e => ({ level: 'error', code: 'PBIR_SCHEMA_VALIDATION_ERROR', file: item.file, path: e.instancePath || '/', message: e.message, params: e.params })));
      }
      coverage.push({ schema: url, documents: group.length, sources: [...tree].map(([id, entry]) => ({ id, ...entry.source })) });
    } catch (error) {
      incomplete += group.length;
      findings.push({ level: 'incomplete', code: 'PBIR_EXACT_SCHEMA_INCOMPLETE', schema: url, files: group.map(d => d.file), message: error.message,
        recovery: 'An exact schema and every dependency are required. The current Desktop version may contain only newer schemas. Select a verified matching installation with --desktop-exe if available; otherwise keep this result incomplete until Microsoft publishes the requested version. Never relabel a newer or older schema.' });
    }
  }
  const resolvedSchemaWarnings = [];
  for (const item of structural.diagnostics?.PBIR_SCHEMA_UNREACHABLE?.items ?? []) {
    const match = item.message.match(/^JSON Schema "([^"]+)" could not be fetched; schema validation skipped for: (.+)$/);
    if (!match || !coverage.some(entry => entry.schema === match[1])) continue;
    const affected = match[2].split(', ').map(file => path.resolve(file));
    const checked = new Set(documents.filter(d => d.url === match[1]).map(d => path.resolve(d.file)));
    if (affected.length && affected.every(file => checked.has(file))) resolvedSchemaWarnings.push({ schema: match[1], documents: affected.length, original: item });
  }
  const { warnings, warningDetails } = warningSummary(structural, resolvedSchemaWarnings, discovery.warnings);
  const errors = structural.errorCount + findings.filter(f => f.level === 'error').length;
  return { status: errors ? 'failed' : incomplete ? 'incomplete' : warnings ? 'succeededWithWarnings' : 'succeeded',
    errors, warnings, warningDetails, incompleteChecks: incomplete, reportPath: location.reportDir,
    officialCliVersion: metadata.version, structural, schemaDocuments: documents.length, schemaDocumentsValidated: validated,
    resolvedSchemaWarnings, desktopSources: discovery.sources, schemaCoverage: coverage, findings,
    limitations: 'Read-only schema and official CLI report checks. Model correctness, rendered styling and interactions require their own review. Desktop bundle strings are parsed as data and never executed.' };
}

if (process.argv[1] && pathToFileURL(path.resolve(process.argv[1])).href === import.meta.url) {
  const args = process.argv.slice(2), input = args.shift();
  if (!input || input === '--help') {
    console.log('Usage: node validate-pbir.mjs <report.Report|project.pbip> [--cli-package <installed-package-directory>] [--desktop-exe <PBIDesktop.exe>]');
    process.exitCode = input ? 0 : 2;
  } else {
    try {
      let pkg, desktopExe;
      while (args.length) {
        const flag = args.shift(), value = args.shift();
        if (!value || value.startsWith('--')) throw new Error(`Missing value for ${flag}.`);
        if (flag === '--cli-package' && !pkg) pkg = value;
        else if (flag === '--desktop-exe' && !desktopExe) desktopExe = value;
        else throw new Error(`Unknown or repeated argument: ${flag}.`);
      }
      const result = await validateReport(input, pkg, { desktopExe }); console.log(JSON.stringify(result, null, 2));
      process.exitCode = result.errors ? 1 : result.incompleteChecks ? 2 : 0;
    } catch (error) { console.log(JSON.stringify({ status: 'failed', error: error.message })); process.exitCode = 2; }
  }
}
