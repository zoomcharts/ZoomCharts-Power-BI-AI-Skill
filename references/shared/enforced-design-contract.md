# Planning, composition and delivery requirements

Apply this contract to generic requests as well as detailed briefs. “Use your
judgment”, “feel free to decide” and similar language delegate the work of
applying the skill fully. They do not waive configuration discovery, illustrated
choices, sizing defaults, drill review or outcome validation. Explicit user
instructions override only their affected scope. Do not invent choices for every
chart: preserve selections, silently choose when no useful alternative exists,
and show one meaningful unresolved configuration decision per turn before layout.
Only an explicit configuration-specific delegation or explicit skip can settle
that stage without presenting alternatives. Quote or reference the actual instruction.

## Five-chart starting composition

Apply [canvas, reference and control safeguards](design-safeguards.md) alongside the outcomes below. Canvas authorization is checked at proposal and saved-PBIR review. Saved reference fidelity, palette coverage and icon/text button composition have independent required outcome IDs and freshness checks; composition approval does not substitute for them.

Start ordinary analytical pages with five complementary charts and compact
supporting KPIs. Count charts, not tables, KPIs, controls or alternate states.
Four needs a content/readability rationale; three needs an identified central
view with a substantive space requirement. A graph, map, scatter or bubble family
alone does not justify that requirement. Record-focused pages, genuine source
constraints and explicitly restricted requests can justify other counts. Add no
filler. Review whether substantial panels can be smaller and whether useful
analysis has been omitted; neither five nor three is proof of compliance.

For fewer than five charts, page `coverage_exception` needs `kind`, `evidence`
and `outcome_check`. Kinds are `content_readability` (four charts), `complexity`
(three charts, also requiring `central_panel_id` and `space_requirement`),
`records`, `source_limits` or `user_scope`. State the actual content, task or data
constraint. Verify it against the rendered page, rather than accepting the label.

## Thirty-percent horizontal bars

Measure the whole horizontal-bar panel against the whole page width, not the
plot area or category slot. Default maximum: **30%**. Wider panels block proposal
preflight and saved-PBIR review unless a scoped `width_exception` contains:

- `need`: the content or analytical requirement.
- `narrower_inadequacy`: why a narrower arrangement cannot meet it.
- `outcome_check`: the observable outcome to inspect in the saved report.

“Long labels” or “fits the grid” alone are insufficient. Compare a narrower
composition and check the actual root/child labels, controls and adjacent
analysis. A reason is not rendered evidence. Map the approved panel to real PBIR
visual names in `runtime_visual_ids`; an unmapped wide saved bar remains an error.

## Compact supporting KPIs

Size the complete KPI composition around the value, label and useful context,
including supporting text, trend, target, progress and surrounding backgrounds.
Do not stretch a short value into a large white block to occupy a grid cell.
Assess all associated saved visuals together, using `runtime_visual_ids` for the
complete composition. Whole-page review must consider proportions and readable
context; numerical area heuristics only flag candidates, never establish a pass.

## Donut identification

Default to **outside category names, values and percentages**, with the category
legend hidden. Preserve a genuinely independent change-indicator legend when
needed. Do not duplicate category names in slices and legend. Only an explicit
request or demonstrated accessibility/readability/member-access need justifies
`configuration_review.legend_exception`. Recompose before resorting to a legend;
verify actual label coverage and access to every member in saved root/child states.
The preset resolver restores named labels under `auto`, even if the input visual
disabled them. An explicit `--legend show` requires `--legend-reason`; this records
intent, not proof that the exception works. Reconcile saved selector overrides.

## Meaningful drill paths

For each analytical ZoomCharts panel inspect source levels, ordering and exact
product support. Record `configuration_review.hierarchy_review` with `status`
(`implemented`, `single_level` or `unsupported`) and specific `evidence`.
`implemented` needs at least two ordered proposal `hierarchy` levels. Configure
the actual supported roles and visible cues. Do not invent levels to satisfy a
check or confuse geographic zoom with categorical drill. A single level needs a
data/capability reason. Bindings alone never prove runtime drilling: verify a
representative child transition, connected filtering and reset when authorized.
Otherwise retain a scoped unverified outcome; this skill grants no interaction permission.

