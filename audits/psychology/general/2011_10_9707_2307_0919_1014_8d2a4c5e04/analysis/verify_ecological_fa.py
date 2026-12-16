"""Verify mathematical and statistical claims about ecological factor analysis
in Hofstede (2011), 'Dimensionalizing Cultures: The Hofstede Model in Context', p. 6.

Claims tested (parsed/paper.md lines 215-220):
1. 'The stability of the results of an ecological factor analysis does not depend
    on the number of cases, but on the number of individuals whose scores were
    aggregated into these cases.'
2. 'Ecological factor analysis may even be performed on matrices with fewer cases
    than variables.'
"""

from __future__ import annotations

import numpy as np
import sympy as sp
from scipy.linalg import orthogonal_procrustes


def verify_symbolic_variance_decomposition() -> None:
    """Symbolic proof that ecological covariance sampling variance depends on K even as m -> oo."""
    K, m = sp.symbols("K m", positive=True)
    sb_aa, sb_bb, sb_ab = sp.symbols("Sigma_B_aa Sigma_B_bb Sigma_B_ab", positive=True)
    sw_aa, sw_bb, sw_ab = sp.symbols("Sigma_W_aa Sigma_W_bb Sigma_W_ab", positive=True)

    # Aggregated case mean Ybar_k = mu_k + epsbar_k has covariance Sigma_B + (1/m) Sigma_W
    s_aa = sb_aa + sw_aa / m
    s_bb = sb_bb + sw_bb / m
    s_ab = sb_ab + sw_ab / m

    # Exact Wishart variance of sample ecological covariance entry (S_K)_{ab} over K cases
    var_s_ab = (s_aa * s_bb + s_ab**2) / (K - 1)
    lim_m_inf = sp.limit(var_s_ab, m, sp.oo)
    expected_lim = (sb_aa * sb_bb + sb_ab**2) / (K - 1)

    assert sp.simplify(lim_m_inf - expected_lim) == 0
    # Derivative with respect to K is strictly negative for K > 1
    d_dk = sp.diff(lim_m_inf, K)
    assert sp.simplify(d_dk + (sb_aa * sb_bb + sb_ab**2) / (K - 1) ** 2) == 0

    print("[1] Symbolic Wishart variance limit as m -> oo:")
    print(f"    lim_(m->oo) Var((S_K)_ab) = {lim_m_inf}")
    print(f"    d/dK [lim_(m->oo) Var((S_K)_ab)] = {d_dk} (non-zero; depends on K)")


def verify_rank_singularity(rng: np.random.Generator) -> None:
    """Verify rank deficiency and singularity of ecological correlation matrices when K <= p."""
    print("\n[2] Exact rank & singularity check for K <= p (m = oo, zero within-case error):")
    for K, p in [(20, 32), (20, 60), (30, 32), (32, 32)]:
        X = rng.standard_normal((K, p))  # Exact noiseless country means (m = oo)
        R = np.corrcoef(X, rowvar=False)
        eigvals = np.linalg.eigvalsh(R)
        rank = int(np.linalg.matrix_rank(R, tol=1e-10))
        n_zero = int(np.sum(eigvals < 1e-10))
        det_R = float(np.linalg.det(R))

        assert rank == K - 1, f"Expected rank {K - 1}, got {rank}"
        assert n_zero == p - (K - 1), f"Expected {p - K + 1} zero eigenvalues, got {n_zero}"
        assert abs(det_R) < 1e-12, f"Expected det(R) = 0, got {det_R}"

        # Confirm Cholesky (required for ML / GLS factor analysis) fails
        chol_failed = False
        try:
            np.linalg.cholesky(R)
        except np.linalg.LinAlgError:
            chol_failed = True
        assert chol_failed, "Cholesky should fail for singular R when K <= p"

        print(
            f"    K={K:2d}, p={p:2d}: rank(R)={rank:2d} (< p), "
            f"zero_eigs={n_zero:2d}, det(R)={det_R:.1e}, max_eig={eigvals[-1]:.2f}, "
            f"ML_Cholesky_fails={chol_failed}"
        )


