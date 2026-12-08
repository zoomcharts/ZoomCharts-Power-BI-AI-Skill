# Public exact-schema recovery

Use this procedure when a report's exact Microsoft PBIR schema is unavailable at its public URL and absent from current Desktop. Keep the report's `$schema` values unchanged. A newer or older schema cannot stand in for the requested one.

## Prerequisites and public sources

The archive recovery command requires Windows, Python 3.10+, Node.js 20+, Windows PowerShell with its built-in Authenticode and Windows Installer COM support, and [7-Zip](https://www.7-zip.org/download.html) with CAB/MSI support. It discovers `7z.exe` on PATH or in the standard Program Files directory; use `--seven-zip <absolute-path-to-7z.exe>` for another location. Use `--node <absolute-path-to-node.exe>` if Node is not on PATH. It does not install prerequisites. Reserve several GB for a new recovery directory and allow HTTPS access to `raw.githubusercontent.com` and `download.microsoft.com`. Publisher verification can also need access to Windows certificate trust/revocation services.

Report validation additionally requires the public `@microsoft/powerbi-report-authoring-cli` npm package. Use the available authoring workflow's installation instructions, or install it with `npm install --global @microsoft/powerbi-report-authoring-cli` when dependency installation is authorized. If the validator cannot locate the CLI through PATH, pass `--cli-package <installed-package-directory>`; `npm root --global` identifies the global package root. Recovery itself does not require that CLI package.

No Desktop installation or Store registration is required. Non-Windows users can validate schemas available at their official URLs, but this archive recovery command requires Windows verification; it fails explicitly elsewhere.

Choose an exact four-part Desktop release using [Microsoft's previous monthly releases](https://learn.microsoft.com/en-us/power-bi/fundamentals/desktop-latest-update-archive) and the corresponding [Microsoft WinGet manifests](https://github.com/microsoft/winget-pkgs/tree/master/manifests/m/Microsoft/PowerBI). The helper retrieves that version's `Microsoft.PowerBI.installer.yaml` directly from Microsoft's repository, requires the Microsoft.PowerBI identity and exact version, selects its single x64 Burn installer, and downloads only from `download.microsoft.com`. It refuses unsupported/ambiguous manifest or archive layouts. It does not guess which release contains an unpublished schema or silently try different versions.

For `visualContainer/2.14.0/schema.json`, release `2.159.1231.0` contains the exact schema. Its [public manifest](https://raw.githubusercontent.com/microsoft/winget-pkgs/master/manifests/m/Microsoft/PowerBI/2.159.1231.0/Microsoft.PowerBI.installer.yaml) supplies the download and expected SHA-256. This is a schema-source compatibility mapping, not a recommendation to install or downgrade to that Desktop release. For another requested schema, choose the corresponding release; recovery succeeds only when the extracted exact `$id` is present.

## Recover from a fresh public download

Unzip the public skill ZIP. From the directory containing `zoomcharts-reporting-skill`, run the following PowerShell commands. Choose an output directory that does not exist; existing directories are never reused, overwritten or removed.

```powershell
$skillRoot = (Resolve-Path '.\zoomcharts-reporting-skill').Path
$recoveryRoot = Join-Path (Get-Location) 'microsoft-schema-2.159.1231.0'
python "$skillRoot/scripts/recover-desktop-schemas.py" --version 2.159.1231.0 --schema 'https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.14.0/schema.json' --output "$recoveryRoot"
if ($LASTEXITCODE -ne 0) { throw 'Recovery failed; inspect recovery.json and commands.json.' }
$recovery = Get-Content -LiteralPath (Join-Path $recoveryRoot 'recovery.json') -Raw | ConvertFrom-Json
if ($recovery.status -ne 'succeeded') { throw 'Do not use partial recovery output.' }
```

The packaged [recovery helper](../../scripts/recover-desktop-schemas.py) performs every extraction step. It checks the downloaded installer's SHA-256 against the public manifest and requires a valid Microsoft Authenticode signature before extraction. It reads the bootstrap and attached cabinet as separate bounded byte ranges; extracting only the first cabinet would miss the MSI. It verifies both the attached cabinet and embedded MSI against the signed bundle's payload manifest. It opens the MSI file table in read-only mode to translate opaque cabinet keys into original filenames, then extracts only `PBIDesktop.exe` and all `desktop.schema.json.<number>.min.js` resources from that payload.

It preserves the source layout at `source/bin/PBIDesktop.exe` and `source/bin/WebView2Resources/minerva/scripts/`, verifies the recovered executable's signature, Power BI identity and requested version, and checks the exact requested schema ID with the validator's non-executing JSON extractor. No installer, Desktop executable, MSI action or schema bundle code is executed. Only the trusted archive utility, built-in verification tools, Python and Node run.

`recovery.json` records the public URLs, manifest and installer hashes, publisher verification, MSI mapping, resource hashes, exact schema ID and recovered executable path. `commands.json` retains tool output. Any extraction warning, verification error, unsupported layout or missing exact schema causes a nonzero exit and a failed recovery record; resolve it before using the output. Partial output is retained for diagnosis, never counted as coverage. Retry in a new directory after correcting the cause. Downloads remain subject to Microsoft's availability; no private cache or session files are used.

## Validate the actual report and preserve warnings

Replace the example report path with your report's absolute path, then run:

```powershell
$reportPath = 'C:\reports\Example.Report'
node "$skillRoot/scripts/validate-pbir.mjs" "$reportPath" --desktop-exe "$($recovery.desktopExe)"
if ($LASTEXITCODE -ne 0) { throw 'Report validation failed or has incomplete checks; inspect its diagnostics.' }
```

The validator still runs the full upstream CLI and validates every schema-bearing report document against its exact schema and all dependencies. It does not modify the report. A successful recovery is not enough: require zero errors and zero incomplete checks from this report-validation command.

If the upstream CLI still reports `PBIR_SCHEMA_UNREACHABLE`, its original message remains in `warningDetails`, `structural.diagnostics` and the warning count. When all affected documents are covered, the warning receives `exactSchemaCoverageResolved: true`; the result is `succeededWithWarnings`, with exit code zero. The original publication warning is not erased. Unrelated warnings remain visible too. Unavailable schema dependencies or compilation failures remain incomplete with a nonzero exit code; validation errors remain failures.

Keep the recovered source for subsequent checks and pass `--desktop-exe` again. Automatic discovery does not search extracted working directories. Do not mix resources from different releases, relabel schemas, suppress warnings or skip checks to obtain a pass. Do not include recovered Microsoft binaries or schemas in a redistributed skill ZIP; the public skill contains this procedure and helpers, not Microsoft payloads.
