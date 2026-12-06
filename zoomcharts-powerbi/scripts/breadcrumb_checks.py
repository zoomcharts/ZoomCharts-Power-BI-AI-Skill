"""Report-wide breadcrumb consistency; saved settings do not prove plot usability.

Python 3.10+, standard library and skill-relative capability snapshots only.
Unknown products and inherited/expression-driven settings require host inspection.
"""
import copy
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASPECTS = ['consistency', 'plot_space', 'label_visibility', 'navigation', 'state_scope']


def text(value):
    return isinstance(value, str) and bool(value.strip())


def plan_checks(plan):
    """Validate optional review metadata, never treat it as a rendering switch."""
    findings = []
    policy = (plan or {}).get('breadcrumb_policy')
    if policy is None:
        return findings
    def error(code, message):
        findings.append(dict(level='error', code=code, message=message))
    if not isinstance(policy, dict) or policy.get('mode') not in ('on', 'off'):
        error('BREADCRUMB_POLICY', 'breadcrumb_policy needs mode on/off for the complete report.')
        return findings
    if not text(policy.get('space_assessment')):
        error('BREADCRUMB_SPACE_PLAN', 'Record usable plot space and label/navigation needs before layout; no universal pixel minimum applies.')
    if 'space_limited' in policy and type(policy['space_limited']) is not bool:
        error('BREADCRUMB_SPACE_PLAN', 'space_limited must be a boolean, when supplied.')
    if policy.get('space_limited') is True and policy['mode'] == 'on':
        error('BREADCRUMB_LIMITED_SPACE', 'Space is limited: disable breadcrumbs throughout and preserve supported native navigation cues.')
    exception = policy.get('exception')
    if exception is not None and not (
            isinstance(exception, dict) and text(exception.get('user_instruction'))
            and isinstance(exception.get('visual_ids'), list) and exception['visual_ids']
            and all(text(v) for v in exception['visual_ids'])):
        error('BREADCRUMB_EXCEPTION', 'A mixed-setting exception needs the actual explicit user_instruction and affected saved visual_ids. Generic design approval is insufficient.')
    return findings


def support_catalog():
    result = {}
    for path in (ROOT / 'references/capabilities').glob('*.json'):
        meta = json.loads(path.read_text(encoding='utf-8-sig'))
        if meta.get('visualGuid'):
            result[meta['visualGuid']] = 'show' in meta.get('objects', {}).get('breadcrumb', {})
    return result


def setting(body):
    """Only a single unselected literal boolean is established by file inspection."""
    entries = body.get('objects', {}).get('breadcrumb', [])
    values = [e['properties']['show'] for e in entries if 'show' in e.get('properties', {})]
    if len(values) != 1 or any(e.get('selector') for e in entries):
        return None
    raw = values[0].get('expr', {}).get('Literal', {}).get('Value')
    return {'true': True, 'false': False}.get(raw) if isinstance(raw, str) else None


def saved_checks(pages, plan, acceptance, delivery, outcomes, emit):
    """Inspect every report page, including unmapped visuals, and require fresh review."""
    catalog = support_catalog()
    members, payload = [], []
    for page, rows in pages:
        clean = copy.deepcopy(rows)
        for row in clean:
            objects = row.get('visual', {}).get('objects', {})
            objects.pop('license', None)
            objects.pop('trialLicense', None)
        payload.append(dict(page=page, visuals=sorted(clean, key=lambda x: x['name'])))
        for row in rows:
            body = row.get('visual', {})
            typ = body.get('visualType', '')
            guid = next((g for g in catalog if typ == g or typ.startswith(g + '_')), None)
            if guid is not None and not catalog[guid]:
                continue
            if guid is None:
                if typ.startswith('ZoomCharts'):
                    emit('warning', 'BREADCRUMB_SUPPORT_UNVERIFIED',
                         f"{row['name']}: inspect this exact product/version (including Pin); bundled Filter metadata does not establish support.")
                continue
            members.append(dict(page=page.get('displayName', page['name']),
                                visual_id=row['name'], enabled=setting(body)))
    if not members:
        return
    policy = (plan or {}).get('breadcrumb_policy') or {}
    if not isinstance(policy, dict):
        policy = {}
    invalid_policy = plan_checks({'breadcrumb_policy': policy}) if policy else []
    exception = policy.get('exception') or {}
    exempt = set(exception['visual_ids']) if not invalid_policy and isinstance(exception, dict) and exception.get('visual_ids') else set()
    ids = {m['visual_id'] for m in members}
    if exempt - ids:
        emit('error', 'BREADCRUMB_EXCEPTION_SCOPE', f'Exception IDs are not supported saved visuals: {sorted(exempt - ids)}.')
    known = [m for m in members if m['enabled'] is not None]
    if any(m['enabled'] is None for m in members):
        emit('warning', 'BREADCRUMB_STATE_UNVERIFIED',
             'Missing, selected or expression-driven breadcrumb settings are unknown, not off. Inspect effective host settings and record the evidence.')
    ordinary = [m for m in known if m['visual_id'] not in exempt]
    if len({m['enabled'] for m in ordinary}) > 1:
        emit('error', 'BREADCRUMB_INCONSISTENT',
             'Supported charts have mixed breadcrumb settings across the report. Enable all or disable all; only an explicit scoped user exception permits a mixture.')
    if policy.get('mode') in ('on', 'off'):
        expected = policy['mode'] == 'on'
        mismatch = [m['visual_id'] for m in ordinary if m['enabled'] != expected]
        if mismatch:
            emit('error', 'BREADCRUMB_POLICY_MISMATCH', f'Saved breadcrumb settings differ from report-wide {policy["mode"]}: {mismatch}.')
    payload.sort(key=lambda x: x['page']['name'])
    digest = hashlib.sha256(json.dumps(dict(pages=payload, policy=policy), sort_keys=True,
                                      separators=(',', ':')).encode()).hexdigest()
    oid = 'report/breadcrumb-review'
    outcomes.append(dict(id=oid, outcome='Review all supporting charts for consistent breadcrumbs, usable plot/label space and native navigation at normal page size; cover opening and representative drill states or retain unverified scope.',
                         saved_fingerprint=digest, aspects=ASPECTS, supported_visuals=members))
    if not delivery:
        return
    check = next((c for c in (acceptance or {}).get('checks', []) if c.get('id') == oid), None)
    if check is None:
        emit('error', 'BREADCRUMB_REVIEW_MISSING', f'{oid}: record a saved-render review or a scoped unverified limitation.')
    elif check.get('status') == 'passed':
        if check.get('reviewed_fingerprint') != digest:
            emit('error', 'BREADCRUMB_REVIEW_STALE', 'Breadcrumb review predates the current settings, geometry, bindings, pages or policy. Reinspect the saved report.')
        if not (text(check.get('viewport')) and text(check.get('state_scope'))
                and text(check.get('evidence')) and set(ASPECTS).issubset(check.get('aspects_reviewed', []))):
            emit('error', 'BREADCRUMB_REVIEW_INCOMPLETE', 'A pass needs viewport, state_scope, evidence and all listed aspects_reviewed. Declarations do not prove visible usability.')
        if any(m['enabled'] is None for m in members) and not text(check.get('effective_state_evidence')):
            emit('error', 'BREADCRUMB_EFFECTIVE_STATE', 'Unknown saved settings need effective_state_evidence from the actual host, not an assumed off default.')
