#!/usr/bin/env python3
"""Read-only mixed-report validation for the fourteen approved Filter visuals."""
import argparse
import importlib.util
import json
import math
from pathlib import Path
import re
from visual_catalog import SKILL, registry, resolve, read
import donut_checks
import version_coverage


def load_script(filename, name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(filename))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_snapshots(specifications):
    result = {}
    for product in registry()['visuals']:
        if product.get('capabilitiesFile'):
            result[product['id']] = read(SKILL / product['capabilitiesFile'])
    inspector = load_script('visual-metadata.py', 'zc_metadata')
    seen = set()
    for value in specifications:
        slug, sep, filename = value.partition('=')
        if not sep:
            raise ValueError('Use --metadata <slug>=<snapshot.json>.')
        product = resolve(slug)
        if product['id'] in seen:
            raise ValueError('Repeated metadata product: ' + product['id'])
        seen.add(product['id'])
        data = read(filename)
        if data.get('variant') != 'Filter' or data.get('visualId') != product['id']:
            raise ValueError('Snapshot product/variant does not match its declared scope.')
        if inspector.identify({'guid': data.get('visualGuid'), 'displayName': data.get('displayName')}) != product['id']:
            raise ValueError('Snapshot product identity mismatch.')
        if not data.get('dataRoles') or not data.get('dataViewMappings') or not data.get('visualGuid'):
            raise ValueError('Snapshot must contain GUID, roles and dataViewMappings.')
        if 'objects' not in data:
            raise ValueError('Snapshot missing objects schema.')
        result[product['id']] = data
    guids = [d['visualGuid'] for d in result.values()]
    if len(set(guids)) != len(guids):
        raise ValueError('Different products cannot share a visual GUID.')
    return result


def check_bindings(visual, cap, emit, where, metadata_exact=True):
    state = visual.get('query', {}).get('queryState', {})
    roles = {r['name']: r for r in cap['dataRoles']}
    counts = {role: len(state.get(role, {}).get('projections', [])) for role in roles}
    if not any(binding.get('projections') for binding in state.values()):
        emit('error', where, 'No populated data roles.')
    display_names = {}
    native_expressions = {}
    for role, binding in state.items():
        if role not in roles:
            emit('incomplete', where,
                 f'Role {role!r} is absent from the reference metadata; verify against the saved visual version before changing it.')
        for projection in binding.get('projections', []):
            query_ref = projection.get('queryRef')
            display_name = projection.get('displayName')
            if query_ref and display_name is not None:
                previous = display_names.setdefault(query_ref, display_name)
                if previous != display_name:
                    emit('error', where, f'{query_ref}: conflicting displayName across visual roles: {previous!r} versus {display_name!r}.')
            field = projection.get('field', {})
            native_ref = projection.get('nativeQueryRef')
            if native_ref and field:
                expression = json.dumps(field, sort_keys=True, separators=(',', ':'))
                previous = native_expressions.setdefault(native_ref, expression)
                if previous != expression:
                    emit('error', where, f'{native_ref}: nativeQueryRef is shared by different field expressions; give distinct expressions distinct native query names.')
            if not field or not projection.get('queryRef'):
                emit('error', where, f'{role}: field and sibling queryRef required.')
            if 'queryRef' in field or 'nativeQueryRef' in field:
                emit('error', where, f'{role}: query references must be siblings of field.')
            if roles.get(role, {}).get('kind') == 'Grouping' and any(k in field for k in ('Measure', 'Aggregation')):
                emit('error' if metadata_exact else 'incomplete', where, f'{role}: reference declares a Grouping role requiring a grouping column/hierarchy, not a measure expression.')
    conditions = [c for m in cap.get('dataViewMappings', []) for c in m.get('conditions', [])]
    if conditions:
        def fits(condition):
            return all(counts.get(role, 0) >= limits.get('min', 0) and
                       counts.get(role, 0) <= limits.get('max', math.inf)
                       for role, limits in condition.items())
        if not any(fits(c) for c in conditions):
            emit('error' if metadata_exact else 'incomplete', where, 'Role cardinalities do not satisfy any reference mapping condition; matching version metadata is needed to confirm a version-dependent conflict.')
    else:
        emit('incomplete', where, 'No mapping cardinality conditions supplied; evaluate dataViewMappings with base tooling.')
    # Conditional mapping limits often allow an empty visual. They do not establish
    # the documented minimum fields necessary to render meaningful data.
    display = {}
    for role, spec in roles.items():
        label = re.sub(r'[^a-z0-9]', '', spec.get('displayName', '').lower())
        display.setdefault(label, []).append(role)
    return display, counts


