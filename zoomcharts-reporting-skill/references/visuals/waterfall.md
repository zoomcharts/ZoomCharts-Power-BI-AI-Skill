# Waterfall — Filter

Read [shared authoring](../shared/authoring.md) and [current defaults](../shared/preferred-defaults.md). Use this product's [standard preset](../../assets/presets/waterfall-standard.json) through the [preset application rules](../shared/presets.md).

Apply [shared feature checks](../shared/feature-review.md) to supported optional features, using this product's own roles and controls.

For data-shape preparation and independent reconciliation, read [data preparation](../shared/data-preparation.md). For feature discovery, use [preview cards](../shared/feature-cards.md); illustrations do not establish runtime acceptance.

## Data and hierarchy

Required **display fields**: Category; Change.

Category groups the changes. Resolve optional Total and Sequence fields deliberately; preserve meaningful business sequence.

## Supplied and generated totals

Trace each total's origin before interpreting automatic-total settings. The optional Total role can supply explicit values at category rows, while automatic calculation supplies totals/subtotals under the selected mode when required by the exact package's rules. The number of visible totals therefore does not by itself establish that automatic mode must be All.

In the verified 1.12.122 combined settings, `changeTotal.subTotalMode2` describes calculation when totals are not provided, and `changeTotal.totalCategoryName2` names a generated total category. Explicitly supplied endpoint categories can retain their Category field names instead. These are scoped package semantics: resolve equivalent controls and precedence from the target package rather than copy keys or assume every version behaves identically.

Acceptance: trace every visible opening/subtotal/closing bar to its supplied Total value or generation rule; verify its category label, sequence and reconciliation. A configured generated name need not appear when that generated category is not used. Do not switch to All or rename data categories solely to make the formatting pane resemble the visible bar count.

## Bridge meaning and color

Define and independently reconcile the bridge equation before choosing signs, totals or colors. Opening balance + signed contributions = closing balance; subtotals must represent the intended accumulated state rather than add it twice. State the units, period, population and meaning of the closing total. Identify the opening and closing measures by their business names before building the bridge. Both endpoints must be explicit, correctly labelled in-chart totals, with values that reconcile independently; a header card or an unnamed automatic total does not establish endpoint coverage.

The closing measure must answer the intended question, not merely complete an arithmetic sequence. For a budget-change bridge, distinguish opening budget, signed budget adjustments and closing budget. For a budget-consumption bridge, distinguish budget, costs and remaining headroom. Remaining headroom or a funding gap is not automatically a substitute for a requested closing budget. If the brief leaves the bridge question open, choose and clearly name a useful interpretation; do not label one measure as another. These examples do not require budget endpoints for unrelated bridges.

Choose signs to express that equation and colors to express business favorability. A positive cost increase can be adverse/red; a negative cost saving can be favorable/green. Alternatively, a headroom bridge can show opening budget minus category costs = remaining budget, with a negative closing balance indicating a funding gap. Do not merely negate overrun and label the result forecast cost. These are alternative analytical meanings, not mandatory budget templates. Use neutral opening/total colors where appropriate, and explain any status-colored total. Make labels/tooltips and legend meaning agree with the chosen equation.

## Complete-bridge visibility

Default to fitting the complete bridge in one screen at the intended page scale, with opening balance, required subtotals, all contributing categories and closing total visible together. Total/subtotal context is essential; a header KPI does not automatically replace an offscreen in-chart total. Use meaningful grouping, supported spacing/wrapping and suitable panel allocation before navigation or tiny text. Preserve eligible contributions and reconciliation when grouping.

Only unusually large category counts justify a navigable detailed bridge or another disclosed treatment. Prefer a reconciled summary bridge with an appropriate detail path when it preserves the question. Keep totals/subtotals visible where supported and explain any unavoidable visibility limitation. Check total labels, connectors, order and readable mark widths at whole-page scale; do not apply the ordinary bar-chart navigation default automatically.

## Meaningful drill coverage

Choose hierarchy levels with meaningful parent-child relationships at the measure's actual grain. Avoid unrelated categories that create cross-products or mostly empty child states. Check representative parents against independent expected child members and reconcile their contribution totals. Exclude out-of-scope/no-data members using supported filtering and blank-aware measures; auxiliary labels, tooltips and sequence measures must not keep otherwise empty rows alive. Preserve genuine zero contributions when analytically meaningful; blank and zero are different.

Inspect child category counts, visible values, opening/subtotal/closing context and reset under representative filters when interaction is authorized. If a proposed hierarchy mainly exposes empty categories, revise the hierarchy/category or omit an unhelpful level rather than calling drill complete from field bindings alone. An observed failing drill remains a failed requirement until corrected or explicitly deferred by the user.

## Formatting

