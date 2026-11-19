import sys, itertools, math
import numpy as np
sys.argv=['x','../labels']
src=open('dag_analysis.py',encoding='utf-8').read().split('print("== operations (17)')[0]
exec(src)
rel=build(T); C,red,acyc=transitive_reduction(rel); ds=[int(d) for d in downsets(C)]
n=len(ds); Z=np.zeros((n,n),dtype=object)
for i,a in enumerate(ds):
    for j,b in enumerate(ds):
        Z[i,j]=1 if (a&b)==a else 0
i0=ds.index(0); i1=ds.index((1<<N)-1)
def M(k):
    P=np.identity(n,dtype=object)
    for _ in range(k): P=P.dot(Z)
    return P[i0,i1]
S=sum((-1)**(6-k)*math.comb(6,k)*M(k) for k in range(0,7))
print("surjective monotone assignments to 6 stations (inclusion-exclusion):",S)
print("strict-chain DP value from dag_analysis:",1075032, "match:",S==1075032)
print("K=2 check: proper nonempty downsets =",len(ds)-2)
