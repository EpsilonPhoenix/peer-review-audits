# Verify Table 1 hyperparameter grid counts (Ustun & Rudin, arXiv:1502.04269, p. 16)
rows = [
    ("CART",        39,     39),
    ("C5.0T",       39,     39),
    ("C5.0R",       39,     39),
    ("Lasso",       39000,  39 * 1000),
    ("Ridge",       39000,  39 * 1000),
    ("Elastic Net", 975000, 39 * 1000 * 19),
    ("SVM Lin.",    975,    39 * 25),
    ("SVM RBF",     975,    39 * 25),
    ("SLIM",        1,      1),
]
for method, reported, computed in rows:
    diff = reported - computed
    flag = " <-- MISMATCH" if diff != 0 else ""
    print(f"{method:12s}: reported={reported:6d}, computed={computed:6d}, diff={diff:+d}{flag}")
