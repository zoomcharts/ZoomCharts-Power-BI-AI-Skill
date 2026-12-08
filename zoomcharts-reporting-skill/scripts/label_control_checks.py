"""Portable label/control review requirements, not automatic pixel acceptance."""
import json
from pathlib import Path
from preset_styling import setting


def label_requirements(page_name, rows, emit):
    """Use shipped product identities; do not infer columns from a chart title."""
    root = Path(__file__).resolve().parent.parent
    presets = {}
    for slug in ('combo', 'combo-bar', 'timeline', 'timeseries', 'line'):
        preset = json.loads((root / 'assets' / 'presets' / f'{slug}-standard.json').read_text(encoding='utf-8-sig'))
        presets[preset['visualType']] = preset
    requirements = []
    for row in rows:
        body = row.get('visual', {})
        preset = presets.get(body.get('visualType', '').removesuffix('_OrgStore'))
        if not preset:
            continue
        objects = body.get('objects', {})
        state = body.get('query', {}).get('queryState', {})
        slots = [role.removeprefix('Values') for role in preset['legendPolicy']['comparableSeriesRoles']
                 if state.get(role, {}).get('projections')]
        columns = []
        for n in slots:
            direct = setting(objects, f'series{n}', 'type')
            normalized = setting(objects, 'seriesDefault', f'type{n}')
            active = (setting(objects, 'seriesDefault', f'customize{n}') is True and
                      setting(objects, 'seriesDefault', f'useDefaults{n}') is not True)
            effective = (normalized if active and normalized is not None else direct) or setting(objects, 'seriesDefault', 'type')
            # Missing inherited type is deliberately reviewed, not guessed as a line.
            if effective in (None, 'columns'):
                columns.append(n)
            for group in ('seriesValueLabelsDefault', 'seriesTotalValueLabelsDefault'):
                slot = setting(objects, group, f'valueLabelPosition{n}')
                direct_label = setting(objects, group.replace('Default', n), 'valueLabelPosition')
                if slot is not None and direct_label is not None and slot != direct_label:
                    emit('warning', 'LABEL_PLACEMENT_CONFLICT',
                         f"{row['name']}: {group} direct and normalized slot {n} placements differ; resolve effective inheritance in the saved host.")
        if columns:
            requirements.append((f"{page_name}/{row['name']}/label-clearance",
                                 ['outside_value_clearance', 'stack_total_clearance', 'segment_insets',
                                  'smallest_marks', 'contrast', 'plot_headroom', 'value_access'],
                                 'Inspect the saved column/bar labels at intended scale: ordinary values and additive totals fully outside the terminal edge; optional segment labels fully inside with comfortable clearance. Review smallest marks, headroom and contrast. Record absent roles and scoped alternatives; settings alone cannot prove fit.'))
    return requirements


def slicer_requirements(page_name, rows, emit):
    slicers = [r for r in rows if r.get('visual', {}).get('visualType') == 'slicer']
    if len(slicers) < 2:
        return []
    for group, role in (('header', 'headers'), ('items', 'selection values')):
        values = [setting(r['visual'].get('objects', {}), group, 'textSize') for r in slicers]
        explicit = {v for v in values if isinstance(v, (int, float)) and not isinstance(v, bool)}
        if len(explicit) > 1:
            emit('warning', 'SLICER_FONT_SETTINGS_DIFFER',
                 f'{page_name}: explicit slicer {role} sizes differ; compare apparent typography and any scoped hierarchy. Matching settings would not establish a rendered pass.')
    return [(f'{page_name}/slicer-typography',
             ['headers', 'selection_values', 'date_inputs', 'weight_family', 'effective_scaling', 'clipping'],
             'Compare equivalent text roles across saved slicers, including range/date inputs and dropdown selections. Match apparent sizes and weights by role; record absent roles and deliberate hierarchy exceptions. Do not equate header size with value size or infer appearance from numeric properties.')]
