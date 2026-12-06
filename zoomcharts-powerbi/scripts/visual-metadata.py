#!/usr/bin/env python3
"""Inspect Filter metadata by default, or an explicitly requested Pin variant."""
import argparse
import hashlib
import json
from pathlib import Path
import re
from zipfile import BadZipFile, ZipFile
from visual_catalog import registry, resolve


def identify(visual, variant='Filter'):
    guid = visual.get('guid', '')
    display = visual.get('displayName', '')
    if variant not in ('Filter', 'Pin'):
        raise ValueError('Variant must be Filter or Pin.')
    is_pin = bool(re.search(r'pin', guid, re.I) or re.search(r'\bpin\b', display, re.I))
    if variant == 'Filter' and is_pin:
        raise ValueError('Pin metadata requires --variant Pin for an explicitly requested Pin visual; Filter is the default.')
    if variant == 'Pin' and (not is_pin or any(p.get('verifiedGuid') == guid for p in registry()['visuals'])):
        raise ValueError('Package does not establish a distinct Pin identity; do not relabel a Filter package.')
    for product in registry()['visuals']:
        if variant == 'Filter' and product.get('verifiedGuid') == guid:
            return product['id']
    normalized = re.sub(r'[^a-z0-9]+', ' ', display.lower()).strip()
    normalized = re.sub(r'^drill down ', '', normalized)
    normalized = re.sub(r' by zoomcharts.*$', '', normalized)
    normalized = re.sub(r'\b(pro|filter|pin|visual|chart)\b', '', normalized)
    normalized = ' '.join(normalized.split())
    for product in registry()['visuals']:
        if normalized == product['name'].lower():
            return product['id']
    raise ValueError(f'Cannot establish an approved product from displayName {display!r}. Inspect identity; do not guess from directory or GUID substrings.')


def inspect_package(path, product, variant='Filter'):
    expected = resolve(product)
    with ZipFile(path) as archive:
        package = json.loads(archive.read('package.json'))
        resources = [r['file'] for r in package.get('resources', []) if r.get('file', '').endswith('.pbiviz.json')]
        if len(resources) != 1:
            raise ValueError('Expected one .pbiviz.json metadata resource.')
        metadata = json.loads(archive.read(resources[0]))
        visual = dict(metadata.get('visual', {}))
        for key in ('guid', 'displayName', 'version'):
            if key in visual and key in package.get('visual', {}) and visual[key] != package['visual'][key]:
                raise ValueError(f'Conflicting package/resource visual {key}.')
        visual.update(package.get('visual', {}))
        if identify(visual, variant) != expected['id']:
            raise ValueError('Package product differs from --visual.')
        capabilities = metadata['capabilities']
        if not visual.get('guid') or not capabilities.get('dataRoles') or not capabilities.get('dataViewMappings'):
            raise ValueError('Package missing GUID, roles or mappings.')
    return {'schemaVersion': 1, 'visualId': expected['id'], 'variant': variant,
        'visualGuid': visual['guid'], 'displayName': visual.get('displayName'),
        'sourcePackageVersion': visual.get('version') or package.get('version'),
        'packageSHA256': hashlib.sha256(path.read_bytes()).hexdigest(),
        'provenance': {'packagePath': str(path.resolve()), 'method': 'Metadata only; no package code executed; publisher authenticity and runtime not verified'},
        'dataRoles': capabilities['dataRoles'], 'dataViewMappings': capabilities['dataViewMappings'],
        'objects': {name: value.get('properties', {}) for name, value in capabilities.get('objects', {}).items()},
        'capabilitiesFeatures': {name: value for name, value in capabilities.items()
                                 if name not in ('dataRoles', 'dataViewMappings', 'objects')},
        'supportsHighlight': capabilities.get('supportsHighlight'),
        'runtimeAcceptance': 'Not tested'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('package', type=Path)
    parser.add_argument('--visual', required=True)
    parser.add_argument('--variant', choices=['Filter', 'Pin'], default='Filter',
                        help='Filter by default; select Pin only when explicitly requested.')
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args()
    try:
        data = inspect_package(args.package, args.visual, args.variant)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        print(json.dumps({'visual': data['visualId'], 'variant': data['variant'], 'guid': data['visualGuid'], 'roles': len(data['dataRoles']), 'output': str(args.output)}))
        return 0
    except (OSError, ValueError, KeyError, TypeError, BadZipFile) as exc:
        print(json.dumps({'error': str(exc)}))
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
