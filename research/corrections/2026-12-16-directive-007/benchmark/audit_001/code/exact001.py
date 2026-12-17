"""FCC-WIT-001A with no sampling: population values by enumerating vote counts. Plus kernel sensitivity."""
from fractions import Fraction as F
from math import comb,log
def post(a): return [a[3-k]/(a[k]+a[3-k]) for k in range(4)]
def shock(q,r): return [(1-q)*r**d*(1-r)**(3-d)+(q if d==3 else 0) for d in range(4)]
def copy(c,m):  # prob c: all three copy ONE report of error m; else independent error m
    return [(1-c)*m**d*(1-m)**(3-d)+(c*m if d==3 else c*(1-m) if d==0 else 0) for d in range(4)]
def moments(a):
    m=sum(comb(3,d)*a[d]*F(d,3) for d in range(4)); e2=sum(comb(3,d)*a[d]*F(d*(d-1),6) for d in range(4))
    return m,(e2-m*m)/(m*(1-m))
def ev(a,p,t=F(3,4)):
    # joint P(k,y)
    br=c=cov=err=ece=0
    for k in range(4):
        p1,p0=comb(3,k)*a[3-k]/2,comb(3,k)*a[k]/2; pk=p1+p0
        br+=p1*(p[k]-1)**2+p0*p[k]**2
        w=p0 if p[k]>=F(1,2) else p1; err+=w
        ece+=pk*abs(p[k]-p1/pk)
        if max(p[k],1-p[k])>=t: cov+=pk;c+=w
        else: c+=pk/4
    return dict(brier=float(br),ece=float(ece),coverage=float(cov),cost=float(c),err=float(err))
q,r=F(1,5),F(1,8); a=shock(q,r); m,rho=moments(a); ind=post([m**d*(1-m)**(3-d) for d in range(4)])
print('moments shock',m,rho,'posteriors',[float(x) for x in post(a)])
print('exact  ',ev(a,post(a))); print('indep  ',ev(a,ind))
acc=sum(comb(3,d)*a[d] for d in (0,1)); print('majority',ev(a,[1-acc]*2+[acc]*2))
print('answer-always cost',ev(a,post(a),F(0))['cost'],'abstain-always cost 0.25')
print('threshold sweep (exact vs independence):'); 
for t in (F(6,10),F(7,10),F(72,100),F(3,4),F(8,10),F(9,10)): print('  t=%.2f'%t,ev(a,post(a),t)['cost'],ev(a,ind,t)['cost'])
b=copy(F(7,12),m); print('COPY kernel same marginal+correlation:',moments(b),'posteriors',[float(x) for x in post(b)])
print('  exact',ev(b,post(b)),'\n  indep',ev(b,ind),'\n  answer-always',ev(b,post(b),F(0))['cost'])
print('unanimous posterior by n, 001 kernel:')
for n in (1,3,5,7,9,10,11,15,20): 
    g=(1-q)*(1-r)**n; h=q+(1-q)*r**n; print('  n=%d %.4f'%(n,float(g/(g+h))), 'copy kernel %.4f'%float((F(7,12)*(1-m)+F(5,12)*(1-m)**n)/(F(7,12)+F(5,12)*((1-m)**n+m**n))))
print('006 toy: e=.125 independent n=3',float((1-r)**3/((1-r)**3+r**3)))
