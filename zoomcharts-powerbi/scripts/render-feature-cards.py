#!/usr/bin/env python3
"""Render illustrative Filter feature cards; no packages, network or report writes."""
import argparse
import base64
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets' / 'feature-cards'


def catalog():
    data = json.loads((ASSETS / 'catalog.json').read_text(encoding='utf-8'))
    if data.get('schema_version') != 1:
        raise ValueError('Unsupported feature catalog version')
    return data['features']


def decision_stage(visual, context, mode='planning'):
    """One decision type per planning step; galleries may intentionally span types."""
    stage = context.get('decision_stage')
    if stage is not None and stage not in ('setup', 'interactions', 'layout'):
        raise ValueError('decision_stage must be setup, interactions or layout')
    if mode == 'gallery':
        return stage
    requested = context.get('features', [])
    stages = {f.get('decision_stage', 'setup') for f in catalog() if f['id'] in requested and visual in f['products']}
    if len(stages) > 1 or stage and stages and stages != {stage}:
        raise ValueError('Split setup, interactions and Graph layout choices into separate card steps')
    if stage or stages:
        return stage or next(iter(stages))
    if visual == 'graph':
        if 'categories' in context.get('available_data', []) and not context.get('category_options_settled', False):
            return 'setup'
        if not context.get('graph_scope_settled', False):
            return 'interactions'
        if context.get('graph_layout_choice_needed', False) and not context.get('graph_layout_settled', False):
            return 'layout'
        raise ValueError('Graph choices are settled; proceed to the wireframe instead of replaying options')
    return 'setup' if any(visual in f['products'] and f.get('decision_stage','setup')=='setup' for f in catalog()) else 'interactions'


