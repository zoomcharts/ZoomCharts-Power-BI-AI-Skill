#!/usr/bin/env python3
"""Resolve a Filter preset's conditional legend and requested stack styling from bindings."""
import argparse
import json
from pathlib import Path
import sys

sys.dont_write_bytecode=True
from visual_catalog import resolve, SKILL
from preset_styling import resolve_preset
from default_policy import panel_resolution, panel_facts

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--visual',required=True)
    parser.add_argument('--visual-json',required=True,type=Path,help='Read an existing or newly authored visual with its real queryState bindings.')
    parser.add_argument('--profile',choices=['standard','stacked'],default='standard')
    parser.add_argument('--legend',choices=['auto','show','hide'],default='auto',help='Explicit decision needed for Network or manually defined encodings.')
    parser.add_argument('--legend-reason', help='Required for a Donut/Pie category legend: explicit request or demonstrated accessibility/readability/member-access need')
    parser.add_argument('--label-series',default='auto',help='For a standard multi-series chart with an identifying legend, choose bound ValuesN roles or all by analytical meaning; auto cannot infer the choice.')
    parser.add_argument('--series-treatment',choices=['auto','preserve','area','line','columns'],default='auto',help='Auto uses area for a single un-split time/line series; preserve retains the intended existing treatment.')
    parser.add_argument('--series-color',help='Optional chosen #RRGGBB color for a single area series boundary and fill.')
    parser.add_argument('--series-decision',type=Path,help='Task-owned JSON exception with independent provenance; required for a non-default single-series treatment or preserve.')
    parser.add_argument('--plan',type=Path,help='Resolved task-owned plan; consume its same default/exception decision during authoring.')
    parser.add_argument('--panel-id',help='Unique panel id in --plan.')
    parser.add_argument('--output',type=Path,help='Optional separate resolved preset file; the input visual is never modified.')
    args=parser.parse_args()
    try:
        product=resolve(args.visual)
        preset=json.loads((SKILL/product['presetFile']).read_text(encoding='utf-8-sig'))
        visual=json.loads(args.visual_json.read_text(encoding='utf-8-sig'))
        series_decision=None
        default_resolution=None
        planning_context=None
        if bool(args.plan)!=bool(args.panel_id) or args.plan and args.series_decision:
            raise ValueError('Use --plan with --panel-id, or --series-decision separately.')
        if args.plan:
            plan=json.loads(args.plan.read_text(encoding='utf-8-sig'))
            panels=[p for page in plan.get('pages',[]) for p in page.get('panels',[]) if p.get('id')==args.panel_id]
            if len(panels)!=1:raise ValueError('panel-id must identify exactly one panel in the resolved plan.')
            default_resolution=panel_resolution(panels[0])
            planning_context=panel_facts(panels[0])
            series_decision=(panels[0].get('configuration_review') or {}).get('series_treatment_decision')
        elif args.series_decision:
            series_decision=json.loads(args.series_decision.read_text(encoding='utf-8-sig'))
        result=resolve_preset(preset,visual,args.profile,args.legend,args.label_series,args.series_treatment,args.series_color,args.legend_reason,series_decision,default_resolution,planning_context)
        text=json.dumps(result,indent=2,ensure_ascii=False)+'\n'
        if args.output:
            if args.output.resolve()==args.visual_json.resolve() or SKILL.resolve() in args.output.resolve().parents:
                raise ValueError('Write the resolved preset outside the skill and input visual; merge objects through the report authoring workflow.')
            args.output.parent.mkdir(parents=True,exist_ok=True)
            args.output.write_text(text,encoding='utf-8')
            print(json.dumps({'visual':product['id'],'output':str(args.output),'resolution':result['resolution']}))
        else:print(text,end='')
        return 0
    except (OSError,ValueError,KeyError,TypeError) as exc:
        print(json.dumps({'error':str(exc)}));return 2

if __name__=='__main__':
    raise SystemExit(main())
