# Install the ZoomCharts Power BI skill

Read [PREREQUISITES.md](PREREQUISITES.md) and the [ZoomCharts Reporting Skill License](LICENSE.md) first. Retain `LICENSE.md` and the copyright notices with every installed or otherwise permitted copy. These steps install guidance and helper files. Microsoft tools, account connections and Power BI Desktop require separate setup.

## Option 1: Ask Codex to install from GitHub

Give Codex this prompt to install from the public GitHub repository:

```text
Use $skill-installer to install the skill named zoomcharts-powerbi from
https://github.com/zoomcharts/ZoomCharts-Power-BI-AI-Skill
Install the zoomcharts-powerbi subfolder (path: zoomcharts-powerbi).
Its SKILL.md is at zoomcharts-powerbi/SKILL.md in the repository.
Preserve the installed name zoomcharts-powerbi. Copy the complete selected
subfolder; the repository-root user guides and Git metadata are outside it.
Do not overwrite an existing installation or install other dependencies
without explaining the required changes.
```

For a reproducible installation, supply a specific reviewed Git ref when asking the installer. Private repositories require the recipient's own GitHub access. Never put access tokens in prompts or repository URLs.

The built-in installer chooses its configured user skill directory; its default may be `~/.codex/skills`. Do not also make a second manual installation with the same skill name. Review the reported installation path.

Select the dedicated `zoomcharts-powerbi/` subfolder, never the repository root. The standard installer copies its selected folder whole; it does not filter individual files. For releases before this folder existed, use the selective manual method below on the older root structure. A downloaded copy also includes public user guides; Git history and generated caches are not skill content. The installer installs the ZoomCharts skill, not the Microsoft toolchain. Verify prerequisites separately.

## Option 2: Install a downloaded copy manually

Download the repository using GitHub's **Code > Download ZIP**, or use a public skill ZIP. Extract it locally. Select the inner `zoomcharts-powerbi/` directory containing `SKILL.md`, `LICENSE.md` and the four supporting directories; a GitHub download commonly adds a branch name to the outer directory.

Choose one scope:

| Scope | Destination |
| --- | --- |
| Codex user, Windows | `%USERPROFILE%\.agents\skills\zoomcharts-powerbi\` |
| Codex user, macOS/Linux | `~/.agents/skills/zoomcharts-powerbi/` |
| One project | `<project>/.agents/skills/zoomcharts-powerbi/` |

The macOS/Linux locations describe skill discovery, not Power BI Desktop support.

The following Windows PowerShell example copies only skill content to user scope. Change the source path to the actual extracted folder. It refuses to overwrite an existing destination and checks the common legacy user location for duplicates:

```powershell
$skillSource = (Resolve-Path -LiteralPath 'C:\Downloads\REPOSITORY-main\zoomcharts-powerbi').Path
$skillTarget = Join-Path $env:USERPROFILE '.agents\skills\zoomcharts-powerbi'
$legacyTarget = Join-Path $env:USERPROFILE '.codex\skills\zoomcharts-powerbi'
$skillParts = @('SKILL.md', 'LICENSE.md', 'agents', 'assets', 'references', 'scripts')

