import json, re, math
base='/tmp/apr-swarm-work/paper_33bd1713911b/data/papers/arxiv_2112_08654_00bb4f1bcb/'
t=json.load(open(base+'parsed/tables/table_1.json'))
def parse(s):
    nums=re.findall(r'\d+\.\d+', s)
    if len(nums)>=2: return float(nums[0]), float(nums[1])
    if len(nums)==1: return float(nums[0]), None
    return None
rows=[]
for r in t['rows'][1:]:
    rows.append((r[0], parse(r[2]), parse(r[3]), parse(r[5]), parse(r[6])))

print("=== Bounds: mean +/- SD within [0,100]? ===")
bad=[]
for name,a,f,a5,f5 in rows:
    for lab,v in [("accS",a),("forgS",f),("acc5",a5),("forg5",f5)]:
        if v and v[1] is not None:
            if v[0]-v[1] < -1e-9 or v[0]+v[1] > 100+1e-9: bad.append((name,lab,v))
print("violations:", bad)

print("\n=== Monotonicity small->large buffer per method ===")
# rows indices: small block 5..10 (5 rehearsal + ours), large 11..16
for i in range(5,11):
    s=rows[i]; l=rows[i+1]
    print(s[0][:20], "Split acc", s[1][0],"->",l[1][0], l[1][0]-s[1][0], "| 5ds acc", s[3][0],"->",l[3][0], round(l[3][0]-s[3][0],2),
          "| Split forg", s[2][0] if s[2] else None,"->",l[2][0] if l[2] else None, "| 5ds forg", s[4][0] if s[4] else None,"->",l[4][0] if l[4] else None)

print("\n=== GRIMMER-style feasibility n=3, Split accuracy denom 10000/run ===")
# For each reported mean/SD, search integer triples (counts) near mean with rounding to reported mean/SD (2dp)
def feasible(mean, sd, denom=10000):
    # triple counts sum approx mean/100*denom*3; search spread
    # accuracy in percent per run = k/denom*100 = k/100
    target_sum = round(mean/100*denom*3)
    sols=[]
    # deviations in counts: try d1 in range covering sd; brute over middle values coded simply:
    # Enumerate k2=k1.. etc using offsets -10..10 counts (0.1%) sufficient for sd up to ~2?
    base=target_sum//3
    for a in range(-300,301):
        for b in range(-300,301):
            k1,k2=base+a, base+b; k3=target_sum-k1-k2
            if k3<0 or k3>3*denom: continue
            vals=[k/denom*100 for k in (k1,k2,k3)]
            m=sum(vals)/3
            s=math.sqrt(sum((x-m)**2 for x in vals)/2)
            if round(m,2)==round(mean,2) and round(s,2)==round(sd,2):
                sols.append((vals,m,s)); return sols[0]
    return None

for name,a,f,a5,f5 in rows:
    if a and a[1] is not None:
        sol=feasible(a[0],a[1])
        print(name[:25], "SplitAcc", a, "feasible" if sol else "NOT FOUND in search", sol[0] if sol else "")

print("\n=== Cross-table consistency (Table1 vs Table2/Table5 values in paper.md) ===")
md=open(base+'parsed/paper.md').read()
for token in ["83.83","90.85","81.14","4.64","93.93"]:
    print(token, "occurrences in paper.md:", md.count(token))

print("\n=== Bold check: bolded accuracy should be block max, bolded forgetting block min ===")
blocks=[rows[0:5],rows[5:11],rows[11:17]]
for bi,blk in enumerate(blocks):
    for ds,ai,fi in [("Split",1,2),("5ds",3,4)]:
        ours=blk[-1]
        print(bi,ds,"ours acc",ours[ai][0],"is max?", ours[ai][0]==max(r[ai][0] for r in blk),
              "ours forg",ours[fi][0],"is min?", ours[fi][0]==min(r[fi][0] for r in blk if r[fi]))

print("\n=== DER++/ER/GDumb Split large-buffer vs ResNet18 upper bound 80.41 (Table 2) ===")
print("If those baselines were ResNet18, sequential acc exceeding joint ResNet upper-bound would be anomalous; values:")
for r in [rows[11],rows[12],rows[14]]:
    print(r[0], r[1][0], "exceeds 80.41 by", round(r[1][0]-80.41,2))
print("=> consistent with paper statement all compared methods based on pre-trained models (ViT regime, upper 90.85)")
