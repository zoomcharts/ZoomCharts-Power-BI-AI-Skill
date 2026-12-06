# Canvas, reference and control safeguards

These requirements apply during planning, authoring and saved-report review.
They are shipped with the skill; no personal setup or previous chat is required.
Use Python 3 for the public checks below. Keep plans, acceptance records and
rendered evidence in the task workspace, outside the installed skill.

## Canvas authorization

**Use 1920 × 1080 for report pages.** Use another size when the user
specifically requests it. For an agent-proposed change, explain the benefit,
propose exact width and height, specifically ask whether changing the page size
is acceptable, and wait for explicit agreement before changing the proposal or
report. Reuse the user's already supplied size or approval for those dimensions;
do not ask again for the same scope. Readability, content density, a reference image's proportions, general
design delegation and ordinary wireframe approval do not grant that permission.
Fit the composition to the canvas. Do not silently enlarge it to solve crowding.
Preserve the same dimensions from proposal through saved PBIR and final review.
Phone layouts do not implicitly authorize changing the report canvas.

Record an exception in the plan with the actual instruction, not an invented
approval. The checker validates the record, not its truth in the conversation:

```json
"canvas_authorization": {
  "kind": "user_specified_size",
  "instruction": "Please use a 1440 by 900 canvas.",
  "width": 1440,
  "height": 900
}
```

Alternatively use `kind: "user_authorized_adjustment"` with the actual question
in `question`, the explicit reply in `instruction`, and the approved `width` and
`height`. For example, ask "May I change the page to 1440 × 900 to suit the intended
viewing window?" and record the actual answer. A different proposed size needs
its own approval. Generic permission to make design decisions is insufficient.
Explain the approved size in the proposal. Generic
exception/delegation fields cannot waive this rule. The wireframe uses one common
root `width` and `height`; split differently sized proposals rather than using
ignored page overrides. This helper supports a common report-wide authorization;
page-specific instructions require separate manual scope verification and must
not be broadened to other pages. On a narrow existing-report edit, an
unresolved canvas finding does not authorize resizing unrelated pages: preserve
the user's scope and report the limitation or obtain the needed size direction.

## Reference inventory before layout

