# Standalone audit of Table 3 (COCO transfer): numbers hardcoded from paper Table 3
import math
from scipy import stats

# kn, eta, imagenet_err, err_sd, boxAP, box_sd, maskAP, mask_sd  (n=5 trials each)
rows=[
 (256,0.1,23.60,0.12,35.9,0.1,33.9,0.1),
 (512,0.2,23.48,0.09,35.8,0.1,33.8,0.2),
 (1024,0.4,23.53,0.08,35.9,0.2,33.9,0.2),
 (2048,0.8,23.49,0.11,35.9,0.1,33.9,0.1),
 (4096,1.6,23.56,0.12,35.8,0.1,33.8,0.1),
 (8192,3.2,23.74,0.09,35.8,0.1,33.9,0.2),
 (16384,6.4,24.79,0.27,35.1,0.3,33.2,0.3),
]
n=5
base=rows[0]
print("ETA CHECK: eta == 0.1*kn/256 ?")
for r in rows:
    print(r[0], r[1], 0.1*r[0]/256, abs(r[1]-0.1*r[0]/256)<1e-9)
print("trial count: 7 sizes x 5 =",7*5)

def welch(m1,s1,m2,s2,n1=5,n2=5):
    se=math.sqrt(s1*s1/n1+s2*s2/n2)
    t=(m1-m2)/se
    df=(s1*s1/n1+s2*s2/n2)**2/((s1*s1/n1)**2/(n1-1)+(s2*s2/n2)**2/(n2-1))
    p=2*stats.t.sf(abs(t),df)
    crit=stats.t.ppf(0.975,df)
    return se,t,df,p,(m1-m2)-crit*se,(m1-m2)+crit*se

print("\nvs 256 baseline (Welch, n=5 vs 5): diff, SE, t, df, p, 95%CI")
for r in rows[1:]:
    print(f"kn={r[0]}")
    for label,mi,si in [("ImgErr",2,3),("boxAP",4,5),("maskAP",6,7)]:
        se,t,df,p,lo,hi=welch(r[mi],r[si],base[mi],base[si])
        print(f"  {label}: diff={r[mi]-base[mi]:+.2f} SE={se:.4f} t={t:+.2f} df={df:.2f} p={p:.4f} CI95=[{lo:+.3f},{hi:+.3f}]")

print("\nEquivalence (TOST-equivalent via 90% CI) for 8k vs 256, margins 0.3 and 0.5 AP / err points:")
for label,mi,si in [("ImgErr",2,3),("boxAP",4,5),("maskAP",6,7)]:
    r=rows[5]; se,t,df,p,lo95,hi95=welch(r[mi],r[si],base[mi],base[si])
    crit90=stats.t.ppf(0.95,df); d=r[mi]-base[mi]
    print(f"  {label}: diff={d:+.2f} 90%CI=[{d-crit90*se:+.3f},{d+crit90*se:+.3f}] within +-0.3? {abs(d-crit90*se)<=0.3 and abs(d+crit90*se)<=0.3} within +-0.5? {abs(d-crit90*se)<=0.5 and abs(d+crit90*se)<=0.5}")

print("\n16k degradation: Bonferroni over 12 comparisons (6 sizes x 2 AP) alpha=0.05/12=",0.05/12)
for label,mi,si in [("boxAP",4,5),("maskAP",6,7),("ImgErr",2,3)]:
    r=rows[6]; se,t,df,p,lo,hi=welch(r[mi],r[si],base[mi],base[si])
    print(f"  {label}: diff={r[mi]-base[mi]:+.2f} p={p:.6f} survives Bonferroni? {p<0.05/12}")

print("\nRanges up to 8k (excl 16k):")
for label,idx in [("ImgErr",2),("boxAP",4),("maskAP",6)]:
    vals=[r[idx] for r in rows[:6]]
    print(f"  {label}: min={min(vals)} max={max(vals)} range={max(vals)-min(vals):.2f}")

print("\nCorrelation ImageNet err vs boxAP across 7 means (driven by 16k?):")
import numpy as np
err=np.array([r[2] for r in rows]); box=np.array([r[4] for r in rows]); mask=np.array([r[6] for r in rows])
print(" all7: r_err_box=",np.corrcoef(err,box)[0,1]," r_err_mask=",np.corrcoef(err,mask)[0,1])
print(" excl16k: r_err_box=",np.corrcoef(err[:6],box[:6])[0,1]," r_err_mask=",np.corrcoef(err[:6],mask[:6])[0,1])

print("\nMask R-CNN LR sub-table arithmetic (from source table, for cross-check):")
# GPUs, kn, eta*1000, iterations, box, mask
sub=[(1,2,2.5,1280000,35.7,33.6),(2,4,5.0,640000,35.7,33.7),(4,8,10.0,320000,35.7,33.5),(8,16,20.0,160000,35.6,33.6)]
for g,kn,eta,it,b,m in sub:
    print(f" GPUs={g} kn={kn} eta*1000={eta} iter*kn={it*kn} (expect 2560000) eta/GPU={eta/g}")

print("\nRounding worst-case for 8k-vs-256 box diff: reported 35.8 vs 35.9, each +-0.05 rounding -> true diff in [-0.20,0.00]")
print("16k box diff reported -0.8 -> true diff in [-0.90,-0.70] under rounding")
