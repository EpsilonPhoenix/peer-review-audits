import math
# Table gaps
print("T7 3D-2D PointNet",74.3-61.6)
print("T7 PointNet no mask - ConvNet no mask",33.5-18.3)
print("T9 rot alone-none",48.1-12.5,"cent alone-none",64.6-12.5,"both-none",71.5-12.5)
print("T9 rot after cent",71.5-64.6,"cent after rot",71.5-48.1,"TNet after both",74.3-71.5)
print("interaction both - rot alone - cent alone + none =",71.5-48.1-64.6+12.5)
print("T10 clsreg-regr",71.8-62.9,"normalized-clsreg",72.2-71.8,"corner-norm",74.3-72.2)
print("T17 seg v2-v1 (box v1)",91.0-90.6,"box v2-v1 segv1",76.0-74.3," segv2 box",77.1-74.7," boxv2 segv2box",77.1-76.0)
# unpaired SE
def se_diff(p1,p2,n):
    return math.sqrt(p1*(1-p1)/n+p2*(1-p2)/n)*100
for label,p1,p2 in [("normalized 72.2 vs 71.8",.722,.718),("corner 74.3 vs72.2",.743,.722),("TNet 74.3vs71.5",.743,.715),("v2seg 91.0vs90.6",.910,.906)]:
    d=abs(p1-p2)*100
    for n in [1929,3769,7481]:
        se=se_diff(p1,p2,n)
        print(label,f"N={n} diff={d:.1f}pp SE_diff={se:.2f}pp z={d/se:.2f}")
    # required N per arm for z=1.96 unpaired equal n
    req=(1.96**2)*(p1*(1-p1)+p2*(1-p2))/((p1-p2)**2)
    print(label,f"required N per arm unpaired z=1.96: {req:.0f}")
# factorial missing
present={(0,0,0),(1,0,0),(0,1,0),(1,1,0),(1,1,1)}
allc=[(a,b,c) for a in (0,1) for b in (0,1) for c in (0,1)]
print("missing",[x for x in allc if x not in present], "present",len(present),"of",len(allc))
# gamma commented sweep
vals=[72.4,73.2,74.3,73.9]
print("gamma sweep range",max(vals)-min(vals))
