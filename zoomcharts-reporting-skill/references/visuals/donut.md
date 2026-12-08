# Donut — Filter

Read [shared authoring](../shared/authoring.md) and [current defaults](../shared/preferred-defaults.md). Use this product's [standard preset](../../assets/presets/donut-standard.json) through the [preset application rules](../shared/presets.md).

Apply [shared feature checks](../shared/feature-review.md) to supported optional features, using this product's own roles and controls.

For data-shape preparation and independent reconciliation, read [data preparation](../shared/data-preparation.md). For feature discovery, use [preview cards](../shared/feature-cards.md); illustrations do not establish runtime acceptance.

Read [paired visual guidance](../shared/paired-visual-guidance.md) and the counterpart guide before applying this product: the pair shares the complete instruction set, with only documented capability/orientation exceptions.

## Data and hierarchy

Required initial roles: `Category` (1–9 ordered grouping projections) and `Values` (exactly one numeric measure). Optional roles are feature-scoped below.

## Formatting

Follow [formatting and lookup](../shared/authoring.md#formatting-and-lookup) with visual slug `donut` and this product's [schema](../capabilities/donut.json).

## Donut configuration

For this matrix hierarchy omit `active` flags from ordered Category projections; `active:false` on a child can suppress drilling. Do not activate every projection or copy native Cartesian activation rules. Inspect host hierarchy/query configuration separately and verify reachable children when authorized. The GUID contains PieChart, but identifies Donut, not the separate Pie package.

Apply the standard preset by default: empty center, the shared derived-gradient treatment, wrapped outside labels, strict angled connectors, descending value sorting and an Others cutoff. Donut fill uses the same opacity/start/lightness/hue/saturation profile as bars and columns, through its own supported controls. Adjust radius or grouping only under the [preset adjustment policy](../shared/presets.md#apply-a-preset). Review expected versus visible child labels/images and smallest slices at the actual viewport. A wrapping flag alone does not establish that long names fit. Check slice radius, outside-label room, connectors and numeric precision together; tune supported geometry for the panel rather than shrinking all text or adopting one report's radius universally. Do not transfer these settings to other visual families.

Every Donut must retain slice value and percentage labels, even when a category legend is used. Use inline legends where available. Category names may be supplied by the legend, but a legend, tooltip or center KPI cannot replace slice values. At minimum, a Donut without value labels fails acceptance. Inspect the effective global, inside/outside and saved selector settings; solve crowding through supported layout and formatting. See [relationship-report safeguards](../shared/relationship-report-safeguards.md#donut-legends-and-reset-presentation).

Read [Donut feature recipes](../recipes/donut/features.md) for optional imagery, dynamic colors, pie mode, 3D, inside labels and label backgrounds. Read [center KPI/target semantics](../recipes/donut/kpi-targets.md) only when requested. A change-indicator legend is independent of the category legend and needs its own review.

## Slice surfaces and sequential shade order

Authored Donuts should have no visible slice outlines in the neutral, unselected render. Keep label connectors distinct from slice boundaries. The bundled Donut capability snapshot exposes no slice-outline/stroke property: do not invent an outline switch, import one from another product, or assume a container border controls the slices. If an edge remains, diagnose the exact runtime/version, fill/gradient, optional 3D/highlight treatment and selection/hover state through supported settings. Establish the cause before claiming a fix. Preserve native selection feedback and connectors; do not conceal a boundary by disabling required interaction or replacing the chart with an image. An unexplained persistent outline remains an unresolved rendered defect.

When using a sequential shade palette to communicate contribution rank, assign the darkest base shade to the largest displayed slice and progressively lighter shades to smaller slices. Resolve the actual eligible measure, displayed grouping (including Others), descending value order and category-to-shade mapping together. Use a deterministic tie treatment. A gradient within each slice is not a rank-to-shade mapping: verify the base shades at a comparable part of each slice instead of judging a light gradient edge alone.

Use exact supported category selectors or rule-based mechanisms to implement the chosen mapping; do not hand-author internal color caches or assume automatic/derived colors follow value order. Keep names, values, shares, native swatches where present and slice order aligned. When filtering/drilling can change ranks, decide whether shades follow the displayed rank or retain member identity, and verify representative states when authorized. Preserve explicit semantic/category colors where stable identity is required; do not silently replace them with rank shades. State a capability limitation if the requested dynamic mapping cannot be established.

Review gradient, outline-free neutral surfaces, shade order, small-slice contrast and outside-label readability together. Adding a gradient or passing schema validation does not pass this design check. Recheck the whole page after any surface correction.

## Package-verified binding contract

Read [full capabilities](../capabilities/donut.json) for this product's GUID, package version/hash, exact mappings, descriptions and property types. See [metadata and registration](../shared/authoring.md#metadata-and-registration) for source and package-handling rules.

| Display field | Internal role | Kind | Package condition range |
|---|---|---|---|
| Category | `Category` | Grouping | 0–9 |
| Values | `Values` | Measure | 0–1 |
| Color | `RuleColor` | Measure | 0–1 |
| Slice Image | `sliceImage` | Measure | 0–1 |
| KPI Value | `kpiValue` | Measure | 0–1 |
| KPI Label | `kpiContent` | Measure | 0–1 |
| Reference Value | `referenceValue` | Measure | 0–1 |
| Tooltip Content | `tooltipContent` | Measure | 0–no declared max |

Required initial bindings: `Category` AND `Values`.

[Minimal binding template](../../assets/examples/donut/binding-template.json) uses illustrative model names; apply the [shared binding contract](../shared/authoring.md#bind-and-format) to the actual model.

## Acceptance

Apply the [shared acceptance and correction gate](../shared/authoring.md#design-and-formatting-correction-gate) to the configuration and checks in this guide.

For optional preset, hierarchy-evidence and static-color checks in the mixed validator, follow [Donut profile validation](../recipes/donut/validation.md) and [color coverage](../recipes/donut/color-coverage.md).


## Proportionate geometry and redundant category legends

Preserve the confirmed treatment: meaningful parent→child drill where supported by the data, category names in outside labels, balanced donut size and no redundant category legend. Review child and small-slice states. Solve geometry and label-room problems within that treatment; do not silently replace it with a legend-led design or invent a hierarchy merely to claim drilling.

Apply the [compact-control and small-comparison review](../shared/layout-and-readability-review.md#compact-controls-and-complete-small-category-review). When readable outside labels identify each slice, default the duplicate category legend off; retain it only for additional necessary meaning/access, relevant suppressed-label or child-state coverage, or an explicit user request. Independent KPI/change legends are a separate decision. Use explicit resolver show/hide overrides for these cases and verify the native result; do not substitute a static key for a needed native legend.

Choose panel dimensions and radius together with label length, connectors, small slices and drill states. Increase the donut within its usable plot when substantial empty space has no analytical purpose, or reclaim unnecessary panel area. Do not make a tiny donut in a large empty panel pass merely by enabling wrapping or increasing panel height. Preserve existing small-slice, grouping, surface, color identity and hierarchy requirements; no single radius is a universal correction.
