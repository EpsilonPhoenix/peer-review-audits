import math

# Reported (table, row, col, coef, se, stars) in Algan & Cahuc (AER 2010)
# Using standard two-tailed normal approximation as a lower bound on p-value
checks = [
    ("Table 12", "Initial income 1870/1930",    "Col (2)",  0.24,    0.95,    "**"),
    ("Table 11", "Political institutions",      "Col (2)", -134.57,  95.97,   "**"),
    ("Table 11", "Political institutions",      "Col (3)", -120.21,  113.74,  "*"),
    ("Table 11", "Inherited trust 1935/2000",   "Col (5)",  31429.61, 10778.15, "*"),
]

def two_tailed_z_p(z):
    return math.erfc(abs(z) / math.sqrt(2.0))

print("Table    | Variable                 | Col     | Coef      | SE       | Stars | t/z    | p(normal)")
for tbl, var, col, b, se, stars in checks:
    z = b / se
    p = two_tailed_z_p(z)
    print(f"{tbl:8s} | {var:24s} | {col:7s} | {b:9.2f} | {se:8.2f} | {stars:5s} | {z:+6.3f} | {p:.4f}")

assert two_tailed_z_p(0.24 / 0.95) > 0.79
assert two_tailed_z_p(-134.57 / 95.97) > 0.15
assert two_tailed_z_p(-120.21 / 113.74) > 0.28
print("VERIFIED: 3 severely over-starred coefficients (p_normal = 0.80, 0.16, 0.29) and 1 under-starred (t=2.92, p=0.004).")
