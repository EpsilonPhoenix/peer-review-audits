# Appendix Table A7 Panel C: robot services / wage bill functional form.
# Numbers hardcoded from Appendix Table A7 Panel C1 (OLS) and Panel C2 (first-stage F).
from scipy import stats

ols = [
    ("Delta ln(VA/H) col(1), no country trends", 0.133, 0.069),
    ("Delta ln(VA/H) col(2), country trends",    0.126, 0.053),
    ("Delta ln(VA) col(3), no country trends",   0.120, 0.079),
    ("Delta ln(VA) col(4), country trends",      0.127, 0.070),
]
for label, b, se in ols:
    t = b / se
    p = 2 * stats.norm.sf(abs(t))  # large-sample approx, n=210 in Panel C
    print(f"{label}: b={b} se={se} t={t:.3f} p~{p:.4f} significant_at_5pct={p < 0.05}")

first_stage_F = 5.7  # Appendix Table A7 Panel C2, all six columns
print(f"Panel C instrument first-stage F = {first_stage_F} (below conventional 10 threshold: {first_stage_F < 10})")
print(f"sqrt(F) = {first_stage_F ** 0.5:.3f}")
