import math
from scipy import stats

print("=== Table6 GCB avg check ===")
# decades, fCO2, GOBM, GCB
rows=[("1990s",2.3,2.0,2.1),("2000s",2.4,2.1,2.3),("2013-22",3.1,2.6,2.8),("2022",3.1,2.5,2.8)]
for lab,f,g,gcb in rows:
    print(lab, f"f-g={f-g:.2f} avg={(f+g)/2:.3f} GCB={gcb} avg-GCB={(f+g)/2-gcb:.3f}")

print("\n=== Table7 BIM ===")
# EFOS ELUC GATM SOCEAN SLAND BIM table
t7={
 "1960s":(3,1.5,1.7,1.1,1.3,0.4),
 "1970s":(4.7,1.3,2.8,1.4,2.0,-0.2),
 "1980s":(5.5,1.4,3.4,1.9,1.9,-0.2),
 "1990s":(6.4,1.6,3.1,2.1,2.5,0.2),
 "2000s":(7.8,1.4,4.0,2.3,2.9,0.0),
 "2013-22":(9.6,1.3,5.2,2.8,3.3,-0.4),
 "2022":(9.9,1.2,4.6,2.8,3.8,-0.1),
 "2023":(10,1.1,5.1,2.9,2.9,0.3),
}
for k,(e,l,a,o,s,b) in t7.items():
    calc=e+l-(a+o+s)
    print(k, f"calc={calc:.1f} table={b} diff={calc-b:.1f} oceanShare={o/(e+l)*100:.1f}%")

print("\nExec summary ocean 2.9 share:",2.9/10.9*100)
print("Table ocean 2.8 share:",2.8/10.9*100)

print("\n=== Trend ratios and diff (treating quoted +-1sig as uncertainty of ensemble mean) ===")
for lab,g,gs,f,fs in [("since2002",0.24,0.07,0.48,0.11),("since2010",0.16,0.15,0.42,0.18)]:
    diff=f-g; se=math.sqrt(gs**2+fs**2); z=diff/se; p=2*(1-stats.norm.cdf(abs(z)))
    ratio=f/g
    # log ratio se
    selog=math.sqrt((gs/g)**2+(fs/f)**2)
    lo=math.exp(math.log(ratio)-1.96*selog); hi=math.exp(math.log(ratio)+1.96*selog)
    print(lab, f"ratio={ratio:.3f} diff={diff:.2f} se_diff={se:.3f} z={z:.2f} p={p:.3f} 95%CI diff [{diff-1.96*se:.2f},{diff+1.96*se:.2f}] ratio95 [{lo:.2f},{hi:.2f}]")
    print("  GOBM alone z vs0",g/gs,"p",2*(1-stats.norm.cdf(abs(g/gs))))
    print("  fCO2 alone z vs0",f/fs,"p",2*(1-stats.norm.cdf(abs(f/fs))))
    print("  avg trend",(g+f)/2)

print("\n=== If +- are ensemble SDs, SEmean (N GOBM10 fCO2 7) sensitivity ===")
for lab,g,gs,f,fs in [("since2002",0.24,0.07,0.48,0.11),("since2010",0.16,0.15,0.42,0.18)]:
    se=math.sqrt(gs**2/10+fs**2/7); z=(f-g)/se; p=2*(1-stats.norm.cdf(abs(z)))
    print(lab, f"se={se:.3f} z={z:.2f} p={p:.4f}")

print("\n=== Regional lat-band sums vs global Table6/5 ===")
# ocean north trop south
print("GOBM ocean",1.2-0.03+1.4,"global2.6")
print("fCO2 ocean",1.3+0.2+1.6,"global3.1")
print("Inv ocean as printed",1.2-0.3+1.5,"global3.0")
print("Inv ocean if tropics +0.3",1.2+0.3+1.5)
print("DGVM net land",1.0+0.6+0.05,"global DGVM net1.7")
print("Inv net land",1.6+0.03+0.02,"global inv land1.6")
print("Tropical inv central -0.3 in [-0.1,0.8]?", -0.1<=-0.3<=0.8)

print("\n=== RECCAP ocean basin sums ===")
print("GOBM S.P.A.I.A",1.0+0.5+0.5+0.3+0.1,"global2.6")
print("fCO2",1.1+0.7+0.8+0.3+0.2,"global3.1")
print("Inv",1.0+0.6+0.8+0.4+0.1,"global3.0")

print("\n=== O2 ===")
print("Table6 ocean O2 3.3 +-0.5 ; text 3.5+-0.6 diff",3.5-3.3)
print("O2 total land1.2+ocean3.3=",1.2+3.3," vs text total4.5")
print("O2 total if ocean3.5=",1.2+3.5)
print("unc total table ocean/land",math.sqrt(0.5**2+0.8**2))
print("unc total text ocean/land(0.8)",math.sqrt(0.6**2+0.8**2))

print("\n=== 3.8 derived ===")
print("EFOS-GATM",9.6-5.2,"unc",math.sqrt(0.5**2+0.02**2))
print("SOCEAN+SLAND-ELUC",2.8+3.3-1.3,"unc",math.sqrt(0.4**2+0.8**2+0.7**2))
print("SLAND-ELUC",3.3-1.3,"unc",math.sqrt(0.8**2+0.7**2))
print("EFOS-GATM-SOCEAN",9.6-5.2-2.8,"unc",math.sqrt(0.5**2+0.02**2+0.4**2))
print("ESM net ocean+land",2.6+2.4)

print("\n=== Mean offset rounding intervals ===")
# fCO2 3.1 means true [3.05,3.15), GOBM2.6 [2.55,2.65) diff [0.40,0.60] approx
print("2013-22 table diff range",3.05-2.65,3.15-2.55,"text0.57 inside?")
print("2022 diff range",3.05-2.55,3.15-2.45)
print("1990s diff range",2.25-2.05,2.35-1.95)
