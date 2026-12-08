# Binding and readiness diagnostics

Before binding, use [data-preparation recipes](data-preparation.md) for grain, target allocation, identities, geographic aggregation and snapshot inputs. Carry model changes into the semantic-model workflow. During broad planning, [exploration planning](exploration-planning.md) defines source/target interactions before settings are authored.

## Establish a minimal valid query

Before first host load run `python <skill>/scripts/review-design.py --report <report.Report>` for bookmark filter placement and inactive native-table projections. With actual compact model metadata, add `--model-metadata <compact-metadata.json>` for same-table name collisions; see [build-input safeguards](authoring.md#build-input-and-persistence-safeguards) for the input shape. Inspect generated M identifiers: percent-bearing columns require quoted identifiers such as `[#"Discount %"]`. Use Microsoft's model validation for actual M/DAX semantics; the reviewer is not an M parser.

When converting a matrix to a native table, rebuild roles/projections and reconcile every active flag, hierarchy setting, measure and sort field against native metadata. Changing `visualType` alone can retain a collapsed/team-only result. Exception tables should open at useful individual detail, include the gap measure used for sorting, and retain stable identity/context for duplicate display names. Reconcile visible order and totals, then after Reset where authorized.

Resolve the exact product, variant, role mapping and package metadata. Start with required roles and real model fields; verify one minimal instance before repeating it across pages. Keep `field`, `queryRef` and `nativeQueryRef` at their declared locations. Different expressions need distinct native query names; repeated use of the same expression across roles need not create a second identity. A field label, an aggregate and a field-parameter projection are different concepts.

Use the [point-chart identity checks](point-chart-review.md#entity-identity-and-aggregation-diagnosis) for Bubble/Scatter and the [Timeline contract](../visuals/timeline.md#package-verified-binding-contract) for temporal axes. Check Open/Close or other date relationships deliberately. Whole-record financial or effort totals grouped by an opening date describe cohorts; snapshot measures need an explicit snapshot date and filter policy. Do not infer event-period revenue, effort or backlog semantics from a date binding.

If Timeline is planned, apply its [modeling and DAX preflight](../visuals/timeline.md#modeling-and-dax-preflight) while preparing date columns and hierarchies. Verify documented input names and numeric unit semantics before writing or accepting Power Query/DAX definitions; visual binding and unique native query names do not replace this model check.

## Verify eligible categories and values

Run the visual's full query, including auxiliary tooltip roles, against the model. An unrelated nonblank tooltip measure can retain a category whose primary measure is blank. Check intended exclusions, blank members, zero handling and every member of a small ordinal set. Correct eligibility through the model/query or supported filters without removing legitimate zero-valued categories. Verify that grouped Others preserves the full eligible total and that ratios/averages use the intended weighting.

For a compact comparison, inspect the rendered category set and viewport. Tune supported category-unit sizing or panel allocation when a small set needlessly scrolls; preserve readable text and logical risk/age order. Do not hard-code universal category heights. In tables/matrices, verify requested measures as well as row identities, totals and column fit; suitable Rows/Values roles, explicit widths and wrapping may be needed. For a requested flat detail table, confirm actual populated individual rows for the chart dimensions, with the expected measures under relevant selections. A collapsed hierarchy or populated header alone does not satisfy detail coverage. Use a matrix when hierarchy/subtotals serve the intended analysis or were explicitly requested.

## Distinguish evidence levels

- **Structural:** identity, registration, roles, query names, formatting types/enums and geometry validated. Numeric-looking enum strings remain strings. Missing metadata groups remain incomplete until an exact authorized source establishes their schema; do not invent coverage, remove host-generated settings or downgrade PBIR schemas to obtain a pass.
- **Model:** eligible identities/categories, totals, denominators, weighting, date relationships and snapshot semantics reconciled independently.
- **Rendered:** marks, labels, units, colors and layout observed at intended whole-page size after loading. A successful capture or ready host alone does not prove each visual has settled.
- **Interaction:** the requested selection, parameter, drill, navigation or Reset action exercised and its settled result observed. Configuration alone is not a passed interaction test.

No screenshot input, screenshot fixture or detailed review form is required. Use authorized live Desktop inspection when available and captures only when the task/workflow calls for them. If rendered or interaction access is unavailable, complete structural/model checks and identify the specific unverified outcomes; do not infer appearance or behavior from JSON.

For transient first-visit blanks, make a bounded readiness check and revisit only the affected visual/page. Diagnose persistent query, package or host errors before retrying; repeated captures of the same failed state do not establish progress. Preserve permissions and native capture cleanup requirements.

## Reset acceptance sequence

After changing visual bindings, filters or formatting, rebuild or revalidate affected Reset state through supported native authoring. Do not fabricate opaque runtime state. Define the intended baseline and scope, then capture native bookmark state. Change a representative filter/selection and parameter; invoke Reset, allow settlement, and verify totals, intended sorting, default parameter and current-page behavior. Separately change a temporal range/unit or category drill level and test its restoration where requested. Verify the baseline again after normal save/reopen where authorized; distinguish report filters/sorting from hierarchy level and viewport restoration. Check cross-page/synced state only within the intended scope. Preserve structural filters and ranking limits. Report configured, exercised and unresolved behavior separately; a chart-local Reset is not automatically equivalent to the report action.

## Parameter, drill and reference-scope checks

A field-parameter slicer is not an ordinary label-column slicer. When an authored selection displays All while the visual uses one field, compare a native selection saved in the same report/host. The verified form can filter the hidden parameter Fields column and carry `filterExpressionMetadata` with decomposed identities and a value map. Preserve the complete supported native state through Microsoft authoring/schema checks; do not invent a universal serialization from one host version or private cache. Verify the opening label, active field, dynamic title, sort and Reset after save/reopen for every requested parameter choice.

A child Category projection, its active flag or a selected bar does not prove an internal drill. Test the exact parent-to-child transition and return, including parameter states. Distinguish cross-filtering into a responsive detail table from changing chart drill level. Verify selected-row transfer across pages when promised: a connected entity selection does not automatically populate a disconnected focus table. Prefer a supported faithful transfer; otherwise disclose a concrete searchable-focus fallback within the agreed scope.

Separate responsive totals from intentionally fixed reference populations. A context-sensitive site count used by a distribution cannot also guarantee a full-inventory KPI during a region selection. Use distinct appropriate measures and interaction scopes; verify each scope with a real selection. Count reference entities, connected nodes, isolated entities and links independently, and keep repeated entity attributes at entity grain.
