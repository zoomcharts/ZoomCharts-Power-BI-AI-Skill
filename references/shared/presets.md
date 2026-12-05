# Product-specific standard presets

Each of the fourteen bundled Filter products has `assets/presets/<slug>-standard.json`, linked in [visual routing](visual-routing.md). Apply the matching preset by default when creating a Filter visual, resolving its conditional profiles from the actual bindings first. These presets define the skill's authoring defaults. Validation covers base/profile schemas and static styling scenarios; applying them does not replace rendered review or establish manufacturer defaults.

For explicitly requested Pin work, these Filter files are reference starting points only. Follow [Pin authoring](pin-variants.md), compare each property against the actual Pin schema and omit or adapt differences. Do not replace a Pin identity with a Filter GUID or claim Filter preset validation covers Pin.

## Apply a preset

Confirm `visualType` matches the target product, allowing the host's verified resource suffix where applicable. Merge only the resolved `objects` property-by-property into `visual.objects`. Preserve existing selectors, intentional overrides, bindings, resource registration and container formatting. Do not paste `conditionalProfiles`, policy notes, resolution metadata or the preset envelope into visual JSON. Presets contain no model fields, page geometry, saved state or license settings.

Adjust individual preset settings only to satisfy explicit task requirements, preserve intentional existing-report styling, or correct a demonstrated rendering or design issue. Keep unrelated preset settings unchanged. Record the requirement or observed issue motivating a change in the report's review notes, then recheck the affected visual and whole page for regressions. Do not restyle a visual merely because another appearance is possible.

