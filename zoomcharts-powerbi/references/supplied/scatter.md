# Scatter supplied reference

Use the user-supplied **Drill Down Scatter PRO AI Reference.docx**, snapshot **23 November 2026**, for Scatter behavior explanations. Its 219 entries (219 with explanatory text) are imported into the [documentation corpus](../documentation/scatter.jsonl), with setting paths, hyperlinks and 2 complete tables. See the [source index](../documentation/scatter.md) and [provenance](scatter.json).

Use the [shared source rules](../shared/supplied-references.md) and [lookup procedure](../shared/documentation.md#find-and-read-relevant-articles). The lookup slug is `scatter`. For verified bindings and authoring defaults, use the [scatter authoring guide](../visuals/scatter.md).

## Product overview from the document

Drill Down Scatter PRO plots numerical X-Axis and Y-Axis values on a Cartesian coordinate plane. Categories can define a drill-down hierarchy, while Legend groups points independently. Markers, labels, reference thresholds, regression lines, and shaded areas can be customized.

## Relationships described by the document

The following are supplied product claims, not runtime acceptance or new authoring defaults.

- X-Axis and Y-Axis are required. Without Categories or Legend, the values aggregate to one data point. Repeated category values also aggregate their X and Y values.
- Categories defines the drill-down hierarchy and supports field parameters. Legend groups points independently. Used alone, Legend supports one column, up to 100 unique values, and no drill-down.
- Configure Axes Separately creates independent Value Axis X and Value Axis Y settings. Otherwise, Value Axis settings apply to both axes.
- Data Point Group recognizes group1 through group9. Enable the required groups under Customize Groups, then select a group in the relevant Apply Setting To control. Enabled group formatting overrides defaults; Size settings apply globally.
- Data-driven Marker Color and Marker Shape require their Dynamic modes. Marker Image requires Base64 Data URIs and Show Images. Marker Detail Min Size can hide labels and images until a marker is large enough.
- The visual supports up to four horizontal and four vertical thresholds, and eight independently configured shaded areas. Regression lines can represent all points, legend groups, or both.
- Scatter has no Marker Size data field. Its Min Visible Size and Max Visible Size settings control automatic marker sizing and visibility; 0 enables automatic sizing.

## Source issues and limits

No source-ownership or targeted field-limit discrepancy was identified in this import. This is not an exhaustive factual audit or proof that the text matches every package version.
