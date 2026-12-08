# Proposal inputs and selected-feature fidelity

Resolve applicable defaults before sketch selection using the [shared default policy](default-policy.md). Use its resolved plan through first-wireframe preflight, authoring and saved review. An agent-authored treatment and ordinary approval cannot authorize a departure from the skill default.

Apply the [enforced planning, composition and delivery contract](enforced-design-contract.md). Generic delegation means applying the skill fully; it does not waive configuration choices or checks. Start analytical pages with five complementary charts, default horizontal bars to at most 30% of page width, and carry applicable outcomes into saved-report review.

Use the existing task-owned plan/brief, not a second approval document. Keep actual selections and their defining features from options through wireframe and build. The latest explicit user choice/correction is authoritative. Selection does not replace Microsoft's build approval.

Before generation, use the [decision and sketch preflight contract](planning-checks.md) for per-panel `configuration_review`, defining `sketch_requirements`, explicit cartesian series/axes, hierarchy cues and visible fallback declarations. Do not invent drawing properties or assume a valid panel depicts all promised features. The renderer flags unsupported instructions and exposes insufficient label space; inspect and correct the resulting view before approval.

## Compact mapping

Give relevant panels stable `id` values. `selected_configurations` entries carry `id`, `choice`, `panel_ids` and `required_features`. A panel's `configuration` and `features` describe the actual sketch treatment, not a wish list. For example:

```json
{
  "selected_configurations": [{
    "id": "location-treatment",
    "choice": "Nodes with source distance contours",
    "panel_ids": ["locations"],
    "required_features": ["reach"],
    "runtime_checks": [{
      "visual_id": "REPLACE_WITH_REAL_VISUAL_ID",
      "roles": ["latitude", "longitude", "nodeReachRadius"],
      "settings": [
        {"object": "shapeLayer1", "property": "show", "literal": "true"},
        {"object": "shapeLayer1", "property": "layerType", "literal": "'nodeReach'"}
      ]
    }]
  }]
}
```

The example illustrates the mapping structure, not universal role/layer names. Resolve the actual product's field contract, real visual ID, enabled reach layer, distance unit and expected literal values. Check these alongside independent business totals. Before build, omit `runtime_checks`; after build, missing checks remain explicitly unverified. Never declare a feature present solely to satisfy this helper. If the user selected icons, a comparison treatment or a hierarchy, track that feature just as deliberately.

## Structured sketches

