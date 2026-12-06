#!/usr/bin/env python3
"""Review plan fidelity and report geometry; warnings never prove rendered usability."""
import argparse
import json
import math
from pathlib import Path
from donut_checks import check_slice_labels
from planning_checks import check_plan
from design_requirements import required_outcomes, scoped_exception
from donut_checks import setting as format_setting
from presentation_checks import typography_requirement, check_series_treatment
from design_safeguards import saved_checks
from breadcrumb_checks import saved_checks as breadcrumb_saved_checks


def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))


def build_input_checks(model_metadata, report, emit):
    """Preserve input diagnostics; no model, schema or runtime validation claim."""
    if model_metadata is not None:
        if not isinstance(model_metadata, dict) or not isinstance(model_metadata.get('tables'), list):
            raise ValueError('Model metadata needs a tables list')
        for table in model_metadata['tables']:
            if not isinstance(table, dict) or not isinstance(table.get('name'), str) or not table['name'].strip():
                raise ValueError('Every table needs a nonempty name')
            names = {}
            for kind in ('columns', 'measures'):
                entries = table.get(kind, [])
                if not isinstance(entries, list):
                    raise ValueError(f'{kind} must be a list')
                for entry in entries:
                    if not isinstance(entry, dict) or not isinstance(entry.get('name'), str) or not entry['name'].strip():
                        raise ValueError('Columns/measures need nonempty names')
                    key = entry['name'].casefold()
                    if key in names:
                        emit('error', 'MODEL_NAME_COLLISION',
                             f"{table['name']}: {entry['name']} collides across {names[key]} and {kind}.")
                    names[key] = kind
    if report is None:
        return
    folder = Path(report) / 'definition'
    if not (folder / 'pages').is_dir():
        raise ValueError('Report needs definition/pages; no report checks performed')
    def walk(value, path, source):
        if isinstance(value, dict):
            if isinstance(value.get('singleVisual'), dict) and 'filters' in value['singleVisual']:
                emit('error', 'BOOKMARK_FILTER_LEVEL', f'{source}: {path}.singleVisual.filters belongs on its visual container.')
            for key, child in value.items():
                walk(child, path + '.' + key, source)
        elif isinstance(value, list):
            for index, child in enumerate(value):
                walk(child, f'{path}[{index}]', source)
    for source in (folder / 'bookmarks').glob('*.bookmark.json'):
        walk(read(source), '$', source)


def control_clearance(rows, page, gap, emit):
    """Flag candidate external crowding, never infer rendered control bounds."""
    def role(v):
        body = v.get('visual', {})
        if body.get('visualType') == 'slicer':
            return 'slicer'
        if body.get('visualType') == 'actionButton':
            texts = [e.get('properties', {}).get('text', {}).get('expr', {}).get('Literal', {}).get('Value', '')
                     for e in body.get('objects', {}).get('text', [])]
            if any('reset' in text.lower() for text in texts):
                return 'reset'
        if body.get('visualType') in ('cardVisual', 'card', 'multiRowCard'):
            return 'kpi'
    def distance(a, b):
        a, b = a['position'], b['position']
        dx = max(a['x'] - b['x'] - b['width'], b['x'] - a['x'] - a['width'])
        dy = max(a['y'] - b['y'] - b['height'], b['y'] - a['y'] - a['height'])
        return max(dx, dy), dx < 0 and dy < 0
    controls = [v for v in rows if role(v) in ('slicer', 'reset') and v['position']['y'] < page['height'] * .3]
    kpis = [v for v in rows if role(v) == 'kpi']
    # Native KPI composites can have transparent text cards on a larger shape.
    # Prefer the smallest containing shape, excluding page-sized backgrounds.
    shapes = [v for v in rows if v.get('visual', {}).get('visualType') == 'shape'
              and v['position']['width'] * v['position']['height'] <= page['width'] * page['height'] * .15]
    def contains(outer, inner):
        a, b = outer['position'], inner['position']
        return (a['x'] <= b['x'] and a['y'] <= b['y'] and
                a['x'] + a['width'] >= b['x'] + b['width'] and a['y'] + a['height'] >= b['y'] + b['height'])
    kpis = [min([v] + [s for s in shapes if contains(s, v)],
                key=lambda s: (s is v, s['position']['width'] * s['position']['height'])) for v in kpis]
    pairs = [(v, other) for i, v in enumerate(controls) for other in controls[:i]]
    # One nearest KPI per control avoids repeated warnings for a composite card.
    pairs += [(v, min(kpis, key=lambda other: distance(v, other)[0])) for v in controls] if kpis else []
    for a, b in pairs:
        clearance, overlap = distance(a, b)
        if overlap or clearance < gap:
            emit('warning', 'HEADER_CONTROL_OVERLAP' if overlap else 'HEADER_CONTROL_CLEARANCE',
                 f"{page.get('displayName', page['name'])}: {a['name']} / {b['name']} "
                 f"{'containers overlap' if overlap else f'container gap {clearance:g} is below review gap {gap:g}'}. "
                 'Inspect visible labels, dropdowns and slider handles against Reset and KPI surfaces at whole-page scale; geometry is not rendered acceptance.')


