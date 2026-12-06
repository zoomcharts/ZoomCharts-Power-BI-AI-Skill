# ZoomCharts Power BI skill

An AI workflow for planning, building and reviewing interactive Power BI reports with ZoomCharts visuals. It adds ZoomCharts configuration guidance, planning illustrations, product metadata and validation helpers to Microsoft's Power BI authoring workflows.

Use it to choose charts for a business question, plan exploration and drill paths, prepare supporting data, configure visuals in PBIR/PBIP projects and review the resulting report. New visuals default to Filter variants; Pin variants are used when explicitly requested.

Report pages use **1920 × 1080** unless you specifically request another size or explicitly permit canvas-size adjustments. Reference-led work inventories defining design features and palette roles, then reviews their saved appearance and icon/text button composition separately. See the distributed [design safeguards](references/shared/design-safeguards.md) for the checks and their limits.

## Get started

1. Check [prerequisites](PREREQUISITES.md). The Microsoft Power BI authoring skills and their tools are installed separately.
2. Follow [installation instructions](INSTALL.md) for Codex or Claude Code desktop.
3. Ask the assistant to use `zoomcharts-powerbi` for your report task.

Example prompt:

```text
Use $zoomcharts-powerbi with Microsoft's Power BI authoring workflows to
plan a sales report from my local data. Explain the useful chart choices,
then show a wireframe. Wait for my approval before building the report.
Keep the work local; do not publish it.
```

For an existing project:

```text
Use $zoomcharts-powerbi to review my existing PBIP project. Check chart
bindings, readability, drill paths and reset behavior. Explain proposed
changes before editing, and distinguish checks you ran from checks that
need a working Power BI host.
```

## Updates

### Version 2.0.0

Resolves applicable defaults before the first wireframe and carries the same decision into preset generation and saved-report review. Eligible single unsplit Line, Timeline and TimeSeries charts start as areas. An agent-authored column setting, repeated plan or ordinary wireframe approval cannot authorize its own exception. User-selected treatments, independently pre-existing styling and demonstrated constraints remain supported with scoped source evidence.

The distributed [default policy and portable examples](references/shared/default-policy.md) explain the new `resolve-defaults.py` step, missing/stale record checks, `resolve-preset.py --plan/--panel-id` and standalone exception input. Saved checks now cover columns as well as lines and detect changed series context. Existing task plans may need a default-resolution record; `preserve` and explicit non-area treatments need provenance. Other defaults retain their own checks. These safeguards check declared facts and consistency; they cannot authenticate quotes, inspect pixels, grant permissions or guarantee agent behavior.

This is a major version because planning preflight now requires a resolution record for eligible panels, and previously accepted unproven `preserve`/non-area resolver calls must supply exception provenance. Migrate task inputs using the documented resolution step; do not silently relabel old agent decisions as user instructions. The update does not edit existing reports automatically.

### Version 1.2.0

Adds portable saved-report review gates for icon backgrounds, supported derived-gradient fills, map-label density and geographic reach visibility. A supplied palette sets the base colors without disabling gradient defaults; explicit user/reference alternatives remain supported. Symbolic icons use transparent or deliberate rounded backgrounds consistent with the design. Optional overlapping map labels can be hidden at the opening view with usable identity detail; required labels remain protected. Coverage review checks actual distances, marker occlusion and overview/detail scale without prescribing fixed ring styling or enlarging reach.

Palette, category-highlight, semantic and conditional-formatting colors are base colors; the supported gradient remains a separate effect on each resolved color. Review checks require observations for ordinary, highlighted and conditionally colored marks when present, reasons for absent cases and the scope of inspected dynamic states. Unsupported color/gradient combinations must be evidenced and resolved explicitly.

