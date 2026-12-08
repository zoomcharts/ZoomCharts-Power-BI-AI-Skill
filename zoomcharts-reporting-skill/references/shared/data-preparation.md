# Data preparation for ZoomCharts

Use before binding or when diagnosing totals, missing entities or filter propagation. Microsoft's semantic-model workflow owns model/DAX edits. This file specifies input semantics/reconciliation; selected guides own exact roles. Reuse correct fields rather than reshaping a shared model for cosmetic convenience.

## Route by data shape

Retain a compact reusable profile: row/entity/assignment counts, eligible populations, categories/ranges, duplicate identities, missing endpoints and large-payload presence/decoding summaries. Suppress raw Base64, binary and long text from samples. For organizational relationships, preserve person and assignment identities separately, resolve multi-role managers against supporting source attributes, and keep absent manager records explicitly context-only. Validate cycles, self-links and endpoint identities, not just counts. Exclude vacancies/structural units from employee score denominators unless the measure definition says otherwise; preserve genuine scores above 100% and do not invent time fields or classifications.

| Family | Prepare and verify |
|---|---|
| Donut / Pie | Category levels, eligible numeric measure and meaningful whole; Others reconciliation and supported numeric domain. Donut reference/KPI inputs use their own recipe. |
| Combo / Combo Bar / Line | Category grain/order, distinct metrics or additive measure split by Legend. Comparisons and additive contributions differ. |
| Timeline | Numeric calendar components with documented recognized names, finest Date/DateTime and correct relationship. Read modeling preflight before creating columns. |
| TimeSeries | Date/DateTime plus series measures; do not copy Timeline hierarchy roles. Reconcile all enabled units. |
| Scatter / Bubble | Stable entity grouping, X/Y aggregation and Bubble size at that grain; labels do not establish point identity. |
| Graph | Source/target identities, real edges, endpoint attributes and edge measure; assignment-aware keys where necessary. |
| Network | Categorical paths and measure; repeated names must not accidentally merge identities. Do not impose Graph edge roles. |
| Map / Shape Map | Coordinates, location grain, units and node/shape allocation; image/layer contracts differ from each other and native Shape Map. |
| Waterfall | Ordered opening/contributions/closing and subtotal policy; signs/totals reconcile at each useful drill level. |

## Proactive visualization enrichment

During planning identify missing supporting fields and prepare them as part of the authorized report task, across all visual families. Do not ask users to approve routine implementation choices or declare a feature unavailable merely because a supporting column is absent. Proceed with authorized enrichment while continuing independent planning; name any real unresolved dependency. Model/DAX changes remain owned by Microsoft's semantic-model workflow.

| Supporting information | Prepare and validate |
|---|---|
| Coordinates from existing addresses | Use an appropriate geocoder under applicable authorization; minimize transmitted fields, cache responses and retain provider/source identity, match precision and unresolved/approximate records. Validate country/locality, coordinate ranges and joins. An address match does not verify business occupancy. |
| Categories, groupings and hierarchies | Derive from existing attributes with documented, reproducible rules and stable parent/member IDs. Label analytical bins as derived; material business classifications or ambiguous rules need actual semantics, not invented thresholds. |
| Category images/icons | Prepare a stable category-to-image mapping, supported image encoding and missing-image fallback. Verify the exact product's URL/Base64/data-URI contract and actual host loading; related products can differ. |
| Colors and readable labels | Prepare consistent category identities and semantic mappings across pages. Use supported selectors/fields, not fabricated internal caches. Keep underlying identities separate from display names. |
| Calendars and sorting | Add necessary date components, calendar/sort keys and chronological labels; preserve the visual-specific time contract and source granularity. |

Enrichment must not invent transactions, amounts, targets, business relationships, coverage distances or other business facts. Preserve original source values and record source/derivation, transformation, units and uncertainty. Validate one-to-one/many-to-one join intent, duplicates, unmatched members and fact totals before and after adding fields; image/color/tooltip helpers must not create or drop eligible entities.

Task authorization covers routine local supporting transformations; it does not override external-transmission requirements. Reuse approval already given for the same data and destination. When specific external authorization is genuinely missing, prepare the minimal data/provider request and ask only for that authorization, rather than asking whether enrichment should happen. Do not transmit sensitive data to an unapproved provider or infer that a different destination is covered. Offer permitted local processing and continue unaffected work.

