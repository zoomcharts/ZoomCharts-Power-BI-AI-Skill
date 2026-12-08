# Graph supplied reference

Use the user-supplied **Drill Down Graph PRO AI Reference.docx**, snapshot **23 November 2026**, for Graph behavior explanations. Its 296 entries (296 with explanatory text) are imported into the [documentation corpus](../documentation/graph.jsonl), with setting paths, hyperlinks and 2 complete tables. See the [source index](../documentation/graph.md) and [provenance](graph.json).

Use the [shared source rules](../shared/supplied-references.md) and [lookup procedure](../shared/documentation.md#find-and-read-relevant-articles). The lookup slug is `graph`. For verified bindings and authoring defaults, use the [graph authoring guide](../visuals/graph.md).

## Product overview from the document

Drill Down Graph PRO visualizes explicit relationships between source and target nodes. A numeric Value supplies relationship values and influences node sizing. Separate source, target, and link fields support detailed styling, tooltips, focus states, categories, auras, and multiple links between the same nodes.

## Relationships described by the document

The following are supplied product claims, not runtime acceptance or new authoring defaults.

- Use Source Nodes and Target Nodes to define relationships. Source node IDs cannot contain spaces; use node-label fields for display names with spaces. Comma-separated IDs allow multiple source or target nodes in a row, sharing that row's values and properties.
- Value influences node size and represents the amount passed from source to target. Value Format controls IN and OUT presentation. Source Node Radius and Target Node Radius can override value-based sizing.
- If a source node appears in multiple rows, only its first occurrence determines source formatting, according to the data-field overview. Consider data order when applying row-level properties.
- Node Category X and Link Category X settings override their default-category settings. Categories are assigned through source, target, and link category-class fields.
- Focus-node fields and Initial Display Mode control the initial visible graph. Expansion level, radius, and direction depend on focus-node configuration. Initial settings establish behavior before toolbar interactions.
- Link ID distinguishes parallel links between the same source and target. Link Defines Layout controls hierarchy inheritance in Hierarchy layout. Matching aura IDs visually group nodes independently of their links; up to nine auras are documented.
- Initial Mode chooses the initial layout; Layouts in Toolbar determines which layouts users can switch to. Card-node options depend on the selected Node Type.

## Source issues and limits

- **Source URL does not belong to this visual** — documentation_path: Formatting Options > Outside Labels > Font Size > Value Prefix; documented_url: https://zoomcharts.com/en/microsoft-power-bi-custom-visuals/documentation/drill-down-timeline-pro/formatting-options/secondary-y-axis/value-affixes/value-prefix/; local_entry_id: docx://graph/8039d4465abf/formatting-options-outside-labels-font-size-value-prefix/. Text retained as supplied under a DOCX-scoped ID. Do not treat this URL as product support or overwrite the other visual. Verify behavior before relying on this entry.
- **Source URL does not belong to this visual** — documentation_path: Formatting Options > Outside Labels > Font Size > Value Suffix; documented_url: https://zoomcharts.com/en/microsoft-power-bi-custom-visuals/documentation/drill-down-timeline-pro/formatting-options/secondary-y-axis/value-affixes/value-suffix/; local_entry_id: docx://graph/8039d4465abf/formatting-options-outside-labels-font-size-value-suffix/. Text retained as supplied under a DOCX-scoped ID. Do not treat this URL as product support or overwrite the other visual. Verify behavior before relying on this entry.
