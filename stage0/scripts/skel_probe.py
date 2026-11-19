import glob,os,sys
from collections import Counter,defaultdict
JN=["PELVIS","SPINE_NAVEL","SPINE_CHEST","NECK","CLAVICLE_L","SHOULDER_L","ELBOW_L","WRIST_L","HAND_L","HANDTIP_L","THUMB_L","CLAVICLE_R","SHOULDER_R","ELBOW_R","WRIST_R","HAND_R","HANDTIP_R","THUMB_R","HIP_L","KNEE_L","ANKLE_L","FOOT_L","HIP_R","KNEE_R","ANKLE_R","FOOT_R","HEAD","NOSE","EYE_L","EAR_L","EYE_R","EAR_R"]
files=[]
for d in sys.argv[1:]: files+=glob.glob(os.path.join(d,'*.txt'))
ids=sorted(int(os.path.basename(f)[7:13]) for f in files)
print("frames",len(ids),"range",ids[0],ids[-1],"missing within range:",ids[-1]-ids[0]+1-len(ids))
conf=defaultdict(Counter); rows=Counter(); bodies=Counter()
for f in files:
    L=[l.split() for l in open(f).read().splitlines()[1:] if l.strip()]
    rows[len(L)]+=1
    for r in L:
        bodies[r[0]]+=1; conf[int(r[1])][round(float(r[2]),2)]+=1
print("joint rows per file:",dict(rows),"BodyIDs:",dict(bodies))
print("joint conf distribution (% of frames at 0 / .33 / .67):")
for j in [3,2,1,5,6,7,9,12,13,14,16,26,27,0]:
    c=conf[j]; n=sum(c.values())
    print(f"{j:2d} {JN[j]:12s}",{k:round(100*v/n,1) for k,v in sorted(c.items())})
