"""Shared, portable default decisions for planning, presets and saved review.

Records establish declared provenance and consistency, not the truth of a quote,
source semantics, rendered appearance or permission to operate a report.
"""
import copy
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RULE = 'single-unsplit-series-area-v1'
PRODUCTS = ('timeline', 'timeseries', 'line')


def text(value):
    return isinstance(value, str) and bool(value.strip())


def product(value):
    key = re.sub(r'[^a-z0-9]', '', str(value).lower())
    for slug in PRODUCTS:
        preset = json.loads((ROOT / 'assets/presets' / (slug + '-standard.json')).read_text(encoding='utf-8-sig'))
        aliases = (slug, slug + ' Filter', slug + ' PRO', 'ZoomCharts ' + slug,
                   'ZoomCharts ' + slug + ' Filter', 'ZoomCharts ' + slug + ' PRO',
                   'Drill Down ' + slug + ' PRO', 'ZoomCharts Drill Down ' + slug + ' PRO',
                   'Drill Down ' + slug + ' PRO Filter', 'ZoomCharts Drill Down ' + slug + ' PRO Filter',
                   preset['visualType'], preset['visualType'] + '_OrgStore')
        if any(re.sub(r'[^a-z0-9]', '', alias.lower()) == key for alias in aliases):
            return slug
    return None


def facts(slug, series_count, category_split=False, comparison=False, stacked=False):
    return dict(product=slug, series_count=series_count, category_split=category_split,
                comparison=comparison, stacked=stacked)


def eligible(context):
    return (context.get('product') in PRODUCTS and context.get('series_count') == 1
            and not any(context.get(k) for k in ('category_split', 'comparison', 'stacked')))


def validate_exception(decision, treatment=None):
    if not isinstance(decision, dict):
        raise ValueError('A non-default treatment needs a scoped series_treatment_decision with independent source evidence.')
    if decision.get('treatment') not in ('area', 'line', 'columns', 'referenceLine'):
        raise ValueError('Exception treatment must name the actual supported series treatment.')
    if treatment is not None and decision['treatment'] != treatment:
        raise ValueError('Exception treatment does not match the proposed/effective treatment.')
    if not all(text(decision.get(k)) for k in ('scope', 'evidence')):
        raise ValueError('Exception needs nonempty scope and evidence.')
    source = decision.get('source')
    kinds = {'user_selected': 'user_instruction', 'preserve_existing': 'existing_artifact',
             'analytical': 'observed_constraint'}
    if (not isinstance(source, dict) or decision.get('basis') not in kinds
            or source.get('kind') != kinds[decision['basis']] or not text(source.get('reference'))):
        raise ValueError('Exception source must identify a user instruction, independently existing artifact, or observed constraint; an agent plan/approval is not authority.')
    if decision['basis'] == 'user_selected' and not text(source.get('instruction')):
        raise ValueError('User exception needs the actual treatment-specific instruction, not general wireframe approval.')
    if decision['basis'] == 'preserve_existing' and source.get('predates_task') is not True:
        raise ValueError('Preservation applies only to an artifact that predates this task, not the agent-generated plan or draft.')
    if decision['basis'] == 'analytical' and not all(text(source.get(k)) for k in ('observation', 'default_inadequacy')):
        raise ValueError('Analytical exception needs an observed constraint and why the default cannot meet it; preference alone is insufficient.')
    return copy.deepcopy(decision)


def resolve(context, decision=None):
    if not eligible(context):
        return None
    if decision is not None:
        validate_exception(decision)
    return dict(rule_id=RULE, facts=copy.deepcopy(context), default_treatment='area',
                resolved_treatment=decision['treatment'] if decision else 'area',
                exception=copy.deepcopy(decision))


def panel_facts(panel):
    slug = product(panel.get('visual')) or product(panel.get('product'))
    if not slug or panel.get('kind') not in ('time', 'cartesian'):
        return None
    analysis = panel.get('analysis') or {}
    series = panel.get('series') or []
    comparison = bool(panel.get('comparison')) and bool(panel.get('data')) and all(
        'reference_value' in row for row in panel['data'])
    return facts(slug, len(series) if series else 1,
                 bool(analysis.get('category_field')), comparison,
                 analysis.get('series_profile') == 'stacked')


def panel_treatment(panel):
    series = panel.get('series') or []
    value = series[0].get('type') if panel.get('kind') == 'cartesian' and len(series) == 1 else panel.get('treatment', 'area')
    return 'columns' if value == 'column' else value


def panel_resolution(panel, require_record=True):
    slug = product(panel.get('visual')) or product(panel.get('product'))
    if slug and panel.get('kind') not in ('time', 'cartesian') and not panel.get('fallback'):
        raise ValueError('A temporal/ordered-series product needs a time/cartesian sketch or an explicit defining-feature fallback.')
    context = panel_facts(panel)
    if context is None or not eligible(context):
        if (panel.get('configuration_review') or {}).get('default_resolution') is not None:
            raise ValueError('Stale default resolution: product/series/split/comparison/stack context changed. Reassess the sketch and remove the inapplicable record deliberately.')
        return None
    review = panel.get('configuration_review') or {}
    decision = review.get('series_treatment_decision')
    if decision is not None:
        validate_exception(decision)
        if decision.get('scope') != panel.get('id'):
            raise ValueError('Exception scope must equal this panel id; copy shared user evidence into each actually affected scope.')
    expected = resolve(context, review.get('series_treatment_decision'))
    if panel_treatment(panel) != expected['resolved_treatment']:
        raise ValueError('Proposed treatment differs from the resolved default/exception. Use area or record an independently evidenced scoped exception.')
    if require_record and review.get('default_resolution') != expected:
        raise ValueError('Missing or stale default_resolution. Run resolve-defaults.py before the first wireframe; do not promote the draft into authority.')
    return expected


def resolve_plan(plan):
    result = copy.deepcopy(plan)
    for page in result.get('pages', []):
        for panel in page.get('panels', []):
            context = panel_facts(panel)
            if context is None or not eligible(context):
                if (panel.get('configuration_review') or {}).get('default_resolution') is not None:
                    raise ValueError('Existing default resolution no longer applies to the planned context; reassess before resolving.')
                continue
            review = panel.setdefault('configuration_review', {})
            decision = review.get('series_treatment_decision')
            if decision is not None:
                validate_exception(decision)
                if decision.get('scope') != panel.get('id'):
                    raise ValueError('Exception scope must equal its panel id.')
            resolution = resolve(context, review.get('series_treatment_decision'))
            # Missing treatments receive defaults; conflicting authored choices
            # must be reconciled, rather than silently called user selections.
            explicit = panel.get('treatment') if panel.get('kind') == 'time' else (panel.get('series') or [{}])[0].get('type')
            if explicit is not None and panel_treatment(panel) != resolution['resolved_treatment']:
                raise ValueError(f"{page.get('name')}/{panel.get('id')}: unsupported default deviation; remove the authored treatment or supply actual exception evidence.")
            if panel.get('kind') == 'time':
                panel['treatment'] = resolution['resolved_treatment']
            else:
                panel['series'][0]['type'] = 'column' if resolution['resolved_treatment'] == 'columns' else resolution['resolved_treatment']
            review['default_resolution'] = resolution
    return result
