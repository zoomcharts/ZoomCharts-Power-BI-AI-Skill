"""Donut-specific profile and feature checks used by the mixed validator.

Schema/registration/binding checks belong to validate-filter-visuals.py.
Routine checks inspect configuration. Detailed evidence checks are explicitly
opted into for optional report acceptance; neither path establishes rendered/runtime behavior.
"""
import json
from pathlib import Path
import re
from visual_catalog import SKILL, read

FEATURE_ROLES = {'tooltip': 'tooltipContent', 'images': 'sliceImage', 'color': 'RuleColor'}

def decode_literal(value):
    if value == 'true':
        return True
    if value == 'false':
        return False
    if value.startswith("'") and value.endswith("'"):
        return value[1:-1].replace("''", "'")
    if re.fullmatch(r'-?\d+(?:\.\d+)?[DL]?', value):
        number = value.rstrip('DL')
        return float(number) if '.' in number else int(number)
    raise ValueError('unsupported literal encoding')


OBSERVED_INSIDE_ENUMS = {
    ('insideLabels', 'decimalsPercentage'): ('2D', '2'),
    ('insideLabels', 'dataNameLabelInsideOrder'): ('1D', '1'),
    ('insideLabels', 'valueLabelInsideOrder'): ('2D', '2'),
    ('insideLabels', 'percentLabelInsideOrder'): ('3D', '3'),
    ('insideLabels', 'changeLabelInsideOrder'): ('4D', '4'),
    ('insideLabels', 'changeValueLabelInsideOrder'): ('5D', '5'),
}


def canonical_property(group, prop, expression):
    """Observed Donut encodings only; see references/shared/desktop-normalization.md."""
    if (group, prop) == ('labels', 'percentLabelLine') and expression == {'expr': {'Literal': {'Value': '2L'}}}:
        return {'expr': {'Literal': {'Value': "'2'"}}}
    observed = OBSERVED_INSIDE_ENUMS.get((group, prop))
    if observed and expression == {'expr': {'Literal': {'Value': observed[0]}}}:
        return {'expr': {'Literal': {'Value': "'" + observed[1] + "'"}}}
    return expression


def check_slice_labels(visual, location, emit):
    """Check explicit contradictions; missing settings need effective-host review."""
    objects = visual.get('objects', {})
    labels = setting(objects, 'labels', 'show')
    legacy = setting(objects, 'labels', 'ensureBackwardsCompatibility')
    mode = setting(objects, 'labels', 'mode')
    for prop, word in [('enableValueLabel', 'value'), ('enablePercentLabel', 'percentage')]:
        enabled = setting(objects, 'labels', prop)
        hidden = labels is False or enabled is False or (legacy is True and isinstance(mode, str) and
                    ('value' if word == 'value' else 'perc') not in mode)
        if hidden:
            emit('error', location, f'Donut slice {word} labels are disabled; a legend, tooltip or center KPI does not replace them. Recompose supported labels and review saved overrides.')
        elif labels is not True or enabled is not True:
            emit('warning', location, f'Donut slice {word} labels need effective saved-render verification; explicit enabled settings are incomplete.')
    legend = setting(objects, 'legend', 'show')
    names = setting(objects, 'labels', 'enableDataNameLabel')
    named = labels is not False and (names is True if legacy is not True else isinstance(mode, str) and 'name' in mode)
    if legend is False and labels is True and names is False:
        emit('error', location, 'Donut has neither category-name slice labels nor an identifying legend; enable one identification treatment.')
    if named:
        for entry in objects.get('legend', []):
            if entry.get('selector'):
                scoped = {'legend': [{'properties': dict(ordinary_properties(objects, 'legend'), **entry.get('properties', {}))}]}
                if setting(scoped, 'legend', 'show') is True:
                    emit('error', location, 'Donut saved legend selector duplicates category names already on slices; reconcile the selector override.')
    if legend is True:
        height = setting(objects, 'legend', 'height')
        if height is None or height == 0:
            emit('warning', location, 'Donut category legend height is automatic/unresolved; inline alone can still produce multiple rows. Budget one readable row and verify overflow arrows and access to every member, or justify an intentional larger legend.')
        if setting(objects, 'indicatorLegend', 'show') is True:
            emit('warning', location, 'Donut shows category and change-indicator legends together. Prefer category names on slices with only the change legend; retain both only for a demonstrated identification/accessibility need or explicit choice, and verify whole-panel fit.')
        display = setting(objects, 'legend', 'displayMode')
        if display is not None and display != 'inline':
            emit('error', location, 'Donut legend must use inline displayMode; inspect the saved effective placement.')
        elif display is None:
            emit('warning', location, 'Donut inline legend placement is unresolved; inspect effective saved settings.')
        if setting(objects, 'legend', 'position') in ('left', 'right'):
            emit('error', location, 'Donut inline legend uses a side position that can stack entries vertically; use a top/bottom band and review actual wrapping.')
        if named:
            emit('error', location, 'Donut category names are duplicated in slice labels and legend. Use one identification treatment; retain slice values and percentages.')
        # A member selector can re-enable a name despite a correct common setting.
        for entry in objects.get('labels', []):
            if entry.get('selector'):
                scoped = {'labels': [{'properties': dict(ordinary_properties(objects, 'labels'), **entry.get('properties', {}))}]}
                if setting(scoped, 'labels', 'enableDataNameLabel') is True and setting(scoped, 'labels', 'show') is not False:
                    emit('error', location, 'Donut saved label selector duplicates category names with the legend; reconcile the selector override.')


