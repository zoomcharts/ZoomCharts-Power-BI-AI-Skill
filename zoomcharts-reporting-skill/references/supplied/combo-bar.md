# Combo Bar supplied reference

Use the user-supplied **Drill Down Combo Bar PRO AI Reference.docx**, snapshot **23 November 2026**, for Combo Bar behavior explanations. Its 320 entries (318 with explanatory text) are imported into the [documentation corpus](../documentation/combo-bar.jsonl), with setting paths, hyperlinks and 2 complete tables. See the [source index](../documentation/combo-bar.md) and [provenance](combo-bar.json).

Use the [shared source rules](../shared/supplied-references.md) and [lookup procedure](../shared/documentation.md#find-and-read-relevant-articles). The lookup slug is `combo-bar`. For verified bindings and authoring defaults, use the [combo-bar authoring guide](../visuals/combo-bar.md).

## Product overview from the document

Drill Down Combo Bar PRO combines up to 25 numerical series in one visual. Series can use horizontal bars, lines, areas, or reference lines, with individual formatting, stacking, clustering, and axis assignment. Category fields define the Y-axis and can form a drill-down hierarchy.

## Relationships described by the document

The following are supplied product claims, not runtime acceptance or new authoring defaults.

- A chart requires Category and at least one numerical Series field. Multiple Category fields define hierarchy levels in order from highest to lowest.
- The optional Legend field splits series into segments. The optional Color field supplies category colors. Dynamic Threshold fields supply data-driven threshold values.
- Use Series > Apply Settings To to select shared default settings or an individual series. Individual customization can require disabling Use Default Settings. Conditional series settings depend on that choice.
- Secondary X-Axis is disabled by default. Enable it, then assign the relevant series through Series > General > Value Axis. Gridlines belong to the Primary X-Axis.
- Threshold controls depend on the selected threshold type and value type. Some controls apply only to area or change thresholds, or only when calculated values are used.
- Free Mode restricts fields and customization. The detailed licensing comparison appears at the end of this reference.

## Source issues and limits

- **Supplied entry has no explanatory body** — documentation_path: Features > Up to 25 Series. Retain as an indexed placeholder; do not invent text or replace an older complete article with an empty entry.
- **Supplied entry has no explanatory body** — documentation_path: Features > Context Menu Support. Retain as an indexed placeholder; do not invent text or replace an older complete article with an empty entry.
- **Category hierarchy maximum** — source_statements: Category article says 9 levels; paid-fields table says 12 category columns.; package_metadata: The bundled package declares Category maximum 12.. Preserve both source claims and package schema. Verify the target version/report before promising 10–12 levels.
