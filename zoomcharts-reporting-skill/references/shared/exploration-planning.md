# Exploration planning and feature opportunities

Apply the [enforced planning, composition and delivery contract](enforced-design-contract.md). Generic delegation means applying the skill fully; it does not waive configuration choices or checks. Start analytical pages with five complementary charts, default horizontal bars to at most 30% of page width, and carry applicable outcomes into saved-report review.

Use for broad planning, builds and meaningful redesigns. A narrow formatting fix does not require a new brief. For a new report: inspect enough source data → offer meaningful configuration alternatives → receive the user's selection or custom direction → generate the full wireframe in a separate reply → prepare the locked brief and request Microsoft's build approval → build after approval. Never deliver configuration cards and wireframe together. Reuse supplied selections, an approved plan, explicit configuration-stage skips and configuration-specific delegation; keep Microsoft's lifecycle/approval requirements without restarting discovery or adding individual-card approvals.

Raw workbook/data entry is sufficient for conceptual planning. Do not create a model merely to propose options or a wireframe; subsequent model/DAX work belongs to Microsoft's semantic-model workflow. Identify [supporting enrichment](data-preparation.md#proactive-visualization-enrichment) before declaring a feature unavailable, but defer preparation unless it changes the feasibility or meaning of the choice.

## First-proposal fast path

Inspect schema, grain, a bounded sample, essential cardinalities and only small aggregates that distinguish plausible configurations. Stop when you can offer useful alternatives; do not reconcile every source table or profile every column by habit. For workbooks, use the host's available spreadsheet/file-reading tools, read each sheet header once and stream its rows once when a count/aggregate is needed. Unset worksheet dimensions do not establish an empty sheet. Persist a compact task-owned inspection JSON containing verified schema/grain, counts, relevant aggregates, units and caveats; reuse it in the later wireframe and build rather than relying on conversation memory or rereading the workbook.

Read this reference and [feature-card guidance](feature-cards.md), then only the relevant selected-product sections needed to verify a proposed difference. Use targeted searches and bounded reads instead of loading broad design catalogs, full capabilities/default datasets or unrelated recipes. Consult the required Microsoft planning/design guidance at its actual handoff; defer build-only references, Desktop/CLI/model-host discovery, geocoding and exhaustive reconciliation until needed. Resolve uncertainty early only when it changes feasibility or business meaning; name deferred checks without claiming them passed.

Use the existing renderers and separate example inputs below. Do not create a bespoke preview app, renderer or test harness per report. Keep the initial options small; after selection generate the wireframe from the retained data and decisions. Correct and recheck only affected output. Keep detailed implementation contracts in the task files; conversation content should support the current decision.

For organizational Graph planning, always offer a supported node-type choice with Cards recommended by default. Offer focus nodes as a Graph scope option rather than an automatic large-hierarchy treatment. Keep node type in setup and scope in interactions, with separate illustrated choices and existing selection/skip rules.

## Configuration choices before layout

