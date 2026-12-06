#!/usr/bin/env python3
"""Search bundled public and user-supplied ZoomCharts explanations, or read an article.

Examples:
  lookup-documentation.py --visual donut --search "outside labels text"
  lookup-documentation.py --visual donut --page "outside-labels/text/"
  lookup-documentation.py --list-visuals
"""
import argparse
from metadata_store import read_articles
import json
import re
from pathlib import Path

DOCS = Path(__file__).resolve().parents[1] / 'references' / 'documentation'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--visual', help='Visual slug, or general; required for searching/reading')
    parser.add_argument('--search', default='', help='Words to find in title, path or article; every word must match')
    parser.add_argument('--page', help='Exact source URL or unique URL-path suffix; returns full article')
    parser.add_argument('--limit', type=int, default=8, help='Maximum search results; default 8')
    parser.add_argument('--list-visuals', action='store_true', help='Show coverage and collection failures')
    args = parser.parse_args()
    if args.limit < 1:
        parser.error('--limit must be positive')
    manifest = json.loads((DOCS / 'manifest.json').read_text(encoding='utf-8'))
    if args.list_visuals:
        print(json.dumps(manifest, ensure_ascii=True, indent=2))
        return 0
    if not args.visual:
        parser.error('--visual is required')
    if args.visual not in manifest['counts']:
        print(json.dumps({'error': 'No bundled public documentation for this visual.',
                          'visual': args.visual, 'available': sorted(manifest['counts']),
                          'note': 'Shape Map has no dedicated root in the discovered public navigation. Do not substitute Map property support.'}))
        return 2
    if not args.search and not args.page:
        parser.error('provide --search or --page')
    pages = read_articles(DOCS / (args.visual + '.jsonl'))
    if args.page:
        matches = [p for p in pages if args.page in (p['url'], p['resolved_url']) or
                   p['url'].endswith('/' + args.page.lstrip('/')) or
                   p['resolved_url'].endswith('/' + args.page.lstrip('/'))]
        unique = {p['resolved_url']: p for p in matches}
        if len(unique) != 1:
            print(json.dumps({'error': 'Page must identify one article.', 'matches': [dict(title=p['title'], url=p['url']) for p in unique.values()]}))
            return 1
        page = next(iter(unique.values()))
        fields = ('title', 'documentation_path', 'url', 'resolved_url', 'retrieved_at', 'status', 'source',
                  'supplemental_source', 'source_issues', 'needs_verification', 'content', 'availability_note')
        result = {k: page[k] for k in fields if k in page}
        if not page['content']:
            result['next_step'] = ('This is a document-scoped entry with a flagged source URL. Inspect its source issues and supplied document; do not browse the local ID or infer behavior from the title.'
                                   if page['url'].startswith('docx://') else
                                   'Open this source URL with an available web tool. If inaccessible, report the gap; do not infer setting behavior from its title.')
        print(json.dumps(result, ensure_ascii=True, indent=2))
        return 0 if page['content'] else 1
    words = re.findall(r'\w+', args.search.casefold())
    phrase = ' '.join(words)
    matches = []
    for page in pages:
        title = page['title'].casefold()
        path = page['url'].casefold().replace('-', ' ')
        documentation_path = page.get('documentation_path', '').casefold().replace('-', ' ')
        content = (page['content'] or '').casefold()
        if not words or not all(w in title or w in documentation_path or w in path or w in content for w in words):
            continue
        score = sum(10 * (w in title) + 6 * (w in documentation_path) + 4 * (w in path) + (w in content) for w in words)
        if args.search.casefold() in title:
            score += 20
        if phrase and phrase in ' '.join(re.findall(r'\w+', documentation_path)):
            score += 30
        # Prefer concise setting pages over broad overview pages on equal scores.
        matches.append((score, page))
    matches.sort(key=lambda pair: (-pair[0], len(pair[1]['content'] or ''), pair[1]['url']))
    results = []
    for _, page in matches[:args.limit]:
        content = page['content'] or ''
        positions = [content.casefold().find(w) for w in words]
        positions = [p for p in positions if p >= 0]
        start = max(0, min(positions, default=0) - 100)
        snippet = content[start:start + 650]
        result = dict(title=page['title'], url=page['url'], status=page['status'], excerpt=snippet,
                      excerpt_truncated=start > 0 or start + 650 < len(content))
        if 'documentation_path' in page:
            result['documentation_path'] = page['documentation_path']
        if 'source' in page:
            result['source_kind'] = page['source']['kind']
            result['source_snapshot_date'] = page['source'].get('document_snapshot_date')
        if page.get('source_issues'):
            result['source_issue_count'] = len(page['source_issues'])
            result['needs_verification'] = bool(page.get('needs_verification'))
            result['source_issue_topics'] = [issue['topic'] for issue in page['source_issues']]
        results.append(result)
    print(json.dumps(dict(visual=args.visual, snapshot_date=manifest['retrieved_date'],
                         total_matches=len(matches), returned_matches=len(results),
                         truncated=len(results) < len(matches), matches=results), ensure_ascii=True, indent=2))
    return 0 if results else 1


if __name__ == '__main__':
    raise SystemExit(main())
