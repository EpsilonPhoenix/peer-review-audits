"""Table 2 (p.37) log-likelihoods vs. 100x 50/50 splits of N=70 (p.36-37)."""
import math

# Table 2, p.37: (AUC, log-likelihood); Bayes binormal n=35 LL cited in trace
rows = [
    ("exponentiated quad.", 0.894, -163.3, -14.36),
    ("rational quad.", 0.893, -163.7, -14.42),
    ("linear (logit)", 0.827, -205.0, -17.86),
]
n_test, n_total = 35, 3500  # 50/50 split of 70; sum over 100 splits
pi1 = 37 / 70  # 37 ones, 33 zeros among 70 hand-labelled occupations
H = -(pi1 * math.log(pi1) + (1 - pi1) * math.log(1 - pi1))
print(f"coin flip LL on n=35: {n_test * math.log(0.5):.2f}")
print(f"35x wrong at p=0.99:  {n_test * math.log(0.01):.2f}")
print(f"H(pi1=37/70) = {H:.5f} nats")
for name, auc, ll, binorm in rows:
    per_obs = ll / n_test
    geo = math.exp(per_obs)
    bound = -n_total * (1 - auc) * H  # Jensen bound for sum over 100 splits
    ratio = (ll / 10) / binorm
    print(f"{name}: AUC={auc} LL={ll} per-obs={per_obs:.3f} geo={geo:.4f}")
    print(f"  Jensen upper bound (n=3500): {bound:.2f}; LL/10 ratio={ratio:.3f}")
print("As n=35 averages LLs are worse than coin flip and 35x0.99 errors.")
print("As 100-split sums LLs exceed (are above) every Jensen bound.")
