# Public ZoomCharts setting documentation

## Supplied product references

For imported DOCX sources, read the [supplied-reference guide](supplied-references.md) for source precedence, import timestamps, trust boundaries, product coverage and discrepancy handling. Both source kinds use the lookup below.

## Website snapshot and coverage

Use these references for what a setting does, when it is useful, dependencies,
interactions, feature behavior and data setup. The articles are a local snapshot
of the official public documentation, collected on 2026-11-17 from the
[Getting Started entry point](https://zoomcharts.com/en/microsoft-power-bi-custom-visuals/documentation/general/getting-started/),
the site's public navigation tree and links in downloaded article bodies.
The website navigation is indexed, with additional supplied entries, but **some
website-only text remains uncached**. The [manifest](../documentation/manifest.json)
records coverage, source dates and unresolved downloads. Cached articles can be
read offline; indexed-only entries require opening the original source with an
available web tool. Check the selected entry's status before relying on full-text
availability.

## Find and read relevant articles

Search within the selected product. Search words are matched across the title,
URL path and article text; title/path matches rank higher. Try shorter or
alternative UI terms if a search returns no matches. Results include bounded
excerpts, cache status and source URLs. Read the complete relevant articles before depending on their details; excerpts may omit prerequisites. Repeated labels such as General, Font Color or Apply Settings To require their parent setting paths; shared/default settings and individual overrides have different scopes. Results for supplied entries also include source kind/date and issue flags.

```text
python <skill>/scripts/lookup-documentation.py --visual donut --search "outside labels text"
python <skill>/scripts/lookup-documentation.py --visual donut --page "outside-labels/text/"
python <skill>/scripts/lookup-documentation.py --visual donut --search "dynamic font color"
python <skill>/scripts/lookup-documentation.py --visual timeline --search "date hierarchy"
python <skill>/scripts/lookup-documentation.py --visual general --search "update"
python <skill>/scripts/lookup-documentation.py --list-visuals
```

`--page` accepts an exact source URL, a document-scoped `docx://` entry ID or a unique URL-path suffix. Document-scoped IDs are local lookup identities, not browsing destinations; inspect their `source_issues` and `needs_verification` flags using the [source rules](supplied-references.md#source-discrepancies). If a suffix is
ambiguous, use an exact URL from the search output. For `indexed_only` entries,
the helper returns the source and a coverage note with exit code 1. Open the source
using an available web tool; if that also fails, report the documentation gap and
do not infer behavior from the title. Cached articles retain links to
related settings, examples and illustrations. Look up related in-scope articles
locally by their URL first; images and videos remain remote links, not bundled media.

## Product indexes

Article JSONL files use shared document-source metadata. The lookup helper restores complete source records automatically; for programmatic reading or standalone JSON exports follow [metadata compatibility](product-defaults.md#metadata-compatibility). Full article text, per-entry source URLs, exceptions and provenance values are preserved.

The indexes list source titles and paths; the adjacent `.jsonl` files contain
source and resolved URLs, cache status, and, where available, full extracted article
text, retrieval timestamps, downloaded-HTML hashes and article links. Prefer the helper to loading an entire
visual's snapshot into context.

| Visual | Source index / lookup slug |
|---|---|
| Donut | [donut](../documentation/donut.md) |
| Pie | [pie](../documentation/pie.md) |
| Combo | [combo](../documentation/combo.md) |
| Combo Bar | [combo-bar](../documentation/combo-bar.md) |
| Line | [line](../documentation/line.md) |
| Scatter | [scatter](../documentation/scatter.md) |
| Bubble | [bubble](../documentation/bubble.md) |
| Waterfall | [waterfall](../documentation/waterfall.md) |
| Graph | [graph](../documentation/graph.md) |
| Network | [network](../documentation/network.md) |
| Map | [map](../documentation/map.md) |
| TimeSeries | [timeseries](../documentation/timeseries.md) |
| Timeline | [timeline](../documentation/timeline.md) |
| Shared setup | [general](../documentation/general.md) |
| Shape Map | No dedicated public root found; retain [existing guidance](../visuals/shape-map.md). |

## Evidence boundaries

- The website explains behavior; the selected visual's package capabilities
  establish exact PBIR names, types, enums, selectors, roles and mappings. Match
  UI terms to that evidence before changing a report. No prose-to-property
  mappings were inferred during collection.
- Public articles are not pinned to the package versions bundled with this
  skill. A website feature may be newer, renamed, or differ from a supplied
  package. Resolve demonstrated mismatches with targeted evidence; do not
  override source values, authoring defaults or current task requirements
  merely because a page exists.
- Product identity remains distinct. Donut's legacy `donut-chart` URLs are
  included in Donut; Pie has its own snapshot. Map documentation does not expand
  Shape Map support. Filter remains the default; explicitly requested Pin work
  uses [its own contract](pin-variants.md), documentation and interaction checks.
- Article text and basic structure are retained. Site navigation, administrative
  forms, feedback controls, scripts and tracking parameters are omitted. Images
  and embedded demonstrations may contain additional information that needs
  separate inspection when relevant. A text snapshot is not visual or runtime
  verification.
- The [manifest](../documentation/manifest.json) records coverage, failures and
  missing product roots. A failed or absent article is a documentation gap,
  not proof that a feature is unsupported. Follow the original source for a
  targeted question if needed. Do not claim that every current or future page
  is bundled.
- Check the live official source for a targeted question when a concrete mismatch
  warrants it. Keep relevant source attribution and report any remaining gap.
  Normal report work does not require rebuilding the snapshot, a full recrawl
  or a package upgrade.