def ordinary_properties(objects, group):
    """Only selector-free properties describe common appearance."""
    result = {}
    for entry in objects.get(group, []):
        if not entry.get('selector'):
            result.update(entry.get('properties', {}))
    return result


def setting(objects, group, prop):
    value = ordinary_properties(objects, group).get(prop, {}).get('expr', {}).get('Literal', {}).get('Value')
    try:
        return decode_literal(value) if value is not None else None
    except (ValueError, TypeError, AttributeError):
        return None


def check_standard(visual, location, record, emit, page, allow_kpi_targets=False):
    standard = read(SKILL / 'assets/presets/donut-standard.json')['objects']
    objects = visual.get('objects', {})
    overrides = record.get('presetOverrides', {})
    # Units/precision are adaptive decisions, not fixed preset conformance.
    adaptive = {'labels.decimals', 'labels.decimalsPercentage', 'labels.displayUnits'}
    # The two identifying-name treatments are legitimate resolved profiles.
    adaptive.update({'legend.show', 'labels.mode', 'labels.enableDataNameLabel'})
    adaptive.update({'donut.radius', 'labels.fontSizeOutside', 'labels.dataNameLabelFontSize',
                     'labels.valueLabelFontSize', 'labels.percentLabelFontSize'})
    for group, entries in standard.items():
        actual = ordinary_properties(objects, group)
        missing = []
        for prop, expected in entries[0]['properties'].items():
            key = f'{group}.{prop}'
            if key in adaptive:
                continue
            if key == 'legend.displayMode' and setting(objects, 'legend', 'show') is not True:
                continue
            if key in ('labels.dataNameLabelBackgroundColorMode', 'labels.dataNameLabelBackgroundOpacity') and setting(objects, 'labels', 'dataNameLabelCustomizeBackground') is not True:
                continue
            if prop not in actual:
                missing.append(prop)
            elif canonical_property(group, prop, actual[prop]) != canonical_property(group, prop, expected):
                note = overrides.get(key)
                suffix = f' Recorded override: {note}' if isinstance(note, str) and note.strip() else ' Review the adjustment against task requirements or correct it.'
                emit('warning', location, f'Standard appearance differs or is expression-driven: {key}.{suffix}')
        if missing:
            emit('warning', location, f'Standard appearance settings missing from {group}: {", ".join(missing)}; inspect effective defaults/theme and document intentional overrides.')
    for role in ('kpiValue', 'kpiContent'):
        if visual.get('query', {}).get('queryState', {}).get(role, {}).get('projections'):
            if not allow_kpi_targets:
                emit('warning', location, f'{role} is bound; standard empty-center intent needs review. Use --allow-kpi-targets only for requested KPI/target content.')
    if allow_kpi_targets and visual.get('query', {}).get('queryState', {}).get('kpiValue', {}).get('projections'):
        if setting(objects, 'kpiCard', 'kpiValueFontStyleBold') is not True:
            emit('warning', location, 'Requested center KPI needs explicit kpiCard.kpiValueFontStyleBold=true; verify rendered numeric weight alongside native KPI/cards.')
    limits = {key: value for key, value in ordinary_properties(objects, 'donut').items()
              if key in ('others', 'maxSlicesVisible', 'othersActsAsFilter', 'hideEmptyValues', 'othersSizing')}
    nonstandard_limits = {key: value for key, value in limits.items()
                          if value != standard['donut'][0]['properties'].get(key)}
    if nonstandard_limits:
        emit('warning', location, f'Explicit category/Others settings require coverage review: {", ".join(sorted(nonstandard_limits))}. Default: Others enabled beyond five individual categories at every level.')
    # Radius is an adaptive layout choice. Declared property types are checked
    # separately; a fixed design range cannot establish rendered fit or balance.
    unit = setting(objects, 'advanced', 'fontSizeUnit')
    common = setting(objects, 'labels', 'fontSizeOutside')
    for prefix in ('dataNameLabel', 'valueLabel', 'percentLabel'):
        active = setting(objects, 'labels', prefix + 'CustomizeFont') is True
        size = setting(objects, 'labels', prefix + 'FontSize') if active else common
        points = size * (0.75 if unit == 'px' else 1) if type(size) in (int, float) and unit in ('px', 'pt') else None
        if points is None or points <= 0:
            emit('warning', location, f'Readable label size needs review: {prefix}; effective configured size/unit is missing or nonpositive. No numeric floor proves native/ZoomCharts visual balance.')


