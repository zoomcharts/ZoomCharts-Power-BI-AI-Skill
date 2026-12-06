"""Resolve conditional styling without modifying a report or inventing bindings."""
import copy
import math
import re
import json
from pathlib import Path
from default_policy import facts as default_facts, resolve as resolve_default, validate_exception

def literal(value):
    if isinstance(value,bool):raw=str(value).lower()
    elif isinstance(value,str):raw="'"+value.replace("'","''")+"'"
    elif type(value) is int:raw=str(value)+'L'
    else:raise ValueError('Unsupported preset literal value.')
    return {'expr':{'Literal':{'Value':raw}}}

def setting(objects,group,prop):
    properties={key:value for entry in objects.get(group,[]) if not entry.get('selector')
                for key,value in entry.get('properties',{}).items()}
    raw=properties.get(prop,{}).get('expr',{}).get('Literal',{}).get('Value')
    if raw in ('true','false'):return raw=='true'
    if isinstance(raw,str) and raw.startswith("'") and raw.endswith("'"):return raw[1:-1].replace("''", "'")
    if isinstance(raw,str) and re.fullmatch(r'-?\d+(?:\.\d+)?[DL]?',raw):
        number=raw.rstrip('DL')
        return float(number) if '.' in number else int(number)
    return raw

def put(objects,group,**properties):
    entry=next((item for item in objects.get(group,[]) if not item.get('selector')),None)
    if entry is None:
        entry={'properties':{}}
        objects.setdefault(group,[]).append(entry)
    entry['properties'].update({key:literal(value) for key,value in properties.items()})

def merge_objects(objects,overrides):
    for group,entries in overrides.items():
        for entry in entries:
            if entry.get('selector'):raise ValueError('Generic conditional profiles cannot invent selectors.')
            target=next((item for item in objects.get(group,[]) if not item.get('selector')),None)
            if target is None:
                target={'properties':{}};objects.setdefault(group,[]).append(target)
            target['properties'].update(copy.deepcopy(entry['properties']))

def bindings(visual):
    body=visual.get('visual',visual)
    state=body.get('query',{}).get('queryState',{})
    return body,{role:len(entry.get('projections',[])) for role,entry in state.items()}

def compact_legend_height(objects,incoming):
    """Starting one-row budget, not proof of responsive host layout.

    Preserve an intentional positive height. Otherwise scale the bundled
    9pt-font/16px-marker baseline (20px band) to the effective common styling.
    Member overrides, wrapping and navigation still require rendered review.
    """
    explicit=setting(incoming,'legend','height')
    if type(explicit) in (int,float) and explicit>0:return math.ceil(explicit)
    effective=copy.deepcopy(objects)
    for group in ('advanced','legend'):
        for entry in incoming.get(group,[]):
            if not entry.get('selector'):merge_objects(effective,{group:[entry]})
    font=setting(effective,'legend','fontSize')
    marker=setting(effective,'legend','markerSize')
    font=font if type(font) in (int,float) and font>0 else 9
    marker=marker if type(marker) in (int,float) and marker>0 else 16
    unit=setting(effective,'advanced','fontSizeUnit')
    return math.ceil(max(marker,font*(1 if unit=='px' else 4/3))*1.25)