def select_features(visual, context=None, mode='planning', limit=None):
    context = {} if context is None else context
    if not isinstance(context, dict):
        raise ValueError('Context must be a JSON object')
    for field in ('available_data', 'opportunities', 'features'):
        if field in context and (not isinstance(context[field], list) or
                                 any(not isinstance(x, str) for x in context[field])):
            raise ValueError(f'{field} must be a list of strings')
    if 'question' in context and not isinstance(context['question'], str):
        raise ValueError('question must be text')
    if 'report_idea' in context and not isinstance(context['report_idea'], str):
        raise ValueError('report_idea must be text')
    all_features = catalog()
    products = {p for f in all_features for p in f['products']}
    if visual not in products:
        raise ValueError(f'Unknown Filter product: {visual}')
    candidates = [f.copy() for f in all_features if visual in f['products']]
    for f in candidates:
        f.update(f.pop('product_overrides', {}).get(visual, {}))
    base_needs = json.loads((ASSETS / 'catalog.json').read_text(encoding='utf-8'))['base_needs'][visual]
    for f in candidates:
        f['needs'] = list(dict.fromkeys(base_needs + f['needs']))
    requested = context.get('features', [])
    stage = decision_stage(visual, context, mode)
    if stage:
        candidates = [f for f in candidates if f.get('decision_stage', 'setup') == stage]
    for flag in ('category_options_settled', 'graph_scope_settled', 'graph_layout_choice_needed', 'graph_layout_settled'):
        if flag in context and not isinstance(context[flag], bool):
            raise ValueError(flag + ' must be boolean')
    category_pair = (visual == 'map' and mode == 'planning' and stage == 'setup' and
                     'categories' in context.get('available_data', []) and
                     not context.get('category_options_settled', False))
    if category_pair and requested:
        requested = list(dict.fromkeys([*requested, 'map-category-colors', 'map-category-icons']))
    graph_choices = []
    if visual == 'graph' and mode == 'planning':
        if stage == 'interactions' and not context.get('graph_scope_settled', False):
            graph_choices += ['graph-full', 'graph-focus']
        if stage == 'setup' and 'categories' in context.get('available_data', []) and not context.get('category_options_settled', False):
            graph_choices += ['graph-group-colors', 'graph-group-shapes', 'graph-group-images']
        if stage == 'layout' and not context.get('graph_layout_settled', False):
            graph_choices += ['graph-layout-dynamic', 'graph-layout-radial', 'graph-layout-hierarchy', 'graph-layout-big-data', 'graph-layout-static']
        if requested:
            requested = list(dict.fromkeys([*requested, *graph_choices]))
        else:
            # General Graph planning is scope/group selection, not an org-chart gallery.
            candidates = [f for f in candidates if f['id'] in graph_choices]
            if not candidates:
                raise ValueError('Graph scope and group choices are settled; proceed to the wireframe instead of replaying options.')
    valid_ids = {f['id'] for f in candidates}
    if set(requested) - valid_ids:
        raise ValueError('Feature not cataloged for this product: ' + ', '.join(sorted(set(requested) - valid_ids)))
    overrides = context.get('configurations', {})
    if not isinstance(overrides, dict) or set(overrides) - valid_ids:
        raise ValueError('configurations must map this product\'s feature IDs to contextual text')
    text_fields = {'title', 'description', 'benefit', 'exploration', 'readiness_note', 'tradeoff', 'enrichment_note'}
    for feature_id, values in overrides.items():
        if not isinstance(values, dict) or set(values) - (text_fields | {'recommended'}):
            raise ValueError('Unsupported contextual configuration fields')
        if any(not isinstance(value, str) or not value.strip() for key, value in values.items() if key in text_fields):
            raise ValueError('Configuration text must be non-empty')
        if 'recommended' in values and not isinstance(values['recommended'], bool):
            raise ValueError('recommended must be boolean')
        next(f for f in candidates if f['id'] == feature_id).update(values)
    known_tokens = {token for f in all_features for token in f['needs']} | {token for needs in json.loads((ASSETS / 'catalog.json').read_text(encoding='utf-8'))['base_needs'].values() for token in needs}
    if 'available_data' in context and set(context['available_data']) - known_tokens:
        raise ValueError('Unknown available_data token; use --list to inspect prerequisites')
    available = set(context['available_data']) if 'available_data' in context else None
    interests = set(context.get('opportunities', []))
    for f in candidates:
        f['missing'] = sorted(set(f['needs']) - available) if available is not None else []
        f['readiness'] = 'unknown' if available is None else ('needs_data' if f['missing'] else 'ready')
        f['score'] = (20 if f['readiness'] == 'ready' else 0) + 5 * len(interests.intersection(f['tags']))
    if not requested:
        candidates = [f for f in candidates if not f.get('omit_from_default', False)]
    if requested:
        by_id = {f['id']: f for f in candidates}
        candidates = [by_id[x] for x in dict.fromkeys(requested)]
    elif mode == 'planning':
        candidates.sort(key=lambda f: -f['score'])
    else:
        candidates.sort(key=lambda f: (f.get('gallery_order',100), f['group'], f['title']))
    count = limit if limit is not None else (len(candidates) if requested or mode == 'gallery' else 4)
    if not 1 <= count <= 30:
        raise ValueError('limit must be between 1 and 30')
    selected = candidates[:count]
    if category_pair:
        # Preserve relevant identity options even when a rank/limit would omit missing images.
        for feature_id in ('map-category-colors', 'map-category-icons'):
            if not any(f['id'] == feature_id for f in selected):
                selected.append(next(f for f in candidates if f['id'] == feature_id))
    for feature_id in graph_choices:
        if not any(f['id'] == feature_id for f in selected):
            selected.append(next(f for f in candidates if f['id'] == feature_id))
    return selected


