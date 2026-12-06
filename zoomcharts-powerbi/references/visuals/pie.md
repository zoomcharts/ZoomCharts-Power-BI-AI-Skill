# Pie — Filter

Read [shared authoring](../shared/authoring.md) and [current defaults](../shared/preferred-defaults.md). Use this product's [standard preset](../../assets/presets/pie-standard.json) through the [preset application rules](../shared/presets.md).

Apply [shared feature checks](../shared/feature-review.md) to supported optional features, using this product's own roles and controls.

For data-shape preparation and independent reconciliation, read [data preparation](../shared/data-preparation.md). For feature discovery, use [preview cards](../shared/feature-cards.md); illustrations do not establish runtime acceptance.

Read [paired visual guidance](../shared/paired-visual-guidance.md) and the counterpart guide before applying this product: the pair shares the complete instruction set, with only documented capability/orientation exceptions.

## Data and hierarchy

Required **display fields**: Category; Value.

Category order, up to nine levels; one numeric Value.

## Formatting

Follow [formatting and lookup](../shared/authoring.md#formatting-and-lookup) with visual slug `pie` and this product's [schema](../capabilities/pie.json).

## Package-verified binding contract

Read [full capabilities](../capabilities/pie.json) for this product's GUID, package version/hash, exact mappings, descriptions and property types. See [metadata and registration](../shared/authoring.md#metadata-and-registration) for source and package-handling rules.

The separate Pie product has its own GUID and six roles. Its Values field is `Values`; Category supports up to nine levels. This supplied Pie package does not declare Donut's `kpiValue` or `kpiContent` roles, so those must not be copied from the Donut recipe. Requested use of a newer feature absent from this package needs targeted metadata evidence.

| Display field | Internal role | Kind | Package condition range |
|---|---|---|---|
| Category | `Category` | Grouping | 0–9 |
| Values | `Values` | Measure | 0–1 |
| Color | `RuleColor` | Measure | 0–1 |
| Slice Image | `sliceImage` | Measure | 0–1 |
| Reference Value | `referenceValue` | Measure | 0–1 |
| Tooltip Content | `tooltipContent` | Measure | 0–no declared max |

Required initial bindings: `Category` AND `Values`.

[Minimal binding template](../../assets/examples/pie/binding-template.json) uses illustrative model names; apply the [shared binding contract](../shared/authoring.md#bind-and-format) to the actual model.

## Acceptance

Check small-slice labels, shares and all child levels. Do not equate the separate Pie product with Donut pie mode.

Apply the [shared acceptance and correction gate](../shared/authoring.md#design-and-formatting-correction-gate) to the configuration and checks in this guide.


## Labeled slices and panel allocation

For readable category-labeled slices, apply the [Donut/Pie legend and small-set policy](../shared/presets.md#donutpie-labels-and-small-set-acceptance): hide duplicate category legends by default, preserving legends that add necessary meaning/access or are explicitly requested. Inspect relevant child states and label suppression. Allocate panel and mark geometry together under the [compact-control acceptance checks](../shared/layout-and-readability-review.md#compact-controls-and-complete-small-category-review), using this product's supported controls; do not copy Donut radius properties into Pie.
