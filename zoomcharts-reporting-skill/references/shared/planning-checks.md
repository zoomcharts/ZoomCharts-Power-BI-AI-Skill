# Decision and sketch preflight

Apply the [enforced planning, composition and delivery contract](enforced-design-contract.md). Generic delegation means applying the skill fully; it does not waive configuration choices or checks. Start analytical pages with five complementary charts, default horizontal bars to at most 30% of page width, and carry applicable outcomes into saved-report review.

Use the existing task-owned plan, not a second user questionnaire. Before generating a wireframe, run:

```text
python -B <skill>/scripts/resolve-defaults.py --plan <task-owned>/plan.json --output <task-owned>/resolved-plan.json
python -B <skill>/scripts/render-report-plan.py --plan <task-owned>/resolved-plan.json --check
python -B <skill>/scripts/review-design.py --plan <task-owned>/resolved-plan.json
```

Both helpers check the declared decision reviews and sketch requirements. The renderer also validates data and geometry. Errors block generation; fallback warnings name exactly what the preview cannot show. These checks do not prove thoughtful consideration, actual conversation evidence, rendered readability or successful presentation. Continue the existing visual inspection and delivery workflow.

Apply the [shared default policy](default-policy.md) before choosing the sketch. Use the resolved plan for generation and authoring. Temporal treatment checks reject unsupported non-default choices and missing/stale resolution records even when configuration options were explicitly skipped. Agent planning choices and generic approval cannot become preservation/user evidence. Inspect any quoted instruction or independent source; the checker validates provenance shape and consistency, not truth.

Also apply [design decisions and outcome review](design-decisions.md). The design
helper flags candidate comparisons, sparse analytical pages across labels, and
disproportionate tables/plots. Inspect and disposition those concerns before
presenting the layout; a successful command or a reason string does not close
them. Optional comparison and coverage records document the actual decision and
scope without claiming to render a feature or verify its evidence.

## Review each ZoomCharts visual

Before layout, choose breadcrumbs on for every chart in the report that supports them, or off throughout. Inspect exact-product support and the usable plot space after titles, controls, legends and axes. Prefer off throughout when space is limited; mixed settings need an actual explicit user exception. Record the decision and space assessment using the [breadcrumb policy](breadcrumb-policy.md). A successful settings check does not establish that the visible chart has enough space.

Add a compact `configuration_review` to each proposed ZoomCharts panel. Analytical panels are treated as ZoomCharts unless `product` begins with `Native`; `visual` explicitly identifies a ZoomCharts product when using a supporting sketch such as a table fallback. Keep real selections separate from optional enhancements.

```json
{
  "id": "team-mix",
  "configuration_review": {
    "status": "supplied",
    "settled": ["Team to salesperson Donut drill"],
    "considered": ["Target indicators could add attainment context; no target comparison treatment has been chosen yet"],
    "evidence": "User explicitly requested the team-to-salesperson drill",
    "pending": ["Whether to add target indicators"]
  }
}
```

This example deliberately fails preflight because a meaningful choice remains. Present the relevant illustrated alternatives and wait for direction before layout. After the answer, record the actual selection and conversation reference, set `status` to `selected`, and clear `pending`. Do not fill these fields with fictional approvals to pass a check.

Statuses are `supplied`, `selected`, `no_choice`, `delegated`, `skipped` and `unresolved`. Every review needs specific `evidence`. Except for an explicit skip, include relevant alternatives in `considered`, explaining their benefit or why they add no useful distinction. `no_choice` needs an inspected data/capability reason; a detailed prompt alone is insufficient. Supplied/selected statuses also need nonempty `settled` selections. Any pending decision or `unresolved` status blocks layout.

Honor explicit instructions within their actual scope. Generic “use your judgment” or “feel free to decide” means apply the skill fully, including meaningful illustrated options; it is not configuration delegation. Report-wide `planning_override.mode:"delegated"` is metadata and cannot resolve individual reviews. Panel `status:"delegated"` requires `delegation_scope`, `delegation_instruction` (actual configuration-specific user instruction), nonempty `settled`, and evidence. Never fabricate these fields.

An explicit report-wide skip requires `planning_override:{"mode":"skip","scope":"configuration_options","evidence":"actual explicit instruction"}`. A panel skip requires `skip_scope:"configuration_options"` and evidence. These waive only the expressly skipped options stage, not data, composition, hierarchy evaluation, sketch checks or Microsoft's build approval. Pending choices still need resolution under the remaining scope. Neither a detailed prompt nor approval of an agent-created wireframe is an implicit waiver.

