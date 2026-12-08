# TimeSeries supplied reference

Use the user-supplied **Drill Down TimeSeries PRO AI Reference.docx**, snapshot **23 November 2026**, for TimeSeries behavior explanations. Its 306 entries (306 with explanatory text) are imported into the [documentation corpus](../documentation/timeseries.jsonl), with setting paths, hyperlinks and 3 complete tables. See the [source index](../documentation/timeseries.md) and [provenance](timeseries.json).

Use the [shared source rules](../shared/supplied-references.md) and [lookup procedure](../shared/documentation.md#find-and-read-relevant-articles). The lookup slug is `timeseries`. For verified bindings and authoring defaults, use the [timeseries authoring guide](../visuals/timeseries.md).

## Product overview from the document

Drill Down TimeSeries PRO builds a time-based chart from a single Date field and one or more numerical Series fields. It automatically aggregates dates into time units and supports up to 25 series displayed as columns, lines, or areas, with time navigation, stacking, thresholds, and independent formatting.

## Relationships described by the document

The following are supplied product claims, not runtime acceptance or new authoring defaults.

- Add Date as a single field, not a Power BI hierarchical view. The visual automatically creates the time hierarchy from datetime values.
- Each Series field accepts one numerical column, with up to 25 separate series. The documentation describes limited DAX-measure support: using a DAX measure in any series makes the date hierarchy default to its lowest level.
- Use Timeline PRO when custom date hierarchies or full DAX support are required. Do not transfer Timeline's Date Hierarchy and Date Value field requirements to TimeSeries.
- Values enables the time units available as drill-down levels. Initial Display Unit chooses the aggregation level shown on initial report load.
- Series Configuration controls each series independently, including chart type, fill, outline, stacking, and clustering. Primary and Secondary Y-Axis settings control different value ranges.
- Use as Filter controls report filtering; Filter Trigger determines whether filtering occurs only on time selection or on any action. A time-range selection can be resized, cleared, or drilled into.
- Tooltip Date Mode controls date formatting. Manual Date Format uses the documented format tokens and examples. Preserve token case and distinguish tooltip formatting from the date data type.

## Source issues and limits

No source-ownership or targeted field-limit discrepancy was identified in this import. This is not an exhaustive factual audit or proof that the text matches every package version.