def check_acceptance_decisions(record, location, emit):
    """Evidence completeness for an explicitly supplied acceptance record only."""
    decisions = record.get('decisions', {})
    if not isinstance(decisions, dict):
        decisions = {}
    missing = [key for key in ('categoryCoverage', 'others', 'paletteOverflow', 'labelFit', 'numberFormat', 'drillStability',
                               'typographyBalance', 'categoryLegend', 'indicatorLegend', 'kpiWeight', 'suppressedLabels',
                               'pageBalance', 'toolbar', 'categoryColors', 'featureFidelity', 'hierarchyImages',
                               'hierarchySetup', 'requirementMatch')
               if not isinstance(decisions.get(key), str) or not decisions[key].strip()]
    if missing:
        emit('warning', location, f'Missing explicit acceptance decisions: {", ".join(missing)}.')


def check_hierarchy(visual, record, location, emit):
    """Check documented setup/evidence, never infer available drilling from bindings."""
    count = len(visual.get('query', {}).get('queryState', {}).get('Category', {}).get('projections', []))
    setup = record.get('hierarchySetup')
    if not isinstance(setup, dict):
        emit('warning', location, 'Missing hierarchySetup: record expected levels, setup evidence and drillAvailability separately from field count.')
        return
    expected = setup.get('expectedLevels')
    if type(expected) is not int or expected < 1:
        emit('warning', location, 'hierarchySetup.expectedLevels needs a positive integer from the intended data hierarchy.')
    elif expected != count:
        emit('warning', location, f'Hierarchy setup mismatch: expected {expected} levels but {count} Category projections; document an explicit exception or correct bindings.')
    if not isinstance(setup.get('evidence'), str) or not setup['evidence'].strip():
        emit('warning', location, 'Hierarchy setup evidence absent; inspect query/hierarchy state and model/child data, not just Category projections.')
    exception = isinstance(setup.get('exception'), str) and setup['exception'].strip()
    if type(expected) is int and expected <= 1 and count <= 1:
        return
    availability = setup.get('drillAvailability', {})
    if not isinstance(availability, dict):
        availability = {}
    if exception and availability.get('status') not in ('Failed', 'Blocked'):
        return
    if availability.get('status') != 'Passed' or not all(
            isinstance(availability.get(k), str) and availability[k].strip() for k in ('observer', 'evidence')):
        emit('warning', location, 'Drill availability is Failed/Blocked/Not tested or lacks observer/evidence; hierarchy bindings and root rendering do not establish working drilling. Honor deferred tests and retain known user failures.')


