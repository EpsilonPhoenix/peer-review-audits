# Coefficients reported positive alongside negative t-statistics (Tables V, VI, VII)
inversions = [
    ("Table V", "2009-2012", "Lev", 1.817, -11.65),
    ("Table V", "2014-2018", "Lev", 0.0780, -3.23),
    ("Table V", "Pooled", "Lev", 0.0962, -3.74),
    ("Table V", "2009-2012", "LogFS", 7.787, -11.79),
    ("Table V", "2014-2018", "LogFS", 1.179, -10.05),
    ("Table V", "Pooled", "LogFS", 1.175, -9.59),
    ("Table V", "2009-2012", "_cons", 178.0, -13.37),
    ("Table V", "2014-2018", "_cons", 31.62, -12.7),
    ("Table V", "Pooled", "_cons", 79.08, -10.84),
    ("Table VI", "2009-2012", "Lev", 1.945, -10.45),
    ("Table VI", "2014-2018", "Lev", 0.058, -2.83),
    ("Table VI", "Pooled", "Lev", 0.046, -2.15),
    ("Table VI", "2009-2012", "LogFS", 2.951, -11.79),
    ("Table VI", "2014-2018", "LogFS", 2.512, -10.05),
    ("Table VI", "Pooled", "LogFS", 3.162, -9.529),
    ("Table VI", "2009-2012", "_cons", 177.8, -11.57),
    ("Table VI", "2014-2018", "_cons", 27.62, -13.7),
    ("Table VI", "Pooled", "_cons", 63.15, -11.02),
    ("Table VII", "Model 2", "Lev", 0.070, -2.98),
    ("Table VII", "Model 3", "Lev", 0.065, -2.71),
    ("Table VII", "Model 4", "Lev", 0.068, -2.88),
    ("Table VII", "Model 5", "Lev", 0.088, -3.848),
    ("Table VII", "Model 2", "_cons", 18.7, -12.6),
    ("Table VII", "Model 3", "_cons", 15.26, -13.17),
    ("Table VII", "Model 4", "_cons", 23.78, -10.13),
    ("Table VII", "Model 5", "_cons", 21.38, -11.15),
]
bad = [r for r in inversions if r[3] > 0 and r[4] < 0]
print(f"Sign inversions (positive coef, negative t): {len(bad)} / {len(inversions)}")
for tbl, col, var, coef, t in bad:
    print(f"  {tbl} | {col} | {var}: coef=+{coef}, t={t}")
