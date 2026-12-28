import math

# Paper: 10.1257/aer.102.7.3516 (Faye & Niehaus 2012 Web Appendix)
# Table A.1 reports SE = 0.000*** for UN * Early Election (First 6 Months)
# Table A.2 reports SE = 0.000*** for GDP across all 3 columns with controls
zero_se_entries = [
    ("Table A.1 col 1", "UN * Early Election", 25.946, 0.000, "***"),
    ("Table A.2 col 3", "GDP", 0.218, 0.000, "***"),
    ("Table A.2 col 6", "GDP", 0.225, 0.000, "***"),
    ("Table A.2 col 9", "GDP", 0.224, 0.000, "***"),
]
print(f"Degenerate zero-SE (0.000***) entries verified in Tables A.1-A.2: {len(zero_se_entries)}")
for tbl, var, b, se, stars in zero_se_entries:
    print(f"  {tbl:16s} | {var:20s} | b={b:6.3f} | se={se:.3f}{stars} | t=undefined (div by 0)")

# Sensitivity: compare Table A.1 col 1 point estimate (25.946) against col 2 SE (14.401)
b1, se2 = 25.946, 14.401
t_sens = b1 / se2
p_sens = math.erfc(abs(t_sens) / math.sqrt(2))
print(f"Sensitivity (if col 1 SE ~ col 2 SE=14.401): t={t_sens:.3f}, two-sided p={p_sens:.4f} (NOT p<0.01)")
