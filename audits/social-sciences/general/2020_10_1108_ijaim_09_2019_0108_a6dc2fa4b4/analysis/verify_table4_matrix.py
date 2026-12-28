import numpy as np

# Table IV (post-2013 correlation matrix, p. 16)
R = np.array([
    [1.000, 0.034, 0.096, 0.079, 0.014, 0.288, 0.311],
    [0.034, 1.000, 0.096, 0.079, 0.014, 0.288, 0.281],
    [0.096, 0.096, 1.000, 0.079, 0.014, 0.288, 0.184],
    [0.079, 0.079, 0.079, 1.000, 0.014, 0.288, 0.195],
    [0.014, 0.014, 0.014, 0.014, 1.000, 0.288, 0.184],
    [0.288, 0.288, 0.288, 0.288, 0.288, 1.000, 0.173],
    [0.311, 0.281, 0.184, 0.195, 0.184, 0.173, 1.000],
])
names = ["TobinsQ", "ESGDS", "Hold", "Women%", "Bsize", "Lev", "LogFS"]
for i in [2, 3, 4, 5]:
    offdiag = R[i, :i]
    print(f"Row {i+1} ({names[i]}) lower-tri: {offdiag.tolist()} -> all_equal={np.all(offdiag == offdiag[0])}")
eigs = np.linalg.eigvalsh(R)
print(f"Min eigenvalue: {eigs.min():.6f}")
print(f"Hold vs ESGDS pre-2013=0.880, post-2013=0.096 (diff={0.880-0.096:.3f})")
