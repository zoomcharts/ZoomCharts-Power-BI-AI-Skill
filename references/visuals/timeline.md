# Timeline — Filter

Read [shared authoring](../shared/authoring.md) and [current defaults](../shared/preferred-defaults.md). Apply the [default policy](../shared/default-policy.md) before the first wireframe: eligible single unsplit series use area unless an independently evidenced scoped exception applies. Use this product's [standard preset](../../assets/presets/timeline-standard.json) through the [preset application rules](../shared/presets.md); its raw column template is not the conditional default.

Apply [shared feature checks](../shared/feature-review.md) to supported optional features, using this product's own roles and controls.

For data-shape preparation and independent reconciliation, read [data preparation](../shared/data-preparation.md). For feature discovery, use [preview cards](../shared/feature-cards.md); illustrations do not establish runtime acceptance.

## Data and hierarchy

Required **display fields**: Date Hierarchy; Date Value (X-Axis); at least one Series (1–25).

Date Hierarchy supplies time units; Date Value supplies one datetime column matching the finest level. Apply the [modeling and DAX preflight](#modeling-and-dax-preflight) before creating these fields, not only when adding them to the visual.

When the calendar date also supplies a DateValue aggregate, give that distinct expression its own `nativeQueryRef` (for example, Earliest Date for Min(Date)); do not reuse a native query name for different expressions. This query-identity requirement is separate from the hierarchy column naming contract. See [binding diagnostics](../shared/binding-and-readiness.md).

## Modeling and DAX preflight

Read the official [supported hierarchy column names](https://zoomcharts.com/en/microsoft-power-bi-custom-visuals/documentation/drill-down-timeline-pro/quickstart/setting-up-fields/supported-date-time-hierarchy-column-names/) and [Date Hierarchy setup](https://zoomcharts.com/en/microsoft-power-bi-custom-visuals/documentation/drill-down-timeline-pro/quickstart/setting-up-fields/date-hierarchy/) before designing a custom hierarchy. Both articles are available in the bundled documentation lookup. These are input contracts for source, Power Query and DAX modeling as well as visual authoring.

- Use documented English unit names, such as `Year`, `Quarter`, `Month`, `Day`, or supported Calendar-prefixed forms such as `CalendarYear` and `CalendarMonth`. For intervals, select an explicitly supported count/unit combination from the full list; do not assume every whole-number interval is accepted. Preserve case-sensitive distinctions such as `1 M` (month) and `1 m` (minute).
- Create numeric component columns from the underlying date/time values, at the required hierarchy levels. For a conventional calendar, DAX calculated columns using YEAR, QUARTER, MONTH and DAY can supply the corresponding components. Grouping levels require columns, not scalar measures or formatted text labels. Keep the full Date/DateTime column for date association and DateValue at the required finest grain.
- Naming and semantics must agree. For example, `Month` represents the month component, not a combined YYYYMM key. Renaming a fiscal period or arbitrary bucket to a supported calendar unit does not establish compatible boundaries. Verify interval membership, ordering, calendar transitions and alignment with DateValue before reuse.
- Inspect existing fields first. Names such as `Month Number` or localized labels are not unconditional documented examples. When compatible columns are needed, add narrowly scoped columns within the authorized modeling scope rather than bulk-renaming fields used elsewhere. A visual-only caption is not proof that the hierarchy input name is recognized.
- Validate expressions, data types, component values and date relationships through the semantic-model workflow before binding. Then verify hierarchy recognition, aggregation and navigation in the host when authorized. Static naming checks alone do not establish runtime acceptance.

## Formatting

Follow [formatting and lookup](../shared/authoring.md#formatting-and-lookup) with visual slug `timeline` and this product's [schema](../capabilities/timeline.json).

## Temporal configuration

Enable Display Period and Display Unit controls. Use a genuine date aligned to the finest required grain, chronological category order and correct year/month/day semantics. Inspect enabled units separately from initial-unit settings; a monthly root does not establish daily navigation. Do not install a monthly-only enabled-unit profile when days are required. Differently cased time-unit keys are distinct.

Prefer a categorical Legend split for stacks/clusters of one additive measure. Timeline can also stack or cluster separate series; use that approach for genuinely distinct measures, not as the default substitute for an available category/Legend split. TimeSeries has no Legend data field and stacks/clusters separate series instead; its limited DAX support makes Timeline the preferred choice for measure-based designs. Distinct measures require deliberate units/series semantics. Color a secondary axis to match its associated series, including title and relevant ticks/line controls; when several series share an axis, use an unambiguous readable mapping. For dark mode, inspect every used value-axis title explicitly; built-in mode may leave explicit dark overrides unchanged.

## Package-verified binding contract

Read [full capabilities](../capabilities/timeline.json) for this product's GUID, package version/hash, exact mappings, descriptions and property types. See [metadata and registration](../shared/authoring.md#metadata-and-registration) for source and package-handling rules.

Date Hierarchy maps to Grouping role `Category` (up to nine fields); Date Value (X-Axis) maps to Measure-kind role `DateValue` (maximum one), and Series 1–25 map to `Values1`–`Values25`. Matrix rows use Category and matrix columns use Legend. DateValue has a date/time semantic despite its Measure kind: resolve the actual column/aggregation and date semantics from the target model and saved PBIR. The package describes hierarchy-unit detection from field names, including units embedded in names and number/unit periods. This does not verify a particular fiscal calendar or date hierarchy at runtime.

| Display field | Internal role | Kind | Package condition range |
|---|---|---|---|
| Date Hierarchy | `Category` | Grouping | 0–9 |
| Date Value (X-Axis) | `DateValue` | Measure | 0–1 |
| Legend | `Legend` | Grouping | 0–1 |
| Series N, N = 1–25 | `ValuesN` | Measure | 0–1 per slot |
| Dynamic Threshold 1 | `fromThresholdValue` | Measure | 0–1 |
| Dynamic Threshold 2 | `toThresholdValue` | Measure | 0–1 |
| Tooltip Content | `tooltipContent` | Measure | 0–no declared max |

Required initial bindings: `Category` AND `DateValue` AND at least one Series role (`ValuesN`, N = 1–25).

When target cross-filtering is required, start with an explicit Min aggregation of the calendar date column when it expresses the intended grain, rather than a custom date-returning measure. A measure can return correct dates and chart values without exposing a usable date-column filter identity in the host. This is an observed configuration distinction, not a universal prohibition on date measures. Match field/queryRef/display names and verify one minimal Timeline with real data before cloning it. Do not assume Min suits every calendar or host version. A PBIR DateValue starting projection is:

```json
{"field":{"Aggregation":{"Expression":{"Column":{"Expression":{"SourceRef":{"Entity":"Calendar"}},"Property":"Date"}},"Function":3}},"queryRef":"Min(Calendar.Date)","nativeQueryRef":"Earliest Date","displayName":"Earliest Date"}
```

Replace model names with real fields. Date Hierarchy still uses documented numeric calendar components. With authorized interaction tests, drill to a known day, select it and compare a native target table total to independent DAX for that date; then reset and verify Month/range/sorting. Use As Filter=On and a plausible Filter Trigger alone do not establish propagation. Compare daily results to actual source dates, including working-day/sparse-date behavior, rather than dividing a month total by calendar days.

[Minimal binding template](../../assets/examples/timeline/binding-template.json) uses illustrative model names; apply the [shared binding contract](../shared/authoring.md#bind-and-format) to the actual model.

## Acceptance

Check chronological order across year boundaries, hierarchy-to-date alignment, aggregation at each level, range selection, reset and native target filtering.

Apply the [shared acceptance and correction gate](../shared/authoring.md#design-and-formatting-correction-gate) to the configuration and checks in this guide.

## Time navigation and readable labels

Apply [shared label selection and number formatting](../shared/preferred-defaults.md#shared-label-selection-and-number-formatting); do not require value labels on every series or shrink axes to fit them. Choose time units from the report's analysis and exploration needs. Verify aggregation and navigation at every enabled unit, and verify the saved opening unit separately. For snapshots, coordinate period-end aggregation with the model and validate rendered results at each enabled grain. Do not disable a required unit to hide an aggregation or navigation defect. Keep interaction checks configured versus exercised under current authorization.

## Opening-state and proportional-layout verification

Review the actual opening unit and range separately from enabled units, report-required unit availability, drill-up and aggregation. In this package `displayUnits2` is the selectable Display Units card; `displayUnits` is the Initial Display Unit card, including `initialDisplayUnitMode` and `lastSavedUnit`. Use case-preserving parsing for Month `1_M` versus minute `1_m`. A custom initial unit must not remove other report-required units from selectable units.

If the saved opening unit differs from the requested unit, inspect the effective initial-unit controls, documented `advanced.unitSizePolicy` options and Remember Last Saved Unit setting together. Use supported native controls to establish the intended unit, then verify it after authorized normal save/close/reopen. Do not prescribe one combination as a universal fix or populate internal saved-state/cache properties. Verify enabled-unit navigation, zoom-out and reset separately; correct annual totals do not establish the requested opening state or working Month-to-Year interaction.

Apply the shared typography and mark-proportion rules at the intended page scale. A full-width four-year column view can produce oversized columns even with correct totals; tune supported widths/initial framing or revise the panel allocation and chart treatment. Do not retain that layout merely to demonstrate Year availability. Compare axes and labels with neighboring charts and the page’s KPIs/navigation after every size correction; a larger or smaller Timeline font is not a standalone acceptance target. Select column widths separately for dense monthly single-series views and sparse yearly comparisons. Inspect both extremes before accepting an override; narrowing a four-year comparison must not leave a dense risk chart with unnecessarily thin columns. Preserve the identity of the selected supported comparison treatment for paired values while reviewing the whole-page composition.

## Single-series treatment consistency

For eligible single-series styling, follow the [saved typography and series-treatment gate](../shared/layout-and-readability-review.md#saved-typography-and-series-treatment-gate). Check visible area shading after save/reopen, not merely a line boundary or a valid type setting. Reconcile bound direct-series settings with active normalized slot overrides and inheritance before accepting the result; preserve documented explicit alternatives.

Apply the shared single-series area default when no explicit alternative treatment was chosen. Reconcile `seriesDefault.type`, bound `typeN`/inheritance switches and direct `seriesN.type`; a direct line/area setting can lose to a conflicting normalized default. Resolve through the conditional preset helper, then review the intended opening unit, six-month or other source-derived marks, boundary color and derived area fill after save/reopen. Derive temporal coverage and opening zoom from the current source and brief rather than hard-coding months or zoom settings.

## Fixed reporting periods and exposed controls

When the brief fixes one reporting period, apply that scope consistently across pages and omit a period slicer that only expands beyond it. Keep prior-period source rows and date relationships needed for comparison measures; a fixed presentation period is not permission to remove comparison history. Preserve useful within-period range/unit navigation and explicit requests for multi-period exploration. State a genuine scope conflict before adding a broader control.

For every exposed period choice, verify nonempty eligible results where data exists, date alignment, chronological monthly totals, prior-period values and targets. Compare with an independent model query in the same filter context. Test boundaries and Reset, then the saved/reopened opening scope where authorized. An empty timeline is a symptom: distinguish an intentional no-data state from date binding, measure, relationship or conflicting filter faults before choosing a remedy. Do not mask a fault by removing a required choice. If runtime access is unavailable, identify the exact unverified selections rather than claiming the control works.

## Column/bar label clearance

For column/bar series, apply [label placement and clearance](../shared/preferred-defaults.md#columnbar-label-placement-and-clearance) and the [saved acceptance checks](../shared/design-safeguards.md#label-and-control-acceptance). Resolve exact-product placement/fit controls and effective bound-series overrides. Review ordinary values, additive totals and smallest segments after allocating chart chrome; suppress optional interior labels without comfortable insets. Preserve this product's line/area semantics and any deliberate comparison treatment.
