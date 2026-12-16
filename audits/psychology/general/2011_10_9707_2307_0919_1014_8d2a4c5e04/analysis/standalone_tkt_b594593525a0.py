# Hofstede (2011) p.6 ecological factor analysis claims.
# Paper: K=40 countries, p=32 items (p.6); K=20 units (p.19).
import numpy as np
import sympy as sp

K, m = sp.symbols("K m", positive=True)
aa, bb, ab, wa, wb, wab = sp.symbols("aa bb ab wa wb wab", positive=True)
var = ((aa + wa / m) * (bb + wb / m) + (ab + wab / m) ** 2) / (K - 1)
lim = sp.limit(var, m, sp.oo)
assert sp.simplify(lim - (aa * bb + ab**2) / (K - 1)) == 0
assert sp.simplify(sp.diff(lim, K) + (aa * bb + ab**2) / (K - 1) ** 2) == 0
print(f"lim m->oo Var(S_ab) = {lim} (still depends on K)")

rng = np.random.default_rng(0)
for K_, p_ in [(20, 32), (20, 60)]:
    R = np.corrcoef(rng.standard_normal((K_, p_)), rowvar=False)
    eig = np.linalg.eigvalsh(R)
    rank = int(np.linalg.matrix_rank(R, tol=1e-10))
    zeros = int(np.sum(eig < 1e-10))
    assert rank == K_ - 1 and zeros == p_ - (K_ - 1)
    failed = False
    try:
        np.linalg.cholesky(R)
    except np.linalg.LinAlgError:
        failed = True
    assert failed
    print(f"K={K_}, p={p_}: rank={rank}, zero eigs={zeros}, Cholesky fails")

iu = np.triu_indices(32, k=1)
for K_ in [20, 200]:  # m=inf, Sigma_B=I_32: true r=0, true eig=1
    rms, tops = [], []
    for _ in range(100):
        R = np.corrcoef(rng.standard_normal((K_, 32)), rowvar=False)
        rms.append(float(np.sqrt(np.mean(R[iu] ** 2))))
        tops.append(float(np.linalg.eigvalsh(R)[-1]))
    print(f"K={K_}, m=inf: RMSE={np.mean(rms):.4f} "
          f"(theory {1 / np.sqrt(K_ - 1):.4f}), max eig={np.mean(tops):.2f}")
edge = (1 + np.sqrt(32 / 19)) ** 2
print(f"Marchenko-Pastur null edge p/(K-1)=32/19: {edge:.3f}")
print("More individuals per case does not fix too few cases.")
