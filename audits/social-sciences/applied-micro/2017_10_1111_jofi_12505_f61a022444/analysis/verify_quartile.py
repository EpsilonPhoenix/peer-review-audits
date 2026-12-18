import math
# Table II Panel B, model (iv) abnormal returns with full controls (bottom quartile is baseline).
# CSR2, CSR3, CSR4 coefficients and standard errors hardcoded from Table II Panel B.
tests = [
    ("CSR2 vs CSR1", 0.0480, 0.0341),
    ("CSR3 vs CSR1", 0.0562, 0.0361),
    ("CSR4 vs CSR1", 0.0727, 0.0362),
]
for label, coef, se in tests:
    t = coef / se
    p = math.erfc(abs(t) / math.sqrt(2))
    print(f"{label}: coef={coef} se={se} t={t:.2f} p={p:.4f}")
print(f"adjacent steps (pp): Q1->Q2={0.0480*100:.2f}, Q2->Q3={(0.0562-0.0480)*100:.2f}, Q3->Q4={(0.0727-0.0562)*100:.2f}")