def identity_key(fields, values):
    return tuple(sorted((f['entity'], f['property'], json.dumps(v, sort_keys=True))
                        for f, v in zip(fields, values)))


def selector_key(selector):
    """Narrow observed scopeId equality reader. Unknown forms remain unchecked."""
    terms = []

    def visit(expression):
        if 'And' in expression:
            visit(expression['And']['Left'])
            visit(expression['And']['Right'])
            return
        comparison = expression['Comparison']
        if comparison['ComparisonKind'] != 0:
            raise ValueError('non-equality selector')
        column = comparison['Left']['Column']
        literal = comparison['Right']['Literal']['Value']
        value = None if literal == 'null' else decode_literal(literal)
        terms.append((column['Expression']['SourceRef']['Entity'], column['Property'], json.dumps(value, sort_keys=True)))

    for item in selector['data']:
        visit(item['scopeId'])
    if not terms:
        raise ValueError('empty selector')
    return tuple(sorted(terms))


def saved_colors(visual, group, location, emit):
    colors = {}
    for entry in visual.get('objects', {}).get(group, []):
        if not entry.get('selector'):
            continue
        try:
            key = selector_key(entry['selector'])
            color = decode_literal(entry['properties']['fill']['solid']['color']['expr']['Literal']['Value'])
            if not isinstance(color, str) or not re.fullmatch(r'#[0-9a-fA-F]{6}', color):
                raise ValueError('not a literal six-digit color')
            colors.setdefault(key, set()).add(color.upper())
        except (KeyError, ValueError, TypeError, AttributeError):
            emit('warning', location, f'Unchecked {group} selector/fill: color coverage supports Column/Literal equality scopeId and literal six-digit hex only; retain host/schema review.')
    return colors