Per-panel hierarchy evaluation, actual/target comparison records, coverage and width exceptions, saved visual mappings and delivery outcomes follow the [enforced contract](enforced-design-contract.md). The renderer preflight and design helper both block missing applicable proposal records. Run `review-design.py --delivery --plan ... --report ... --acceptance ...` before handoff; inspect its `required_outcomes` and retain unverified limitations. Sample plans have illustrative selections, never real approval evidence.

## Represent the selected design

Use supported sketch inputs, not invented switches. Unrecognized panel settings and unsupported `treatment` values are errors with a page/panel identity. Put runtime-only descriptions in `description`; do not imply those descriptions are drawn. A product name or feature declaration alone does not establish a faithful sketch.

Declare defining mechanisms in `sketch_requirements`. The checker currently recognizes:

| Requirement | Supported sketch mechanism |
|---|---|
| `multiple-series` | `kind:"cartesian"` with at least two explicit series |
| `secondary-axis` | A cartesian series assigned to the labeled secondary axis |
| `hierarchy-cue` | Ordered nonempty `hierarchy` level names, drawn as a breadcrumb cue |
| `signed-values` | Cartesian series or `kind:"bar", treatment:"diverging"` |
| `reference-overlap` | Time/bar overlap with explicit comparison and reference values |

Other requirements are not automatically supported. Name their unrepresented parts in an explicit fallback or use an appropriate supported presentation outside this renderer. Hierarchy cues do not simulate drilling; a static sketch does not establish runtime capability. Preserve genuine dates/order and the existing sourced-geography rules.

For a general multi-series comparison use labeled `data` rows, explicit series fields, and axes with units:

```json
{
  "kind": "cartesian",
  "sketch_requirements": ["multiple-series", "secondary-axis", "hierarchy-cue"],
  "hierarchy": ["Category", "Subcategory", "Product"],
  "series": [
    {"name":"Actual", "field":"actual", "type":"column", "axis":"primary"},
    {"name":"Plan", "field":"plan", "type":"column", "axis":"primary"},
    {"name":"Rate", "field":"rate", "type":"line", "axis":"secondary"}
  ],
  "axes": {
    "primary":{"title":"Amount", "number_format":{"scale":1000,"suffix":"k"}},
    "secondary":{"title":"Rate %", "number_format":{"scale":0.01,"suffix":"%"}}
  },
  "data":[{"label":"Example category", "actual":1200, "plan":1400, "rate":0.24}]
}
```

Add normal panel identity, title/product/unit, geometry and decision-review fields. Series support `line`, `column` and `area`, each assigned to `primary` or `secondary`. Every field must exist as a finite number in every row. At least one series uses the primary axis; each used axis has a title with units and an optional number format. Same-axis series must have comparable units. No stacking, arbitrary series switches or automatic missing-value interpolation is implied. See the [complete comparison example](../../assets/wireframes/example-comparison-plan.json).

## Disclose limitations and fallbacks

If the renderer cannot depict a defining requirement, choose a useful supported sketch, retain the original product identity, and declare the exact omission:

```json
{
  "sketch_requirements":["map-boundary-drill"],
  "fallback":{
    "reason":"The bundled sketch cannot depict this geographic interaction",
    "description":"Table summarizes the intended levels; boundary drilling is not shown",
    "unrepresented":["map-boundary-drill"]
  }
}
```

The preview visibly labels the panel as a fallback and states its reason and omissions below the canvas; the command emits a warning. A fallback does not authorize changing the real report or prove that its requested feature is available. Resolve material changes with the user under the existing approval workflow. Do not retain unsupported drawing settings and suppress their errors with a fallback declaration.

Wrapped text uses measured widths. If the supplied panel cannot fit its rows, axes, KPI text or category labels, the preview marks `data-layout-error` and names the limitation. Inspect the render at the intended size, enlarge/recompose the affected panel, or explicitly disclose a suitable fallback. Do not shrink essential text, silently remove data, replace source values with generic marks, or treat a preflight pass as visual acceptance. Narrow displays preserve the chart structure; use an expandable view with readable supporting detail when the full canvas cannot be read.