## Supplied actual and plan measures

Inspect comparable pairs proactively, not just names detected by a helper. Mark
actual/target relationships with `analysis.relationships:["actual_target"]`.
Before layout, evaluate exact-product target/reference support and illustrate
meaningful column target-vs-actual alternatives under the one-decision workflow.
An ordinary line treatment is not an automatic fallback. Record
`configuration_review.comparison_decision` with the existing `treatment`, `basis`,
`scope`, `evidence`, plus `target_configuration` (the supported mechanism and why),
`comparability` (units, periods and cohorts), and `line_reason` when choosing lines.
Actual/reference comparison is not additive stacking. A constant threshold is
not a per-category target. Verify saved roles/properties and rendered distinction.

## Review and outcome continuity

Before generating the first wireframe, resolve applicable defaults from inspected facts under [default policy](default-policy.md). Reuse its resolved plan in the wireframe, preset resolver and saved review. A draft treatment or general approval is not independent exception evidence; preserve only genuinely pre-existing styling. Existing plan inputs may need the new default-resolution record before preflight passes.

Run the public checks from a distributed skill with Python 3 and the documented
report-authoring prerequisites; they use skill-relative resources:

```text
python -B <skill>/scripts/render-report-plan.py --plan <task-owned>/plan.json --check
python -B <skill>/scripts/review-design.py --plan <task-owned>/plan.json
python -B <skill>/scripts/review-design.py --plan <task-owned>/plan.json --report <report.Report> --acceptance <task-owned>/acceptance.json --delivery
```

The design review returns `required_outcomes`: stable IDs for page composition,
separate page typography, temporal/ordered-series treatments, Donut labels, width exceptions, implemented drill paths and actual/target
treatments. Saved-report review also emits separate plot-space, visible button-centering and annotation-placement outcomes under the [layout evidence contract](design-safeguards.md#plot-space-centering-and-annotation-evidence). Carry these IDs through corrections and final review. The acceptance
file has a `checks` list; each entry has `id`, `status` (`passed`, `failed`,
`unverified`) and concrete `evidence` for passes. Unverified outcomes need a scoped
`note` and `unverified_reason` under the [failure classification and completion rules](design-safeguards.md#failure-classification-and-completion); capability blockers also need specific evidence. Known failures cannot become unverified. Delivery mode requires saved visual mappings and all applicable outcome
records. A failed outcome remains blocking. Unverified remains a reported
limitation, never a pass or an unqualified claim of compliance. Ordinary approval
does not waive agent-created deviations. Explicit user changes remain scoped.

Use the [design authority and appearance checks](reference-fidelity.md#design-authority-and-appearance-checks): compare applicable styling with a provided example; where unspecified or absent, follow explicit user guidance then skill instructions/defaults. Explicit user changes take precedence. The delivery checker's `delivery_status` separates ready, incomplete and blocked results; a zero technical-error count alone is not a completion verdict.

For drill/target implementation, add `configuration_review.runtime_checks`:
each entry has `visual_id`, `role_counts` (exact supported role names mapped to
positive minimum projection counts), and `settings` (entries with `object`,
`property` and encoded `literal`). Delivery review checks these against saved
PBIR. Drill checks must cover at least two hierarchy projections; target checks
must also specify the supported mechanism's settings. Review ordered field
identities and semantics separately. Existing selected-configuration role/setting
checks remain supported. No property names should be guessed or transferred
between families. These structural checks accompany rendered/interaction evidence.

These helpers check declarations, geometry and specified saved bindings/settings.
They cannot read the conversation, judge business semantics, validate the truth
of evidence or inspect pixels. Inspect actual illustrations before presentation,
saved whole pages at intended size, affected panels and authorized child/filter
states. Structural success cannot close an observed failure. Record corrections
and fresh evidence of the original outcome; keep failures and limitations visible.
No instruction or checker guarantees flawless execution.

The [five-chart fictional example](../../assets/wireframes/example-five-chart-plan.json) demonstrates a starting composition with compact KPI support. Other bundled focused examples have explicit demonstration scope; diagnostic examples intentionally retain findings. None is user approval or a prescribed layout.
