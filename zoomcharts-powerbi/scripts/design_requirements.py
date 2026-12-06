"""Portable design requirements shared by proposal and saved-report review.

Records and geometry can be checked here; truth of evidence, semantics and pixels
still require review. No private environment or report-specific inputs are used.
"""


def meaningful(value):
    return isinstance(value, str) and bool(value.strip())


def scoped_exception(value):
    if not isinstance(value, dict) or not all(meaningful(value.get(k)) for k in
                                             ('need', 'narrower_inadequacy', 'outcome_check')):
        return False
    generic = {'long labels', 'fits the grid', 'fits grid', 'grid fit'}
    return value['need'].strip().lower().rstrip('.') not in generic


def plan_requirements(plan):
    findings = []
    def emit(code, where, message):
        findings.append(dict(level='error', code=code, message=f'{where}: {message}'))
    for page in plan.get('pages', []):
        charts = [p for p in page.get('panels', []) if p.get('kind') not in ('kpi', 'table')]
        n = len(charts)
        exception = page.get('coverage_exception', {})
        valid = (isinstance(exception, dict) and meaningful(exception.get('evidence')) and
                 meaningful(exception.get('outcome_check')))
        limited = valid and exception.get('kind') in ('records', 'source_limits', 'user_scope')
        central = next((p for p in charts if p.get('id') == exception.get('central_panel_id')), None) if isinstance(exception, dict) else None
        space = (valid and exception.get('kind') == 'complexity' and central is not None and
                 meaningful(exception.get('space_requirement')))
        four = valid and exception.get('kind') == 'content_readability' and n == 4
        if n < 5 and not (limited or four or (n == 3 and space)):
            emit('ANALYTICAL_COVERAGE', page.get('name', 'page'),
                 'Start with five complementary charts. Four needs a content/readability rationale; three needs an identified central view with a substantive space requirement. Record/source/user scope exceptions need evidence and an outcome check. Do not add filler.')
        for panel in page.get('panels', []):
            where = f"{page.get('name', 'page')} / {panel.get('id', 'panel')}"
            if panel.get('kind') == 'bar' and panel.get('w', 0) > .3 * plan.get('width', 1):
                if not scoped_exception(panel.get('width_exception')):
                    emit('WIDE_BAR', where, 'Whole horizontal-bar panel exceeds 30% of page width. Narrow it or supply width_exception: need, narrower_inadequacy, outcome_check. Long labels/grid fit alone are insufficient.')
            review = panel.get('configuration_review') or {}
            if not isinstance(review, dict):
                continue
            native = str(panel.get('product', '')).lower().startswith('native')
            if not native and panel.get('kind') not in ('kpi', 'table'):
                hierarchy = review.get('hierarchy_review')
                if (not isinstance(hierarchy, dict) or hierarchy.get('status') not in ('implemented', 'single_level', 'unsupported') or
                        not meaningful(hierarchy.get('evidence'))):
                    emit('HIERARCHY_REVIEW', where, 'Inspect source levels and exact-product capability; record hierarchy_review status implemented/single_level/unsupported and evidence. Do not fabricate levels.')
                elif hierarchy['status'] == 'implemented' and len(panel.get('hierarchy', [])) < 2:
                    emit('HIERARCHY_CUE', where, 'Implemented hierarchy needs at least two ordered levels in the proposal; actual bindings and interaction outcomes are checked separately.')
            comparison = review.get('comparison_decision') or {}
            if isinstance(comparison, dict) and comparison.get('basis') == 'delegated' and not (
                    meaningful(review.get('delegation_scope')) and meaningful(review.get('delegation_instruction'))):
                emit('UNSCOPED_COMPARISON_DELEGATION', where, 'A delegated comparison decision needs the actual configuration-specific delegation scope and instruction; generic report authority is insufficient.')
            actual_target = 'actual_target' in (panel.get('analysis') or {}).get('relationships', [])
            if actual_target:
                if (not isinstance(comparison, dict) or not all(meaningful(comparison.get(k)) for k in
                        ('target_configuration', 'comparability', 'evidence', 'treatment'))):
                    emit('TARGET_ACTUAL_DECISION', where, 'Evaluate supported target/reference configurations and illustrated column target-vs-actual choices before layout. Record target_configuration, comparability (units, period, cohort), treatment and evidence.')
                elif 'line' in comparison['treatment'].lower() and not meaningful(comparison.get('line_reason')):
                    emit('TARGET_ACTUAL_LINE', where, 'A line treatment for supplied actual/plan measures needs an analytical reason after evaluating supported column target/reference alternatives.')
            if panel.get('kind') == 'donut' and panel.get('category_identification') == 'legend':
                if not meaningful(review.get('legend_exception')):
                    emit('DONUT_LEGEND_EXCEPTION', where, 'Default to outside category names, values and percentages with no category legend. A legend needs an explicit request or demonstrated accessibility/readability/member-access need.')
    return findings


def required_outcomes(plan):
    """Stable outcome IDs; observations belong in task-owned acceptance JSON."""
    result = []
    for page in (plan or {}).get('pages', []):
        page_id = page.get('name', 'page')
        result.append(dict(id=f'{page_id}/composition', outcome='Saved whole-page review: useful coverage, no omitted analysis or unnecessarily large panels, compact complete KPI compositions including context/backgrounds; inspect intended-size readability.'))
        result.append(dict(id=f'{page_id}/typography', outcome='Separate saved whole-page typography review: compare titles, categories, axes, values, legends and toolbar at intended viewing size; record viewport, roles_reviewed and reviewed_fingerprint from saved-report review.'))
        for p in page.get('panels', []):
            pid = p.get('id', '')
            if p.get('kind') == 'time' or str(p.get('product', '')).lower() in ('timeline', 'timeseries', 'line'):
                result.append(dict(id=f'{pid}/series-treatment', outcome='Verify saved temporal/ordered-series treatment after save/reopen, including effective inheritance and visible area shading for an eligible single series; record the scoped reason for a deliberate alternative.'))
            if p.get('width_exception'):
                result.append(dict(id=f'{pid}/width', outcome=p['width_exception'].get('outcome_check', 'Inspect wide-bar exception in saved render.')))
            if p.get('kind') == 'donut':
                result.append(dict(id=f'{pid}/labels', outcome='Saved slice category/value/percentage visibility, no duplicate category legend, actual member access and any justified exception.'))
            review = p.get('configuration_review') or {}
            if (review.get('hierarchy_review') or {}).get('status') == 'implemented':
                result.append(dict(id=f'{pid}/drill', outcome='Verify saved ordered bindings/cues and representative root-to-child, filtering and reset outcomes when interaction is authorized; otherwise mark unverified.'))
            if 'actual_target' in (p.get('analysis') or {}).get('relationships', []):
                result.append(dict(id=f'{pid}/target', outcome='Verify actual/target roles and supported reference settings in saved PBIR plus rendered distinction, units, periods and cohorts.'))
    return result
