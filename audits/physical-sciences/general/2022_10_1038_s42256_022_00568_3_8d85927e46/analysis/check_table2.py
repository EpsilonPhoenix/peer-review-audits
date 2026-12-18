import math
T={
 "None":((84.32,.99),(60.13,1.66),(19.89,.02)),
 "Joint":((99.67,.03),(98.59,.05),(98.17,.04)),
 "Separate":((99.57,.03),None,None),
 "XdG":((99.10,.10),None,None),
 "EWC":((99.06,.15),(63.03,1.58),(20.64,.52)),
 "SI":((99.20,.11),(66.94,1.13),(21.20,.57)),
 "LwF":((99.60,.03),(71.18,1.42),(21.89,.32)),
 "FROMP":((99.12,.13),(84.86,1.02),(77.38,.64)),
 "DGR":((99.50,.03),(95.57,.30),(90.35,.24)),
 "BI-R":((99.61,.03),(97.26,.15),(94.41,.15)),
 "ER":((98.98,.07),(93.75,.24),(88.79,.20)),
 "A-GEM":((98.54,.10),(87.67,1.33),(65.10,3.64)),
 "GenClf":(None,None,(93.82,.06)),
 "iCaRL":(None,None,(92.49,.12)),
}
def diff_t(a,b,idx):
    ma,sa=T[a][idx]; mb,sb=T[b][idx]
    d=ma-mb; se=math.hypot(sa,sb)
    return d,se,d/se
print("== EWC/SI vs Joint (task) and vs None (domain,class) ==")
for m in ["EWC","SI"]:
    d,se,t=diff_t(m,"Joint",0); print(m, "vs Joint task diff", round(d,2), "se", round(se,3), "t", round(t,2))
    for i,lab in [(1,"domain"),(2,"class")]:
        d,se,t=diff_t(m,"None",i); print(" ",m,"vs None",lab,"diff",round(d,2),"se",round(se,3),"t",round(t,2))
print("\n== ER vs A-GEM, ER vs FROMP ==")
for other in ["A-GEM","FROMP"]:
    for i,lab in enumerate(["task","domain","class"]):
        d,se,t=diff_t("ER",other,i); print("ER-",other,lab, round(d,2), "se",round(se,3),"t",round(t,2))
print("\n== iCaRL vs ER class ==")
d,se,t=diff_t("iCaRL","ER",2); print(round(d,2),round(se,3),round(t,2))
print("\n== GenClf/BI-R etc class top ==")
d,se,t=diff_t("BI-R","GenClf",2); print("BI-R-GenClf class",round(d,2),round(se,3),round(t,2))
print("\n== monotonic task>domain>class ==")
for m,v in T.items():
    if all(x is not None for x in v):
        print(m, v[0][0]>v[1][0]>v[2][0], [x[0] for x in v])
print("\n== rankings per scenario (excl baselines) ==")
for i,lab in enumerate(["task","domain","class"]):
    r=sorted(((v[i][0],m) for m,v in T.items() if m not in ("None","Joint") and v[i] is not None),reverse=True)
    print(lab, r)
print("\n== task vs Separate 99.57 ==")
for m,v in T.items():
    if v[0] and m not in ("Separate","None","Joint"):
        print(m, v[0][0], "above" if v[0][0]>99.57 else "below")
print("\n== LwF vs Separate, BI-R vs Separate ==")
for m in ["LwF","BI-R","DGR"]:
    d,se,t=diff_t(m,"Separate",0); print(m, round(d,2), round(se,3), round(t,2))
