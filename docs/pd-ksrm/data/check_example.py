"""An editorial check on one fictional declaration. Run with Python 3.9 or later."""
from pathlib import Path
import copy,json
home=Path(__file__).resolve().parent
def read(name):return json.loads((home/name).read_text(encoding="utf-8"))
m=read("pdksrm_architectural_mapping_registry_v1_0.json")['pdksrm_elements']
edges=read("dependency_examples.json")
example=read("example.json")
expected=['PD-KST','PD-KSRM','Reporting service design']
def errors(case):
    out=[]
    if case['lineage']!=expected:out.append("unexpected lineage for this example")
    if len(case['providers'])!=15 or any(not case['providers'].get(e['source'],'').strip() for e in edges):
        out.append("missing provider")
    if sorted(x['id'] for x in case['links'])!=sorted(x['id'] for x in edges) or any(x['state']!='declared' for x in case['links']):
        out.append("duplicate, invalid or missing dependency")
    if not case['traces'] or any(not any(t['target']==r['element'] for r in m) for t in case['traces']):
        out.append("unknown target")
    return out
if __name__=="__main__":
    if errors(example):raise ValueError(errors(example))
    print("Example declaration accepted")
    for n,reason in enumerate(["duplicate, invalid or missing dependency","missing provider","unknown target","unexpected lineage for this example"]):
        c=copy.deepcopy(example)
        if n==0:c['links'].insert(0,dict(id='E01',state='broken'))
        if n==1:c['providers']['Reality']=''
        if n==2:c['traces'][0]['target']='Undeclared'
        if n==3:c['lineage'].insert(-1,'Unlisted branch')
        if errors(c)!=[reason]:raise ValueError((n,errors(c)))
        print("Rejected",reason)
    print("These checks are local to this example. They cannot establish general conformance or runtime behavior.")
