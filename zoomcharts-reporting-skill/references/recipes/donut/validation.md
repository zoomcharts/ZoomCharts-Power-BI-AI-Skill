# Donut configuration validation

Use [shared authoring](../../shared/authoring.md) for report/model lifecycle, review and general validation. The mixed validator provides the optional saved-configuration checks below; these do not require a review form.

```text
python <skill>/scripts/validate-filter-visuals.py <report.Report> --preset standard
```

This checks standard appearance, label-size configuration, toolbar controls, category/Others settings and sorting consistency. Binding cardinalities, numeric Values expressions, inactive child projections, declared property types/enums and requested-feature configuration remain checked. An intentional preset adjustment remains visible for review against the task; it does not require a detailed acceptance record.

`--allow-kpi-targets` scopes the checker's three Donut KPI/reference roles and maximum cardinalities and warns when numeric bold is missing. `--allow-features` scopes requested image/tooltip/color and other supported feature checks; consult installed help. These flags select checks and do not authorize adding features. For independently derived member/color expectations use the [optional color inventory](color-coverage.md) with `--color-inventory <inventory.json>`; no acceptance record is needed.

The validator inspects saved configuration, not rendered acceptance. Review actual label fit, apparent typography, hierarchy/child coverage, color identities and authorized drill/filter/navigation behavior under the shared review gate. A clean static result cannot establish rendering, design, DAX correctness, query row retention, runtime KPI context or live filtering. Preserve warnings, untested behavior and observed failures until corrected and rechecked.
