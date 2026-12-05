# TimeSeries — Filter

Read [shared authoring](../shared/authoring.md) and [current defaults](../shared/preferred-defaults.md). Use this product's [standard preset](../../assets/presets/timeseries-standard.json) through the [preset application rules](../shared/presets.md).

Apply [shared feature checks](../shared/feature-review.md) to supported optional features, using this product's own roles and controls.

For data-shape preparation and independent reconciliation, read [data preparation](../shared/data-preparation.md). For feature discovery, use [preview cards](../shared/feature-cards.md); illustrations do not establish runtime acceptance.

## Data and hierarchy

Required **display fields**: Date; at least one Series (up to 25).

Date accepts one datetime column. The visual aggregates time automatically. Each Series field holds one data series; do not copy Timeline Date Hierarchy bindings.

## Selection limits and series grouping

Treat TimeSeries as a more limited, column-based time-chart option in this skill. Prefer Timeline for DAX-measure-based reports, especially when users need navigation among time units. Do not materialize calculated columns merely to force a valid DAX design into TimeSeries.

The official [Series documentation](https://zoomcharts.com/en/microsoft-power-bi-custom-visuals/documentation/drill-down-timeseries-visual/quickstart/setting-up-fields/series/) states that TimeSeries has **limited support for DAX measures**: applying a DAX measure to any series makes the date hierarchy default to its lowest level. Therefore the month-to-day demonstration assumes numeric column inputs. Do not promise full drill/aggregation behavior with DAX measures. This is a practical limitation, not an absolute claim that no measure can render.

TimeSeries has **no categorical Legend field**. Stacking and clustering combine separate numeric Series 1–25 inputs through series/stack/cluster settings. It can still display a legend identifying those series; a displayed legend is not a Legend data role. For category-driven stacks/clusters of one additive value, prefer Timeline and its Legend field. Timeline can also stack/cluster separate series when the data calls for distinct measures.

In card-readiness context, `numeric_columns` means all intended TimeSeries numeric series inputs are confirmed column-backed with suitable aggregation semantics. Do not infer this from a capability role named `Measure`; that role kind does not prove full DAX-measure or hierarchy support.

## Formatting

Follow [formatting and lookup](../shared/authoring.md#formatting-and-lookup) with visual slug `timeseries` and this product's [schema](../capabilities/timeseries.json).

The standard preset keeps consistent line and above-value label-style templates for all 25 series slots, including nonconsecutive slots. The resolver selects labels for actually bound series under the [shared label rule](../shared/preferred-defaults.md#shared-label-selection-and-number-formatting); template availability is not a requirement to display every series value. Resolve legend visibility from the actual bound series with the [preset resolver](../shared/presets.md#resolve-conditional-styling); multiple bound series need an identifying displayed legend unless deliberately overridden. A requested mixed line/column design is an explicit exception, not an inherited side effect of binding Series 2.

## Package-verified binding contract

Read [full capabilities](../capabilities/timeseries.json) for this product's GUID, package version/hash, exact mappings, descriptions and property types. See [metadata and registration](../shared/authoring.md#metadata-and-registration) for source and package-handling rules.

Date maps to Grouping role `Category` with maximum one column. Numeric Series 1–25 map individually to `Values1`–`Values25` with maximum one projection each. This is a **categorical** dataViewMapping, including a Category bind in the values selection. There is no Legend, DateValue, Tooltip Content or dynamic-threshold data role in this supplied package; a formatting setting does not create a field role. Do not copy Timeline's date hierarchy or field wells.

| Display field | Internal role | Kind | Package condition range |
|---|---|---|---|
| Date | `Category` | Grouping | 0–1 |
| Series N, N = 1–25 | `ValuesN` | Measure | 0–1 per slot |

Required initial bindings: `Category` AND at least one Series role (`ValuesN`, N = 1–25).

[Minimal binding template](../../assets/examples/timeseries/binding-template.json) uses illustrative model names; apply the [shared binding contract](../shared/authoring.md#bind-and-format) to the actual model.

## Acceptance

Check date grain, missing periods, aggregation, range navigation and reset/filter scope. Check the source field types and the documented DAX limitation as well as package mappings; role kind Measure alone does not establish full DAX behavior. Verify aggregation and every requested time unit with numeric column inputs rather than copying Timeline assumptions.

Apply the [shared acceptance and correction gate](../shared/authoring.md#design-and-formatting-correction-gate) to the configuration and checks in this guide.

## Opening view and page balance

Check enabled units, initial unit/range, remembered state, aggregation and authorized navigation separately using this product's own schema; do not copy Timeline card names. When an opening-state correction is needed, verify persistence through authorized normal save/close/reopen. A correct period-end query or configured unit does not prove the rendered opening view or live drill behavior. Apply shared typography and bar/column proportions to requested mixed encodings: do not let an enlarged label set or a few oversized columns dominate a wide panel. Correct supported sizing/framing or revise the layout while preserving time semantics.

## Column/bar label clearance

For column/bar series, apply [label placement and clearance](../shared/preferred-defaults.md#columnbar-label-placement-and-clearance) and the [saved acceptance checks](../shared/design-safeguards.md#label-and-control-acceptance). Resolve exact-product placement/fit controls and effective bound-series overrides. Review ordinary values, additive totals and smallest segments after allocating chart chrome; suppress optional interior labels without comfortable insets. Preserve this product's line/area semantics and any deliberate comparison treatment.
