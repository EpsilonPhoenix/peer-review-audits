import math

# Table IV Panel D (internal vs external stakeholder CSR), post-crisis rows.
# Paper star rule (Table II/IV notes): *** = 1%, ** = 5%, * = 10% (two-sided).
# Values below are copied directly from Table IV Panel D in the paper.
cells = [
    ("Int. Stakeholder CSR * Post-crisis, abnormal return", 0.0049, 0.0029, "**"),
    ("Ext. Stakeholder CSR * Post-crisis, raw return", 0.0057, 0.0040, "*"),
]

def two_sided_p(coef, se):
    t = abs(coef / se)
    return t, math.erfc(t / math.sqrt(2.0))

def expected_stars(p):
    if p < 0.01:
        return "***"
    if p < 0.05:
        return "**"
    if p < 0.10:
        return "*"
    return "none"

for label, coef, se, printed in cells:
    t, p = two_sided_p(coef, se)
    # Smallest p-value compatible with rounding coef/se to 4 decimal places:
    # largest possible |t| uses coef+0.00005 and se-0.00005.
    t_max = (abs(coef) + 0.00005) / (se - 0.00005)
    p_min = math.erfc(t_max / math.sqrt(2.0))
    print(f"{label}: coef={coef} se={se} printed={printed}")
    print(f"  t={t:.4f} p={p:.4f} expected={expected_stars(p)}")
    print(f"  rounding check: smallest possible p={p_min:.4f}")
print("Conclusion: 0.0049** should be * only (p~0.09, min p>0.05); 0.0057* should have no stars (p~0.15, min p>0.10).")