def check_color_coverage(visual, record, visuals, location, emit, acceptance=False):
    coverage = record.get('colorCoverage')
    objects = visual.get('objects', {})
    if coverage is None:
        groups = [g for g, entries in objects.items() if re.fullmatch(r'colors\d+', g) and entries]
        for group in groups:
            for key, colors in saved_colors(visual, group, location, emit).items():
                if len(colors) > 1:
                    emit('warning', location, f'Conflicting {group} mappings for {key!r}: {", ".join(sorted(colors))}.')
        if groups:
            message = ('Static color mappings lack model-derived colorCoverage inventory; child/native completeness not checked.'
                       if acceptance else 'Static category color mappings need comparison with model members and matching visuals; completeness is not established. Optionally supply --color-inventory for automated coverage checks.')
            emit('warning', location, message)
        return
    try:
        if not isinstance(coverage, dict):
            raise ValueError('colorCoverage must be an object')
        if not isinstance(coverage.get('source'), str) or not coverage['source'].strip():
            raise ValueError('colorCoverage.source must identify the independent model inventory')
        levels = coverage['levels']
        projections = visual.get('query', {}).get('queryState', {}).get('Category', {}).get('projections', [])
        if not isinstance(levels, list) or len(levels) != len(projections):
            raise ValueError('colorCoverage.levels must cover every Category projection in order')
        expected_levels = []
        for index, level in enumerate(levels, 1):
            fields, members = level['fields'], level['members']
            if not isinstance(fields, list) or not fields or not isinstance(members, list) or not members:
                raise ValueError(f'level {index} needs nonempty fields and complete members')
            if any(not isinstance(f, dict) or not all(isinstance(f.get(k), str) and f[k] for k in ('entity', 'property')) for f in fields):
                raise ValueError(f'level {index} fields need entity and property')
            if len({(f['entity'], f['property']) for f in fields}) != len(fields):
                raise ValueError(f'level {index} has duplicate field identities')
            bound = projections[index - 1]['field'].get('Column')
            if bound is None:
                emit('warning', location, f'Unchecked level {index} field correspondence: non-Column hierarchy expression needs host/model verification.')
            elif (fields[-1]['entity'], fields[-1]['property']) != (bound['Expression']['SourceRef'].get('Entity'), bound['Property']):
                raise ValueError(f'level {index} last field does not match its Category binding')
            expected, siblings = {}, {}
            for member in members:
                values, color = member['values'], member['color']
                if not isinstance(values, list) or len(values) != len(fields) or any(isinstance(v, (list, dict)) for v in values):
                    raise ValueError(f'level {index} values must align with fields and contain primitives')
                if not isinstance(color, str) or not re.fullmatch(r'#[0-9a-fA-F]{6}', color):
                    raise ValueError(f'level {index} needs explicit six-digit hex colors')
                key, color = identity_key(fields, values), color.upper()
                if key in expected:
                    raise ValueError(f'level {index} has duplicate member identities')
                expected[key] = color
                parent = json.dumps(values[:-1], sort_keys=True)
                if color in siblings.setdefault(parent, set()):
                    emit('warning', location, f'Level {index} siblings repeat {color}; configured member distinction fails.')
                siblings[parent].add(color)
            expected_levels.append(expected)
            actual = saved_colors(visual, f'colors{index}', location, emit)
            for key, color in expected.items():
                if actual.get(key) != {color}:
                    emit('warning', location, f'Color coverage missing/conflicting donut colors{index} mapping for {key!r}; expected {color}.')
        targets = coverage.get('targets', [])
        if not isinstance(targets, list):
            raise ValueError('colorCoverage.targets must be a list')
        for target in targets:
            name, group, target_levels = target['visual'], target.get('group', 'dataPoint'), target['levels']
            if not isinstance(group, str) or not isinstance(target_levels, list) or not target_levels:
                raise ValueError('each color target needs group and nonempty levels')
            if name not in visuals:
                emit('warning', location, f'Color coverage target missing: {name}.')
                continue
            actual = saved_colors(visuals[name], group, name, emit)
            for index in target_levels:
                if type(index) is not int or not 1 <= index <= len(expected_levels):
                    raise ValueError('target levels must be valid one-based inventory indices')
                for key, color in expected_levels[index - 1].items():
                    if actual.get(key) != {color}:
                        emit('warning', name, f'Color coverage missing/conflicting native level {index} mapping for {key!r}; expected {color}.')
    except (KeyError, ValueError, TypeError, AttributeError) as exc:
        emit('warning', location, f'Color coverage inventory incomplete or malformed: {exc}. No completeness pass established.')