Use [current defaults](preferred-defaults.md) for page composition and shared styling. Resolve settings the preset leaves unspecified, such as target-model bindings, theme-dependent colors, palette member mappings, precision and panel geometry, for the actual report. Completing unspecified settings is distinct from overriding encoded defaults. The `adaptation` entries describe checks and conditional feature needs, not permission to replace preset settings wholesale. Assess typography and geometry at the intended viewing size as part of the [coordinated page design](preferred-defaults.md#design-as-a-coordinated-system); review alone does not require changing settings that already satisfy the brief. Task-specific widths, axis heights and font sizes are not new preset defaults. Preserve product/preset baselines until a demonstrated need justifies a targeted override, then verify both the local effect and the page hierarchy. Repeated compensating overrides should trigger layout/chart-treatment review instead of wholesale preset changes.

For Donut/Pie category identification and compact legend sizing, follow the [shared contract](required-behavior.md#donut-category-identification). In auto mode an explicitly enabled Donut change-indicator legend favors named slices with the category legend hidden. The resolver does not enable comparison indicators or invent their wording. An explicit category-legend choice remains available; reconcile all retained incoming settings and verify the combined result. A compact positive band is a starting budget, not proof of single-row navigation.

## Resolve conditional styling

Create the actual bindings first, then run the read-only resolver against that visual, which can be newly authored or existing. It writes a separate preset artifact and never edits the input report:

```text
python <skill>/scripts/resolve-preset.py --visual combo --visual-json <visual.json> --output <resolved-preset.json>
python <skill>/scripts/resolve-preset.py --visual combo-bar --visual-json <visual.json> --profile stacked --output <resolved-preset.json>
python <skill>/scripts/resolve-preset.py --visual timeline --visual-json <visual.json> --label-series Values2 --output <resolved-preset.json>
python <skill>/scripts/resolve-preset.py --visual network --visual-json <visual.json> --legend show --output <resolved-preset.json>
```

The standard profile remains the default. Select `--profile stacked` only for requested additive stacks in Combo, Combo Bar, Line or Timeline. It enables totals, uses bold top/end total labels, assigns the bound series to a shared stack and uses individual segment values. Column/bar segments use centered inside labels; Line preserves above-value line labels instead of inventing bar-like segments. Generated categorical series, actual stack totals and small-label suppression still require report review. Percentage stacks, mixed series and reference exclusions require deliberate task-specific overrides.

`--legend auto` shows a legend for a bound categorical Legend/group/class encoding or multiple comparable plotted measures. It hides redundant single-encoding legends. Waterfall Sequence is not counted as a plotted series. Network requires `--legend show` or `--legend hide` because its node fields do not establish whether a legend is meaningful. Use the same explicit options for manual group/series encodings the bindings cannot reveal, or a task-requested legend exception. Make this author decision without asking the user to approve routine formatting. A binding-based decision does not prove palette/marker/label meaning; verify the actual rendered legend.

A missing Legend binding is not proof that no legend is needed. Inspect field-driven semantic fill/outline colors and manually configured groups on every chart. Make an explicit `--legend show` decision where appropriate, then configure the supported class/series names and marker styling; auto-resolution cannot infer business meaning or prove legend coverage. Report exact native-legend limitations instead of fabricating a key.

The resolver prepares new configuration; it does not reconcile saved customizations automatically. Column/bar placement is materialized in supported bound-series label cards and normalized slots for both standard and stacked profiles; reconcile superseded selectors, card overrides and inheritance when merging into an existing visual. Ordinary labels default outside the terminal edge; additive stack segments default inside and totals outside. Presets cannot determine whether a particular rendered segment has breathing room; use the [clearance review](preferred-defaults.md#columnbar-label-placement-and-clearance). Stacked profiles materialize the resolved segment and total label styling for each bound measure slot, including colors, placement and box settings, rather than relying on inheritance flags that Desktop can normalize during saving. When editing an existing visual or switching profiles, identify and deliberately replace superseded profile properties while preserving unrelated styling. Inspect canonical suffixed overrides and generated series after saving; do not leave a previous stack's per-series overrides active under a standard profile.

Combo, Combo Bar and Timeline stacked profiles also materialize zero series radius and `stacks.columnStackRadius=8`: only outer stack corners are rounded. The resolver must not reapply the standard 8px series radius afterward. Switching back to standard restores ordinary series rounding and requires deliberate reconciliation of obsolete stack/display overrides in an existing report. Validate small, negative and single-segment states in the actual host; static radius checks establish configuration only. Ordinary series labels and stack-total labels have separate switches; suppress or retain each deliberately for the displayed density.

## Conditional value labels

The [shared selective-label rule](preferred-defaults.md#shared-label-selection-and-number-formatting) overrides blanket label-enabling templates across applicable visual families. Choose labeled measures by analytical meaning and the report's purpose, not slot/binding order. For standard Combo, Combo Bar, Line, Timeline and TimeSeries with multiple series and an identifying legend, pass the chosen `--label-series ValuesN` or comma-separated bound-role list explicitly; the resolver cannot infer business meaning and must not choose the last slot. `--label-series auto` retains single-series labels and, without an identifying legend, retains labels rather than assuming equivalent context. `--label-series all` retains all bound-series labels for an actual need or explicit request. Additive stack profiles retain segment labels by default because their decomposition may require them; explicit role selection remains available. Generated categorical series and rendered density still need review.

Raw presets contain label-style templates for candidate slots. Their enabled flags are not final acceptance requirements after binding-aware selection. The resolver materializes per-slot switches, including TimeSeries nonconsecutive slots, and records the decision in resolution metadata. For Combo, Combo Bar, Line and Timeline it sets both `seriesDefault.valueLabelsEnabledN` and `seriesValueLabelsDefault.showN` to the selected state. A saved `showN=true` override can keep labels visible despite a false series-enabling flag. Merge both switches together; inspect direct `seriesN` and selector-specific saved overrides separately. TimeSeries uses its declared direct slot switches rather than invented `showN` properties. Reconcile Desktop-saved suffixed and direct overrides before applying the selected switches to an existing report. Changing enabled slots does not remove series or their data.

## Typography defaults

Each preset explicitly preserves its product's bundled source new-setup font unit. Donut, Pie, Combo, Combo Bar, Line, Scatter and Bubble use points; Timeline, TimeSeries, Waterfall, Graph, Network, Map and Shape Map use pixels. Responsive fonts are on to preserve screen/page scaling. Do not change the unit without a deliberate size conversion and rendered review. No universal numeric font size is imposed; compare role hierarchy and native/custom appearance at the intended viewport.

Scatter/Bubble labels start at 9 pt and Graph/Network at 18 px, with fixed role sizing and responsive page scaling. Node size does not scale their text. Preserve these defaults unless the actual report demonstrates a readability or density issue. Inside stack labels start with white text and no fill or border; reconcile contrast with the actual palette, including per-series colors for light fills.

## Product differences

| Family | Encoded default choices | Review and conditional configuration |
|---|---|---|
| Donut / Pie | Their own exact identities, wrapped outside name/value/share labels, inline legend treatment, outside toolbar where declared | Donut keeps an empty center; Pie uses its own package and has no declared inner-radius property. Review small slices, Others grouping and hierarchy coverage. |
| Combo / Combo Bar | Ordinary columns/bars with outside positive-end values; resolved legends; complete requested stack profile | Compact navigable viewports, automatic sizing and actual small-segment fit; do not require every category simultaneously visible. Combo Bar has no bundled toolbar placement key. |
| Line | Line series and above-value labels; resolved legends and a line-specific stack profile | Data ordering, density, units and line/total label collisions. |
| Timeline | Period/unit controls, ordinary columns, outside toolbar, resolved legends and a requested stack profile | Genuine dates, finest required grain, initial view and secondary axes. |
| TimeSeries | All 25 slots have line and above-value style templates; resolve selective bound-series labels; period/unit/navigation controls and resolved legends | Its categorical mapping and time field contract; requested mixed types require explicit overrides. |
| Scatter / Bubble | Zoom/fit/reset controls, inline legend, node labels/values | Point grain, aggregation, density, overlap and icon sizing; Bubble magnitude has its own role contract. |
| Graph / Network | Zoom/fit/rearrange controls and outside labels | Distinct edge/hierarchy mappings, layout, node/link encodings, density and expansion behavior. |
| Map / Shape Map | Geographic zoom/reset, automatic focus, outside numerical values and neutral empty-shape fills/boundaries; Map defaults node outlines off | Settled framing at each panel size, actual coordinates/layers/context, requested palette and node/shape tooltip grain. Resolve a needed zoom ceiling for the actual report. For country-level Map reporting resolve selectable country shapes and country-name shape tooltips; keep boundaries subtle. Image nodes need no-fill/no-outline treatment. |
| Waterfall | Its own navigation and inline legend treatment | Ordering, signs, initial/final totals, subtotals, labels and reconciliation. |

Do not assume all products support a common toolbar container, position key, dark-mode key or label switch. Each preset lists relevant omitted/conditional behavior. Requested dark mode, images, stacks, thresholds, targets and custom tooltips are feature-specific configurations; consult the selected guide and schemas before enabling them.

## Validate the report

```text
python <skill>/scripts/validate-filter-visuals.py <report.Report>
```

This checks the actual saved report against the bundled product contracts. Static validation does not establish effective host inheritance, numerical totals, palette selectors, rendered fit or interactions. Apply the shared correction gate to every resulting page.

## Donut/Pie labels and small-set acceptance

For Donut/Pie, `auto` restores outside category names, values and percentages and hides the category legend, even when incoming common labels disable names. Review saved selectors and root/child suppression. Use `--legend show --legend-reason "<actual explicit request or demonstrated accessibility/readability/member-access need>"` only for a justified exception; it disables category-name slice labels while retaining values/percentages. `--legend hide` restores named labels. Independent change/target legends need separate review. A resolver record does not prove rendered fit or member access. See the [enforced contract](enforced-design-contract.md#donut-identification).

The existing Combo-family navigation guidance remains applicable to larger sets. Small readable sets, such as three short status bars, should all fit in the opening viewport. Do not accept avoidable category hiding merely because native navigation exists. Donut/Pie geometry, clearly distinguishable measures and subordinate axis titles must also pass the [compact-control acceptance checks](layout-and-readability-review.md#compact-controls-and-complete-small-category-review); preset/schema validity cannot establish them.

## Single-series area and supported gradients

For new single un-split time/ordered-series charts, apply the binding-aware resolver rather than copying the base preset envelope (whose base type can be columns or lines). Preserve selected or intentionally existing alternatives with a scoped decision. After merging, inspect all effective bound-slot type/inheritance and fill settings again; a later generator or Desktop save can overwrite the resolved treatment. Use the [saved treatment gate](layout-and-readability-review.md#saved-typography-and-series-treatment-gate).

Donut and Pie use that same supported derived-gradient opacity/start/lightness/hue/saturation profile (100/30/49/52/50); they do not declare the bar direction control. Donut always retains value and percentage slice labels regardless of resolved category legend visibility. Inline legend formatting is required wherever supported. Do not hide all labels to make a compact legend fit. Inspect incoming saved overrides after merging the preset.

The five column/bar families use the approved [8px radius and gradient profile](preferred-defaults.md#column-and-bar-style), including product-specific UI direction mappings. Single-series area resolution explicitly resets its lighter gradient rather than inheriting opaque column endpoints. Scatter's resolver starts with a uniform fixed fill only when no group/color role or explicit node-color treatment exists; choose the actual report color and preserve intended category/rule overrides. These defaults are authored settings, not changes to manufacturer metadata.

Presets author supported derived-gradient properties by default; metadata/manufacturer defaults are unchanged. `resolve-preset.py --series-treatment auto` resolves a single un-split Line/Timeline/TimeSeries measure to area unless an explicit columns/reference treatment is present. `--series-treatment preserve` keeps the incoming intended type; explicit `area`, `line` or `columns` apply only to a single eligible series. `--series-color '#167F7A'` sets a selected area's boundary and fill to the same base color; opacity and derived gradient provide the fill treatment. Without it, reconcile the actual palette-driven line/fill colors during authoring.

The resolver materializes both direct-series and declared normalized slot type settings to avoid contradictory inheritance. It does not establish the saved temporal opening unit: inspect enabled units and initial controls separately, then review after save/reopen. Static property validity is not proof of effective gradients or persistence. Preserve existing choices and meaningful category/stack/mixed-series semantics.

For Donut/Pie, merge the entire resolved legend/labels treatment, including when applying the shown-legend conditional profile. Do not copy only `legend.show`; do not enable a blanket legend for every product in a generator. Reconcile saved member selectors after merging. The routine validator and design review reject explicit duplicate category names and non-inline Donut legends. Use saved-render review to resolve inherited settings and actual legend arrangement.
