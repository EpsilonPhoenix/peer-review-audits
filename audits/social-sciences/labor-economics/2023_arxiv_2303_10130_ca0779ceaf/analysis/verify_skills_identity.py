# Skills regression table (alpha, beta, zeta columns), coefficients as printed.
# Paper definitions: alpha = E1, beta = E1 + 0.5*E2, zeta = E1 + E2.
# Hence beta = (alpha + zeta) / 2 for every occupation, and OLS coefficients
# on the same regressors must satisfy the same identity.
rows = [
    ("Constant", 0.082, -0.112, 0.300),
    ("Active Listening", 0.128, 0.214, 0.449),
    ("Mathematics", -0.127, 0.161, 0.787),
    ("Reading Comprehension", 0.153, 0.470, -0.346),
    ("Science", -0.114, -0.230, -0.346),
    ("Speaking", -0.028, 0.133, 0.294),
    ("Writing", 0.368, 0.467, 0.566),
    ("Active Learning", -0.157, -0.065, 0.028),
    ("Critical Thinking", -0.264, -0.196, -0.129),
    ("Learning Strategies", -0.072, -0.209, -0.346),
    ("Monitoring", -0.067, -0.149, -0.232),
    ("Programming", 0.637, 0.623, 0.609),
]
matching = 0
for name, alpha, beta, zeta in rows:
    predicted_beta = (alpha + zeta) / 2
    implied_zeta = 2 * beta - alpha
    diff = beta - predicted_beta
    if abs(diff) <= 0.0015:
        matching += 1
    print(
        f"{name}: predicted_beta={predicted_beta:.3f} printed_beta={beta:.3f} "
        f"diff={diff:+.3f} implied_zeta={implied_zeta:.3f} printed_zeta={zeta:.3f}"
    )
print(f"Rows matching within rounding (|diff|<=0.0015): {matching} of {len(rows)}")