Keep preparation reproducible and refreshable. If a connector fails on source serialization, preserve the source, diagnose the actual connector and use a documented normalization/import snapshot when appropriate; supply regeneration steps and current data-path parameters. Confirm the intended offline/live model connection before exporting so earlier definitions cannot overwrite later corrections.

## Actual and target at different grains

Example sources: transactions `(Date, StoreID, ProductID, Amount)` and monthly store targets `(MonthStart, StoreID, Target)`. A target of 100 must not repeat per transaction/product.

Use shared date/month/store dimensions with unique keys and supported relationships. Keep targets at their real grain. Define whether partial dates/products preserve the month target, allocate by an agreed rule, or return blank below supported grain. Do not invent product targets. Actual product sales 30 and 50 produce store-month actual 80 and target 100, not target 200. Attainment is 80%, not an average of invented product percentages.

Carry the policy into model measures. Query store-month, multi-month, one product, partial month, missing target and zero target. Preserve BLANK versus zero and define denominator behavior. Bind original numeric measures only after reconciliation.

Also test a nonempty eligible population with **zero qualifying members**. `COUNTROWS` over an empty filtered table can return BLANK: a valid 0% coverage result must not disappear. Apply `COALESCE` to the qualifying count where zero is the intended meaning, while leaving a ratio with no eligible denominator undefined. See the [coverage example](../recipes/native-supporting-kpis.md#zero-qualifiers-versus-no-eligible-targets); do not replace all blanks with zero.

## Identities and relationships

Example employees `E17/Alex` and `E42/Alex` have edges `M1→E17` and `M2→E42`. Use IDs for identity and names for display. Multiple assignments may require assignment keys. Duplicate edges need a deliberate aggregation/de-duplication rule; self-links, cycles, disconnected entities and missing managers need intentional treatment, not automatic deletion.

Graph consumes edges; Network consumes categorical paths. For `Company→Department→Employee`, inspect whether matching department labels across companies should remain distinct. Verify actual key/label behavior before changing display labels. Query distinct nodes/edges/paths and filtered edge sets including all bound helpers. Apply Graph blank-safe helpers so nonblank focus/labels do not resurrect filtered relationships.

## Geographic locations and regions

Example orders `(S1,56.95,24.11,40)` and `(S1,56.95,24.11,60)` represent one store with sales 100. Preserve location identity and handle genuinely colocated stores deliberately. Validate latitude [-90,90], longitude [-180,180], swapped axes, nulls, impossible points and precision. Missing coordinates do not become `(0,0)`.

For decimal-point text coordinates, declare the parsing culture rather than inheriting the machine locale; for example M `Table.TransformColumnTypes(Geo,{{"Latitude",type number},{"Longitude",type number}},"en-US")` when that matches the provider format. Convert empty strings to null before numeric parsing. Test populated values and row-level errors, not only blank placeholders. Compare expected matches with live nonblank-coordinate counts and check representative countries/localities after refresh. Exclude missing coordinates from the map query through a supported structural filter; retain those entities in other report totals/detail unless the analytical scope says otherwise.

Verify geometry IDs/containment, border cases, unmatched points and allocation independently from boundary loading. Node/shape tooltips have separate grain. Cluster sales total 100; store count is 1. Reach requires finite distances and explicit km/mi, not pixel radius or implied travel time. Cluster category contributions reconcile to its measure.

## Time and snapshots

Example month-end balances Jan=100, Feb=120, Mar=110 give quarter-end 110 under a period-end rule, not 330. Flows sum appropriate events; ratios recompute numerator/denominator.

Choose a shared reporting date/cohort. Do not independently take each entity's last historical row unless required. Labels, sizes, statuses and tooltips use the same anchor. Query month/quarter/year expectations and verify visual aggregation at each enabled unit. Correct DAX at one grain does not prove zoom behavior. Follow Timeline component semantics and TimeSeries's distinct contract.

## Reconcile before replication

Start with a minimal valid visual; then add optional roles. Compare the full grouped query to independent controls for identities, totals, weighted ratios and propagation. Add tooltip/color/focus/reference roles individually when nonblank results alter category retention. Check duplicates, missing data, zeros, sparse children and filters. Propagate only after model and target visual agree; schema, rendering and interaction acceptance remain separate.

## Reuse and saved-source recovery

During first inspection, cache schema/grain, key counts, essential grouped aggregates, units, observed source date representations and caveats together. Retain minimal small dimension rows needed for options/layout (stable IDs, labels, groups, source radii); avoid caching unnecessary personal fields. This reduces repeated workbook reads without making first planning exhaustive. An unset worksheet dimension is metadata, not an empty sheet: with a streaming reader, recover/reset dimensions if necessary, then stream populated rows once for the required counts/aggregates. Compare fact and source-summary controls without adding both. Inspect an MCP export's actual file tree before relocating files; a response listing basenames does not establish a flat directory layout.

Persist only the minimal useful profiling/enrichment artifacts in the task folder. Cache geocoding per stable source key/query, including provider, response, precision, fallback chain and unresolved records; resume from that cache without losing a successful fallback or retransmitting unchanged addresses. Keep external disclosure authorization separate from report-build approval and reuse applicable authorization. A city/street match is not building precision or verified occupancy.

Connector date representation can differ from a Python workbook reader. For a confirmed ISO timestamp text input, a narrow M conversion is `if Value.Is(_, type text) then Date.From(DateTimeZone.FromText(_)) else Date.From(_)`; validate against actual source types, locale and timezone semantics rather than treating it as a universal parser. Use the Microsoft semantic-model workflow for implementation. Pending Desktop Power Query edits may overwrite an MCP live-partition fix: preserve unsaved state, apply the intended source changes, and verify the saved source-derived query and refreshed results after normal save/reopen. A temporary fixed calendar is not final source recovery.

For confirmed local timestamp text without timezone semantics, explicit `Date.From(DateTime.From(_,"en-US"))` is another narrow conversion when it matches the observed format. Do not apply either parser blindly to every source. Before replacing/exporting model definitions, check pending Power Query state through the supported Microsoft/lifecycle workflow. Applying pending queries can overwrite live or disk corrections. Back up affected pending state, reconcile only the intended query, and preserve unrelated work; do not discard or broadly delete pending files as a fix. Verify saved expressions, successful apply/refresh and absence or intentional retention of pending changes separately.

If a utility table name is reserved on the selected modeling path, choose a supported name and update all measure/visual references consistently; do not keep retrying the same invalid name. This does not justify changing an existing valid model's naming convention.

## Reusable source profile

Persist the first bounded profile with selected-focus aggregates and relevant entity reference attributes, not only portfolio totals. Reuse it for options, wireframes, implementation and reconciliation. Retain entity/reference counts and missing metadata independently of fact participation; unknown attributes stay unknown. Source dates that describe contract boundaries do not establish a monthly spending series. Image preparation should record category mapping, placeholder status, source and runtime encoding checks without changing business facts.

## Preload reconciliation for reference-led sales reports

Keep source facts, planning illustrations and design-example figures distinct. Before build, establish valid key rows (excluding explanatory/note-only rows), actual coverage dates, target grain and active denominators. Overlapping annual target tables are alternative views, not additive facts. Test actual/target context under the intended category/period selections; missing targets are not zero. Verify profit and return definitions against source measures, including shipping or returns where applicable; do not reconstruct them from plausible-looking unit prices/costs without evidence.

Transaction currency codes alone do not establish comparable reporting amounts or authorize FX conversion. Verify units or label supplied reporting units explicitly. Source-supported demo targets remain labelled demo targets. Reconcile requested monthly values independently, including the first/last month, empty future calendar periods and the chosen numeric tolerance. Do not force screenshot KPI percentages or denominators onto source data. Retain original negative values and separate business favorability from mathematical sign.

## Supplied-formula and naming reconciliation

When cancellation or return rows contain source profit adjustments, reconcile those rows before interpreting the KPI; do not silently exclude them or replace supplied GrossProfit with an assumed equation. Resolve a same-table column/measure name collision through the Microsoft model workflow, preserving the physical source-column mapping and equivalent business formula, and update all affected references. Verify K/M scaling with live numeric controls, retaining unscaled measures for arithmetic and charts.