def check_required(slug, display, counts, emit, where, capability=None):
    exact = (capability or {}).get('bindingRequirements', {}).get('allOfAnyRoleGroups')
    if exact:
        for alternatives in exact:
            if not any(counts.get(role, 0) for role in alternatives):
                emit('error', where, 'Required initial role group is empty: ' + ', '.join(alternatives))
        return
    required = {
        'donut': [('category',), ('value', 'values')], 'pie': [('category',), ('value', 'values')],
        'combo': [('category',), ('series',)], 'combo-bar': [('category',), ('series',)],
        'line': [('category',), ('series',)], 'scatter': [('xaxis',), ('yaxis',)],
        'bubble': [('xaxis',), ('yaxis',)], 'waterfall': [('category',), ('change',)],
        'graph': [('sourcenodes', 'source'), ('targetnodes', 'target'), ('value', 'values')],
        'network': [('nodes',), ('measure',)], 'map': [('latitude',), ('longitude',)],
        'shape-map': [('latitude',), ('longitude',)],
        'timeseries': [('date',), ('series',)],
        'timeline': [('datehierarchy',), ('datevaluexaxis', 'datevalue'), ('series',)]}
    if slug not in required:
        emit('incomplete', where, 'Product display-field contract is not covered by this helper.')
        return
    for labels in required[slug]:
        matches = [role for label, roles in display.items() for role in roles
                   if label in labels or ('series' in labels and re.fullmatch(r'series\d+', label))]
        if not matches:
            emit('incomplete', where, f'Cannot resolve documented display field {labels!r} to an exact metadata role.')
        elif not any(counts.get(role, 0) for role in matches):
            emit('error', where, f'Required display field {labels!r} is empty.')


def literal(value):
    if value in ('true', 'false'):
        return value == 'true'
    if value.startswith("'") and value.endswith("'"):
        return value[1:-1].replace("''", "'")
    if re.fullmatch(r'-?\d+(?:\.\d+)?[DL]?', value):
        value = value.rstrip('DL')
        return float(value) if '.' in value else int(value)
    raise ValueError('Not a covered literal')


def formatting_schemas(visual, cap):
    """Select explicit exact-version supplements; never relabel the base snapshot."""
    schemas = dict(cap.get('objects', {}))
    raw_versions, unresolved = version_coverage.saved_versions(visual)
    saved_version = next(iter(raw_versions)) if len(raw_versions) == 1 else None
    used = []
    for extension in cap.get('objectSchemaExtensions', []):
        version = extension['sourcePackageVersion']
        if extension['visualGuid'] != cap['visualGuid']:
            continue
        # Conflicting saved version markers must not establish a supplement.
        if unresolved or len(raw_versions) > 1 or version != (saved_version or cap.get('sourcePackageVersion')):
            continue
        for group, properties in extension['objects'].items():
            if group not in schemas:
                schemas[group] = properties
                if group in visual.get('objects', {}):
                    used.append({'group': group, 'sourcePackageVersion': version,
                                 'packageSHA256': extension['packageSHA256']})
    return schemas, used


