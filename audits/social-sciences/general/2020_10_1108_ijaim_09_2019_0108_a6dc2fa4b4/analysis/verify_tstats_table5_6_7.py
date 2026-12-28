from scipy import stats

# (table, model/col, var, coef, t_stat, reported_stars, df)
rows = [
    ("Table V", "2009-2012", "ESGDS", 0.056, 2.52, "***", 1025),
    ("Table V", "2009-2012", "Hold", 0.96, 1.76, "**", 1025),
    ("Table V", "2014-2018", "Hold", 0.132, 1.91, "**", 904),
    ("Table V", "2009-2012", "Bsize", 0.062, 2.221, "***", 1025),
    ("Table V", "2014-2018", "Bsize", 0.053, 1.731, "***", 904),
    ("Table V", "Pooled", "Bsize", 0.067, 1.621, "***", 1936),
    ("Table VI", "2009-2012", "LowESG", 0.008, 1.13, "*", 1025),
    ("Table VI", "2014-2018", "LowESG", 0.009, 1.02, "*", 904),
    ("Table VI", "Pooled", "LowESG", 0.007, 0.54, "*", 1936),
    ("Table VI", "2009-2012", "MediumESG", 0.079, 2.47, "***", 1025),
    ("Table VI", "2014-2018", "HighESG", 0.197, 2.49, "***", 904),
    ("Table VI", "Pooled", "HighESG", 0.166, 2.31, "***", 1936),
    ("Table VI", "2014-2018", "Bsize", 0.053, 1.731, "***", 904),
    ("Table VI", "Pooled", "Bsize", 0.067, 1.621, "***", 1936),
    ("Table VII", "Model 2", "ESGDS*Hold", 0.096, 0.76, "ns", 1937),
    ("Table VII", "Model 5", "ESGDS*Hold", 0.098, 0.63, "ns", 902),
    ("Table VII", "Model 5", "Hold", 0.006, 1.06, "*", 902),
    ("Table VII", "Model 5", "ESGDS", 0.063, 2.20, "***", 902),
    ("Table VII", "Model 4", "ESGDS*Bsize", 0.522, 2.24, "***", 1937),
    ("Table VII", "Model 5", "IR", 0.007, 1.10, "*", 902),
    ("Table VII", "Model 5", "ESGDS*IR", 0.189, 1.81, "**", 902),
]

def stars(p):
    return "***" if p < 0.01 else "**" if p < 0.05 else "*" if p < 0.10 else "ns"

for tbl, col, var, coef, t, rep, df in rows:
    p = 2 * stats.t.sf(abs(t), df)
    exp = stars(p)
    if exp != rep or var == "ESGDS*Hold":
        print(f"{tbl} | {col} | {var}: coef={coef}, t={t}, p={p:.4f}, expected={exp}, reported={rep}")