def preview_context(context):
    """Small representative inputs, never inferred business facts or arbitrary HTML."""
    preview = context.get('preview_data', {})
    if not isinstance(preview, dict) or set(preview) - {'unit', 'scope', 'locations', 'radius_km', 'category_labels', 'rows', 'graph_group_labels', 'graph_node_labels', 'graph_images', 'series_labels', 'reference_values', 'secondary_values', 'secondary_unit', 'secondary_axis'}:
        raise ValueError('Unsupported preview_data fields')
    for key, count in [('series_labels', 2), ('graph_group_labels', 2), ('graph_node_labels', 6), ('graph_images', 2)]:
        if key not in preview:
            continue
        values = preview[key]
        if not isinstance(values, list) or len(values) != count or any(not isinstance(x, str) or not x.strip() for x in values):
            raise ValueError(f'preview_data.{key} needs {count} nonempty strings')
        if key == 'graph_images':
            import re
            for value in values:
                if not re.fullmatch(r'data:image/(?:png|jpeg|webp);base64,[A-Za-z0-9+/]+={0,2}', value):
                    raise ValueError('Graph preview images must be embedded raster data URLs')
    for key in ('unit', 'scope', 'secondary_unit'):
        if key in preview and (not isinstance(preview[key], str) or not preview[key].strip()):
            raise ValueError(f'preview_data.{key} must be non-empty text')
    if 'radius_km' in preview:
        # Bundled projected contours represent exactly this distance.
        if preview['radius_km'] != 80:
            raise ValueError('Bundled contours represent 80 km; supply verified projected geometry for other distances')
    if 'locations' in preview:
        rows = preview['locations']
        if not isinstance(rows, list) or len(rows) != 3:
            raise ValueError('Bundled geography needs three representative locations in its existing order')
        expected=json.loads((ASSETS/'baltic-map.json').read_text(encoding='utf-8'))['cities']
        for row, city in zip(rows,expected):
            if not isinstance(row, dict) or set(row) != {'name', 'value'} or not isinstance(row['name'], str) or not row['name'].strip():
                raise ValueError('Preview locations need name and value')
            if row['name']!=city['name']:
                raise ValueError('Bundled projected locations must keep their actual city names')
            import math
            if isinstance(row['value'], bool) or not isinstance(row['value'], (int, float)) or not math.isfinite(row['value']) or row['value'] < 0:
                raise ValueError('Preview values must be finite and nonnegative')
    if 'category_labels' in preview:
        labels = preview['category_labels']
        if not isinstance(labels, list) or len(labels) != 3 or any(not isinstance(x, str) or not x.strip() for x in labels):
            raise ValueError('Provide three illustrative category labels')
    if 'rows' in preview:
        import math
        rows=preview['rows']
        if not isinstance(rows,list) or not 2<=len(rows)<=4:
            raise ValueError('Provide 2-4 representative labeled rows')
        for row in rows:
            if not isinstance(row,dict) or set(row)!={'label','value'} or not isinstance(row['label'],str) or not row['label'].strip():
                raise ValueError('Representative rows need label and value')
            if isinstance(row['value'],bool) or not isinstance(row['value'],(int,float)) or not math.isfinite(row['value']) or row['value']<0:
                raise ValueError('Representative values must be finite and nonnegative')
    if preview.get('secondary_axis', 'secondary') not in ('shared', 'secondary'):
        raise ValueError('secondary_axis must be shared or secondary')
    for key in ('reference_values', 'secondary_values'):
        if key not in preview:
            continue
        import math
        values = preview[key]
        if not isinstance(values, list) or len(values) != len(preview.get('rows', [0]*4)) or any(isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x) or x < 0 for x in values):
            raise ValueError(f'{key} must match row count with finite nonnegative values')
    return preview


