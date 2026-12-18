import math
# Table III (Enron/WorldCom, N=412): numbers hardcoded from the paper's Table III.
# Columns (i)-(ii): linear CSR (primary measure). Columns (iii)-(iv): CSR>0 indicator.
tests = [
    ("linear CSR, raw return", 0.026, 0.044),
    ("linear CSR, abnormal return", 0.060, 0.053),
    ("CSR>0 indicator, raw return", 0.073, 0.039),
    ("CSR>0 indicator, abnormal return", 0.095, 0.044),
]
for label, coef, se in tests:
    t = coef / se
    p = math.erfc(abs(t) / math.sqrt(2))
    print(f"{label}: coef={coef} se={se} t={t:.2f} p={p:.4f} bonferroni4={min(1.0, 4*p):.4f}")
print(f"Enron sample as share of 1673-firm main sample: {412/1673:.1%}")
