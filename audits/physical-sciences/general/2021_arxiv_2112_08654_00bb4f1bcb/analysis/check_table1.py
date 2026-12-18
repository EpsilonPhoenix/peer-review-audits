import json, math, re
from scipy import stats

# Load extracted Table 1 locally for audit (this is scratch analysis, not a submitted verification script)
t = json.load(open('/tmp/apr-swarm-work/paper_33bd1713911b/data/papers/arxiv_2112_08654_00bb4f1bcb/parsed/tables/table_1.json'))
def parse(s):
    if s.strip()=='-' or s.strip()=='' : return None
    m=re.search(r'([\d.]+).*?([\d.]+)\}?$', s.replace('\\scriptsize{$\\pm',' ').replace('\\bf{','').replace('{','').replace('}',''))
    # simpler: extract all numbers
    nums=re.findall(r'\d+\.\d+', s)
    if len(nums)>=2: return float(nums[0]), float(nums[1])
    if len(nums)==1: return float(nums[0]), None
    return None

rows=[]
for r in t['rows'][1:]:
    name=r[0]
    a=parse(r[2]); f=parse(r[3]); a5=parse(r[5]); f5=parse(r[6])
    rows.append((name,a,f,a5,f5))
    print(name, a,f,a5,f5)

print("\n=== Ranking per buffer block (Split buffer: 0,10,50 ; 5ds:0,5,10) ===")
blocks=[("no-buffer", rows[0:5]), ("small buffer", rows[5:11]), ("large buffer", rows[11:17])]
for label, blk in blocks:
    for ds, ai, fi in [("Split",1,2),("5ds",3,4)]:
        # ai index in tuple: a=1,f=2,a5=3,f5=4
        accs=[(r[0], r[ai][0]) for r in blk if r[ai]]
        forg=[(r[0], r[fi][0]) for r in blk if r[fi]]
        print(label, ds, "best acc", max(accs,key=lambda x:x[1]), "best (lowest) forgetting", min(forg,key=lambda x:x[1]))

print("\n=== Welch t (n=3 vs 3) L2P/L2P-R vs closest competitor, accuracy & forgetting ===")
def welch(m1,s1,m2,s2,n1=3,n2=3):
    se=math.sqrt(s1**2/n1+s2**2/n2)
    tval=(m1-m2)/se if se>0 else float('inf')
    # Welch-Satterthwaite df
    num=(s1**2/n1+s2**2/n2)**2
    den=(s1**2/n1)**2/(n1-1)+(s2**2/n2)**2/(n2-1)
    df=num/den if den>0 else 4
    p=2*stats.t.sf(abs(tval),df)
    return tval,df,p,se

for label, blk in blocks:
    ours=blk[-1]
    for ds, ai, fi in [("Split",1,2),("5ds",3,4)]:
        comp=[r for r in blk[:-1] if r[ai]]
        closest_acc=max(comp, key=lambda r:r[ai][0])
        m1,s1=ours[ai]; m2,s2=closest_acc[ai]
        tv,df,p,se=welch(m1,s1,m2,s2)
        print(f"{label} {ds} ACC ours {m1}+/-{s1} vs {closest_acc[0]} {m2}+/-{s2} diff={m1-m2:.2f} t={tv:.2f} df={df:.2f} p={p:.4g}")
        compf=[r for r in blk[:-1] if r[fi]]
        closest_f=min(compf, key=lambda r:r[fi][0])
        m1,s1=ours[fi]; m2,s2=closest_f[fi]
        tv,df,p,se=welch(m1,s1,m2,s2)
        print(f"{label} {ds} FORG ours {m1}+/-{s1} vs {closest_f[0]} {m2}+/-{s2} diff={m1-m2:.2f} t={tv:.2f} df={df:.2f} p={p:.4g}")

print("\n=== No-buffer L2P vs small-buffer rehearsal (text: 'almost all') ===")
l2p=rows[4]
for ds, ai in [("Split",1),("5ds",3)]:
    print(ds, "L2P no-buffer acc", l2p[ai][0])
    for r in rows[5:11]:
        print("  vs small-buffer", r[0], r[ai][0], "L2P higher?" , l2p[ai][0]>r[ai][0])

print("\n=== Gap to upper bound ===")
ub_split=90.85; ub5=93.93
for name,a,f,a5,f5 in rows:
    print(name, "Split gap", round(ub_split-a[0],2) if a else None, "5ds gap", round(ub5-a5[0],2) if a5 else None)

print("\n=== Parameter arithmetic ===")
D=768
for M,N,Lp,label in [(10,5,5,"CIFAR/CORe50"),(20,4,5,"5-datasets")]:
    prompts=M*Lp*D; keys=M*D; total=prompts+keys
    print(label, f"prompts={prompts} keys={keys} total={total}  (paper: 46080 / 92160)")
    # ViT-B/16 total params approx 86,564,640? compute % for reported
    for tot in [86_000_000, 85_800_000]:
        print("   pct vs",tot, round(100*total/tot,3))

print("\n=== Buffer totals ===")
print("Split CIFAR-100: 100 classes; 10/class =",10*100," 50/class=",50*100)
print("5-datasets: 5 datasets x10 classes=50 classes; 5/class=",5*50," 10/class=",10*50)

print("\n=== SD feasibility bounds (n=3, values in [0,100]) ===")
# max possible SD (sample, ddof=1) given mean m: for bounded [0,100], extremes...
# brute check: all SDs < 50*sqrt? just report max SDs
allv=[]
for name,a,f,a5,f5 in rows:
    for v in [a,f,a5,f5]:
        if v: allv.append(v)
print("n mean/sd pairs:",len(allv)," max sd",max(s for _,s in allv)," min sd",min(s for _,s in allv))
print("pairs with sd<0.1:", [(m,s) for m,s in allv if s<0.1])

print("\n=== GRIM-style: mean over 3 runs, Split test 10000 images ===")
# If final avg acc = accuracy on 10000 test images, one run increments 0.01; mean of 3 increments 0.00333.
# Rounded to 2dp always attainable? Check nearest attainable to each reported mean within rounding tolerance 0.005
def grim(mean, denom_total):
    # attainable means k/denom_total for integer k
    k=round(mean/100*denom_total)
    return abs(k/denom_total*100-mean)
for name,a,f,a5,f5 in rows[:6]:
    print(name, "SplitAcc grim diff (10000*3)", grim(a[0],30000))