def check_requested_features(visual, requested, location, emit):
    """Configuration presence only; no type-schema, dependency or runtime claims."""
    objects = visual.get('objects', {})
    state = visual.get('query', {}).get('queryState', {})
    for feature, role in FEATURE_ROLES.items():
        if feature in requested and not state.get(role, {}).get('projections'):
            emit('warning', location, f'Requested {feature} has no {role} binding; reconcile content intent before acceptance.')
    switches = {'tooltip': [('popup', 'show', True), ('popup', 'customizePopup', True)],
                'dark-mode': [('darkMode', 'show', True)],
                'pie': [('donut', 'innerRadius', 0)],
                '3d': [('donut', 'theme3d', True)],
                'breadcrumbs': [('breadcrumb', 'show', True)],
                'label-backgrounds': [('labels', 'dataNameLabelCustomizeBackground', True),
                                      ('labels', 'dataNameLabelBackgroundColorMode', 'dynamic'),
                                      ('labels', 'dataNameLabelBackgroundOpacity', 40)]}
    for feature in requested:
        for group, prop, expected in switches.get(feature, []):
            actual = setting(objects, group, prop)
            if type(actual) is not type(expected) or actual != expected:
                emit('warning', location, f'Requested {feature} needs explicit {group}.{prop}={expected!r}; configuration presence is not runtime verification.')
    if 'inside-labels' in requested:
        for prefix in ('dataNameLabel', 'valueLabel', 'percentLabel'):
            placed = setting(objects, 'labels', prefix + 'Placement') == 'inside'
            enabled = setting(objects, 'insideLabels', 'enable' + prefix[0].upper() + prefix[1:]) is True
            if not placed and not enabled:
                emit('warning', location, f'Requested inside labels: {prefix} has no explicit inside configuration; inspect effective enable/placement precedence.')
            outside_enabled = setting(objects, 'labels', 'enable' + prefix[0].upper() + prefix[1:])
            if enabled and outside_enabled is True:
                emit('warning', location, f'Requested inside labels: {prefix} is enabled in both outside and inside groups; resolve visibility/placement dependencies and outside connectors. This warning does not establish runtime precedence.')
            elif placed and not enabled:
                emit('warning', location, f'Requested inside labels: {prefix} has inside placement but no explicit inside-group enable; placement alone does not establish a working recipe.')


def check_visual(visual, page, record, visuals, location, emit,
                 preset=None, allow_kpi_targets=False, allow_features=(), acceptance=False):
    check_slice_labels(visual, location, emit)
    state = visual.get('query', {}).get('queryState', {})
    categories = state.get('Category', {}).get('projections', [])
    inactive = [p.get('queryRef', f'level {i + 1}') for i, p in enumerate(categories)
                if i > 0 and p.get('active') is False]
    if inactive:
        emit('warning', location, 'Inactive Category child projection(s): ' + ', '.join(inactive)
             + '. Donut matrix bindings can suppress drilling with active:false. '
             'Use ordered Category projections without active flags unless intentional state is verified; '
             'do not set all active:true. Static checks cannot prove live drilling.')
    for projection in state.get('Values', {}).get('projections', []):
        if not any(k in projection.get('field', {}) for k in ('Measure', 'Aggregation')):
            emit('error', location, 'Values needs a numeric measure or deliberate aggregation expression.')
    for projection in categories:
        if not any(k in projection.get('field', {}) for k in ('Column', 'HierarchyLevel')):
            emit('warning', location, 'Category expression requires full schema/model verification.')
    allowed = {'Category', 'Values'}
    if allow_kpi_targets:
        allowed.update(('kpiValue', 'kpiContent', 'referenceValue'))
    allowed.update(FEATURE_ROLES[f] for f in allow_features if f in FEATURE_ROLES)
    for role, binding in state.items():
        if role in ('kpiValue', 'kpiContent', 'referenceValue', 'sliceImage', 'RuleColor') and len(binding.get('projections', [])) > 1:
            emit('error', location, f'{role} permits at most one field.')
        if role not in allowed and binding.get('projections'):
            emit('warning', location, f'{role} is beyond initial scope; confirm explicit scope expansion.')
    check_requested_features(visual, set(allow_features), location, emit)
    if preset == 'standard':
        check_standard(visual, location, record, emit, page, allow_kpi_targets)
    if acceptance:
        check_acceptance_decisions(record, location, emit)
        check_hierarchy(visual, record, location, emit)
    if preset == 'standard' or 'colorCoverage' in record:
        check_color_coverage(visual, record, visuals, location, emit, acceptance)
