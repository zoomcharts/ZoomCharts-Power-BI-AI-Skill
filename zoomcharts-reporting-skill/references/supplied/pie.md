# Pie supplied reference

Use the user-supplied **Drill Down Pie PRO AI Reference.docx**, snapshot **23 November 2026**, for Pie behavior explanations. Its 132 entries (132 with explanatory text) are imported into the [documentation corpus](../documentation/pie.jsonl), with setting paths, hyperlinks and 2 complete tables. See the [source index](../documentation/pie.md) and [provenance](pie.json).

Use the [shared source rules](../shared/supplied-references.md) and [lookup procedure](../shared/documentation.md#find-and-read-relevant-articles). The lookup slug is `pie`. For verified bindings and authoring defaults, use the [pie authoring guide](../visuals/pie.md).

## Product overview from the document

Drill Down Pie PRO displays categorical data as pie slices. Category defines the grouping and a drill-down hierarchy of up to nine levels; Value supplies one numerical field for slice sizing. The visual supports full pie and half pie layouts, with optional slice colors, images, reference comparisons, and tooltip content.

## Relationships described by the document

The following are supplied product claims, not runtime acceptance or new authoring defaults.

- A chart requires Category and Value. Add Category columns from the broadest to the most detailed level. Only one numerical field can be assigned to Value at a time; its documentation specifies positive integers.
- Outer Radius controls chart size. Enable Half Pie for a semicircle. The 3D Mode toggle adds an emboss and shadow effect.
- Reference Value enables per-slice benchmark comparisons and is required for the Indicator Legend. Change labels can display absolute or percentage differences.
- Indicator Legend markers and change indicators in chart labels share marker settings. A label type cannot be enabled inside and outside the chart at the same time.
- The Color field supplies data-driven slice colors and makes manual Category Colors unavailable. Base Fill Color can also override category colors. Slice Image requires Base64 image data as a Data URI.
- Free Mode restricts fields and customization. The detailed licensing comparison appears at the end of this reference.

## Source issues and limits

- **Values numeric domain** — source_statement: The Values article specifies positive integers.; package_metadata: A Measure-kind Values role does not by itself establish an integer-only runtime requirement.. Retain the source condition. Do not add an integer-only validator or claim decimal/negative support without target-version evidence.

The separate Pie product and Donut configured with Inner Radius 0 have different identities. Do not copy Donut KPI roles into Pie or treat a supplied example as approval to fill the Donut center. Apply the [current authoring defaults](../shared/preferred-defaults.md) for color, labels and toolbars, subject to current task requirements and intentional existing-report choices.
