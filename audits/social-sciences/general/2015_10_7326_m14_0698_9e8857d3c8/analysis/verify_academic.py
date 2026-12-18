import math
# Table 10 (printed), Academic hospital row: counts in the table are
# severe course: 23 academic, 239 non-severe academic;
# total severe = 46, total non-severe = 339 (table footnote),
# so non-academic severe = 46-23 = 23, non-academic non-severe = 339-239 = 100.
a, b, c, d = 23, 239, 23, 100
or_value = (a / b) / (c / d)
se_log = math.sqrt(1/a + 1/b + 1/c + 1/d)
lo = math.exp(math.log(or_value) - 1.96 * se_log)
hi = math.exp(math.log(or_value) + 1.96 * se_log)
print(f"counts 2x2: a={a} b={b} c={c} d={d}")
print(f"odds ratio from counts = {or_value:.4f}")
print(f"Wald 95% CI from counts = {lo:.2f} to {hi:.2f}")
print(f"reported odds ratio 0.42 inside reported interval 0.22 to 0.28? {0.22 <= 0.42 <= 0.28}")
print(f"reported interval upper bound 0.28 is below the point estimate 0.42: {0.28 < 0.42}")
