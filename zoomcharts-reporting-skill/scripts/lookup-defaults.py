#!/usr/bin/env python3
"""Read defaults for an approved Filter product; Donut remains the default."""
import argparse
import json
from visual_catalog import load_defaults, registry


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--visual', default='donut', help='Approved visual ID or name; default: donut')
    parser.add_argument('--list-visuals', action='store_true')
    parser.add_argument('--limit', type=int, default=50, help='Maximum matches; 0 means all')
    parser.add_argument('--search', default='', help='Case-insensitive key/card/setting search')
    parser.add_argument('--property', help='Exact property key')
    args = parser.parse_args()
    if args.limit < 0:
        parser.error('--limit must be nonnegative')
    if args.list_visuals:
        print(json.dumps(registry(), indent=2))
        return 0
    try:
        catalog = load_defaults(args.visual)
    except (OSError, ValueError) as exc:
        print(json.dumps({'error': str(exc)}))
        return 2
    rows = [r for r in catalog['properties'] if
            (not args.property or r['propertyKey'] == args.property) and
            args.search.lower() in (r['propertyKey'] + ' ' + r['card'] + ' ' + r['setting']).lower()]
    shown = rows[:args.limit] if args.limit else rows
    print(json.dumps({'visual': catalog['visual'], 'provenance': catalog['provenance'],
        'totalMatches': len(rows), 'returnedMatches': len(shown), 'truncated': len(shown) < len(rows),
        'matches': shown}, ensure_ascii=True, indent=2))
    return 0 if rows else 1


if __name__ == '__main__':
    raise SystemExit(main())
