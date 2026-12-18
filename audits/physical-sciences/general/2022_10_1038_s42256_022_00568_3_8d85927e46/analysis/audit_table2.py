import math
# Table 2 Split MNIST: method -> (Task, Domain, Class) each (mean, sem), n=20
T={
 "None":((84.32,0.99),(60.13,1.66),(19.89,0.02)),
 "Joint":((99.67,0.03),(98.59,0.05),(98.17,0.04)),
 "Separate Networks":((99.57,0.03),(None,),(None,)),
 "XdG":((99.10,0.10),(None,),(None,)),
 "EWC":((99.06,0.15),(63.03,1.58),(20.64,0.52)),
 "SI":((99.20,0.11),(66.94,1.13),(21.20,0.57)),
 "LwF":((99.60,0.03),(71.18,1.42),(21.89,0.32)),
 "FROMP":((99.12,0.13),(84.86,1.02),(77.38,0.64)),
 "DGR":((99.50,0.03),(95.57,0.30),(90.35,0.24)),
 "BI-R":((99.61,0.03),(97.26,0.15),(94.41,0.15)),
 "ER":((98.98,0.07),(93.75,0.24),(88.79,0.20)),
 "A-GEM":((98.54,0.10),(87.67,1.33),(65.10,3.64)),
 "Generative Classifier":((None,),(None,),(93.82,0.06)),
 "iCaRL":((None,),(None,),(92.49,0.12)),
}
scen=["Task","Domain","Class"]
def z(a,b):
    if a[0] is None or b[0] is None: return None
    return (a[0]-b[0])/math.sqrt(a[1]**2+b[1]**2)
print("== rankings (excl Joint) per scenario ==")
for i,s in enumerate(scen):
    vals=sorted(((v[i][0],k) for k,v in T.items() if len(v[i])>1 and v[i][0] is not None and k!="Joint"),reverse=True)
    print(s, vals)
print("\n== drops Task->Domain, Domain->Class, Task->Class ==")
for k,v in T.items():
    if all(len(x)>1 for x in v):
        print(f"{k:8s} {v[0][0]-v[1][0]:.2f} {v[1][0]-v[2][0]:.2f} {v[0][0]-v[2][0]:.2f}")
print("\n== EWC/SI vs Joint / None (diff, indep-z) ==")
for m in ["EWC","SI"]:
    for i,s in enumerate(scen):
        print(m,s,"vsJoint diff",round(T[m][i][0]-T["Joint"][i][0],2),"z",round(z(T[m][i],T["Joint"][i]),2),
              "| vsNone diff",round(T[m][i][0]-T["None"][i][0],2),"z",round(z(T[m][i],T["None"][i]),2))
print("\n== ER vs A-GEM / FROMP / iCaRL ==")
for other in ["A-GEM","FROMP","iCaRL"]:
    for i,s in enumerate(scen):
        if len(T[other][i])>1:
            print(f"ER-{other} {s} diff {T['ER'][i][0]-T[other][i][0]:.2f} z {z(T['ER'][i],T[other][i]):.2f}")
print("\n== Task vs Separate Networks (99.57) ==")
for k,v in T.items():
    if len(v[0])>1 and k not in ("Separate Networks",):
        print(k, round(v[0][0]-99.57,2))
print("\n== implied SD = sem*sqrt(20); max SD for [0,100] given mean = sqrt(mu(100-mu)) ==")
bad=[]
for k,v in T.items():
    for i,s in enumerate(scen):
        if len(v[i])>1:
            sd=v[i][1]*math.sqrt(20); mx=math.sqrt(v[i][0]*(100-v[i][0]))
            if sd>mx: bad.append((k,s,sd,mx))
print("violations:",bad)
print("None Class implied SD",0.02*math.sqrt(20))
print("\n== EWC total drop vs LwF drop diff ==")
d_ewc=99.06-20.64; d_lwf=99.60-21.89
se=math.sqrt(0.15**2+0.52**2+0.03**2+0.32**2)
print(f"EWC drop {d_ewc:.2f} LwF drop {d_lwf:.2f} diff {d_ewc-d_lwf:.2f} indepSE {se:.2f} z {(d_ewc-d_lwf)/se:.2f}")
