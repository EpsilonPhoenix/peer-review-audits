import math
# Table VI, column (v) Sales per employee (in $000s), CSR * Post-crisis row
# Reported in the paper: coefficient 19.586** , standard error (10.125)
coef = 19.586
se = 10.125
t_stat = coef / se
# Two-sided normal p-value (large-sample clustered regression): p = erfc(|t|/sqrt(2))
p_value = math.erfc(abs(t_stat) / math.sqrt(2))
print(f"coef={coef} se={se}")
print(f"t={t_stat:.4f}")
print(f"two-sided p={p_value:.4f}")
# '**' denotes p<0.05 and '*' denotes p<0.10 in this table's convention,
# as confirmed by neighbouring cells (e.g. 0.282** (0.117) has p=0.016,
# 2.285* (1.253) in column (vii) has p=0.068).
print(f"p<0.05 (**): {p_value < 0.05}")
print(f"p<0.10 (*): {p_value < 0.10}")
# Rounding bounds: coef and se are reported to 3 decimals, so the unrounded
# values lie within +/-0.0005 of the reported values. Even the most favourable
# rounding (largest coef, smallest se) cannot push p below 0.05.
t_max = 19.5865 / 10.1245
p_min = math.erfc(t_max / math.sqrt(2))
t_min = 19.5855 / 10.1255
p_max = math.erfc(t_min / math.sqrt(2))
print(f"rounding bounds: t in [{t_min:.4f}, {t_max:.4f}], p in [{p_min:.4f}, {p_max:.4f}]")
print(f"most favourable p={p_min:.4f} still > 0.05: {p_min > 0.05}")