def resolve_theme_color(expression, effective_theme):
    """Resolve a covered ThemeDataColor only against an explicit effective palette.

    RGB tint/shade follows Microsoft's theme-authoring contract. Do not infer
    a built-in palette or treat a partial theme override as an effective theme.
    """
    expr = expression.get('expr', {})
    theme = expr.get('ThemeDataColor')
    if set(expr) != {'ThemeDataColor'} or not isinstance(theme, dict):
        raise ValueError('Unsupported theme-color expression.')
    if set(theme) != {'ColorId', 'Percent'}:
        raise ValueError('ThemeDataColor requires covered ColorId and Percent fields.')
    index, percent = theme['ColorId'], theme['Percent']
    if type(index) is not int or index < 0 or type(percent) not in (int, float) or not math.isfinite(percent) or not -1 <= percent <= 1:
        raise ValueError('Invalid ThemeDataColor index or tint/shade percentage.')
    palette = effective_theme.get('dataColors') if isinstance(effective_theme, dict) else None
    if not isinstance(palette, list) or index >= len(palette):
        raise ValueError('Effective theme palette is unavailable or does not cover ColorId.')
    base = palette[index]
    if not isinstance(base, str) or not re.fullmatch(r'#[0-9a-fA-F]{6}', base):
        raise ValueError('Effective palette entry is not a covered RGB hex color.')
    channels = [int(base[n:n+2], 16) for n in (1, 3, 5)]
    adjusted = [math.floor((c + (255-c)*percent if percent > 0 else c*(1+percent)) + .5) for c in channels]
    return '#' + ''.join(f'{c:02X}' for c in adjusted)


