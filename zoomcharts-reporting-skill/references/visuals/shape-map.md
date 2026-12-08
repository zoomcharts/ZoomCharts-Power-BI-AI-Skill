# Shape Map — Filter

Read [shared authoring](../shared/authoring.md) and [current defaults](../shared/preferred-defaults.md). Use this product's [standard preset](../../assets/presets/shape-map-standard.json) through the [preset application rules](../shared/presets.md).

Apply [shared feature checks](../shared/feature-review.md) to supported optional features, using this product's own roles and controls.

For data-shape preparation and independent reconciliation, read [data preparation](../shared/data-preparation.md). For feature discovery, use [preview cards](../shared/feature-cards.md); illustrations do not establish runtime acceptance.

## Data and hierarchy

Required initial display fields: Latitude; Longitude.

Bind the latitude and longitude columns through the exact Grouping roles below. This is a coordinate/node map with shape layers, not a native region-key field-well contract.

## Formatting

Follow [formatting and lookup](../shared/authoring.md#formatting-and-lookup) with visual slug `shape-map` and this product's [schema](../capabilities/shape-map.json).

## Geographic layers

Use the verified coordinate/node contract below; do not fabricate a native region-key field well. Configure shape layers through their declared properties, inspect actual geometry responses and verify node/shape assignment, aggregation and tooltip grain independently. Keep no-data fills neutral with visible boundaries and preserve surrounding context unless an isolated region view is requested.

The standard preset provides geographic controls, ordinary-node outlines and outside numerical placement. Image nodes require product-supported no-fill/no-outline overrides; preserve numerical information and deliberate missing-image fallback. Never copy Map or Donut dark-mode/toolbar keys without checking this product's schema.

Apply the shared [icon-surface and gradient guidance](../shared/preferred-defaults.md) and Map's [reach visibility review](map.md#reach-framing-and-provider-readiness) when this product's geographic reach is used. Resolve required versus optional overlapping labels as described in the Map guide, through Shape Map's own supported controls. Review opening density, usable identity detail, smallest/largest factual radii, marker occlusion and local-scale visibility; do not copy product-specific properties or inflate distances. Record the separate [saved surface outcomes](../shared/design-safeguards.md#icon-gradient-and-map-surface-outcomes).

## Package-verified binding contract

The supplied `image` role specifically describes **Base64** image content. Map's corresponding role describes URL images; do not copy that source format into Shape Map.

Read [full capabilities](../capabilities/shape-map.json) for this product's GUID, package version/hash, exact mappings, descriptions and property types. See [metadata and registration](../shared/authoring.md#metadata-and-registration) for source and package-handling rules.

The Shape Map package declares `latitude` and `longitude` as **Grouping** roles, each maximum one column. Its matrix rows bind `longitude`; its matrix values selection includes `latitude` and the remaining roles; matrix columns reference the empty string, which is not a role to populate. Latitude's presence in matrix values does not change its Grouping kind: use the coordinate column, not a fabricated numeric measure role. The initial authoring recipe requires both coordinate fields even though the package conditions permit zero to allow an unpopulated visual.

There is no Location, Region, Shape Key or Category hierarchy role in this package. `category` is an optional single Grouping field; `shape` is an optional Measure-kind marker-shape field, not a region identifier. Shape layers are configured through object properties. `tooltipFields` and `shapeTooltipFields` are separate Measure-kind roles with no declared maximum. A text-valued auxiliary Measure role is not automatically a numeric requirement.

`value` and `referenceValue` are optional Measure-kind roles. `name` is an optional Grouping role; `label` is Measure-kind. `radius` is the optional Radius/Size (in pixels) role; `nodeReachRadius` is separate. The metadata contains no external-region-file binding role. Retain the documented Map versus Shape Map resource distinction; runtime node/region assignment, layer behavior and aggregation still need a working report check.

| Display field | Internal role | Kind | Package condition range |
|---|---|---|---|
| Latitude | `latitude` | Grouping | 0–1 |
| Longitude | `longitude` | Grouping | 0–1 |
| Name | `name` | Grouping | 0–1 |
| Value | `value` | Measure | 0–1 |
| Reference Value | `referenceValue` | Measure | 0–1 |
| Radius/Size (in pixels) | `radius` | Measure | 0–1 |
| Node Reach Radius | `nodeReachRadius` | Measure | 0–1 |
| Color | `color` | Measure | 0–1 |
| Image | `image` | Measure | 0–1 |
| Shape | `shape` | Measure | 0–1 |
| Category | `category` | Grouping | 0–1 |
| Aura | `aura` | Measure | 0–1 |
| Label | `label` | Measure | 0–1 |
| Node Tooltips | `tooltipFields` | Measure | 0–no declared max |
| Shape Tooltips | `shapeTooltipFields` | Measure | 0–no declared max |

Required initial bindings: `latitude` AND `longitude`.

[Minimal binding template](../../assets/examples/shape-map/binding-template.json) uses illustrative model names; apply the [shared binding contract](../shared/authoring.md#bind-and-format) to the actual model.

## Acceptance

Verify node-to-region assignment, shape-layer boundaries, geographic coverage, node versus shape tooltip aggregation, selection and reset after the actual data contract is established. Do not assume a native Power BI Shape Map key-binding contract.

Apply the [shared acceptance and correction gate](../shared/authoring.md#design-and-formatting-correction-gate) to the configuration and checks in this guide.

## Approved discovery cards

Shape Map has nine cards: geographic auras plus these eight established Map-style cards: category pies within clusters, geographic reach, built-in geographic regions, nearby-node clustering, regional conditional formatting, category colors, category Base64 icons and lasso selection. Use the same Western Europe silhouettes, framing and grayscale presentation as Map. Shape Map supports built-in World, Great Britain, USA and Australia shapes; its package excludes external GeoJSON/KML/image layers, so do not transfer the custom France-region card. Image inputs use Base64 rather than Map image URLs. Preserve latitude/longitude grouping roles, spatial assignment, node-versus-shape aggregation and no-data fills. Do not invent a region-key field well. The 500 km reach example is distance, not travel time. Category composition is pie-on-node, not an unverified Donut hole. Lasso illustrates drawing an area around locations; actual controls and selected/report-filtered results require runtime acceptance.
