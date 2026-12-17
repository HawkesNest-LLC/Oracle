import re
from pathlib import Path
R=Path('/home/claude/hawkesnest-llc/oracle/research')
tot=0
for p in ['papers/OF-MEM-002','papers/OF-GOV-003','papers/OF-IDR-004','papers/OF-LGI-005','papers/OF-RR-006']:
    t=(R/p/'PAPER.md').read_text(); body,rf=t.split('## References')[:2]; rf=rf.split('## Publication record')[0]
    items=[l for l in rf.splitlines() if re.match(r'(\d+\.|-) ',l)]; orphan=[]
    for l in items:
        s=re.sub(r'^(\d+\.|-) ','',l)
        if s.startswith('Hawkes'): continue
        tot+=1
        key=re.split(r'[,( ]',s)[0]; key='PROV' if key=='W3C' else key
        if key not in body: orphan.append(s[:70])
    print(p,len(items),'entries; external author/standard name never appears in body:',orphan)
    print('   mentions RR-CCS-003:','CCS-003' in t,'| confused deputy cited:', 'Hardy' in t if 'confused' in t else 'n/a')
