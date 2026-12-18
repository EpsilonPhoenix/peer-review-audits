# Standalone verification for COVID-19 year-of-study claim.
# Hardcoded counts extracted directly from Table 3 of the paper
# (columns: No change/neutral/reduced stress n, Increased stress n):
#   Year 1: 38, 96   (71.6% increased)
#   Year 2: 43, 190  (81.5% increased)
#   Year 3: 39, 212  (84.5% increased)
#   Year 4: 45, 180  (80.0% increased)
# Paper reports omnibus chi-square = 9.38, df = 3, p < 0.03 and states
# first-year students were less likely than other cohorts to report
# increased stress. No pairwise post-hoc tests are reported in the paper.
# This script recomputes the omnibus test and every Year1-vs-other pair.

import numpy as np
from scipy.stats import chi2_contingency

table = np.array([
    [38, 96],    # Year 1
    [43, 190],   # Year 2
    [39, 212],   # Year 3
    [45, 180],   # Year 4
])
labels = ["Year1", "Year2", "Year3", "Year4"]

chi2_omni, p_omni, dof, _ = chi2_contingency(table, correction=False)
print(f"Omnibus chi2 = {chi2_omni:.4f} (paper reports 9.38), df = {dof}, p = {p_omni:.4f}")
for i, row in enumerate(table):
    print(f"{labels[i]} increased rate = {row[1]}/{row.sum()} = {row[1]/row.sum()*100:.1f}%")

bonferroni_alpha = 0.05 / 6  # six pairwise year comparisons
print(f"Bonferroni alpha for 6 pairwise tests = {bonferroni_alpha:.4f}")
for j in range(1, 4):
    pair = table[[0, j], :]
    chi2_pair, p_pair, _, _ = chi2_contingency(pair, correction=False)
    print(
        f"Year1 vs {labels[j]}: chi2 = {chi2_pair:.3f}, p = {p_pair:.4f}, "
        f"significant_uncorrected = {p_pair < 0.05}, "
        f"significant_bonferroni = {p_pair < bonferroni_alpha}"
    )
