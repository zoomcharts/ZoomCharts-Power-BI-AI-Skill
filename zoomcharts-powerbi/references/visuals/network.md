# Network — Filter

Read [shared authoring](../shared/authoring.md) and [current defaults](../shared/preferred-defaults.md). Use this product's [standard preset](../../assets/presets/network-standard.json) through the [preset application rules](../shared/presets.md).

Apply [shared feature checks](../shared/feature-review.md) to supported optional features, using this product's own roles and controls.

For data-shape preparation and independent reconciliation, read [data preparation](../shared/data-preparation.md). For feature discovery, use [preview cards](../shared/feature-cards.md); illustrations do not establish runtime acceptance.

## Data and hierarchy

Required **display fields**: Nodes; Measure.

Use categorical node data and one numeric Measure. Inspect actual node-role cardinality/mapping before constructing the relationship path.

## Formatting

Follow [formatting and lookup](../shared/authoring.md#formatting-and-lookup) with visual slug `network` and this product's [schema](../capabilities/network.json).

## Package-verified binding contract

Read [full capabilities](../capabilities/network.json) for this product's GUID, package version/hash, exact mappings, descriptions and property types. See [metadata and registration](../shared/authoring.md#metadata-and-registration) for source and package-handling rules.

Nodes is Grouping role `Nodes` (up to nine fields); numeric Measure is `Size` (maximum one). This package uses **categorical**, not matrix, mappings. It selects Nodes plus the optional grouping fields as categories and binds them in values as well. Do not replace this contract with Graph's source/target roles. `linkLabelNumericField` is GroupingOrMeasure; most image/color/text fields are Grouping.

| Display field | Internal role | Kind | Package condition range |
|---|---|---|---|
| Nodes | `Nodes` | Grouping | 0–9 |
| Measure | `Size` | Measure | 0–1 |
| Image Field | `imageField` | Grouping | 0–1 |
| Node Color Field | `nodeColorField` | Grouping | 0–1 |
| Link Color Field | `linkColorField` | Grouping | 0–1 |
| Link Label Field (numeric) | `linkLabelNumericField` | GroupingOrMeasure | 0–1 |
| Link Label Field (textual) | `linkLabelField` | Grouping | 0–1 |

Required initial bindings: `Nodes` AND `Size`.

[Minimal binding template](../../assets/examples/network/binding-template.json) uses illustrative model names; apply the [shared binding contract](../shared/authoring.md#bind-and-format) to the actual model.

## Feature discovery

Network uses eleven approved examples: five layouts (Dynamic, Big Data Dynamic, Hierarchy, Radial and Static), category-level colors, category-level shapes, distinct category images, compact text-only nodes, link labels and value-based node sizing. Match the Graph gallery styling while retaining Network's categorical Nodes/Measure contract. Text nodes use pill-shaped rounded backgrounds with centered names and no images. Numeric/text link labels use subtle rounded backgrounds. Image nodes use distinct organization/team/person images; shape examples use Circle, Rectangle and Droplet with a matching legend. Do not offer the removed category-path exploration, directed-path or Packed Circle cards. Do not import Graph focus/full-network scope, rich Cards, auras or arbitrary parallel-edge examples into Network. The bundled capability enum alone does not establish a usable gallery option. Layout examples and labels remain illustrative, not runtime proof.

## Acceptance

Check categorical input paths, repeated node names, node size aggregation, reset and enabled report targets. Do not infer click-to-expand category-path exploration from the Nodes input contract. Do not reuse Graph source/target bindings.

Apply the [shared acceptance and correction gate](../shared/authoring.md#design-and-formatting-correction-gate) to the configuration and checks in this guide.
