# Static hierarchy and cross-visual color coverage

This optional Donut helper compares stable hierarchy identities and matching native-chart mappings with independently derived expectations. Shared color-identity requirements apply to all products through their own controls; this helper does not validate every product's selectors. Use the [shared independent color inventory](../../shared/feature-review.md#static-and-dynamic-color-coverage). The AI can generate this focused machine input from actual model members when automated coverage checking is useful; it is not a detailed acceptance form for the user to maintain.

Run `validate-filter-visuals.py <report.Report> --color-inventory <inventory.json>`, optionally adding `--preset standard` for appearance checks. No review form is required. Each `visuals` key identifies the saved Donut whose expected inventory is being checked:

```json
{
  "visuals": {
    "PAGE_ID/DONUT_ID": {
      "source": "Model query/artifact and time establishing all members",
      "levels": [
        {
          "fields": [
            {
              "entity": "Products",
              "property": "Category"
            }
          ],
          "members": [
            {
              "values": [
                "Hardware"
              ],
              "color": "#C29DAD"
            },
            {
              "values": [
                "Services"
              ],
              "color": "#5C5E74"
            }
          ]
        },
        {
          "fields": [
            {
              "entity": "Products",
              "property": "Category"
            },
            {
              "entity": "Products",
              "property": "Subcategory"
            }
          ],
          "members": [
            {
              "values": [
                "Hardware",
                "Components"
              ],
              "color": "#A08090"
            },
            {
              "values": [
                "Hardware",
                "Devices"
              ],
              "color": "#806070"
            }
          ]
        }
      ],
      "targets": [
        {
          "visual": "PAGE_ID/REGION_CHART_ID",
          "levels": [
            1
          ],
          "group": "dataPoint"
        },
        {
          "visual": "PAGE_ID/PRODUCT_RANKING_ID",
          "levels": [
            1,
            2
          ],
          "group": "dataPoint"
        }
      ]
    }
  }
}
```

Replace all illustrative values with every actual level/member and relevant native chart ID. One-based levels correspond to Category order and colors1, colors2, etc. Each level's last field must identify its bound Category projection; preceding fields may qualify parents. Unqualified child fields are appropriate only for globally unique names. values aligns with fields and uses JSON primitives, preserving blank versus zero. source records provenance, not query completeness. Expected colors are six-digit hex for this checker.

Target levels specify mappings that should exist, not merely its root grouping. Rankings may need all hierarchy mappings when filters expose children. Exclude unrelated monochrome charts deliberately and record why; undeclared intent cannot be discovered by the checker. One-base-color designs should record their supported mechanism instead of claiming an empty static inventory passes.

Checks cover level/binding correspondence, duplicate member identities, sibling color distinction within parent, each expected Donut selector/fill and matching native target entries. Supported selector reading: selector.data[].scopeId with equality ComparisonKind=0 over Column/Literal, optionally combined through And. Supported fill: literal fill.solid.color. Host scope semantics require separate validation. Unsupported selectors, aliases/theme colors and expressions remain unchecked warnings, not unsupported-feature claims.

Unmatched inventory targets and malformed inventories remain visible diagnostics.

These checks cannot prove expected inventory completeness, schema support, dynamic-field precedence or runtime child colors. Distinct static mappings do not prove dynamic fallback restores them. Keep runtime checks untested when deferred, and known failures visible until corrected/rechecked.
