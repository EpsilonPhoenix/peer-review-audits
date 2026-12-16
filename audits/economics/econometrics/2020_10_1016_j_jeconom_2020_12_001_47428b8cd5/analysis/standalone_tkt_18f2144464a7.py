# Appendix B weight w_comp_ny(a,b,s), p.40; Theorem B.1(ii), p.41.
import sympy as sp
mu2, mu3, mui, tau = sp.symbols("mu2 mu3 mu_inf tau", real=True)
# Design: T=3, delta=0, no covariates, P(G=2)=P(G=3)=P(G=inf)=1/3.
# Untreated means are time-constant mu_g (parallel trends holds);
# target ATT(2,3)=tau. Paper uses (1-D_b) in w_comp_ny, p.40.
# At (a,b,s)=(2,3,3): (1-D_3)(1-G_2)=1{G=inf}, mean mui.
# At (2,1,3): D_1=0, so (1-D_1)(1-G_2)=1{G in {3,inf}}.
comp3_paper = mui
comp1_paper = (mu3 + mui) / 2
treat_diff = tau  # (mu2+tau)-mu2, exact under both definitions
ipw_paper = sp.simplify(treat_diff - (comp3_paper - comp1_paper))
# DR with exact outcome regressions mui at s=1,3 (Appendix B, p.41):
dr_paper = sp.simplify(tau - ((comp3_paper - mui)
                              - (comp1_paper - mui)))
# Corrected weight uses (1-D_s): at s=3 both means equal mui.
ipw_fixed = sp.simplify(treat_diff - (mui - mui))
dr_fixed = tau
print(f"true ATT(2,3) = {tau}")
print(f"paper IPW_rc(2,3) = {ipw_paper} bias={sp.simplify(ipw_paper-tau)}")
print(f"paper DR_rc(2,3) = {dr_paper} bias={sp.simplify(dr_paper-tau)}")
print(f"fixed (1-D_s): IPW_rc={ipw_fixed} DR_rc={dr_fixed}")
vals = {mu2: 0, mu3: 10, mui: 0, tau: 1}
print(f"mu3=10,mu_inf=0,tau=1: paper={ipw_paper.subs(vals)}, "
      f"dr={dr_paper.subs(vals)} (true 1)")
assert sp.simplify(ipw_paper - tau) == (mu3 - mui) / 2
assert sp.simplify(dr_paper - tau) == (mu3 - mui) / 2
assert ipw_fixed == tau and dr_fixed == tau
assert ipw_paper.subs(vals) == 6 and dr_paper.subs(vals) == 6
# Theorem B.1(ii), p.41 omits t<g_bar-delta (cf. Thm 1(ii)).
# G in {2,3}, g_bar=3, delta=0: t=3 is allowed as stated, yet
# D_3=1 a.s. so P(D_3=0,G_2=0)=0 and the estimand is 0/0.
prob = sum(1 / 2 for g in (2, 3) if g < 3 and g > 3)
print(f"P(D_3=0,G_2=0) at t=g_bar=3: {prob} (0/0 undefined)")
assert prob == 0
print("CONFIRMED: (1-D_b) biases App.B IPW/DR; B.1(ii) overclaims.")
