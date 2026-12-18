# Standalone verification for race/ethnicity discussion ticket.
# Hardcoded numbers extracted directly from the paper:
# - Table 2 (MANOVA): Race/ethnicity Pillai's trace V = 0.022, F = 2.32,
#   p = 0.02, partial eta squared = 0.011.
# - Table 3 (COVID-19 stress): Increased-stress counts and totals:
#   White/Caucasian 456/560; Black/African American 50/66;
#   East Asian 58/78; Hispanic/Latino/Spanish origin 60/74;
#   Other (Middle Eastern, Native American, Alaskan Native, South Asian,
#   other, or prefer not to answer) 54/65.
# - Discussion states non-white participants had lower stress ratios
#   "(75 vs. 81)" and speculates this may reflect greater resilience.
# This script (1) recomputes the race MANOVA p-value from Pillai's trace
# under both the full main-effects model (error df = 843 - 1 - 2 - 4 - 3
# = 833) and a one-way model (error df = 843 - 5 = 838), and
# (2) pools all non-white Table 3 counts and tests White vs pooled
# non-White increased-stress rates.

import numpy as np
from scipy.stats import f as f_dist, chi2_contingency

# --- 1. MANOVA race/ethnicity: 2 outcomes, hypothesis df = 4 ---
V = 0.022
p_dim = 2
df_h = 4
s = min(p_dim, df_h)                    # 2
m = (abs(df_h - p_dim) - 1) / 2         # 0.5
for label, df_e in [("full main-effects model", 833), ("one-way model", 838)]:
    n = (df_e - p_dim - 1) / 2
    F_calc = ((2 * n + s + 1) / (2 * m + s + 1)) * (V / (s - V))
    df1 = s * (2 * m + s + 1)
    df2 = s * (2 * n + s + 1)
    p_val = f_dist.sf(F_calc, df1, df2)
    print(f"Race MANOVA ({label}): F from Pillai = {F_calc:.3f} (paper reports 2.32), "
          f"df = ({df1:.0f}, {df2:.0f}), p = {p_val:.4f}, significant_at_0.05 = {p_val < 0.05}")

# --- 2. Pooled non-White COVID-19 increased-stress rate from Table 3 ---
white_inc, white_total = 456, 560
nonwhite = [(50, 66), (58, 78), (60, 74), (54, 65)]  # Black, East Asian, Hispanic, Other
nonwhite_inc = sum(x[0] for x in nonwhite)
nonwhite_total = sum(x[1] for x in nonwhite)
print(f"White increased rate = {white_inc}/{white_total} = {white_inc/white_total*100:.1f}% (paper rounds to 81)")
print(f"Pooled non-White increased rate = {nonwhite_inc}/{nonwhite_total} = {nonwhite_inc/nonwhite_total*100:.1f}% (paper Discussion says 75)")

table = np.array([[white_total - white_inc, white_inc], [nonwhite_total - nonwhite_inc, nonwhite_inc]])
chi2_val, p_chi, dof_chi, _ = chi2_contingency(table, correction=False)
print(f"White vs pooled non-White chi2 = {chi2_val:.3f}, df = {dof_chi}, p = {p_chi:.4f}, significant_at_0.05 = {p_chi < 0.05}")
