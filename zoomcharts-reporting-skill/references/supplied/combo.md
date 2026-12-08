# Combo supplied AI reference

Use this guide for Drill Down Combo PRO setting behavior, prerequisites, field
setup and interactions. The user supplied **Drill Down Combo PRO AI Reference.docx**,
whose stated documentation snapshot is **23 November 2026**. Its **343 complete
entries** have been imported into [the Combo documentation corpus](../documentation/combo.jsonl),
with full documentation paths, descriptions, options, defaults where stated,
hyperlinks and both licensing-comparison tables. The [source index](../documentation/combo.md)
supports browsing. [Source provenance and discrepancies](combo.json)
record the original document hash and import details.

The import is local and makes no website requests. These entries replace the
older website text at matching Combo URLs; the other indexed pages retain their
existing cache status. Importing 343 entries does not establish that all 612
indexed Combo URLs have full text, that every product feature is covered, or that
the text matches the version of a particular report's installed package.

## Find the relevant setting

Search with the selected visual and the full parent group. Repeated labels such
as Position, General, Font Color and Apply Settings To refer to different settings
under different parents. Results include the documentation path and source kind.
Read the complete relevant entry with `--page`; excerpts may omit prerequisites.

```text
python <skill>/scripts/lookup-documentation.py --visual combo --search "Series Apply Settings To"
python <skill>/scripts/lookup-documentation.py --visual combo --page "series/apply-settings-to/"
python <skill>/scripts/lookup-documentation.py --visual combo --search "Series Value Labels Position Layout"
python <skill>/scripts/lookup-documentation.py --visual combo --search "Secondary Y Axis"
python <skill>/scripts/lookup-documentation.py --visual combo --page "free-vs-paid-fields/"
```

## Configuration decisions

- Start with the field contract: Category plus at least one numerical Series
  field. Order category columns from the highest drill level to the lowest, and
  place each measure in its own Series field. Legend, Color, dynamic thresholds
  and Tooltip Content serve different purposes; bind only those the task needs.
- A Legend field can split series into segments, but only for series with Split
  by Legend enabled. It also makes Data Colors available. Distinguish generated
  Legend segments from multiple measure series and from the optional Color field.
  Retain the [categorical stack/cluster recipes](../recipes/combo-family/series-design.md).
- For Series, choose shared Default settings or an individual series under Apply
  Settings To. Individual customization depends on Use Default Settings; the
  document says editing an individual series turns inheritance off automatically.
  When authoring PBIR, resolve the corresponding declared properties and write a
  coherent inherited/customized state; do not assume a UI side effect will run.
- Value labels and total-value labels have their own enablement, inheritance and
  formatting groups. Enabling series marks does not enable their labels. Treat
  the document's stated label defaults as source behavior, separate from this
  user's approved label preferences and current-report overrides.
- Enable Secondary Y-Axis before assigning a series to it using Series > General
  > Value Axis. The document places gridlines under Primary Y-Axis. Confirm units,
  axis assignment and label readability in the actual report.
- Threshold options depend on threshold Type and Value Type; some are conditional
  on calculated values, areas or change thresholds. Distinguish dynamic threshold
  field values, calculated thresholds, constant thresholds and a Reference Line
  series. Read the selected mechanism's complete entry before configuring it.
- Stacking mode, per-series stack/cluster positioning, label totals and corner
  rounding have separate scopes. The document distinguishes outer-column rounding
  under Stacking from per-segment rounding under an individual series.
- Documented click, touch, selection, drill and toolbar behavior explains intended
  interactions. It does not close the skill's deferred runtime checks or establish
  that an interaction worked in a specific report.

## Authority and source discrepancies

Apply the [shared evidence and precedence rules](../shared/supplied-references.md#evidence-and-precedence) and [document trust boundary](../shared/supplied-references.md). A setting without a stated default does not establish one. Keep Combo explanations distinct from Combo Bar.

Two source issues need explicit handling:

1. **Category hierarchy limit:** Data Fields > Category says up to **9** hierarchy
   levels, while Free vs Paid Fields says up to **12** category columns with paid
   features. The bundled package also declares a Category maximum of **12**. Keep
   both source statements visible and preserve the package schema. If a task
   requires 10–12 levels, resolve behavior for the target package/report with
   targeted evidence; neither change the validator limit to 9 nor claim 12 levels
   have been runtime-verified.
2. **Cross-product links:** The Category hyperlinks in Quickstart and the licensing table point to a **Combo Bar** page; use this reference's own Data Fields > Category entry for Combo guidance. General exported-URL normalization and verification limits are defined in [source discrepancies](../shared/supplied-references.md#source-discrepancies).

The import retains the license comparison as documentation. Existing limits on
license/internal/state properties, publishing, Desktop lifecycle, and design or
interaction acceptance remain in force.
