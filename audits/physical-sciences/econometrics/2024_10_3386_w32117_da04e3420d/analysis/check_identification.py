"""Local numeric/symbolic checks for Theorems 3.1-3.3, Corollary 3.1 (offline, analysis only)."""
import numpy as np
from scipy.integrate import quad

print("=== Discrete PT example: selection bias (Thm 3.1, 3.2a/c) ===")
# doses 0,1,2,4 ; PT untreated trend = 5 for every group
trend = 5.0
# ATT(l | g): rows g in [0,1,2,4], cols l in [0,1,2,4]
ATT = {
    0: {0:0,1:0,2:0,4:0},
    1: {0:0,1:2,2:5,4:9},
    2: {0:0,1:1,2:3,4:7},
    4: {0:0,1:3,2:4,4:6},
}
m = {g: trend + ATT[g][g] for g in ATT}  # E[dY|D=g]
print("m =", m)
# Thm 3.1
for d in [1,2,4]:
    print(f"ATT({d}|{d})={ATT[d][d]}  m(d)-m(0)={m[d]-m[0]}  equal={ATT[d][d]==m[d]-m[0]}")
w = {1:0.5,2:0.25,4:0.25}
att_loc = sum(w[d]*ATT[d][d] for d in w)
print("ATTloc", att_loc, "rhs", sum(w[d]*m[d] for d in w)-m[0])
# Thm 3.2a h=4,l=2
lhs = m[4]-m[2]
causal = ATT[4][4]-ATT[4][2]  # ATT(4|4)-ATT(2|4)
sel = ATT[4][2]-ATT[2][2]     # ATT(2|4)-ATT(2|2)
print(f"Thm3.2a lhs={lhs} causal={causal} selection={sel} sum={causal+sel}")
# Thm 3.2c dj=4, dj-1=2
lhs_c = (m[4]-m[2])/(4-2)
acrt_local = (ATT[4][4]-ATT[4][2])/(4-2)
scaled_sel = (ATT[4][2]-ATT[2][2])/(4-2)
print(f"Thm3.2c lhs={lhs_c} ACRT(4|4)={acrt_local} scaled_sel={scaled_sel} sum={acrt_local+scaled_sel}")

print("\n=== Non-identification under PT: same observed m, different ACRT(4|4) ===")
# Change only ATT(2|4) from 4 to 1; diagonal ATTs (hence all m) unchanged, PT unchanged.
ATT2 = {g: dict(v) for g,v in ATT.items()}
ATT2[4][2]=1
m2 = {g: trend + ATT2[g][g] for g in ATT2}
print("m unchanged:", m==m2, " ACRT(4|4) orig", (ATT[4][4]-ATT[4][2])/2, " new", (ATT2[4][4]-ATT2[4][2])/2)
print(" causal effect E[Y(4)-Y(2)|D=4] orig", ATT[4][4]-ATT[4][2], " new", ATT2[4][4]-ATT2[4][2],
      " selection orig", ATT[4][2]-ATT[2][2], " new", ATT2[4][2]-ATT2[2][2])

print("\n=== SPT example (Thm 3.3, Cor 3.1) ===")
att_spt = {1:2,2:5,4:9}  # ATT(l) same for all treated groups
mS = {0:5.0, 1:5+2, 2:5+5, 4:5+9}
for d in [1,2,4]:
    print(f"ATT({d})={att_spt[d]} rhs={mS[d]-mS[0]}")
print("Thm3.3b ATT4-ATT2", att_spt[4]-att_spt[2], "m4-m2", mS[4]-mS[2])
acrt = {1:(mS[1]-mS[0])/(1-0), 2:(mS[2]-mS[1])/(2-1), 4:(mS[4]-mS[2])/(4-2)}
print("ACRT(dj) discrete (d0=0):", acrt)
att_glob = sum(w[d]*att_spt[d] for d in w)
print("Cor3.1a ATTglob", att_glob, "rhs", sum(w[d]*mS[d] for d in w)-mS[0])
print("Cor3.1c ACRTglob", sum(w[d]*acrt[d] for d in w))

print("\n=== SPT(0) is load-bearing in Thm 3.3a proof ===")
# SPT(d>0) holds, SPT(0) fails: treated untreated trend 7 vs untreated 5.
# Let ATT(d)=2 (all treated), group-1 trend for Y(1): treated mean trend =7+2=9, group1 observed m=9 (SPT(1) holds)
# RHS m(1)-m(0)=9-5=4 != ATT(1)=2. So Thm3.3a needs SPT at d=0 (included: 'for all d in D', D includes 0).
print("ATT(1)=2, m(1)-m(0)=", 9-5, " -> equality fails without SPT(0), as proof requires")

print("\n=== Continuous smooth example: derivative decomposition sign (Thm 3.2b / 3.3c) ===")
# g(l,gp)=1.5 l +0.4 l*gp +0.2 sin(l); m(d)=5+g(d,d); m'(d)=1.5+0.8d+0.2cos(d)
# ACRT(d|d)=1.5+0.4d+0.2cos(d); group partial d/dgp g(d,gp)|gp=d =0.4d; sum=m'
for d in [0.3,1.0,1.7]:
    mp = 1.5+0.8*d+0.2*np.cos(d)
    acrt_local = 1.5+0.4*d+0.2*np.cos(d)
    group_partial = 0.4*d
    print(f"d={d}: m'={mp:.6f} ACRT+group={acrt_local+group_partial:.6f} diff={mp-(acrt_local+group_partial):.2e}")
# SPT continuous: g(l)=1.5l+0.2 sin(l), ACRT=m'=1.5+0.2cos(d); Cor3.1b integral vs expectation
f = lambda s: (0.5+0.25*s)/1.5  # density on (0,2): integral = (1+0.5)/1.5=1
norm,_ = quad(f,0,2)
val,_ = quad(lambda s: (1.5+0.2*np.cos(s))*f(s),0,2)
print(f"density norm={norm} Cor3.1b integral E[ACRT(D)]={val}")
# analytic: E[1.5]=1.5; E[0.2cos(S)] numeric above includes it
print("all discrete/continuous identity checks done")
