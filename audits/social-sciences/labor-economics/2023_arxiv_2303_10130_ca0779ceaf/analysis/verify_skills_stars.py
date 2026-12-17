# Skills regression table: coefficient, standard error, printed stars.
# Conventional thresholds: *** p<0.01, ** p<0.05, * p<0.10 (two-sided).
# These thresholds reproduce every star in the comparison-to-earlier-measures
# regression table. Normal approximation is used: p = erfc(|t| / sqrt(2)).
import math

# (row, column, coef, se, printed_stars)
entries = [
    ("Constant", "alpha", 0.082, 0.011, "***"),
    ("Constant", "beta", -0.112, 0.011, "***"),
    ("Constant", "zeta", 0.300, 0.057, "***"),
    ("Active Listening", "alpha", 0.128, 0.047, "**"),
    ("Active Listening", "beta", 0.214, 0.043, "***"),
    ("Active Listening", "zeta", 0.449, 0.027, "***"),
    ("Mathematics", "alpha", -0.127, 0.026, "***"),
    ("Mathematics", "beta", 0.161, 0.021, "***"),
    ("Mathematics", "zeta", 0.787, 0.049, "***"),
    ("Reading Comprehension", "alpha", 0.153, 0.041, "***"),
    ("Reading Comprehension", "beta", 0.470, 0.037, "***"),
    ("Reading Comprehension", "zeta", -0.346, 0.017, "***"),
    ("Science", "alpha", -0.114, 0.014, "***"),
    ("Science", "beta", -0.230, 0.012, "***"),
    ("Science", "zeta", -0.346, 0.017, "***"),
    ("Speaking", "alpha", -0.028, 0.039, ""),
    ("Speaking", "beta", 0.133, 0.033, "***"),
    ("Speaking", "zeta", 0.294, 0.042, "***"),
    ("Writing", "alpha", 0.368, 0.042, "***"),
    ("Writing", "beta", 0.467, 0.037, "***"),
    ("Writing", "zeta", 0.566, 0.047, "***"),
    ("Active Learning", "alpha", -0.157, 0.027, "***"),
    ("Active Learning", "beta", -0.065, 0.024, "**"),
    ("Active Learning", "zeta", 0.028, 0.032, ""),
    ("Critical Thinking", "alpha", -0.264, 0.036, "***"),
    ("Critical Thinking", "beta", -0.196, 0.033, "***"),
    ("Critical Thinking", "zeta", -0.129, 0.042, "**"),
    ("Learning Strategies", "alpha", -0.072, 0.028, "*"),
    ("Learning Strategies", "beta", -0.209, 0.025, "***"),
    ("Learning Strategies", "zeta", -0.346, 0.034, "***"),
    ("Monitoring", "alpha", -0.067, 0.023, "**"),
    ("Monitoring", "beta", -0.149, 0.020, "***"),
    ("Monitoring", "zeta", -0.232, 0.026, "***"),
    ("Programming", "alpha", 0.637, 0.030, "***"),
    ("Programming", "beta", 0.623, 0.022, "***"),
    ("Programming", "zeta", 0.609, 0.024, "***"),
]


def expected_stars(p):
    if p < 0.01:
        return "***"
    if p < 0.05:
        return "**"
    if p < 0.10:
        return "*"
    return ""


mismatches = 0
for row, col, coef, se, printed in entries:
    t = coef / se
    p = math.erfc(abs(t) / math.sqrt(2))
    expected = expected_stars(p)
    if expected != printed:
        mismatches += 1
        print(
            f"{row} {col}: coef={coef} se={se} t={t:.2f} p={p:.4f} "
            f"expected='{expected}' printed='{printed}'"
        )
print(f"Mismatches: {mismatches} of {len(entries)} coefficients")
