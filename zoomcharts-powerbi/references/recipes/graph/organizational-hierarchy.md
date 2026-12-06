# Organizational and hierarchical Graph views

Use with the [Graph contract](../../visuals/graph.md), [feature semantics](../../shared/feature-review.md) and [acceptance checks](../../shared/layout-and-readability-review.md). This recipe supplements the standard Graph preset for an organizational/hierarchical task; it does not change every Graph or Network visual.

## Model before styling

1. Establish the row grain. Use a stable assignment ID when one person holds multiple roles; retain person ID separately. Never deduplicate conflicting manager, role, KPI or survey records by taking an arbitrary first/MAX score. Resolve genuinely ambiguous manager assignments explicitly rather than connecting to every role held by that person.
2. Resolve directed source/target assignment IDs and their endpoint attributes independently. A manager's label, role, image, score and status come from the manager record, not the subordinate row. Preserve separate assignments when the same employee has different managers or scores. Node IDs must satisfy the Graph contract; use label fields for readable names.
3. Inventory missing manager references, roots, duplicates, self-links and cycles. When necessary, add explicitly identified context-only manager nodes. Mark unresolved identity/score/image as unknown; do not fabricate manager attributes or scored records. Keep forests visible where source data contains disconnected roots.
4. Separate employee assignments, vacancies, structural units and context nodes. Define eligibility before computing employee totals or score denominators. Report distinct people and assignment counts with accurate titles; a multi-role person contributes once to people and once per eligible role to assignments.
5. Score categories, targets and thresholds belong to the report brief and semantic model; this skill prescribes no score classification. Preserve source meaning, including missing versus zero, and do not turn structural/context nodes into scored employees.

Apply employee eligibility independently to detail tables and score denominators. Numeric range filters may retain blank-score structural/context rows; a correct eligible total does not prove the detail population is correct. Test the actual visual query/filter policy. Preserve those rows in the hierarchy where needed, without presenting them as scored employees. If a source lacks survey wave/date identifiers, offer score/category filtering without inventing wave controls.

## Opening view and employee cards

Card-specific instructions below describe the default or selected Card treatment. If another node type is selected, preserve the analytical content, image/fallback intent, connected opening structure and native child-count/expansion cues using that type's supported mechanisms; report any unavailable cue precisely. Do not revert the chosen node type merely to satisfy Card-specific wording.

Offer focus nodes and a full-hierarchy opening as planning options for organizational and other hierarchical views. Do not automatically choose focus because the hierarchy is large; explain readability tradeoffs and preserve the selected scope. Select focus/initial expansion from the actual rendered names, roles, cards and links; there is no universal node-count cutoff. Open organizational charts with enough connected reporting lines to make the main structure understandable. Avoid isolated starting cards whose connections are hidden without a clear indication. When a person appears in multiple roles or as an unresolved manager reference, make the shared identity and ambiguity clear without inventing reporting relationships. Test expansion and representative filtered states. This does not prescribe focus nodes for arbitrary large nonhierarchical graphs.

Always offer a supported node-type choice during setup planning, with Cards recommended by default. Honor an explicitly chosen alternative; Card-specific geometry, image placement and badge mechanisms below apply to the Card treatment, while identity, reporting lines, name/role readability, images/fallbacks and discoverable child structure remain required outcomes under the chosen type. Preserve settled choices and explicit planning skips.

Organizational charts default to Card: `nodes.nodeType='verticalrecttext'`, with images enabled through `nodes.showImages=true`. Card is different from `recttext` (Rectangle Text). Inspect supported category overrides so they do not revert employee cards. Bind source and target images via `sourceNodeImageField` and `targetNodeImageField`. The bundled package accepts `data:image/<format>;base64` URIs, not arbitrary HTTP photo URLs. Retain supplied valid images; use a generic silhouette for missing employee images. Mark context/structural nodes distinctly and avoid suggesting an unknown manager is an identified photographed person. Adjust image size for available space and readability while retaining Card nodes and supplied images or silhouette fallback. Verify image decoding, whole-card legibility and fallback coverage in the rendered result.

For organizational charts specifically, default node labels to employee name and role/title. Keep additional values in tooltips or a detail table unless the user requests them on the nodes; verify that those values are accessible. This label default does not apply to other Graph or Network use cases.

## Blank-safe helper measures

A nonblank focus/color/label measure can preserve otherwise blank groups in `SUMMARIZECOLUMNS`. A constant helper such as `Source focus=1` can retain groups whose edge measure is blank, bringing unwanted rows into the Graph query. Guard helpers on the actual edge measure when that edge is required:

```dax
Relationship weight = SUM(Edges[Relationship value])

Source focus =
IF(
    NOT ISBLANK([Relationship weight]),
    IF([Is relevant selection active], 1, MAX(Edges[Root focus])),
    BLANK()
)
```

Names are illustrative. Implement the selection test against the actual model/filter scope; do not copy an undefined placeholder measure. Preserve real zero weights if valid. Apply the guard consistently to other measure helpers that should not retain absent edges. Deliberate context-manager edges must have an intentional model/filter policy. Compare a grouped query with all bound helpers against an independently counted selected edge set; check BLANK weight/nonblank focus combinations. A static example cannot establish DAX runtime correctness.

### Filter detection and relationship effects

Inspect relationship direction and grouped-query context before using filter detection to control focus. Bidirectional relationships can propagate filters that make `ISCROSSFILTERED` true even without an explicit slicer selection. Test the baseline query separately from selected states so focus logic does not mistake relationship propagation for user intent. Choose relationship direction and the detection function for the actual model; neither bidirectional relationships nor `ISCROSSFILTERED` is prohibited.

