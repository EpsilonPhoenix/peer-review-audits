# Numbers extracted from Slack et al. (2020): Table 1 sizes; Experimental Setup 90%/10% split;
# Effectiveness text SHAP fidelity COMPAS 91%, Communities & Crime 75%, German 80% (LIME 100%).
datasets = [
    ("COMPAS", 6172, 91),
    ("Communities & Crime", 1994, 75),
    ("German Credit", 1000, 80),
]
for name, n_total, fidelity_pct in datasets:
    n_test_approx = round(0.10 * n_total)
    mismatch_pct = 100.0 - fidelity_pct
    mismatch_n_approx = mismatch_pct / 100.0 * n_test_approx
    print(
        f"{name}: N={n_total}, test~{n_test_approx}, fidelity={fidelity_pct}%, "
        f"mismatch={mismatch_pct:.1f}% (~{mismatch_n_approx:.1f} test points)"
    )
print("Conclusion: SHAP scaffold disagrees with f on 9-25% of held-out real inputs, not 0%.")
