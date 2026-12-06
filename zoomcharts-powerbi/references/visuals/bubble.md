# Bubble — Filter

Read [shared authoring](../shared/authoring.md) and [current defaults](../shared/preferred-defaults.md). Use this product's [standard preset](../../assets/presets/bubble-standard.json) through the [preset application rules](../shared/presets.md).

Apply [shared feature checks](../shared/feature-review.md) to supported optional features, using this product's own roles and controls.

For data-shape preparation and independent reconciliation, read [data preparation](../shared/data-preparation.md). For feature discovery, use [preview cards](../shared/feature-cards.md); illustrations do not establish runtime acceptance.

Read [paired visual guidance](../shared/paired-visual-guidance.md) and the counterpart guide before applying this product: the pair shares the complete instruction set, with only documented capability/orientation exceptions.

## Data and hierarchy

Required **display fields**: X-Axis; Y-Axis.

Both axes are numeric. Categories or Legend defines points. Marker Size is optional; bind a numeric field when a third metric should control size.

## Formatting

Follow [formatting and lookup](../shared/authoring.md#formatting-and-lookup) with visual slug `bubble` and this product's [schema](../capabilities/bubble.json).

## Package-verified binding contract

Read [full capabilities](../capabilities/bubble.json) for this product's GUID, package version/hash, exact mappings, descriptions and property types. See [metadata and registration](../shared/authoring.md#metadata-and-registration) for source and package-handling rules.

X-Axis and Y-Axis use Measure roles `sourceNodes` and `targetNodes`. Optional Marker Size uses `nodeSize` (maximum one). Matrix rows use `category` (up to nine levels) and columns use `legend` (one field). Marker Size remains optional; bind it when size must encode a third metric.

| Display field | Internal role | Kind | Package condition range |
|---|---|---|---|
| X-Axis | `sourceNodes` | Measure | 0–1 |
| Y-Axis | `targetNodes` | Measure | 0–1 |
| Categories | `category` | Grouping | 0–9 |
| Legend | `legend` | Grouping | 0–1 |
| Label | `nodeName` | Measure | 0–1 |
| Value Label | `nodeValue` | Measure | 0–1 |
| Marker Size | `nodeSize` | Measure | 0–1 |
| Marker Color | `nodeColor` | Measure | 0–1 |
| Marker Shape | `nodeShape` | Measure | 0–1 |
| Marker Image | `nodeImage` | Measure | 0–1 |
| Data Point Group | `nodeSettingsCategory` | Measure | 0–1 |
| Tooltips | `tooltipFields` | Measure | 0–9 |

Required initial bindings: `sourceNodes` AND `targetNodes`.

[Minimal binding template](../../assets/examples/bubble/binding-template.json) uses illustrative model names; apply the [shared binding contract](../shared/authoring.md#bind-and-format) to the actual model.

## Acceptance

Apply [point-chart review](../shared/point-chart-review.md) for decision regions, meaningful thresholds, effective axis formatting, marker density and legend consistency.

Check X/Y aggregation and point count, smallest/largest bubble sizes and size legend meaning. Marker Size is not a required field in current official documentation.

Apply the [shared acceptance and correction gate](../shared/authoring.md#design-and-formatting-correction-gate) to the configuration and checks in this guide.
