# Waterfall supplied reference

Use the user-supplied **Drill Down Waterfall PRO AI Reference.docx**, snapshot **23 November 2026**, for Waterfall behavior explanations. Its 344 entries (344 with explanatory text) are imported into the [documentation corpus](../documentation/waterfall.jsonl), with setting paths, hyperlinks and 2 complete tables. See the [source index](../documentation/waterfall.md) and [provenance](waterfall.json).

Use the [shared source rules](../shared/supplied-references.md) and [lookup procedure](../shared/documentation.md#find-and-read-relevant-articles). The lookup slug is `waterfall`. For verified bindings and authoring defaults, use the [waterfall authoring guide](../visuals/waterfall.md).

## Product overview from the document

Drill Down Waterfall PRO shows how positive and negative changes contribute to a running total. Categories define the X-axis and optional drill-down hierarchy. The chart supports calculated or supplied totals, custom column ordering, on-chart comments, thresholds, and separate styling for increases, decreases, and totals.

## Relationships described by the document

The following are supplied product claims, not runtime acceptance or new authoring defaults.

- Category and Change are required. Add multiple Category columns in hierarchy order to enable drill-down. Change contains actual positive or negative changes rather than a running balance.
- Blank Change cells can be treated as calculated subtotal columns when Sub Total Mode is All. The Total field can supply explicit totals, which take priority over calculated values. The Total documentation requires Sequence data for dynamic totals and subtotals.
- Sequence specifies the exact order of changes and totals. Set its aggregation to MIN. Data Sorting is ignored when Sequence is populated; otherwise its documented default is Descending.
- Sub total mode has four options: None hides subtotals and the final total; Total displays only the final total; Last displays only the last subtotal; All displays all subtotals without a final total. Total category name is used when the mode is Total.
- Comment Marker and Comment must both be populated to expose the Comments formatting section. The marker appears on the chart and the comment text appears in a side panel.
- Positive Change Configuration, Negative Change Configuration, and Total Configuration control their column types independently, including labels, fill, outlines, legend and tooltip visibility, and connectors.
- Up to four thresholds are supported. Dynamic Threshold 1 to 2 supplies up to two data-driven values. Label Background and Label Position require Label; Change Arrows requires Threshold Type set to Change.
- Total and subtotal columns cannot be drilled into. Selecting a generated total whose value is absent from the dataset can return BLANK results, according to the interaction documentation.

## Source issues and limits

No source-ownership or targeted field-limit discrepancy was identified in this import. This is not an exhaustive factual audit or proof that the text matches every package version.