def render(visual, context=None, mode='planning', limit=None):
    context = {} if context is None else context
    features = select_features(visual, context, mode, limit)
    preview = preview_context(context)
    if any(f['preview'] == 'conditional' for f in features) and 'rows' in preview and 'reference_values' not in preview:
        raise ValueError('Conditional previews with supplied rows need matching reference_values; do not infer targets')
    data = {'visual': visual, 'question': context.get('question', ''), 'features': features,
            'decision_stage': decision_stage(visual, context, mode), 'mode': mode,
            'report_idea': context.get('report_idea', ''), 'preview_data': preview}
    if any(f['preview'].startswith('map-') for f in features):
        data['map'] = json.loads((ASSETS / 'baltic-map.json').read_text(encoding='utf-8'))
    if visual in ('map', 'shape-map') and not any(key in preview for key in ('locations', 'radius_km')):
        data['western_europe'] = json.loads((ASSETS / 'western-europe-map.json').read_text(encoding='utf-8'))
        if visual == 'map':
            data['france_regions'] = json.loads((ASSETS / 'france-regions.json').read_text(encoding='utf-8'))
    if any(f['preview'] in ('graph-group-images', 'graph-card') for f in features):
        data['graph_images'] = data['preview_data'].get('graph_images') or ['data:image/png;base64,' + base64.b64encode(
            (ROOT/'assets/examples/graph'/name).read_bytes()).decode('ascii')
            for name in ('source-factory.png','synthetic-avatar.png')]
        if any(f['preview'] == 'graph-card' for f in features):
            data['person_card_image'] = data['graph_images'][1]
    if any(f['preview'] == 'network-images' for f in features):
        data['network_images'] = ['data:image/png;base64,' + base64.b64encode(
            (ROOT / name).read_bytes()).decode('ascii') for name in (
                'assets/examples/graph/source-factory.png',
                'assets/examples/network/team-icon.png',
                'assets/examples/graph/synthetic-avatar.png')]
    if any(f['preview'] == 'additional-auras' for f in features) and 'western_europe' not in data:
        data['additional_geography'] = json.loads((ASSETS / 'western-europe-map.json').read_text(encoding='utf-8'))
    # Untrusted question text remains data; never allow script-element termination.
    payload = json.dumps(data, ensure_ascii=True).replace('&', '\\u0026').replace('<', '\\u003c').replace('>', '\\u003e')
    template = (ASSETS / 'gallery.html').read_text(encoding='utf-8')
    sketches = (ASSETS / 'extended-sketches.js').read_text(encoding='utf-8')
    round_sketches = (ASSETS / 'round-sketches.js').read_text(encoding='utf-8')
    pie_sketches = (ASSETS / 'pie-sketches.js').read_text(encoding='utf-8')
    combo_sketches = (ASSETS / 'combo-sketches.js').read_text(encoding='utf-8')
    point_sketches = (ASSETS / 'point-sketches.js').read_text(encoding='utf-8')
    graph_sketches = (ASSETS / 'graph-sketches.js').read_text(encoding='utf-8')
    map_sketches = (ASSETS / 'map-sketches.js').read_text(encoding='utf-8')
    waterfall_sketches = (ASSETS / 'waterfall-sketches.js').read_text(encoding='utf-8')
    timeline_sketches = (ASSETS / 'timeline-sketches.js').read_text(encoding='utf-8')
    network_sketches = (ASSETS / 'network-sketches.js').read_text(encoding='utf-8')
    additional_sketches = (ASSETS / 'additional-sketches.js').read_text(encoding='utf-8')
    style = (ASSETS / 'gallery.css').read_text(encoding='utf-8')
    return template.replace('__FEATURE_CARD_DATA__', payload).replace('__FEATURE_CARD_SKETCHES__', sketches).replace('__ROUND_FEATURE_SKETCHES__', round_sketches).replace('__PIE_FEATURE_SKETCHES__', pie_sketches).replace('__COMBO_FEATURE_SKETCHES__', combo_sketches).replace('__POINT_FEATURE_SKETCHES__', point_sketches).replace('__GRAPH_FEATURE_SKETCHES__', graph_sketches).replace('__MAP_FEATURE_SKETCHES__', map_sketches).replace('__WATERFALL_FEATURE_SKETCHES__', waterfall_sketches).replace('__TIMELINE_FEATURE_SKETCHES__', timeline_sketches).replace('__NETWORK_FEATURE_SKETCHES__', network_sketches).replace('__ADDITIONAL_FEATURE_SKETCHES__', additional_sketches).replace('__FEATURE_CARD_STYLE__', style)


def standalone(content):
    """Wrap a preview for direct browser use; keep embedded output unchanged by default."""
    return ('<!doctype html>\n<html lang="en"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            '<title>ZoomCharts report planning</title></head><body>\n'
            + content + '\n</body></html>\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--visual', required=True)
    parser.add_argument('--mode', choices=['planning', 'gallery'], default='planning')
    parser.add_argument('--context', type=Path)
    parser.add_argument('--limit', type=int)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--list', action='store_true')
    parser.add_argument('--standalone', action='store_true', help='Wrap HTML with UTF-8 and viewport metadata for a browser preview')
    args = parser.parse_args()
    try:
        context = json.loads(args.context.read_text(encoding='utf-8-sig')) if args.context else {}
        if args.list:
            print(json.dumps(select_features(args.visual, mode='gallery'), ensure_ascii=True, indent=2))
            return
        if not args.output:
            parser.error('--output is required unless --list is used')
        content = render(args.visual, context, args.mode, args.limit)
        if args.standalone:
            content = standalone(content)
        if args.output.exists():
            raise ValueError('Output already exists; choose a new task-owned path to preserve prior previews')
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(content, encoding='utf-8')
        print(json.dumps({'output': str(args.output.resolve()), 'visual': args.visual,
                          'cards': len(select_features(args.visual, context, args.mode, args.limit)),
                          'evidence': 'Illustrative preview only; not an authored or verified Power BI visual.'}))
    except (ValueError, OSError, KeyError) as error:
        parser.error(str(error))


if __name__ == '__main__':
    main()
