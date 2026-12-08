#!/usr/bin/env python3
"""Preflight the separate shipped Graph option examples without writing previews."""
import json
from pathlib import Path
import subprocess
import sys


def main():
    root = Path(__file__).resolve().parents[1]
    results = []
    for filename in ('example-graph-options.json', 'example-graph-scope-options.json'):
        result = subprocess.run([
            sys.executable, '-B', str(root / 'scripts/render-report-plan.py'),
            '--stage', 'options', '--plan', str(root / 'assets/wireframes' / filename),
            '--check',
        ], capture_output=True, text=True)
        results.append({'example': filename, 'passed': result.returncode == 0,
                        'detail': result.stdout.strip() if result.returncode == 0 else result.stderr.strip()})
    passed = all(item['passed'] for item in results)
    print(json.dumps({'passed': passed, 'examples': results,
                      'limits': 'Input preflight only; no rendered appearance or host interaction verification.'}, indent=2))
    return 0 if passed else 1


if __name__ == '__main__':
    raise SystemExit(main())
