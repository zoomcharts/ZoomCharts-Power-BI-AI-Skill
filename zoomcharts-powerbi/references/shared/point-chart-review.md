# Bubble and Scatter decision review

Read alongside the selected product guide and exact package capabilities. Shared analytical intent does not make property names interchangeable.

## Entity identity and aggregation diagnosis

For one point per entity, bind an appropriate stable entity key through the selected product's declared grouping roles and derive the eligible distinct count from the model under the same filters. A label or tooltip alone does not establish point identity. Verify X/Y aggregation at that grain, then add the Bubble size measure when required. Equal coordinates can overlap, so count identity rows or inspect tooltips/detail data as well as visible marks; do not equate visible circles with distinct entities.

If only one aggregate point appears, inspect actual persisted role names, grouping projections, field-parameter expansion, active hierarchy level, mapping conditions, relationships and nonblank X/Y eligibility. Check exact product GUID/variant, registration and metadata version. Reduce to one minimal ZoomCharts instance with an entity key and X/Y, prove the intended grain, then restore optional roles and formatting. Do not apply guessed active flags or copy another product's roles as a universal fix. If diagnosis remains blocked, state the precise unresolved behavior and seek approval for a substitute under the [selection policy](preferred-defaults.md#selection-and-page-layout).

## Decision regions and reference values

By default, evaluate whether supported axis thresholds, shaded regions or reference lines can make actionable regions clear. Add them when meaningful business references exist and they improve interpretation. Determine which direction is favorable on each axis, identify the at-risk/healthy regions, and label reference meaning and units. Use restrained, accessible shading that preserves marks and selection visibility; avoid relying on red/green alone.

Use targets, tolerances or other defensible references from the data, brief or approved business rules. Do not silently treat a midpoint, median or zero as a risk boundary. A statistical reference may be useful if explicitly described as statistical rather than normative. For planned-versus-actual measures in the same units, equality may be the meaningful boundary instead of four quadrants; use a diagonal reference only if the product supports it. If required references or mechanisms are unavailable, use an accurate supported alternative or state the limitation rather than inventing values or properties.

Resolve guide type, styling, labels and axis assignment from the selected product's declared controls. Verify rendered placement under the actual scales and filters. Distinguish what is configured from what has been observed or exercised.

Category/status colors and plotted decision regions may express different information. When colors come from a source status, identify that meaning separately from axis performance and thresholds; a source-green point may still fall in an adverse region. Do not invent or recalculate source statuses to make the colors agree with quadrants. Use a short caption where necessary to explain the independent encodings.

## Native legends and category colors

For Bubble and Scatter with a bound Legend field, retain and configure the native legend, including product-supported placement, typography and category colors. Compare every displayed member's swatch with its plotted marks; check member coverage and stable identity in relevant filtered/drilled states when interaction is authorized. Review size legends separately from category legends.

If legend and mark colors disagree, inspect the exact product identity, supported member selectors, static versus dynamic color precedence, enabling settings and effective saved overrides. Where declared by the exact package, automatic marker coloring with supported member selectors can preserve native category legends; inspect that route before assuming a manual key is necessary. A schema-valid color property or changed marks alone does not prove the legend is correct. Use exact-package documentation and rendered evidence; do not populate internal caches from catalogs or guessed JSON. Diagnose native persisted state through the [Scatter legend-color diagnosis](../visuals/scatter.md#diagnose-legend-colors-that-do-not-persist); prefer supported native editing and preserve its generated state.

Do not hide a meaningful native legend and replace it with text boxes, shapes or images to conceal a mismatch. Such a replacement can lose selection, filtering, member updates and accessibility. If supported corrections are blocked, identify the precise limitation and leave the requirement unresolved unless the user explicitly accepts a substitution and its lost functionality. Ordinary supported formatting corrections need no additional approval. Apply the [legend acceptance checks](layout-and-readability-review.md#acceptance-checks).

## Effective axes, points and typography

Verify X and Y aggregations, units, point grain and eligible population independently. Percentage measure formatting and an axis title containing `%` do not prove percentage ticks. Inspect the effective common-versus-separate axis configuration and its enabling controls before editing X/Y-specific settings. For example, where declared, `valueAxis.configureAxesSeparately` gates the separate axis objects. Resolve numeric/percentage types, decimals and scaling from exact capabilities, then inspect both rendered axes and tooltips.

Enabling customized/separate axes can change font inheritance. Before editing, identify the intended typography hierarchy and effective common, X-specific and Y-specific overrides. After enabling separate axes or correcting number/percentage formatting, recheck axis titles, ticks, legends, controls and remaining plot area against neighboring charts at normal page size. Verify both units and apparent fonts; correcting percentages does not establish balanced typography. Preserve px/pt semantics and responsive behavior. A Bubble whose newly active axis defaults dominate an adjacent Timeline fails the [paired typography check](layout-and-readability-review.md#readable-and-coordinated-text), even if its values and axes are technically valid.

Inspect the smallest/largest X/Y values and dense clusters for collisions among points, tick labels, axis titles, reference labels and toolbars. Increasing an automatic zoom margin may change framing without clearing a collision. Use the exact product's supported label location, spacing or panel geometry when that addresses the observed cause; a top-edge scale is one possible local treatment, not a default for every point chart. Recheck both axes, thresholds and remaining plot area after the change. Do not hide outliers, remove meaningful references, change point grain or shrink required text merely to obtain clear space.

For Bubble, verify the size measure and smallest/largest marks, meaningful magnitude differences and size legend. Tune supported visible-size bounds for the actual panel and density when automatic sizes obscure projects. Do not adopt one report's pixel bounds universally or distort size meaning. For Scatter, use only its declared size/styling mechanisms; do not add an undeclared Bubble size role. Inspect dense clusters, outliers, missing members and label-role bindings separately from font presets. A clear root view does not establish drill, selection, filtering or reset behavior.


## Subordinate axis titles

Apply the [axis-title acceptance check](layout-and-readability-review.md#compact-controls-and-complete-small-category-review) to both Scatter and Bubble. Compare X/Y titles with chart titles, ticks, legends and neighboring report text at the intended whole-page scale. Correct titles that dominate the report, using exact supported per-axis settings and intentional unit conversion; preserve required names, units, reference labels and numerical meaning. No universal numeric font size or title removal is prescribed.

## Proportionate node visibility

In a roomy Scatter panel, tiny uniform nodes are not accepted merely because they are visible in a crop. Choose supported node size from whole-page visibility, plot dimensions and local density; enlarge when practical and recheck overlapping groups, outliers and selection targets. No extra size measure is required. Preserve stable identity, all eligible records and any meaningful size encoding. Record local settings in the report notes rather than turning one panel's radius into a global preset.
