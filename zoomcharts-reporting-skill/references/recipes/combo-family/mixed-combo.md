# Mixed Combo: amount columns and a percentage line

Use this pattern when a categorical comparison needs two same-unit amount measures as side-by-side columns and a distinct ratio as a line. It is specific to Combo — Filter. Resolve current exact-product metadata before adapting it to another product or variant. A genuine time axis still follows the Timeline/TimeSeries selection rules.

The [binding and formatting template](../../../assets/examples/combo/mixed-columns-line.json) uses synthetic `ExampleModel` fields, not report data. Its roles, property names, literal types and enums are checked against the bundled Combo metadata; that check does not establish a target host's rendering or runtime version. Apply the standard preset to actual bindings first, then merge these feature overrides property-by-property. Do not copy illustrative field names into a real model or replace unrelated formatting wholesale.

## Bindings and units

| Role | Example field | Meaning |
|---|---|---|
| Category | Category → Subcategory → Item | Meaningful ordered drill hierarchy; use only levels supported by the actual data. |
| Values1 | Actual Amount | First column; amount axis. |
| Values2 | Reference Amount | Second column in the same units and filter context; amount axis. |
| Values3 | Margin Ratio | Line; secondary percentage axis. A value of 0.25 means 25%. |
| tooltipContent | Amount Variance; Attainment Ratio | Optional context-correct comparison measures. |

Use distinct measures for these distinct calculations. Actual and reference are comparisons, not additive stack segments. Recompute the ratio from its numerator and denominator at each drill/filter level; do not sum percentages. No categorical Legend split is required for these three measure series; retain a native legend that identifies them. If a View by field parameter is needed, configure it through the semantic-model workflow and verify every alternative separately.

## Series and axes

1. Enable and customize `series1` and `series2`, use `type='columns'`, `display='clustered'` and `valueAxis='primary'`. The template puts both in cluster `c1` with separate stacks `s1` and `s2`, preserving adjacent columns rather than an additive stack.
2. Enable and customize `series3`, use `type='line'` and `valueAxis='secondary'`. Do not copy the columns' explicit stack or cluster assignments to the line. In an existing visual, deliberately remove obsolete `series3.stack`/`cluster` and normalized `seriesDefault.stack3`/`cluster3` overrides when they force the line into an offset column slot. Never invent a null enum to clear a property. Reconcile generated/member selectors if they override these settings.
3. Keep direct series cards and their normalized `seriesDefault` slot properties consistent: type, customization, display and axis. A correct direct setting can be defeated by an old saved slot override.
4. Explicitly show `valueAxis1` on the left with `valueType='numeric'`, and `valueAxis2` on the right with `valueType='percentage'`. Set meaningful amount and ratio titles. Assigning the line to secondary does not by itself establish that its axis is visible. `percentageDecimal='0'` is a string enum, not numeric zero.
5. Choose the ratio range from its actual domain. The template uses automatic range; do not universally force 0–1, since some valid ratios can be negative or exceed 100%. A percent-formatted measure does not replace correct chart-axis formatting. Select value labels by analytical meaning and density under the shared label rule; all three series need not display every value label.

## Saved-render and interaction acceptance

- Confirm two adjacent columns per category and that the line point aligns with the category center rather than one column's offset. Check first, middle and last categories.
- Confirm both axes are visible and correctly labelled: columns read against amounts, line against percentages. Reconcile at least one ratio with the model; check negatives and above-100% values when present.
- Check the native legend and hover content identify the three measures with correct units. Optional variance and attainment must use the same category/filter context.
- Exercise authorized parent → child → leaf drill, drill-up and Reset. Repeat for representative filters and each View by alternative; series types, alignment, axis units and useful labels must persist.
- Inspect the settled saved page at normal viewing size. Metadata validation, correct model results and a populated root chart are separate evidence and cannot substitute for these appearance/interaction checks.
