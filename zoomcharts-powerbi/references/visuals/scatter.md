# Scatter — Filter

Read [shared authoring](../shared/authoring.md) and [current defaults](../shared/preferred-defaults.md). Use this product's [standard preset](../../assets/presets/scatter-standard.json) through the [preset application rules](../shared/presets.md).

Apply [shared feature checks](../shared/feature-review.md) to supported optional features, using this product's own roles and controls.

For data-shape preparation and independent reconciliation, read [data preparation](../shared/data-preparation.md). For feature discovery, use [preview cards](../shared/feature-cards.md); illustrations do not establish runtime acceptance.

Read [paired visual guidance](../shared/paired-visual-guidance.md) and the counterpart guide before applying this product: the pair shares the complete instruction set, with only documented capability/orientation exceptions.

## Data and hierarchy

Required **display fields**: X-Axis; Y-Axis.

Both axes are numeric. Categories creates points and a hierarchy; Legend can group points when Categories is absent. With neither, data aggregates to one point.

## Formatting

Follow [formatting and lookup](../shared/authoring.md#formatting-and-lookup) with visual slug `scatter` and this product's [schema](../capabilities/scatter.json).

## Point and group configuration

Use color, outlines and labels for groups; keep shapes consistent unless different shapes are requested. For image points inspect `nodes.showImages`, `nodes.colorMode='no_fill'`, `nodes.enableOutline=false`, visible-size controls and group-suffixed overrides. Use recognizable icons and deliberate missing-image fallback. Reconcile default/group overrides and review actual icon readability, overlap and all requested members.

Use `nodes.minVisibleSize`/`maxVisibleSize` and supported zoom controls for apparent sizing; coordinate-radius clamps are a different mechanism. This package has no nodeSize data role. Preserve point grain and numeric X/Y aggregation. Requested reference/threshold labels must remain visible with meaning/value/units; adjust supported placement/layout rather than deleting them. In dark mode inspect both X/Y axes, zero lines and grids explicitly.

## Independent axis formatting

Treat point IDs as grain, not automatically as color categories. Without a meaningful group/rule color encoding, start with a uniform marker fill (`nodes.colorMode='fixed'`) using the report's chosen neutral/measure color. The resolver applies this only when no group/color role or explicit manual node color treatment exists. Preserve intentional categorical/rule styling and explain it through this product's native legend. Check group-suffixed overrides and rendered points rather than assuming an unbound Legend means automatic colors are harmless.

Before promising fixed axis bounds, inspect the actual product/version's supported controls. A source rating scale of 1–5 does not establish a fixed 1–5 plotted axis, and auto-zoom can include padding outside that range. Keep source scale, displayed range and verified capability distinct; never invent min/max properties or synthetic points to force the appearance.

When X and Y need individual formatting, enable `valueAxis.configureAxesSeparately=true` before configuring the separate axes through their declared property groups. The shared-axis defaults can otherwise prevent the intended percent formatting from taking effect. Keep scores numeric, establish whether their scale is 0–1 or 0–100, and avoid double scaling. Confirm both rendered axes, units, threshold values and tooltips; saved format strings alone are insufficient evidence.

Semantic point colors need the native legend even without a Legend binding. Use supported group/class settings with meaningful names and matching colors, or report the exact limitation. Do not leave unexplained colors or manufacture a static key.

## Package-verified binding contract

Read [full capabilities](../capabilities/scatter.json) for this product's GUID, package version/hash, exact mappings, descriptions and property types. See [metadata and registration](../shared/authoring.md#metadata-and-registration) for source and package-handling rules.

The display fields X-Axis and Y-Axis map to Measure roles `sourceNodes` and `targetNodes`; these names do not make this an edge-list graph. Matrix rows use `category` (up to nine levels); matrix columns use `legend` (one field). There is no `nodeSize` role in this Scatter package.

| Display field | Internal role | Kind | Package condition range |
|---|---|---|---|
| X-Axis | `sourceNodes` | Measure | 0–1 |
| Y-Axis | `targetNodes` | Measure | 0–1 |
| Categories | `category` | Grouping | 0–9 |
| Legend | `legend` | Grouping | 0–1 |
| Label | `nodeName` | Measure | 0–1 |
| Value Label | `nodeValue` | Measure | 0–1 |
| Marker Color | `nodeColor` | Measure | 0–1 |
| Marker Shape | `nodeShape` | Measure | 0–1 |
| Marker Image | `nodeImage` | Measure | 0–1 |
| Data Point Group | `nodeSettingsCategory` | Measure | 0–1 |
| Tooltips | `tooltipFields` | Measure | 0–9 |

Required initial bindings: `sourceNodes` AND `targetNodes`.

[Minimal binding template](../../assets/examples/scatter/binding-template.json) uses illustrative model names; apply the [shared binding contract](../shared/authoring.md#bind-and-format) to the actual model.

## Acceptance

Apply [point-chart review](../shared/point-chart-review.md) for decision regions, meaningful thresholds, effective axis formatting, marker density and legend consistency.

Confirm intended point granularity and X/Y aggregation, outliers, overplotting, child states and selection. No hierarchy can be inferred from two numeric axes.

Apply the [shared acceptance and correction gate](../shared/authoring.md#design-and-formatting-correction-gate) to the configuration and checks in this guide.


## Axis titles within the report typography

Axis titles must be subordinate to the chart title and proportionate to ticks, legends, controls and neighboring report text at normal whole-page size. A readable but dominant X/Y title fails design review. Inspect the exact product's effective font sizes, point/pixel units, responsive scaling and saved per-axis overrides; matching numeric values across products is not sufficient. Compare both axes and nearby charts after saving. Preserve meaningful axis names, units, threshold labels, point grain, values and scales; do not remove required meaning or enlarge the rest of the report to match an oversized axis. Apply the [concrete acceptance check](../shared/layout-and-readability-review.md#compact-controls-and-complete-small-category-review).

## Persisted legend colors

### Diagnose legend colors that do not persist

If declared Legend Colors settings do not change the rendered marks or native legend, edit one member through the supported native Legend Colors control, save, and compare the host-generated payload with the existing settings. Check query identity, member selectors, category/series overrides and persisted state before writing further overrides. Let the visual manage internal caches; do not synthesize `colors1.propertyCache` or populate it from a catalog. Preserve unknown state and verify matching member colors in both marks and legend, including relevant filtered/drilled states when authorized. Changing the theme to match the current legend order does not establish stable member-color identity.

Require agreement among the native formatting control, plotted points, native legend and persisted/reopened state before accepting a color correction. Observe settled rendering after a native edit; a changed swatch can precede the mark/legend update. If the control already contains the intended value while rendering disagrees, diagnose effective overrides and supported host state rather than repeatedly writing the same value or inventing a cache. Preserve host-generated state without synthesizing its contents. Recheck relevant authorized filtered/drilled states and the report-wide color inventory. Treat selector/cache precedence and update timing as product/version-dependent; apply [effective-formatting diagnosis](../shared/effective-formatting.md) without asserting a universal cause or fixed wait.

## Marker sizing and entity coverage

Validate effective marker sizing in the actual runtime at the opening state, representative filtered/drilled states, Reset and save/reopen where authorized. Verify the supported fixed or value-driven sizing mode, minimum/maximum bounds and interaction with labels and grouping. A saved radius value does not establish a visible point, and one runtime-specific radius adjustment is not a universal preset. Keep such corrections scoped to demonstrated behavior; preserve meaningful size encoding when it was requested.

Reconcile eligible point counts using stable entity IDs, separately from display names, including duplicate names, blank/zero coordinates and overlapping points. Compare X/Y aggregates in the same filter context and confirm outliers remain reachable. If coverage or size remains unobserved, report that limitation rather than passing the chart from successful bindings alone.
