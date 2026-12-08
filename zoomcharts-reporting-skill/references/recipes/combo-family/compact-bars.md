# Compact Combo Bar sizing

Use with the [Combo Bar guide](../../visuals/combo-bar.md) and exact runtime metadata. Inspect opening and child category counts, series/stack/cluster structure, label lengths and available plot height after titles, controls, axes and legends.

1. Choose a panel proportional to the information. A short comparison should not acquire oversized bars merely because the panel is large. Reclaim unnecessary panel space for useful analysis.
2. Resolve the sizing mode first. In Combo Bar, `facetAxis.fixedWidth` selects fixed sizing; inspect `maxDrawnWidth` and `columnSpacing` together for fixed mark height and gaps. In automatic sizing inspect `initialUnitWidth` (0 means automatic) and `maxUnitWidth`. Confirm names, units and interactions against the selected version; changing automatic limits alone is not a reliable correction for fixed mode.
3. Budget category slots and gaps within usable plot height. Include all clustered series and their gaps; stacks share a category slot. `seriesDefault.widthScale` and effective `seriesN.widthScale` are Height Percent, not pixels, and operate relative to available slots. Diagnose explicit/suffixed overrides before changing defaults. Do not transplant values from vertical Combo or another panel.
4. Keep category/value labels readable and marks easy to select at intended whole-page size. Tune label room, slot size, gap and font together; do not achieve compactness with illegible text or impractical pointer targets. Recheck legend markers independently.
5. In a small set that fits legibly, verify all expected categories are visible without avoidable arrows/scrolling. In a larger set, preserve useful navigation and access to every member; do not truncate the source or claim initial-viewport counts prove completeness.
6. Inspect saved opening, filtered, drilled and empty states; verify persistence after the relevant save/reload workflow. Check neighboring panels and whole-page proportions after the local correction.

Record the chosen dimensions and settings in task notes. The reusable rule is this dependency-aware sizing and verification process, not a fixed bar height, gap, maximum slot size or category-count threshold.

## Complete small-set review

When a title promises a small top-N set, count visible bars in the saved opening render as well as query rows. A maximum unit height with automatic initial sizing may still hide a row. Reconcile the product's initial unit height, fixed-height switch, drawn height, spacing and available plot area; use the exact Combo Bar capability names rather than native column controls. Recheck labels, sort and required filtered/child states after correction. Dataset-specific heights are evidence, not new global defaults.

If fixed and automatic sizing controls still hide members of a required small set, inspect the loaded product version, effective saved overrides/state, spacing, usable height and viewport after the applicable save/reopen workflow. Do not repeat unchanged numerical attempts or hide remaining members; compare exact visible/eligible counts and test continuation separately when authorized.
