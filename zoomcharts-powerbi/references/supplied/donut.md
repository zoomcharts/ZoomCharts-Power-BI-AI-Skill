# Donut supplied reference

Use the user-supplied **Drill Down Donut PRO AI Reference.docx**, snapshot **23 November 2026**, for Donut behavior explanations. Its 152 entries (152 with explanatory text) are imported into the [documentation corpus](../documentation/donut.jsonl), with setting paths, hyperlinks and 2 complete tables. See the [source index](../documentation/donut.md) and [provenance](donut.json).

Use the [shared source rules](../shared/supplied-references.md) and [lookup procedure](../shared/documentation.md#find-and-read-relevant-articles). The lookup slug is `donut`. For verified bindings and authoring defaults, use the [donut authoring guide](../visuals/donut.md).

## Product overview from the document

Drill Down Donut PRO displays categorical data as donut slices. Category defines the grouping and a drill-down hierarchy of up to nine levels; Value supplies one numerical field for slice sizing. The visual supports donut, pie, and half donut layouts, with optional slice colors, images, a central KPI card, reference comparisons, and tooltip content.

## Relationships described by the document

The following are supplied product claims, not runtime acceptance or new authoring defaults.

- A chart requires Category and Value. Add Category columns from the broadest to the most detailed level. Only one numerical field can be assigned to Value at a time.
- Set Inner Radius to 0 for a pie chart. Enable Half Donut for a semicircle. The 3D Mode toggle adds an emboss and shadow effect.
- The KPI Card section is available when KPI Value and/or KPI Label is populated. Reference Value enables per-slice benchmark comparisons and is required for the Indicator Legend.
- Indicator Legend markers and change indicators in chart labels share marker settings. A label type cannot be enabled inside and outside the chart at the same time.
- The Color field supplies data-driven slice colors and makes manual Category Colors unavailable. Base Fill Color can also override category colors. Slice Image requires Base64 image data as a Data URI.
- Free Mode restricts fields and customization. The detailed licensing comparison appears at the end of this reference.

## Source issues and limits

- **Source URL does not belong to this visual** — documentation_path: Formatting Options > Outside Labels > Label Visibility Settings > Change/Difference Label; documented_url: https://zoomcharts.com/en/microsoft-power-bi-custom-visuals/documentation/formatting-options/outside-labels/label-visibility-settings/change-difference-label/; local_entry_id: docx://donut/3f58be93bf9f/formatting-options-outside-labels-label-visibility-settings-change-difference-label/. Text retained as supplied under a DOCX-scoped ID. Do not treat this URL as product support or overwrite the other visual. Verify behavior before relying on this entry.

The separate Pie product and Donut configured with Inner Radius 0 have different identities. Do not copy Donut KPI roles into Pie or treat a supplied example as approval to fill the Donut center. Apply the [current authoring defaults](../shared/preferred-defaults.md) for color, labels and toolbars, subject to current task requirements and intentional existing-report choices.
