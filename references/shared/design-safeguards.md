# Canvas, reference and control safeguards

These requirements apply during planning, authoring and saved-report review.
They are shipped with the skill; no personal setup or previous chat is required.
Use Python 3 for the public checks below. Keep plans, acceptance records and
rendered evidence in the task workspace, outside the installed skill.

## Canvas authorization

**Use 1920 × 1080 for report pages.** Depart only when the user specifically
states another size or specifically gives permission to adjust canvas sizes as
necessary. Readability, content density, a reference image's proportions, general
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

Alternatively use `kind: "user_authorized_adjustment"` with the actual explicit
permission in `instruction`. Explain the chosen size in the proposal. Generic
exception/delegation fields cannot waive this rule. The wireframe uses one common
root `width` and `height`; split differently sized proposals rather than using
ignored page overrides. This helper supports a common report-wide authorization;
page-specific instructions require separate manual scope verification and must
not be broadened to other pages. On a narrow existing-report edit, an
unresolved canvas finding does not authorize resizing unrelated pages: preserve
the user's scope and report the limitation or obtain the needed size direction.

## Reference inventory before layout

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

Every icon-plus-text button needs its own composition outcome: a visible gap,
balanced combined icon/text group, vertical alignment, and no clipping. Use
supported controls and budget the icon, gap, measured text and outer padding
together; there is no universal pixel gap. For Reset, retain the icon-left recipe
in [reference fidelity](reference-fidelity.md). Inspect the saved default state
and authorized hover/focus states. State unavailable states explicitly; this
review grants no live-interaction permission. A failed gap remains failed until
the original outcome is rechecked after correction, including whole-page context.

`review-design.py` discovers saved native action buttons with declared text and
potentially visible icons. For theme-only or separately drawn compositions, add:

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
Reference records also need all inventoried IDs in `features_reviewed`. Button
records need `states_reviewed` including `default`, and `state_scope` explaining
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

Use the common evidence, viewport, aspects and fingerprint fields above. A passed label outcome additionally needs `clearance_observation`: describe separation of ordinary values/totals from terminal edges and the smallest segment's insets or deliberate suppression; note absent roles and meaningful exceptions. A passed slicer outcome needs `role_comparison`: describe header-to-header and selected-value/date-input appearance, including weight/scaling and any justified hierarchy. A passed button outcome needs `gap_observation`: describe the visible gap and balanced outer clearance of the combined icon/text group. A generic "looks good," property list or successful screenshot capture cannot replace these observations.

For a self-contained fictional stack review, an observation could state: "The total is wholly above the stack with visible separation. The broad segment's text and background remain inside with clearance on all sides; the thin segment has no optional label, with its value retained in details." A failed observation would state: "The total crosses the column top; a small segment label touches both boundaries." For slicers: "Both headers share apparent size/weight, and the date entries match the dropdown selection text; headers are deliberately quieter than values." These illustrate evidence content, not universal dimensions, report content or fabricated evidence to copy into a real acceptance record.

Missing, stale or incomplete observations block a delivery pass. Record a scoped `unverified` limitation when inspection is unavailable; an observed failure stays failed until corrected and reobserved. Review at intended whole-page size plus a detail view when needed. The public checker validates evidence completeness/freshness, not pixels or the truth of observations. It grants no interaction permission and cannot guarantee correct agent judgment.
