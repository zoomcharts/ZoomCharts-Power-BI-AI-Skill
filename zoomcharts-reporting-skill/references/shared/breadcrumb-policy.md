# Breadcrumb consistency and space

Treat breadcrumbs as a report-wide choice: enable them on every chart that supports them, or disable them throughout. This includes supporting charts with a single level, even when only another chart has a deeper hierarchy. Unsupported products are excluded, not forced to imitate breadcrumbs. Inspect exact-product support; Graph, Network and categorical breadcrumb navigation are not interchangeable. Only an explicit user instruction can authorize a scoped mixture.

Before layout, inventory the supported charts and choose on/off. Prefer off throughout when space is limited. Budget actual plot space after titles, toolbars, legends, axes and the full breadcrumb path. Do not retain breadcrumbs when they crowd marks, clip labels or hide otherwise readable categories. Do not shrink essential text or remove required categories to preserve breadcrumbs. Retain usable supported native navigation cues, such as drill-up/back/home controls appropriate to the exact product; report Reset alone does not establish a usable drill path.

When enabled, put breadcrumbs above the chart where supported and follow the existing bottom-legend rule. A local correction must recheck the complete report for consistency. An existing mixed report is a finding to resolve within authorized edit scope, not permission to change a review-only report.

## Planning record

Record the decision and content-based space assessment in the task-owned plan. For example:

```json
"breadcrumb_policy": {
  "mode": "off",
  "space_limited": true,
  "space_assessment": "Compact supporting charts need the available height for readable categories and values. Native drill-up controls retain the path."
}
```

For `mode:"on"`, assess each supporting chart's full path and meaningful plot area; do not infer adequate space from its panel dimensions alone. An explicitly requested mixture uses `exception:{"user_instruction":"actual instruction","visual_ids":["actual-saved-visual-id"]}`. The IDs identify exceptions to the overall mode. Replace illustrative content with task evidence. A generic approval, a useful single breadcrumb or an agent-authored preference is not an exception.

This is review metadata, not a wireframe rendering switch. Verify that the chosen sketch actually depicts the intended navigation; use an explicit supported fallback for treatments the renderer cannot depict. Run the normal planning preflight. The helper validates a supplied record's shape and flags `mode:"on"` with declared limited space; it cannot judge the truth of the assessment or authenticate a quoted instruction.

## Shipped saved-report check

Python 3.10+ and the complete skill package are required for these checks. No Power BI host is needed to inspect saved settings:

```text
python -B <skill>/scripts/review-design.py --plan <task-owned>/plan.json --report <report.Report>
python -B <skill>/scripts/review-design.py --plan <task-owned>/plan.json --report <report.Report> --acceptance <task-owned>/acceptance.json --delivery
```

The shipped `scripts/breadcrumb_checks.py`, called by the review helper, inventories all report pages and all saved visuals, including visuals absent from plan mappings. It discovers supported Filter products from skill-relative capability snapshots. It flags mixed explicit on/off settings and policy mismatches. Missing, selected or expression-driven settings remain unknown, rather than silently becoming off. Noncatalog products, requested Pins and product/version differences require exact metadata and manual host inspection; the bundled check does not claim exhaustive support discovery outside its catalog. Inspect non-ZoomCharts products manually where applicable.

The helper emits `report/breadcrumb-review` with a current `saved_fingerprint`, the supported visual inventory and required aspects. For a passed record, supply that fingerprint as `reviewed_fingerprint`, `aspects_reviewed` covering `consistency`, `plot_space`, `label_visibility`, `navigation` and `state_scope`, plus `viewport`, `state_scope` and concrete `evidence`. When saved settings are unknown, also supply `effective_state_evidence` from the host. A geometry, binding, setting, page or policy change invalidates the record.

Inspect the saved opening view and representative deeper paths at normal page size. Count required visible categories and check labels, plotted marks and navigation before and after the space correction. Record an observed failure as failed until corrected and reobserved. When capture or interaction testing is unavailable or unauthorized, retain the affected outcome as unverified with the standard reason and scoped note; do not turn an opening capture into a drill-state pass. Matching settings, a valid record or a successful structural check does not establish rendered fit or working navigation. These checks guide execution and do not guarantee flawless agent behavior.
