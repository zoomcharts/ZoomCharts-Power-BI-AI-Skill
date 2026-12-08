# ZoomCharts Reporting Skill

An AI workflow compatible with Microsoft Power BI for planning, building and reviewing interactive reports with ZoomCharts visuals. It adds ZoomCharts configuration guidance, planning illustrations, product metadata and validation helpers to Microsoft's Power BI authoring workflows.

Use it to choose charts for a business question, plan exploration and drill paths, prepare supporting data, configure visuals in PBIR/PBIP projects and review the resulting report. New visuals default to Filter variants; Pin variants are used when explicitly requested.

Report pages start at **1920 × 1080**. If the assistant proposes another size, it explains why, asks permission for the exact dimensions and waits for your explicit agreement. A size you already requested needs no repeated approval. Reference-led work inventories defining design features and palette roles, then reviews their saved appearance and icon/text button composition separately. See the distributed [design safeguards](zoomcharts-reporting-skill/references/shared/design-safeguards.md) for the checks and their limits.

## Get started

Read the [ZoomCharts Reporting Skill License](LICENSE.md) before downloading or installing. The same license is included in the installable package.

1. Check [prerequisites](PREREQUISITES.md). The Microsoft Power BI authoring skills and their tools are installed separately.
2. Follow [installation instructions](INSTALL.md) for Codex or Claude Code desktop.
3. Ask the assistant to use `zoomcharts-reporting-skill` for your report task.

Example prompt:

```text
Use $zoomcharts-reporting-skill with Microsoft's Power BI authoring workflows to
plan a sales report from my local data. Explain the useful chart choices,
then show a wireframe. Wait for my approval before building the report.
Keep the work local; do not publish it.
```

For an existing project:

```text
Use $zoomcharts-reporting-skill to review my existing PBIP project. Check chart
bindings, readability, drill paths and reset behavior. Explain proposed
changes before editing, and distinguish checks you ran from checks that
need a working Power BI host.
```

## Updates

### Version 5.0.0

Renames the technical skill identifier, installable repository subfolder and installation folder to `zoomcharts-reporting-skill`. Invoke it with `$zoomcharts-reporting-skill` in Codex or `/zoomcharts-reporting-skill` in Claude Code. Both release manifests and the update checker use the new identity, and installation examples, package paths and cache descriptions use the same name. The public name is **ZoomCharts Reporting Skill**, compatible with Microsoft Power BI.

