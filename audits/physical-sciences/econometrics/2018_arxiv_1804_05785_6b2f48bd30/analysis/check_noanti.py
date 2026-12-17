import numpy as np

# Paper's three-period example: T=2, cohorts E=1,2, included relative periods {-2,0},
# excluded relative periods {-1,1}. Paper's example weights for mu_{-2} are:
# CATT_{2,-2} + (1/2)CATT_{1,0} - (1/2)CATT_{2,0} + (1/2)CATT_{1,1}
# - CATT_{1,-1} - (1/2)CATT_{2,-1}.
# Illustrative effects below satisfy parallel trends and no anticipation:
# every pre-treatment CATT (relative period < 0) is 0, while
# CATT_{1,0}=2, CATT_{2,0}=0, and CATT_{1,1}=4.
# Common baseline time effects (0,1,3) and unit effects (5,-2) are absorbed
# by the two-way fixed effects and enforce a common baseline trend.
cohorts = [1, 2]
shares = np.array([0.5, 0.5])
times = [0, 1, 2]
lam = np.array([0.0, 1.0, 3.0])
alpha = np.array([5.0, -2.0])
catt = {
    (1, -1): 0.0,
    (2, -2): 0.0,
    (2, -1): 0.0,
    (1, 0): 2.0,
    (2, 0): 0.0,
    (1, 1): 4.0,
}

Y = np.zeros((2, 3))
D = np.zeros((2, 2, 3))  # included relative periods -2 and 0
for ei, e in enumerate(cohorts):
    for ti, t in enumerate(times):
        rel = t - e
        Y[ei, ti] = alpha[ei] + lam[ti] + catt.get((e, rel), 0.0)
        for gi, ell in enumerate([-2, 0]):
            D[gi, ei, ti] = 1.0 if rel == ell else 0.0


def double_demean(X):
    mean_t = shares @ X
    mean_i = X.mean(axis=1, keepdims=True)
    return X - mean_i - mean_t[None, :] + mean_t.mean()


Dd = np.array([double_demean(D[0]), double_demean(D[1])])
Yd = double_demean(Y)
A = np.einsum("e,get,het->gh", shares, Dd, Dd)
b = np.einsum("e,get,et->g", shares, Dd, Yd)
mu = np.linalg.solve(A, b)
direct_mu_minus2 = float(mu[0])

# Correct decomposition including relative period 0 (weights from the paper's example).
corrected = (
    catt[(2, -2)]
    + 0.5 * catt[(1, 0)]
    - 0.5 * catt[(2, 0)]
    + 0.5 * catt[(1, 1)]
    - catt[(1, -1)]
    - 0.5 * catt[(2, -1)]
)
# Printed no-anticipation formula sums only over relative periods > 0;
# under no anticipation all <0 terms are also 0, leaving only (1/2)*CATT_{1,1} here.
printed_gt0 = 0.5 * catt[(1, 1)]

print(f"direct_mu_minus2={direct_mu_minus2:.1f}")
print(f"corrected_decomposition_mu_minus2={corrected:.1f}")
print(f"printed_gt0_formula_mu_minus2={printed_gt0:.1f}")
print(f"omitted_l0_contribution={corrected - printed_gt0:.1f}")
