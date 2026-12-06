"""Portable mark-surface review gates; discovery and records do not inspect pixels."""
import json
from functools import lru_cache
from pathlib import Path
from preset_styling import setting


def text(value):
    return isinstance(value, str) and bool(value.strip())


@lru_cache(maxsize=1)
def products():
    root = Path(__file__).resolve().parents[1]
    catalog = json.loads((root / 'references/catalog/filter-visuals.json').read_text(encoding='utf-8-sig'))
    return {item['verifiedGuid']: json.loads((root / item['capabilitiesFile']).read_text(encoding='utf-8-sig'))
            for item in catalog['visuals']}


def supports_derived(objects, group, prop):
    declared = objects.get(group, {}).get(prop, {}).get('type', {}).get('enumeration', [])
    return isinstance(declared, list) and any(isinstance(v, dict) and v.get('value') == 'derived' for v in declared)


def surface_requirements(page_name, rows, plan, emit):
    requirements = []
    declared = set()
    for surface in (plan or {}).get('icon_surfaces', []):
        if not isinstance(surface, dict) or surface.get('page') != page_name:
            continue
        ids = surface.get('visual_ids')
        if not isinstance(ids, list) or not ids or not all(isinstance(v, str) for v in ids) or not set(ids).issubset({r['name'] for r in rows}):
            emit('error', 'ICON_SURFACE_MAPPING', f'{page_name}: icon_surfaces needs nonempty existing visual_ids.'); continue
        declared.update(ids)
    for row in rows:
        body = row.get('visual', {})
        kind = body.get('visualType', '').removesuffix('_OrgStore')
        meta = products().get(kind, {})
        objects = body.get('objects', {})
        state = body.get('query', {}).get('queryState', {})
        prefix = f"{page_name}/{row['name']}"
        # Exact shipped Filter capabilities only; do not infer support for Pins or other vendors.
        if supports_derived(meta.get('objects', {}), 'fillSettings', 'gradient'):
            mode = setting(objects, 'fillSettings', 'gradient')
            if mode is not None and mode != 'derived':
                emit('warning', 'GRADIENT_TREATMENT_REVIEW', f'{prefix}: explicit {mode!r} fill differs from derived-gradient default; palette, highlight and conditional color assignments alone are not exceptions. Review scoped user/reference fill treatment.')
            requirements.append((prefix + '/gradient-treatment',
                                 ['base_palette', 'derived_fill', 'direction_profile', 'effective_overrides', 'color_effect_separation', 'color_source_coverage', 'contrast', 'reset_consistency'],
                                 'Inspect actual saved marks: palette/highlight/semantic/conditional results are base colors and gradients are a separate supported effect on each resolved color. Compare ordinary, highlighted and conditionally colored marks when present, recording absent cases and authorized versus untested states. Preserve color rules and semantic distinction. Verify supported gradient profile/direction, effective overrides and reset formatting; exercise interactions only when authorized. Report an evidenced combination limit rather than silently dropping the gradient. Record explicit user/reference fill alternatives separately.'))
        if meta.get('visualId') in ('map', 'shape-map'):
            requirements.append((prefix + '/map-label-density',
                                 ['opening_density', 'required_optional', 'identity_access', 'detail_scale', 'state_scope'],
                                 'Inspect the densest opening region and relevant detail view. Suppress optional overlapping labels by default when they obscure locations; retain required labels or resolve the constraint explicitly. Verify a usable identity/value detail route and scope authorized versus untested states.'))
            reach_bound = bool(state.get('nodeReachRadius', {}).get('projections'))
            reach_layers = [group for group in objects if group.startswith('shapeLayer') and setting(objects, group, 'layerType') == 'nodeReach']
            if reach_bound or reach_layers:
                requirements.append((prefix + '/reach-visibility',
                                     ['distance_integrity', 'smallest_largest', 'icon_occlusion', 'fill_outline_layering', 'extent_frame', 'state_scope'],
                                     'Inspect actual geographic reach around markers at overview and detail scales, including smallest/largest distances. Preserve source distances/units; distinguish occlusion and scale limits from missing data. Review fill, outline, layering, frame and authorized filtered states without prescribing universal sizes or opacities.'))
        image_bound = bool(meta) and any('image' in role.lower() and entry.get('projections') for role, entry in state.items())
        if image_bound or kind == 'image' or row['name'] in declared:
            requirements.append((prefix + '/icon-surface',
                                 ['asset_background', 'container_background', 'shape_consistency', 'contrast_clipping', 'legend_agreement'],
                                 'For symbolic icons inspect both source artwork and rendered container. Prefer transparency or deliberate rounded backgrounds consistent with the design; retain meaningful supplied artwork and scoped reference exceptions. Review matching legend symbols at intended size. For non-icon imagery record its purpose and applicable surface checks.'))
    return requirements


def surface_evidence(check, outcome_id, rows, emit):
    fields = {'/gradient-treatment': 'gradient_observation', '/icon-surface': 'icon_surface_observation',
              '/map-label-density': 'label_density_observation', '/reach-visibility': 'reach_observation'}
    for suffix, field in fields.items():
        if outcome_id.endswith(suffix) and not text(check.get(field)):
            emit('error', 'SURFACE_NOT_OBSERVED', f'{outcome_id}: supply concrete {field}; configuration or a generic pass is insufficient.')
    if outcome_id.endswith(('/map-label-density', '/reach-visibility')) and not text(check.get('state_scope')):
        emit('error', 'MAP_STATE_SCOPE', f'{outcome_id}: distinguish inspected overview/detail and authorized filtered/detail interactions from untested states.')
    if outcome_id.endswith('/gradient-treatment'):
        observations = check.get('color_effect_observations')
        if not isinstance(observations, dict) or not all(text(observations.get(k)) for k in ('ordinary', 'highlighted', 'conditional')):
            emit('error', 'COLOR_EFFECT_COVERAGE_MISSING', f'{outcome_id}: color_effect_observations must describe ordinary, highlighted and conditional marks, or explain each absent case; one generic gradient pass does not cover color overrides.')
        if not text(check.get('color_effect_state_scope')):
            emit('error', 'COLOR_EFFECT_STATE_SCOPE', f'{outcome_id}: record color_effect_state_scope for relevant inspected and authorized versus untested data/filter states; do not infer dynamic behavior from static colors.')
        # A non-derived explicit mode needs the instruction that actually overrides the default.
        row = next(r for r in rows if outcome_id.endswith('/' + r['name'] + '/gradient-treatment'))
        mode = setting(row['visual'].get('objects', {}), 'fillSettings', 'gradient')
        if mode is not None and mode != 'derived':
            exception = check.get('gradient_exception')
            if not isinstance(exception, dict) or exception.get('basis') not in ('user_instruction', 'design_reference') or not all(text(exception.get(k)) for k in ('instruction', 'scope')):
                emit('error', 'GRADIENT_EXCEPTION_MISSING', f'{outcome_id}: explicit alternative needs gradient_exception with basis user_instruction/design_reference, actual fill instruction and affected scope; palette, highlight or conditional color assignment alone does not qualify.')
