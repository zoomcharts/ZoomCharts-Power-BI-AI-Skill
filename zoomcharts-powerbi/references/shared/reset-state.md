# Reset visual-state example

Prefer capturing/updating the intended baseline through Desktop's native bookmark mechanism. Inspect the result rather than replacing host-generated state. When authoring a new PBIR bookmark, the pure `scripts/bookmark_state.py` helper builds a **visual-state fragment** from an intended visual baseline. It copies formatting into the required `objects.merge` wrapper, grouping/measure field expressions into `activeProjections`, and explicit query sorts into `orderBy`.

For a descending request-count ranking, the relevant fragment is:

```json
{
  "singleVisual": {
    "objects": {"merge": {}},
    "activeProjections": {
      "Category": [{"Column":{"Expression":{"SourceRef":{"Entity":"Centers"}},"Property":"Country"}}],
      "Values1": [{"Measure":{"Expression":{"SourceRef":{"Entity":"Requests"}},"Property":"Count"}}]
    },
    "orderBy": [{"Expression":{"Measure":{"Expression":{"SourceRef":{"Entity":"Requests"}},"Property":"Count"}},"Direction":2}]
  }
}
```

Replace illustrative model names with actual fields. Store this under the actual visual ID at `explorationState.sections.<page>.visualContainers.<visual>`, within the Microsoft authoring workflow's full bookmark structure. A fragment is not a complete bookmark. Preserve actual same-report schema identities and native host upgrades.

Use the actual baseline's `queryState`, grouping/hierarchy order and sort definitions. The helper does not infer structural filters from `filterConfig`, choose a baseline, or populate product-internal state. Supply the actual normalized baseline filters separately; an empty `byExpr` must not erase intentional structural ranking/page constraints. Preserve existing parameters and host-generated state rather than replacing an existing bookmark wholesale. Configure data/display/current-page/target-visual scope deliberately; a current-page reset must not be called report-wide.

Regression exercise when authorized: change a slicer and chart selection, drill a country, change a time unit/range, then invoke Reset. Check representative totals **and** descending ranks, active projections, labels, Month/root view, map extent and synced/cross-page scope. Repeat after normal save/reopen if persistence matters. Static fragments cannot prove product-internal state restoration. Activate the bookmark through the current host's documented interaction method and verify the resulting action rather than assuming button selection restores the baseline.
