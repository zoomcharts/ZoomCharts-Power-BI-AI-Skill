# Combo Bar — Filter

Read [shared authoring](../shared/authoring.md) and [current defaults](../shared/preferred-defaults.md). Use this product's [standard preset](../../assets/presets/combo-bar-standard.json) through the [preset application rules](../shared/presets.md).

Apply [shared feature checks](../shared/feature-review.md) to supported optional features, using this product's own roles and controls.

For data-shape preparation and independent reconciliation, read [data preparation](../shared/data-preparation.md). For feature discovery, use [preview cards](../shared/feature-cards.md); illustrations do not establish runtime acceptance.

Read [paired visual guidance](../shared/paired-visual-guidance.md) and the counterpart guide before applying this product: the pair shares the complete instruction set, with only documented capability/orientation exceptions.

## Data and hierarchy

Required **display fields**: Category; at least one Series (1–25).

Order Category fields parent to child. Each Series field holds one numeric measure.

## Formatting

Follow [formatting and lookup](../shared/authoring.md#formatting-and-lookup) with visual slug `combo-bar` and this product's [schema](../capabilities/combo-bar.json).

## Series configuration

For compact rankings and short comparisons, apply the [compact bar sizing recipe](../recipes/combo-family/compact-bars.md). Compactness is a coordinated mark/spacing/viewport decision, not a single percentage or a universal pixel preset.

Use [Combo/Combo Bar recipes](../recipes/combo-family/series-design.md) for orientation-specific label placement, categorical stacks/clusters, automatic sizing, totals, thresholds, references and colors. Keep a categorical Legend split of one additive measure distinct from a genuinely different-metric comparison. Review generated-series inheritance and any saved suffixed overrides before patching.

## Package-verified binding contract

Read [full capabilities](../capabilities/combo-bar.json) for this product's GUID, package version/hash, exact mappings, descriptions and property types. See [metadata and registration](../shared/authoring.md#metadata-and-registration) for source and package-handling rules.

Category supports up to twelve fields; Series 1–25 map individually to `Values1`–`Values25`. Matrix rows use `Category` and columns use optional `Legend`. The horizontal orientation does not rename its internal roles to native X/Y axis roles.

| Display field | Internal role | Kind | Package condition range |
|---|---|---|---|
| Category | `Category` | Grouping | 0–12 |
| Legend | `Legend` | Grouping | 0–1 |
| Color | `RuleColor` | Measure | 0–1 |
| Series N, N = 1–25 | `ValuesN` | Measure | 0–1 per slot |
| Dynamic Threshold 1 | `fromThresholdValue` | Measure | 0–1 |
| Dynamic Threshold 2 | `toThresholdValue` | Measure | 0–1 |
| Tooltip Content | `tooltipContent` | Measure | 0–no declared max |

Required initial bindings: `Category` AND at least one Series role (`ValuesN`, N = 1–25).

[Minimal binding template](../../assets/examples/combo-bar/binding-template.json) uses illustrative model names; apply the [shared binding contract](../shared/authoring.md#bind-and-format) to the actual model.

## Acceptance

Check category labels on the vertical axis, numeric scales on the horizontal axis, ranking access and child drill states.

Apply the [shared acceptance and correction gate](../shared/authoring.md#design-and-formatting-correction-gate) to the configuration and checks in this guide.

## Column/bar label clearance

For column/bar series, apply [label placement and clearance](../shared/preferred-defaults.md#columnbar-label-placement-and-clearance) and the [saved acceptance checks](../shared/design-safeguards.md#label-and-control-acceptance). Resolve exact-product placement/fit controls and effective bound-series overrides. Review ordinary values, additive totals and smallest segments after allocating chart chrome; suppress optional interior labels without comfortable insets. Preserve this product's line/area semantics and any deliberate comparison treatment.
