from statistics import NormalDist

# Paper's Fisher Randomization Tests paragraph: reject the null of no effect
# if the original test statistic is larger than 95% of permuted draws,
# with the t-statistic of the DiD estimator given as the example statistic.
# Illustrative symmetric (standard normal) permutation distribution for a signed t.
dist = NormalDist(0.0, 1.0)
signed_cutoff = dist.inv_cdf(0.95)  # 95th percentile cited in the paper
abs_cutoff = dist.inv_cdf(0.975)    # two-sided 5% cutoff for |t|
t_obs = -5.0  # large negative signed t-statistic

print(f"signed 95th-percentile cutoff = {signed_cutoff:.6f}")
print(f"t_obs = {t_obs}")
print(f"signed rule rejects (t_obs > cutoff): {t_obs > signed_cutoff}")
print(f"percentile rank of t_obs = {100*dist.cdf(t_obs):.6f}%")
print(f"two-sided |t| cutoff = {abs_cutoff:.6f}")
print(f"two-sided rule rejects (|t_obs| > cutoff): {abs(t_obs) > abs_cutoff}")
