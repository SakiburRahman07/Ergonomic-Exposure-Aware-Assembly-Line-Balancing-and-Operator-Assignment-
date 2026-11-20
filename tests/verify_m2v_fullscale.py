"""Full-enumeration check (401,307 maps x 720 permutations) that solve_m2_variance attains the true minimum variance. v4 audit found v1 suboptimal on 2/8 crews."""
import itertools, json, sys
import numpy as np
sys.path.insert(0,'.'); sys.path.insert(0,'stage0/scripts'); a_=sys.argv; sys.argv=[a_[0],'stage0/labels']
import split_dag_v3 as s; sys.argv=a_
from src.ergo import v4tools as V
from src.ergo.dp_solver import ExactDPSolver
tr,_=s.split(0); C=s.closure(s.before_matrix(tr)==len(tr)); n=17
pm=[sum(1<<i for i in range(n) if C[i,j]) for j in range(n)]; allm=np.arange(1<<n,dtype=np.int64); ok=np.ones(1<<n,bool)
for j in range(n): ok&=(((allm>>j)&1)==0)|((allm&pm[j])==pm[j])
ideals=[int(x) for x in allm[ok]]; full=(1<<n)-1; sup={d:[e for e in ideals if e!=d and (d&e)==d] for d in ideals}
maps=[]
def dfs(c,ch):
    if len(ch)==7:
        if c==full: maps.append(tuple(ch))
        return
    for nx in sup[c]: dfs(nx,ch+[nx])
dfs(0,[0]); X=np.zeros((len(maps),n),np.int8)
for k,ch in enumerate(maps):
    for st in range(6):
        d=ch[st+1]^ch[st]
        for o in range(n):
            if (d>>o)&1: X[k,o]=st
OH=np.stack([(X==st).astype(float) for st in range(6)],1)
D=V.build(0); solver=ExactDPSolver(V.dag_closure(0)); crews=json.load(open('results/stage4_dp/crew_definitions.json'))
worse=0
for cid in (0,1,2,3,4,5,6,7):
    idx=crews[cid]['crew_indices']; t=D['t'][idx]; ST=np.einsum('ksn,wn->ksw',OH,t); best=np.inf
    for p in itertools.permutations(range(6)):
        T=ST[:,range(6),list(p)]; best=min(best,((T-T.mean(1,keepdims=True))**2).sum(1).min())
    import time; t0=time.time(); x,y,_=V.solve_m2_variance(solver,t,D["e"][idx]); print("  sec",round(time.time()-t0,2),end=" "); T=np.array([sum(t[y[st],a] for a in range(17) if x[a]==st) for st in range(6)]); got=((T-T.mean())**2).sum()
    print(cid,'brute-force min var',round(best,4),'M2v',round(got,4),'OK' if got<=best+1e-6 else 'SUBOPTIMAL'); worse+= got>best+1e-6
print('suboptimal crews:',worse)