The distributed [surface guidance and checker](references/shared/design-safeguards.md#icon-gradient-and-map-surface-outcomes) require separate observations and current saved-state fingerprints. Automatic discovery uses bundled product capabilities, with a manual icon inventory for other surfaces. These checks validate record completeness and configuration candidates; they do not inspect pixels, grant interaction permissions or guarantee visual judgment.

Version **1.1.1** keeps Cartesian axis height at the **20 px skill default**. Wrapped labels and speculative spacing no longer justify a larger axis band. Additional height is allowed only when necessary legend items demonstrably cannot fit on one readable line, using the minimum space required. Independent legend-height controls are preferred where available; axis width is kept separate. The distributed [axis-height rule](references/shared/preferred-defaults.md#axis-height-and-legend-overflow), Combo-family recipe and saved-render review carry the guidance and acceptance checks.

Version **1.1.0** makes Map and Shape Map category-icon previews self-contained: map symbols and matching legend symbols use embedded SVG geometry without an external icon library. Preview checks now require the defining symbols to be visible, rather than accepting a populated map container alone.

It also adds a [Desktop permission and fallback workflow](references/shared/authoring.md#desktop-permission-and-fallback). The assistant requests scoped screen/control permission when needed, reuses authorization already granted, and continues supported work with focused questions and precise manual steps if access is declined or unavailable. Checks requiring missing access remain unverified. This guidance applies across hosts with the required capabilities; it does not supply Desktop tools or bypass host approval gates.

Notification-only update checks introduced in 1.0.0 remain available for standalone Codex and Claude Code installations. On first use in a task, the assistant checks published version metadata; successful checks are cached for 24 hours. It continues using the installed skill and never installs updates automatically. This depends on the assistant following the startup instruction. See [update-check behavior and controls](references/shared/updates.md) and [manual updates](INSTALL.md#updating-or-removing-a-local-installation).

## Compatibility and scope

The report workflow was developed in a Windows Codex environment with Microsoft's Power BI authoring tooling. Claude Code desktop has an HTML Browser-preview route with copy-selection fallback; users paste and send their choice in chat. Codex retains its existing in-conversation route. See [host presentation](references/shared/host-presentation.md) for behavior and outcome checks. End-to-end Claude desktop operation and clean-machine installations have not been certified by this project.

The files use an agent-skill structure: `SKILL.md` plus supporting resources. Another AI host may be able to read that structure, but needs equivalent filesystem, execution, model and preview capabilities to complete the workflow. Copying instructions into a chat does not provide those tools. See [platform requirements](PREREQUISITES.md#platforms-and-other-ai-applications).

Installing this skill does not install Power BI Desktop, Microsoft authoring tools, visual binaries or commercial licenses. It also does not grant data access, permission to publish, or permission to operate Desktop.

## Repository contents

| Path | Purpose |
| --- | --- |
| `SKILL.md` | Entry point and workflow routing |
| `agents/` | Host presentation metadata |
| `assets/` | Planning illustrations, presets and examples |
| `references/` | Visual guides, capability metadata and supporting guidance |
| `scripts/` | Lookup, planning and validation helpers |

Keep the complete skill structure when installing. The repository contains public skill resources and user guides. Local development helpers, experiment records and generated outputs are kept outside it.

## Dependencies and licensing

Microsoft's Power BI authoring workflows remain separate and unmodified. Start with the [official Microsoft repository](https://github.com/microsoft/skills-for-fabric) and the [prerequisite guide](PREREQUISITES.md).

ZoomCharts visuals and Microsoft products have their own licensing and access requirements. Sharing these skill files does not transfer commercial entitlements. Consult [ZoomCharts licensing](https://www.zoomcharts.com/en/microsoft-power-bi-custom-visuals/pricing/) for current terms.

The skill is copyrighted by ZoomCharts. You may use it and share complete, unchanged copies with the notices and terms included. Modification and distribution of modified copies require prior written permission. See [Copyright and permitted use](SKILL.md#copyright-and-permitted-use) for the full terms; reports you create are not subject to these skill restrictions.
