import numpy as np

p0=0.3; dL=0.2; dU=1.0
ft=(1-p0)/(dU-dL)  # unconditional density on [dL,dU]
# grid integrals (analytic trapezoid on fine grid is near-exact for polynomials)
x=np.linspace(dL,dU,200001)
def I(y): return np.trapezoid(y,x)
mu = ft*I(x)
EX2 = ft*I(x**2)
Var = EX2-mu**2
print(f"mu={mu:.12f} Var={Var:.12f}")

def beta_of(mtreated, m0=0.0):
    Em = p0*m0 + ft*I(mtreated)
    EDm = ft*I(x*mtreated)  # atom at 0 contributes 0 regardless m0
    return (EDm-mu*Em)/Var

# Example 1: m(d)=d^2
m=x**2
beta=beta_of(m)
print(f"beta m=d^2: {beta:.12f}")

# (b) lev weights w=f*(l-mu)/Var
w_lev = ft*(x-mu)/Var
int_lev_treated = I(w_lev)
w0_lev = p0*(-mu)/Var  # weight on LATT(0|0)=0
print(f"(b) int_treated_wlev={int_lev_treated:.12f} w0_lev={w0_lev:.12f} sum={int_lev_treated+w0_lev:.12f}")
pos = I(np.where(x>mu, w_lev, 0.0))
neg_tr = I(np.where(x<mu, w_lev, 0.0))
print(f"    pos_above_mu={pos:.12f} neg_treated_below={neg_tr:.12f} neg_incl_atom={neg_tr+w0_lev:.12f}")
print(f"    int w_lev*LATT = {I(w_lev*m):.12f} (atom term 0) diff={I(w_lev*m)-beta:.2e}")

# (c) scaled
w_s = ft*x*(x-mu)/Var
print(f"(c) int w_s={I(w_s):.12f}  int w_s*LATT/l = {I(w_s*m/x):.12f} diff={I(w_s*m/x)-beta:.2e}")

# (a) w1_acrt(s)=H(s)/Var, H(s)=int_s^dU (t-mu) f(t) dt ; cumulative from right via trapezoid cumulative
# compute H on grid by cumulative trapezoid reversed
integrand_H = (x-mu)*ft
# cumulative integral from s to dU:
seg = 0.5*(integrand_H[1:]+integrand_H[:-1])*np.diff(x)
H = np.zeros_like(x)
H[:-1] = np.cumsum(seg[::-1])[::-1]
w1 = H/Var
int_w1 = I(w1)
A = H[0]  # int treated (t-mu)f
print(f"    A=H(dL)={A:.12f} p0*mu={p0*mu:.12f}")
w0_acrt = A*dL/Var
print(f"(a) int_w1={int_w1:.12f} w0_acrt={w0_acrt:.12f} sum={int_w1+w0_acrt:.12f} minw1={w1.min():.3e}")
dec_a = I(w1*2*x) + w0_acrt*(dL**2/dL)  # m'=2x, LATT(dL)/dL=dL
print(f"    decomp_a={dec_a:.12f} diff={dec_a-beta:.2e}")

# Constant-derivative counterexample: m(d)=d+K for d>=dL, m(0)=0. deriv=1 everywhere on treated.
for K in [0.0,2.0]:
    mk=x+K
    bk=beta_of(mk)
    dec = int_w1*1.0 + w0_acrt*((dL+K)/dL)
    print(f"    K={K}: beta={bk:.12f} decomp_a={dec:.12f} int_w1*1={int_w1:.12f} jump={w0_acrt*((dL+K)/dL):.12f} diff={dec-bk:.2e}")

# (d) pairwise total weights
ED2_treated_cond = EX2/(1-p0)
Var_treated = ED2_treated_cond-(mu/(1-p0))**2
cross = 2*p0*(1-p0)*ED2_treated_cond
tt = (1-p0)**2*2*Var_treated
print(f"(d) treat-treat weight frac={tt/(2*Var):.12f} zero-treat frac={cross/(2*Var):.12f} sum={(tt+cross)/(2*Var):.12f}")

# Binarized Wald by grid+atom
a_exp = I(np.where(x>mu,(x-mu)*ft,0.0))/ (ft*np.sum(x>mu)*0 + I(np.where(x>mu,ft,0.0))) if False else None
Ph = I(np.where(x>mu, ft, 0.0))
a_exp = I(np.where(x>mu,(x-mu)*ft,0.0))/Ph
Pl = p0 + I(np.where(x<mu, ft, 0.0))
b_exp = (p0*mu + I(np.where(x<mu,(mu-x)*ft,0.0)))/Pl
w1bin = np.where(x>mu,(x-mu)/a_exp,0.0)
w0bin = np.where(x<mu,(mu-x)/b_exp,0.0)
Eh_wm = I(w1bin*m*ft)/Ph
El_wm = (I(w0bin*m*ft) + p0*(mu/b_exp)*0.0)/Pl
Eh_wd = I(w1bin*x*ft)/Ph
El_wd = (I(w0bin*x*ft) + p0*(mu/b_exp)*0.0)/Pl
wald=(Eh_wm-El_wm)/(Eh_wd-El_wd)
print(f"binarized: a={a_exp:.12f} b={b_exp:.12f} wald={wald:.12f} beta={beta:.12f} diff={wald-beta:.2e}")
print(f"app ratio 0.60/0.53={0.60/0.53:.6f}")
