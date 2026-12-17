"""Scratch audit for pkt_356563abf768 risk_estimation scope. Numbers hardcoded from paper."""
import math

print("=== Table 5 thresholds contiguity ===")
table5 = {
    "<50": [(0,2.5),(2.5,7.5),(7.5,None)],
    "50-69": [(0,5),(5,10),(10,None)],
    ">=70": [(0,7.5),(7.5,15),(15,None)],
}
for age,bands in table5.items():
    ok=all(bands[i][1]==bands[i+1][0] for i in range(len(bands)-1))
    print(age, "contiguous no gaps/overlaps:", ok, bands)

print("\n=== Text vs Table5 (50-69, >=70, <50) ===")
text = {"<50":[(0,2.5),(2.5,7.5),(7.5,None)], "50-69":[(0,5),(5,10),(10,None)], ">=70":[(0,7.5),(7.5,15),(15,None)]}
print("match:", text==table5)

print("\n=== Threshold jumps at birthdays ===")
for a,b in [(7.5,10),(10,15),(2.5,5),(5,7.5)]:
    print(f"{a} -> {b}: +{b-a} pts, x{b/a:.2f} ({(b/a-1)*100:.0f}% jump)")

print("\n=== SCORE2 age scope ===")
print("Definition 40-69 inclusive years count:", 69-40+1, "charts lowest band 40-44")
print("Recommendation wording '<70' with no lower bound would cover ages 0-69; adult ages 18-39 below definition:", list(range(18,40)), "count", len(range(18,40)))
print("But paper cautions <40 imprecise / drug treatment not usually considered")

print("\n=== Table 4 <50 range vs Table5 ===")
# a person <50 with 8% risk
risk=8.0
cat_table5 = "very high" if risk>=7.5 else "high" if risk>=2.5 else "low-to-moderate"
print(f"<50 risk {risk}% -> Table5/text category: {cat_table5}; Table4 <50 range stated 'Low- to high-risk' (max high) -> contradiction: {cat_table5=='very high'}")

print("\n=== Ethnicity / RA multipliers: simple multiplication vs hazard conversion ===")
for p in [0.025,0.05,0.075,0.10,0.15,0.20,0.40,0.52]:
    for rr in [1.7,1.5,1.3]:
        simple=p*rr
        haz=1-(1-p)**rr
        print(f"p={p:.3f} RR={rr}: simple={simple:.3f} hazard-converted={haz:.3f} diff={simple-haz:+.3f}")
    print()
print("p where simple*1.7 exceeds 1:", 1/1.7)
print("p where simple*1.5 exceeds 1:", 1/1.5)

print("\n=== Lifetime benefit: median difference vs mean difference (exponential example) ===")
# baseline hazard lam, treatment HR=0.5
lam=0.02  # per year
hr=0.5
median_base=math.log(2)/lam
median_trt=math.log(2)/(lam*hr)
mean_base=1/lam
mean_trt=1/(lam*hr)
print(f"median gain={median_trt-median_base:.2f} yr, mean gain={mean_trt-mean_base:.2f} yr, ratio={(median_trt-median_base)/(mean_trt-mean_base):.3f}")
# Weibull shape 2
# survival exp(-(t/scale)^k); median = scale*(ln2)^(1/k); mean=scale*Gamma(1+1/k)
k=2.0; scale=50.0
from math import gamma
med_base=scale*(math.log(2))**(1/k); mean_base=scale*gamma(1+1/k)
# hazard ratio hr means scale' = scale * hr^(-1/k)
scale2=scale*hr**(-1/k)
med_trt=scale2*(math.log(2))**(1/k); mean_trt=scale2*gamma(1+1/k)
print(f"Weibull k=2: median gain={med_trt-med_base:.2f}, mean gain={mean_trt-mean_base:.2f}, ratio={(med_trt-med_base)/(mean_trt-mean_base):.3f} (median/mean factor for Weibull k=2 is {(math.log(2))**(0.5)/gamma(1.5):.3f})")

print("\n=== SES RR CI log-symmetry ===")
rr,lo,hi=1.76,1.45,2.14
print("geometric mean sqrt(lo*hi)=", math.sqrt(lo*hi), "vs RR", rr)
print("ln RR, distances:", math.log(rr)-math.log(lo), math.log(hi)-math.log(rr))

print("\n=== Smoking arithmetic ===")
print("50% die due smoking; 'on average lose 10 years' -> implied years lost per smoking-caused death =",10/0.5)

print("\n=== CKD Table4 boundary gaps (enumeration illustration) ===")
def ckd(eGFR,acr):
    mod = (30<=eGFR<=44 and acr<30) or (45<=eGFR<=59 and 30<=acr<=300) or (eGFR>=60 and acr>300)
    sev = (eGFR<30) or (30<=eGFR<=44 and acr>30)
    return mod,sev
for eg,ac in [(50,400),(35,30),(59,301),(44,30)]:
    print(eg,ac,ckd(eg,ac))
