# Difference rows must equal the subtraction of the two printed coefficients
# in the same column. All values are copied directly from the paper's tables
# (Table IV Panel A and Table V, CSR-measured-in-2005 columns).
# Coefficients are printed to 4 decimal places, so a reported difference can
# differ from the subtraction of the printed coefficients by at most
# 0.00005 (crisis) + 0.00005 (post-crisis) + 0.00005 (difference) = 0.00015
# if it is only rounding.

rows = [
    ("Table IV Panel A, abnormal return: Crisis - Post-crisis", 0.0153, 0.0020, 0.0124),
    ("Table V, CSR in 2005, abnormal return: Crisis - Post-crisis", 0.0097, 0.0023, 0.0076),
]

for label, crisis, post, reported in rows:
    calc = crisis - post
    gap = calc - reported
    # Range of true differences compatible with rounding the inputs:
    lo = (crisis - 0.00005) - (post + 0.00005)
    hi = (crisis + 0.00005) - (post - 0.00005)
    print(f"{label}: {crisis} - {post} = {calc:.4f}; reported = {reported:.4f}; gap = {gap:+.4f}")
    print(f"  true difference compatible with rounding of inputs: ({lo:.4f}, {hi:.4f}); reported value range: ({reported-0.00005:.5f}, {reported+0.00005:.5f})")
    print(f"  |gap|={abs(gap):.4f} exceeds rounding tolerance 0.00015: {abs(gap) > 0.00015}")