When focus is intended to respond to explicit report filters, test the actual slicer/status columns with an appropriate `ISFILTERED` policy, or use a model-specific selection test. An OR over explicit columns is suitable only when that matches the report's filter contract; do not copy a fixed column list. Verify baseline focus counts and compare selected edge sets with independent controls. Test grouped queries with **all bound helpers**, including blank-weight/nonblank-helper cases, before rendering. Retain intentional manager context without resurrecting unrelated assignments or creating ambiguous relationship paths.

## Native legends and distribution filters

Empty or effectively invisible Card-category swatches fail the legend requirement even when labels are visible. In one observed Graph 1.12.134.0 session, increasing markerSize from 14 to 28 did not correct the thin swatches. This is version-specific diagnostic evidence, not a recommended size or a proven cause. Check the actual native marker rendering and supported independent symbol controls while preserving node geometry; do not call a property change a fix without a saved render.

In that same runtime, initialFocusNodeLimit=0 produced a zero-focus startup despite metadata describing zero as unlimited. If reproduced, choose a finite limit appropriate to the real root count and verify the saved opening. Do not impose that workaround, its numerical value or a fixed expansion depth universally. Derive focus roots from the intended selected edge set and test baseline, filtered and empty grouped queries with every bound helper; all filtered source nodes are not necessarily useful focus roots.

Use Graph's native legend with supported class/category settings, meaningful class names and matching node colors. For example, category display names belong in the declared `categoryN.name` controls; class assignment roles must identify the intended groups. Verify the package's class-value mapping rather than guessing it. A dynamic color field alone does not automatically produce a semantic legend. When multiple measures could control node formatting, consider a selector and prefer one clear active encoding when simultaneous encodings reduce readability. Update the native legend to match the selected measure. If independent fill and outline encodings are needed, review both meanings separately. If the exact version cannot express the required meanings in its native legend, identify that limitation and retain the unresolved requirement; do not draw a fake legend or claim success. This native-legend rule applies to all supporting charts as well. Apply the [report-wide circle default and swatch readability check](../../shared/layout-and-readability-review.md#report-wide-legend-marker-contract). If native swatches are too thin, inspect supported legend size controls and the rendered result while preserving the required Card geometry; do not assume a cause or a guaranteed correction.

Before placing multiple native slicers, evaluate compact ZoomCharts bars/Donuts for KPI status, satisfaction, department or other useful distributions. Preserve assignment/person grain and missing categories. Use the distributions as selection controls where suitable, retaining employee search or precise numeric ranges where useful. Check actual cross-filter targets, sync scope, selection feedback and report reset.

## Short Desktop acceptance checklist

Within current interaction permission, verify:

- Saved opening: readable, connected initial hierarchy and discoverable expansion; actual Card type, supplied images or silhouette fallback with suitable image size; employee name/role labels unless the brief requests more; additional values accessible through tooltips/detail; and native legends explaining actual encodings.
- Expanded and filtered: test the report's required measures, filters and relevant data cases, including a manager expansion where applicable. Reconcile edge groups, manager context, detail rows, totals, units, subtitles and legend members with independent controls. Make repeated identities and unresolved reporting roles clear.
- Supporting visuals: exercise representative employee search, department/status selections and each required numeric range where used; verify cross-chart propagation, selection feedback and intended cross-page sync against independent controls. Include score boundaries, multi-role identities and blank-score eligibility where present. A model query proves filter semantics, not UI behavior. For percentage range inputs, verify the underlying scale and resulting filter after entry; a display formatted as percent may expect a fractional value such as `0.99` for 99%. Do not assume every control accepts percent text or uses the same input scale.
- Reset: Reset all filters restores the documented filter/selection baseline. Graph expansion/layout reset is a separate behavior; retained expansion is not a failed filter reset. Test either behavior only within its intended scope.

Record configured, statically checked, rendered and live-tested evidence separately. Report acceptance depends on the actual report; illustrative fixtures do not prove Desktop behavior, image visibility or native legend support.

## Organizational-chart design and acceptance

### 1. Prioritize the hierarchy in the page composition

Give the Graph enough space for readable cards and useful expansion, with proportionate supporting views. Around half a page can be a starting sketch, not a minimum or acceptance threshold. Compare a narrow supporting rail with other arrangements using the actual hierarchy and viewing size.

Use deliberate typography, alignment, spacing and visual hierarchy to create a considered design. Avoid oversized, mostly empty chart containers.

### 2. Default to compact employee cards

Keep employee name and role as the primary card content, with smaller supporting portraits. Adjust image size, card dimensions, padding and node spacing together. Preserve supplied images and silhouette fallbacks.

Before reducing the visible hierarchy, evaluate whether more compact cards can accommodate additional structure while keeping names and roles readable at normal whole-page size.

### 3. Show child counts and make expansion discoverable

Organizational parent cards should display native child-count badges. Default to direct children using `enableChildNodeCount=true` and `childNodeCountMode='directChildren'`.

Verify that badges actually render and reconcile with distinct child relationships. Check opening, expanded and filtered states. Distinguish total child counts from hidden-child counts, and ensure leaf nodes do not misleadingly suggest further expansion.

### 4. Select a useful opening hierarchy

Compare shallower and deeper opening states using the actual names, roles, images and reporting relationships. Choose the state that communicates the main structure clearly while preserving readable cards and links.

Do not automatically stop at a few root-level cards. Avoid universal node-count limits or zooming out until labels become unreadable.

### 5. Enforce visual acceptance separately from technical validation

An organizational-chart design fails review when child badges are missing, cards or portraits unnecessarily restrict visible structure, supporting panels consume disproportionate space, or the opening view hides useful structure that could fit legibly.

Schema, data and interaction checks do not override these design failures. Review both the Graph and the complete page after corrections.
