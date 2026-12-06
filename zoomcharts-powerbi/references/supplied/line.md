# Line supplied reference

Use the user-supplied **Drill Down Line PRO AI Reference.docx**, snapshot **23 November 2026**, for Line behavior explanations. Its 293 entries (293 with explanatory text) are imported into the [documentation corpus](../documentation/line.jsonl), with setting paths, hyperlinks and 2 complete tables. See the [source index](../documentation/line.md) and [provenance](line.json).

Use the [shared source rules](../shared/supplied-references.md) and [lookup procedure](../shared/documentation.md#find-and-read-relevant-articles). The lookup slug is `line`. For verified bindings and authoring defaults, use the [line authoring guide](../visuals/line.md).

## Product overview from the document

Drill Down Line PRO displays up to 25 numerical series as lines across categories. Category defines the X-axis and drill-down hierarchy, while each Series field supplies a numerical measure positioned on the Y-axis. Lines, markers, labels, axes, thresholds, and series-specific formatting can be customized.

## Relationships described by the document

The following are supplied product claims, not runtime acceptance or new authoring defaults.

- Add Category columns from the highest hierarchy level to the lowest. Each Series field holds one numerical measure; the visual supports up to 25 series.
- Use Series > Apply Settings To to select the default configuration or an individual series. Individual-series settings and default inheritance must be considered before applying conditional formatting or other overrides.
- Line appearance is controlled through Outline Type, Outline Smoothing, Stepped Outline, line width and color, and Outline Marker settings.
- Secondary Y-Axis is disabled by default. Enable it and assign a series through its Value Axis setting. Gridlines belong to the Primary Y-Axis.
- Legend splits series into segments. The Color field supplies data-driven colors. Dynamic Threshold fields supply values and automatically enable the corresponding thresholds.
- Use the product-specific Free vs Paid Fields comparison when checking licensing requirements. Source examples describe configurations rather than universal defaults.

## Source issues and limits

- **Category hierarchy maximum** — source_statements: Category article says 9 levels; paid-fields table says 12 category columns.; package_metadata: The bundled package declares Category maximum 12.. Preserve both source claims and package schema. Verify the target version/report before promising 10–12 levels.