This is a breaking change for existing commands and installation paths. For installations from 4.x or earlier, finish active work, record and back up the existing installation, and install the reviewed package under the new name. After verifying the new copy, remove the previous registered copy to avoid duplicate skills. Use a fresh chat or reload skills as supported by the host. Older update checkers reject the new manifest identity; they require this manual migration and do not install or migrate themselves. License terms and report authoring behavior are unchanged. See [migration instructions](INSTALL.md#migrating-from-an-earlier-skill-identifier).

### Version 4.0.1

The repository is now [zoomcharts/ZoomCharts-Reporting-Skill](https://github.com/zoomcharts/ZoomCharts-Reporting-Skill). Installation instructions, release-note links and the update checker use this canonical address. Older checkers may reject GitHub redirects after a rename; manually update from the canonical repository if freshness cannot be verified.

Uses **ZoomCharts Reporting Skill** as the public name in the README, installation guide, skill entry point and skill-picker display name. The README describes compatibility with Microsoft Power BI and includes the same Microsoft and Power BI trademark notice as the license. That release retained its earlier technical identifier and installation folder; version 5.0.0 introduces the migration described above. License terms and report authoring behavior are unchanged.

### Version 4.0.0

Adds the complete [ZoomCharts Reporting Skill License](LICENSE.md) at the repository root and inside the installable `zoomcharts-reporting-skill/` package. Installation and update instructions retain `LICENSE.md` with the skill, and current legal notices link to the full terms.

The license expressly permits report creation, editing and review for commercial and client work. Unchanged skill copies may be shared privately with users within the same organization’s ChatGPT workspace; other distribution and modification are restricted subject to the license’s exceptions. Visual entitlements remain separate, and report outputs may be shared and commercially used subject to applicable third-party terms. See the license for the full scope and trademark notice.

This is a major version because permitted sharing is narrower than in 3.0.0. Older release notes below describe their historical terms; the current package is governed by `LICENSE.md`. Report authoring behavior is unchanged.

### Version 3.0.0

The canonical repository is now [zoomcharts/ZoomCharts-Reporting-Skill](https://github.com/zoomcharts/ZoomCharts-Reporting-Skill). Installation instructions, release notes and the packaged update checker point there. Older installations that check the previous repository need one manual update from this repository to follow future releases.

The installable skill now lives in the dedicated `zoomcharts-reporting-skill/` repository subfolder, so the standard installer can copy it whole without including repository user guides. Installed folder names and skill-relative paths remain unchanged. The public update manifest remains at the repository-root `references/catalog/release.json` path in the new repository; its contents match the packaged manifest. Before distributing a release, run `python -B zoomcharts-reporting-skill/scripts/check-examples.py` from the repository root to preflight both shipped Graph option examples.

Graph group styling and opening scope have separate runnable option examples, each checked independently. The Filter validator reports the snapshot version and saved version evidence per visual. Version differences or unavailable markers produce a notice while familiar checks continue. Unfamiliar settings remain incomplete, as do metadata-dependent conflicts without matching version evidence, rather than being presented as confirmed visual errors. Independent structural errors still fail. Saved version markers do not prove the currently running visual version; appearance and interactions require host review. See the distributed [coverage guidance](zoomcharts-reporting-skill/references/shared/version-coverage.md).

The assistant must specifically ask permission for an agent-proposed page-size change and wait for agreement to the proposed dimensions. User-requested sizes need no repeated approval. Other chart-count, bar-width and layout rules are unchanged. Existing adjustment records need the actual question, reply and approved dimensions; the helper checks record consistency, not conversation authenticity.

Updates the skill's copyright and permitted-use notice: the skill accompanies a ZoomCharts Drill Down Visuals license; unchanged noncommercial sharing retains the notices and terms, while commercial distribution, resale and sublicensing require prior written ZoomCharts consent. Existing modification restrictions remain. The restrictions apply to the skill itself and do not prohibit commercial reports within applicable product licenses.

Breadcrumbs are now a report-wide on/off choice across all charts that support them, with mixtures allowed only on explicit user instruction. Prefer off throughout when space is limited; preserve usable native drill cues. The distributed [breadcrumb policy](zoomcharts-reporting-skill/references/shared/breadcrumb-policy.md) covers planning, space assessment, scoped exceptions and saved opening/drill-state review. The shipped review helper discovers supported Filter products from capability metadata, flags mixed saved settings and policy mismatches, keeps inherited/expression-driven settings unknown, and requires a fresh breadcrumb review record at delivery. Static checks do not prove plot readability, working navigation or the truth of user evidence; unknown products and unavailable host states need manual inspection or an explicit unverified result.

This is a major version because commercial redistribution permissions are narrower and saved-report delivery checks add `report/breadcrumb-review`. Existing acceptance records need the new outcome, with actual evidence or a scoped unverified limitation. The update does not edit existing reports automatically.

### Version 2.0.0

Resolves applicable defaults before the first wireframe and carries the same decision into preset generation and saved-report review. Eligible single unsplit Line, Timeline and TimeSeries charts start as areas. An agent-authored column setting, repeated plan or ordinary wireframe approval cannot authorize its own exception. User-selected treatments, independently pre-existing styling and demonstrated constraints remain supported with scoped source evidence.

The distributed [default policy and portable examples](zoomcharts-reporting-skill/references/shared/default-policy.md) explain the new `resolve-defaults.py` step, missing/stale record checks, `resolve-preset.py --plan/--panel-id` and standalone exception input. Saved checks now cover columns as well as lines and detect changed series context. Existing task plans may need a default-resolution record; `preserve` and explicit non-area treatments need provenance. Other defaults retain their own checks. These safeguards check declared facts and consistency; they cannot authenticate quotes, inspect pixels, grant permissions or guarantee agent behavior.

This is a major version because planning preflight now requires a resolution record for eligible panels, and previously accepted unproven `preserve`/non-area resolver calls must supply exception provenance. Migrate task inputs using the documented resolution step; do not silently relabel old agent decisions as user instructions. The update does not edit existing reports automatically.

### Version 1.2.0

Adds portable saved-report review gates for icon backgrounds, supported derived-gradient fills, map-label density and geographic reach visibility. A supplied palette sets the base colors without disabling gradient defaults; explicit user/reference alternatives remain supported. Symbolic icons use transparent or deliberate rounded backgrounds consistent with the design. Optional overlapping map labels can be hidden at the opening view with usable identity detail; required labels remain protected. Coverage review checks actual distances, marker occlusion and overview/detail scale without prescribing fixed ring styling or enlarging reach.

Palette, category-highlight, semantic and conditional-formatting colors are base colors; the supported gradient remains a separate effect on each resolved color. Review checks require observations for ordinary, highlighted and conditionally colored marks when present, reasons for absent cases and the scope of inspected dynamic states. Unsupported color/gradient combinations must be evidenced and resolved explicitly.

The distributed [surface guidance and checker](zoomcharts-reporting-skill/references/shared/design-safeguards.md#icon-gradient-and-map-surface-outcomes) require separate observations and current saved-state fingerprints. Automatic discovery uses bundled product capabilities, with a manual icon inventory for other surfaces. These checks validate record completeness and configuration candidates; they do not inspect pixels, grant interaction permissions or guarantee visual judgment.

Version **1.1.1** keeps Cartesian axis height at the **20 px skill default**. Wrapped labels and speculative spacing no longer justify a larger axis band. Additional height is allowed only when necessary legend items demonstrably cannot fit on one readable line, using the minimum space required. Independent legend-height controls are preferred where available; axis width is kept separate. The distributed [axis-height rule](zoomcharts-reporting-skill/references/shared/preferred-defaults.md#axis-height-and-legend-overflow), Combo-family recipe and saved-render review carry the guidance and acceptance checks.

Version **1.1.0** makes Map and Shape Map category-icon previews self-contained: map symbols and matching legend symbols use embedded SVG geometry without an external icon library. Preview checks now require the defining symbols to be visible, rather than accepting a populated map container alone.

It also adds a [Desktop permission and fallback workflow](zoomcharts-reporting-skill/references/shared/authoring.md#desktop-permission-and-fallback). The assistant requests scoped screen/control permission when needed, reuses authorization already granted, and continues supported work with focused questions and precise manual steps if access is declined or unavailable. Checks requiring missing access remain unverified. This guidance applies across hosts with the required capabilities; it does not supply Desktop tools or bypass host approval gates.

Notification-only update checks introduced in 1.0.0 remain available for standalone Codex and Claude Code installations. On first use in a task, the assistant checks published version metadata; successful checks are cached for 24 hours. It continues using the installed skill and never installs updates automatically. This depends on the assistant following the startup instruction. See [update-check behavior and controls](zoomcharts-reporting-skill/references/shared/updates.md) and [manual updates](INSTALL.md#updating-or-removing-a-local-installation).

## Compatibility and scope

The report workflow was developed in a Windows Codex environment with Microsoft's Power BI authoring tooling. Claude Code desktop has an HTML Browser-preview route with copy-selection fallback; users paste and send their choice in chat. Codex retains its existing in-conversation route. See [host presentation](zoomcharts-reporting-skill/references/shared/host-presentation.md) for behavior and outcome checks. End-to-end Claude desktop operation and clean-machine installations have not been certified by this project.

The files use an agent-skill structure: `SKILL.md` plus supporting resources. Another AI host may be able to read that structure, but needs equivalent filesystem, execution, model and preview capabilities to complete the workflow. Copying instructions into a chat does not provide those tools. See [platform requirements](PREREQUISITES.md#platforms-and-other-ai-applications).

Installing this skill does not install Power BI Desktop, Microsoft authoring tools, visual binaries or commercial licenses. It also does not grant data access, permission to publish, or permission to operate Desktop.

## Repository contents

| Path | Purpose |
| --- | --- |
| `LICENSE.md` and `zoomcharts-reporting-skill/LICENSE.md` | Full skill license retained in the repository and installable package |
| `zoomcharts-reporting-skill/SKILL.md` | Installable entry point and workflow routing |
| `zoomcharts-reporting-skill/agents/` | Host presentation metadata |
| `zoomcharts-reporting-skill/assets/` | Planning illustrations, presets and examples |
| `zoomcharts-reporting-skill/references/` | Visual guides, capability metadata and supporting guidance |
| `zoomcharts-reporting-skill/scripts/` | Lookup, planning and validation helpers |
| `references/catalog/release.json` | Public update manifest at the stable address used by existing installations |

Keep the complete skill structure when installing. The repository contains public skill resources and user guides. Local development helpers, experiment records and generated outputs are kept outside it.

## Dependencies and licensing

Microsoft's Power BI authoring workflows remain separate and unmodified. Start with the [official Microsoft repository](https://github.com/microsoft/skills-for-fabric) and the [prerequisite guide](PREREQUISITES.md).

ZoomCharts visuals and Microsoft products have their own licensing and access requirements. Sharing these skill files does not transfer commercial entitlements. Consult [ZoomCharts licensing](https://www.zoomcharts.com/en/microsoft-power-bi-custom-visuals/pricing/) for current terms.

The skill is governed by the [ZoomCharts Reporting Skill License](LICENSE.md), also included in the installable package. It permits commercial and client report work and limited private sharing of unchanged skill copies within your own organization’s ChatGPT workspace. Retain the license and copyright notices with each copy. See the full terms for restrictions, separate visual entitlements, report outputs and trademarks.

## Trademarks

Microsoft and Power BI are trademarks of the Microsoft group of companies. The reference to Microsoft Power BI identifies the platform for which the Skill is intended. ZoomCharts publishes the Skill independently of Microsoft.
