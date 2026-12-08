# Timeline supplied reference

Use the user-supplied **Drill Down Timeline PRO AI Reference.docx**, snapshot **23 November 2026**, for Timeline behavior explanations. Its 535 entries (535 with explanatory text) are imported into the [documentation corpus](../documentation/timeline.jsonl), with setting paths, hyperlinks and 3 complete tables. See the [source index](../documentation/timeline.md) and [provenance](timeline.json).

Use the [shared source rules](../shared/supplied-references.md) and [lookup procedure](../shared/documentation.md#find-and-read-relevant-articles). The lookup slug is `timeline`. For verified bindings and authoring defaults, use the [timeline authoring guide](../visuals/timeline.md).

## Product overview from the document

Drill Down Timeline PRO visualizes date/time data using a matrix data structure with a configurable date hierarchy. It supports up to 25 numerical series displayed as columns, lines, or areas, with independent series formatting, time navigation, conditional formatting, and report filtering.

## Relationships described by the document

The following are supplied product claims, not runtime acceptance or new authoring defaults.

- Date Hierarchy supplies the drill-down levels. Use the default Power BI hierarchy or custom unit columns named in English using the accepted names documented in this reference.
- Date Value (X-Axis) must be a Date or Date/time column at the smallest time unit in Date Hierarchy. Individual hierarchy components are numbers; the full date column supplies date meaning.
- Each Series field holds one numerical column; up to 25 separate series are supported. Timeline documents full support for DAX measures and calculated columns.
- Display Periods controls the visible time range, whereas Display Units controls granularity and available drill levels. Initial Display Unit and Remember Last Saved Unit determine the initial aggregation level.
- An enabled display-period option is offered only when the data has sufficient granularity. Calendar periods and rolling periods have different boundaries; preserve their exact labels.
- Series Defaults and label defaults establish shared formatting. Series X Configuration and its value-label sections provide individual overrides. Check the inheritance and customization toggles before applying a setting.
- Use As Filter and Filter Trigger work together: filtering can occur only on a time-period selection or on any action. Drill-through requires the dedicated Timeline hierarchy setup described under Data Fields.

## Source issues and limits

No source-ownership or targeted field-limit discrepancy was identified in this import. This is not an exhaustive factual audit or proof that the text matches every package version.
