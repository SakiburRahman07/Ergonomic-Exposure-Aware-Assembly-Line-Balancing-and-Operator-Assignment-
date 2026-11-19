import sys, glob, os, re, json, itertools
from collections import Counter, defaultdict
D=sys.argv[1]
FPS=30
trials={}
for f in sorted(glob.glob(os.path.join(D,'IDU*.txt'))):
    name=os.path.basename(f)[:-4]
    rows=[tuple(map(int,l.split())) for l in open(f) if l.strip()]
    trials[name]=rows
print("trials",len(trials))
bad=[n for n,r in trials.items() if any(len(x)!=3 for x in r)]
print("rows!=3 cols:",bad)
# frame continuity
disc=[]
for n,r in trials.items():
    fr=[x[0] for x in r]
    if fr[0]!=0 or fr!=list(range(fr[0],fr[0]+len(fr))): disc.append(n)
print("trials with non-contiguous/non-zero-start frames:",len(disc),disc[:5])
# segments
segs={}
for n,r in trials.items():
    s=[]; 
    for fr,a,rep in r:
        if s and s[-1][0]==a and s[-1][1]==rep: s[-1][3]=fr
        else: s.append([a,rep,fr,fr])
    segs[n]=s
# occurrence structure
allcnt=Counter()
per_trial_ops=[]
anom=defaultdict(list)
for n,s in segs.items():
    ops=[(a,rep) for a,rep,_,_ in s if a!=0]
    per_trial_ops.append(ops)
    c=Counter(a for a,_ in ops)
    for a,k in c.items(): allcnt[(a,k)]+=1
print("\n== number of non-zero action SEGMENTS per action per trial (action: {count:ntrials})")
for a in range(1,13):
    d={k:v for (aa,k),v in allcnt.items() if aa==a}
    print(a,dict(sorted(d.items())))
exp={a:(3 if a in(2,3) else 2 if a==11 else 1) for a in range(1,13)}
nonstd=[n for n,s in segs.items() if Counter(a for a,_,_,_ in s if a!=0)!=Counter(exp)]
print("trials deviating from 17-occurrence structure:",len(nonstd),nonstd[:10])
# rep index checks
repbad=[]
for n,s in segs.items():
    seen=defaultdict(int)
    for a,rep,_,_ in s:
        if a==0: continue
        if rep!=seen[a]: repbad.append((n,a,rep,seen[a]))
        seen[a]+=1
print("rep index != temporal occurrence index:",len(repbad),repbad[:5])
# don't care
dc=sum(1 for s in segs.values() for x in s if x[0]==0)
print("don't-care segments total:",dc," non-zero segments total:",sum(1 for s in segs.values() for x in s if x[0]!=0))
# note: consecutive same-action with same rep after a 0 gap would split segments
fragmented=Counter()
for n,s in segs.items():
    c=Counter((a,rep) for a,rep,_,_ in s if a!=0)
    for k,v in c.items():
        if v>1: fragmented[k]+=1
print("(action,rep) that appear as >1 disjoint segment in a trial (trials):",dict(fragmented))
# precedence on op level
ops=[(a,r) for a in range(1,13) for r in range(exp[a])]
first_start={n:{(a,rep):st for a,rep,st,_ in s if a!=0 and (a,rep) not in {}} for n,s in segs.items()}
# use first start frame of each op
def start_map(s):
    m={}
    for a,rep,st,en in s:
        if a!=0 and (a,rep) not in m: m[(a,rep)]=st
    return m
sm={n:start_map(s) for n,s in segs.items()}
full=[n for n in sm if all(o in sm[n] for o in ops)]
print("\ntrials containing all 17 operations:",len(full))
before=Counter(); tot=Counter()
for n in full:
    for i,j in itertools.permutations(ops,2):
        tot[(i,j)]+=1
        if sm[n][i]<sm[n][j]: before[(i,j)]+=1
fmt=lambda o:f"{o[0]}.{o[1]}"
print("\n== operation pairs whose order is NOT 100% fixed (i before j in x/N trials), only pairs i<j in nominal order")
nom={o:k for k,o in enumerate(ops)}
viol=[]
for i,j in itertools.combinations(ops,2):
    p=before[(i,j)]
    if p!=len(full): viol.append((fmt(i),fmt(j),p,len(full)))
for v in viol: print(*v)
print("n non-fixed pairs:",len(viol),"of",len(list(itertools.combinations(ops,2))))
# unique sequences
seqc=Counter(tuple(fmt(o) for o in sorted(sm[n],key=lambda o:sm[n][o])) for n in full)
print("\ndistinct 17-op orderings:",len(seqc))
for q,c in seqc.most_common(8): print(c,' '.join(q))
# also sequence of action IDs ignoring reps
seqa=Counter(tuple(a for a,_ in sorted(sm[n],key=lambda o:sm[n][o])) for n in full)
print("distinct action-ID orderings (with repeats):",len(seqa))
# blocks
b1=Counter(); 
for n in full:
    e1=max(sm[n][(a,r)] for a in range(1,5) for r in range(exp[a])); s2=min(sm[n][(a,r)] for a in range(5,9) for r in range(exp[a]))
    s1=min(sm[n][(a,r)] for a in range(1,5) for r in range(exp[a])); e2=max(sm[n][(a,r)] for a in range(5,9) for r in range(exp[a]))
    b1['B1 all before B2' if e1<s2 else 'B2 all before B1' if e2<s1 else 'interleaved']+=1
print("block structure:",dict(b1))
# durations
dur=defaultdict(list)
for n,s in segs.items():
    for a,rep,st,en in s:
        if a!=0: dur[(a,rep)].append((en-st+1)/FPS)
import statistics as S
print("\n== duration seconds per op: n, mean, sd, min, max")
for o in ops:
    d=dur[o]; print(fmt(o),len(d),round(S.mean(d),2),round(S.pstdev(d),2),round(min(d),2),round(max(d),2))
# operators
op_tr=defaultdict(list)
for n in trials: op_tr[int(re.match(r'IDU(\d+)V',n).group(1))].append(n)
print("\noperators:",len(op_tr),"trials/operator:",dict(Counter(len(v) for v in op_tr.values())))
elig=[u for u,v in op_tr.items() if sum(1 for n in v if n in full)>=3]
print("operators with >=3 complete (17-op) trials:",len(elig))
elig2=[u for u,v in op_tr.items() if sum(1 for n in v if n in full)>=2]
print("operators with >=2 complete trials:",len(elig2))
print("complete trials per operator:",{u:sum(1 for n in v if n in full) for u,v in sorted(op_tr.items())})
print("frames per trial: min/median/max",min(len(r) for r in trials.values()),S.median(len(r) for r in trials.values()),max(len(r) for r in trials.values()),"total",sum(len(r) for r in trials.values()))
json.dump({'full':full,'op_trials':{str(k):v for k,v in op_tr.items()}},open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'labels_summary.json'),'w'))
