#!/usr/bin/env python3
"""Resolve planning defaults into a separate task-owned plan before wireframing."""
import argparse
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
from default_policy import ROOT, resolve_plan


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plan', required=True, type=Path)
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args()
    try:
        if args.output.resolve() == args.plan.resolve() or ROOT in args.output.resolve().parents:
            raise ValueError('Write the resolved plan outside the skill, separate from the input plan.')
        result = resolve_plan(json.loads(args.plan.read_text(encoding='utf-8-sig')))
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
        print(json.dumps({'output': str(args.output), 'status': 'resolved', 'limits': 'Declared facts/provenance only; inspect source, conversation and rendered sketch.'}))
        return 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(json.dumps({'error': str(exc)}))
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