def legend_coordination(rows, emit):
    """Explicit settings only; inherited/runtime positions still need rendered review."""
    def value(objects, group, prop):
        raw=next((e.get('properties',{}).get(prop,{}).get('expr',{}).get('Literal',{}).get('Value')
                  for e in objects.get(group,[]) if prop in e.get('properties',{})),None)
        return raw.strip("'") if isinstance(raw,str) else raw
    positions={}
    for v in rows:
        body=v.get('visual',{});objects=body.get('objects',{})
        if not body.get('visualType','').startswith('ZoomCharts') or value(objects,'legend','show')!='true':continue
        position=value(objects,'legend','position')
        if value(objects,'breadcrumb','show')=='true' and position!='bottom':
            emit('warning','BREADCRUMB_LEGEND_POSITION',f"{v['name']}: breadcrumbs require a bottom legend; inspect explicit/inherited placement.")
        if position:positions.setdefault(position,[]).append(v['name'])
    if len(positions)>1:
        emit('warning','PAGE_LEGEND_INCONSISTENT',f'Legend positions differ on this page: {positions}; coordinate placement or record the user exception.')


def comparison_review(panel, emit):
    """Detect candidates, not business semantics or the truth of user evidence."""
    analysis = panel.get('analysis') or {}
    relationships = analysis.get('relationships', []) if isinstance(analysis, dict) else []
    series = panel.get('series') or []
    axes = [s.get('axis') for s in series if isinstance(s, dict)]
    paired = (isinstance(panel.get('comparison'), dict) or
              any(r in ('comparison', 'actual_reference', 'actual_target') for r in relationships) or
              any(axes.count(axis) >= 2 for axis in ('primary', 'secondary')))
    review = panel.get('configuration_review') or {}
    decision = review.get('comparison_decision') if isinstance(review, dict) else None
    name = panel.get('id') or panel.get('title', 'panel')
    if decision is not None:
        if (not isinstance(decision, dict) or
                decision.get('basis') not in ('user_selected', 'delegated', 'data_capability') or
                any(not isinstance(decision.get(k), str) or not decision[k].strip()
                    for k in ('treatment', 'scope', 'evidence'))):
            emit('error', 'INVALID_COMPARISON_DECISION',
                 f'{name}: record treatment, basis, affected scope and actual instruction/data/capability evidence.')
    elif paired:
        emit('warning', 'COMPARISON_TREATMENT_REVIEW',
             f'{name}: candidate comparison needs a scoped treatment decision. Inspect supported alternatives; '
             'a chart-family request alone does not settle configuration. The helper does not infer actual/target meaning.')