def resolve_preset(preset,visual,profile='standard',legend='auto',label_series='auto',series_treatment='auto',series_color=None,legend_reason=None,series_decision=None,default_resolution=None,planning_context=None):
    if preset.get('name') in ('donut-standard','pie-standard') and legend == 'show' and not (isinstance(legend_reason, str) and legend_reason.strip()):
        raise ValueError('A category legend needs --legend-reason: an explicit user request or demonstrated accessibility/readability/member-access need. Default to outside category names, values and percentages.')
    if profile not in ('standard','stacked'):raise ValueError('Profile must be standard or stacked.')
    if legend not in ('auto','show','hide'):raise ValueError('Legend must be auto, show or hide.')
    body,counts=bindings(visual)
    kind=body.get('visualType')
    if kind and kind.removesuffix('_OrgStore')!=preset['visualType']:
        raise ValueError('Target visual identity differs from the Filter preset; do not apply it to Pin or another product.')
    result=copy.deepcopy(preset);objects=result['objects']
    # A stable point ID is grain, not an instruction to assign a new hue per ID.
    # Preserve explicit group/rule/manual color treatments on existing visuals.
    if preset.get('name')=='scatter-standard':
        incoming=body.get('objects',{})
        encoded=any(counts.get(role,0) for role in ('legend','nodeSettingsCategory','nodeColor'))
        manual=any(re.search(r'(?:colorMode|fillColor|dynamicFillColor)\d*$',key)
                   for entry in incoming.get('nodes',[]) for key in entry.get('properties',{}))
        if not encoded and not manual:
            put(objects,'nodes',colorMode='fixed')
    policy=preset.get('legendPolicy',{})
    series=[role for role in policy.get('comparableSeriesRoles',[]) if counts.get(role,0)]
    categorical=any(counts.get(role,0) for role in policy.get('autoShowRoles',[]))
    decision='No legend object is declared for this product.'
    if 'legend' in objects:
        if legend=='auto' and policy.get('explicitDecisionRequired'):
            raise ValueError('This product requires an explicit --legend show or --legend hide decision for its encoding; do not infer it from node count.')
        show=legend=='show' or legend=='auto' and (categorical or len(series)>1)
        if show:
            merge_objects(objects,preset['conditionalProfiles']['legend']['objects'])
        else:put(objects,'legend',show=False)
        decision='Explicit '+legend if legend!='auto' else 'Categorical encoding' if categorical else 'Multiple comparable series' if len(series)>1 else 'Redundant single encoding'
        # Named slices and their identifying legend are alternative treatments.
        # Explicit visibility chooses the treatment, not permission to duplicate names.
        if legend=='auto' and preset.get('name') in ('donut-standard','pie-standard'):
            put(objects,'labels',show=True,ensureBackwardsCompatibility=False,
                mode='name+value+perc',enableDataNameLabel=True,
                enableValueLabel=True,enablePercentLabel=True)
            put(objects,'legend',show=False)
            decision='Outside category names, values and percentages; no category legend by default'
        if preset.get('name') in ('donut-standard','pie-standard'):
            if setting(objects,'legend','show') is True:
                put(objects,'labels',show=True,ensureBackwardsCompatibility=False,
                    mode='value+perc',enableDataNameLabel=False,
                    enableValueLabel=True,enablePercentLabel=True)
                put(objects,'legend',displayMode='inline',position='top',width=0,
                    height=compact_legend_height(objects,body.get('objects',{})))
                decision += '; category names in legend only; slice values and percentages retained'
            elif legend=='hide':
                put(objects,'labels',show=True,ensureBackwardsCompatibility=False,
                    mode='name+value+perc',enableDataNameLabel=True,
                    enableValueLabel=True,enablePercentLabel=True)
                decision += '; slice labels identify categories'
    elif legend=='show':raise ValueError('This product has no bundled legend object; do not copy another product\u2019s properties.')
    if profile=='stacked':
        stack=preset.get('conditionalProfiles',{}).get('stacked')
        if not stack:raise ValueError('No stacked profile for this product.')
        if not series:raise ValueError('Stack styling requires at least one bound numeric series.')
        if len(series)<2 and not categorical:raise ValueError('A stack needs a categorical split or multiple comparable measures.')
        merge_objects(objects,stack['objects'])
        for role in series:
            index=int(role.removeprefix('Values'))
            for group,properties in stack.get('boundSeriesProperties',{}).items():
                put(objects,group,**{key.format(n=index):value for key,value in properties.items()})
            # Desktop may normalize per-series inheritance flags when saving.
            # Persist the actual label styling with the bound slot instead of
            # relying on a flag to keep inheriting global defaults.
            for group in ('seriesValueLabelsDefault','seriesTotalValueLabelsDefault'):
                target=next(entry['properties'] for entry in objects[group] if not entry.get('selector'))
                base={key:copy.deepcopy(value) for key,value in target.items()
                      if not re.search(r'\d$',key) and key not in ('default','seriesValueLabelSettingSelector','seriesTotalValueLabelSettingSelector')}
                target.update({key+str(index):value for key,value in base.items()})
                put(objects,group,**{f'useDefaults{index}':False})
            put(objects,'seriesDefault',**{f'splitByLegend{index}':categorical})
        put(objects,'seriesDefault',splitByLegend=categorical)
    labelled=list(series)
    supported=bool(series) and len(policy.get('comparableSeriesRoles',[]))==25
    if supported:
        if label_series=='auto':
            if profile=='standard' and len(series)>1 and setting(objects,'legend','show') is True:
                raise ValueError('Choose --label-series ValuesN, a bound-role list, or all based on analytical meaning; multiple series cannot be selected by binding order.')
        elif label_series=='all':
            labelled=list(series)
        else:
            labelled=label_series.split(',')
            if not labelled or len(labelled)!=len(set(labelled)) or any(role not in series for role in labelled):
                raise ValueError('Label series must be auto, all, or unique bound ValuesN roles separated by commas.')
        for role in series:
            index=int(role.removeprefix('Values'));enabled=role in labelled
            # Materialize both declared direct and normalized locations where supplied.
            if 'seriesDefault' in objects:
                put(objects,'seriesDefault',**{f'valueLabelsEnabled{index}':enabled})
                if labelled!=series:
                    # Explicit label switches need customized slots to take effect.
                    # Preserve the base type so Line cannot inherit a column slot.
                    put(objects,'seriesDefault',**{f'customize{index}':True, f'useDefaults{index}':False,
                        f'type{index}':setting(objects,'seriesDefault','type')})
                    for entry in objects.get('seriesValueLabelsDefault',[]):
                        if entry.get('selector'):continue
                        base={key:copy.deepcopy(value) for key,value in entry['properties'].items()
                              if not re.search(r'\d$',key) and key not in ('default','seriesValueLabelSettingSelector')}
                        entry['properties'].update({key+str(index):value for key,value in base.items()})
            if 'seriesValueLabelsDefault' in objects:
                # Saved label-card switches can override the series enabling flag.
                # Set after style inheritance so a copied show value cannot undo selection.
                put(objects,'seriesValueLabelsDefault',**{f'show{index}':enabled})
            if f'series{index}' in objects or 'seriesDefault' not in objects:
                put(objects,f'series{index}',valueLabelsEnabled=enabled)
    elif label_series!='auto':
        raise ValueError('Explicit label-series selection requires a supported bound multi-series product.')
    if series_treatment not in ('auto','preserve','area','line','columns'):
        raise ValueError('Unknown series treatment.')
    single = len(series)==1 and not categorical and profile=='standard' and not counts.get('referenceValue',0)
    eligible = preset['name'] in ('timeline-standard','timeseries-standard','line-standard')
    actual_context=default_facts(preset['name'].removesuffix('-standard'),len(series),categorical,bool(counts.get('referenceValue',0)),profile=='stacked')
    if planning_context is not None and (not eligible or planning_context != actual_context):
        raise ValueError('Planning series context differs from actual bindings/profile; reassess the sketch before authoring.')
    treatment = None
    resolved_default = None
    if default_resolution is not None and not (eligible and single):
        raise ValueError('Planning default resolution no longer matches the bound series/category/profile context.')
    if eligible and single:
        n=int(series[0].removeprefix('Values'))
        incoming=body.get('objects',{})
        active_slot=setting(incoming,'seriesDefault',f'customize{n}') is True and setting(incoming,'seriesDefault',f'useDefaults{n}') is not True
        explicit=(setting(incoming,'seriesDefault',f'type{n}') if active_slot else None) or setting(incoming,f'series{n}','type') or setting(incoming,'seriesDefault','type')
        context=default_facts(preset['name'].removesuffix('-standard'),len(series),categorical)
        resolved_default=resolve_default(context,series_decision)
        if default_resolution is not None and default_resolution != resolved_default:
            raise ValueError('Planning default resolution differs from actual bindings/exception; reconcile the plan before authoring.')
        if series_decision is not None and series_decision['basis']=='preserve_existing' and explicit!=series_decision['treatment']:
            raise ValueError('Preservation evidence must match the actual incoming existing treatment, including under auto.')
        if series_treatment=='preserve':
            validate_exception(series_decision,explicit)
            if series_decision['basis']!='preserve_existing' or explicit is None:
                raise ValueError('preserve needs a predating artifact and an actual incoming treatment.')
            treatment=explicit
        elif series_treatment=='auto':
            # An incoming type is a setting, not proof of who chose it.
            treatment=resolved_default['resolved_treatment']
        else:
            treatment=series_treatment
            if treatment!='area':validate_exception(series_decision,treatment)
        if treatment!=resolved_default['resolved_treatment']:
            raise ValueError('Requested series treatment differs from the shared default/exception decision.')
        if 'seriesDefault' in objects:
            put(objects,'seriesDefault',type=treatment,**{f'type{n}':treatment,f'customize{n}':True,f'useDefaults{n}':False})
        put(objects,f'series{n}',type=treatment)
        if treatment=='area':
            # Column gradients have their own opaque profile. Area retains its
            # lighter fill and must not inherit the column endpoint adjustment.
            put(objects,'fillSettings',gradient='derived',opacity=0,gradientMode='vertical',
                gradientStep=0,baseColorLightnessAdjustment=50,
                baseColorHueAdjustment=50,baseColorSaturationAdjustment=50)
            put(objects,f'series{n}',lineWidth=2,fillColorOpacity=35)
            if 'seriesDefault' in objects:
                put(objects,'seriesDefault',lineWidth=2,fillColorOpacity=35,**{f'lineWidth{n}':2,f'fillColorOpacity{n}':35})
            if series_color:
                if not re.fullmatch(r'#[0-9A-Fa-f]{6}',series_color):raise ValueError('Series color must be #RRGGBB.')
                for prop in ('lineColor','fillColor'):
                    objects[f'series{n}'][0]['properties'][prop]={'solid':{'color':literal(series_color)}}
    elif series_treatment not in ('auto','preserve') or series_color:
        raise ValueError('Explicit single-series styling needs one un-split Line, Timeline or TimeSeries measure.')
    if series_color and treatment!='area':raise ValueError('series-color requires an area treatment.')
    # Materialize placement for ordinary columns too. Existing direct label cards
    # and normalized slots can otherwise retain a superseded stack treatment.
    # Respect product-specific schemas and leave line/area placement alone.
    slug=preset['name'].removesuffix('-standard')
    caps_path=Path(__file__).resolve().parent.parent/'references'/'capabilities'/f'{slug}.json'
    caps=json.loads(caps_path.read_text(encoding='utf-8-sig'))['objects'] if caps_path.is_file() else {}
    for role in series:
        n=int(role.removeprefix('Values'))
        series_type=setting(objects,f'series{n}','type') or setting(objects,'seriesDefault',f'type{n}') or setting(objects,'seriesDefault','type')
        if series_type!='columns':continue
        groups=('seriesValueLabelsDefault','seriesTotalValueLabelsDefault') if profile=='stacked' else ('seriesValueLabelsDefault',)
        for group in groups:
            placement=setting(objects,group,'valueLabelPosition')
            if placement is None:continue
            if f'valueLabelPosition{n}' in caps.get(group,{}):
                put(objects,group,**{f'valueLabelPosition{n}':placement,f'useDefaults{n}':False})
            direct=group.replace('Default',str(n))
            if 'valueLabelPosition' in caps.get(direct,{}):
                put(objects,direct,valueLabelPosition=placement)
    if preset.get('name') in ('combo-standard','combo-bar-standard','timeline-standard','timeseries-standard'):
        radius=0 if profile=='stacked' else 8
        for role in series:
            n=int(role.removeprefix('Values'))
            # A direct slot created by treatment resolution must not fall back
            # to the manufacturer's square corners when inheritance is disabled.
            put(objects,f'series{n}',cornerRadius=radius)
            if 'seriesDefault' in objects:
                put(objects,'seriesDefault',**{f'cornerRadius{n}':radius})
    # Breadcrumb navigation owns the top band; incoming opt-in must survive preset application.
    breadcrumb = setting(body.get('objects',{}),'breadcrumb','show')
    if breadcrumb is None:
        breadcrumb = setting(objects,'breadcrumb','show')
    if breadcrumb is True and 'breadcrumb' in objects:
        put(objects,'breadcrumb',show=True)
        if setting(objects,'legend','show') is True:
            put(objects,'legend',position='bottom')
    result['resolution']={'labelSeriesPolicy':label_series,'labelledSeries':labelled,'profile':profile,'legend':setting(objects,'legend','show'),
        'labelClearanceReview':'Ordinary values/additive totals outside the terminal edge; optional segment labels fully inside with breathing room. Review smallest marks after save at intended page scale; automatic omission and placement settings are not proof.',
        'seriesTreatment':treatment,'seriesColor':series_color,'defaultResolution':resolved_default,
        'legendReason':decision,'legendException':legend_reason,'boundComparableSeries':series,'categoricalSplit':categorical,
        'limits':'Resolved configuration only; validate schema/model and review the rendered report. Existing overrides and generated series still need reconciliation.'}
    return result
