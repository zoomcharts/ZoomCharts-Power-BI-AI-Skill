# Planning, styling and relationship-report safeguards

Read for relationship-report planning/builds and the related correction checks. These rules complement the existing product guides; examples do not authorize report interaction, publishing or skill changes.

## Explain, illustrate, then compose

Explain the report's questions, measures, content and overview-to-detail journey before offering configuration cards. The reader should understand what selecting a site/group will reveal. A chart inventory, terse title or table of options is insufficient. Show illustrated alternatives before the wireframe; preserve the existing selection and Microsoft build-approval boundaries and honor explicit configuration-stage skips or configuration-specific delegation.

For a general Graph, offer full-network versus focus-node openings when scope is unresolved. Independently offer group colors, shapes and node images when meaningful groups and an unresolved styling choice exist. Start with different colors and a common shape. Explain image preparation and use illustrative placeholders honestly; do not infer runtime image support from the sketch. Organizational Card-node defaults remain specific to organizational charts. `render-feature-cards.py` accepts `graph_scope_settled` and `category_options_settled` to avoid replaying settled choices. An explicit feature shortlist still receives unresolved relevant alternatives; do not use a limit to hide image options.

The wireframe renderer accepts `kind: graph`, `illustrative: true`, a small `nodes` array (`id`, `label`, normalized `x`/`y`, optional `group`, `color`, `shape`, raster `image`) and `links` (`source`, `target`). Use a representative labelled sketch; preserve the chosen scope and styling in the brief. A preview is not a claim that every runtime node was drawn. Do not fabricate relationships to place isolated nodes in a connected graph.

Before allocating space, identify repeated analyses. The same measure across different categories belongs in one view with a category field parameter; the same categories with different measures belongs in one view with a measure parameter. Use reclaimed space for a different insight. Separate charts require a clear simultaneous-comparison reason. Preserve product bindings, per-state units, titles, sorting, color meaning, drill paths and defined Reset behavior through the Microsoft model workflow.

## Donut, legends and Reset presentation

Apply the authoritative [required presentation contract](required-behavior.md#donut-category-identification): category names on slices or in an inline legend, retained values/percentages, and the icon-left Reset Filters arrangement with saved-state review. Use the matching binding-aware preset and derived-gradient profile; inspect effective selectors rather than assuming a profile won.

## Graph rows must disappear when excluded

Test a related-dimension chart selection as well as a fact-column slicer. A constant class measure or `COALESCE(SUM(Contracts[Value]),0)` can keep excluded fact groups nonempty even when the responsive KPI changes correctly. Explicit DataFilter interactions cannot repair that query behavior alone. Where absent links must disappear, graph-only measures should return BLANK for empty fact context:

```dax
Graph Value = SUM('Contracts'[Value])
Source Class = IF(NOT ISEMPTY('Contracts'), "category1")
Target Class = IF(NOT ISEMPTY('Contracts'), "category2")
```

Adapt actual table/class names; use columns or other correct expressions where appropriate. Keep zero-friendly inventory measures separate when zero rows are intended. Before rendering, compare the actual visual's grouped query at baseline and under a known dimension key, including every measure-bearing appearance/helper role. A synthetic regression can use three links (A→X, A→Y, B→Z): baseline 3, selecting site A 2, selecting an isolated site 0. Compare independent source links with observed query rows by stable link ID and directed source/target endpoints; report missing links, unexpected links and changed endpoints separately. Equal counts alone cannot catch wrong links. Do not infer live filtering from the DAX result alone; exercise permitted selections after the visuals settle and compare graph, KPIs and companions. Record configured versus observed behavior separately.

## Sizing, population and dense views

Graph `nodes.minRadius` / `nodes.maxRadius` are percentage scale factors (documented 1–200), not pixel radii. Explicit source/target radius fields are separate controls. Check the selected product documentation and runtime version before changing sizing mode, class settings or roles; change one coherent treatment and inspect the result. Do not install report-specific percentages as universal defaults or diagnose a blank graph as a size issue without evidence.

Reconcile distinct links, participating nodes, reference population and isolated entities independently. Keep link amounts at link grain and budgets at site/entity grain. A dense full-network view can support topology while requiring zoom/hover for names; assess visible nodes, links, category colors, labels and selection targets at overview and detail scales. Preserve the user's full-network choice and all actual links. A focus view is an option, not a silent repair. Hover content and UI performance remain unverified unless actually checked; model query durations are not frame-rate or end-to-end render measurements.

## Reset baseline and saved-host checks

Build bookmark visual state from the intended baseline with `scripts/bookmark_state.py:visual_state`, not empty `singleVisual` objects. Include schema-supported `orderBy`, active projections and structural filters. A descending ranking and ascending zero-first inventory must survive both page Reset actions, chart selections, navigation and save/reopen. Define whether parameters reset or remain selected. Do not synthesize private zoom caches to make report Reset mimic Graph-local Reset.

Validate inherited report-owned themes early with the installed Microsoft tooling. Keep Microsoft plugin files untouched. If a valid formatted navigator renders blank, start from a verified minimal Desktop-generated navigator, preserve destinations/active state, add formatting incrementally and test activation. Automatic technical subtitles, clipped KPIs, crowded Reset icons and missing donut values remain presentation defects despite schema success.

Record actual GUID/variant/runtime version separately from metadata snapshot version. AppSource public registration auto-resolution is different evidence from an explicit Add transaction or license entitlement. Handle Desktop normalization only for evidenced product/property/literal cases; emit compatibility warnings and keep unrelated types/enums strict. See [normalization evidence](desktop-normalization.md). Exact Microsoft schema recovery must preserve upstream warnings and declared versions.

Persist a compact source profile on the first pass, use bounded reference reads, and keep concise current task notes. Keep model, schemas, product metadata, saved renders, interactions, acquisition/licensing and performance evidence separate. Verify the final project/model/source references in the promised folder. Initial generators must not overwrite Desktop-saved corrections. Use the recipient host's state-preservation/capture mechanisms and Microsoft's screenshot artifact lifecycle; no personal lifecycle skill or provider-specific cleanup protocol is required.
