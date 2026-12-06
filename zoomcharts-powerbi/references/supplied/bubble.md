# Bubble supplied reference

Use the user-supplied **Drill Down Bubble PRO AI Reference.docx**, snapshot **23 November 2026**, for Bubble behavior explanations. Its 219 entries (219 with explanatory text) are imported into the [documentation corpus](../documentation/bubble.jsonl), with setting paths, hyperlinks and 3 complete tables. See the [source index](../documentation/bubble.md) and [provenance](bubble.json).

Use the [shared source rules](../shared/supplied-references.md) and [lookup procedure](../shared/documentation.md#find-and-read-relevant-articles). The lookup slug is `bubble`. For verified bindings and authoring defaults, use the [bubble authoring guide](../visuals/bubble.md).

## Product overview from the document

Drill Down Bubble PRO plots numerical X-Axis and Y-Axis values on a Cartesian coordinate plane. Categories can define a drill-down hierarchy, while Legend groups points independently. Markers, labels, reference thresholds, regression lines, and shaded areas can be customized. The optional Marker Size field sizes markers proportionally from numerical data.

## Relationships described by the document

The following are supplied product claims, not runtime acceptance or new authoring defaults.

- X-Axis and Y-Axis are required. Without Categories or Legend, the values aggregate to one data point. Repeated category values also aggregate their X and Y values.
- Categories defines the drill-down hierarchy and supports field parameters. Legend groups points independently. Used alone, Legend supports one column, up to 100 unique values, and no drill-down.
- Configure Axes Separately creates independent Value Axis X and Value Axis Y settings. Otherwise, Value Axis settings apply to both axes.
- Data Point Group recognizes group1 through group9. Enable the required groups under Customize Groups, then select a group in the relevant Apply Setting To control. Enabled group formatting overrides defaults; Size settings apply globally.
- Data-driven Marker Color and Marker Shape require their Dynamic modes. Marker Image requires Base64 Data URIs and Show Images. Marker Detail Min Size can hide labels and images until a marker is large enough.
- The visual supports up to four horizontal and four vertical thresholds, and eight independently configured shaded areas. Regression lines can represent all points, legend groups, or both.
- Marker Size maps the lowest value to Min Visible Size and the highest to Max Visible Size, with proportional sizing between them. Equal minimum and maximum sizes produce equal-sized markers. This field is optional.

## Source issues and limits

No source-ownership or targeted field-limit discrepancy was identified in this import. This is not an exhaustive factual audit or proof that the text matches every package version.
