# Map — Filter

Read [shared authoring](../shared/authoring.md) and [current defaults](../shared/preferred-defaults.md). Use this product's [standard preset](../../assets/presets/map-standard.json) through the [preset application rules](../shared/presets.md).

Apply [shared feature checks](../shared/feature-review.md) to supported optional features, using this product's own roles and controls.

For data-shape preparation and independent reconciliation, read [data preparation](../shared/data-preparation.md). For feature discovery, use [preview cards](../shared/feature-cards.md); illustrations do not establish runtime acceptance.

## Data and hierarchy

Required **display fields**: Latitude; Longitude.

Use numeric geographic coordinates. Value is optional (documented default: 1). Check coordinate ranges and intended aggregation/location grain.

## Formatting

Follow [formatting and lookup](../shared/authoring.md#formatting-and-lookup) with visual slug `map` and this product's [schema](../capabilities/map.json).

## Geographic configuration

During planning, when a meaningful category split remains unresolved, offer category colors and category-specific images/icons among the relevant alternatives, preserving explicit selections/skips/delegation. Prepare stable mappings and a missing-image fallback through [proactive enrichment](../shared/data-preparation.md#proactive-visualization-enrichment); missing images are a preparation condition. Use the exact product's image contract: this Map describes URLs, whereas Shape Map describes Base64. Preparation or preview data URLs do not establish a supported Base64 Map binding; verify runtime support before promising it.

Give geography, dense nodes and labels enough panel space. Frame all required nodes, boundaries and reach extents while preserving surrounding context; no fixed zoom or marker size is prescribed. `baseLayer.initialZoom` is an integer in the bundled schema. Geographic zoom is distinct from categorical drilling.

Classify name/value labels as required or optional before resolving density. When optional labels substantially overlap at the intended opening frame and obscure locations, hide them by default through this product's supported visibility controls; retain full identity and metrics through usable detail or supported zoom-dependent labeling. Inspect the densest region and relevant local zoom rather than prescribing a universal label count or disabling every map's labels. Explicitly required labels remain required: improve layout/framing/styling or resolve the constraint openly. Do not hide labels merely because they might overlap, and do not claim collision-aware or zoom-dependent behavior without product support and runtime evidence. See [saved surface outcomes](../shared/design-safeguards.md#icon-gradient-and-map-surface-outcomes).

Prefer supported `categoryColors.fill` settings for static identities, resolving actual selectors. This is distinct from Combo `dataColors.fill`. Track palette source and dimension/member colors and verify effective rendering, including after save/reopen for a demonstrated persistence issue. Do not hand-author `categoryColorCache`, invent selectors or use static DAX to conceal an unresolved mapping. If a supported UI color edit fails to persist, a temporary-color then intended-color edit can be investigated within authorized UI work; verify the exact saved color and fresh rendering rather than assuming that recovery works universally.

Default ordinary nodes to `nodes.enableOutline=false`. If overlap or background contrast needs separation, use a subtle outline coordinated with the node/base palette; avoid strong black or dark outlines by default. Resolve color, opacity and width together against the whole page. Image nodes instead use `nodes.enableOutline=false` and `nodes.colorMode='no_fill'`; inspect `clusteredColorMode` for image-bearing clusters. Default quantitative values to `nodes.valueLocation='outside'`; resolve required versus optional visibility through the label-density policy above and retain usable identity/value detail. Size icons for recognition, retain requested label coverage and provide an intentional missing-image fallback. Apply the shared icon-surface review to both artwork and container, including the matching legend.

### Node clustering

Preserve a confirmed individual-node design when readable, showing actual reach contours immediately when requested. Clustering is justified by demonstrated density/overlap and usability, not by the mere availability of a cluster feature; a material change to the approved design needs agreement.

Decide clustering from actual location density, marker sizes, overlap and selection usability at the intended panel size and map frame. For a small set of mostly separated nodes, leave clustering off; a few overlaps alone do not justify grouping. Enable clustering when many overlapping nodes make individual locations difficult to read or select. Do not use a universal node-count threshold or rely on the manufacturer's inherited clustering choice.

Resolve the selected package's Cluster Nodes setting and maximum clustering zoom control from its capabilities and documentation. Reassess initial, filtered and zoomed states, checking that individual locations remain reachable when clustering is enabled. Verify cluster aggregation and tooltip meaning separately from individual nodes. Configure only supported controls and test navigation/selection within current authorization.

### Country shapes and selection

For country-level reporting, enable a country shape layer by default so country areas can be selected as filter targets, unless the brief intentionally excludes this behavior. Use an available `shapeLayerN` with `show=true`, `layerType='builtIn'` and `layerShape='world'`; inspect the exact package contract and preserve intentional existing layers. This is a country-reporting adaptation, not a universal country layer for every point map.

Keep shape fills and boundaries subtle beneath nodes. Resolve geographic assignment and country aggregation from the actual data, and check unmatched locations and no-data countries separately from true zero values. Configure supported shape selection and same-page Filter targets without inventing selection keys. Do not substitute Shape Map merely to add selectable country context.

Show the country name when hovering its shape, with relevant measures where available. Node tooltips do not establish shape tooltips: use the shape popup/`shapeTooltipFields` contract, whose role is Measure, and a context-correct text measure if needed. Verify the actual hovered country's identity rather than assuming a bound name field proves it. Boundary loading, country assignment, shape selection/filtering and shape-tooltip content/style are separate outcomes; test each when authorized and preserve untested status otherwise.

| Feature | Mechanism and check |
|---|---|
| Marker size | Numeric `radius` role and node sizing settings; pixel marker size is not geographic distance. |
| Geographic reach | `nodeReachRadius`, an enabled `shapeLayerN.layerType='nodeReach'`, explicit `reachRadiusUnit` km/mi, matching data units and appropriate layering/opacity. Validate location grain, finite distances, blank/zero policy and all extents; do not inflate real distances merely to make contours visible. |
| Category contributions on nodes | `nodes.pieChartOnNodes`, category grouping and quantitative contributions; inspect actual segments. Ring/hole geometry is a separate requirement, not proved by pie activation. |
| Tooltip content | `tooltipFields` for location identity, plotted quantity and relevant metrics; `shapeTooltipFields` is separate. Default `popup.showLatLon=false` unless coordinates are requested. |
| Node values | Resolve `value` grain, aggregation, units and inside/outside visibility independently of placement and marker size. Cluster value is an intended aggregate, not automatically node count. |
| All-node labels | Resolve name/label/value roles, placement and outside styling. Count expected data, nonempty labels and readable labels separately. Do not substitute Top N or regional leaders unless requested. |
| Custom regions | Inspect actual GeoJSON, not a Git LFS pointer/error page. Use enabled geoJson shape layers; verify boundaries, IDs, containment, unmatched/empty regions, aggregation and asynchronous readiness. Preserve separate context layers. Country totals do not establish regional allocations. |
| Empty shapes | `shapeLayerN.treatEmptyShapesAsMin=false` unless requested; neutral fills and contrasting boundaries, separate from true zeros. |
| Dark mode | This product declares `toolbar.darkMode`, not Donut's `darkMode.show`. Review surface, outlines, palette, labels and tooltip appearance separately. |

Do not hide required node labels or numerical values to clear overlap. Improve panel space, framing and supported styling, then record any remaining occlusion precisely. Successful boundary loading is separate from correct geographic assignment and quantitative aggregation. Diagnose failing tile/geometry responses before choosing an alternative consistent with the brief.

## Reach framing and provider readiness

Frame geographic reach from all required location extents plus the largest actual geodesic reach, panel aspect ratio and contextual padding. Point-only autofocus can crop contours. Inspect supported initial zoom, autofocus and maximum autofocus zoom together; derive suitable limits for this panel and data rather than adopting a universal ceiling. Check opening, widest-reach and representative filtered states; improve frame, panel area, opacity and layering without inflating distances. Reach boundaries indicate geographic distance, not assumed travel time or guaranteed service coverage.

When reach contours are part of the selected design, assess visibility around the node/icon, not just whether a reach layer is enabled. Review smallest and largest factual radii, marker occlusion, outline/fill contrast against the basemap and country layers, stacking and cropped extents at overview and detail scales. Coordinate icon size, fill opacity and contour outline using supported controls; no fixed thickness, color or opacity fits every report. Keep distance data and units unchanged. If a small true radius is subpixel or concealed at overview, use a practical supported detail/zoom route and disclose that scale limit; do not claim every ring is visible or enlarge reach to make it so. Preserve unrelated country-selection and category encodings.

Validate tiles, geometry and image responses in the actual Power BI host. A successful browser request or illustrative map is not host acceptance. Diagnose provider/network/registration failures before substituting a layer, and disclose any substitution; obtain agreement when it changes the confirmed design. Use built-in geographic layers only when they meet the task. Record provider availability separately from assignment, reach semantics and selection behavior.

## Package-verified binding contract

The supplied `image` role describes **URL** images; Shape Map's corresponding role describes Base64 content. Keep these product-specific descriptions separate.

Read [full capabilities](../capabilities/map.json) for this product's GUID, package version/hash, exact mappings, descriptions and property types. See [metadata and registration](../shared/authoring.md#metadata-and-registration) for source and package-handling rules.

Coordinates `latitude` and `longitude` are both Grouping roles. The matrix rows use `longitude`, with `latitude` in the values selection. Do not infer role kind from the matrix bucket. Optional `category` is a single Grouping field, not a nine-level hierarchy. Keep `tooltipFields` (nodes) separate from `shapeTooltipFields` (regions).

| Display field | Internal role | Kind | Package condition range |
|---|---|---|---|
| Latitude | `latitude` | Grouping | 0–1 |
| Longitude | `longitude` | Grouping | 0–1 |
| Name | `name` | Grouping | 0–1 |
| Value | `value` | Measure | 0–1 |
| Reference Value | `referenceValue` | Measure | 0–1 |
| Radius/Size (in pixels) | `radius` | Measure | 0–1 |
| Node Reach Radius | `nodeReachRadius` | Measure | 0–1 |
| Color | `color` | Measure | 0–1 |
| Image | `image` | Measure | 0–1 |
| Shape | `shape` | Measure | 0–1 |
| Category | `category` | Grouping | 0–1 |
| Aura | `aura` | Measure | 0–1 |
| Label | `label` | Measure | 0–1 |
| Node Tooltips | `tooltipFields` | Measure | 0–no declared max |
| Shape Tooltips | `shapeTooltipFields` | Measure | 0–no declared max |

Required initial bindings: `latitude` AND `longitude`.

[Minimal binding template](../../assets/examples/map/binding-template.json) uses illustrative model names; apply the [shared binding contract](../shared/authoring.md#bind-and-format) to the actual model.

## Generated category legend

Map has no built-in legend in this product contract. When category-based colors, shapes or images are used, **generate an explanatory legend** in both wireframe and finished report. This is the approved Map-specific exception to native-legend preference, not permission to replace other products' native legends.

Build the legend from the same stable category-to-format mapping used for the actual nodes: category label and exact color, shape or image (and meaningful independent outline encoding). Native text/shape/image elements or a suitable native table may provide the report legend; it is explanatory, not an interactive chart filter unless explicitly implemented. Preserve image aspect and readable symbols; don't invent a color swatch for an image-only category. Explain missing/other categories where used. Keep all-category legends or filtered legends deliberately consistent with the active state, and check source mapping, rendered nodes and legend after save/reopen and relevant filters. Omit it when no category encoding is present. Allocate real layout space rather than overlaying marks.

For labels, inspect `nodes.labelLocation`, `nodes.valueLocation` and the applicable inside/outside label cards together. Fixed font mode enables deliberate label sizing; explicitly verify foreground/background contrast, opacity and padding. An inherited white font can disappear on a light basemap. Short display labels must retain stable underlying identity and full names in tooltips/detail. Review dense regions at overview and local zoom, separately counting expected nodes, nonempty labels and readable labels. Do not adopt a universal font/marker size or remove required labels to clear overlap; unresolved occlusion remains a limitation.

For a raster 403/policy error, distinguish provider refusal from failed node data or country geometry. Verify terms, attribution and any required API key from current provider documentation; browser success does not prove Power BI compatibility. Supported `baseLayer.type='none'` with an enabled built-in country layer can serve a country-level overview when consistent with the brief, but loses street detail. Disclose that tradeoff and obtain agreement for material design changes; do not silently acquire another provider account or key. Test reach, labels and filtering independently of tile availability.

Stop unchanged requests to a refused tile endpoint; do not equate repeated retries with recovery. A successful geocoder, valid node coordinates and working country boundaries do not establish raster-tile availability. Inspect an opening view with actual populated locations and real reach distances, then relevant authorized local/filtered views. If labels are optional, supported suppression or shorter display names can clear overlap while preserving identity in usable detail; required labels cannot be silently removed. At an overview scale, a small reach contour can sit beneath a workload node: distinguish occlusion from missing reach data/configuration and verify through supported framing and authorized zoom.

## Acceptance

Apply the [shared acceptance and correction gate](../shared/authoring.md#design-and-formatting-correction-gate) to the configuration and checks in this guide.

## Category options and image preparation

When an unresolved Map configuration has a meaningful category split of locations, always offer category-colored nodes and category-image nodes among the relevant alternatives, alongside workload sizing, factual reach or density-justified clustering as appropriate. Do not omit images because the workbook lacks them. Preserve explicit user selections/skips and explicitly scoped configuration delegation; do not reopen settled options. Missing category semantics cannot be invented from a convenient column.

Explain what each treatment helps distinguish and show its defining appearance. Keep workload sizing and category identity independently understandable; include the generated Map legend from the same category mapping. Category treatments are not restricted to cluster pies.

If image nodes are selected, reuse suitable provided images or generate consistent category assets. Prepare a task-owned category table with stable category key, display label, asset provenance and a Base64 raster data-URL column when it is absent; join/derive a context-correct Image measure at location grain. Keep one asset per category, avoid duplicating large strings per request, validate MIME/encoding, missing-category fallback and refresh paths, and preserve original source facts. Generate images during authorized preparation/build, not as a prerequisite to choosing an illustrative option.

Preparation and runtime compatibility are separate: the bundled Map documentation describes Image URLs, so preparing Base64 does not prove this host/version accepts it. Verify the actual image-role representation in a minimal authorized runtime instance. If data URLs are unsupported, keep the prepared category assets, disclose the precise limit and resolve a supported image route with the user; never silently upload assets, substitute colors for selected images, or claim an unverified binding works. External data transmission and image-generation tools retain their normal authorization requirements.

## Lasso discovery option

Offer the approved lasso card for drawing a geographic selection around locations. The Map package declares `shapeLayerN.layerType=lasso`. Validate the target toolbar, shape layer, selected nodes and report filtering separately; the static example is not a live spatial query. Preserve custom-region options for Map; Shape Map has a separate external-source restriction.

## Region shading and nonadditive measures

Before shading regions, define the represented statistic: a total, an unweighted location average, a weighted rate or attainment against a benchmark. Ratios generally require aggregating their numerator and denominator at the intended grain; averaging or summing location percentages can answer a different question. Reconcile at least two regions independently, including unequal location counts or denominators, missing references and no-data regions.

Resolve conditional-formatting dependencies from the selected product's documentation. In this Map contract, shape-layer `valueAggregation` and `referenceValueAggregation` controls are documented under enabled `useReferenceValue` with valid Reference Value data. An authored Average setting alone does not prove that the active mode uses that statistic. Inspect effective controls and compare rendered shape values/colors against independently calculated results. Choose a benchmark only when it represents the analysis; do not add a constant benchmark merely to make a setting available. Preserve required location nodes and region context while correcting the statistic. When package behavior differs from documentation, report the discrepancy and exact unverified outcome rather than declaring the map correct from JSON.