def composition_review(page, width, height, emit):
    """Broad diagnostic triggers; reasons never silently clear a concern."""
    panels = page['panels']
    area = width * height
    charts = [p for p in panels if p.get('kind') not in ('kpi', 'table')]
    exception = page.get('coverage_exception')
    valid_exception = (isinstance(exception, dict) and
                       exception.get('kind') in ('records', 'complexity', 'source_limits', 'user_scope', 'content_readability') and
                       isinstance(exception.get('evidence'), str) and bool(exception['evidence'].strip()))
    if exception is not None and not valid_exception:
        emit('error', 'INVALID_COVERAGE_EXCEPTION',
             f"{page['name']}: coverage_exception needs a supported kind and specific task/data/user evidence.")
    if len(charts) < 5:
        emit('warning', 'COVERAGE_EXCEPTION_REVIEW' if valid_exception else 'SPARSE_ANALYTICAL_PAGE',
             f"{page['name']}: {len(charts)} charts, excluding tables/KPIs/controls and alternate states. "
             + (f"Inspect the declared {exception['kind']} exception against the task and rendered result; it is not an automatic pass."
                if valid_exception else
                'Evaluate complementary questions or substantiate an exception; page labels and reason strings do not waive review.'))
    if len(charts) > 5:
        emit('warning', 'ANALYTICAL_DENSITY_REVIEW',
             f"{page['name']}: inspect the distinct value and readability of {len(charts)} charts; this is not a fixed maximum.")
    for panel in panels:
        kind = panel.get('kind')
        name = panel.get('title', 'panel')
        if kind in ('bar', 'time', 'donut', 'cartesian') and len(panel.get('data', [])) <= 7 and panel['w'] * panel['h'] / area > .22:
            emit('warning', 'OVERSIZED_SPARSE_PANEL',
                 f'{name}: sparse plot occupies a substantial canvas area; compare a compact composition and inspect required states. '
                 'A recorded space_reason explains intent, not acceptance.')
        if kind == 'table' and panel.get('columns'):
            if len(panel['columns']) <= 6 and panel['w'] / width >= .5:
                emit('warning', 'TABLE_WIDTH_REVIEW',
                     f'{name}: few columns span much of the page; inspect measured labels and compare a compact width.')
            if len(panel.get('rows', [])) <= 6 and panel['h'] / height >= .2:
                emit('warning', 'TABLE_HEIGHT_REVIEW',
                     f'{name}: few displayed rows occupy a tall panel; inspect opening/expanded states and useful viewport capacity.')
    kpis = [p for p in panels if p.get('kind') == 'kpi']
    if sum(p['w'] * p['h'] for p in kpis) / area > .12:
        emit('warning', 'DOMINANT_KPI_BAND',
             f"{page['name']}: verify content-sized KPI cards and their surrounding band at whole-page scale.")
    if charts and min(p['y'] for p in panels) / height > .2:
        emit('warning', 'LARGE_HEADER_BAND',
             f"{page['name']}: inspect unused header space and control grouping before content.")


