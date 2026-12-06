# Explicitly requested Pin variants

Use Filter variants for all new builds by default. Use a Pin variant only when the user explicitly requests it. Preserve intentional existing Pin visuals when editing; an existing Pin does not make Pin the default for new visuals. Requesting a Pin visual does not itself authorize publishing or pinning it to a Service dashboard.

## Identity and metadata

The bundled fourteen schemas, binding examples, presets and mixed-report validator cover Filter variants. For requested Pin authoring, identify the actual Pin package or exact existing Pin instance and inspect its own GUID, roles, mappings, property schemas and feature flags. Do not derive a Pin GUID by modifying a Filter name, relabel a Filter package, or assume identical contracts.

Inspect an authorized Pin package without executing its payload:

```text
python <skill>/scripts/visual-metadata.py <pin.pbiviz> --visual <family-slug> --variant Pin --output <pin-metadata.json>
```

Use a family such as `donut` or `combo` for `--visual`; `--variant Pin` explicitly selects Pin inspection. The default remains Filter and rejects accidental Pin inspection. Identification checks package declarations and conflicts; it does not authenticate the publisher or prove runtime behavior. If the required package/contract is unavailable, identify that precise dependency rather than silently substituting Filter.

## Author and review

Use the base report workflow for exact registration and PBIR schemas. Adapt shared typography, layout, palette and design-review requirements through the Pin package's own supported settings. Filter presets can inform design intent, but verify every property against Pin metadata before reuse. Keep Pin metadata separate from the bundled Filter registry; do not pass it as a Filter `--metadata` override or present a Filter validator result as Pin validation.

Run base report/schema checks and review the actual Pin bindings and settings against the extracted contract. Keep uncovered checks explicit. Review fresh captures and preserve required coverage after corrections using the shared correction gate. No preverified Pin preset or runtime acceptance is implied by the Filter package.

## Interactions and dashboards

Read the complete bundled general article with:

```text
python <skill>/scripts/lookup-documentation.py --visual general --page general/drill-down-visuals-pin-vs-drill-down-visuals-filter-versions/
```

The bundled documentation distinguishes Filter cross-filtering from Pin behavior: Pin cross-filters other ZoomCharts visuals and cross-highlights native/other visuals supporting highlighting. Do not impose Filter-only expectations on Pin, infer actual host behavior from family membership, or count highlighting as filtering. Verify the requested target/context and actual package capabilities separately. Dashboard tile behavior requires its own authorized Service verification; report rendering is not a dashboard pinning test.


## AppSource source selection for Pins

A user request for a Pin variant selects the product behavior; it is not permission to use a local package. Acquire the official requested Pin visual from Microsoft AppSource using the latest release offered to the host under the [AppSource acquisition policy](authoring.md#appsource-acquisition-and-local-package-exceptions). Inspect its exact metadata and retain all Pin identity/interaction checks above. Local-package inspection examples do not authorize local runtime import; that exception needs the user's explicit instruction. If the requested AppSource Pin listing or matching contract is unavailable, identify the dependency rather than substituting a local Pin or a Filter visual.
