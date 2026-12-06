"""Discover layout review surfaces and check evidence, never screenshot pixels."""
import json
from pathlib import Path


def plot_requirements(page_name, rows):
    root = Path(__file__).resolve().parent.parent
    products = {
        json.loads((root / 'assets' / 'presets' / f'{slug}-standard.json').read_text(encoding='utf-8-sig'))['visualType']
        for slug in ('combo', 'combo-bar', 'timeline', 'timeseries', 'line', 'scatter', 'bubble', 'waterfall')
    }
    # Native Cartesian types are discovery hints, not formatting contracts.
    products.update(('barChart', 'columnChart', 'clusteredBarChart', 'clusteredColumnChart',
                     'hundredPercentStackedBarChart', 'hundredPercentStackedColumnChart',
                     'lineChart', 'areaChart', 'stackedAreaChart', 'scatterChart', 'waterfallChart'))
    return [(f"{page_name}/{r['name']}/plot-space",
             ['plot_bounds', 'axis_label_band', 'legend_band', 'unused_space', 'readability'],
             'Inspect the rendered plot within its panel, especially the space from axis labels to legend/footer. '
             'Reclaim avoidable reservations without clipping labels or crowding controls; record any justified whitespace. '
             'Visual-container occupancy and configured axis sizes cannot establish a pass.')
            for r in rows if r.get('visual', {}).get('visualType', '').removesuffix('_OrgStore') in products]


def annotation_evidence(check, rows, outcome_id, emit):
    """Inventory every saved native textbox; content/placement still need inspection."""
    entries = check.get('annotations')
    if not isinstance(entries, list):
        emit('error', 'ANNOTATION_INVENTORY_MISSING', f'{outcome_id}: supply annotations, including an empty list when no textboxes or extra notes exist.')
        return
    textboxes = {r['name'] for r in rows if r.get('visual', {}).get('visualType') == 'textbox'}
    visual_ids = {r['name'] for r in rows}
    seen = set()
    for entry in entries:
        if not isinstance(entry, dict):
            emit('error', 'ANNOTATION_ENTRY', f'{outcome_id}: each annotation must be an object.'); continue
        vid = entry.get('visual_id')
        if not isinstance(vid, str) or vid not in visual_ids or vid in seen:
            emit('error', 'ANNOTATION_IDENTITY', f'{outcome_id}: inventory unique existing visual IDs.'); continue
        seen.add(vid)
        if (entry.get('role') not in ('title', 'identifier', 'label', 'legend', 'commentary') or
                entry.get('placement') not in ('point_of_use', 'footer', 'info_control') or
                not isinstance(entry.get('purpose'), str) or not entry['purpose'].strip()):
            emit('error', 'ANNOTATION_CLASSIFICATION', f'{vid}: record role, placement and a specific purpose.')
        if entry.get('role') == 'commentary' and entry.get('placement') == 'point_of_use':
            related = entry.get('related_visual_ids')
            if (entry.get('exception_basis') not in ('user_requested', 'interpretation_need') or
                    not isinstance(entry.get('exception_reason'), str) or not entry['exception_reason'].strip() or
                    not isinstance(related, list) or not related or
                    any(not isinstance(i, str) or i not in visual_ids for i in related)):
                emit('error', 'DETACHED_COMMENTARY', f'{vid}: use an accessible info control/footer, or document the scoped user/interpretation exception and related visuals. A classification does not prove placement.')
    missing = textboxes - seen
    if missing:
        emit('error', 'UNREVIEWED_TEXTBOX', f'{outcome_id}: inventory saved textboxes {sorted(missing)}; inspect semantic roles rather than guessing from text or coordinates.')
