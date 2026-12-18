import math
# Table II Panels A-B cells hardcoded from the paper. Star rule: *** p<0.01, ** p<0.05, * p<0.10.
# Each entry: (label, coef, se, reported stars, coef decimals, se decimals)
cells = [
    ("Panel A long-term debt, raw (iii)", -0.112, 0.046, "***", 3, 3),
    ("Panel A momentum, abnormal (iv)", -0.285, 0.044, "none", 3, 3),
    ("Panel A constant, raw (i)", -0.588, 0.260, "***", 3, 3),
    ("Panel B long-term debt, raw (iii)", -0.113, 0.046, "***", 3, 3),
    ("Panel B momentum, abnormal (iv)", -0.288, 0.044, "none", 3, 3),
]
for label, coef, se, stars, dc, ds in cells:
    t = coef / se
    p = math.erfc(abs(t) / math.sqrt(2))
    # Most favourable rounding: largest |coef| and smallest se consistent with reported decimals.
    t_max = (abs(coef) + 0.5 * 10**-dc) / (se - 0.5 * 10**-ds)
    p_min = math.erfc(t_max / math.sqrt(2))
    print(f"{label}: coef={coef} se={se} reported={stars} t={abs(t):.2f} p={p:.4f} smallest_p_after_rounding={p_min:.4f}")
