# Table 3 (hepatitis) and Table 4 (obesity): SMAPE and MAPE are hardcoded from the paper.
# Paper Eq. (7): MAPE term p = |X-Y|/|Y|. Paper Eq. (8) on the 0-to-2 scale: s = 2|X-Y|/(|X|+|Y|).
# For Y != 0 and error > 0, s/p = 2|Y|/(|X|+|Y|) <= 2. Hence on the same cases mean(SMAPE) <= 2*mean(MAPE).
hep = {"RF": (1.808, 0.092), "LR": (1.840, 0.197), "DT": (0.073, 0.080)}
ob = {"RF": (0.087, 0.094), "DT": (0.326, 0.286), "LR": (0.296, 0.325)}
max_ratio = 0.0
for x in [-2.0, -0.5, 0.0, 0.3, 1.0, 3.0]:
    for y in [0.5, 1.0, 2.0, 4.0]:
        p = abs(x-y)/abs(y)
        s = 2*abs(x-y)/(abs(x)+abs(y))
        if p > 0:
            max_ratio = max(max_ratio, s/p)
print(f"Lemma check on grid: max SMAPE-term / MAPE-term = {max_ratio:.6f} (bound is 2)")
for name, (smape, mape) in hep.items():
    bound = 2*mape
    print(f"Hepatitis {name}: SMAPE={smape:.3f} 2xMAPE={bound:.3f} excess={smape-bound:.3f} ratio={smape/mape:.3f} violates_bound={smape > bound}")
for name, (smape, mape) in ob.items():
    bound = 2*mape
    print(f"Obesity {name}: SMAPE={smape:.3f} 2xMAPE={bound:.3f} excess={smape-bound:.3f} ratio={smape/mape:.3f} violates_bound={smape > bound}")
healthy_share = 540/615
print(f"Hepatitis healthy share = 540/615 = {healthy_share:.6f}; if a true zero gets any non-zero prediction its SMAPE term is 2, contribution = {2*healthy_share:.6f}")