def review(plan=None, report=None, acceptance=None, control_gap=None, model_metadata=None, delivery=False):
    if control_gap is not None and (isinstance(control_gap, bool) or not isinstance(control_gap, (int, float)) or not math.isfinite(control_gap) or control_gap < 0):
        raise ValueError('control_gap must be a finite nonnegative number in report canvas units')
    findings=[]
    def emit(level,code,message):findings.append(dict(level=level,code=code,message=message))
    build_input_checks(model_metadata, report, emit)
    outcomes = required_outcomes(plan)
    if delivery:
        if not plan or not report:
            emit('error', 'DELIVERY_INPUTS', 'Delivery review requires the approved plan and saved PBIR report.')
        checks = {c.get('id'): c for c in (acceptance or {}).get('checks', []) if isinstance(c, dict)}
        for requirement in outcomes:
            check = checks.get(requirement['id'])
            if not check:
                emit('error', 'MISSING_OUTCOME_REVIEW', f"{requirement['id']}: {requirement['outcome']}")
            elif check.get('status') == 'unverified' and not check.get('note'):
                emit('error', 'UNSCOPED_UNVERIFIED', f"{requirement['id']}: explain the limitation and affected scope; do not claim compliance.")
    if acceptance is not None:
        if not isinstance(acceptance, dict) or not isinstance(acceptance.get('checks'), list):
            raise ValueError('Acceptance evidence needs a checks list')
        for check in acceptance['checks']:
            if not isinstance(check, dict) or not check.get('id') or check.get('status') not in ('passed','failed','unverified'):
                raise ValueError('Acceptance checks need an id and passed/failed/unverified status')
            if 'observed_failure' in check and not isinstance(check['observed_failure'], bool):
                raise ValueError('observed_failure must be a boolean')
            known_failure = check.get('previous_status') == 'failed' or check.get('observed_failure') is True
            if check['status']=='failed':
                emit('error','ACCEPTANCE_FAILED',f"{check['id']}: {check.get('note','Observed requirement failed; correct and recheck before acceptance.')}")
            elif check['status']=='unverified':
                emit('warning','ACCEPTANCE_UNVERIFIED',str(check['id']))
                if known_failure:
                    emit('error', 'FAILURE_DOWNGRADED', f"{check['id']}: an observed failure cannot become unverified; preserve it as failed until corrected and reobserved or the governing requirement is explicitly revised by user instruction.")
                reason = check.get('unverified_reason')
                if reason not in ('not_tested', 'inspection_unavailable', 'capability_blocker') or not isinstance(check.get('note'), str) or not check['note'].strip():
                    emit('error', 'UNVERIFIED_CLASSIFICATION', f"{check['id']}: supply unverified_reason (not_tested, inspection_unavailable or capability_blocker) and a scoped note. Known mismatches remain failed.")
                if reason == 'capability_blocker' and (not isinstance(check.get('blocker_evidence'), str) or not check['blocker_evidence'].strip()):
                    emit('error', 'BLOCKER_WITHOUT_EVIDENCE', f"{check['id']}: name the exact unavailable capability/product version and supported route that could not complete the check.")
            elif not isinstance(check.get('evidence'),str) or not check['evidence'].strip():
                emit('error','ACCEPTANCE_WITHOUT_EVIDENCE',f"{check['id']}: a declared pass needs a concrete observation or evidence reference")
            if known_failure and check['status'] == 'passed':
                fields = ('outcome', 'correction', 'prior_evidence', 'evidence', 'page_evidence')
                if (any(not isinstance(check.get(k), str) or not check[k].strip() for k in fields) or
                        check.get('prior_evidence', '').strip() == check.get('evidence', '').strip()):
                    emit('error', 'CORRECTION_NOT_RECHECKED',
                         f"{check['id']}: closing a failed outcome needs the outcome, correction, distinct before/after evidence and whole-page evidence. "
                         'Completeness does not prove that the correction works.')
    panels={}
    if plan:
        findings.extend(check_plan(plan))
        for page in plan['pages']:
            for panel in page['panels']:
                comparison_review(panel, emit)
            # Optional exact analytical identities; do not infer sameness from titles.
            analytical = [p for p in page['panels'] if p.get('analysis')]
            for i, panel in enumerate(analytical):
                a = panel['analysis']
                for other in analytical[:i]:
                    b = other['analysis']
                    same_measure = bool(a.get('measure_ids')) and set(a['measure_ids']) == set(b.get('measure_ids', []))
                    same_category = bool(a.get('category_ids')) and set(a['category_ids']) == set(b.get('category_ids', []))
                    repeated = (same_measure and a.get('category_ids') != b.get('category_ids') or
                                same_category and a.get('measure_ids') != b.get('measure_ids'))
                    shared_switch = panel.get('parameter_group') and panel.get('parameter_group') == other.get('parameter_group')
                    if repeated and not shared_switch and not (panel.get('simultaneous_comparison_reason') or other.get('simultaneous_comparison_reason')):
                        emit('warning', 'REPEATED_ANALYSIS', f"{panel['title']} / {other['title']}: combine with a category/measure parameter and reclaim space, or record the benefit of simultaneous views.")
            complete = all(all(k in p for k in ('x','y','w','h')) for p in page['panels'])
            if complete:
                composition_review(page, plan['width'], plan['height'], emit)
            for p in page['panels']:
                if p.get('id') in panels:emit('error','DUPLICATE_PANEL_ID',str(p['id']))
                if p.get('id'):panels[p['id']]=p
        for choice in plan.get('selected_configurations',[]):
            for panel_id in choice['panel_ids']:
                p=panels.get(panel_id)
                if p is None:
                    emit('error','MISSING_SELECTED_PANEL',f"{choice['choice']}: {panel_id}");continue
                features=set(p.get('features',[]))
                if p.get('configuration'):features.add(p['configuration'])
                missing=set(choice['required_features'])-features
                if missing:emit('error','SELECTION_NOT_IN_WIREFRAME',f"{choice['choice']}: missing {sorted(missing)}")
    visuals={}
    if report:
        # Include reset/bookmark formatting as well as themes in evidence freshness.
        theme_paths = [Path(report)/'definition/report.json']
        theme_paths += list((Path(report)/'StaticResources').rglob('*.json'))
        theme_paths += list((Path(report)/'definition/bookmarks').glob('*.bookmark.json'))
        theme_state = {str(p.relative_to(report)): read(p) for p in theme_paths if p.is_file()}
        page_paths=list((Path(report)/'definition/pages').glob('*/page.json'))
        if not page_paths:raise ValueError('Report needs definition/pages/*/page.json; no review performed')
        breadcrumb_pages = []
        for page_path in page_paths:
            page=read(page_path);rows=[]
            for path in (page_path.parent/'visuals').glob('*/visual.json'):
                v=read(path);visuals[v['name']]=v;rows.append(v)
                mapped = [p for p in panels.values() if v['name'] in p.get('runtime_visual_ids', [])]
                body = v.get('visual', {})
                if body.get('visualType') == 'tableEx':
                    projections = body.get('query', {}).get('queryState', {}).get('Values', {}).get('projections', [])
                    inactive = [p.get('queryRef', '<unnamed>') for p in projections if p.get('active') is False]
                    if inactive:
                        emit('warning', 'TABLE_INACTIVE_PROJECTIONS',
                             f"{path}: inactive fields {inactive}; reconcile intended detail after matrix conversion. No automatic mutation.")
                if v.get('visual',{}).get('visualType','').removesuffix('_OrgStore')=='ZoomChartsPieChartPaidE77E4ED357DC402ABA005987437CF500':
                    check_slice_labels(v['visual'],v['name'],lambda level,where,message:emit(level,'DONUT_LABEL_CONTRACT',f'{where}: {message}'))
                    if format_setting(body.get('objects', {}), 'legend', 'show') is True and not any((p.get('configuration_review') or {}).get('legend_exception') for p in mapped):
                        emit('error','DONUT_LEGEND_EXCEPTION',f"{v['name']}: category legend needs the mapped plan's explicit or demonstrated exception; use outside category names by default.")
                if v.get('visual',{}).get('visualType','').startswith('ZoomChartsDrillDownComboBar') and v['position']['width']/page['width']>.3:
                    if not any(scoped_exception(p.get('width_exception')) for p in mapped):
                        emit('error','WIDE_REPORT_BAR',f"{v['name']}: exceeds 30% of {page.get('displayName',page['name'])}; map runtime_visual_ids to an approved scoped width_exception or narrow it.")
                check_series_treatment(body, v['name'], mapped, emit)
            breadcrumb_pages.append((page, rows))
            typography_requirement(page, rows, acceptance, delivery, outcomes, emit)
            saved_checks(plan, page, rows, theme_state, acceptance, delivery, outcomes, emit)
            control_clearance(rows, page, page['height'] * .012 if control_gap is None else control_gap, emit)
            legend_coordination(rows, emit)
            nav=[v for v in rows if v.get('visual',{}).get('visualType')=='pageNavigator']
            for v in rows:
                body=v.get('visual',{})
                if body.get('visualType')!='actionButton':continue
                texts=[entry.get('properties',{}).get('text',{}).get('expr',{}).get('Literal',{}).get('Value','') for entry in body.get('objects',{}).get('text',[])]
                if not any('reset' in t.lower() for t in texts):continue
                if not any(t.strip("'").strip().lower()=='reset filters' for t in texts):
                    emit('warning','RESET_LABEL_REVIEW',f"{v['name']}: new report Reset defaults to 'Reset Filters'; preserve an explicit requested/existing label and review the icon-left horizontal arrangement.")
                pos=v['position']
                top_nav=[n for n in nav if n['position']['width']>=n['position']['height']]
                header_y=min((n['position']['y'] for n in top_nav),default=0)
                if pos['x']+pos['width']<page['width']*.85 or pos['y']>header_y+max(pos['height'],page['height']*.04):
                    emit('warning','RESET_NOT_IN_HEADER',f"{v['name']}: place Reset at the top-right on the navigation row, apart from slicers, or verify the explicit layout exception.")
                icons=body.get('objects',{}).get('icon',[])
                def literal(entry,key):return entry.get('properties',{}).get(key,{}).get('expr',{}).get('Literal',{}).get('Value')
                visible=any(literal(e,'show')=='true' for e in icons)
                graphic=any(literal(e,'shapeType') not in (None,"'blank'") or e.get('properties',{}).get('image') for e in icons)
                if not (visible and graphic):
                    emit('warning','RESET_ICON_UNVERIFIED',f"{v['name']}: verify a visible reset icon alongside the label; separately drawn icons need visual review.")
                if any(literal(e,'placement') in ("'right'","'above'","'below'") for e in icons):
                    emit('warning','RESET_ICON_PLACEMENT',f"{v['name']}: place the reset arrow left of its label on one vertically centered row; verify gap and balanced padding in saved default/hover/focus states.")
            titles=[v for v in rows if v.get('visual',{}).get('visualType')=='textbox' and v['position']['y']<page['height']*.2]
            for n in nav:
                pos=n['position']
                if pos['width']>=pos['height']:
                    for t in titles:
                        if t['position']['y']+t['position']['height']<=pos['y']:
                            emit('warning','TITLE_ABOVE_NAVIGATION',f"{page.get('displayName',page['name'])}: title/text above horizontal navigation; visually confirm global navigation is topmost.")
        breadcrumb_saved_checks(breadcrumb_pages, plan, acceptance, delivery, outcomes, emit)
        for choice in (plan or {}).get('selected_configurations',[]):
            checks=choice.get('runtime_checks',[])
            if not checks:emit('warning','RUNTIME_FIDELITY_UNVERIFIED',f"{choice['choice']}: add real visual IDs and supported role/property checks after build.")
            for check in checks:
                v=visuals.get(check['visual_id'],{}).get('visual',{})
                if not v:emit('error','MISSING_SELECTED_VISUAL',check['visual_id']);continue
                for role in check.get('roles',[]):
                    if not v.get('query',{}).get('queryState',{}).get(role,{}).get('projections'):
                        emit('error','MISSING_SELECTED_ROLE',f"{choice['choice']}: {role}")
                for setting in check.get('settings',[]):
                    entries=v.get('objects',{}).get(setting['object'],[])
                    values=[e.get('properties',{}).get(setting['property'],{}).get('expr',{}).get('Literal',{}).get('Value') for e in entries if not e.get('selector')]
                    if setting['literal'] not in values:
                        emit('error','SELECTED_SETTING_MISMATCH',f"{choice['choice']}: {setting['object']}.{setting['property']}")
    if delivery:
        for p in panels.values():
            ids = p.get('runtime_visual_ids', [])
            if not ids or any(i not in visuals for i in ids):
                emit('error', 'DELIVERY_VISUAL_MAPPING', f"{p.get('id')}: map the complete saved composition, including KPI context/background visuals, with real runtime_visual_ids.")
            config = p.get('configuration_review') or {}
            needs_drill = (config.get('hierarchy_review') or {}).get('status') == 'implemented'
            needs_target = 'actual_target' in (p.get('analysis') or {}).get('relationships', [])
            runtime = config.get('runtime_checks', [])
            if (needs_drill or needs_target) and not runtime:
                emit('error', 'MISSING_IMPLEMENTATION_CHECKS', f"{p.get('id')}: supply configuration_review.runtime_checks with exact-product role_counts and settings for the intended hierarchy/target mechanism.")
            for check in runtime:
                vid = check.get('visual_id')
                body = visuals.get(vid, {}).get('visual', {})
                counts = check.get('role_counts', {})
                settings = check.get('settings', [])
                if vid not in ids or not body or not counts or (needs_target and not settings):
                    emit('error', 'INVALID_IMPLEMENTATION_CHECK', f"{p.get('id')}: checks need mapped real visual IDs, nonempty role_counts and target mechanism settings.")
                    continue
                for role, minimum in counts.items():
                    if not isinstance(minimum, int) or isinstance(minimum, bool) or minimum < 1:
                        emit('error', 'INVALID_ROLE_COUNT', f'{vid}: role_counts must use positive integer minimums.')
                    elif len(body.get('query', {}).get('queryState', {}).get(role, {}).get('projections', [])) < minimum:
                        emit('error', 'IMPLEMENTATION_ROLE_COUNT', f'{vid}: {role} needs at least {minimum} saved projections.')
                if needs_drill and sum(n for n in counts.values() if isinstance(n, int)) < 2:
                    emit('error', 'DRILL_BINDINGS_UNCHECKED', f'{vid}: check the ordered hierarchy projections, not just one populated role.')
                for setting_check in settings:
                    values = [e.get('properties', {}).get(setting_check['property'], {}).get('expr', {}).get('Literal', {}).get('Value')
                              for e in body.get('objects', {}).get(setting_check['object'], []) if not e.get('selector')]
                    if setting_check['literal'] not in values:
                        emit('error', 'IMPLEMENTATION_SETTING', f"{vid}: saved {setting_check['object']}.{setting_check['property']} differs from selected mechanism.")
    errors = sum(f['level']=='error' for f in findings)
    unresolved = any(c.get('status') == 'unverified' for c in (acceptance or {}).get('checks', []))
    delivery_status = ('blocked' if errors else 'incomplete' if unresolved else 'ready') if delivery else 'not_requested'
    return dict(errors=errors,warnings=sum(f['level']=='warning' for f in findings),delivery_status=delivery_status,findings=findings,required_outcomes=outcomes,
                limits='Declared plan, optional model-name metadata and PBIR checks only. Model names are not M/DAX validation. Inspect saved renders and exercise only authorized interactions; model semantics, schema, visual versions and licenses have separate checks.')


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--plan',type=Path);p.add_argument('--report',type=Path);p.add_argument('--acceptance',type=Path)
    p.add_argument('--model-metadata',type=Path,help='Optional tables/columns/measures JSON for same-table name collisions; not M/DAX validation')
    p.add_argument('--delivery', action='store_true', help='Require saved-report mappings and outcome reviews; unverified outcomes remain explicit limitations, never passes')
    p.add_argument('--control-gap',type=float,help='External header clearance review gap in canvas units; default heuristic is 1.2%% of page height, not an acceptance threshold');a=p.parse_args()
    if not a.plan and not a.report and not a.acceptance and not a.model_metadata:p.error('Provide --plan, --report, --acceptance and/or --model-metadata')
    try:
        result=review(read(a.plan) if a.plan else None,a.report,read(a.acceptance) if a.acceptance else None,a.control_gap,
                      read(a.model_metadata) if a.model_metadata else None,a.delivery);print(json.dumps(result,ensure_ascii=True,indent=2));return 1 if result['errors'] else 2 if result['delivery_status'] == 'incomplete' else 0
    except (ValueError,OSError,KeyError,TypeError) as exc:p.error(str(exc))


if __name__=='__main__':raise SystemExit(main())