Use the [relationship and selection-scope review](design-decisions.md#relationships-determine-configuration-opportunities). Separate chart-family requirements from exact mechanisms; do not extend an explicit treatment to other visuals. Evaluate useful supported options from the data even when the prompt contains a detailed visual list.

Treat examples as styling direction unless content/functionality is explicitly requested. Before skipping options, inspect every proposed chart for useful unresolved alternatives. Actively use these opportunities to teach the user what the visual can reveal; do not default to basic charts because an example contains familiar marks. Offer actual-versus-target lipstick/lollipop, lines or reference markers/bands where the exact product supports them; Map individual/clustered nodes and composition pies when categories and density justify them; Scatter/Bubble thresholds, regression and shaded regions where supported and useful. Explain analytical benefit, tradeoff and prerequisites, including the source of business thresholds or statistical calculations. These are configuration candidates, not a promise that every product supports every feature. The feature-card catalog is a seed, not the limit of discovery; verify missing useful mechanisms in exact-product documentation before omitting them.

Keep reference styling and these functional decisions separate in the brief. “Use this style” does not mean “use these charts and settings.” Skip only explicit settled selections, an explicit configuration-stage skip or configuration-specific delegation, or a documented absence of meaningful alternatives after inspection. Use two or three coherent illustrations per unresolved decision when appropriate, preserving the staged workflow below rather than overwhelming the user with a feature inventory.

Apply [separate planning decisions](required-behavior.md#separate-planning-decisions) on every choice turn. Use cards again for a different unresolved decision; do not combine setup, interaction behavior and Graph arrangement in one step.

Explain the report concept before options: the main questions, measures and useful comparisons, how overview and detail views connect, and an example of what the reader can investigate. Use connected plain language with enough substance for this dataset; a short topic list or chart inventory fails even when it mentions the right measures. Let the sentences develop the idea; a terse list of chart names is insufficient. Then connect that idea naturally to the relevant ZoomCharts chart, explain how its configuration alternatives change the analysis, recommend an approach when justified and ask which the user prefers. Adapt the length to the task without imposing a sentence quota. This introduction supplies context, not another approval step. Follow it with a prominent heading such as “Choose your map configuration” and a bold instruction to select an option or describe another approach. In rendered options the heading and instruction must be visually stronger than supporting text, and selection controls must be obvious. Do not rely on a small footer to communicate that a reply is needed.

For example, for a service-center dataset: “The report will show how support workload varies across Europe, how demand changes over time, and how service ratings compare between centers. It will combine an overview of requests, receipts, ratings and staffing with charts for exploring countries, individual centers and service types.” Continue conversationally: “For the geographic overview, I suggest a ZoomCharts Map with larger circles for centers handling more requests. We can also add the recorded reach areas around those centers to show geographic coverage. Would you prefer the simpler workload map, or the map with reach areas included?” Use actual dataset facts and verified capabilities; do not copy this concept into unrelated reports.

Check proposed features against the selected product's actual roles/controls before promising them: axis bounds, category legends, breadcrumb availability, filter propagation and bookmark scope. Explain prerequisites or uncertainty rather than inventing settings. Source ratings on a 1–5 scale do not prove the visual can lock that axis range.

Show options only where multiple viable configurations differ in analysis or exploration and user input would help. Usually two or three coherent approaches are enough; this is not a quota. For a Map with meaningful location categories, include category-colored nodes and category-image nodes among the relevant alternatives, even when images need preparation. This category requirement takes precedence over the usual small option count; settled choices, explicit configuration-stage skips and configuration-specific delegation still apply. Link to the Map image-readiness contract rather than claiming unverified runtime Base64 support. Examples include stacked versus clustered contributions or map nodes versus factual reach versus density-justified cluster composition. Do not offer every chart, every supported feature or a product inventory. Omit a chart with one sensible treatment and any decision already made: make it silently, without a card or explanatory justification. The user can request changes after seeing it in the wireframe.

Use [illustrated cards](feature-cards.md) to show defining differences, brief benefits/tradeoffs and necessary readiness conditions. Recommend an approach where justified and invite the user to choose one or describe their own. If a meaningful choice is pending, end this options-only turn and wait; no response is not selection. Once direction arrives, retain that choice and present cards for the next independent unresolved decision, if any. Incorporate the completed choices into layout without replaying settled alternatives. If no meaningful alternatives remain, proceed directly to wireframe without announcing or explaining every automatic choice.

An options table or prose list does not satisfy illustrated configuration cards. For a general relationship Graph, show full-network versus focus-node cards while scope is unresolved. For meaningful groups, also offer colors, shapes and node images while group styling is unresolved; colors with a common shape are the default. Missing images are a preparation condition, not a reason to omit that option. Keep scope and group styling as independent choices in separate card steps. Offer Graph arrangement separately when it needs a choice; do not conflate focus/full scope with dynamic/radial/hierarchy layout. Preserve supplied selections and hierarchy-specific guidance. Use the bundled Graph cards and illustrative `graph` wireframe kind rather than substituting an organizational chart or writing a bespoke renderer; see [relationship-report safeguards](relationship-report-safeguards.md).

Generate the options-only preview from the [example options](../../assets/wireframes/example-options.json):

```text
python -B <skill>/scripts/render-report-plan.py --stage options --plan <task-owned>/options.json --output <task-owned>/options.html
```

## Lightweight wireframe and build contract

Apply the [skill-compliant wireframe and user-override rule](required-behavior.md#skill-compliant-wireframes-and-user-overrides) before composing the first proposal. Planning must satisfy the same content-sized KPI, Donut composition, Reset balance and visible-legend outcomes as implementation. A rendering/template limitation is not a reason to propose conflicting geometry. Deliberate user revisions override the affected rules; passive approval of an agent deviation does not.

After configuration direction is settled, produce the reviewable grayscale wireframe promptly. Assign the report palette during creation and verify it in saved renders; the wireframe settles structure and exploration, not RGB values. Default to an in-conversation page-switching preview with recognizable chart sketches: category/time labels, units, a few representative values and the defining proposed treatment. Use small real aggregates when inexpensive; otherwise label illustrative data. Reject empty hero rectangles, generic unlabeled marks and number-only panel substitutes. Keep short meaningful titles inside the canvas at conversation width; supporting descriptions may sit below it. If a geographic panel needs enrichment, show a clearly illustrative sourced map/configuration sketch with its prerequisite, rather than an empty map box. Do not simulate filtering, load full datasets, geocode, animate or build a working dashboard merely to obtain feedback.

Use one primary page-switching wireframe in this reply, without configuration cards. Show the selected treatments and automatic choices in the layout so the user can assess and revise them there. Follow the current conversation display contract and supported task-owned location, retaining the master in the user's delivery folder. Apply [host presentation and selection](host-presentation.md): in Claude Code desktop the built-in HTML Browser preview is the supported primary surface; the restriction on routine separate browser launches below does not prohibit that in-app preview. Keep the existing in-conversation route when supported. Keep screenshots internal as validation evidence; display static fallbacks only if interactive delivery fails, the surface is unavailable or the user requests images. Do not routinely append duplicate screenshots, open a visible browser tab or launch a standalone preview page. A headless renderer may be used for internal review. Host-mandated surfaces take precedence; report a real limitation rather than promising control of host UI. File creation/local rendering does not prove conversation delivery. A reported unavailable preview requires repair or usable fallback before another approval request.

Generate from the [page-switching template](../../assets/wireframes/report-plan.html) and [example plan](../../assets/wireframes/example-plan.json):

```text
python -B <skill>/scripts/render-report-plan.py --plan <task-owned>/plan.json --output <task-owned>/proposal.html
```

The default wireframe stage validates panel data/geometry and renders only populated page sketches. It needs no configuration groups or user-skip flag. The options stage needs explicit selected feature IDs and no canvas/pages. Legacy combined inputs render as wireframes without appending their cards. Replace example questions, labels and values with the selected proposal. It is not a ZoomCharts runtime or report screenshot. Sourced geography remains illustrative until actual coordinates are validated.

Use **1920 × 1080** before laying out report pages unless the user specifically states another size or specifically permits adjusting canvas sizes. Record the actual instruction under [canvas authorization](design-safeguards.md#canvas-authorization); content density, reference proportions, general delegation and ordinary approval do not qualify. Use that exact coordinate system for wireframe and report. Scale the preview uniformly with its aspect ratio intact; narrow screens must not reflow the approved desktop layout into different panel proportions. Mobile layout is a separate design and does not authorize report-canvas changes. A later authorized canvas change requires renewed layout/fidelity review.

Record the confirmed design in the existing brief: canvas; page order and opening question; navigation/reset location and icon; KPI/panel proportions; products and visual treatments; category labels/legends/images and semantic color intent (final colors verified during creation); meaningful hierarchy and opening temporal state; enrichment; interaction/reset baseline; delivery folder. Map each defining mock behavior to a supported runtime configuration and its acceptance check. Include source cardinalities and displayed distributions so sparse charts and missing members are caught before allocating space. Do not mistake a chart's product name for a defined drill path.

Carry this contract directly into native brief approval. Compare a representative saved page with the confirmed wireframe at the same proportions before replicating the design, then review every page/family. Solve rendering constraints while preserving the approved treatment; material substitutions or departures need agreement. Technical success does not waive design fidelity.

## Analytical coverage before the first wireframe

Five is the starting analytical-chart count. Four needs a content/readability rationale; three needs a substantive space-demanding central chart. Record/source/user restrictions remain valid exceptions. Chart family and count alone do not establish compliance; do not add filler. Apply the enforced contract’s structured records and rendered checks.

Apply the five-complementary-chart starting requirement to pages intended for analysis and exploration, regardless of labels such as overview or detail, unless the user clearly restricts the report to specified content or prohibits additions or layout changes. A detailed list alone is not a restriction. Preserve every requested element; when scope allows, evaluate useful, data-supported additions and show them in the wireframe. Explicit permission to add useful charts confirms that scope. For a request such as “implement exactly these elements; do not add or change anything,” implement the specified content without expanding it to meet the count. Narrow fixes and intentional existing-report scope also remain narrow.

Count analytical charts separately from tables, KPI cards, slicers, navigation and buttons; multiple series, parameter states or drill levels of one chart still count as one chart. First identify distinct useful questions and the source evidence for each: temporal change, drivers, composition, distribution, comparison or relationship. Inspect variation before assigning a chart; a distribution can reveal differences hidden by nearly equal averages. Record this compact question-to-panel mapping and any scoped exception in the existing brief, not a new approval artifact. A genuinely record-focused page may remain table-focused; the word detail alone does not establish that exception.

Size panels from actual mark counts, labels, controls and useful exploration. Reject a proposal with two simple charts expanded to fill most of a page when the same source supports useful complementary context. Six monthly points and a short service ranking do not by themselves justify two hero panels. Fewer views can be appropriate for a detailed map, network, complex comparison, sparse source or explicit user scope; state the concrete analytical reason or user restriction in the brief. Convenience, a familiar template or treating a supplied list as exhaustive is not a justification. Never fabricate measures, add filler or crowd labels to reach a count. Recheck coverage and useful space allocation in both the wireframe and saved report; reaching a count alone does not pass.

Apply existing compact KPI guidance before showing the proposal: content-sized values/labels/context, a compact group aligned to one side, and no stretched row just to consume width. Plan navigation, title, description, reset and slicers together; remove avoidable empty header bands while keeping global and local scopes distinct. Compare these proportions again in the actual saved report. A plan declaration is not compliance evidence.

## Ready for approval

Before generating the proposal, run the [decision and sketch preflight](planning-checks.md) against the task-owned plan. It blocks missing configuration reviews, pending choices and unsupported representations without a declared fallback. This supports the gates below; it does not replace conversation evidence or rendered/delivery checks.

Check the proposal, not just the files, before calling it approval-ready:

| Gate | Required evidence |
|---|---|
| Configuration direction precedes layout | The per-visual audit identifies settled choices, meaningful unresolved decisions and support conflicts. For each decision needing input, an options-only reply and user answer precede the wireframe; verify those turns rather than accepting a plan declaration. Supplied decisions, explicit configuration-stage skips or configuration-specific delegation or an inspected absence of meaningful choice can bypass options. A detailed specification or “start building” alone cannot. No cards/justifications for already-decided or single-treatment charts. |
| Analytical coverage respects scope | Analytical/exploration pages apply the five-chart starting requirement, or support an exception with the actual task, data complexity or user restriction. Labels and reason strings alone do not waive review. Required elements are preserved; tables, controls, KPIs and alternative states do not inflate the count. Record-focused pages are judged by that purpose. |
| Every preview page communicates its analysis | Render and inspect every page at conversation and expanded widths. Can a reviewer recognize each chart, what it compares, units and the defining configuration without reading a separate specification? Empty panels, unlabeled marks or number-only titles fail even if there is no overflow. Inspect option illustrations when offered, then wireframe clipping/overlap after selection. Reuse the renderer; correct and recheck affected output only. |
| The proposal can be reviewed without duplication | One supported preview is primary for each stage, delivered in separate replies; the wireframe does not repeat the cards. Keep local-render evidence separate from conversation delivery. Show images only as a needed/requested fallback; do not claim user-visible receipt from local checks. Known delivery failure remains unresolved until repaired or usable fallback is provided. |

Preserve report aspect ratio and panel proportions while checking narrower displays; simplify preview labels or use an expandable view plus readable detail outside the canvas rather than shrinking a full dashboard into illegibility. Mobile report layout remains separate. JavaScript parsing, DOM stubs, bounding-box calculations and file hashes are supporting checks, not substitutes for rendered inspection or delivery. A screenshot being produced is not proof that its contents are readable.

Keep a failed or unverified gate explicit and the proposal in draft; do not ask for blind approval. If the renderer or conversation surface is unavailable, name the exact limit, supply the best reviewable alternative, and distinguish an explicitly accepted fallback from a passed interactive-preview check. Once the gates pass, reuse this design in the existing Microsoft approval workflow; no additional approval for each gate or chart is required.

## Design the investigation

Infer audience, recurring decisions, viewing context and business definitions from prompt/model/report. Ask only for material unknowns. For each page describe a short journey:

| Decision | Record in the existing brief |
|---|---|
| Opening question | What should users notice first? Choose a useful default period, cohort and level. |
| Source action | Which mark, category, country, range or relationship starts investigation? |
| Responding views | Which charts, KPIs and details filter? Which retain a benchmark/full-population context, and how is that clear? |
| Next detail | Which child level, entity or tooltip answers the next question? Avoid meaningless hierarchies. |
| Selection feedback | Use native selection, breadcrumbs, context titles or concise labels. Do not imply filtered totals remain global. |
| Recovery | Define report Reset, chart reset, back/drill-up, parameter state and cross-page scope separately. |

Example: regional sales versus target → select an underperforming region → product mix/customer details update → drill to cities → reset to all regions. Decide whether the target changes with selections or remains a global reference. Implement that behavior through model context and actual interaction settings, not captions alone. Do not make every visual filter every other visual by habit.

Use charts as filters when distributions add context. Retain search for long entity lists and precise range/date controls. Preserve intentional disabled targets and distinguish filtering, highlighting, drill, zoom and graph expansion.

## Find useful opportunities

Inspect fields and distributions before recommendations. For new reports, use illustrated [configuration cards](feature-cards.md) only for meaningful unresolved alternatives before layout; omit settled/single-treatment charts and skip the options stage when none remain. Tiny edits do not require a gallery. For “what can chart X do?”, offer broader grouped coverage. With unknown data, label possibilities/prerequisites. Delegated design authority lets the agent recommend a configuration; cards are not individual approvals.

| Evidence | Evaluate | Guardrail |
|---|---|---|
| Actual + target | Same-unit comparison, attainment or variance | Match grain/period/cohort; missing target is not zero. |
| Business boundary | Threshold/reference line, region or conditional style | Authorized benchmark, direction and units. |
| Useful hierarchy | Drill/path exploration | Stable identities, correct parents, useful children. |
| Dates | Temporal units, range selection and cross-filtering | Flow/stock/ratio semantics survive aggregation. |
| Category contributions | Stack, composition, pie-on-cluster | Additive values or recomputed ratios; no double counting. |
| Links/locations | Graph focus, Network paths, map reach/cluster/shapes | Actual product contract and geography. |
| Several useful views | Local measure/dimension selector | Check each binding, units, legend and reset state. |

For each offered alternative explain benefit, readiness, tradeoff and exact product; keep automatic choices silent until shown in the wireframe. Use [data recipes](data-preparation.md) for gaps. Resolve support from guide and target-version metadata; the [catalog](../../assets/feature-cards/catalog.json) is a discovery seed, not an exhaustive support matrix. Do not force features, chart diversity or density quotas.

## Validate the experience

Use shared correction and authorized lifecycle workflows. Check relevant states:

- Opening state answers the question; labels/controls work at intended viewing size.
- Representative selection updates intended targets and preserves deliberate reference views; reconcile totals independently.
- Meaningful drill/detail, required multi-selection, empty results, genuine zeros and missing references remain understandable.
- Current scope is apparent and users can return/reset. Reset does not silently change unrelated parameters/pages.
- Meaning is available beyond color/hover. Inspect alt text, tab order, native keyboard selection/focus, contrast and touch targets where supported. Do not infer custom-visual accessibility from native Power BI support. Provide a purposeful accessible detail alternative where needed and report tested limits.
- Observe initial load, selection, drill and reset on representative volume. Record material delays, data reduction/truncation and loading states. Optimize grain/queries/density without hiding members or changing semantics. Numeric performance targets come from the brief, not an invented universal SLA.
- Check requested delivery context: Desktop, service, mobile and static exports are distinct. Static delivery needs context for interactive-only cues.

Run only relevant authorized checks. Report configured, model-tested, rendered and interaction-tested outcomes separately. Missing UI permission does not authorize simulated passes. Handoff should explain a useful report journey, not implementation internals.

## Configuration fidelity before approval and delivery

Apply meaningful-choice discovery to every proposed chart, not just geography: inspect available splits/identities, comparisons, hierarchies, temporal treatments and other useful supported mechanisms. Offer distinct alternatives where user direction helps; do not force a catalog quota or duplicate settled choices. Confirm exact-product support for each defining feature before promising it, including bounds/scales, derived fills, icon formats and geographic reach. Mark unresolved dependencies during planning.

Keep a compact selection-to-delivery mapping in the existing plan/brief using the [proposal contract](proposal-contract.md). Carry explicit choices into each relevant sketch and real visual; do not regenerate layout from an earlier inferred choice. Before showing the grayscale wireframe check selected structure, navigation, bar proportions, time treatment and necessary info/footer placement. During creation and final review also verify applicable color, gradient, contrast and legend rules in the actual report. If readability requires losing a selected contour/label/feature, improve space, framing and supported styling first, then explicitly resolve the material change. Configuration, rendered appearance and authorized interaction acceptance remain separate.
