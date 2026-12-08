# Shared feature semantics and review

For proactive recommendations read [exploration planning](exploration-planning.md) and [feature cards](feature-cards.md). The checks below validate chosen features; they are not an instruction to enable every supported feature.

Apply these checks when the requested feature is supported by the selected product. Use its guide, package schema and behavior sources for actual roles and controls; this file does not establish new product capabilities. The [current defaults](preferred-defaults.md) own the general design choices, and [shared authoring](authoring.md#design-and-formatting-correction-gate) owns the correction process.

Reuse existing fields and measures when they express the request; create DAX only for required logic through the semantic-model workflow.

## Numeric KPIs and comparisons

Keep numeric KPI values numeric and use supported formatting controls. Native KPI card styling, including font weight, follows the report design and is not forced bold by this skill. Donut center KPI numeric bold is a Donut-specific requirement in the [Donut KPI recipe](../recipes/donut/kpi-targets.md#binding-and-verified-formatting). Label emphasis remains separate from numeric emphasis.

Resolve native card/KPI formatting through the base report workflow's current native-visual metadata. ZoomCharts property names apply only to their declared product.

Choose one owner for scaling and suffixes. Prefer the existing numeric measure with supported visual display units; use a deliberate numeric display measure with a matching model format only when needed. Avoid double scaling and text DAX for numeric KPIs. Preserve the plotted measure's intended grain and units. Display-unit names and enum values come from the selected schema.

For reference/target comparisons, establish comparison grain, period, aggregation and missing/zero-target behavior independently. A percentage may describe attainment, relative change or share of a total; verify the intended meaning rather than choosing a calculation by its appearance. Keep category and variance-indicator legends distinguishable.

Preserve source-value meaning, including missing versus zero. Score categories, targets and thresholds are report-specific, not requirements of this skill. For exception shares, a nonempty eligible population with no exceptions returns 0%; an absent/zero eligible denominator returns BLANK.

Check numerator/denominator grain and filter context independently. Apply the selected product's axis settings and dependencies; for Scatter see its separate-axis configuration guidance.

## Filter context, auxiliary fields and blanks

Displayed totals, selected-member totals and hierarchy-level totals can have different contexts. Verify the requested contexts before changing measures. A root capture does not establish selected-leaf or reset behavior.

Nonblank auxiliary labels, references and tooltip measures can retain groups whose plotted values are blank. Compare the queried rows with and without those bindings. Gate auxiliary content on the actual plotted measure only when the reporting requirement calls for it; preserve genuine zeros and intentional target-only groups. Do not use loose zero comparisons to stand in for blank detection.

For Graph, gate focus, color, label and other auxiliary **measures** on the underlying real edge measure when they must not retain filtered-out relationships. An unconditional focus value of 1 can keep blank edge groups alive in `SUMMARIZECOLUMNS`, producing unexpected nodes or Empty Value Data. Compare grouped queries including all bound helpers with the expected filtered edge set; see the [hierarchy recipe](../recipes/graph/organizational-hierarchy.md#blank-safe-helper-measures). Do not erase genuine zero-valued edges or intentional context nodes.

Review blank plotted values, genuine zeros, missing references and relevant filter states separately. Use the semantic-model workflow for required DAX changes; do not conceal an unexplained visual/query difference by changing the measure.

## Images and label coverage

Resolve image identity at every requested hierarchy level, including parent identity where names repeat. Match the selected product's URL/Base64 contract and provide a deliberate missing-image fallback or intentional image absence. Use recognizable images rather than tiny embedded codes. Inventory expected members, nonempty image/label values and actually readable rendered content separately. Check the smallest marks and requested child states at whole-page size; an enlarged crop is insufficient evidence of fit.

For organizational charts specifically, default to Card nodes but always offer a supported node-type choice during setup planning; honor selected alternatives and adapt their supported controls. For the Card treatment, use Card nodes, retain supplied employee images and provide a generic silhouette where no image is available. Bind images for both source and target endpoints. Adjust image size for readability and available space. See the [hierarchy recipe](../recipes/graph/organizational-hierarchy.md); this does not impose portraits or Card nodes on unrelated graphs.

Distinguish an outline baked into an image from one added by the visual. Use the product-specific image-node treatment where applicable. Preserve required member and feature coverage when correcting clipping or overlap.

## Static and dynamic color coverage

First choose the [page color strategy](preferred-defaults.md#color-identity-and-legends). Stable member-to-color inventories apply when category identity is required; an intentional base-fill-derived palette does not require a distinct hue assignment for every member. Review derived-shade separation and measure-level coordination instead, retaining any explicitly required member identities. Build expected member/color coverage from an independent model inventory, including hierarchy parents where names repeat; do not derive completeness from the authored color entries themselves. Verify all requested members and cross-visual identities through each product's actual selector or encoding mechanism. A recorded source or matching root colors alone does not prove complete coverage.

For dynamic rules, define domain, ranking/filter scope, ties and blank handling. A blank result does not prove that a static category color will be restored. Check the selected product's actual precedence and fallback while retaining distinguishable nonwinners and required identities. Verify changed winners and child states when authorized; do not hard-code the current winner as a substitute for the rule.