def check_formatting(visual, cap, emit, where, effective_theme=None, theme_resolutions=None, metadata_exact=None):
    if metadata_exact is None:
        metadata_exact = version_coverage.coverage(visual, cap)['status'] == 'matches_saved_marker'
    schemas, extensions = formatting_schemas(visual, cap)
    legend_type = schemas.get('legend', {}).get('displayMode', {}).get('type', {})
    inline_supported = any(option.get('value') == 'inline' for option in legend_type.get('enumeration', []))
    if cap.get('visualId') != 'donut' and inline_supported:
        objects = visual.get('objects', {})
        if donut_checks.setting(objects, 'legend', 'show') is True and donut_checks.setting(objects, 'legend', 'displayMode') != 'inline':
            emit('warning', where, 'Visible native legend should use supported inline displayMode; verify effective saved placement.')
    for group, entries in visual.get('objects', {}).items():
        schema = schemas.get(group)
        if schema is None:
            emit('incomplete', where, f'Formatting group {group!r} absent from supplied capability coverage.')
            continue
        for entry in entries:
            for prop, expression in entry.get('properties', {}).items():
                if group == 'license' and prop == 'lastVersionUsed':
                    # Internal version evidence is classified in versionCoverage;
                    # missing/malformed markers alone must not fail formatting.
                    continue
                spec = schema.get(prop)
                if spec is None:
                    emit('incomplete', f'{where}:{group}.{prop}',
                         f'Formatting property {group}.{prop} is absent from the reference metadata; verify matching metadata before removing or replacing it.')
                    continue
                if cap.get('visualId') == 'donut':
                    original_expression = expression
                    canonical = donut_checks.canonical_property(group, prop, expression)
                    canonical_raw = canonical.get('expr', {}).get('Literal', {}).get('Value') if isinstance(canonical, dict) else None
                    declared = spec.get('type', {}).get('enumeration', [])
                    if canonical != expression and any(isinstance(option.get('value'), str) and
                            canonical_raw == "'" + option['value'] + "'" for option in declared):
                        expression = canonical
                    if expression != original_expression and (group, prop) in donut_checks.OBSERVED_INSIDE_ENUMS:
                        emit('warning', f'{where}:{group}.{prop}',
                             'Observed Desktop Donut numeric enum normalized for validation only; source unchanged. '
                             'See references/shared/desktop-normalization.md; exact runtime version not inferred.')
                typ = spec.get('type', {})
                numeric_font = typ.get('formatting') == {'fontSize': True}
                text_font = typ.get('formatting') in ({'fontFamily': True}, {'formatString': True})
                solid_fill = typ == {'fill': {'solid': {'color': True}}}
                if not isinstance(expression, dict):
                    emit('error', f'{where}:{group}.{prop}', f'{group}.{prop}: formatting expression must be an object.')
                    continue
                if solid_fill:
                    # Only this declared shape is covered; dynamic color expressions
                    # still require full schema/model verification below.
                    solid = expression.get('solid')
                    if not isinstance(solid, dict) or not isinstance(solid.get('color'), dict):
                        if isinstance(expression.get('expr'), dict) and 'Literal' not in expression['expr']:
                            emit('incomplete', f'{where}:{group}.{prop}', f'{group}.{prop}: computed fill requires full schema/model verification.')
                        else:
                            emit('error' if metadata_exact else 'incomplete', f'{where}:{group}.{prop}', f'{group}.{prop}: reference expects solid.color expression.')
                        continue
                    expression = solid['color']
                raw = expression.get('expr', {}).get('Literal', {}).get('Value')
                if raw is None:
                    if solid_fill and 'ThemeDataColor' in expression.get('expr', {}):
                        try:
                            color = resolve_theme_color(expression, effective_theme)
                        except ValueError as exc:
                            emit('incomplete', f'{where}:{group}.{prop}', f'{group}.{prop}: {exc} Supply a fully resolved --effective-theme and verify the host render; source unchanged.')
                        else:
                            if theme_resolutions is not None:
                                theme_resolutions.append({'path': str(where), 'property': f'{group}.{prop}',
                                    'expression': expression['expr'], 'resolvedColor': color})
                        continue
                    emit('incomplete', f'{where}:{group}.{prop}', f'{group}.{prop}: nonliteral expression requires full schema/model verification.')
                    continue
                try:
                    value = literal(raw)
                except (ValueError, TypeError, AttributeError):
                    level = 'error' if metadata_exact and cap.get('visualId') == 'donut' else 'incomplete'
                    emit(level, f'{where}:{group}.{prop}', f'{group}.{prop}: literal encoding not covered.')
                    continue
                numeric = type(value) in (float, int) and math.isfinite(value)
                invalid = ('bool' in typ and type(value) is not bool or
                    'integer' in typ and type(value) is not int or
                    'numeric' in typ and not numeric or
                    'text' in typ and not isinstance(value, str) or
                    numeric_font and not numeric or
                    (text_font or solid_fill) and not isinstance(value, str))
                if 'enumeration' in typ:
                    options = [x['value'] for x in typ['enumeration']]
                    exact = any(type(value) is type(option) and value == option for option in options)
                    # Observed Desktop normalization of series label decimals only.
                    # Keep every other enum type-strict; never mutate source files.
                    equivalent = (not exact and numeric and
                        re.fullmatch(r'seriesValueLabels(?:Default|[0-9]+)', group) and
                        re.fullmatch(r'decimals[0-9]*', prop) and
                        any(isinstance(option, str) and
                            re.fullmatch(r'-?[0-9]+', option) and value == int(option)
                            for option in options))
                    invalid |= not (exact or equivalent)
                    if equivalent:
                        matched = next(option for option in options if isinstance(option, str) and
                                       re.fullmatch(r'-?[0-9]+', option) and value == int(option))
                        emit('warning', f'{where}:{group}.{prop}',
                             f'Desktop numeric enum representation {raw!r} matches declared string {matched!r}; source unchanged.')
                if invalid:
                    emit('error' if metadata_exact else 'incomplete', f'{where}:{group}.{prop}',
                         f'Type/enum conflicts with reference metadata for {group}.{prop}.' +
                         ('' if metadata_exact else ' Confirm with matching version metadata before changing the setting.'))
                elif not (numeric_font or text_font or solid_fill or
                          any(k in typ for k in ('bool', 'integer', 'numeric', 'text', 'enumeration'))):
                    emit('incomplete', f'{where}:{group}.{prop}', f'{group}.{prop}: complex property type requires full schema verification.')
    return extensions


