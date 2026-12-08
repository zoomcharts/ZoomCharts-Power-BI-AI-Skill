# Opt-in Donut center KPI and target comparisons

Use only requested auxiliary roles; the standard preset keeps the center empty. Use the semantic-model workflow before creating or changing DAX, reusing existing measures where suitable.

## Binding and verified formatting

| Role | Content | Maximum |
|---|---|---|
| kpiValue | Explicit numeric measure for the requested center KPI | 1 |
| kpiContent | Text measure for the center label, blank-safe in the plotted measure's context | 1 |
| referenceValue | Numeric comparison measure, e.g. target or previous period at the intended slice grain | 1 |

All are package Measure-kind roles; `kpiContent` accepts text. Bind projections as `field.Measure` with sibling `queryRef`/`nativeQueryRef`, using the actual target table and measure names. Keep required Category and Values bindings. Reference Value is not a second Values series: verify comparison grain, period, aggregation and missing-target behavior. It can expose change/difference labels and indicator legend settings, which must be reviewed separately from category labels/legend.

When a center KPI is requested, explicitly set `visual.objects.kpiCard` numeric bold, using this verified boolean property:

```json
{"kpiCard":[{"properties":{"kpiValueFontStyleBold":{"expr":{"Literal":{"Value":"true"}}}}}]}
```

`kpiCardLabelFontStyleBold` controls the text label separately; it is not a substitute for numeric bold. Verified optional numeric properties include `kpiValueFontSize`, `kpiValueFontFamily`, `kpiValueFontColor`, `kpiValueDisplayUnits`, `decimals`, and `kpiValueBlankText`. There is no verified `kpiCard.show`; use requested bindings rather than inventing it. Resolve size/units/family against report typography and verify that the numeric value actually renders bold. This bold requirement and these properties apply only to the Donut center KPI. Native KPI cards follow the report design, without a bold requirement from this skill; retain [shared numeric semantics](../../shared/feature-review.md#numeric-kpis-and-comparisons).

## Target comparison semantics

For a sales-versus-target relative comparison, use `labels.changeValueMode='valueRelative'`: it compares the actual Sales value with the bound reference/target value. `percentageRelative` compares category shares of their respective totals instead; it is not an interchangeable sales-attainment mode. Use it only when comparing shares is the intended question. Do not infer semantics from a percent sign: a relative comparison of actual values can also be displayed as a percentage. Verify labels against the actual Sales and Target measures at the intended category/filter grain, including missing/zero targets; do not invent an unverified calculation or silently change measures to match the appearance.

## Scaling and proportionality

Follow [shared scaling and comparison semantics](../../shared/feature-review.md#numeric-kpis-and-comparisons). Donut uses `kpiValueDisplayUnits`; its declared enum includes auto, empty string, K, M, bn and T. `none` is not the same as empty string.

Choose hole size, numeric weight, label size and padding against the donut, native cards and whole-page typography. There is no universal accepted font/radius combination. Review change-indicator legend text and markers independently from the category legend, keeping variance markers grouped with their meaning.

## Comparison legends in limited space

When change indicators need an explanatory legend, prefer category names in outside slice labels and hide the separate category legend. Retain slice values and shares. Treat the indicator legend as an independent encoding; category identification alone does not explain its symbols. Preserve an intentional alternative only when it improves category coverage/accessibility or was explicitly selected, and verify the combined layout.

Use the declared `indicatorLegend.negativeText`, `noChangeText` and `positiveText` controls to shorten wording before shrinking text or the ring. For an actual-versus-target comparison, examples are **Below Target**, **Equal to Target**, **Above Target**. For a prior-period comparison, use wording appropriate to that reference instead. Verify direction, equality/tolerance, units and whether higher values are beneficial; positive change does not universally mean a favorable result. Keep the benchmark clear in the title or accessible context, and retain all applicable statuses.

At intended page size, check that the legend fits without clipping, every slice remains identified, values/shares remain legible and the ring has useful space. Repeat at relevant child and filtered states, including small slices and long names. If a category legend is needed instead, apply the shared [one-row legend and navigation checks](../../shared/required-behavior.md#donut-category-identification). Explicit supported settings are configuration evidence; inspect the saved runtime result before accepting the outcome.

## Context and blanks

Apply [shared context and blank-handling checks](../../shared/feature-review.md#filter-context-auxiliary-fields-and-blanks) to Donut's `kpiValue`, `kpiContent` and `referenceValue`. Verify the requested center context at root, child, selection and reset states before relying on a displayed total.

Example measure patterns (replace the illustrative existing measures with verified target-model measures):

```dax
Donut KPI Value = [Sales Amount]

Donut KPI Label =
VAR PlottedValue = [Sales Amount]
RETURN IF ( ISBLANK ( PlottedValue ), BLANK (), "Sales" )

Donut Reference =
VAR PlottedValue = [Sales Amount]
RETURN IF ( ISBLANK ( PlottedValue ), BLANK (), [Sales Target] )
```

Bind these to `kpiValue`, `kpiContent`, `referenceValue` respectively; Values still uses the plotted numeric measure. Gate text labels on the actual plotted Values measure in the same category/filter context, not an unrelated nonblank grand total. Preserve genuine zero sales: `ISBLANK` distinguishes blank from zero; do not replace the gate with a loose zero comparison or coerce every blank to zero. A target-only/no-sales reporting requirement may intentionally need different row retention; model that deliberately and record it rather than applying this gate blindly. Inspect any other auxiliary measures that may keep blank categories alive.

Verify rows and values with/without auxiliary bindings at baseline, child levels, blank-sales contexts, zero-sales contexts, missing targets and report filters. Confirm that KPI totals and reference comparisons have the intended context, and that change indicators/legends do not introduce hidden layout loss. Suppressed category labels and unexpected retained groups are separate checks.

The optional [Donut profile validation](validation.md) documents its feature flags. Those flags select optional checks in the current mixed-product validator and do not grant task permission.

References: [SUMMARIZECOLUMNS](https://learn.microsoft.com/en-us/dax/summarizecolumns-function-dax) and [ISBLANK](https://learn.microsoft.com/en-us/dax/isblank-function-dax) explain model semantics; they do not establish rendered behavior in a report.
