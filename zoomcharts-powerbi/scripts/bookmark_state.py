"""Build a supported visual-state fragment from an intended PBIR baseline.

Not a complete bookmark or a product-internal zoom snapshot. Callers supply
the actual baseline filter state and page/scope options through report authoring.
"""
import copy


def visual_state(visual, filters=None):
    body=visual.get('visual',visual)
    query=body.get('query',{})
    state={'singleVisual':{'objects':{'merge':copy.deepcopy(body.get('objects',{}))}}}
    single=state['singleVisual']
    single['activeProjections']={}
    for role,entry in query.get('queryState',{}).items():
        fields=[]
        for projection in entry.get('projections',[]):
            if not projection.get('field'):raise ValueError('Baseline projection needs its actual field expression')
            fields.append(copy.deepcopy(projection['field']))
        single['activeProjections'][role]=fields
    sorts=[]
    for clause in query.get('sortDefinition',{}).get('sort',[]):
        if clause.get('direction') not in ('Ascending','Descending') or not clause.get('field'):
            raise ValueError('Baseline sort needs a field and supported direction')
        sorts.append({'Expression':copy.deepcopy(clause['field']),
                      'Direction':2 if clause['direction']=='Descending' else 1})
    if sorts:single['orderBy']=sorts
    if filters is not None:state['filters']=copy.deepcopy(filters)
    return state
