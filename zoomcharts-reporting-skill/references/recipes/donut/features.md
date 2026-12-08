# Donut feature recipes

Use optional features when requested or selected by the shared design defaults; do not add unrelated features. Resolve types/enums in [full Donut capabilities](../../capabilities/donut.json) and behavior dependencies in [supplied references](../../shared/supplied-references.md). These are Donut recipes, not shared defaults for other products. Apply the [shared review gate](../../shared/authoring.md#design-and-formatting-correction-gate) throughout.

## Tooltip content and styling

Bind existing fields/measures to `tooltipContent`. For Donut appearance inspect `popup.show=true`, `popup.customizePopup=true` and header/body colors, font sizes, rows, units and decimals. Apply the shared [tooltip design default](../../shared/preferred-defaults.md#controls-and-behavior).

## Dark mode and navigation

For [requested dark mode](../../shared/preferred-defaults.md#controls-and-behavior), Donut uses `darkMode.show=true`. This differs from the toolbar's separate dark-mode control; check connector, legend, control and popup contrast.

Apply the [shared toolbar and breadcrumb defaults](../../shared/preferred-defaults.md#controls-and-behavior) using Donut's supported outside placement and controls. Verify actual controls and plot/label clearance at the relevant drill states. First establish reachable children using [Donut bindings](../../visuals/donut.md); a root Home label does not establish paths or interaction behavior.

## Hierarchy images

Bind `sliceImage` using Donut's declared Base64 image-data contract. Apply [shared image identity and coverage checks](../../shared/feature-review.md#images-and-label-coverage) to the requested hierarchy; inspect Donut slice/image fit at the smallest slices.

## Stable and dynamic colors

Use Donut Category Colors settings for static hierarchy identities, following [shared color coverage](../../shared/feature-review.md#static-and-dynamic-color-coverage). The [Donut color-coverage checks](color-coverage.md) additionally check its Donut-specific record and native-target selector contract.

For requested dynamic colors bind the rule/color-text measure to `RuleColor`. Inspect `fillSettings.useFieldBasedColorAsBaseFill`: direct per-slice colors and derived-base-fill behavior are different encodings. Apply the shared precedence, fallback, tie and blank checks to Donut's actual category-color behavior.

## Coordinated base-fill palette

When the [page color strategy](../../shared/preferred-defaults.md#color-identity-and-legends) calls for a coordinated measure color rather than persistent categorical identities, use Donut's `fillSettings.baseFillColor` as the base from which slice colors are derived. Review separation of adjacent/small slices and child states. Reconcile existing category overrides and `RuleColor` bindings deliberately: they can change the effective encoding. Do not author a color cache or invent a rule measure merely to obtain coordinated shades.

For example, use the same teal base for a ticket-count Donut and Map, with a complementary accent for response-time bars. This example is not a fixed palette. `fillSettings.gradient='derived'` describes a gradient within a slice; it is separate from deriving the slice palette from a base fill. Do not enable gradients solely to obtain related slice colors. If a Color field is bound, inspect `useFieldBasedColorAsBaseFill`, fallback and precedence separately.

## Outside-label backgrounds

Enable only when requested, independently of inside-label placement. The authored starting choice is slice-derived dynamic color and 40% opacity:

```text
labels.dataNameLabelCustomizeBackground=true
labels.dataNameLabelBackgroundColorMode='dynamic'
labels.dataNameLabelBackgroundOpacity=40
```

The manufacturer source opacity is 25; 40 is this skill's configurable authoring choice. Review contrast per slice and adapt padding/rounding. Use corresponding value/share controls only when requested.

## Pie mode 3D and inside labels

Donut pie mode uses `donut.innerRadius=0`; 3D uses `donut.theme3d=true`. Neither converts the identity into the separate Pie product. Verify licensing availability and actual fit without writing license settings.

For inside labels inspect both outside and inside controls; changing placement alone may leave outside text enabled. A schema-supported configuration to adapt is:

```text
labels.show=true; labels.mode='name+value+perc'
labels.ensureBackwardsCompatibility=false
labels.enableDataNameLabel=false; labels.enableValueLabel=false
labels.enablePercentLabel=false; labels.enableChangeLabel=false
labels.enableChangeValueLabel=false; labels.connectorWidth=0
insideLabels.enableDataNameLabel=true; insideLabels.enableValueLabel=true
insideLabels.enablePercentLabel=true; insideLabels.enableCustomInsideOrder=true
insideLabels.dataNameLabelInsideOrder='1'
insideLabels.valueLabelInsideOrder='2'; insideLabels.percentLabelInsideOrder='3'
```

Resolve inside text color, precision, hole/radius and spacing against actual values. Inventory the smallest slice and all requested child labels at the intended viewing size; an enlarged crop cannot establish whole-page fit. Preserve category distinction while correcting clipping; no fixed radius or font size is guaranteed to fit.

## Center KPI and target comparison

Read [KPI/target semantics](kpi-targets.md). Keep numeric emphasis proportionate, variance markers logically grouped and category versus indicator legends independently readable. Bindings, units and blank-safety need model checks; root appearance does not establish selection or zero-target behavior.
