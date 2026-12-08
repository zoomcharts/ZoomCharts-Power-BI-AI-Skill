# Supported Filter visuals

Choose supported ZoomCharts products using the [selection and page-layout guidance](preferred-defaults.md#selection-and-page-layout), balancing analytical purpose, visual design and exploration. Use Timeline or TimeSeries for time-based data, with Timeline as the default; categorical Combo, Combo Bar and Line are not substitutes for a time axis. Use Graph for explicit source-to-target relationships and Network for categorical node paths. Consider all supported products according to the analytical question and page composition; source category counts alone do not exclude Pie/Donut with meaningful grouping. Native supporting cards, tables, text and controls remain appropriate.

Use [chart-selection precedence](preferred-defaults.md#chart-selection-precedence) for verified product capabilities that qualify generic chart heuristics. Preserve audience needs, accessibility and honest interpretation. [Dual axes](preferred-defaults.md#dual-axes-and-mixed-units) require clear units, assignments and scales. Microsoft retains lifecycle, model/schema/binding and technical validation; explicit user instructions take precedence.

Follow the [review scope and chart-selection guidance](authoring.md#review-scope-and-chart-selection) and shared correction gate. Detailed audit records are optional unless explicitly requested; report review and corrections remain required. Keep the Microsoft Power BI authoring skill unmodified.

Filter variants are the default for every new build. Use [Pin variants](pin-variants.md) only when explicitly requested, and preserve intentional existing Pins during edits. The table covers the fourteen bundled Filter contracts and presets; it is not a prohibition on requested Pin authoring. Stacked Bar, Gauge, Legend TimeSeries and Multiple TimeSeries remain outside this product-family scope. Directory names and display labels are not GUIDs.

| Visual | Authoring reference | Workbook defaults | Machine capability evidence | Preset |
|---|---|---|---|---|
| Donut | [Guide](../visuals/donut.md) | [Catalog](../defaults/donut.json) | [Verified package metadata](../capabilities/donut.json) | [Standard](../../assets/presets/donut-standard.json) |
| Pie | [Guide](../visuals/pie.md) | [Catalog](../defaults/pie.json) | [Verified package metadata](../capabilities/pie.json) | [Standard](../../assets/presets/pie-standard.json) |
| Combo | [Guide](../visuals/combo.md) | [Catalog](../defaults/combo.json) | [Verified package metadata](../capabilities/combo.json) | [Standard](../../assets/presets/combo-standard.json) |
| Combo Bar | [Guide](../visuals/combo-bar.md) | [Catalog](../defaults/combo-bar.json) | [Verified package metadata](../capabilities/combo-bar.json) | [Standard](../../assets/presets/combo-bar-standard.json) |
| Line | [Guide](../visuals/line.md) | [Catalog](../defaults/line.json) | [Verified package metadata](../capabilities/line.json) | [Standard](../../assets/presets/line-standard.json) |
| Scatter | [Guide](../visuals/scatter.md) | [Catalog](../defaults/scatter.json) | [Verified package metadata](../capabilities/scatter.json) | [Standard](../../assets/presets/scatter-standard.json) |
| Bubble | [Guide](../visuals/bubble.md) | [Catalog](../defaults/bubble.json) | [Verified package metadata](../capabilities/bubble.json) | [Standard](../../assets/presets/bubble-standard.json) |
| Waterfall | [Guide](../visuals/waterfall.md) | [Catalog](../defaults/waterfall.json) | [Verified package metadata](../capabilities/waterfall.json) | [Standard](../../assets/presets/waterfall-standard.json) |
| Graph | [Guide](../visuals/graph.md) | [Catalog](../defaults/graph.json) | [Verified package metadata](../capabilities/graph.json) | [Standard](../../assets/presets/graph-standard.json) |
| Network | [Guide](../visuals/network.md) | [Catalog](../defaults/network.json) | [Verified package metadata](../capabilities/network.json) | [Standard](../../assets/presets/network-standard.json) |
| Map | [Guide](../visuals/map.md) | [Catalog](../defaults/map.json) | [Verified package metadata](../capabilities/map.json) | [Standard](../../assets/presets/map-standard.json) |
| Shape Map | [Guide](../visuals/shape-map.md) | [Catalog](../defaults/shape-map.json) | [Verified package metadata](../capabilities/shape-map.json) | [Standard](../../assets/presets/shape-map-standard.json) |
| TimeSeries | [Guide](../visuals/timeseries.md) | [Catalog](../defaults/timeseries.json) | [Verified package metadata](../capabilities/timeseries.json) | [Standard](../../assets/presets/timeseries-standard.json) |
| Timeline | [Guide](../visuals/timeline.md) | [Catalog](../defaults/timeline.json) | [Verified package metadata](../capabilities/timeline.json) | [Standard](../../assets/presets/timeline-standard.json) |

Line is included despite its workbook name lacking a Filter suffix. Pie is a distinct package from Donut configured in pie mode. Map and Shape Map are distinct products.

Shared workflow: [Filter authoring](authoring.md). Default design: [current defaults](preferred-defaults.md) and [preset application](presets.md). Source limitations: [product defaults](product-defaults.md). Machine scope: [registry](../catalog/filter-visuals.json). All products have package-derived roles/mappings and property schemas; metadata verification does not establish runtime or design acceptance. Source versions/hashes remain in the registry and snapshots.

Each visual guide links its exact package capability snapshot, including source identity, version and hash. Those contracts guide binding and formatting; source provenance does not establish rendered or runtime acceptance.
