import math
# Table3 CIFAR-100: mean, sem, n=10
data={
 "None":[(61.43,.36),(18.42,.33),(7.71,.18)],
 "Joint":[(78.78,.25),(46.85,.51),(49.78,.21)],
 "Separate":[(76.83,.25),(None,None),(None,None)],
 "XdG":[(69.86,.34),(None,None),(None,None)],
 "EWC":[(76.34,.29),(21.65,.55),(8.24,.25)],
 "SI":[(74.84,.39),(22.58,.42),(8.10,.24)],
 "LwF":[(78.59,.24),(29.45,.39),(25.57,.27)],
 "DGR":[(71.40,.32),(20.52,.43),(9.67,.22)],
 "BI-R":[(79.14,.21),(30.26,.44),(25.81,.41)],
 "ER":[(76.43,.24),(39.00,.34),(37.57,.21)],
 "A-GEM":[(73.30,.39),(20.51,.59),(20.38,1.45)],
 "GenClf":[(None,None),(None,None),(46.83,.18)],
 "iCaRL":[(None,None),(None,None),(37.83,.21)],
}
scenarios=["Task","Domain","Class"]
# monotonic
print("=== monotonic raw Task>Domain>Class ===")
for k,v in data.items():
    vals=[x[0] for x in v if x[0] is not None]
    if len(vals)==3:
        print(k, vals, "mono_dec=", vals[0]>vals[1]>vals[2], "Domain->Class change=", round(vals[2]-vals[1],2))
print("\n=== chance-corrected (Task/Domain chance 10%, Class 1%) ===")
chance=[10,10,1]
for k,v in data.items():
    corr=[]
    for (m,s),c in zip(v,chance):
        corr.append(None if m is None else round((m-c)/(100-c)*100,2))
    if sum(x is not None for x in corr)==3:
        print(k, corr, "mono=", corr[0]>corr[1]>corr[2])
print("\n=== rankings per scenario (among listed incl baselines) ===")
for i,sc in enumerate(scenarios):
    rows=sorted([(v[i][0],k) for k,v in data.items() if v[i][0] is not None], reverse=True)
    print(sc, rows)
print("\n=== pairwise diffs (independent SEMs, z=diff/sqrt(sem1^2+sem2^2)) ===")
def z(a,b,idx):
    ma,sa=data[a][idx]; mb,sb=data[b][idx]
    d=ma-mb; se=math.sqrt(sa**2+sb**2); return d,se,d/se
pairs=[("iCaRL","ER",2),("BI-R","Joint",0),("LwF","Joint",0),("EWC","None",2),("SI","None",2),("DGR","None",0),("DGR","None",1),("DGR","None",2),("ER","A-GEM",0),("ER","A-GEM",1),("ER","A-GEM",2),("GenClf","BI-R",2),("LwF","BI-R",2),("GenClf","Joint",2),("EWC","Joint",0),("SI","Joint",0),("EWC","None",1),("SI","None",1),("Joint","Separate",0)]
for a,b,i in pairs:
    d,se,zz=z(a,b,i)
    # two-sided normal p approx
    p=math.erfc(abs(zz)/math.sqrt(2))
    print(f"{a} vs {b} {scenarios[i]}: {data[a][i]} vs {data[b][i]} diff={d:.2f} SE_diff={se:.3f} z={zz:.2f} p~{p:.3g}")
print("\n=== DGR gap to top non-baseline & to None ===")
for i,sc in enumerate(scenarios):
    top=max(v[i][0] for k,v in data.items() if k not in ("None","Joint") and v[i][0] is not None)
    print(sc, "DGR", data["DGR"][i][0], "top_method", top, "gap", round(top-data["DGR"][i][0],2), "aboveNone", round(data["DGR"][i][0]-data["None"][i][0],2))
print("\n=== Joint Domain vs Class ===")
d,se,zz=z("Joint","Joint",1) # placeholder
print("Joint Domain 46.85±0.51 Class 49.78±0.21 diff Class-Domain =",49.78-46.85,"SE_diff(indep)=",round(math.sqrt(.51**2+.21**2),3),"z=",round((49.78-46.85)/math.sqrt(.51**2+.21**2),2))
print("\n=== implied SDs n=10 ===")
for k,v in data.items():
    print(k, [None if s is None else round(s*math.sqrt(10),2) for m,s in v])
