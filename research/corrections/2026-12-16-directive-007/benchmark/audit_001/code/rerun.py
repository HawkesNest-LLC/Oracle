"""Rerun archived code on copies; compare with archived results field by field."""
import json,subprocess,sys,hashlib
from pathlib import Path
R=Path('/home/claude/hawkesnest-llc/oracle/research'); A=Path('/home/claude/audit')
def leaves(x,p=''):
    if isinstance(x,dict):
        for k,v in x.items(): yield from leaves(v,f'{p}/{k}')
    elif isinstance(x,list):
        for i,v in enumerate(x): yield from leaves(v,f'{p}/{i}')
    else: yield p,x
def cmp(a,b):
    a,b=dict(leaves(a)),dict(leaves(b)); d=[]
    for k in sorted(set(a)|set(b)):
        x,y=a.get(k),b.get(k)
        if x!=y: d.append((k,x,y))
    num=[abs(x-y) for _,x,y in d if isinstance(x,(int,float)) and isinstance(y,(int,float))]
    return {'fields':len(a),'differing':len(d),'max_numeric_diff':max(num,default=0),'nonnumeric':[t for t in d if not isinstance(t[1],(int,float))]}
subprocess.run([sys.executable,A/'scratch001/run.py'],check=True,stdout=subprocess.DEVNULL)
print('001A',cmp(json.loads((R/'fcc/FCC-WIT-001A/results.json').read_text()),json.loads((A/'scratch001/results.json').read_text())))
for js,arch in (('replicate.js','phase-ii/verification-001/results.json'),('benchmark.js','phase-ii/OF-EXP-002/results.json')):
    o=json.loads(subprocess.run(['node',A/'scratch_js'/js],check=True,capture_output=True,text=True).stdout)
    print(js,cmp(json.loads((R/arch).read_text()),o))
