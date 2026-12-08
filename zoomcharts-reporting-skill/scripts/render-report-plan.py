#!/usr/bin/env python3
"""Render configuration options or a wireframe as separate planning stages."""
import argparse
import importlib.util
import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
checks_spec = importlib.util.spec_from_file_location('planning_checks', ROOT / 'scripts/planning_checks.py')
planning = importlib.util.module_from_spec(checks_spec)
checks_spec.loader.exec_module(planning)
spec = importlib.util.spec_from_file_location('feature_cards', ROOT / 'scripts/render-feature-cards.py')
cards = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cards)


def number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def validate_format(value):
    if not isinstance(value, dict) or set(value) - {'decimals', 'scale', 'prefix', 'suffix'}:
        raise ValueError('number_format accepts decimals, scale, prefix and suffix')
    if 'decimals' in value and (type(value['decimals']) is not int or not 0 <= value['decimals'] <= 6):
        raise ValueError('decimals must be an integer from 0 to 6')
    if 'scale' in value and (not number(value['scale']) or value['scale'] <= 0):
        raise ValueError('scale must be positive and finite')
    if any(not isinstance(value[k], str) for k in ('prefix', 'suffix') if k in value):
        raise ValueError('prefix and suffix must be text')


def validate(plan, stage='wireframe'):
    if not isinstance(plan, dict):
        raise ValueError('Plan must be an object')
    if stage not in ('options', 'wireframe'):
        raise ValueError('Stage must be options or wireframe')
    if stage == 'options':
        groups = plan.get('configuration_groups')
        if not isinstance(groups, list) or not groups:
            raise ValueError('Options stage needs configuration groups; omit this stage when no choice is needed')
        if len(groups) != 1:
            raise ValueError('Present one configuration decision per turn, even within the same stage; wait for its answer before the next group')
        stages = set()
        for group in groups:
            if not isinstance(group, dict) or not isinstance(group.get('visual'), str):
                raise ValueError('Configuration group needs a visual')
            context = group.get('context')
            if not isinstance(context, dict) or not context.get('features'):
                raise ValueError('Select explicit relevant features for each options group')
            cards.select_features(group['visual'], context)
            stages.add(cards.decision_stage(group['visual'], context))
        if len(stages) > 1:
            raise ValueError('Present setup, interactions and Graph layout in separate card steps')
        return plan
    for key in ('width', 'height'):
        if not number(plan.get(key)) or plan[key] <= 0:
            raise ValueError('Canvas dimensions must be positive finite numbers')
    if not isinstance(plan.get('pages'), list) or not plan['pages']:
        raise ValueError('Plan needs pages')
    for key in ('footer_note', 'data_note'):
        if key in plan and not isinstance(plan[key], str):
            raise ValueError('Footer information must be text')
    for choice in plan.get('selected_configurations', []):
        if not isinstance(choice, dict) or not choice.get('id') or not choice.get('choice') or not choice.get('panel_ids') or not choice.get('required_features'):
            raise ValueError('Selected configurations need id, choice, panel_ids and required_features')
    for page in plan['pages']:
        if not isinstance(page, dict) or not isinstance(page.get('name'), str) or not page['name'].strip():
            raise ValueError('Every page needs a name')
        if 'footer_note' in page and not isinstance(page['footer_note'], str):
            raise ValueError('Footer information must be text')
        if not isinstance(page.get('panels'), list) or not page['panels']:
            raise ValueError('Every page needs populated panels')
        controls=page.get('controls',plan.get('controls',[]))
        if not isinstance(controls,list):raise ValueError('Controls must be a list')
        for control in controls:
            if not isinstance(control,dict) or not control.get('label') or not all(number(control.get(k)) for k in ('x','y','w','h')):
                raise ValueError('Controls need a label and finite x/y/w/h geometry')
            if min(control['x'],control['y'])<0 or min(control['w'],control['h'])<=0 or control['x']+control['w']>plan['width'] or control['y']+control['h']>plan['height']:
                raise ValueError('Control outside canvas')
        for i,a in enumerate(controls):
            for b in controls[:i]:
                if a['x']<b['x']+b['w'] and a['x']+a['w']>b['x'] and a['y']<b['y']+b['h'] and a['y']+a['h']>b['y']:
                    raise ValueError('Overlapping controls')
        prior = []
        for panel in page['panels']:
            if not isinstance(panel, dict):
                raise ValueError('Panel must be an object')
            for key in ('info', 'subtitle'):
                if key in panel and not isinstance(panel[key], str):
                    raise ValueError('Panel explanatory info must be text')
            if panel.get('treatment') == 'overlap':
                comparison = panel.get('comparison', {})
                if panel.get('kind') not in ('time','bar') or not isinstance(comparison, dict) or not all(isinstance(comparison.get(k), str) and comparison[k].strip() for k in ('label', 'actual_label')):
                    raise ValueError('Overlap needs a time or bar panel and comparison label/actual_label')
                if not panel.get('data') or any(not isinstance(d, dict) or not number(d.get('reference_value')) or d['reference_value'] < 0 for d in panel['data']):
                    raise ValueError('Overlap needs finite nonnegative reference_value for every row')
            if panel.get('kind')=='kpi':
                for key in ('context','comparison_text'):
                    if key in panel and (not isinstance(panel[key],str) or not panel[key].strip()):
                        raise ValueError('KPI context/comparison_text must be nonempty text')
                if 'progress' in panel and (not number(panel['progress']) or not 0<=panel['progress']<=1):
                    raise ValueError('KPI progress must be a finite fraction from 0 to 1; retain true attainment in comparison text')
                if 'sparkline' in panel and (not isinstance(panel['sparkline'],list) or len(panel['sparkline'])<2 or not all(number(v) for v in panel['sparkline'])):
                    raise ValueError('KPI sparkline needs at least two finite numbers')
                if 'progress' in panel and 'sparkline' in panel:
                    raise ValueError('Use one compact KPI cue: progress or sparkline')
            if 'number_format' in panel:
                validate_format(panel['number_format'])
            for axis in ('x_axis', 'y_axis'):
                if 'number_format' in panel.get(axis, {}):
                    validate_format(panel[axis]['number_format'])
            if isinstance(panel.get('axes'), dict):
                for axis in panel['axes'].values():
                    if isinstance(axis, dict) and 'number_format' in axis:
                        validate_format(axis['number_format'])
            if 'percentage_decimals' in panel and (type(panel['percentage_decimals']) is not int or not 0 <= panel['percentage_decimals'] <= 6):
                raise ValueError('percentage_decimals must be an integer from 0 to 6')
            if panel.get('label_layout', 'list') not in ('list', 'outside'):
                raise ValueError('label_layout must be list or outside')
            if 'column_formats' in panel:
                if not isinstance(panel['column_formats'], list) or len(panel['column_formats']) != len(panel.get('columns', [])):
                    raise ValueError('column_formats must match columns')
                for value in panel['column_formats']:
                    validate_format(value)
            for key in ('title', 'product', 'unit'):
                if not isinstance(panel.get(key), str) or not panel[key].strip():
                    raise ValueError('Every panel needs title, product and unit')
            if panel['title'].strip().isdigit() or str(panel.get('short_title', '')).strip().isdigit():
                raise ValueError('Panel titles must communicate meaning, not only numbers')
            if panel.get('kind') not in ('bar', 'donut', 'time', 'cartesian', 'map', 'scatter', 'graph', 'kpi', 'table'):
                raise ValueError('Unknown chart sketch kind')
            if not all(number(panel.get(k)) for k in ('x', 'y', 'w', 'h')):
                raise ValueError('Panel geometry must be finite')
            x, y, w, h = (panel[k] for k in ('x', 'y', 'w', 'h'))
            if min(x, y) < 0 or min(w, h) <= 0 or x+w > plan['width'] or y+h > plan['height']:
                raise ValueError('Panel outside canvas')
            for a, b, c, d in prior:
                if x < a+c and x+w > a and y < b+d and y+h > b:
                    raise ValueError('Overlapping panels')
            prior.append((x, y, w, h))
            if any(x<c['x']+c['w'] and x+w>c['x'] and y<c['y']+c['h'] and y+h>c['y'] for c in controls):
                raise ValueError('Control overlaps chart panel')
            if panel.get('legend'):
                if panel['kind']!='map' or not isinstance(panel['legend'],list):raise ValueError('Generated legends belong to Map panels')
                for item in panel['legend']:
                    if not isinstance(item,dict) or not item.get('label') or (not item.get('image') and not re.fullmatch(r'#[0-9a-fA-F]{6}',item.get('color',''))) or item.get('shape','circle') not in ('circle','square','triangle'):
                        raise ValueError('Map legend needs labels, RGB colors and supported symbols')
                    if item.get('image') and not re.match(r'^(https://|data:image/(png|jpeg|webp);base64,)',item['image']):
                        raise ValueError('Map legend images need HTTPS or a raster data URL')
            if panel['kind'] == 'map':
                if panel.get('illustrative') is not True:
                    raise ValueError('Bundled map sketch must be explicitly illustrative')
                if panel.get('configuration') not in ('nodes', 'reach', 'composition', 'category-colors', 'category-icons'):
                    raise ValueError('Map sketch needs a supported configuration')
                if (panel['configuration'] in ('category-colors','category-icons','composition') or set(panel.get('features',[])) & {'category-colors','category-icons'}) and not panel.get('legend'):
                    raise ValueError('Category-styled Map needs a generated legend matching its symbols')
                if 'preview_data' in panel:
                    cards.preview_context({'preview_data': panel['preview_data']})
            elif panel['kind']=='graph':
                if panel.get('node_type', 'symbol') not in ('symbol', 'card'):
                    raise ValueError('Graph sketch node_type must be symbol or card')
                nodes, links = panel.get('nodes'), panel.get('links')
                if panel.get('illustrative') is not True or not isinstance(nodes, list) or not nodes or not isinstance(links, list):
                    raise ValueError('Graph sketch needs illustrative:true, labelled nodes and explicit links')
                ids = set()
                for node in nodes:
                    if not isinstance(node, dict) or not isinstance(node.get('id'), str) or not node['id'] or node['id'] in ids:
                        raise ValueError('Graph sketch needs unique stable node IDs')
                    ids.add(node['id'])
                    if 'role' in node and (not isinstance(node['role'], str) or not node['role'].strip()):
                        raise ValueError('Graph Card role must be nonempty text')
                    if 'child_count' in node and (type(node['child_count']) is not int or node['child_count'] < 0):
                        raise ValueError('Graph Card child_count must be a nonnegative integer')
                    if not isinstance(node.get('label'), str) or not node['label'].strip() or not all(number(node.get(k)) and 0 <= node[k] <= 1 for k in ('x', 'y')):
                        raise ValueError('Graph nodes need readable labels and normalized x/y positions')
                    if node.get('shape', 'circle') not in ('circle', 'square', 'triangle'):
                        raise ValueError('Unsupported Graph sketch shape')
                    if 'color' in node and (not isinstance(node['color'], str) or not re.fullmatch(r'#[0-9a-fA-F]{6}', node['color'])):
                        raise ValueError('Graph node color needs RGB hex')
                    if 'image' in node and (not isinstance(node['image'], str) or not re.match(r'^data:image/(png|jpeg|webp);base64,', node['image'])):
                        raise ValueError('Graph sketch images need embedded raster data; no runtime image support is implied')
                for link in links:
                    if not isinstance(link, dict) or any(not isinstance(link.get(k), str) or link[k] not in ids for k in ('source', 'target')):
                        raise ValueError('Graph sketch links must resolve to node IDs')
            elif panel['kind']=='table' and 'columns' in panel:
                columns, rows = panel['columns'], panel.get('rows')
                if not isinstance(columns,list) or not columns or any(not isinstance(c,str) or not c.strip() for c in columns):
                    raise ValueError('Table needs column labels')
                if not isinstance(rows,list) or not rows or any(not isinstance(row,list) or len(row)!=len(columns) for row in rows):
                    raise ValueError('Table rows must match columns')
                if any(not isinstance(v,str) and not number(v) for row in rows for v in row):
                    raise ValueError('Table cells must be text or finite numbers')
            else:
                rows = panel.get('data')
                if panel['kind'] == 'donut' and panel.get('category_identification', 'slices') not in ('slices', 'legend'):
                    raise ValueError('Donut category_identification must be slices or legend')
                if not isinstance(rows, list) or not rows:
                    raise ValueError('Chart panels need labeled data, not empty placeholders')
                for row in rows:
                    if not isinstance(row, dict) or not isinstance(row.get('label'), str) or not row['label'].strip():
                        raise ValueError('Data rows need readable labels')
                    if panel['kind'] != 'cartesian' and (not number(row.get('value')) or
                            row['value'] < 0 and not (panel['kind'] == 'kpi' or panel['kind'] == 'bar' and panel.get('treatment') == 'diverging')):
                        raise ValueError('Sketch values must be finite and nonnegative; use a signed-capable representation for negative values')
                    if 'number_format' in row:
                        validate_format(row['number_format'])
                    if 'color' in row and (not isinstance(row['color'], str) or not re.fullmatch(r'#[0-9a-fA-F]{6}', row['color'])):
                        raise ValueError('Sketch member color needs RGB hex')
                    if panel['kind'] == 'scatter' and not number(row.get('x')):
                        raise ValueError('Scatter rows need finite x values')
                if panel['kind']=='scatter':
                    for axis,key in [('x_axis','x'),('y_axis','value')]:
                        bounds=panel.get(axis,{})
                        if bounds and (not isinstance(bounds,dict) or not bounds.get('title') or not all(number(bounds.get(k)) for k in ('min','max')) or bounds['min']>=bounds['max']):
                            raise ValueError('Scatter axes need title and increasing finite min/max')
                        if bounds and any(not bounds['min']<=row[key]<=bounds['max'] for row in rows):
                            raise ValueError('Scatter bounds exclude source points')
                if panel['kind'] == 'donut' and sum(r['value'] for r in rows) <= 0:
                    raise ValueError('Donut needs a positive whole')
    errors = [f['message'] for f in planning.check_plan(plan) if f['level'] == 'error']
    if errors:
        raise ValueError('; '.join(errors))
    return plan


