"""Verify counterexample to Web Appendix Section 4 (p. 11) coarsening claim D_tilde = h(D)."""
import numpy as np

# Paper's exact example (Web Appendix p. 11):
# D_{g,t} in {0, 1, 2, 3}, T = 2, N_{g,t} = 1.
# Potential outcomes satisfy Y_{g,t}(d) = tau * d + lam_t with tau = 5.0, lam_1 = 0.0, lam_2 = 1.0.
# E[Y_{g,t}(d) - Y_{g,t-1}(d)] = 1.0 for ALL (g, d), trivially satisfying the weakened
# Assumption S7 ("E(Y_{g,t}(d) - Y_{g,t-1}(d)) only depends on t and h(d)").
tau = 5.0
lam = np.array([0.0, 1.0])

# Case A: Paper's exact 2-group example: g=1 switches 2 -> 3; g=2 stays 3 -> 3; h(d) = min(d, 2).
D_A = np.array([[2, 3], [3, 3]])
Y_A = tau * D_A + lam[None, :]
dY_A = Y_A[:, 1] - Y_A[:, 0]  # [6.0, 1.0]
D_tilde_A = np.minimum(D_A, 2)  # [[2, 2], [2, 2]]
delta_SCR_A = (tau * 3 - tau * 2) / abs(3 - 2)  # = 5.0
n_switchers_A = int(np.sum(D_tilde_A[:, 1] != D_tilde_A[:, 0]))
# Even if D is kept for switchers and ONLY controls use D_tilde_{g',t} == D_tilde_{g',t-1} == h(d):
# g=1 itself satisfies D_tilde_{1,1} == D_tilde_{1,2} == 2, so g=1 enters its own control group!
ctrl_A_coarsened = (D_tilde_A[:, 1] == 2) & (D_tilde_A[:, 0] == 2)  # [True, True]
did_A_controls_only_Dtilde = +1.0 * (dY_A[0] - np.mean(dY_A[ctrl_A_coarsened]))  # 6 - 3.5 = 2.5
# Truly stable controls (D_{g',t} == D_{g',t-1} AND h(D_{g',t}) == h(d)):
ctrl_A_truly_stable = (D_A[:, 1] == D_A[:, 0]) & (D_tilde_A[:, 0] == 2)  # [False, True]
did_A_truly_stable = +1.0 * (dY_A[0] - np.mean(dY_A[ctrl_A_truly_stable]))  # 6 - 1 = 5.0

print("Case A (Paper's 2-group example: g=1 switches 2->3, g=2 stays 3->3; h(d)=min(d,2)):")
print(f"  True delta^SCR                                 = {delta_SCR_A:.4f}")
print(f"  Literal DID_M(D_tilde)                         = UNDEFINED (# switchers = {n_switchers_A})")
print(f"  Controls-only D_tilde (g=1 contaminates ctrl)  = {did_A_controls_only_Dtilde:.4f} (bias = {did_A_controls_only_Dtilde - delta_SCR_A:+.4f}, -50%)")
print(f"  Truly-stable controls (D_t=D_{{t-1}}, h(D)=2)   = {did_A_truly_stable:.4f} (bias = 0.0000)")
assert n_switchers_A == 0
assert np.isclose(did_A_controls_only_Dtilde, 2.5)
assert np.isclose(did_A_truly_stable, 5.0)

# Case B: Add group 3 switching 2 -> 1 so literal DID_M(D_tilde) is well-defined and non-trivial.
D_B = np.array([[2, 3], [3, 3], [2, 1]])
Y_B = tau * D_B + lam[None, :]
dY_B = Y_B[:, 1] - Y_B[:, 0]  # [6.0, 1.0, -4.0]
delta_SCR_B = ((tau * 3 - tau * 2) + (tau * 2 - tau * 1)) / (abs(3 - 2) + abs(1 - 2))  # = 5.0

D_tilde_B = np.minimum(D_B, 2)  # [[2,2], [2,2], [2,1]]
ctrl_B_coarsened = (D_tilde_B[:, 1] == 2) & (D_tilde_B[:, 0] == 2)  # g=1 (2->3!) AND g=2 (3->3)
sw_B_coarsened = (D_tilde_B[:, 1] == 1) & (D_tilde_B[:, 0] == 2)    # g=3 (2->1)
did_B_coarsened = -1.0 * (np.mean(dY_B[sw_B_coarsened]) - np.mean(dY_B[ctrl_B_coarsened]))  # -(-4 - 3.5) = 7.5

print("\nCase B (3 groups: 2->3, 3->3, 2->1; constant linear effect tau=5.0, identical trend=1.0):")
print(f"  True delta^SCR                                 = {delta_SCR_B:.4f}")
print(f"  Literal DID_M(D_tilde)                         = {did_B_coarsened:.4f} (bias = {did_B_coarsened - delta_SCR_B:+.4f}, +50%)")
assert np.isclose(delta_SCR_B, 5.0)
assert np.isclose(did_B_coarsened, 7.5)
print("VERIFICATION CONFIRMED: Replacing D_{g,t} by D_tilde_{g,t}=min(D_{g,t},2) fails Theorem S5 under both literal and controls-only readings.")