Follow [formatting and lookup](../shared/authoring.md#formatting-and-lookup) with visual slug `waterfall` and this product's [schema](../capabilities/waterfall.json).

The schema keeps the 1.12.115 base contract and an exact-GUID 1.12.122 supplement for `changeTotalValueLabels`. The mixed validator selects the supplement only when the checked snapshot version or explicit saved `license.lastVersionUsed` matches 1.12.122. Saved version metadata selects a configuration schema; it does not prove the runtime version. Other versions or unrecognized groups remain incomplete until their exact metadata is supplied. If Desktop writes an unrecognized combined color group such as `changeTotal`, preserve the saved evidence and obtain matching package metadata before claiming contract validation. Do not invent its schema, copy suffix semantics from a different group without verification, or delete Desktop-authored settings solely to make validation pass. A correct-looking render does not close a metadata coverage gap. Do not copy settings from differently identified Waterfall packages.

In the supplemented group, suffix `1` means positive change, `4` negative change and `2` total. `show1=true` and `valueLabelPosition1='outsideTop'` express the existing positive-change label default in that saved format. Keep negative-change and total placement deliberate. Do not populate both formats with conflicting copies: inspect existing `series1`/`seriesValueLabels1` and `changeTotalValueLabels` settings first, then verify actual rendering. The preset remains based on its declared 1.12.115 contract; no package upgrade is required.

Run `validate-filter-visuals.py <report.Report> --preset standard` to check positive-change label visibility and placement against the authoring default as well as property schemas. Valid but different styling is a review warning, allowing intentional adaptations. Conflicting old/new label settings are warned about even without profile mode. These checks cannot establish visible label coverage, fit, typography or runtime precedence; apply the shared rendered review gate.

## Number formatting

Apply the [shared numeric and comparison checks](../shared/feature-review.md#numeric-kpis-and-comparisons) to the signed changes and their accumulated total. Inspect the value axis and positive-change, negative-change and total labels separately: automatic units can collapse distinct axis ticks into the same text or round a total too coarsely to reconcile it. Resolve units and precision from the actual magnitude and task; do not impose unscaled integers on fractional or large-magnitude measures.

For whole-number values that need exact reconciliation, a supported adaptation is `valueAxis1.displayUnit=''` and `valueAxis1.valueDecimal='0'`, plus `seriesValueLabels1/2/4.displayUnit=''` and `.decimals='0'`. On the verified 1.12.122 saved format, reconcile the corresponding `changeTotalValueLabels.displayUnit1/2/4` and `.decimals1/2/4`. These are string enums, including `'0'`; a numeric `0L` is not equivalent. Inspect the saved format before editing, preserve unrelated settings and check all active label classes after save/reopen. If Desktop migrates settings to the combined group and empties the older properties, validate the combined saved settings; do not restore deprecated copies merely to match the original preset structure. The mixed validator warns about contradictory units or precision between the two formats; it cannot determine suitable precision or tick readability from schema values alone.

Review both the largest and smaller intended panel sizes. Require distinct readable axis values, legible signed change labels, an appropriately precise total, visible connectors, usable plot space and native/custom typography balance. Reconcile the accumulated total against the model and preserve meaningful ordering. A complete root-state styling review does not establish drill, filter or tooltip behavior.

## Package-verified binding contract

Read [full capabilities](../capabilities/waterfall.json) for this product's GUID, package version/hash, exact mappings, descriptions and property types. See [metadata and registration](../shared/authoring.md#metadata-and-registration) for source and package-handling rules.

Category is Grouping role `Category` (up to twelve fields); Change is `Values1`, Total is `Values2`, and Sequence is `Values3`, each maximum one. The mapping also references `breakdown` and `Values4`–`Values12`, which are **not declared dataRoles in this package**. Preserve those raw mapping references as provenance; do not expose them as supported field wells or author them into queryState.

| Display field | Internal role | Kind | Package condition range |
|---|---|---|---|
| Category | `Category` | Grouping | 0–12 |
| Change | `Values1` | Measure | 0–1 |
| Total | `Values2` | Measure | 0–1 |
| Sequence | `Values3` | Measure | 0–1 |
| Comment Marker | `commentMarker` | Measure | 0–1 |
| Comment | `commentMessage` | Measure | 0–1 |
| Dynamic Threshold 1 | `fromThresholdValue` | Measure | 0–1 |
| Dynamic Threshold 2 | `toThresholdValue` | Measure | 0–1 |
| Tooltip Content | `tooltipContent` | Measure | 0–no declared max |

Required initial bindings: `Category` AND `Values1`.

[Minimal binding template](../../assets/examples/waterfall/binding-template.json) uses illustrative model names; apply the [shared binding contract](../shared/authoring.md#bind-and-format) to the actual model.

## Acceptance

Check that the first and last in-chart totals visibly identify the intended opening and closing measures, with readable names and values at whole-page scale. Verify their business meaning as well as arithmetic: a reconciled headroom total fails a closing-budget requirement. Reconcile the bridge equation, signed changes and totals independently. Check business color polarity, complete-bridge fit, subtotal semantics, ordering, nonempty child coverage and reset. Do not apply descending-by-value Donut sorting automatically.

Apply the [shared acceptance and correction gate](../shared/authoring.md#design-and-formatting-correction-gate) to the configuration and checks in this guide.
