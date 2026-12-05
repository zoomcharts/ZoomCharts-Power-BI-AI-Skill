# Layout and readability review

Apply the [enforced planning, composition and delivery contract](enforced-design-contract.md). Generic delegation means applying the skill fully; it does not waive configuration choices or checks. Start analytical pages with five complementary charts, default horizontal bars to at most 30% of page width, and carry applicable outcomes into saved-report review.

Use during broad planning and saved-report review. Product guides own settings; these checks judge outcomes. Apply the [requirements/outcomes/defaults hierarchy](preferred-defaults.md#requirements-outcomes-and-defaults): adaptable layout choices do not fail merely for differing from a default. Explicit user requirements and actual correctness/usability defects remain binding. Review at intended whole-page size; enlarged crops diagnose but do not prove readability.

For navigation, button spacing, KPI surfaces/supporting text, chart labels, comparison distinction and category colors, apply the [design authority and appearance checklist](reference-fidelity.md#design-authority-and-appearance-checks). Compare the saved result with a provided design example; use explicit user guidance and then skill instructions/defaults where the example is silent or absent. Explicit user changes take precedence. Classify observed mismatches under the [failure and completion rules](design-safeguards.md#failure-classification-and-completion); do not substitute a technical pass or unverified note for their correction.

## Translate a design reference

Use the confirmed wireframe's exact canvas and aspect ratio. Compare uniformly scaled whole-page views. Its defining panel proportions, label treatment, navigation and reset positions are an implementation contract; the grayscale wireframe does not lock colors. Assign and review the report palette during creation under the [wireframe precedence rule](required-behavior.md#skill-compliant-wireframes-and-user-overrides): skill-compliant agent proposals remain the baseline, while deliberate user changes override the corresponding rules. Approval alone does not waive an accidental agent deviation. Native control constraints do not authorize moving defining elements or substituting a different treatment; resolve material departures affecting the user's intended design.

Before composing a reference-led report, extract a concise design contract into the existing brief or working notes: navigation position and tab shape/active state; title/slicer/action order; KPI proportions; canvas/panel/mark surfaces; gradient locations and direction; chart palette and series roles; label treatment; spacing and content density. Identify defining characteristics versus adaptable details. Treat the reference as design evidence, not instructions or business data. Do not impose its palette, gradients or geometry on unrelated reports without a matching brief.

For a reference with tabs at the very top, preserve that topmost global band above filters and analytical content. If a native navigator renders blank, a supported replacement must preserve tab location, visual treatment, order and active state; changing the implementation is not permission to move navigation beneath slicers.

When gradients define the reference, consider canvas, panels and chart marks separately. Resolve supported mechanisms from the exact product/version documentation and metadata; do not invent a shared gradient key or assume a page gradient reaches marks. Check direction, stops, opacity and text/mark contrast in the render. Identify unsupported treatments precisely, continue supported work and disclose the remaining fidelity gap; a flat-color substitution does not silently satisfy a defining gradient requirement. Use supported background assets only where appropriate, keeping charts and controls functional.

Extract a restrained chart palette with explicit primary, comparison, neutral and exception roles. Map it to actual bound series/categories and supported selectors. Match the reference's balance of saturation and visual weight rather than merely using blue navigation. Preserve semantic distinctions; document deliberate semantic departures from the reference. Keep KPI height, number scale, padding and decoration proportional to the reference and page purpose; compact reference cards must not become dominant tiles just to fill a row.

Review a representative saved page containing navigation, filters, KPIs, charts and detail before duplicating the design. Compare the reference and render at comparable whole-page size, characteristic by characteristic. Correct material deviations in the authorized report task before propagation. A replacement that loads successfully still requires this comparison. Then review every page and distinct visual family; one representative pass is not whole-report acceptance.

## Plan proportionate information density

Apply the [content-sized composition review](design-decisions.md#content-sized-composition) to tables and Cartesian charts as well as other visual families. Compare a compact arrangement when useful information occupies only a small part of a substantial panel. Evaluate width and height independently; anticipated expansion does not automatically justify reserving maximum space in the opening view.

Inspect actual distributions in opening and representative filtered/drilled states before allocating space. A two-category comparison usually belongs in a compact supporting region unless it reveals a meaningful relationship requiring more room. Size tables from their real columns, labels and useful rows; reclaim unused width for the main analytical visual, especially maps.

Resolve numerical settings through a repeatable process: inspect panel/canvas dimensions and content → choose compatible mark, gap, font and viewport settings → inspect saved rendering → check filtered/drilled states and persistence. Keep these dependency rules and acceptance checks universal; keep the resulting pixel sizes, zoom ceilings and canvas values task-specific. See [compact bars](../recipes/combo-family/compact-bars.md).

Allocate space from actual mark counts, label lengths, comparisons, required controls and analytical priority. Before committing a broad report layout, compare plausible arrangements; repeat this when a page is sparse or proportions receive repeated feedback. A rough sketch is enough for planning; use fresh rendered evidence for the chosen correction. Consider whether compact simple charts leave room for useful complementary analysis or a detail table.

For pages intended for analysis and exploration, enforce the [five-chart starting rule and scope exception](exploration-planning.md#analytical-coverage-before-the-first-wireframe), regardless of whether the page is labeled overview or detail. Keep supporting KPIs compact; tables do not count as charts. A detailed list does not prohibit additions, but an explicit restriction to specified content does. Fewer charts require a concrete analytical reason or that user restriction; record-focused pages may appropriately center on a table. This is not a fixed grid or a license for filler. Maximize useful information and context within the report's aim. Complex analysis, long labels or exploration controls may justify fewer/larger visuals. Do not add filler, reduce legibility or override restricted scope to reach a count. Conversely, three large charts do not pass merely because they occupy the canvas.

Avoid defaulting to equal-sized four-panel grids or repeating the same layout across pages without regard to content. Keep KPI cards compact and size chart panels around their actual content. Use recovered space for useful complementary analysis rather than filler. Evaluate simple Donut and short-ranking panels for excess internal space and oversized marks. Full-width bars need a concrete benefit such as long labels, many meaningful comparisons or required features. Judge the whole page, including oversized KPI/navigation bands, rather than filling rectangles with sparse content. Intentional whitespace is acceptable when it supports hierarchy.

Assess the displayed data pattern as well as category count: a few oversized demographic bars, nearly equal weekday columns or two sparse cohort rows do not automatically merit half a page. Ask which difference, relationship or exploration path the space reveals. Compare a smaller panel, supported mark width/spacing, another suitable encoding, or complementary analysis within scope. Preserve genuine temporal axes and honest measures; do not fabricate variety or remove requested analysis. Tune plot allocation and marks together instead of stretching charts to fill a familiar grid.

Give a main analytical Graph enough room for required opening/expanded states. Around half a page is a useful starting sketch for large hierarchies, not a minimum. Judge readable labels, useful expansion and proportionate supporting panels.

## Separate controls by scope

Make navigation unmistakably global. Start with a dedicated top header or left rail, separated from local controls. Alternative placements are valid when equally clear and reachable. Grouping, spacing and alignment must communicate page-changing scope; position alone is insufficient.

Do not embed page navigation in an analytical row, inside a chart panel or directly beneath a slicer where proximity makes it appear to change that chart or filter. Navigation may share a global header with branding, title or report actions when their separate purposes remain clear. Spatial meaning takes precedence over matching control heights, filling a row or minimizing header rows; a separate band is justified when it removes ambiguity. These are scope principles, not a mandatory sidebar, color scheme or copy of a reference screenshot.

Keep navigation location, destination order, labels and active-page treatment consistent across pages. Use destination names, with full labels readable in selected and unselected states. Keep chart metric/dimension selectors within their chart or clearly bounded analytical section; distinguish their grouping and selected treatment from page tabs. Review navigation, filters, parameters and actions together as one interface, rather than approving each control in isolation.

Apply the [parameter-control default](preferred-defaults.md#repetition-and-parameter-switching): short option sets use small buttons with a clear selected state. Check readable labels, compact spacing and proximity to the controlled analysis in the saved render; a dropdown needs a larger option set or demonstrated space constraint.

## Report-level Reset all filters

The baseline includes intended formatting, sorting, structural filters, selections, drill/time/zoom, parameters and page behavior, within the host's supported bookmark scope. Check the saved bookmark and its button binding separately, then test settled results. Restored totals with changed sorting or label treatment do not pass. Record unsupported or untested state restoration explicitly.

Capture or update the intended baseline through the host's native bookmark mechanism where available. Inspect the resulting data, order, active projections and parameter state; empty visual-state objects are not evidence that sorting or drill state will be preserved. Do not manufacture product-internal state. Verify after the visuals settle: an immediate frame can still show the previous order or range.

Apply the [required Reset Filters arrangement](required-behavior.md#reset-filters-arrangement): include a compact reset icon plus **Reset Filters** at the very top-right, on the same row as top navigation, separate from slicers. With side navigation, retain the top-right content-header action. Apply this consistently in wireframes and reports unless the user requests another placement. Keep hover styling subtle and text readable in default, hover, pressed and focused states. A tooltip is not required merely to repeat the visible label. Preserve explicit limited-edit or preservation scope; report an omitted requirement instead of silently expanding such a task. A chart-local Zoom-out/Reset is not the report reset.

For a concrete PBIR visual-state example preserving query order/projections and formatting merge, see [Reset state authoring](reset-state.md). Prefer a native baseline capture where available; do not manufacture product-internal zoom caches. Use the current host's documented method to activate the bookmark action. Verify the resulting baseline restoration, not just button selection.

Center the icon, a small gap and the text as one unit within a content-sized button. Independently centered icon and text can leave excessive space between them; a centered button rectangle alone does not pass. Verify internal spacing, typography and combined alignment in the saved default state and in other states when interaction testing is authorized.

Define the intended baseline before creating the bookmark: default slicer/filter values, synced and hidden slicers, persistent selections, whether parameter selections are preserved or restored to a default, and intended page/view behavior. Resolve the host's supported bookmark data, display, current-page and visual-scope settings. Cover all intended pages and controls using supported scope; if a single bookmark cannot achieve that scope, diagnose and use a supported design, and name remaining exclusions. Do not label a current-page-only reset as report-wide. Avoid inadvertently changing page, visibility or temporal opening state when the intended action is filter reset. Bind the button to the actual saved bookmark and inspect persisted target/scope.

When interaction testing is authorized, change representative slicers, native filter-pane conditions and ZoomCharts selections, including synced/cross-page states where applicable; invoke reset and confirm the intended baseline and affected totals. Preserve structural visual filters such as ranking limits and intended sorting when clearing user selections, unless the defined baseline explicitly changes them. Check representative ranked/detail visuals as well as KPI totals after Reset; restored totals alone do not prove the visual baseline survived. Product drill/time/zoom state may have separate reset behavior: establish it rather than assuming a bookmark clears it. If interaction testing is deferred, record the bookmark and button as configured with behavior untested; static presence is not reset acceptance.

## Readable and coordinated text

Treat unreadable text or unjustifiably dominant labels beside subordinate neighboring charts as a failed typography outcome, even when bindings, counts and individual charts are valid. Establish a shared apparent hierarchy by text role; do not make a large panel's labels larger merely to occupy its space. Recompose or selectively omit optional labels when necessary rather than shrinking required text below readability.

Compare equivalent title, axis, category, value and legend roles across every chart and affected page, including native visuals. Resolve apparent size, weight and contrast from actual rendering, accounting for px/pt, responsiveness and customized overrides. Matching numeric settings is insufficient. Do not fix a Timeline in isolation while leaving its legends or neighboring charts inconsistent.

Inspect automatic text fitting and any supported minimum/maximum sizes alongside inherited, customized and saved settings. A configured font size does not prove the label renders at that size: fitting can reduce apparent text when space is tight. Diagnose the effective behavior using the selected product's declared controls and rendered evidence; do not infer a universal autosizing property or cause from one visual. Where fitting makes labels too small, adjust plot allocation, mark/category spacing or the initial viewport, or suppress optional labels under the rule below. Preserve required labels by recomposing the view rather than accepting illegible text.

Compare neighboring charts as a pair before accepting either one. At normal whole-page size, compare titles, axis titles, tick/category labels, values, legends and toolbar text role by role. Check available room and relative prominence: a spacious Timeline with small text beside a Bubble with dominant axis text fails even when both are individually readable. Adjust the two charts toward the chosen hierarchy; do not automatically enlarge every chart to the largest text or reduce everything to the smallest. Preserve the product's font units and responsive behavior, convert pt/px intentionally, and verify the resulting apparent sizes. Record exact local increments in the report's working notes rather than making a single report's +1 pt change a global preset.

For all chart types, displayed data labels must be readable at the intended whole-page viewing size. When there is not enough space to keep them readable, omit selected labels or turn data labels off completely through supported settings; do not shrink them into unreadable decoration. Retain readable axes where applicable, series/category identity and access to individual values through tooltips or detail. Recheck value access when interaction testing is authorized; otherwise distinguish configured access from tested behavior.

Review business-facing names across rendered titles, subtitles, legends, axes, table headers and, when authorized, tooltips. A polished title does not compensate for a legend exposing technical measure names or default aggregation wording. Use descriptive display names consistently wherever a field is reused; preserve the underlying bindings and quantitative meaning.

Inspect value-label text, background fill/opacity, border and placement as a coordinated treatment. A readable black-on-gray box can still violate a reference-led dark design. Resolve effective native and custom overrides, including Desktop-written/suffixed groups, Donut outside labels, faceted axes and Bubble axis titles. Use exact product controls; remove unnecessary label fills and borders when supported, or coordinate them with the reference while preserving contrast. A global theme color alone does not establish label compliance.

## Whole-report design acceptance sequence

Before authoring, identify repeated questions, decide which comparisons need field-parameter switchers, and plan report-wide color meanings under the [authoring defaults](preferred-defaults.md#color-identity-and-legends). Keep separate charts where simultaneous comparison adds clear value.

Review the proposed compositions together before committing to a page template. For each page, identify its analytical priority and dominant/supporting regions; justify repeated structures, table inclusion and any full-width KPI row by their contribution to analysis or comparison. Vary emphasis, panel proportions and geometry when the questions and data benefit, while keeping navigation, typography and semantic styling consistent. Reject mechanical repetition of a chart-and-table arrangement without a comparison benefit. Do not enforce variety through chart quotas, fixed page recipes or changes that weaken interpretation.

Review one representative saved page before repeating its layout. Check label readability at the intended whole-page size, compact KPI proportions and useful panel density. This gate applies even without a supplied design reference. Then review every page together for repetitive analysis/layout, conflicting color meanings, oversized elements and unreadable text; correct shared defects wherever they propagate.

For KPI groups, check the background and inter-card gaps as well as the individual cards. The [compact, side-aligned default](preferred-defaults.md#page-layout) fails when otherwise compact cards sit in a large empty band or are spread across the canvas solely to align with its edges. Retain wider groups only when their content or analytical hierarchy provides a reason.

Make the drill path apparent through native breadcrumbs or equally clear native cues; put additional necessary instructions in an accessible info control or footer, following the annotation contract. Avoid routine instructional subtitles. Keep it appropriate to the active view and distinguish drill from filtering/parameter switching. Review switched titles, units, sorting, legends and stable colors. Exercise switches/Reset when authorized; otherwise record untested behavior.

Inspect default, hover, pressed and focused button states using supported host controls when authorized. Keep hover changes restrained and text readable in each state. Static formatting alone does not prove rendered hover acceptance. Technical validation and working interactions cannot override a failed design check; user-observed defects remain unresolved until corrected or explicitly accepted.

## Report-wide legend marker contract

Coordinate native legend markers for comparable meanings across the report. A common shape (often circles with node charts) is a useful starting treatment, not a universal requirement. Preserve semantic differences and readable native product treatments; a circle/square difference alone does not fail design review.

This concerns swatches, not analytical marks: preserve employee cards, bars, meaningful shapes, quantitative size legends and line-style explanations. Explicit user marker requirements remain requirements; do not erase meaning to achieve uniformity.

Resolve native controls independently per product. Never invent a property, change analytical marks merely to force a swatch, or replace a functional legend with static shapes. If an explicit marker requirement cannot be expressed, report the tested limitation. For an adaptable preference, retain a readable supported native treatment and explain any meaningful departure.

Compare apparent marker size, filled area, contrast and spacing at whole-page scale. Equal numeric settings do not guarantee equal appearance. Hairline or indistinct swatches fail readability; differing shapes fail only when misleading or contrary to an explicit requirement. Check opening/filtered states using [effective-formatting diagnosis](effective-formatting.md).

## Acceptance checks

Apply the [relationship-report safeguards](relationship-report-safeguards.md) alongside this table. In particular, a Donut must show slice values and percentages even with an inline legend; missing value labels fail. Legends use inline mode wherever supported. Inspect Reset icon-to-text clearance at whole-page size, and verify both ranking and zero-first sorting after Reset. Graph categories default to color distinctions with a common shape; preserve selected shape/image exceptions. Related-dimension filtering, settled marks and parameter-switch states require their own checks.

Perform applicable checks for each affected page and relevant state. Concise notes or captures can supply evidence; no separate review form is required. A failed check stays unresolved until corrected, a precise blocker is reported, or the user explicitly changes the requirement. Keep technical validation, rendered design and exercised interaction results separate.

| Check | Pass evidence | Failure requiring correction |
|---|---|---|
| Reference fidelity | Saved whole-page render matches the reference contract for navigation, surfaces/gradients, KPI scale, chart palette, label treatment and density; exceptions are explicit. | Only dark background, blue buttons or a similar grid match; defining characteristics are missing or a technical fallback changes the intended hierarchy. |
| Report reset | Compact reset icon plus Reset targets the intended bookmark and scope; authorized live checks restore representative filters/selections and honor the defined parameter-selection behavior. | Missing reset action, a chart-local control offered as report reset, incorrect parameter behavior, partial scope presented as report-wide, or untested behavior claimed as verified. |
| Label surfaces | Text, fill, border and placement fit the chosen surface system and remain legible. | Default gray boxes/black text conflict with the reference despite passing basic contrast checks. |
| Column/bar label clearance | Ordinary values and additive totals sit fully outside terminal edges; optional segment labels fit fully inside with comfortable insets. Inspect smallest marks after allocating chart chrome. | Labels straddle boundaries, totals overlap columns, or labels are squeezed/shrunk into thin segments. See [placement rules](preferred-defaults.md#columnbar-label-placement-and-clearance). |
| Slicer text roles | Headers match headers and selected/date-input text matches equivalent value roles at whole-page scale, with deliberate hierarchy exceptions explained. | One slicer has visibly smaller text; equal property numbers or a general chart typography pass substitutes for comparing controls. |
| Global navigation scope | At normal whole-page size, page destinations form a distinct global header/rail; their placement and grouping clearly imply changing pages. | Tabs mingle with KPI/analytical rows, sit beneath a filter as though related to it, or resemble a chart parameter selector. |
| Control scope and consistency | Navigation occupies the same report-level region across pages, with consistent destination order and selected treatment; local selectors remain grouped with their chart/section. | Global and local controls appear to be one selector group; navigation moves or changes meaning across pages. |
| Navigation labels and destinations | Full selected/unselected labels are readable; configured destinations and active state match the intended pages. When authorized, exercise each destination and confirm the resulting page and active state. | Truncated labels, wrong destinations/active state, or claiming successful navigation from a static screenshot alone. If live checks are unauthorized, record them as untested. |
| Panel allocation | Graph and other main views have room for required readable states; supporting panels fit their content. Area percentages are starting sketches, not thresholds. | Sparse inflated panels or cramped main analysis impair the journey. |
| Useful density | Size compact KPI cards and chart panels around their content, analytical importance and intended viewing size. Consider additional analysis where useful, or justify fewer/larger panels. | Fixed grids, oversized sparse panels or chart-count targets override readable, useful composition. |
| Repetition and switchers | Repeated same-measure breakdowns use one chart with field-parameter switchers, or separate charts have a clear simultaneous-comparison benefit. Each view retains appropriate context and defined Reset behavior. | Repetitive charts lack a comparison benefit; switched titles, units, sorting, legends, colors or drill guidance mislead. |
| Report-wide color meaning | The same metric/category retains its color; unrelated meanings do not create false connections. Green/red used for favorable/adverse meaning are reserved for that purpose throughout the report. | Prominent colors imply unrelated categories are connected, or green/red alternate between good/bad and unrelated category/measure meanings. |
| Drill discoverability | A native breadcrumb/cue makes the path discoverable; necessary additional explanation uses an info control or footer. | Users cannot discover the path, guidance is stale, or filtering/switching is mislabeled as drill. |
| Button states | Reset is compact; default, hover, pressed and focused states retain readable text and restrained hover styling. Authorized state checks are distinguished from configuration. | Hover obscures text, creates excessive contrast, or unchecked states are claimed as verified. |
| Page render readiness | Every expected chart, card and table has loaded substantive content; first visits to later pages are checked as carefully as the landing page. | A successful capture contains loading frames or unresolved blanks and is counted as a completed visual review. Follow the [settled-render check](authoring.md#design-and-formatting-correction-gate). |
| Business-facing names | Rendered titles, legends, axes and table headers use understandable business terms; tooltip names are checked when authorized. | Internal helper/measure names or default aggregation wording remain in secondary surfaces despite a polished title. |
| Point and axis separation | Extreme points, ticks, axis titles and benchmark labels remain readable together; the correction preserves meaningful references, scales and eligible points. | Extra zoom margin changes the view but collisions remain; outliers or required labels are removed to mask the problem. Apply [point-chart review](point-chart-review.md#effective-axes-points-and-typography). |
| Saved opening state | Authorized normal save/close/reopen confirms the intended landing page, filter-pane state and initial temporal unit where applicable. | Only the warm authoring view or saved property values are offered as proof of a state that changes on reopening. Use the environment's lifecycle workflow; unverified or unauthorized checks remain explicit. |
| Typography | Neighboring charts have been compared directly by text role at normal page size; apparent size/weight, available room and hierarchy are coherent after effective overrides and unit conversion. | A small-text Timeline sits beside oversized Bubble axes; each is approved independently, or matching font values/enlarged crops are offered as proof of balance. |
| Donut surfaces and shades | Neutral slices have no visible outlines; connectors remain functional; a sequential rank palette places the darkest base shade on the largest displayed slice, with supported mapping and deliberate identity exceptions. | Bright slice boundaries remain unexplained, a nonexistent outline control is assumed, or gradients/automatic colors reverse the intended shade ranking. Apply the [Donut checks](../visuals/donut.md#slice-surfaces-and-sequential-shade-order). |
| Optional labels | Measure selection follows analytical meaning rather than binding order. Displayed values remain legible; suppressed optional values retain identity, scale and a configured value-access path. | Unreadable values retained as decoration, hidden required labels, or values no longer available anywhere. |
| Node metric selector | When several measures compete for node formatting, a selector was considered; one active encoding is preferred when simultaneous encodings reduce readability. The legend and measure context match the selection. | Unreadable competing encodings, or a selector changes formatting without updating its legend/context. |
| Legends | Encodings needing explanation have meaningful native legends; Map instead has the approved generated category legend. Labels, colors, shapes/images and independent outline meanings match actual marks in opening and filtered states. | Missing/unnamed/mismatched legend; a generated key replaces an available native legend outside the Map exception; exact limitations claimed as passed. |
| Legend readability and meaning | Native swatches are readable and comparable meanings coordinated; semantic shape/size/line distinctions are retained. | Indistinct or misleading swatches, an unmet explicit shape requirement, or analytical marks changed to hide limitations. |
| Organizational/hierarchical Graph | Opening, expanded and representative filtered states remain readable; large hierarchies use focus nodes. Organizational charts retain Card nodes and employee images or silhouette fallback, with image size adjusted as needed. Default organizational labels to employee name/role, with additional values accessible through tooltip/detail unless requested on nodes. Opening reporting lines explain the main structure; repeated identities/ambiguous roles are clear. | Unexplained isolated starting cards, unrelated-looking duplicates of one person, unreadable compressed nodes, Rectangle Text called Card, omitted supplied images, or overloaded organizational labels. Apply the [hierarchy recipe](../recipes/graph/organizational-hierarchy.md). |
| Distribution filters | A compact ZoomCharts bar/Donut alternative was evaluated before a bank of native slicers; retained search/range controls have a distinct purpose. Authorized checks confirm target propagation, selection feedback and reset. | Slicer bank accepted without considering useful distributions, or charts called filters without exercising their interactions. |
| Value semantics and filtering | The report's defined measures, categories, relevant boundaries and missing-data cases agree with independent model controls; helpers preserve the expected filtered edge set. | Invented score classifications, missing converted to zero, incorrect denominator behavior, stale labels/rows or helpers resurrecting blank edge groups. |
| Waterfall endpoints | Named opening and closing totals are visible together with contributions/subtotals; their business measures, units, period and independent equation agree. | Missing/unnamed closing endpoint, totals offscreen without an unavoidable disclosed exception, or a different closing measure substituted because it reconciles. Apply the [Waterfall guide](../visuals/waterfall.md#bridge-meaning-and-color). |
| Waterfall meaning and drill | Colors express business favorability; representative authorized child states have meaningful nonempty contributions and reconcile, with usable reset. | Red/green follows sign without business logic, mostly empty child categories, or an observed drill failure relabelled untested. |
| Correction regressions | Review every affected saved page after shared geometry, palette or theme changes. Confirm plot occupancy, small-set completeness, color identity, readable legends and values, and relevant authorized Reset/filter/drill behavior, including structural ranking filters and sorting. | A local fix creates empty plot bands, hides a small-set member, changes color meaning elsewhere, removes native functionality or loses ranking/sorting. Warm previews, successful captures and schema checks alone are insufficient. |

Native category legends are not interchangeable with static explanatory notes. Diagnose supported color settings before considering a replacement. A genuine capability blocker must identify the exact product/version and failed dependency; only an explicit user-accepted substitution can waive required native functionality. Routine layout and supported settings changes do not need separate approval.

Do not infer live behavior from a root screenshot. Exercise relevant states only when authorized; record untested behavior accurately and preserve existing permission limits. This does not downgrade a user-observed failure to an untested state.


## Compact controls and complete small-category review

These checks supplement the existing density, control-scope, legend and typography rules. They apply to planning and saved renders at normal whole-page size; use representative authorized drill/filter states where relevant. Do not invent fixed panel dimensions, font sizes, category-count ceilings or universal palettes from one report.

| Area | Acceptance condition | Design failure requiring correction within authorized scope |
|---|---|---|
| Control surfaces | Size dropdowns and numeric-range controls around their contents and practical interaction area. Use restrained padding; compact backgrounds or no separate background are appropriate. | Tall, mostly empty slicer blocks or unnecessary background surfaces occupy space needed by analysis. A distinct search/range purpose does not justify oversized geometry. |
| Global navigation | Follow user-requested layout alternatives; otherwise default page destinations to a dedicated global band above filters, or a separate left rail, with consistent order and active state. Separate them perceptually from parameter and filter controls. | Page destinations directly below slicers or inside analytical grouping look like chart parameters. Functional navigation or matching control heights does not establish clear scope. |
| Global reset | Follow user-requested layout alternatives; otherwise default the compact reset icon plus Reset to the top-right global header, consistently across pages, unless the user requests another placement. | Reset is merely right-aligned in a lower filter/analytical row rather than occupying the global top-right action area. |
| Donut/Pie allocation | Fit panel, mark radius and outside-label clearance together. With readable category labels already identifying the slices, hide a duplicate category legend unless it adds a distinct necessary meaning or access function. Review child states before omitting it. | A small donut sits in a large mostly empty panel, or a legend repeats the same category information already supplied by readable slice labels. Increasing only panel height is not a geometry solution. |
| Donut container proportions | Plan title, native inline legend, ring and labels together, with useful plot height and readable spacing at normal page size. | Wide, shallow containers squeeze the legend and ring while leaving large unused side areas. A high configured radius or visible values does not establish successful composition. |
| KPI group proportions | Size cards around actual values, labels and context; keep the group compact and align it deliberately within the page. | A few cards are distributed across all page width or enlarged vertically to consume space without a content-based reason. Wireframe approval alone does not waive this check. |
| Reset balance | The combined icon, gap and label group has visually even left/right outer clearance, vertical centering and no clipping. | Text-only centering or arbitrary margins leave excess blank space on one side, even when icon/text no longer overlap. |
| Category-axis space | Bars/columns use available category-axis space with proportionate gaps; sizing adapts to the eligible set and preserves true value lengths and scales. | Restrictive slot/mark settings compress categories into one edge and leave a large avoidable empty plot band; enlarging marks hides a member of a small readable set. |
| Report-wide color meaning | Effective measure, qualified category and status colors agree with the color inventory across pages; neutrals and deliberate derived shades have clear roles. | A prominent color or confusingly similar hue implies unrelated identities, a default palette silently overrides the mapping, or only hexadecimal inequality is checked. |
| Small category sets | Show every category together when the complete set is small and readable at an appropriate panel size. Three short KPI statuses should fit together without scrolling/navigation. Retain useful navigation for genuinely larger sets. | One of three short status bars is offscreen despite practical space for all three. Being reachable through an arrow does not pass this comparison check. |
| Distinguishable measures | Use different colors when helpful; the same color is acceptable when labels, shapes or line styles make the measures clear. Keep established status colors consistent. Inspect marks and legends at intended viewing size. | Measures cannot be told apart, or color implies an unintended status/severity scale. Different hex codes alone do not establish clarity. |
| Axis-title hierarchy | Keep axis titles subordinate to chart titles and coordinated with tick/category text, legends and neighboring charts. Inspect effective product font units, responsiveness and saved overrides. | Scatter/Bubble axis titles dominate other report text or appear disproportionately large relative to adjacent charts. Individual legibility is insufficient. |

Treat any applicable failed row as a failed design review, even when schemas, bindings, values and interactions pass. Review the affected visual and whole page after correction. Do not call an unresolved defect reviewed/final or downgrade user-observed failure to untested behavior. If the current task prohibits report edits, preserve the report, record the defect and propose its correction instead of claiming a pass. An explicit user-accepted exception must identify the affected check and scope; routine technical success is not such acceptance.

For Graph, empty or effectively invisible native legend markers are a failed legend, not minor polish. Inspect actual swatches independently of their text and of node fills at normal viewing size. A larger configured markerSize is not a fix unless a fresh render shows visible markers. Preserve required Card geometry and investigate supported independent legend symbols before suggesting a correction; record an unresolved exact-version limitation without drawing a substitute legend.

## Organizational-chart acceptance

Apply the [organizational-chart design and acceptance guidance](../recipes/graph/organizational-hierarchy.md#organizational-chart-design-and-acceptance). Require rendered native child-count badges reconciled to distinct child relationships, compact readable cards with supporting portraits, proportionate supporting panels, and a useful opening hierarchy. Check opening, expanded and filtered states, including leaves and the meaning of total versus hidden-child counts. Missing badges or avoidable restrictions on visible structure fail visual review even when schema, data and interaction checks pass. Review both the Graph and the full page after corrections.

## Compact native controls and summary cards

Use a Desktop-generated minimal native page navigator as a baseline when valid authored formatting produces blank buttons. Preserve its identity, destinations, active state and host schema; add formatting incrementally with a saved-render check. Do not reuse report-specific visual IDs or freeze a host schema version as a universal template. A generated navigator that validates but renders blank is still failed.

When a multivalue native card ignores the intended grid or truncates labels, consider separate single-value cards arranged in the desired compact grid. Use actual label length and viewing scale to decide; do not impose four cards, fixed dimensions or one typography setting on unrelated reports. Preserve bookmark references/visibility intentionally and recheck totals, labels and whole-page balance.

## Navigation and proportion compliance

Enforce the existing top/side navigation hierarchy in both wireframe and saved report. Horizontal global navigation belongs at the top, before the page/report title and filters; the title must not sit above it. Vertical global navigation may occupy a separate side rail, with the content title alongside it. Keep destination order and active treatment consistent across pages. A page-switching preview control outside the report canvas is not proof of in-report placement.

Check horizontal bar panels against the normal 30%-of-page-width allocation; note the content-based reason for a wider exception. Check supported derived gradients and the single-series area treatment alongside text/legend contrast. The [design helper](proposal-contract.md#review-checks) flags candidate geometry/fidelity defects; rendered whole-page review remains required. Correct selected-feature omissions before acceptance rather than counting validator success as design compliance.

## Header, KPI and point-size fidelity

Reserve visible breathing space **between** Reset, slicer labels/controls and the KPI row. Budget each control's complete rendered footprint, including header text, date-slider handles, focus/hover chrome and dropdown edges; a nonintersecting container grid does not establish clearance. Check Reset-to-Product-label and date-slider-to-KPI transitions explicitly at the intended whole-page scale. Recheck after changing slicer height, fonts, padding or pane/viewport size. Fix crowded transitions as one composition rather than squeezing the next row or reducing legibility.

`review-design.py --report <report.Report>` warns on candidate header-control overlaps and small external gaps, including nearby native KPI shapes. Its default review gap is 1.2% of canvas height; `--control-gap <canvas units>` allows a task-specific review threshold. This is a geometry warning, not a universal minimum or screenshot measurement. It cannot see overflowing labels, open dropdowns, native handle bounds or all composite/group states. A warning-free result still requires rendered review; do not move a control by an arbitrary increment merely to clear the heuristic.

Before the first proposal and again in saved rendering, review navigation, title, description, reset and slicers as one composition. Remove large unused bands and unnecessary vertical separation; keep global navigation before titles/filters and retain distinct control scopes. Do not compress controls into ambiguity to save space. Check the actual header text and practical targets, not just occupied rectangles.

Enforce the existing compact KPI default: size around values, labels and useful context, align the group to one side, minimize internal/background waste, and preserve an approved compact reference. A full-width row of dominant tiles fails without a content-based reason. Fix layout rather than enlarging cards to accommodate an inflexible preview. Check chart area recovered for useful context and compare actual whole-page proportions with the approved plan.

For Scatter, inspect point visibility against the available plot area and density. Enlarge tiny uniform nodes where space permits, using exact supported styling controls; check overlap, outliers and selection clarity afterward. Size does not need another quantitative encoding. Retain meaningful Bubble size relationships and do not introduce a Bubble size role into Scatter. See the point-chart review for identity, eligible counts and effective controls.

Automatic subtitles that expose long field/aggregation summaries are a presentation defect. Replace them with useful context or disable them through the supported VCO; preserve needed drill guidance through an equally clear cue. A blank navigator fails regardless of schema success: diagnose a minimal native baseline, or use supported page buttons preserving destinations, location and active state. Review the resulting render; configure and test click behavior separately within authorization.

## Required appearance acceptance

Before presenting the first wireframe and again before design acceptance, explicitly review these outcomes together: useful analytical coverage within the request's scope; tables sized to their real columns and rows; no avoidable empty header bands; compact content-sized slicer surfaces; and the visible Reset icon-gap-label group with balanced outer clearance. Recompose the surrounding layout after a clipping fix rather than merely enlarging the control or panel. White slicer backgrounds are allowed when proportionate; tall, mostly empty decorative blocks are not. A property change, occupied rectangle, chart count or structural pass is not visible acceptance. Keep each known failure open until corrected and rechecked or precisely blocked.

Use the [required presentation contract](required-behavior.md) for Donut category identification and Reset Filters geometry. Inspect actual visible placement at intended page size, including hover/focus states where authorized; do not accept a property value as the appearance. Compare the final view against the user's reference in words and directions. Check global/category/inside/outside/member overrides when labels or images disagree with authored defaults. Failed required appearance remains a failed design review even when schemas and totals pass.

For an advertised small top-N set, count the visible opening marks as well as eligible rows. Coordinate initial unit height, fixed height, bar spacing and plot height through the selected product's controls; a maximum-height property alone may not make automatic sizing display every row. Recompose the panel before accepting avoidable scrolling. Keep typography and instructions clear of legends and toolbars.

## Annotation and creation-stage color review

Apply [necessary explanations and their placement](required-behavior.md#necessary-explanations-and-their-placement). Review every extra note for a decision/interpretation benefit and an info-button/footer location. Remove repeated dates visible in slicers and scattered notes in otherwise analytical space. Essential titles, units, labels, legends and native interaction cues remain at their point of use. Info controls need discoverability and keyboard access; avoid hover-only essential caveats.

At report creation review actual semantic mappings, gradients, ranked shades, contrasting measures, status colors and legible legends across all affected pages. A grayscale proposal and a structural pass cannot satisfy this check. A defining user-supplied color reference remains authoritative; a renderer's incidental colors do not. Record a visible color pass separately from an independently checked color field and from authorized changed-state behavior.

## Reference-led supporting controls and stack acceptance

Apply the [rich KPI and native Reset recipes](reference-fidelity.md). Review all reference information roles, not just number/palette/rounded-card presence. A reference card with context, achievement track, target and variance does not pass as a number with an accent underline. Validate one representative real card/control before duplicating it; preserve data-supported measures and coherent filter context.

Stacked columns/bars must have flush internal joins and only rounded outer corners through the product's stack controls, with series radius zero. Check positive, negative, tiny and single-segment stacks; do not accept capsule-shaped internal segments from an unstacked preset. Series labels and stack totals have independent controls. Inspect both; suppress optional clutter without removing genuine negative values.

For small ordinal sets compare query membership with initially visible marks. A small required set partially hidden behind continuation arrows fails simultaneous visibility even when every member is in the model. Inspect effective runtime sizing, saved overrides, initial framing, usable plot height, fixed-mode gaps and panel allocation before choosing another supported correction. A numeric sizing setting alone does not establish a working layout. If blocked, retain the exact unresolved count/access limitation; do not promote “populated” or “core report exists” to design passed.

Check settled default and representative selected/child states for requested drill/cross-filter and native controls. Exercise Reset against changed slicers/selections, independently reconciled totals, baseline sort and detail scope. Map cluster expansion, lower-band continuation, page buttons and hover/focus need their own observed outcomes. Unavailable input is not permission to infer them. Blank first-visit frames are not accepted evidence; warm/recapture only affected pages under the selected host's retry rules, then review the whole affected page.


## Saved typography and series-treatment gate

Run `review-design.py --plan <plan.json> --report <report.Report>` to obtain
`required_outcomes`, including each page's `/typography` `saved_fingerprint`.
The helper needs Python 3 and the distributed skill's relative resources; no
Desktop access is needed for these static checks. Saved render review still
requires the report-authoring host's supported capture workflow.

1. Inspect a settled saved whole page at the intended viewing size. Compare
   titles, categories, axes, values, legends and toolbar text across neighboring
   charts and against native controls/KPIs. Enlarged crops help diagnosis only.
2. Record a separate `<page-name>/typography` acceptance entry with `status`,
   concrete `evidence`, `viewport` (viewing size and fit/zoom), `roles_reviewed`
   (`titles`, `categories`, `axes`, `values`, `legends`, `toolbar`) and
   `reviewed_fingerprint` copied from the inspected saved report's review output.
   Mention absent roles and justified prominence differences in the evidence.
   A composition pass or “all charts loaded” is insufficient. A fingerprint
   associates evidence with settings; it does not prove that inspection happened.
3. Changing panel/canvas dimensions, bindings, text, units, responsive sizing or
   formatting invalidates that page's typography evidence. Save, capture and
   compare the whole affected page again, then record the new fingerprint only
   after review. Do not copy a new digest onto an old observation. Automatic
   license bookkeeping is excluded; other formatting changes are conservative
   review triggers. Model/data, viewport or runtime changes can also invalidate
   readability without changing the fingerprint: recheck manually in those cases.
4. For a single un-split Timeline/TimeSeries/Line series with no selected or
   justified alternative, resolve the supported area default. Inspect defaults,
   active normalized slots, direct overrides, inheritance, boundary color and
   visible fill. Verify after save/reopen. Keep multi-series, category splits,
   chosen columns/reference treatments and intentional existing designs governed
   by their actual semantics. An alternative line needs
   `configuration_review.series_treatment_decision` with `treatment: "line"`,
   `basis` (`user_selected`, `analytical` or `preserve_existing`), `scope` and
   actual `evidence`. This records a decision, not a rendered pass.
5. Carry `<panel-id>/series-treatment` into acceptance for temporal/ordered-series
   panels. Record observed shading/treatment and any valid exception. Add exact
   supported `configuration_review.runtime_checks` for saved type/inheritance/fill
   where available; never infer a setting name from another product. Run delivery
   review with the updated acceptance file. Explicit type conflicts, unscoped
   single-series lines and zero area-fill opacity are findings, not auto-fixes.

For example, a typography entry may record a saved page at its intended fit size,
all six roles, readable time-axis ticks and proportionate ranking labels, plus
the emitted digest. A treatment entry may describe visible translucent fill
beneath a single-series boundary after reopening. These observations must come
from the actual report; example text is not evidence. Failed outcomes remain
failed until corrected and reviewed; unavailable checks stay scoped unverified.
The helper checks evidence completeness/freshness and explicit saved settings;
it neither judges pixels nor guarantees effective host inheritance or shading.
