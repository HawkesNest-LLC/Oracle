"""Are the archived run and REG's JS replication consistent with the exact population values?"""
from math import comb,sqrt
q,r,n=.2,.125,50000
a=[(1-q)*r**d*(1-r)**(3-d)+(q if d==3 else 0) for d in range(4)]
ex=[a[3-k]/(a[k]+a[3-k]) for k in range(4)]; ind=[.7**k*.3**(3-k)/(.7**k*.3**(3-k)+.3**k*.7**(3-k)) for k in range(4)]
def ms(p,f):
    pts=[(comb(3,k)*(a[3-k] if y else a[k])/2,f(p[k],y)) for k in range(4) for y in (0,1)]
    m=sum(w*v for w,v in pts); return m,sqrt(sum(w*(v-m)**2 for w,v in pts)/n)
br=lambda p,y:(p-y)**2
co=lambda p,y:float((p>=.5)!=y) if max(p,1-p)>=.75 else .25
obs={'archived':{'ex':(.1757057368572249,.21825),'ind':(.21295446486486486,.26671)},'REG js':{'ex':(.1747509070670318,.217525),'ind':(.21160043360116823,.265635)}}
for run,o in obs.items():
    for nm,p in (('ex',ex),('ind',ind)):
        for f,v,l in ((br,o[nm][0],'brier'),(co,o[nm][1],'cost')):
            m,s=ms(p,f); print(f'{run:9s}{nm:4s}{l:6s} exact {m:.6f} observed {v:.6f} z={(v-m)/s:+.2f}')
