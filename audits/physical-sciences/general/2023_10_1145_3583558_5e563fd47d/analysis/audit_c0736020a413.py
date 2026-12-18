# Standalone audit recomputation for evaluation-practice statistics.
# All numbers below are hardcoded from the paper's text/figures (Sections 3.1,4,5, Supp 7.2).
import math
from collections import defaultdict

print("== Corpus funnel (Fig.1 / Sec.3.1) ==")
print("606-112 =",606-112,"(reported 494)")
print("494-133 =",494-133,"(reported 361)")
print("361-49  =",361-49,"(reported 312 introducing); 312+49 =",312+49)

print("\n== Fig.4a venue totals (361) ==")
venues_total={"NeurIPS":66,"AAAI":48,"ACL":36,"ICML":35,"KDD":35,"CVPR":31,"IJCAI":31,"SIGIR":19,"ICDM":18,"ICLR":18,"ICCV":13,"WWW":11}
print("sum =",sum(venues_total.values())," mean =",361/12)

print("\n== Fig.4 per-year included / non-introducing / introducing ==")
included=[5,3,12,21,71,106,143]      # 2014..2020, from Fig.4a lines
nonintro=[0,0,0,1,3,16,29]           # Fig.4b labels
introducing=[a-b for a,b in zip(included,nonintro)]
print("included sum",sum(included),"non-intro sum",sum(nonintro),"introducing",introducing,"sum",sum(introducing))

print("\n== Sec.5 rates (denominator 312) ==")
for label,k in [("quantitative (Fig.6b bars 73+56+33+16+1+2)",73+56+33+16+1+2),("anecdotal-only (Fig.8 reconstruction)",102),("user study (Fig.8 reconstruction)",70)]:
    print(f"{label}: {k}/312 = {100*k/312:.2f}% -> {round(100*k/312)}%")
print("domain experts 16/70 =",f"{100*16/70:.2f}% -> {round(100*16/70)}%")
print("Fig.6b 1-2 properties:",73+56,"of",73+56+33+16+1+2,f"= {100*(73+56)/181:.1f}% (majority)")

print("\n== Fig.6b property ranking (segment heights x column multiplicity, cols 1-4) ==")
# exact integer evaluations decoded from Fig.6b stacked segments
ranking={"Coherence":86,"Output-completeness":68,"Correctness":51,"Compactness":45,"Covariate complexity":25,"Reasoning-completeness":20,"Contrastivity":20}
print(sorted(ranking.items(),key=lambda kv:-kv[1]))
print("cols1-4 evaluations check: 73+2*56+3*33+4*16 =",73+112+99+64,"; decoded top7 sum + remaining properties (12+12+3+3+2+1) = 348")

print("\n== Fig.5 GRIM at N=312 (1% bin width = 3.12 papers, always feasible) & sums ==")
fig5={"explanations":[27,21,21,12,11,10,9,7,5,5,5,5,4,4],"tasks":[63,10,9,6,6,5,5,5,3,2,1],"data":[41,31,22,13,10,10,7,6,2],"models":[75,17,15,6,5,4,3],"problems":[64,30,13,5],"methods":[50,49,6]}
for k,v in fig5.items(): print(k,"sum=",sum(v),"(>100 expected: Fig.5 caption states categories are non-exclusive)")

print("\n== Fig.8 integer reconstruction (one consistent assignment) ==")
fig8={ # venue: (venue total361, introducing n, user, anecdotal)
 "NeurIPS":(66,53,14,13),"AAAI":(48,44,11,15),"ACL":(36,27,9,9),"ICML":(35,27,5,8),"KDD":(35,33,9,10),
 "CVPR":(31,30,4,6),"IJCAI":(31,25,3,11),"SIGIR":(19,15,4,7),"ICDM":(18,17,1,9),"ICLR":(18,17,4,4),
 "ICCV":(13,13,2,4),"WWW":(11,11,4,6)}
for v,(tot,n,u,a) in fig8.items():
    print(f"{v:8s} n={n} user {u}/{n}={100*u/n:.1f}% anec {a}/{n}={100*a/n:.1f}% nonintro={tot-n}")
print("sum introducing =",sum(v[1] for v in fig8.values())," user =",sum(v[2] for v in fig8.values())," anecdotal =",sum(v[3] for v in fig8.values())," non-intro =",sum(v[0]-v[1] for v in fig8.values()))

print("\n== Fig.6a per-year integer counts at introducing denominators 2016-2020 ==")
den=[12,20,68,90,114]
quant=[5,12,38,55,68]; anec=[6,8,25,25,36]; user=[3,4,17,19,24]
for lab,arr in [("quant",quant),("anec",anec),("user",user)]:
    print(lab, [f"{100*k/d:.1f}%" for k,d in zip(arr,den)], "sum2016-20 =",sum(arr))
print("residual qualitative-only 2016-20 per year:",[d-q-a for d,q,a in zip(den,quant,anec)]," total 312-181-102 =",312-181-102)

print("\n== Supp 7.2: 82% of 49 ==")
print("40/49 =",f"{100*40/49:.2f}% -> {round(100*40/49)}%")

print("\n== Inter-rater (Supp 7.3.3): table a=18,b=2,c=11,d=50 (agreements 68/81) ==")
a,b,c,d=18,2,11,50; n=81; po=(a+d)/n
p1=(a+b)/n; p2=(a+c)/n; pe=p1*p2+(1-p1)*(1-p2); kappa=(po-pe)/(1-pe)
mcc=(a*d-b*c)/math.sqrt((a+b)*(c+d)*(a+c)*(b+d))
print(f"po={po:.4f} kappa={kappa:.4f} MCC={mcc:.4f}  (reported 0.625 / 0.647)")
