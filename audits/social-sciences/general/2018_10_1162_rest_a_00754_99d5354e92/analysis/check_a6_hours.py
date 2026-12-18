# Appendix Table A6 (country-clustered SEs) vs Table 4 (robust SEs), IV hours columns (5)-(6)
# Numbers hardcoded from the paper: Table 4 Panel B and Appendix Table A6 Panel B.
from scipy import stats

robust = [(-0.289, 0.169), (-0.266, 0.155)]      # Table 4, no country trends / with country trends
clustered = [(-0.289, 0.118), (-0.266, 0.123)]   # Appendix Table A6, same columns
n_countries = 17
df_cluster = n_countries - 1

for label, pairs in [("Table 4 robust", robust), ("Appendix Table A6 clustered by country", clustered)]:
    for j, (b, se) in enumerate(pairs, start=5):
        t = b / se
        p_norm = 2 * stats.norm.sf(abs(t))
        p_t = 2 * stats.t.sf(abs(t), df_cluster)
        print(f"{label} col({j}): b={b} se={se} t={t:.3f} p_normal={p_norm:.4f} p_t16={p_t:.4f} sig5pct_t16={p_t < 0.05}")

for j, ((b1, se1), (b2, se2)) in enumerate(zip(robust, clustered), start=5):
    print(f"col({j}) SE change robust->clustered: {se1} -> {se2} ({100*(se2-se1)/se1:.1f}%)")
