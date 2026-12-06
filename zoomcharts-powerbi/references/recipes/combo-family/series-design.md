# Combo and Combo Bar series recipes

Use this for these two products only, with their own capabilities, [presets](../../shared/presets.md) and [shared defaults](../../shared/preferred-defaults.md). Property names below denote semantic values; encode using PBIR expressions and the selected snapshot's exact types.

## Value labels and geometry

Resolve which bound series receive labels under the [shared selective-label rule](../../shared/preferred-defaults.md#shared-label-selection-and-number-formatting); do not enable every series automatically. Inspect customized series overrides, including `useDefaultsN`/`customizeN` and Desktop-saved suffixed settings. For ordinary positive bars/columns use `seriesValueLabelsDefault.valueLabelPosition='outsideTop'`: Top in Combo, Right in Combo Bar. Handle negatives deliberately. Review all marks and the selected visible labels, label-to-mark gaps, headroom and clipping at intended scale. An intentionally unlabelled series is not a missing-data defect when the comparison remains clear. `valueLabelPadding` is not a guaranteed positional offset; excessive padding may suppress labels.

Apply the [rendered text and fitting checks](../../shared/layout-and-readability-review.md#readable-and-coordinated-text) to bar/column labels. Verify actual apparent size after space-dependent fitting, rather than accepting the saved font-size value. Reconcile mark/category spacing, plot room and the initial viewport before accepting reduced text; omit optional labels when they cannot remain readable. Check the selected product's supported fitting controls instead of copying a setting from another family.

Start with automatic/default widths; override them for an explicit requirement or a demonstrated design problem in the actual visual. Assess the resulting mark width, not merely the percentage value. Do not transfer one chart’s width fix to a panel with different density or encoding. `seriesDefault.widthScale`/`seriesN.widthScale` mean Width Percent in Combo and Height Percent in Combo Bar, not pixels. `facetAxis.fixedWidth`, `initialUnitWidth`, `maxDrawnWidth`, `maxUnitWidth`, `columnSpacing` and `columnBarSettings` padding have orientation-dependent meanings. Prefer targeted category/padding controls for demonstrated spacing problems; preserve modest within-cluster gaps and visibly larger between-cluster gaps. Recheck legend markers independently after geometry changes.

Check category-axis occupancy in the saved render: horizontal bars should use the available vertical plot space and vertical columns the available horizontal plot space, with proportionate within-cluster and between-category gaps. A small set compressed against one plot edge with an avoidable empty band fails even when every value is correct. Inspect restrictive initial/maximum category sizes, fixed-size overrides, series width percentages and padding together. Prefer automatic sizing that adapts to the current eligible set; choose any necessary limits from the actual panel and density. Fill category space without stretching value-axis lengths, changing scales or creating oversized marks. Verify small-set category completeness and plot occupancy together after sizing changes, including representative authorized filtered/drilled states.

`facetAxis.wrapAxisLabels=true` does not by itself fix excessively wide columns or ensure readable children. Apply the [axis-height and legend-overflow rule](../../shared/preferred-defaults.md#axis-height-and-legend-overflow): retain the 20 px axis-height budget, and do not increase `facetAxis.size` or enable `axisExpandSize` to reserve more height for wrapped/rotated labels. Only demonstrated multi-row legend overflow permits the scoped height adjustment described there. In Combo Bar these controls concern axis width, so do not transfer the 20 px height budget to them. Verify required label access and the actual chart-to-legend gap in the saved render; do not retain an empty band as a precaution. Compare apparent axis/value/category typography with native report text; no universal numeric font increase or mark width is prescribed.

## Compact viewports and navigation

Wrap long category labels and tune category-slot width/spacing together, retaining proportionate columns rather than making broad slots to fit text on one line. For long labels in the verified Combo schema, reconcile `facetAxis.wrapAxisLabels=true`, `allowExtendedAxisLabels=false`, `minNonEllipsisWidth` (maximum label length before shortening/wrapping), and `initialUnitWidth`/`maxUnitWidth`, while keeping `size`/`axisExpandSize` within the axis-height rule above. Extended labels can overflow slots and hide adjacent labels; verify wrapping together with slot width, extended-label controls and reserved axis height rather than treating the wrap flag as sufficient. Choose values from the actual text and panel, keep wrapped-line treatment within the 20 px axis-height budget and verify remaining plot area. Check the selected product schema before adapting these controls to another orientation or family. A column can be too wide even when its widthScale is reasonable relative to an oversized slot. Do not collapse plot height to accommodate wrapped labels.

Prefer a compact initial viewport with navigation arrows, particularly for many categories. Sort to expose the leading or most relevant values first; lower values may be better for response times. Keep remaining categories available through supported navigation. Do not shrink bars, expand panels or force fixed sizing merely to show all categories simultaneously unless the brief requires it.

Distinguish categories outside the initial viewport from missing data, clipped marks and suppressed labels. Reconcile expected query members with the navigable category set; a root screenshot proves only the visible subset. Inspect arrow availability and test navigation/reset when authorized; otherwise record configured navigation as untested. Use the selected product's exact controls rather than inventing a common arrow property. Geometry adjustments remain appropriate for actual clipping or unreadable marks, not for the mere presence of scrolling.

Use one report font family for facet/category labels, value-axis labels and value labels. Inspect `seriesValueLabelsDefault` and customized/suffixed series settings as well as axis settings; compare effective rendered families while preserving source font units.

Value labels can inherit different sizes, colors and background boxes from axis/category text even when the font family matches. Resolve default and customized series settings together; compare apparent size and weight with the other charts. Set supported font sizes in the existing source unit and remove unnecessary label fill, border and shadow where contrast allows; do not prescribe one numeric size for every report.

## Paired comparisons

For baseline/forecast, planned/actual and equivalent same-unit pairs, choose a suitable supported treatment under the [paired-comparison recipe](../../shared/comparison-and-snapshot-review.md#supported-paired-comparison-choices). Zero-based overlap and additive stacking have different meanings; do not apply additive segment totals to a comparison pair.

## Categorical stacks and clusters

When categories supply the stack or cluster members, prefer the axis/drill hierarchy in `Category`, the meaningful category split in `Legend`, and one appropriate measure in `Values1`. Additive stacks require an additive measure. Do not invent separate measures or manually authored series merely to encode category members when the Legend binding supplies the same split. Separate `ValuesN` series remain appropriate for genuinely distinct metrics or calculations. Resolve `seriesN.splitByLegend`, inherited `display='stacked'` or `'clustered'`, stack/cluster assignment and effective generated-series settings.

For requested additive stacks, run the [preset resolver](../../shared/presets.md#resolve-conditional-styling) with `--profile stacked` against the actual bound visual. It supplies the centered segment labels, enabled bold totals, bound-series stack assignments and categorical legend visibility together. Do not merge a raw standard preset and change only its display flag. Preserve deliberate mixed/reference-series exclusions through explicit overrides and verify totals independently.

For stack segments use `seriesValueLabelsDefault.valueLabelPosition='insideCenter'` and `useStackedValue='false'` (a string enum) where appropriate. Permit automatic suppression of labels that do not fit; distinguish suppression from missing data. An explicit all-label requirement needs an alternative or a precise unresolved conflict. Do not force small segment labels outside or change the decomposition merely to expose them.

Enable totals separately through `seriesDefault.totalValueLabelsEnabled` and relevant overrides. Use `seriesTotalValueLabelsDefault.fontStyleBold=true` and top/end placement. Inspect `includeInStackedValue` and effective inheritance to avoid double counting or repeated totals. A label-only total series is an optional fallback only when independently reconciled and reviewed for sorting, axis effects and appearance. Remove unnecessary segment-label backgrounds/borders where fills provide contrast.

## Combined lines areas and references

For combined line/bar or line/column views, keep each requested series visible and select value labels under the shared rule; do not require a label on every line solely because the series is plotted. Prefer no background when contrast allows; approximately 60% opacity is a starting point when useful, not a universal setting. Avoid patches resembling additional stacks. `belowValue` means Below Value in Combo but Left From Value in Combo Bar; `insideTop` means Inside Top versus Inside Right. Resolve orientation and signs. Selectively omit redundant on-mark labels under the shared rule while retaining series and tooltip/detail values; preserve explicitly requested labels.

Area series use `seriesN.type='area'` or inherited type, a contrasting boundary and lighter fill. Remove label-background patches crossing the area boundary. Use area series here only for meaningful ordered categorical comparisons. For time-based trends, follow the [Timeline/TimeSeries selection guidance](../../shared/preferred-defaults.md#selection-and-page-layout).

Reference series use a dedicated measure in `ValuesN` and `seriesN.type='referenceLine'`; a threshold is not an equivalent feature. Center reference segments relative to their data marks in both orientations. Shared stack assignments with reference `includeInStackedValue=false` may be appropriate for an aligned setup, but require verification of actual offsets and totals. Keep data values at clear mark tops/ends; supported inside-top/end is a collision exception. Do not use undeclared `insideBottom`. Use restrained consistent reference labels that do not dominate marks.

## Thresholds colors and axes

For two side-by-side amount columns plus a ratio line on its own axis, use the [mixed Combo example](mixed-combo.md). It covers actual/reference bindings, direct and normalized series settings, column grouping without forcing line offsets, percentage-axis visibility and root/child review. This is a Combo-specific configuration, not a default for every comparison or an interchangeable Combo Bar recipe.

For a constant threshold inspect `thresholds.show`, `showThresholdN`, `thresholdTypeN='line'`, `thresholdValueTypeN='constant'`, `thresholdLineValueN`, `thresholdValueAxisN` and `showThresholdLabelN`, `thresholdLabelTextN`, `thresholdLabelTypeN`. Label benchmark meaning/value/units. Use actual authorized targets; illustrative values require authorization and disclosure.

For static categorical identities use `dataColors.fill` with verified selectors, distinct from measure-series `fillColor`. A schema does not prove selector behavior. Preserve the authorized palette and dimension/member mapping across visuals; do not hand-author caches or add unnecessary static color DAX.

For requested conditional colors inspect `seriesN.conditionalFormatting`, `colorMode`, lower/upper/middle colors, origin/functions and relevant alternate/default overrides. `stepped` whole-mark encoding, solid thresholds and gradients have different semantics. A requested maximum-color rule can use supported series/max origin/functions; verify domain, ties, blanks and changing filter context when authorized rather than hard-coding the current winner.

## Controls and dark mode

Both products support Back/Lin-log off, zoom-out/reset on, inline legends and requested `breadcrumb.side='top'`. Combo declares `toolbar.location='outside'`; the bundled Combo Bar schema does not. Investigate supported placement/layout without copying that key or silently accepting collisions.

Use `darkMode.show=true` for requested dark mode and review facet/value axes, label blocks, legends, native tables and hover/path states. Background/padding must not visually exceed or split marks unintentionally. Default/per-series inheritance and dynamic placement can affect appearance after drill/reset; observe immediate/settled states when authorized instead of assuming the root capture proves all states.

Apply the [shared correction gate](../../shared/authoring.md#design-and-formatting-correction-gate), preserving expected individual values, segments/totals, color identities and readable child states through every correction.


## Small category sets and distinct comparison hues

The compact navigable viewport rule is for larger sets and does not justify hiding a category from a small readable comparison. Show all three short KPI status bars together in the initial view. More generally compare actual eligible and visible category counts, label lengths, mark spacing and panel allocation before accepting navigation; do not compress a large hierarchy merely to avoid arrows. Use exact supported category sizing controls and verify the saved opening view.

Make different measures easy to tell apart through suitable colors, labels, shapes or line styles. The same color is acceptable when the difference stays clear. Keep semantic status colors and cross-chart identities consistent; verify short bars, markers and native legends at whole-page size. Apply the [shared design failure checks](../../shared/layout-and-readability-review.md#compact-controls-and-complete-small-category-review); numerical correctness and distinct hex strings alone do not establish clarity.

### Compact Combo Bar status distributions

For small category sets, inspect effective category-slot sizing before enlarging the panel or accepting arrows. A restrictive maximum can leave unused plot space; an excessive initial or fixed size can push otherwise readable categories offscreen. For the exact Combo Bar schema, inspect `facetAxis.initialUnitWidth` (0 means automatic), `fixedWidth` and `maxUnitWidth` together. Resolve suitable limits from available plot height and the actual series/category density. Do not copy numeric limits between panels or promote a successful local correction into a universal preset. Retain useful navigation for larger sets.

For report-wide legend styling, the bundled Combo Bar schema declares `legend.markerShape='circle'` and `legend.markerSize`. Verify the current version and saved rendering; do not copy that shape property to products that do not declare it. Apply the [report-wide marker contract](../../shared/layout-and-readability-review.md#report-wide-legend-marker-contract).
