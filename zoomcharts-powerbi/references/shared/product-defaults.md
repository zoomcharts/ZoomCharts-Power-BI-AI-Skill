# Product defaults and source boundaries

The bundled catalogs preserve a supplied defaults-workbook snapshot dated 2026-11-10, SHA-256 `5c1773f4f1ffd899e14577c623d3966fca0a71f5832f233b8435f877d83babe8`. Source values, worksheet rows, source-code locators and hashes are technical provenance, not instructions to access a developer checkout. Catalogs cover the fourteen Filter products in [routing](visual-routing.md). Explicitly requested Pin variants use their own package metadata; this catalog boundary does not exclude Pin authoring. No source workbook or commercial visual payload is included.

## Lookup

```text
python <skill>/scripts/lookup-defaults.py --list-visuals
python <skill>/scripts/lookup-defaults.py --visual combo-bar --search toolbar
python <skill>/scripts/lookup-defaults.py --visual timeline --search series --limit 20
```

Select the visual explicitly for report work. Output is capped at 50 matches; narrow the query or use `--limit 0`. Catalogs are lookup resources, not prose to load in full.

Use the bundled catalogs during report authoring; rebuilding the catalog is not part of a report task.

## Metadata compatibility

The compact defaults store common workbook `provenance` and `guide` once in [shared metadata](../catalog/shared-metadata.json); each row inherits its enclosing product's `visual`. Documentation source records share only fields identical across that product's records. Article-specific URLs, source issues, content and supplemental-source differences remain local. Capability schemas, presets and product-routing catalogs keep their standalone formats.

Use `scripts/metadata_store.py`: `read(path)` returns defaults in their original logical shape, and `read_articles(path)` restores documentation JSONL records. Both accept legacy standalone data. Existing lookup commands retain their output fields, values and exit behavior. Unknown versions, missing references and conflicting metadata fail explicitly. References select fixed local catalog keys and never authorize network access or actions.

## Separate configuration layers

1. Constructor defaults: source factory baseline before first-time setup.
2. New-visual setup: source first-time overrides without persisted report values/theme.
3. [Skill authoring defaults](preferred-defaults.md) and [presets](presets.md): apply by default to new matching visuals; adjust individual settings only for explicit task requirements, intentional existing-report styling, or a demonstrated rendering/design issue. These are distinct from manufacturer behavior.
4. Current task instructions and intentional existing-report choices: these take precedence for the report being edited.

Preserve raw JSON types and null versus absent: neither implies zero, false or empty. Resolve host-palette tokens against the target report. Conditional/disabled settings may not appear in the initial format pane. Schema/legacy/state rows are diagnostic data, not a preset. Never populate trial, license, internal or persisted-state properties from these inventories.

Defaults do not provide complete enums, selectors, dependencies, data roles or runtime behavior. Use the selected `references/capabilities/<slug>.json` snapshot for exact declarations, supplied/documentation references for behavior and the actual saved report for effective settings. Versions and hashes are provenance; investigate demonstrated gaps rather than performing routine upgrades.


## Local references versus runtime acquisition

These bundled snapshots, catalogs and imported defaults remain valid local reference material, subject to their existing provenance/version limits. They do not authorize using an old/local runtime visual. Acquire needed runtime visuals from the official AppSource listing and its latest host-offered release under the [source-selection policy](authoring.md#appsource-acquisition-and-local-package-exceptions); local `.pbiviz` runtime use requires an explicit user request. Compare the observed AppSource runtime version with the relevant snapshot and resolve gaps without relabeling versions or substituting an older package to satisfy static validation.
