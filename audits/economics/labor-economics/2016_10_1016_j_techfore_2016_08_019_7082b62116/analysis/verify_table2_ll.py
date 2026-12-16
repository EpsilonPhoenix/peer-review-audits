"""Verify Table 2 log-likelihood inconsistency against the stated 100-split 50/50 protocol (N=70)."""
import json
import os
import re
import numpy as np
from scipy.stats import norm
from scipy.integrate import quad

TABLES_DIR = os.path.join("..", "parsed", "tables")

# 1. Load all 702 occupations and 70 hand-labelled occupations from Appendix Tables 4-20
all_probs = []
labelled = []
for i in range(4, 21):
    with open(os.path.join(TABLES_DIR, f"table_{i}.json")) as fh:
        t = json.load(fh)
    for r_idx, r in enumerate(t["rows"]):
        if r_idx == 0 and r[0] == "Rank":
            continue
        rank_s = r[0].strip()
        if not re.match(r"^\d+\.$", rank_s):
            continue
        parts = r[1].strip().split()
        prob = float(parts[0])
        all_probs.append(prob)
        if len(parts) == 2:
            labelled.append((prob, int(parts[1])))

assert len(all_probs) == 702
assert len(labelled) == 70
y_arr = np.array([y for _, y in labelled])
p_arr = np.array([p for p, _ in labelled])
n1_total = int(np.sum(y_arr == 1))
n0_total = int(np.sum(y_arr == 0))
assert n1_total == 37 and n0_total == 33

ll_insample_70 = float(np.sum(y_arr * np.log(p_arr) + (1 - y_arr) * np.log(1 - p_arr)))
pos, neg = p_arr[y_arr == 1], p_arr[y_arr == 0]
auc_insample_70 = float(np.mean((pos[:, None] > neg[None, :]) + 0.5 * (pos[:, None] == neg[None, :])))

# 2. Evaluate Table 2 reported metrics
table2 = [
    ("exponentiated quadratic", 0.894, -163.3),
    ("rational quadratic", 0.893, -163.7),
    ("linear (logit regression)", 0.827, -205.0),
]

n_test = 35
n_splits = 100
n_total_eval = n_test * n_splits  # 3500
ll_random_35 = n_test * np.log(0.5)
ll_worst_99_wrong_35 = n_test * np.log(0.01)

pi1 = n1_total / 70.0
H_pi1 = -pi1 * np.log(pi1) - (1 - pi1) * np.log(1 - pi1)

# Exact single-split adversarial lower bound on NLL/obs given AUC <= A
def min_nll_per_obs(auc, p1=pi1):
    p0 = 1.0 - p1
    inv = 1.0 - auc
    rs = np.linspace(inv, 1.0, 2000)
    ss = inv / rs
    u, v = p1 * rs, p0 * ss
    tot = u + v
    q = u / tot
    H = -q * np.log(q) - (1 - q) * np.log(1 - q)
    return float(np.min(tot * H))

print(f"Appendix check: N_occ={len(all_probs)}, prob range=[{min(all_probs)}, {max(all_probs)}]")
print(f"Hand-labelled N=70 ({n1_total} ones, {n0_total} zeros): in-sample AUC={auc_insample_70:.4f}, total LL={ll_insample_70:.2f} ({ll_insample_70/70:.3f}/obs)")
print(f"Baselines for n_test=35: random(p=0.5) LL={ll_random_35:.2f}; all-35-wrong-at-0.99 LL={ll_worst_99_wrong_35:.2f}\n")

for name, auc, ll_rep in table2:
    per_35 = ll_rep / n_test
    geom_p = np.exp(per_35)
    # Exact Jensen lower-convex-envelope upper bound on summed LL over 3500 test evaluations:
    # LL_sum <= -3500 * (1 - AUC) * H(pi1)
    ll_sum_3500_jensen_ub = -n_total_eval * (1.0 - auc) * H_pi1
    ll_sum_3500_unif_ub = -n_total_eval * min_nll_per_obs(auc)
    # Bayes-optimal calibrated binormal classifier with same AUC on n_test=35
    mu = np.sqrt(2.0) * norm.ppf(auc)
    ll_opt_obs, _ = quad(lambda x: -np.logaddexp(0, -mu * x) * norm.pdf(x, loc=mu / 2, scale=1.0), -10, 10)
    ll_opt_35 = n_test * ll_opt_obs
    ratio_div10 = (ll_rep / 10.0) / ll_opt_35
    assert ll_rep < ll_worst_99_wrong_35, "Reported LL worse than 35 errors at p=0.99"
    assert ll_rep > ll_sum_3500_jensen_ub, "Reported LL violates exact 3500-obs sum upper bound"
    print(f"{name:26s} | AUC={auc:.3f} | Table 2 LL={ll_rep:6.1f}")
    print(f"  If avg over 100 splits (n=35):  LL/obs={per_35:.3f} (geom_mean p={geom_p:.4f}; {ll_rep/ll_random_35:.2f}x worse than coin flip)")
    print(f"  If sum over 100 splits (n=3500): IMPOSSIBLE (Jensen UB={ll_sum_3500_jensen_ub:.2f}, uniform-AUC UB={ll_sum_3500_unif_ub:.2f})")
    print(f"  If divided by 10 ({ll_rep/10:.2f}):    vs Bayes-optimal binormal n=35 ({ll_opt_35:.2f}), ratio={ratio_div10:.3f}")
