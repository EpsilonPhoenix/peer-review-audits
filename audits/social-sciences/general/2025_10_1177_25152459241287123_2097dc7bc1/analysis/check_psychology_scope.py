"""Standalone checks for the psychology-dataset scope (C1).
All numbers are hardcoded from the paper text (Method - Psychology dataset
extraction; Results - Kernel smoothing and residuals, psychology dataset).
No local/workspace file reads.
"""
import math
from statistics import NormalDist

nd = NormalDist()

# --- Extraction arithmetic (Method - Psychology dataset) ---
total_instances = 60153
excluded = 26744
reported_valid = 33409
print(f"60153 - 26744 = {total_instances - excluded} (reported valid: {reported_valid}, match: {total_instances - excluded == reported_valid})")

# --- Kernel bins: 99 equally spaced bins from 0.01 to 0.99 step 0.01 ---
n_bins = round((0.99 - 0.01) / 0.01) + 1
print(f"bins 0.01..0.99 step 0.01 inclusive = {n_bins} (paper states 99)")

# --- Statcheck triage for the two in-scope (C1) Z/p pairs ---
# Footnote 2 in the paper states the coin permutation Z scores are
# approximated rather than exact and may cause statcheck false positives.
pairs = [
    ("Hypothesis 1 (.70 vs rest), psychology dataset", 3.15, 0.01042),
    ("Hypothesis 2 (.70/.80/.90 vs rest), psychology dataset", 3.94, 0.00035),
]
for label, z, p_rep in pairs:
    p_norm_two = 2 * (1 - nd.cdf(z))
    p_norm_one = 1 - nd.cdf(z)
    # implied |Z| from reported p under a two-tailed normal mapping
    z_implied = nd.inv_cdf(1 - p_rep / 2)
    decision_same_05 = (p_norm_two < 0.05) == (p_rep < 0.05)
    print(f"{label}: Z={z}, reported p={p_rep}")
    print(f"  normal two-tailed p from Z = {p_norm_two:.6f}; one-tailed = {p_norm_one:.6f}")
    print(f"  |Z| implied by reported p (two-tailed normal) = {z_implied:.3f}")
    print(f"  reported p larger (more conservative) than normal p: {p_rep > p_norm_two}")
    print(f"  significance decision at .05 unchanged: {decision_same_05}")

# --- Sample-size consistency ---
print(f"articles 74470; 16.1% producing >=1 alpha -> approx {round(0.161*74470)} articles; "
      f"mean alphas per producing article approx {33409/(0.161*74470):.2f}")
print("N=33,409 stated identically in Method (extraction result), Figure 1 caption, and claims C1.")
