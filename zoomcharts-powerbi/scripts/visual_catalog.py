"""Shared scope and source readers for the fourteen approved Filter products."""
import json
from pathlib import Path
import re

SKILL = Path(__file__).resolve().parents[1]


def registry():
    return json.loads((SKILL / 'references/catalog/filter-visuals.json').read_text(encoding='utf-8'))


def resolve(value):
    key = re.sub(r'[^a-z0-9]', '', value.lower())
    for item in registry()['visuals']:
        candidates = (item['id'], item['name'], item['workbookVisual'], item['sourceDirectory'])
        if any(re.sub(r'[^a-z0-9]', '', x.lower()) == key for x in candidates):
            return item
    raise ValueError(f'Outside the bundled Filter catalog: {value!r}. For an explicitly requested Pin, select its product family and inspect its own package with --variant Pin. Stacked Bar is not cataloged.')


def read(path):
    from metadata_store import read as read_metadata
    return read_metadata(path)


def load_defaults(value):
    item = resolve(value)
    return read(SKILL / item['defaultsFile'])