def check_waterfall_styling(visual, emit, where, preset=None):
    """Flag conflicting label settings; profile checks do not accept rendered fit."""
    objects = visual.get('objects', {})
    setting = donut_checks.setting
    for suffix in ('1', '2', '4'):
        for modern, group, prop in (('show', 'series', 'valueLabelsEnabled'),
                                    ('valueLabelPosition', 'seriesValueLabels', 'valueLabelPosition'),
                                    ('displayUnit', 'seriesValueLabels', 'displayUnit'),
                                    ('decimals', 'seriesValueLabels', 'decimals')):
            current = setting(objects, 'changeTotalValueLabels', modern + suffix)
            previous = setting(objects, group + suffix, prop)
            if current is not None and previous is not None and (type(current) is not type(previous) or current != previous):
                emit('warning', where, f'Waterfall label settings conflict: changeTotalValueLabels.{modern}{suffix} and {group}{suffix}.{prop}; reconcile the intended series styling and verify rendering. No runtime precedence is inferred.')
    if preset != 'standard':
        return
    # The current authoring default covers positive-change values only. Negative
    # changes and totals require task-specific decisions, not copied placement.
    for modern, old_group, old_prop, expected in (
            ('show1', 'series1', 'valueLabelsEnabled', True),
            ('valueLabelPosition1', 'seriesValueLabels1', 'valueLabelPosition', 'outsideTop')):
        values = [setting(objects, 'changeTotalValueLabels', modern), setting(objects, old_group, old_prop)]
        explicit = [value for value in values if value is not None]
        if not explicit or any(type(value) is not type(expected) or value != expected for value in explicit):
            emit('warning', where, f'Waterfall standard styling requires {modern}={expected!r}; review an intentional adaptation or restore the label default. Schema-valid values alone do not establish styling acceptance.')