The initial sketch follows the [wireframe precedence rule](required-behavior.md#skill-compliant-wireframes-and-user-overrides). Record deliberate user overrides with their affected panel/rule in the existing brief; do not invent an override from ordinary approval. For organizational Graph sketches use `kind:"graph", node_type:"card"`, stable node IDs, name in `label`, optional `role` and embedded raster `image`, normalized `x`/`y`, and explicit `links`. Badges derive distinct direct children in the illustrative links; optional nonnegative `child_count` depicts a source-supported full count when the sketch is only a subset. These are illustrations, not runtime badges or interaction tests. See [the fictional organizational example](../../assets/wireframes/example-organizational-plan.json).

Donut sketches accept `category_identification:"legend"` for an identifying top-inline legend with values/percentages beside slices and no repeated category names there. `"slices"` retains slice-led identification; use `label_layout:"outside"` where appropriate. Legacy data rows may retain an RGB `color` as intent metadata; the complete wireframe is displayed in grayscale, including images. Do not treat those RGB values as approved report colors. Assign and verify the actual mark/legend mapping during report creation. These sketch options do not establish actual runtime selectors. Plan suitable container proportions before rendering; inspect ring, legend and label balance rather than stretching panels to fit a template.

Map panels accept `preview_data` with `unit`, `scope`, optional `category_labels` and three representative `locations` (`name`, `value`) matching the bundled sourced geography. They remain illustrative. Other geography needs sourced projected geometry, never fabricated paths or renamed unrelated cities. Reach uses `configuration: "reach"`; categories can use `category-colors` or `category-icons`, with identities explained. The bundled contours are 80 km; do not relabel them as another distance.

Table panels can use aligned columns and rows directly:

```json
{"kind":"table","columns":["Center","Requests","Rating /5"],
 "rows":[["Example A",120,4.1],["Example B",95,3.9]]}
```

Include ordinary panel geometry/title/product/unit fields. Time sketches default to area unless `treatment: "line"` or `"columns"` expresses the approved alternative. Keep values and units representative and explicit. Bar panels wider than 30% of the page need a structured `width_exception` with need, narrower_inadequacy and outcome_check; a width_reason string does not clear the blocking check.

The template's navigation **inside the canvas** switches pages by pointer or keyboard; there is no duplicate navigation above it. A single-page report has no page-switch controls. Top navigation precedes the title and filters; `navigation.placement: "side"` uses a separate rail. Reset includes its icon at the top-right on the top navigation row (or content header with a side rail), not the slicer row. The preview Reset is illustrative; its report action must be authored and tested as a bookmark. Set `reset:false` only for explicit omission/preservation scope.

Optional `controls` at plan or page level contain `{ "label":"Period", "value":"All", "x":32, "y":132, "w":240, "h":64 }`. They depict slicers; reserve their space and keep panels below them. Panels may include `info` for necessary explanations; legacy `subtitle` is routed to the same keyboard-accessible info button, not printed between title and plot. The selected explanation appears in the bottom information region. Optional page/plan `footer_note` is shown below the canvas (`data_note` remains a legacy fallback). Omit redundant date-period commentary when the slicer supplies it. Do not imply preview slicers filter data.

Scatter panels accept `x_axis` and `y_axis`, each with `title`, `min`, `max`; bounds must include source points. These are sketch scales, not proof of equivalent runtime controls. Point labels default to accessible hover titles to avoid collisions; `show_point_labels:true` requests visible labels when legible. Bar value labels reserve a right-aligned column inside the panel.

For category-styled Map sketches, provide `legend` items with `label`, RGB `color` for color/shape encodings, optional `shape` (`circle`, `square`, `triangle`) or `image` (HTTPS or raster data URL). Image-only entries need no invented color. The bundled three representative locations use these symbols in order, cycling if needed; use the same explicit mapping for the sketch marks and legend. This is illustrative geography, not a source join. Images replace swatches. For the actual report follow [Map legend generation](../visuals/map.md#generated-category-legend), using real category identities and observed formatting.

## Review checks

For candidate repetitive panels, optionally record `analysis.measure_ids` and `analysis.category_ids` using qualified model identities. The design helper flags the same measures across different categories or the same categories across different measures. Combine them with a field/measure parameter and use the space for another insight. A deliberate `parameter_group` or `simultaneous_comparison_reason` records an intentional exception; titles alone do not establish identical semantics. These checks supplement the [relationship safeguards](relationship-report-safeguards.md), including required Donut values/percentages, inline legends, group-color defaults and Reset spacing/sorts.

```text
python <skill>/scripts/review-design.py --plan <task-owned-plan.json>
python <skill>/scripts/review-design.py --plan <task-owned-plan.json> --report <report.Report>
```

Errors identify missing selected panels/features and mismatched configured roles/settings. Warnings flag wide bars, possible title-above-navigation and missing runtime fidelity evidence. Geometry detection is a heuristic: review actual native/custom navigation and titles visually, preserve justified exceptions, and do not automatically move visuals. The helper never edits a report or claims rendered/interaction acceptance.

Before wireframe delivery inspect grayscale navigation, selected structure, bar allocation and annotation placement. During report creation and final review inspect actual colors, derived fills and single-series area treatment separately; grayscale planning does not waive these rules. Explicitly resolve missing selected features or material departures from the brief. Apply all normal schema, source/model, saved-render and authorized-interaction checks separately.

For selected styling, record intended rounding independently of gradient and other treatments; do not mark the whole style accepted because one property rendered. Check navigation labels and a visible Reset icon/glyph at the actual page size, not only container bounds or configured icon keys. For light layouts, show retained slicers integrated with the page surface unless contrast/reference needs a separate panel. Short labels may accompany fuller page titles. Keep configured bookmark scope separate from observed Reset behavior.

## Precision and composition inputs

The wireframe accepts optional `number_format` on a panel or data row: `decimals` (0–6), `scale` (positive divisor), `prefix` and `suffix`. Defaults remain compatible; set explicit precision for ratings, currency and rounded thousands. Scatter axes accept their own `number_format`; tables accept `column_formats` aligned with columns. Donuts accept `percentage_decimals` (default 1) and default to outside category/value/percentage connector labels. Recompose for long labels rather than switching silently to legend identification. Percentages derive from original values, never from rounded display strings; rounding can still affect totals, so retain exact values in report tooltips.

Optional page `purpose`, `composition_reason` and panel `space_reason` document intent; they do not suppress coverage or sizing checks. `review-design.py` flags candidate sparse compositions across page labels, disproportionate tables/plots and dominant KPI/header allocations. A structured `coverage_exception` retains a review warning rather than automatically passing the page. See [shipped checks and worked examples](design-decisions.md#shipped-checks-and-worked-examples) for optional comparison-decision records, exception evidence and correction closure. These heuristics prompt review; their thresholds are not universal layout limits and cannot establish visual quality.

## Evidence-aware acceptance

Apply [required behavior](required-behavior.md#acceptance-and-enforcement) independently of selected-feature and geometry checks. The `--acceptance` argument (required outcome records in delivery mode) consumes concise task-owned checks with passed/failed/unverified status and evidence; it does not manufacture rendered proof. Failed rendered or interaction requirements remain errors even when PBIR checks pass. Mark user feedback that invalidates an earlier appearance pass as superseding that pass, and update the current report acceptance status before reuse.

Use the [failure classification and completion contract](design-safeguards.md#failure-classification-and-completion) for failure history, unverified reasons, blocker evidence and `--delivery` status/exit codes. An observed mismatch cannot be downgraded to unverified. Compare applicable saved treatments with a supplied design example; otherwise follow explicit user guidance, then the skill's instructions/defaults, preserving explicit user overrides.

## Comparable series in grayscale sketches

For same-unit actual/reference time comparisons, use `kind:"time", treatment:"overlap"`, `comparison:{"actual_label":"Actual","label":"Forecast"}` and a nonnegative `reference_value` alongside each row's actual `value`. The renderer uses one maximum and zero baseline, draws the wide reference behind narrow actual, and keeps both original values. Do not sum the pair or imply statistical confidence. This illustration proves neither runtime roles nor stacking; carry the selected feature into real visual checks. Shared units and actual/reference business meaning must be established from the source. Use 2–4 representative periods at conversation size; detailed periods belong in the report.

## Reference and configuration contracts

In the existing brief record style requirements separately from functional selections: what came from the reference, which options were offered, the user's actual decision, supported mechanism/dependency, affected panel/visual IDs and distinct configuration/model/render/interaction outcomes. A reason such as “reference supplied” does not establish functional selection. Planning KPI sketches must communicate intended supporting detail/progress/variance hierarchy rather than a basic card when richer composition is required. Use the reference-fidelity recipe as the implementation example; unsupported sketch detail is a renderer limitation to resolve, not a waiver.

## Horizontal comparisons and rich KPI sketch inputs

`kind:"bar", treatment:"overlap"` accepts the same comparison labels and per-row `reference_value` as time overlaps. It uses a common maximum and zero baseline, with the wider reference behind narrower actual bars. Reserve category/value label widths before allocating marks.

A single-value KPI panel accepts optional `context` and `comparison_text`, plus either `sparkline` (at least two finite numbers) or `progress` (a finite fraction 0–1). Retain true attainment in comparison text if the track is clamped, including over-target states. Units and all illustrative text must agree with the source or be explicitly illustrative. These are grayscale planning cues, not native Power BI bindings or live runtime proof.
