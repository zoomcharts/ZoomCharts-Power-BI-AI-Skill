"""Portable canvas and saved-design review gates; declarations are not pixels."""
import copy
import hashlib
import json
from label_control_checks import label_requirements, slicer_requirements
from layout_content_checks import plot_requirements, annotation_evidence
from mark_surface_checks import surface_requirements, surface_evidence


def text(value):
    return isinstance(value, str) and bool(value.strip())


def canvas_checks(plan, width, height, where, emit, page=None):
    authorization = (page or {}).get('canvas_authorization', (plan or {}).get('canvas_authorization'))
    valid = isinstance(authorization, dict) and text(authorization.get('instruction'))
    kind = authorization.get('kind') if isinstance(authorization, dict) else None
    if authorization is not None and (not valid or kind not in ('user_specified_size', 'user_authorized_adjustment')):
        emit('error', 'CANVAS_AUTHORIZATION', f'{where}: quote the actual user size instruction or explicit permission to adjust canvas sizes; design discretion is insufficient.')
        return
    if valid and kind == 'user_specified_size':
        if (width, height) != (authorization.get('width'), authorization.get('height')):
            emit('error', 'CANVAS_SIZE_MISMATCH', f'{where}: dimensions differ from the recorded user-specified width and height.')
    elif valid and kind == 'user_authorized_adjustment':
        if not text(authorization.get('question')):
            emit('error', 'CANVAS_APPROVAL_QUESTION', f'{where}: record the specific page-size question and explicit user reply before changing dimensions.')
        if (width, height) != (authorization.get('width'), authorization.get('height')):
            emit('error', 'CANVAS_SIZE_MISMATCH', f'{where}: dimensions differ from the specifically approved width and height.')
    elif (width, height) != (1920, 1080):
        emit('error', 'CANVAS_SIZE', f'{where}: use 1920 x 1080 unless the user specifically states another size or explicitly permits adjusting canvas sizes.')


def plan_checks(plan):
    findings = []
    def emit(level, code, message):
        findings.append(dict(level=level, code=code, message=message))
    canvas_checks(plan, plan.get('width'), plan.get('height'), 'plan', emit)
    # The shipped wireframe has one common canvas; page overrides cannot be ignored.
    for page in plan.get('pages', []):
        if any(k in page for k in ('width', 'height', 'canvas_authorization')):
            emit('error', 'PAGE_CANVAS_OVERRIDE', 'Use the common plan canvas and authorization; split differently sized proposals rather than silently ignoring page overrides.')
    style = plan.get('reference_style')
    if plan.get('design_reference') and not style:
        emit('error', 'MISSING_REFERENCE_STYLE', 'A supplied design_reference needs a reference_style feature inventory before layout.')
    if style is not None:
        features = style.get('features') if isinstance(style, dict) else None
        if not isinstance(features, list) or not features:
            emit('error', 'REFERENCE_STYLE', 'reference_style needs a nonempty features list.')
        else:
            seen = set()
            for f in features:
                if not isinstance(f, dict):
                    emit('error', 'REFERENCE_FEATURE', 'Each reference feature must be an object.'); continue
                fid = f.get('id')
                if not text(fid) or fid in seen or not all(text(f.get(k)) for k in ('aspect', 'observed', 'implementation')) or f.get('treatment') not in ('preserve', 'adapt', 'omit'):
                    emit('error', 'REFERENCE_FEATURE', 'Features need unique id, aspect, observed, implementation and preserve/adapt/omit treatment.')
                seen.add(str(fid))
                if f.get('treatment') in ('adapt', 'omit') and not text(f.get('reason')):
                    emit('error', 'REFERENCE_DEPARTURE', f'{fid}: explain why adapting or omitting the observed feature benefits this report and respects user requirements.')
            aspects = {f.get('aspect') for f in features if isinstance(f, dict)}
            if not {'navigation', 'palette', 'surfaces', 'typography', 'spacing', 'controls'}.issubset(aspects):
                emit('error', 'REFERENCE_COVERAGE', 'Inventory navigation, palette, surfaces, typography, spacing and controls; record absence rather than inventing reference features.')
        palette = style.get('palette_roles') if isinstance(style, dict) else None
        if not isinstance(palette, list) or not palette or any(not isinstance(p, dict) or not all(text(p.get(k)) for k in ('role', 'treatment', 'application')) for p in palette):
            emit('error', 'PALETTE_ROLES', 'Record palette_roles with role, treatment and application; include structural, accent and semantic roles where applicable.')
    return findings


