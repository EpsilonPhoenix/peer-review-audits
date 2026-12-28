import math

# Table 2 Model 8 (DV: Log Tobin's q): Gap/Assets coef = 1.23 (SE = 0.355)
# Table 1: Gap/Assets Mean = -0.04, SD = 0.02, Min = -0.22
b_gap = 1.23
se_gap = 0.355
g_mean = -0.04
q_at_mean = 2.45  # reported Tobin's q when Gap takes its mean value (-0.04)

cases = [
    ("min (-0.22)", -0.22, 1.47, -40.0),
    ("-5 SD (-0.14)", -0.14, 1.84, -24.9),
    ("-4 SD (-0.12)", -0.12, 1.94, -20.8),
    ("-3 SD (-0.10)", -0.10, 2.06, -15.9),
    ("-2 SD (-0.08)", -0.08, 2.19, -10.6),
    ("-1 SD (-0.06)", -0.06, 2.30, -6.1),
    ("+1 SD (-0.02)", -0.02, 2.57, +4.9),
    ("zero (0.00)", 0.00, 2.73, +11.4),
    ("+3 SD (0.02)", 0.02, 2.90, +18.4),
]

print("Model 8 linear-in-log(q): implied slope vs reported b_gap = 1.23 (SE = 0.355)")
for label, g, q_rep, pct_rep in cases:
    dg = g - g_mean
    q_exp = q_at_mean * math.exp(b_gap * dg)
    pct_exp = (q_exp / q_at_mean - 1.0) * 100.0
    b_imp = math.log(q_rep / q_at_mean) / dg
    z = (b_imp - b_gap) / se_gap
    # Also check nonlinear log(1 + b_gap * Gap) form from Eqs. (5)-(6)
    ratio_nl = (1.0 + b_gap * g) / (1.0 + b_gap * g_mean)
    pct_nl = (ratio_nl - 1.0) * 100.0
    print(f"{label:14s}: rep={pct_rep:+6.1f}% (q={q_rep:.2f}) | exp={pct_exp:+6.1f}% (q={q_exp:.2f}) | nl={pct_nl:+6.1f}% | b_imp={b_imp:.3f} ({z:+.2f} SE)")