def render(plan, stage='wireframe'):
    validate(plan, stage)
    if stage == 'options':
        return '\n'.join(cards.render(group['visual'], group['context']).replace(
            'zc-feature-gallery', f'zc-feature-gallery-{i}')
            for i, group in enumerate(plan['configuration_groups']))
    data = dict(plan)
    # Legacy combined inputs remain readable, but options never leak into a wireframe.
    data.pop('configuration_groups', None)
    data.pop('cards_skipped_by_user', None)
    if any(p['kind'] == 'map' for page in plan['pages'] for p in page['panels']):
        data['map'] = json.loads((cards.ASSETS / 'baltic-map.json').read_text(encoding='utf-8'))
    payload = json.dumps(data, ensure_ascii=True).replace('&', '\\u0026').replace('<', '\\u003c').replace('>', '\\u003e')
    result = (ROOT / 'assets/wireframes/report-plan.html').read_text(encoding='utf-8').replace('__REPORT_PLAN_DATA__', payload)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--stage', choices=['options', 'wireframe'], default='wireframe')
    parser.add_argument('--standalone', action='store_true', help='Wrap HTML with UTF-8 and viewport metadata for a browser preview')
    parser.add_argument('--plan', type=Path, required=True)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--check', action='store_true', help='Validate decisions and sketch compatibility without writing a preview')
    args = parser.parse_args()
    try:
        plan = json.loads(args.plan.read_text(encoding='utf-8-sig'))
        if args.check:
            validate(plan, args.stage)
            print(json.dumps({'stage': args.stage, 'ready': True,
                              'findings': planning.check_plan(plan) if args.stage == 'wireframe' else [],
                              'limits': 'Declared inputs only; no conversation, render or delivery verification.'}))
            return
        if args.output is None:
            raise ValueError('Provide --output to render, or --check for preflight only')
        result = render(plan, args.stage)
        if args.standalone:
            result = cards.standalone(result)
        if args.output.exists():
            raise ValueError('Output exists; use a fresh task-owned path')
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(result, encoding='utf-8')
        print(json.dumps({'output': str(args.output.resolve()), 'stage': args.stage,
                          'pages': len(plan.get('pages', [])) if args.stage == 'wireframe' else 0,
                          'findings': planning.check_plan(plan) if args.stage == 'wireframe' else [],
                          'evidence': 'Illustrative proposal only'}))
    except (ValueError, OSError, KeyError, TypeError) as error:
        parser.error(str(error))


if __name__ == '__main__':
    main()