def validate(report, snapshots, preset=None, acceptance=None, allow_kpi_targets=False, allow_features=(), color_inventory=None, effective_theme=None):
    findings = []
    def emit(level, path, message):
        findings.append({'level': level, 'path': str(path), 'message': message})
    inventories = {}
    if color_inventory is not None:
        if not isinstance(color_inventory, dict) or not isinstance(color_inventory.get('visuals'), dict) or not color_inventory['visuals']:
            raise ValueError('Color inventory must contain a nonempty visuals object keyed by page/visual ID.')
        inventories = color_inventory['visuals']
        if any(not isinstance(key, str) or not isinstance(value, dict) for key, value in inventories.items()):
            raise ValueError('Every color inventory entry must be an object keyed by page/visual ID.')
    matched_inventories = set()
    metadata = read(report / 'definition/report.json')
    public = metadata.get('publicCustomVisuals', [])
    resources = metadata.get('resourcePackages', [])
    by_guid = {cap['visualGuid']: (slug, cap) for slug, cap in snapshots.items()}
    page_visuals = {}
    for item in (report / 'definition/pages').glob('*/visuals/*/visual.json'):
        data = read(item)
        page_visuals[f'{item.parents[2].name}/{data.get("name", item.parent.name)}'] = data.get('visual', {})
    sorting_approaches = set()
    schema_extensions = []
    theme_resolutions = []
    version_records = []
    checked = {}
    excluded = []
    unresolved = []
    for page_path in sorted((report / 'definition/pages').glob('*/page.json')):
        page = read(page_path)
        for path in sorted((page_path.parent / 'visuals').glob('*/visual.json')):
            data = read(path)
            visual = data.get('visual', {})
            kind = visual.get('visualType', '')
            base = kind.removesuffix('_OrgStore')
            if base not in by_guid:
                if base.lower().startswith('zoomcharts'):
                    if re.search(r'pin|stackedbar|gauge|legendtimeseries|multipletimeseries', base, re.I):
                        excluded.append({'path': str(path), 'visualType': kind})
                        emit('warning', path, 'Visual is outside bundled Filter validation coverage; preserved and not validated. Explicitly requested Pin variants use their own package metadata and report validation.')
                    else:
                        unresolved.append({'path': str(path), 'visualType': kind})
                        emit('incomplete', path, 'Unresolved ZoomCharts identity: supply metadata for its approved Filter product.')
                continue
            slug, cap = by_guid[base]
            checked[slug] = checked.get(slug, 0) + 1
            coverage = version_coverage.coverage(visual, cap)
            version_records.append({'visual': slug, 'path': str(path), **coverage})
            metadata_exact = coverage['status'] == 'matches_saved_marker'
            if not metadata_exact:
                emit('warning', path, version_coverage.notice(coverage))
            packages = [p for p in resources if p.get('name') == kind]
            registered = kind == base and base in public
            registered |= any(p.get('type') == ('OrganizationalStoreCustomVisual' if kind.endswith('_OrgStore') else 'CustomVisual') and
                any(i.get('type') == 'CustomVisualMetadata' for i in p.get('items', [])) for p in packages)
            if not registered:
                emit('error', path, 'No matching public or resource-package registration.')
            for package in packages:
                if package.get('type') == 'CustomVisual' and not (report / 'CustomVisuals' / kind / 'package.json').is_file():
                    emit('error', path, 'Private registration has no package.json resource.')
            pos = data.get('position', {})
            values = [pos.get(k) for k in ('x', 'y', 'width', 'height')]
            if not all(type(v) in (int, float) and math.isfinite(v) for v in values):
                emit('error', path, 'Position needs finite x, y, width and height.')
            else:
                x, y, w, h = values
                if min(x, y) < 0 or min(w, h) <= 0 or x+w > page.get('width', math.inf)+.01 or y+h > page.get('height', math.inf)+.01:
                    emit('error', path, 'Visual size/position invalid or outside page bounds.')
            display, counts = check_bindings(visual, cap, emit, path, metadata_exact)
            def required_emit(level, where, message):
                emit('incomplete' if level == 'error' and not metadata_exact else level, where, message +
                     ('' if metadata_exact else ' Reference requirement only; confirm matching version metadata.'))
            check_required(slug, display, counts, required_emit, path, cap)
            extensions = check_formatting(visual, cap, emit, path, effective_theme, theme_resolutions, metadata_exact)
            schema_extensions.extend({'visual': slug, 'path': str(path), **item} for item in extensions)
            if slug == 'waterfall':
                check_waterfall_styling(visual, emit, path, preset)
            if slug == 'donut':
                key = f'{page_path.parent.name}/{data.get("name", path.parent.name)}'
                record = (acceptance or {}).get('visuals', {}).get(key, {})
                if not isinstance(record, dict):
                    record = {}
                if key in inventories:
                    record = dict(record)
                    if 'colorCoverage' in record and record['colorCoverage'] != inventories[key]:
                        emit('error', path, 'Acceptance record and separate color inventory disagree; reconcile the independent member/color expectations.')
                    record['colorCoverage'] = inventories[key]
                    matched_inventories.add(key)
                donut_checks.check_visual(visual, page, record, page_visuals, path, emit,
                                          preset, allow_kpi_targets, allow_features, acceptance is not None)
                if preset == 'standard':
                    objects = visual.get('objects', {})
                    sorting_approaches.add((donut_checks.setting(objects, 'donut', 'dataSorting'),
                                            donut_checks.setting(objects, 'donut', 'dataSortingBy')))
    if preset == 'standard' and len(sorting_approaches) > 1:
        emit('warning', report, 'Multiple Donuts use inconsistent sorting approaches; default is descending by value. Record any explicit user-approved exception.')
    for key in sorted(set(inventories) - matched_inventories):
        emit('warning', report, f'Color inventory target does not match a saved Donut: {key}; its coverage was not checked.')
    if not checked and not unresolved:
        emit('error', report, 'No approved Filter instances found.')
    errors = sum(f['level'] == 'error' for f in findings)
    gaps = sum(f['level'] == 'incomplete' for f in findings)
    warnings = sum(f['level'] == 'warning' for f in findings)
    return {'status': 'failed' if errors else 'incomplete' if gaps else 'succeededWithWarnings' if warnings else 'succeeded',
        'errors': errors, 'incompleteChecks': gaps, 'warnings': warnings, 'checkedByVisual': checked,
        'excludedInstances': excluded, 'unresolvedInstances': unresolved, 'findings': findings,
        'schemaExtensionsUsed': schema_extensions,
        'versionCoverage': version_records,
        'themeColorResolutions': theme_resolutions,
        'acceptanceEvidenceChecks': 'requested' if acceptance is not None else 'not requested',
        'separateColorInventoriesChecked': len(matched_inventories),
        'limitations': 'Static identity, registration, projections, mapping cardinalities, bounds, covered literals and explicit effective-theme RGB resolution only. Version coverage compares snapshot metadata with saved markers, not the current runtime binary; familiar reference checks passing do not certify another version. Theme resolution depends on the supplied effective palette and does not establish host selector/cache behavior. Detailed report acceptance evidence is checked only when supplied. No result establishes rendered design or live behavior. Base PBIR schema, model semantics, host selectors and live drill/filter/navigation checks remain separate.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('report', type=Path)
    parser.add_argument('--metadata', action='append', default=[], metavar='SLUG=JSON')
    parser.add_argument('--preset', choices=['standard'], help='Donut saved appearance and Waterfall label styling; no review record required')
    parser.add_argument('--acceptance-record', dest='acceptance_record', type=Path,
                        help='Optional detailed Donut report acceptance evidence keyed by page/visual ID; requires --preset.')
    parser.add_argument('--color-inventory', type=Path, help='Optional independent Donut member/color inventory keyed by page/visual ID; no acceptance record required')
    parser.add_argument('--effective-theme', type=Path, help='Optional fully resolved effective theme JSON with dataColors; partial overrides and guessed built-in palettes are not sufficient')
    parser.add_argument('--allow-kpi-targets', action='store_true', help='Requested Donut scope only')
    parser.add_argument('--allow-features', nargs='+', default=[], choices=['tooltip', 'images', 'color', 'dark-mode', 'inside-labels', 'label-backgrounds', 'pie', '3d', 'breadcrumbs'])
    args = parser.parse_args()
    if args.acceptance_record and not args.preset:
        parser.error('--acceptance-record requires --preset standard')
    try:
        acceptance = read(args.acceptance_record) if args.acceptance_record else None
        if acceptance is not None and (not isinstance(acceptance, dict) or not isinstance(acceptance.get('visuals'), dict)):
            raise ValueError('Acceptance record must contain a visuals object.')
        color_inventory = read(args.color_inventory) if args.color_inventory else None
        effective_theme = read(args.effective_theme) if args.effective_theme else None
        if effective_theme is not None and (not isinstance(effective_theme, dict) or not isinstance(effective_theme.get('dataColors'), list) or not effective_theme['dataColors']):
            raise ValueError('Effective theme must contain a nonempty resolved dataColors palette.')
        result = validate(args.report, load_snapshots(args.metadata), args.preset, acceptance, args.allow_kpi_targets, args.allow_features, color_inventory, effective_theme)
        print(json.dumps(result, indent=2))
        return 1 if result['errors'] else 2 if result['incompleteChecks'] else 0
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        print(json.dumps({'status': 'failed', 'error': str(exc)}))
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
