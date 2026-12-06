# Network supplied reference

Use the user-supplied **Drill Down Network PRO AI Reference.docx**, snapshot **23 November 2026**, for Network behavior explanations. Its 148 entries (148 with explanatory text) are imported into the [documentation corpus](../documentation/network.jsonl), with setting paths, hyperlinks and 2 complete tables. See the [source index](../documentation/network.md) and [provenance](network.json).

Use the [shared source rules](../shared/supplied-references.md) and [lookup procedure](../shared/documentation.md#find-and-read-relevant-articles). The lookup slug is `network`. For verified bindings and authoring defaults, use the [network authoring guide](../visuals/network.md).

## Product overview from the document

Drill Down Network PRO generates nodes and links from category-based data. Columns in Nodes define hierarchy levels, and Measure supplies numerical values used for node sizing and optional labels. Node and link styling, layouts, images, category overrides, navigation, and interactions can be customized.

## Relationships described by the document

The following are supplied product claims, not runtime acceptance or new authoring defaults.

- Nodes contains category columns that define hierarchy levels in their field order. Measure accepts one numerical column or measure. The Quickstart describes a category and subcategory plus a value as the basic network configuration.
- Network builds relationships from categories. It does not use Graph PRO's explicit Source Nodes, Target Nodes, and Value data model.
- Nodes (Default Category) establishes defaults. Each column in Nodes has a category-specific settings section; enable its toggle to override the defaults for that hierarchy level.
- Image Field requires Base64 Data URI data and Show Images. The documentation limits image data to 32766 characters and describes first-assigned images being retained when nodes reappear in later rows.
- Initial Mode chooses the initial layout. Layouts in Toolbar determines which layouts users can select. Additional layout controls depend on the enabled layout.
- Highlighting controls whether node selections also apply a report filter. Fit to Screen adjusts the viewport while preserving layout; Rearrange changes node placement; Lock All freezes node positions.
- Use the product-specific Free vs Paid Fields comparison. It documents two Nodes columns in Free Mode and nine with paid features.

## Source issues and limits

No source-ownership or targeted field-limit discrepancy was identified in this import. This is not an exhaustive factual audit or proof that the text matches every package version.
