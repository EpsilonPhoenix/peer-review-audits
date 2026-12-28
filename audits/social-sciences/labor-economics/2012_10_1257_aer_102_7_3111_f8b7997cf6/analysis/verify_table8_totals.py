# Audit of Table 8 (Robustness Checks) row sums: Non-durables + Durables vs Total
rows = [
    ("Estimates*", -36, 882, 847),
    ("Baseline**", 18, 390, 408),
    ("pi=1.0", 7, 174, 181),
    ("pi=1.0, beta=0.95^(1/4)", 21, 125, 146),
    ("sig_e2=0.002, sig_u2=0.0, beta=0.95^(1/4)", 40, 292, 332),
    ("sig_e2=0, beta=0.95^(1/4)", 49, 615, 674),
    ("adj_cost=0.05", -21, 380, 359),
    ("adj_cost=0.05, beta=0.91^(1/4)", 3, 445, 448),
    ("beta=1.01, sig_e2=0, no constraints", 1, 7, 8),
    ("beta=1.01, sig_e2=0, adj_cost=0.05, no constraints", 1, -5, -4),
]
for label, nd, dur, tot in rows:
    s = nd + dur
    diff = tot - s
    if diff != 0:
        print(f"MISMATCH {label}: {nd} + {dur} = {s}, reported Total = {tot} (diff = {diff:+d})")
print("All other 8 rows sum identically (diff = 0).")
