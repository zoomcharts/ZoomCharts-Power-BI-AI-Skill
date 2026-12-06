"""Portable saved-setting and evidence checks; never a pixel/readability verdict."""
import copy
import hashlib
import json
from pathlib import Path
from preset_styling import setting
from default_policy import facts as default_facts, eligible, resolve as resolve_default, validate_exception

ROLES = ('titles', 'categories', 'axes', 'values', 'legends', 'toolbar')


def typography_requirement(page, rows, acceptance, delivery, outcomes, emit):
    # Ignore package bookkeeping, including automatic licensing timestamps.
    # Bindings, panel geometry, native text and all formatting remain covered.
    state = []
    for row in sorted(rows, key=lambda v: v['name']):
        body = copy.deepcopy(row.get('visual', {}))
        body.get('objects', {}).pop('license', None)
        state.append({'name': row['name'], 'position': row.get('position'), 'visual': body})
    payload = {'width': page['width'], 'height': page['height'], 'visuals': state}
    digest = hashlib.sha256(json.dumps(payload, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
    page_id = page.get('displayName', page['name'])
    outcome_id = f'{page_id}/typography'
    requirement = {'id': outcome_id,
                   'outcome': 'Compare equivalent text roles across the saved whole page at intended viewing size; unreadable text or unjustified prominence fails.',
                   'saved_fingerprint': digest, 'roles': list(ROLES)}
    existing = next((o for o in outcomes if o['id'] == outcome_id), None)
    if existing is None:
        outcomes.append(requirement)
    else:
        existing.update(requirement)
    if not delivery:
        return
    check = next((c for c in (acceptance or {}).get('checks', []) if c.get('id') == outcome_id), None)
    if not check:
        emit('error', 'MISSING_TYPOGRAPHY_REVIEW', f'{outcome_id}: record a separate whole-page typography review; composition or loaded charts alone is insufficient.')
    elif check.get('status') == 'passed':
        if not isinstance(check.get('viewport'), str) or not check['viewport'].strip() or not set(ROLES).issubset(check.get('roles_reviewed', [])):
            emit('error', 'INCOMPLETE_TYPOGRAPHY_REVIEW', f'{outcome_id}: record intended viewport and all six roles, noting absent roles in evidence.')
        if check.get('reviewed_fingerprint') != digest:
            emit('error', 'STALE_TYPOGRAPHY_REVIEW', f'{outcome_id}: settings/geometry/bindings changed or fingerprint missing; capture and review the current saved page again.')
    elif check.get('status') == 'unverified' and not check.get('note'):
        emit('error', 'UNSCOPED_TYPOGRAPHY_REVIEW', f'{outcome_id}: explain the unavailable review and affected scope.')


def check_series_treatment(body, visual_id, mapped, emit):
    # Derive exact supported Filter identities and roles from shipped presets.
    root = Path(__file__).resolve().parent.parent
    kind = body.get('visualType', '').removesuffix('_OrgStore')
    preset = None
    for slug in ('timeline', 'timeseries', 'line'):
        candidate = json.loads((root / 'assets' / 'presets' / f'{slug}-standard.json').read_text(encoding='utf-8-sig'))
        if candidate['visualType'] == kind:
            preset = candidate
            break
    if preset is None:
        return
    state = body.get('query', {}).get('queryState', {})
    policy = preset['legendPolicy']
    series = [r for r in policy['comparableSeriesRoles'] if state.get(r, {}).get('projections')]
    categorical = any(state.get(r, {}).get('projections') for r in policy['autoShowRoles'])
    comparison = bool(state.get('referenceValue', {}).get('projections'))
    stacked = any(setting(body.get('objects', {}), 'seriesDefault', f'stack{r.removeprefix("Values")}') for r in series)
    context = default_facts(preset['name'].removesuffix('-standard'), len(series), categorical, comparison, bool(stacked))
    for panel in mapped:
        record = (panel.get('configuration_review') or {}).get('default_resolution')
        if record is not None and (not isinstance(record, dict) or record.get('facts') != context):
            emit('error', 'SERIES_DEFAULT_CONTEXT_MISMATCH', f'{visual_id}: saved product/series/split/comparison/stack context differs from the planning default resolution; reassess and redraw when material.')
    if not eligible(context):
        return  # Multiple measures or category splits need their chosen semantics.
    slot = series[0].removeprefix('Values')
    objects = body.get('objects', {})
    direct = setting(objects, f'series{slot}', 'type')
    normalized = setting(objects, 'seriesDefault', f'type{slot}')
    customized = setting(objects, 'seriesDefault', f'customize{slot}') is True
    inherited = setting(objects, 'seriesDefault', f'useDefaults{slot}') is True
    active_slot = normalized if customized and not inherited else None
    if direct is not None and active_slot is not None and direct != active_slot:
        emit('error', 'SERIES_TYPE_CONFLICT', f'{visual_id}: direct and active normalized series types disagree; reconcile inheritance and inspect save/reopen rendering.')
    effective = active_slot or direct or setting(objects, 'seriesDefault', 'type')
    exceptions = [(p.get('configuration_review') or {}).get('series_treatment_decision') for p in mapped]
    decision = None
    for candidate in exceptions:
        if candidate is None:continue
        try:
            validate_exception(candidate, effective)
            decision = candidate
        except ValueError as exc:
            emit('error', 'INVALID_SERIES_EXCEPTION', f'{visual_id}: {exc}')
    if effective not in ('area', None) and decision is None:
        emit('error', 'SINGLE_SERIES_AREA_DEFAULT', f'{visual_id}: single unsplit series uses {effective} without independent exception provenance; an authored setting/plan or ordinary approval cannot override the area default.')
    elif effective is None:
        emit('warning', 'SERIES_TYPE_UNRESOLVED', f'{visual_id}: inherited type cannot establish the single-series treatment; resolve the matching preset and inspect saved shading.')
    for panel in mapped:
        review = panel.get('configuration_review') or {}
        expected = resolve_default(context, decision)
        if review.get('default_resolution') != expected or effective != expected['resolved_treatment']:
            emit('error', 'SAVED_DEFAULT_RESOLUTION_MISMATCH', f'{visual_id}: saved effective treatment or planning default record differs from the shared default/exception result; reconcile settings and re-review the render.')
    if effective == 'area':
        opacity = setting(objects, f'series{slot}', 'fillColorOpacity')
        if opacity is None:
            opacity = setting(objects, 'seriesDefault', f'fillColorOpacity{slot}') if active_slot else None
        if opacity is None:
            opacity = setting(objects, 'seriesDefault', 'fillColorOpacity')
        if opacity == 0:
            emit('error', 'AREA_FILL_INVISIBLE', f'{visual_id}: explicit area fill opacity is zero; configure visible supported shading and inspect the saved result.')
    if mapped:
        for panel in mapped:
            review = panel.get('configuration_review') or {}
            checks = review.get('runtime_checks', [])
            if not any(c.get('visual_id') == visual_id and c.get('settings') for c in checks):
                emit('warning', 'SERIES_TREATMENT_REVIEW', f"{panel.get('id', visual_id)}: add exact-product saved type/inheritance/fill checks plus a rendered series-treatment outcome; static type alone cannot prove visible shading.")
