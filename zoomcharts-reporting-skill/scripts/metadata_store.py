"""Read compact metadata as the original standalone JSON values.

Only fixed local catalog entries are resolved. These references are data keys,
never URLs, filesystem paths or executable instructions.
"""
import copy
import json
from pathlib import Path

DEFAULTS_FORMAT = 'zoomcharts-defaults-v1'


def _shared(path):
    path = Path(path).parent.parent / 'catalog' / 'shared-metadata.json'
    value = json.loads(path.read_text(encoding='utf-8-sig'))
    if not isinstance(value, dict) or type(value.get('schemaVersion')) is not int or value['schemaVersion'] != 1:
        raise ValueError('Unsupported shared metadata format: ' + str(path))
    return value


def read(path):
    """Return legacy-shaped JSON; ordinary JSON and capability files pass through."""
    value = json.loads(Path(path).read_text(encoding='utf-8-sig'))
    if not isinstance(value, dict) or '_metadata' not in value:
        return value
    marker = value['_metadata']
    if not isinstance(marker, dict) or set(marker) != {'format', 'shared'} or marker['format'] != DEFAULTS_FORMAT:
        raise ValueError('Unsupported compact defaults format')
    if not isinstance(marker['shared'], str):
        raise ValueError('Invalid defaults metadata reference')
    try:
        common = _shared(path)['defaults'][marker['shared']]
    except (KeyError, TypeError) as exc:
        raise ValueError('Unknown defaults metadata reference') from exc
    if not isinstance(common, dict) or set(common) != {'provenance', 'guide'}:
        raise ValueError('Invalid shared defaults metadata')
    if set(common).intersection(value):
        raise ValueError('Conflicting defaults metadata')
    if not isinstance(value.get('visual'), str) or not isinstance(value.get('properties'), list):
        raise ValueError('Invalid compact defaults identity or properties')
    for row in value['properties']:
        if not isinstance(row, dict) or 'visual' in row:
            raise ValueError('Conflicting or invalid defaults row identity')
    del value['_metadata']
    value.update(copy.deepcopy(common))
    for row in value['properties']:
        row['visual'] = value['visual']
    return value


def expand_article(value, shared):
    """Restore source metadata without changing article-specific fields or types."""
    for field in ('source', 'supplemental_source'):
        source = value.get(field)
        if not isinstance(source, dict) or '$sourceMetadata' not in source:
            continue
        reference = source['$sourceMetadata']
        if not isinstance(reference, str):
            raise ValueError('Invalid documentation metadata reference')
        try:
            common = shared['documentation'][reference]
        except (KeyError, TypeError) as exc:
            raise ValueError('Unknown documentation metadata reference: ' + reference) from exc
        if not isinstance(common, dict) or '$sourceMetadata' in common:
            raise ValueError('Invalid shared documentation metadata')
        local = {key: content for key, content in source.items() if key != '$sourceMetadata'}
        if set(common).intersection(local):
            raise ValueError('Conflicting documentation source metadata')
        value[field] = dict(copy.deepcopy(common), **local)
    return value


def read_articles(path):
    """Read either legacy or compact JSONL, loading its local metadata at most once."""
    pages = [json.loads(line) for line in Path(path).read_text(encoding='utf-8-sig').splitlines() if line.strip()]
    shared = None
    for page in pages:
        if not isinstance(page, dict):
            raise ValueError('Documentation entries must be JSON objects')
        for field in ('source', 'supplemental_source'):
            if isinstance(page.get(field), dict) and '$sourceMetadata' in page[field]:
                if shared is None:
                    shared = _shared(path)
                expand_article(page, shared)
                break
    return pages