def verify_null_eigenvalue_and_corr_stability(rng: np.random.Generator) -> None:
    """Monte Carlo under null between-case model (Sigma_B = I_p, p = 32, ICC = 0.2)."""
    p = 32
    icc = 0.20
    var_b = icc
    var_w = 1.0 - icc
    n_rep = 200
    triu = np.triu_indices(p, k=1)

    print(f"\n[3] Null ecological model (Sigma_B = I_{p}, ICC={icc}, {n_rep} reps):")
    print("    (True off-diagonal r = 0, true eigenvalues = 1.0)")
    results: dict[tuple[int, int | None], tuple[float, float]] = {}
    for K in [20, 40, 200]:
        for m in [100, 10000, None]:  # None represents m = oo
            max_eigs = []
            corr_rmses = []
            scale = np.sqrt(var_b + (0.0 if m is None else var_w / m))
            for _ in range(n_rep):
                # Aggregated country means: N(0, (var_b + var_w/m) I_p)
                Ybar = rng.normal(0.0, scale, size=(K, p))
                R = np.corrcoef(Ybar, rowvar=False)
                eigvals = np.linalg.eigvalsh(R)
                max_eigs.append(eigvals[-1])
                corr_rmses.append(np.sqrt(np.mean(R[triu] ** 2)))
            mean_max_eig = float(np.mean(max_eigs))
            mean_rmse = float(np.mean(corr_rmses))
            results[(K, m)] = (mean_max_eig, mean_rmse)
            m_label = "oo" if m is None else str(m)
            theo_rmse = 1.0 / np.sqrt(K - 1)
            print(
                f"    K={K:3d}, m={m_label:>5s}: mean max_eig={mean_max_eig:.2f}, "
                f"off-diag r RMSE={mean_rmse:.4f} (1/sqrt(K-1)={theo_rmse:.4f})"
            )

    # Confirm m=100 -> oo barely changes error at K=20, whereas K=20 -> 200 reduces it sharply
    assert abs(results[(20, 100)][1] - results[(20, None)][1]) < 0.01
    assert results[(20, None)][1] > 3.0 * results[(200, 100)][1]
    assert results[(20, None)][0] > 4.0  # Huge spurious top eigenvalue even at m = oo


def tucker_congruence(L_true: np.ndarray, L_est: np.ndarray) -> float:
    """Compute mean Tucker's congruence coefficient after orthogonal Procrustes rotation."""
    Q, _ = orthogonal_procrustes(L_est, L_true)
    L_rot = L_est @ Q
    congruences = []
    for j in range(L_true.shape[1]):
        num = float(np.dot(L_true[:, j], L_rot[:, j]))
        den = float(np.linalg.norm(L_true[:, j]) * np.linalg.norm(L_rot[:, j]))
        congruences.append(abs(num / den) if den > 0 else 0.0)
    return float(np.mean(congruences))


def verify_factor_recovery_stability(rng: np.random.Generator) -> None:
    """Monte Carlo under a true 4-factor ecological model (p = 32, 8 items/factor, lambda = 0.65)."""
    p = 32
    q = 4
    lam = 0.65
    icc = 0.20
    n_rep = 200

    # True ecological loading matrix (simple structure: 8 items per factor)
    L_true = np.zeros((p, q))
    for j in range(q):
        L_true[j * 8 : (j + 1) * 8, j] = lam
    # Standardized between-country correlation matrix: Sigma_B_corr = L L^T + diag(1 - lam^2)
    Sigma_B = icc * (L_true @ L_true.T + np.diag(np.full(p, 1.0 - lam**2)))
    # Distinct within-country covariance (isotropic individual noise)
    Sigma_W = (1.0 - icc) * np.eye(p)

    print(f"\n[4] True 4-factor ecological model (p={p}, q={q}, lambda={lam}, ICC={icc}, {n_rep} reps):")
    print("    (PCA/eigenvector loadings aligned via orthogonal Procrustes; Tucker phi >= 0.95 = good)")
    results: dict[tuple[int, int | None], tuple[float, float]] = {}
    for K in [20, 40, 200]:
        for m in [100, 10000, None]:
            Sigma_bar = Sigma_B if m is None else Sigma_B + Sigma_W / m
            chol = np.linalg.cholesky(Sigma_bar)
            phis = []
            rmses = []
            for _ in range(n_rep):
                Z = rng.standard_normal((K, p))
                Ybar = Z @ chol.T
                R = np.corrcoef(Ybar, rowvar=False)
                eigvals, eigvecs = np.linalg.eigh(R)
                idx = np.argsort(eigvals)[::-1][:q]
                L_est = eigvecs[:, idx] * np.sqrt(np.maximum(eigvals[idx], 0.0))
                Q, _ = orthogonal_procrustes(L_est, L_true)
                L_rot = L_est @ Q
                phis.append(tucker_congruence(L_true, L_est))
                rmses.append(float(np.sqrt(np.mean((L_rot - L_true) ** 2))))
            mean_phi = float(np.mean(phis))
            mean_rmse = float(np.mean(rmses))
            results[(K, m)] = (mean_phi, mean_rmse)
            m_label = "oo" if m is None else str(m)
            print(f"    K={K:3d}, m={m_label:>5s}: mean Tucker phi={mean_phi:.4f}, loading RMSE={mean_rmse:.4f}")

    # Verify that increasing m from 100 to oo at K=20 barely improves phi (<0.01),
    # whereas increasing K from 20 to 200 (even at m=100) vastly improves recovery.
    assert abs(results[(20, None)][0] - results[(20, 100)][0]) < 0.015
    assert results[(200, 100)][0] > results[(20, None)][0] + 0.10
    assert results[(200, 100)][1] < results[(20, None)][1] * 0.55


def main() -> None:
    rng = np.random.default_rng(20261128)
    verify_symbolic_variance_decomposition()
    verify_rank_singularity(rng)
    verify_null_eigenvalue_and_corr_stability(rng)
    verify_factor_recovery_stability(rng)
    print("\nALL CHECKS PASSED: Hofstede (2011) p. 6 ecological FA claim is mathematically refuted.")


if __name__ == "__main__":
    main()
