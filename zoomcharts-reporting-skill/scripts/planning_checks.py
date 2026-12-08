"""Portable checks of declared planning decisions and sketch representability.

These checks do not establish conversation evidence, visual quality or delivery.
"""
import math
from design_requirements import plan_requirements
from design_safeguards import plan_checks as safeguard_checks
from default_policy import panel_resolution
from breadcrumb_checks import plan_checks as breadcrumb_plan_checks


def text(value):
    return isinstance(value, str) and bool(value.strip())


def texts(value, allow_empty=False):
    return isinstance(value, list) and (allow_empty or bool(value)) and all(text(v) for v in value)


def number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def zoomcharts_panel(panel):
    product = str(panel.get('product', '')).lower()
    return bool(panel.get('visual')) or 'zoomcharts' in product or (
        not product.startswith('native') and (panel.get('kind') not in ('kpi', 'table') or
                                              product.endswith((' filter', ' pin', ' pro'))))


def check_plan(plan):
    """Return actionable findings without mutating the plan or resolving choices."""
    findings = safeguard_checks(plan) + breadcrumb_plan_checks(plan)

    def emit(code, where, message, level='error'):
        findings.append(dict(level=level, code=code, message=f'{where}: {message}'))

    override = plan.get('planning_override')
    skip = False
    if override is not None:
        if not isinstance(override, dict) or override.get('mode') not in ('skip', 'delegated') or not text(override.get('evidence')):
            emit('INVALID_PLANNING_OVERRIDE', 'plan', 'planning_override needs skip/delegated mode and explicit user evidence.')
        else:
            skip = override['mode'] == 'skip' and override.get('scope') == 'configuration_options'
            if override['mode'] == 'skip' and not skip:
                emit('UNSCOPED_PLANNING_SKIP', 'plan', 'An explicit skip must name scope configuration_options; generic design delegation does not skip options.')

    for page in plan.get('pages', []):
        for panel in page.get('panels', []):
            where = f"{page.get('name', 'page')} / {panel.get('id') or panel.get('title', 'panel')}"
            if zoomcharts_panel(panel) and not skip:
                review = panel.get('configuration_review')
                if not isinstance(review, dict):
                    emit('MISSING_CONFIGURATION_REVIEW', where, 'Record supplied selections, considered alternatives and the decision status before layout.')
                else:
                    status = review.get('status')
                    if status == 'delegated' and not (text(review.get('delegation_scope')) and text(review.get('delegation_instruction')) and texts(review.get('settled'))):
                        emit('UNSCOPED_CONFIGURATION_DELEGATION', where, 'Generic design authority cannot settle configuration choices. Record the actual configuration-specific delegation scope/instruction and selected treatment, or resolve meaningful illustrated choices first.')
                    if status == 'skipped' and review.get('skip_scope') != 'configuration_options':
                        emit('UNSCOPED_CONFIGURATION_SKIP', where, 'Record the explicitly skipped configuration_options scope and actual instruction in evidence.')
                    if status not in ('supplied', 'selected', 'no_choice', 'delegated', 'skipped', 'unresolved'):
                        emit('INVALID_CONFIGURATION_REVIEW', where, 'Use supplied, selected, no_choice, delegated, skipped or unresolved status.')
                    if not texts(review.get('settled', []), allow_empty=True):
                        emit('INVALID_CONFIGURATION_REVIEW', where, 'settled must be a list of explicit selections; it may be empty.')
                    elif status in ('supplied', 'selected') and not review.get('settled'):
                        emit('MISSING_SETTLED_SELECTION', where, 'supplied/selected status needs the actual settled selection.')
                    if not text(review.get('evidence')):
                        emit('MISSING_DECISION_EVIDENCE', where, 'Give a specific user direction/conversation reference or a data/capability reason for no_choice.')
                    if status not in ('skipped',) and not texts(review.get('considered')):
                        emit('MISSING_CONSIDERED_ALTERNATIVES', where, 'Record relevant alternatives and why they help or do not help; a detailed prompt alone is insufficient.')
                    pending = review.get('pending', [])
                    if not texts(pending, allow_empty=True):
                        emit('INVALID_CONFIGURATION_REVIEW', where, 'pending must be a list of unresolved decisions.')
                    elif pending or status == 'unresolved':
                        emit('UNRESOLVED_CONFIGURATION', where, 'Resolve the illustrated choice before layout, or record actual explicit delegation/skip evidence.')

            kind = panel.get('kind')
            try:
                panel_resolution(panel)
            except (ValueError, KeyError, TypeError) as exc:
                emit('DEFAULT_TREATMENT_PROVENANCE', where, str(exc))
            if 'runtime_visual_ids' in panel and not texts(panel['runtime_visual_ids']):
                emit('INVALID_RUNTIME_MAPPING', where, 'runtime_visual_ids must be a nonempty list of saved visual names for the complete composition.')
            treatment = panel.get('treatment')
            treatments = {'bar': {'bars', 'overlap', 'diverging'}, 'time': {'area', 'line', 'columns', 'overlap'}}
            if treatment is not None and treatment not in treatments.get(kind, set()):
                emit('UNSUPPORTED_SKETCH_TREATMENT', where, f'{kind} cannot draw treatment {treatment!r}; use a supported representation or an explicit fallback.')
            # Unknown rendering instructions must not be silently treated as metadata.
            supported = {
                'id', 'title', 'short_title', 'kind', 'product', 'visual', 'unit', 'x', 'y', 'w', 'h',
                'data', 'number_format', 'info', 'subtitle', 'description', 'treatment', 'comparison',
                'context', 'comparison_text', 'progress', 'sparkline', 'x_axis', 'y_axis',
                'percentage_decimals', 'label_layout', 'column_formats', 'columns', 'rows',
                'legend', 'illustrative', 'configuration', 'preview_data', 'category_identification',
                'node_type', 'nodes', 'links', 'show_point_labels', 'features', 'analysis',
                'parameter_group', 'simultaneous_comparison_reason', 'width_reason', 'space_reason',
                'configuration_review', 'series', 'axes', 'hierarchy', 'sketch_requirements', 'fallback',
                'width_exception', 'runtime_visual_ids'
            }
            unknown = sorted(set(panel) - supported)
            if unknown:
                emit('UNSUPPORTED_SKETCH_SETTING', where, f'Unrecognized panel settings {unknown}; describe runtime-only intent in description, not ignored sketch settings.')
            scoped_settings = {
                'x_axis': {'scatter'}, 'y_axis': {'scatter'}, 'show_point_labels': {'scatter'},
                'category_identification': {'donut'}, 'label_layout': {'donut'},
                'node_type': {'graph'}, 'nodes': {'graph'}, 'links': {'graph'},
                'configuration': {'map', 'graph'}, 'preview_data': {'map'}, 'legend': {'map'},
                'column_formats': {'table'}, 'columns': {'table'}, 'rows': {'table'},
                'progress': {'kpi'}, 'sparkline': {'kpi'}, 'context': {'kpi'}, 'comparison_text': {'kpi'},
            }
            for key, kinds in scoped_settings.items():
                if key in panel and kind not in kinds:
                    emit('UNSUPPORTED_SKETCH_SETTING', where, f'{key} is not drawn by {kind}; use its supported representation instead.')
            if kind == 'graph' and panel.get('configuration') not in (None, 'full-network'):
                emit('UNSUPPORTED_SKETCH_TREATMENT', where, 'Graph configuration must be full-network; focus behavior needs an explicit fallback.')

            hierarchy = panel.get('hierarchy')
            if hierarchy is not None and not texts(hierarchy):
                emit('INVALID_SKETCH_HIERARCHY', where, 'hierarchy must contain readable ordered level names; it is a cue, not live drill behavior.')

            series = panel.get('series')
            if kind == 'cartesian' and not series:
                emit('MISSING_SKETCH_SERIES', where, 'cartesian needs explicit series with name, field, type and axis.')
            if series is not None:
                if kind != 'cartesian' or not isinstance(series, list) or not series:
                    emit('UNSUPPORTED_SKETCH_SERIES', where, 'Use kind cartesian with a nonempty series list.')
                else:
                    names = set()
                    for s in series:
                        if not isinstance(s, dict) or set(s) - {'name', 'field', 'type', 'axis'} or not text(s.get('name')) or not text(s.get('field')) or s.get('type') not in ('line', 'column', 'area') or s.get('axis') not in ('primary', 'secondary'):
                            emit('INVALID_SKETCH_SERIES', where, 'Each series needs a unique name, data field, line/column/area type and primary/secondary axis.')
                            continue
                        if s['name'] in names:
                            emit('INVALID_SKETCH_SERIES', where, f'Duplicate series name {s["name"]!r}.')
                        names.add(s['name'])
                        if any(not isinstance(row, dict) or not number(row.get(s['field'])) for row in panel.get('data', [])):
                            emit('INVALID_SKETCH_SERIES_DATA', where, f'{s["name"]}: every data row needs a finite {s["field"]!r} value; values are not synthesized.')
                    axes = panel.get('axes')
                    used = {s.get('axis') for s in series if isinstance(s, dict) and isinstance(s.get('axis'), str)}
                    if not isinstance(axes, dict) or set(axes) - {'primary', 'secondary'}:
                        emit('INVALID_SKETCH_AXES', where, 'axes must explicitly label each used primary/secondary axis and its units.')
                    else:
                        for axis in used:
                            a = axes.get(axis)
                            if not isinstance(a, dict) or set(a) - {'title', 'number_format'} or not text(a.get('title')):
                                emit('INVALID_SKETCH_AXES', where, f'Give the {axis} axis a title including its units.')
                    if used and 'primary' not in used:
                        emit('INVALID_SKETCH_AXES', where, 'At least one series must use the primary axis.')
            elif 'axes' in panel:
                emit('UNSUPPORTED_SKETCH_SETTING', where, 'axes applies to explicit cartesian series; scatter uses x_axis/y_axis.')

            fallback = panel.get('fallback')
            omitted = []
            if fallback is not None:
                if not isinstance(fallback, dict) or set(fallback) - {'reason', 'description', 'unrepresented'} or not text(fallback.get('reason')) or not text(fallback.get('description')) or not texts(fallback.get('unrepresented')):
                    emit('INVALID_SKETCH_FALLBACK', where, 'fallback needs reason, visible description and nonempty unrepresented requirements.')
                else:
                    omitted = fallback['unrepresented']
                    emit('SKETCH_FALLBACK', where, fallback['description'] + ' Not represented: ' + ', '.join(omitted), 'warning')
            requirements = panel.get('sketch_requirements', [])
            if not texts(requirements, allow_empty=True):
                emit('INVALID_SKETCH_REQUIREMENTS', where, 'sketch_requirements must be a list of defining visual requirements.')
                continue
            if set(omitted) - set(requirements):
                emit('INVALID_SKETCH_FALLBACK', where, 'Every unrepresented requirement must also be declared in sketch_requirements.')
            represented = {
                'multiple-series': isinstance(series, list) and len(series) > 1,
                'secondary-axis': isinstance(series, list) and any(isinstance(s, dict) and s.get('axis') == 'secondary' for s in series),
                'hierarchy-cue': bool(hierarchy),
                'signed-values': kind == 'cartesian' or kind == 'bar' and treatment == 'diverging',
                'reference-overlap': kind in ('time', 'bar') and treatment == 'overlap',
            }
            for requirement in requirements:
                if not represented.get(requirement, False) and requirement not in omitted:
                    emit('UNREPRESENTED_SKETCH_REQUIREMENT', where, f'{requirement!r} is not drawn. Configure its supported mechanism or name it in a visible fallback.')
    findings.extend(plan_requirements(plan))
    return findings
