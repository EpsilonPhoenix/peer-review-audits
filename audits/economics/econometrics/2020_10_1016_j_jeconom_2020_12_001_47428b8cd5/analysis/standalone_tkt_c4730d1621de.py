# Algorithm 1 Step 6 and Corollary 1, Sec.4.1 p.24; Thm 2, pp.22-23.
import sympy as sp
from scipy.stats import norm
n, s, sig, c = sp.symbols("n s sigma c", positive=True)
# Step 5 studentizes with Sigma^-1/2; inversion needs Sigma^+1/2.
hw_true = c * sig / sp.sqrt(n)
hw_pap = c * (sig ** 2) ** sp.Rational(-1, 2) / sp.sqrt(n)
r_true = sp.simplify(hw_true.subs(sig, s * sig) / (s * hw_true))
r_pap = sp.simplify(hw_pap.subs(sig, s * sig) / (s * hw_pap))
print(f"true half-width={hw_true} rescale ratio={r_true}")
print(f"paper Step 6 half-width={hw_pap} ratio={r_pap}")
assert r_true == 1 and r_pap == 1 / s ** 2
# Exact K=1 asymptotic coverage at alpha=0.05 (Corollary 1, p.24).
z = norm.ppf(0.975)
for Sigma in (0.25, 1.0, 4.0, 100.0):
    cov = 2 * norm.cdf(z / Sigma) - 1
    print(f"K=1 Sigma={Sigma:g}: paper coverage={cov:.4f} nominal=0.9500")
cov4 = 2 * norm.cdf(z / 4.0) - 1
assert cov4 < 0.40
# K=2 heterogeneous cells Sigma=diag(4,0.25): c from simultaneous 95%.
ck = norm.ppf((0.95 ** 0.5 + 1) / 2)
cov2 = (2 * norm.cdf(ck / 4.0) - 1) * (2 * norm.cdf(ck / 0.25) - 1)
print(f"K=2 Sigma=diag(4,0.25): paper coverage={cov2:.4f}")
assert cov2 < 0.50
# Empirical scale Table 3, p.30: SE=0.006, n=2284 gives Sigma=0.0822.
sig_emp = 2284 * 0.006 ** 2
print(f"Table 3 Sigma={sig_emp:.4f} paper/true width={1 / sig_emp:.2f}x")
assert 12.0 < 1 / sig_emp < 12.3
# Domain: Corollary 1 says t in {2,...,T}, p.24, but Thm 2
# restricts to t<=T-delta when delta>0; see Remark 6, p.12.
print("CONFIRMED: Step 6 (p.24) needs Sigma^+1/2, not Sigma^-1/2.")
print("CONFIRMED: Corollary 1 domain omits the -delta restriction.")
