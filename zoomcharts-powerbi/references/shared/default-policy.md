# Defaults before the first wireframe

Apply this policy whenever the skill supplies a default. Resolve applicability
from inspected analytical facts and actual instructions **before** choosing the
sketch. An agent-authored treatment, its repetition in a brief, generic design
delegation, or ordinary wireframe approval does not create an exception. Apply
routine defaults silently; do not create another user questionnaire.

An exception must be scoped to the affected setting/panel and independently
supported by a treatment-specific user instruction, an original artifact that
predates this task, or an observed analytical/rendering constraint that makes the
default inadequate. Another attractive style, a generic "monthly comparison"
rationale, or a constraint manufactured by the agent's layout is insufficient.
First recompose a self-created layout problem. Follow existing option/approval
rules only when a genuine unresolved decision or material departure needs them.

## Shipped temporal treatment safeguard

`scripts/default_policy.py` shares the single-unsplit-series area rule across
planning, presets and saved review for Filter Line, Timeline and TimeSeries.
It uses product, plotted-series count, category split, actual/reference comparison
and stack context. It does not turn multiple, categorical, stacked or comparison
series into areas. Other skill defaults retain their own applicable checks;
this module is not a universal formatting engine or a replacement for capabilities.

For plans, a simple `kind:"time"` represents one plotted measure. A `cartesian`
sketch supplies explicit `series`. A real category split can be declared as
`analysis.category_field` (the inspected source field); requested stacks use
`analysis.series_profile:"stacked"`. Same-unit overlap examples need comparison
labels and actual `reference_value` rows. Do not invent these facts to bypass the
default. Compare them with actual bindings when authoring; a changed question or
series structure needs reassessment, not merely a refreshed provenance record.
Use the stable `visual:"timeline"`, `"timeseries"` or `"line"` identity when the
product caption is custom. Human-facing wording must not hide product identity.

Resolve into a **separate task-owned output**, then use that output for both
preflight and wireframe rendering:

```text
python -B <skill>/scripts/resolve-defaults.py --plan <task>/plan.json --output <task>/resolved-plan.json
python -B <skill>/scripts/render-report-plan.py --plan <task>/resolved-plan.json --check
python -B <skill>/scripts/review-design.py --plan <task>/resolved-plan.json
python -B <skill>/scripts/render-report-plan.py --plan <task>/resolved-plan.json --output <task>/wireframe.html
```

The resolver fills a missing treatment with the applicable default and records
`configuration_review.default_resolution`: rule id, inspected facts, default,
resolved treatment and exception provenance. It rejects a conflicting authored
draft without valid provenance. Remove that unsupported choice to use the default;
do not relabel it as user-selected. Preflight rejects missing/stale records and
mismatched treatments before generation. Inspect the actual illustration too:
a correct record does not prove a faithful sketch.

## Exception provenance

Use `configuration_review.series_treatment_decision`. Its `scope` must equal the
panel id. In a fictional scenario whose user instructed "Use monthly columns":

```json
{
  "treatment": "columns",
  "basis": "user_selected",
  "scope": "trend",
  "evidence": "The user explicitly selected monthly columns.",
  "source": {
    "kind": "user_instruction",
    "reference": "Actual treatment-specific user message",
    "instruction": "Use monthly columns."
  }
}
```

Other supported bases:

| Basis | Source kind | Required independent evidence |
|---|---|---|
| `preserve_existing` | `existing_artifact` | `reference` identifies the original artifact/visual; `predates_task:true`. A draft generated in this task does not qualify. |
| `analytical` | `observed_constraint` | `reference` identifies inspected data/capability or render evidence; `observation` states the constraint; `default_inadequacy` explains why the default cannot meet the task. Recheck the outcome after correction. |

All decisions need `treatment`, `basis`, `scope`, and concrete `evidence`. A source
needs its matching kind and reference; user sources also need the actual
instruction. Inspect those sources; nonempty strings and `predates_task:true`
cannot prove truth. Do not copy fictional examples as task authorization.

## Authoring and saved review

After binding real fields, reuse the same resolved plan:

```text
python -B <skill>/scripts/resolve-preset.py --visual timeline --visual-json <task>/visual.json --plan <task>/resolved-plan.json --panel-id trend --output <task>/resolved-preset.json
```

For a focused existing-visual operation without a plan, `--series-decision
<task>/decision.json` accepts the same exception object. `--series-treatment
preserve` additionally requires `basis:"preserve_existing"` and an actual incoming
treatment. Explicit `line`/`columns` arguments alone are not provenance. Under
`auto`, incoming columns without exception evidence resolve to area; inspect the
source first and supply preservation evidence for genuinely pre-existing styling.
Preservation evidence must match the actual incoming existing type even under
`auto`; it cannot be used to assign an unrelated new type.
The raw preset's column/line template is not the final conditional default.

Merge only resolved `objects`; keep policy records outside PBIR. The preset's
`resolution.defaultResolution` must match planning facts and evidence. Saved review
checks effective types, direct/normalized conflicts, planning-to-binding context
and the same exception record. Every non-area type in an eligible context requires
provenance, including columns. Missing/inherited types remain unresolved. Review
the saved boundary, visible lighter fill, units, opening state and whole page;
helpers do not inspect pixels or grant interaction permission. Existing delivery
checks and scoped limitations remain applicable.

## Self-contained acceptance examples

The [example plans](../../assets/examples/default-policy/area-plan.json) use
fictional data/instructions, not private files or prior chats. Run each through
`resolve-defaults.py` into a task-owned directory:

| Plan in `assets/examples/default-policy/` | Expected result |
|---|---|
| `area-plan.json` | Resolves to area for the first wireframe. |
| `user-columns-plan.json` | Preserves columns with the fictional treatment-specific user instruction. |
| `preserve-columns-plan.json` | Preserves independently existing columns; its source visual is included as `existing-timeline.json`. |
| `agent-columns-rejected-plan.json` | Exits nonzero; an agent plan cannot authorize its own override. |

These are public workflow examples. Development regression suites remain separate.
Validate the public package independently with Python 3.10+ and the documented
authoring prerequisites. No instruction or provenance checker guarantees correct
agent judgment or flawless execution.
