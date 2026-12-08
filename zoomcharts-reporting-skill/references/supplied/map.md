# Map supplied reference

Use the user-supplied **Drill Down Map PRO AI Reference.docx**, snapshot **23 November 2026**, for Map behavior explanations. Its 178 entries (178 with explanatory text) are imported into the [documentation corpus](../documentation/map.jsonl), with setting paths, hyperlinks and 2 complete tables. See the [source index](../documentation/map.md) and [provenance](map.json).

Use the [shared source rules](../shared/supplied-references.md) and [lookup procedure](../shared/documentation.md#find-and-read-relevant-articles). The lookup slug is `map`. For verified bindings and authoring defaults, use the [map authoring guide](../visuals/map.md).

## Product overview from the document

Drill Down Map PRO plots location data using latitude and longitude. Nodes can display values, custom colors, images, categories, and labels; nearby nodes can cluster as the user zooms. Base layers, geographic shape layers, auras, and on-map selection provide additional ways to display and filter data.

## Relationships described by the document

The following are supplied product claims, not runtime acceptance or new authoring defaults.

- Latitude and Longitude must be numerical decimal-degree coordinates. The documentation recommends Don't summarize and the matching Power BI geographic data categories.
- Value defaults to 1 if omitted and normally controls node size. Radius/Size overrides the default sizing mechanism. Category and Value also support pie-chart summaries on clustered nodes.
- Cluster Nodes changes how individual properties are displayed. Global settings override individual name, color, shape, and aura while clustered; nodes regain their own appearance beyond Max Clustering Zoom Level.
- Reference Value reveals Use Reference Value in shape-layer Conditional Formatting. This compares each shape against its own benchmark rather than only the minimum and maximum across shapes.
- Base-layer and shape-layer options depend on the visual variant. The certified Shape Map variant restricts access to external resources; Map PRO and Map PIN have different documented layer capabilities.
- Shape layers can be overlaid and limited by zoom range. Enable a layer to expose its settings; Type determines whether built-in shapes, KML, GeoJSON, or Node Reach controls are available.
- Use As Filter controls report filtering. Node, shape, cluster, and pie tooltips have distinct settings and prerequisites; preserve the full setting path when giving instructions.

## Source issues and limits

- **Source URL does not belong to this visual** — documentation_path: Formatting Options > Node Settings > Label Position > Min Value; documented_url: https://zoomcharts.com/en/microsoft-power-bi-custom-visuals/documentation/drill-down-timeline-pro/formatting-options/secondary-y-axis/custom-value-range/min-value/; local_entry_id: docx://map/d352427a599b/formatting-options-node-settings-label-position-min-value/. Text retained as supplied under a DOCX-scoped ID. Do not treat this URL as product support or overwrite the other visual. Verify behavior before relying on this entry.
- **Source URL does not belong to this visual** — documentation_path: Formatting Options > Node Settings > Label Position > Max Value; documented_url: https://zoomcharts.com/en/microsoft-power-bi-custom-visuals/documentation/drill-down-timeline-pro/formatting-options/secondary-y-axis/custom-value-range/max-value/; local_entry_id: docx://map/d352427a599b/formatting-options-node-settings-label-position-max-value/. Text retained as supplied under a DOCX-scoped ID. Do not treat this URL as product support or overwrite the other visual. Verify behavior before relying on this entry.

Map, Shape Map and Pin layer capabilities are not interchangeable. This supplied Map reference discusses variant differences, but no separate Shape Map document was provided. Preserve the existing [Shape Map restrictions and package contract](../visuals/shape-map.md); do not enable external resources or Pin functionality based on a Map example.
