import numpy as np
from scipy.stats import norm
from scipy.optimize import brentq

print("=== 1. Conditional DiD formulas (discrete X population) ===")
# X in {0,1}; population probabilities below are hardcoded illustrative values
px = np.array([0.6, 0.4])          # P(X=x)
p = np.array([0.2, 0.5])           # true P(D=1|X)
m0 = np.array([1.0, 3.0])          # true E[Delta Y | D=0, X]
tau_x = np.array([2.0, 5.0])       # tau(X)
m1 = m0 + tau_x
ED = np.sum(px * p)
ATT = np.sum(px * p * tau_x) / ED
print(f"E[D]={ED:.4f} true ATT={ATT:.6f}")

# Regression adjustment with true m0: E[Delta|D=1] - E[m0(X)|D=1]
ra = np.sum(px*p*m1)/ED - np.sum(px*p*m0)/ED
print(f"RA (true m0) = {ra:.6f} diff={ra-ATT:.2e}")

# IPW formula as printed: E[(D-(1-D)p/(1-p))Delta]/E[D]
# Expand by X,D cells
def ipw(p_used):
    num = 0.0
    for x in range(2):
        num += px[x]*p[x]*m1[x]                                   # D=1 term
        num += px[x]*(1-p[x]) * (-(p_used[x]/(1-p_used[x]))) * m0[x]  # D=0 term
    return num/ED
print(f"IPW (true p) = {ipw(p):.6f} diff={ipw(p)-ATT:.2e}")

# DR formula as printed; try one model wrong at a time
def dr(p_used, m_used):
    denom_ipw = np.sum(px*(1-p)*p_used/(1-p_used))  # E[(1-D)p_used/(1-p_used)]
    term = 0.0
    for x in range(2):
        # D=1 cell weight 1/E[D]
        term += px[x]*p[x] * (1/ED) * (m1[x]-m_used[x])
        # D=0 cell weight -( p_used/(1-p_used) / denom_ipw )
        term += px[x]*(1-p[x]) * (-(p_used[x]/(1-p_used[x])/denom_ipw)) * (m0[x]-m_used[x])
    return term

p_wrong = np.array([0.35, 0.35])
m_wrong = np.array([0.0, 0.0])
print(f"DR (true p, wrong m0) = {dr(p,m_wrong):.6f} diff={dr(p,m_wrong)-ATT:.2e}")
print(f"DR (wrong p, true m0) = {dr(p_wrong,m0):.6f} diff={dr(p_wrong,m0)-ATT:.2e}")
print(f"DR (both true)        = {dr(p,m0):.6f} diff={dr(p,m0)-ATT:.2e}")

# Linear first-difference regression Delta ~ D + X (TWFE-with-covariates analog)
# Build cell-weighted OLS with intercept, D, X. Show coefficient != ATT under tau(X) heterogeneity.
# Cells: (D,X,prob,mean Delta)
cells=[]
for x in range(2):
    cells.append((1,x,px[x]*p[x],m1[x]))
    cells.append((0,x,px[x]*(1-p[x]),m0[x]))
Xmat=[]; y=[]; w=[]
for d,x,pr,mu in cells:
    Xmat.append([1,d,x]); y.append(mu); w.append(pr)
Xmat=np.array(Xmat,float); y=np.array(y); w=np.array(w)
W=np.diag(w)
beta_ols=np.linalg.solve(Xmat.T@W@Xmat, Xmat.T@W@y)
print(f"Linear Delta~D+X coef on D = {beta_ols[1]:.6f} vs ATT={ATT:.6f} (paper warns this can be biased)")

print("\n=== 2. Event-study lead/lag symmetry and 50% vs 5% ===")
# Periods t=0,1,2; baseline omitted t=1; linear trend diff s per period, no treatment effect
s=0.7
# group means: control trend 0, treated trend s*t (set levels 0 at t=1 for both)
means_T={0:-s,1:0.0,2:s}; means_C={0:0.0,1:0.0,2:0.0}
beta_minus=(means_T[0]-means_T[1])-(means_C[0]-means_C[1])
beta_plus=(means_T[2]-means_T[1])-(means_C[2]-means_C[1])
print(f"beta_-1={beta_minus:.3f} beta_+1={beta_plus:.3f} |equal|={abs(beta_minus)==abs(beta_plus)}")
# Normal power in SE units: find mu s.t. two-sided 5% test power =0.50
def power(mu):
    return norm.cdf(-1.959964-mu)+norm.sf(1.959964-mu)
mu_star=brentq(lambda m: power(m)-0.5, 0.1, 5)
print(f"mu/se for 50% power = {mu_star:.6f}; power(mu)={power(mu_star):.6f}; power(-mu)={power(-mu_star):.6f}; ratio to 0.05 = {power(mu_star)/0.05:.4f}")
# Independent case footnote: P(post sig | pre nonsig)=P(post sig) by independence (analytic product)
pp=power(mu_star)
cond=(pp*(1-pp))/(1-pp)
print(f"indep footnote: P(post sig|pre nonsig)={cond:.6f} equals unconditional {pp:.6f}: {np.isclose(cond,pp)}")

print("\n=== 3. HonestDiD relative-magnitude arithmetic ===")
delta_post=1.2; pre_abs=[0.3,0.6,0.4]
print(f"max|pre|={max(pre_abs)}; |post|/max|pre|={abs(delta_post)/max(pre_abs):.3f}; bound Mbar=1: {abs(delta_post)<=1.0*max(pre_abs)}; Mbar=2: {abs(delta_post)<=2.0*max(pre_abs)}")

print("\n=== 4. Bracketing bounds arithmetic ===")
Delta_a,Delta_b,Delta_trt0=1.0,3.0,2.0  # treated counterfactual trend bracketed
obs_change_trt=7.0  # = Delta_trt0 + ATT => ATT=5
ATT_true=obs_change_trt-Delta_trt0
lo=obs_change_trt-max(Delta_a,Delta_b); hi=obs_change_trt-min(Delta_a,Delta_b)
print(f"ATT_true={ATT_true}; bounds=[{lo},{hi}]; contains={lo<=ATT_true<=hi}")

print("\n=== 5. DR-ATT weights near p=0 vs p->1 (one-sided overlap) ===")
for pp_ in [0.001,0.01,0.1,0.5,0.9,0.99]:
    print(f"p={pp_:<6} control IPW weight p/(1-p)={pp_/(1-pp_):.6f}")