foreach ($part in $skillParts) {
    if (-not (Test-Path -LiteralPath (Join-Path $skillSource $part))) {
        throw "Missing skill content: $part. Select the folder containing SKILL.md."
    }
}
if ((Test-Path -LiteralPath $skillTarget) -or (Test-Path -LiteralPath $legacyTarget)) {
    throw 'An installation already exists. Review it before replacing or duplicating it.'
}
New-Item -ItemType Directory -Path $skillTarget -ErrorAction Stop | Out-Null
foreach ($part in $skillParts) {
    Copy-Item -LiteralPath (Join-Path $skillSource $part) -Destination $skillTarget -Recurse -ErrorAction Stop
}
Write-Output "Installed skill files to $skillTarget"
```

For project scope, copy those same six items to the project destination instead. Keep user guides, `.git`, caches and generated outputs out of the installed skill directory. Use a reviewed download with generated caches excluded from the skill directories.

## Claude Code desktop

Claude Code supports the same `SKILL.md` and supporting resources; no conversion of chart guidance is required. Use the contents of the dedicated `zoomcharts-powerbi/` repository subfolder. Copy only `SKILL.md`, `LICENSE.md`, `agents/`, `assets/`, `references/` and `scripts/` into one scope:

| Scope | Destination |
| --- | --- |
| Personal | `~/.claude/skills/zoomcharts-powerbi/` (Windows: `%USERPROFILE%\.claude\skills\zoomcharts-powerbi\`) |
| Project | `<project>/.claude/skills/zoomcharts-powerbi/` |

Use a reviewed source and preserve any existing destination changes before updating. Keep repository documentation, Git metadata, development records and generated outputs outside the installed skill. `agents/openai.yaml` is Codex presentation metadata; Claude's entry point is `SKILL.md` and requires no duplicate metadata file. Installing for Claude does not require moving or replacing an existing Codex installation.

In Claude Code desktop, invoke `/zoomcharts-powerbi`, or ask it to use the skill by name. Verify with: `Use zoomcharts-powerbi. Check prerequisites for local PBIP authoring and HTML card previews. Report missing capabilities; do not install dependencies, edit reports or publish.` Follow [Microsoft's official setup](https://github.com/microsoft/skills-for-fabric) for Claude Code's separate Power BI plugin, CLI and model tools. Do not reuse Codex-specific tool names or assume its connections carry over.

For card choices, open the generated HTML link in the built-in Browser pane, click **Copy selection**, then paste and send the message in chat. If clipboard access fails, manually copy the visible selection text. Independent galleries use **Copy interest** and do not authorize report changes. Wireframes open in the same pane in their own planning step. See [host presentation and outcome checks](zoomcharts-powerbi/references/shared/host-presentation.md); ordinary HTML preview support is distinct from verified report authoring and interactions.

See [Claude Code's official skills documentation](https://code.claude.com/docs/en/skills) for discovery and [desktop preview documentation](https://code.claude.com/docs/en/desktop#preview-your-app) for the Browser pane.

## Verify the installation

1. Confirm the destination contains `SKILL.md` directly, rather than another nested repository folder.
2. In Codex CLI or the IDE extension, find the skill using `/skills` or a `$` mention. Restart Codex if discovery has not refreshed. Other Codex surfaces may present a skill selector differently.
3. Ask: `Use $zoomcharts-powerbi. Check which prerequisites are available for local PBIP authoring. Report missing tools; do not install, edit reports or publish anything.`
4. Confirm the assistant can locate both this skill and Microsoft's report and semantic-model workflows. A visible skill name alone does not prove the external tools work.

Optional helper check, from the installed skill directory:

```powershell
python --version
python -B ./scripts/lookup-defaults.py --visual donut --search font --limit 3
```

The lookup should exit successfully and return matching local metadata. It tests Python and bundled resources; it does not test Desktop, authentication or report interactions. If your Python launcher is `py`, use `py -3` in place of `python`.

For authoring, also check `node --version` and `powerbi-report-author --version` after installing the separate prerequisites.

## Troubleshooting

| Symptom | Check |
| --- | --- |
| Skill missing | Correct discovery directory, direct `SKILL.md` placement and valid metadata; restart the host |
| Two entries for the same skill | User/project scopes and older `.codex/skills` installs; preserve local edits before resolving duplicates |
| Missing reference or asset | Reinstall the complete reviewed skill folder; copying only `SKILL.md` is insufficient |
| Microsoft workflow unavailable | Install Microsoft's separate Power BI authoring skills and configure their tools |
| CLI not found | Install the Microsoft CLI through its official instructions and ensure its command directory is on PATH |
| Model query/edit unavailable | Configure the semantic-model tool and connect to the intended model |
| Preview or interactions unavailable | Verify the selected host, Desktop/service setup and explicit task permissions; report unverified behavior accurately |
| Exact PBIR schema unavailable | Follow the skill's `references/shared/schema-recovery.md`; keep schema versions unchanged |

## Updating or removing a local installation

The standalone skill includes a **notification-only update check** for Codex and Claude Code. When the assistant first uses it in a task, it runs the shared Python checker; successful checks are cached for 24 hours outside the skill directory. It reports newer published versions and continues with the installed version. It never downloads or installs updates. Python 3.10+ and permitted HTTPS access to the public GitHub manifest are needed to check; missing execution/network access does not block report work. This is an assistant-followed instruction, not a guaranteed host hook.

See the distributed [update-check guide](zoomcharts-powerbi/references/shared/updates.md) for statuses, cache locations, privacy, disable/force options and verification. Set `ZOOMCHARTS_UPDATE_CHECK=off` in the host's environment, or ask the assistant to skip checking, to disable it. Existing installations need one manual update to acquire the checker. Until the initial manifest is published to the public stable channel, a network check can report `unavailable`.

To update, record the installed version/ref, preserve local changes and replace only reviewed skill content, including `LICENSE.md`, after comparison. The installer may refuse an existing destination; do not delete it blindly to bypass that check. Finish active report work before replacement and use a fresh chat for work that needs the new guidance.

To remove it, use the host's supported disable/remove mechanism, or remove only the confirmed `zoomcharts-powerbi` skill directory after preserving any edits. This does not uninstall Power BI or the Microsoft tools.

## Sources

- [OpenAI skill discovery, invocation and distribution](https://learn.chatgpt.com/docs/build-skills)
- [Codex built-in skill installer](https://github.com/openai/skills/blob/main/skills/.system/skill-installer/SKILL.md)