Use the [design authority and appearance checklist](reference-fidelity.md#design-authority-and-appearance-checks) for every applicable treatment. Compare with the supplied example; for unspecified treatments or no example, use explicit user guidance, then skill instructions/defaults. Explicit user changes override the corresponding reference treatment. Do not convert an example's colors, borders, shading or dimensions into universal defaults.

When a reference is supplied, set `design_reference` to a task-owned source
description and create `reference_style`. Inventory navigation orientation and
icons, palette, surfaces, typography, spacing and controls. Record absence when
an aspect is absent. Include distinctive marks or other relevant features too.
Use one feature record for each meaningful decision; do not reduce a reference
to rounded panels and one hue.

```json
"reference_style": {
  "features": [
    {
      "id": "navigation-rail",
      "aspect": "navigation",
      "observed": "Vertical icon navigation with a selected-page indicator",
      "treatment": "preserve",
      "implementation": "Left navigation rail with meaningful icons and active state"
    }
  ],
  "palette_roles": [
    {"role": "structure", "treatment": "Pale neutral surface", "application": "Canvas and panel grouping"},
    {"role": "accent", "treatment": "Secondary saturated hue", "application": "Selected controls and highlighted categories"}
  ]
}
```

The snippet illustrates one feature only; a complete inventory covers all six
required aspects. `treatment` is `preserve`, `adapt` or `omit`; the latter two
also need `reason`. Respect explicit user requirements. Explain material
departures before implementation; ordinary design judgment needs no additional
approval, but cannot override user requirements or the canvas authorization rule.
Analytical chart choices still follow the separate configuration-choice workflow.

Inspect the wireframe against the inventory before requesting approval too.
Inventory fields describe decisions; they are not executable renderer settings.
Verify that the selected preview method actually depicts preserved navigation,
icons, control arrangement and spacing. If a renderer cannot represent a defining
feature, use a supported faithful preview method or resolve the limitation; do
not silently show the renderer's default layout as the agreed reference treatment.

Assign reference colors to meaningful structural, primary/secondary, accent and
semantic roles where applicable. A multicolor reference should not silently
become a single-hue report. Do not add arbitrary series or force every sampled
color into data marks. State why unused roles are unnecessary. Maintain consistent
category/priority meaning across pages, readable contrast and accessible redundant
cues. Judge the visible balance of surfaces, controls and charts together.

## Separate rendered outcomes

These checks cover the agent's own design/configuration choices whether or not a reference is supplied. Attribute an agent-created defect to those choices; do not describe it as reference fidelity or user approval. Existing rules still apply when a wireframe looks acceptable.


Run the public checks, then review actual saved whole pages at intended viewing
size, comparing the reference and the report at equivalent proportions. Review
each feature, including departures, plus a separate palette outcome. Preserve
reference navigation orientation, icon use and active states when recorded as
preserved. Theme JSON and a matching wireframe are not saved-render evidence.

Every text button needs its own composition outcome: visible padding above,
below and beside the text, balanced alignment and no clipping. An icon-plus-text
button also needs a visible icon-to-text gap and balanced combined group. Use
supported controls and budget the icon, gap, measured text and outer padding
together; there is no universal pixel gap. For Reset, retain the icon-left recipe
in [reference fidelity](reference-fidelity.md). Inspect the saved default state
and authorized hover/focus states. State unavailable states explicitly; this
review grants no live-interaction permission. A failed gap remains failed until
the original outcome is rechecked after correction, including whole-page context.

`review-design.py` discovers saved native action buttons with declared text,
including text-only buttons and those with explicitly hidden icons. For theme-only
or separately drawn icon/text compositions, add:

```json
"button_compositions": [
  {"id": "reset", "page": "Overview", "visual_ids": ["resetButton", "resetIcon"]}
]
```

Map every component; automatic discovery is conservative and cannot find every
custom control. Manually inventory the remaining icon/text controls. Missing or
conditional properties require review, not an assumed pass.

```text
python -B <skill>/scripts/render-report-plan.py --plan <task>/plan.json --check
python -B <skill>/scripts/review-design.py --plan <task>/plan.json --report <report.Report>
python -B <skill>/scripts/review-design.py --plan <task>/plan.json --report <report.Report> --acceptance <task>/acceptance.json --delivery
```

The review emits `required_outcomes` including `<page>/reference-fidelity`,
`<page>/palette`, and `<page>/<visual-or-composition-id>/button-composition`.
Pass records need `id`, `status`, concrete rendered `evidence`, intended `viewport`,
all emitted `aspects` in `aspects_reviewed`, and `reviewed_fingerprint` copied
from the current requirement **after observing the current saved render**.
Reference records also need all inventoried IDs in `features_reviewed` and a
`reference_observations` object mapping each feature ID to a concrete comparison
of the example and saved result, including applicable user changes or justified
departures. A list of IDs or a generic whole-page pass is insufficient. Button
records need `padding_observation`, `states_reviewed` including `default`, and `state_scope` explaining
reviewed or unavailable hover/focus states. Keep an unverified outcome scoped
with `note`; never call it passed. Existing failed/corrected-outcome rules apply.

Fingerprints cover saved page definitions, visual formatting/geometry/bindings
and available report/theme JSON. Changes invalidate evidence conservatively;
review again after changes to fonts, padding, placement, size or palette. They
do not detect every external font, custom visual runtime or environment change;
recheck when those affect appearance too. The helper validates declarations,
dimensions and freshness, not pixels, user authorization, contrast or the truth
of evidence. An inventory cannot prove that all reference features were noticed.
Rendered observations remain necessary. These safeguards improve consistency;
they do not guarantee flawless execution.

## Label and control acceptance

The shipped `review-design.py` also emits `<page>/<visual>/label-clearance` for applicable column/bar products (and unresolved inherited series types), plus `<page>/slicer-typography` when a page has multiple native slicers. These requirements apply without a design reference. The helper uses shipped Filter identities and warns about conflicting direct/normalized placements and differing explicit slicer sizes. Theme-inherited or equal values remain subject to rendered inspection. Inventory other applicable labels/custom slicers manually; discovery is not exhaustive.

Use the common evidence, viewport, aspects and fingerprint fields above. A passed label outcome additionally needs `clearance_observation`: describe separation of ordinary values/totals from terminal edges and the smallest segment's insets or deliberate suppression; note absent roles and meaningful exceptions. Also compare the effective text/fill/border treatment against the example when provided, otherwise user guidance and skill instructions. A passed slicer outcome needs `role_comparison`: describe header-to-header and selected-value/date-input appearance, including weight/scaling and any justified hierarchy. Every passed button outcome needs `padding_observation` describing visible outer clearance; icon/text compositions additionally need `gap_observation` describing their visible internal gap and balance. A generic "looks good," property list or successful screenshot capture cannot replace these observations.

For a self-contained fictional stack review, an observation could state: "The total is wholly above the stack with visible separation. The broad segment's text and background remain inside with clearance on all sides; the thin segment has no optional label, with its value retained in details." A failed observation would state: "The total crosses the column top; a small segment label touches both boundaries." For slicers: "Both headers share apparent size/weight, and the date entries match the dropdown selection text; headers are deliberately quieter than values." These illustrate evidence content, not universal dimensions, report content or fabricated evidence to copy into a real acceptance record.

Missing, stale or incomplete observations block a delivery pass. Record a scoped `unverified` limitation when inspection is unavailable; an observed failure stays failed until corrected and reobserved. Review at intended whole-page size plus a detail view when needed. The public checker validates evidence completeness/freshness, not pixels or the truth of observations. It grants no interaction permission and cannot guarantee correct agent judgment.

## Plot space, centering and annotation evidence

Apply the [rendered review procedure](layout-and-readability-review.md#plot-space-visible-centering-and-annotation-placement) before the first wireframe and to the final saved report. The shipped `review-design.py` adds independent saved requirements:

| Outcome ID | Discovery | Additional fields for a passed record |
|---|---|---|
| `<page>/<visual>/plot-space` | Shipped Cartesian ZoomCharts identities and covered native Cartesian types | `plot_space_observation`: describe plot bounds, the axis-label/legend bands and avoidable space reclaimed or justified. |
| `<page>/<visual-or-composition>/button-centering` | Native text action buttons (including expression-bound text), page/bookmark navigators, and declared `button_compositions` | `centering_observation`: compare visible opposing clearances and identify whether the label or combined icon/text group is centered; explain any intentional asymmetry. Also supply `states_reviewed` containing `default` and `state_scope` for authorized or untested states. Review every navigator label. |
| `<page>/annotation-placement` | Every saved page, including pages without extra commentary | `placement_observation` and an `annotations` inventory covering every native textbox and any additional explanation/custom text surface identified in manual review. |

All three use the existing `evidence`, intended `viewport`, full `aspects_reviewed` and current `reviewed_fingerprint` fields. Missing observations or changed saved geometry, formatting, text, bindings or theme block a pass until a fresh review. Settings such as center alignment or axis height are diagnostic inputs, not evidence of visible results. An observed mismatch stays failed, with before/after correction evidence; unavailable or unauthorized state inspection remains separately unverified. Reviewing default appearance does not require clicking a button.

Each `annotations` entry has a unique existing `visual_id`, `role` (`title`, `identifier`, `label`, `legend` or `commentary`), `placement` (`point_of_use`, `footer` or `info_control`) and a specific `purpose`. An empty list is valid only when there are no native textboxes or other extra explanations. Classifying text as a title/label does not prove that classification: inspect the actual content and relationship to the analysis. Essential titles, labels and legends remain at their point of use; extra commentary belongs in an accessible info control or consistent footer. Review redundancy and keyboard/non-hover access, including notes embedded in other visuals that automatic discovery cannot find.

A local `commentary` entry with `placement: "point_of_use"` additionally needs `exception_basis` (`user_requested` or `interpretation_need`), a concrete `exception_reason`, and nonempty `related_visual_ids` identifying existing related visuals. Confirm in the render that the note is visibly attached to that analysis. Neither available blank space nor a generic rationale justifies detached commentary.

For example, a fictional inventory entry for an existing footer textbox could be:

```json
{"visual_id":"scopeNote","role":"commentary","placement":"footer","purpose":"Explain which cohorts have comparable reference values."}
```

The associated rendered observation must describe its actual consistent footer location and accessibility. Do not copy fictional observations as evidence. Automatic discovery is limited to known visual identities/native textboxes; add other applicable Cartesian plots, custom buttons and embedded notes manually using the same outcome IDs and evidence fields. The helper checks required records, inventory coverage and freshness; it cannot measure empty bands or glyph positions, infer semantic intent, judge screenshot pixels or establish the truth of a pass. No fixed pixel spacing or report-specific layout is prescribed.

## Icon, gradient and map surface outcomes

Run `review-design.py` against the saved report as above. Its distributed
`mark_surface_checks.py` uses skill-relative capability metadata and standard
library Python; it does not depend on a particular report, external test suite
or local account. It adds these independent outcomes:

| Outcome suffix | Automatic discovery | Additional passed-record fields |
|---|---|---|
| `/gradient-treatment` | Exact shipped Filter products declaring `fillSettings.gradient` with `derived` | `gradient_observation`: compare visible gradient/direction, palette bases, semantic highlights, effective overrides, contrast and reset formatting. `color_effect_observations` must map `ordinary`, `highlighted` and `conditional` to concrete observations or reasons each case is absent. `color_effect_state_scope` distinguishes relevant inspected data/filter states from authorized but untested or unavailable states. Explicit non-derived modes also require `gradient_exception` with `basis` (`user_instruction` or `design_reference`), the actual fill `instruction` and affected `scope`. Palette, highlight or conditional color assignments alone are insufficient. |
| `/icon-surface` | Bound image roles in shipped Filter products, native image visuals, and declared `icon_surfaces` | `icon_surface_observation`: describe source-artwork and container backgrounds, transparency or deliberate rounded treatment, clipping/contrast, and matching legend symbols. For photographs or meaningful supplied artwork explain the applicable surface treatment rather than forcing icon styling. |
| `/map-label-density` | Shipped Map and Shape Map identities | `label_density_observation`: describe the densest opening region, required/optional labels, deliberate visibility policy and usable identity/value detail. Include `state_scope` distinguishing inspected opening/detail and authorized interactions from untested states. |
| `/reach-visibility` | Those maps with a bound `nodeReachRadius` or configured nodeReach layer, including disabled layers needing review | `reach_observation`: describe smallest/largest factual radii, units, overview/detail visibility, icon occlusion, outline/fill/layering and extent framing; disclose scale limits. Include `state_scope`. |

Each uses the common `evidence`, intended `viewport`, full `aspects_reviewed` and
current `reviewed_fingerprint` fields. Missing observations or stale saved-state
fingerprints block a passed delivery record. Existing failed/unverified rules
still apply; an enabled layer, transparent asset, gradient setting or populated
screenshot alone does not establish a rendered pass. Recheck the relevant outcome
after a palette, icon, node-size, label, framing or reset-format change. Changes
to externally hosted or model-embedded image bytes may not affect the PBIR
fingerprint: inspect again when those assets change too.

Treat resolved color and fill effect independently during this review. A category
highlight or conditional rule changes the base color without automatically
disabling the gradient. Verify both the color rule and the visible effect on
representative marks for every applicable color source, including relevant
authorized dynamic states. Do not mark an affected dynamic outcome passed from
a static example alone; keep unavailable or untested behavior scoped as
unverified. If a runtime cannot combine the chosen color mechanism and gradient,
record the exact supported route attempted and the evidenced capability limit,
then resolve the treatment explicitly. Do not disable the color rule, invent a
property or silently use solid fills. The helper requires separate observations
and scope; it cannot infer semantic highlights, prove all color rules were
inventoried or establish the truth of an absence claim from PBIR alone.

Discovery is conservative. Add a plan declaration for icon-bearing surfaces the
helper cannot infer, such as configured Graph images, control glyphs or separately
drawn legend symbols, using existing visual IDs:

```json
"icon_surfaces": [
  {"page": "Overview", "visual_ids": ["locations", "locationLegend"]}
]
```

Keep the inventory complete through manual review. Native photographs are
discovered as candidates, not classified as icons. Product identities do not
prove a property is active in every state. Map/Shape Map pie-node gradients use
their own supported controls and need manual review; ordinary image nodes have
no inferred gradient. Pins, other products and externally changed runtimes
require exact capability inspection rather than copied properties. The helper
checks records, declarations and explicit non-derived candidates; it cannot see
overlap, measure opacity/contrast, verify identity access or prove evidence true.
Inspect saved renders at the intended page size and detail scale when necessary.
Exercise hover, zoom, reset and selection only within current authorization;
record untested interaction scope instead of fabricating a pass. These checks
improve consistency without guaranteeing agent judgment.

## Failure classification and completion

Carry known failures forward in task-owned acceptance records using `previous_status: "failed"` or `observed_failure: true`; do not erase them when a correction attempt fails. An observation that a required treatment is wrong is `failed`, not `unverified`, even if the remaining diagnosis is uncertain. `unverified` is for an untested state or unavailable inspection, with `unverified_reason` set to `not_tested`, `inspection_unavailable` or `capability_blocker`, plus a scoped `note`. A capability blocker also needs `blocker_evidence` naming the exact product/version or unavailable capability and the supported route that could not complete it. A blocker discovered after an observed failure does not downgrade that failure.

A failed-to-passed correction retains the original outcome, correction, distinct before/after evidence and affected whole-page review. An explicit user-accepted exception must identify the actual instruction and affected scope, then revise the governing requirement openly; do not relabel a mismatch as passed merely because it was disclosed. Do not keep changing unrelated content or seek unnecessary approval for supported corrections within the authorized task.

The public delivery checker reports `delivery_status`: `blocked` for errors, `incomplete` for scoped unverified outcomes, and `ready` only when required recorded reviews pass. In `--delivery` mode exit codes are 1 for blocked, 2 for incomplete, and 0 for ready; non-delivery checks retain their normal error-based exit code. Technical/schema success is separate from design acceptance. Continue supported corrective work; if a genuine capability or permission limit prevents completion, hand off the work explicitly as incomplete, naming what remains. Neither a status field nor complete evidence records prove the truth of a visual judgment.