def fingerprint(page, rows, theme_state):
    state = copy.deepcopy(rows)
    for row in state:
        row.get('visual', {}).get('objects', {}).pop('license', None)
    payload = dict(page=page, visuals=sorted(state, key=lambda v: v['name']), theme=theme_state)
    return hashlib.sha256(json.dumps(payload, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def saved_checks(plan, page, rows, theme_state, acceptance, delivery, outcomes, emit):
    name = page.get('displayName', page['name'])
    canvas_checks(plan, page['width'], page['height'], name, emit)
    digest = fingerprint(page, rows, {'saved': theme_state, 'reference_style': (plan or {}).get('reference_style'),
                                      'button_compositions': (plan or {}).get('button_compositions', []),
                                      'icon_surfaces': (plan or {}).get('icon_surfaces', [])})
    requirements = []
    # These outcomes apply to agent-authored choices even without a reference.
    requirements.extend(label_requirements(name, rows, emit))
    requirements.extend(slicer_requirements(name, rows, emit))
    requirements.extend(plot_requirements(name, rows))
    requirements.extend(surface_requirements(name, rows, plan, emit))
    requirements.append((f'{name}/annotation-placement',
                         ['text_inventory', 'purpose', 'placement', 'redundancy', 'accessibility'],
                         'Inspect every extra explanation and native textbox in the saved whole page. '
                         'Keep necessary commentary in accessible info controls or a consistent footer; '
                         'keep essential identification at its point of use. Record absence and scoped exceptions.'))
    style = (plan or {}).get('reference_style')
    if isinstance(style, dict):
        requirements.append((f'{name}/reference-fidelity', ['navigation', 'palette', 'surfaces', 'typography', 'spacing', 'controls'],
                             'Compare every reference feature and recorded departure against the saved whole page, including navigation orientation and icon use.'))
        requirements.append((f'{name}/palette', ['role_coverage', 'contrast', 'consistent_meaning'],
                             'Inspect visible structural, secondary, accent and semantic palette roles; justify absent roles. Theme entries alone do not prove coverage.'))
    for row in rows:
        body = row.get('visual', {})
        if body.get('visualType') in ('pageNavigator', 'bookmarkNavigator'):
            requirements.append((f"{name}/{row['name']}/button-centering",
                                 ['horizontal_clearance', 'vertical_clearance', 'content_group', 'state_consistency'],
                                 'Inspect every rendered navigator label, including the longest label and active/inactive treatments. '
                                 'Compare visible opposing clearances; navigator alignment settings alone do not prove centered text.'))
        if body.get('visualType') != 'actionButton':
            continue
        objects = body.get('objects', {})
        has_text = any(e.get('properties', {}).get('text') for e in objects.get('text', []))
        # Include conditional/theme-inherited icon visibility conservatively. Explicitly hidden icons are excluded.
        icons = objects.get('icon', [])
        has_icon = any(e.get('properties', {}).get('show', {}).get('expr', {}).get('Literal', {}).get('Value') != 'false' for e in icons)
        if has_text:
            aspects = ['text_padding', 'group_centering', 'vertical_alignment', 'clipping']
            if has_icon:
                aspects.append('icon_text_gap')
            requirements.append((f"{name}/{row['name']}/button-composition", aspects,
                                 'Compare with the applicable design example; where unspecified or absent, follow user guidance then skill instructions. Inspect visible text padding on every side, balanced alignment and no clipping; with an icon also inspect the internal gap. Review default and authorized hover/focus states.'))
            requirements.append((f"{name}/{row['name']}/button-centering",
                                 ['horizontal_clearance', 'vertical_clearance', 'content_group', 'state_consistency'],
                                 'Compare visible left/right and top/bottom clearance within the button. '
                                 'Center a text-only label or the combined icon-gap-label group as appropriate. '
                                 'Alignment properties and a centered text box are not rendered evidence; explain deliberate asymmetry.'))
    # Declared compositions cover separately drawn icons/text or theme-only controls.
    for composition in (plan or {}).get('button_compositions', []):
        if composition.get('page') != name:
            continue
        ids = composition.get('visual_ids', [])
        if not composition.get('id') or not ids or not set(ids).issubset({r['name'] for r in rows}):
            emit('error', 'BUTTON_MAPPING', f'{name}: button_compositions needs id and existing visual_ids.'); continue
        requirements.append((f"{name}/{composition['id']}/button-composition", ['text_padding', 'icon_text_gap', 'group_centering', 'vertical_alignment', 'clipping'], 'Compare the entire saved composite button with the applicable design example, otherwise user guidance then skill instructions; inspect padding, visible internal gap, alignment and clipping.'))
        requirements.append((f"{name}/{composition['id']}/button-centering",
                             ['horizontal_clearance', 'vertical_clearance', 'content_group', 'state_consistency'],
                             'Inspect visible centering of the entire composite action, including icon, gap and label; explain deliberate asymmetry.'))
    for outcome_id, aspects, description in requirements:
        outcomes.append(dict(id=outcome_id, outcome=description, saved_fingerprint=digest, aspects=aspects))
        if not delivery:
            continue
        check = next((c for c in (acceptance or {}).get('checks', []) if c.get('id') == outcome_id), None)
        if not check:
            emit('error', 'MISSING_DESIGN_REVIEW', f'{outcome_id}: record a separate saved-render outcome.'); continue
        if check.get('status') == 'passed':
            surface_evidence(check, outcome_id, rows, emit)
            if not text(check.get('viewport')) or not set(aspects).issubset(check.get('aspects_reviewed', [])) or not text(check.get('evidence')):
                emit('error', 'INCOMPLETE_DESIGN_REVIEW', f'{outcome_id}: supply viewport, concrete rendered evidence and all aspects_reviewed.')
            if outcome_id.endswith('/reference-fidelity'):
                feature_ids = {f.get('id') for f in style.get('features', []) if isinstance(f, dict)}
                if not feature_ids.issubset(check.get('features_reviewed', [])):
                    emit('error', 'REFERENCE_FEATURE_REVIEW', f'{outcome_id}: review each inventoried feature, including departures.')
                observations = check.get('reference_observations')
                if not isinstance(observations, dict) or any(not text(observations.get(fid)) for fid in feature_ids):
                    emit('error', 'REFERENCE_COMPARISON_MISSING', f'{outcome_id}: reference_observations must compare each inventoried feature with the saved result, including applicable user changes or departures; feature IDs alone are insufficient.')
            if outcome_id.endswith('/button-composition') and ('default' not in check.get('states_reviewed', []) or not text(check.get('state_scope'))):
                emit('error', 'BUTTON_STATE_REVIEW', f'{outcome_id}: record default in states_reviewed and state_scope explaining reviewed or unavailable hover/focus states; do not interact without authorization.')
            if outcome_id.endswith('/button-composition') and not text(check.get('padding_observation')):
                emit('error', 'BUTTON_PADDING_NOT_OBSERVED', f'{outcome_id}: describe visible padding above, below and beside content at intended size, compared with the applicable example or user/skill guidance; configured margins alone are insufficient.')
            if outcome_id.endswith('/button-composition') and 'icon_text_gap' in aspects and not text(check.get('gap_observation')):
                emit('error', 'BUTTON_GAP_NOT_OBSERVED', f'{outcome_id}: describe the visible gap and combined-group outer clearance in gap_observation; configured margins are insufficient.')
            if outcome_id.endswith('/label-clearance') and not text(check.get('clearance_observation')):
                emit('error', 'LABEL_CLEARANCE_NOT_OBSERVED', f'{outcome_id}: describe ordinary/total boundary separation and smallest-segment insets or suppression in clearance_observation; note absent roles and scoped exceptions.')
            if outcome_id.endswith('/slicer-typography') and not text(check.get('role_comparison')):
                emit('error', 'SLICER_ROLES_NOT_COMPARED', f'{outcome_id}: describe header-to-header and selection/date-input comparisons in role_comparison; equal numbers alone are insufficient.')
            if outcome_id.endswith('/plot-space') and not text(check.get('plot_space_observation')):
                emit('error', 'PLOT_SPACE_NOT_OBSERVED', f'{outcome_id}: describe the visible plot, axis-label/legend bands and reclaimed or justified whitespace; panel dimensions alone are insufficient.')
            if outcome_id.endswith('/button-centering'):
                if not text(check.get('centering_observation')):
                    emit('error', 'BUTTON_CENTERING_NOT_OBSERVED', f'{outcome_id}: describe visible opposing clearances and whether text alone or the complete icon/text group is centered; settings alone are insufficient.')
                if 'default' not in check.get('states_reviewed', []) or not text(check.get('state_scope')):
                    emit('error', 'BUTTON_CENTERING_STATE_REVIEW', f'{outcome_id}: record default and the scope of authorized or unavailable state checks.')
            if outcome_id.endswith('/annotation-placement'):
                if not text(check.get('placement_observation')):
                    emit('error', 'ANNOTATION_PLACEMENT_NOT_OBSERVED', f'{outcome_id}: describe actual note placement and essential local text, or explicitly record that extra commentary is absent.')
                annotation_evidence(check, rows, outcome_id, emit)
            if check.get('reviewed_fingerprint') != digest:
                emit('error', 'STALE_DESIGN_REVIEW', f'{outcome_id}: saved page/settings/theme changed or fingerprint absent; review the current saved render again.')
        elif check.get('status') == 'unverified' and not text(check.get('note')):
            emit('error', 'UNSCOPED_DESIGN_REVIEW', f'{outcome_id}: explain affected scope and why review is unavailable.')
