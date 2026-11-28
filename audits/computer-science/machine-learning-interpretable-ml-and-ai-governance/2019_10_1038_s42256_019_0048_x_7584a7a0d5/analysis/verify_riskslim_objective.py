"""Verify the RiskSLIM optimization objective on p. 12 and quantitative claims in the paper.

Checks:
1. Symbolic proof (SymPy) that the displayed RiskSLIM objective on p. 12:
       L(b) = (1/n) * sum_i log(1 + exp(-sum_j b_j x_{i,j})) + lambda * sum_j 1[b_j != 0]
   omits outcome labels y_i, so for any non-negative covariate x_{i,k} >= 0,
   d/db_k [log(1 + exp(-eta_i))] <= 0 everywhere. Hence replacing any negative
   coefficient b_k < 0 (such as b_5 = -1 in Figure 4) with b_k = 0 strictly
   decreases both the logistic loss (whenever some x_{i,k} > 0) and the L0
   penalty (for lambda > 0).
2. Numerical demonstration on binary features matching Figure 4's 5 covariates.
3. Verification of Figure 4's SCORE -> RISK mapping against sigma(s + b_0) with
   intercept b_0 = -1 (showing the displayed model f(z) = sum_j b_j z_j also
   omits the nonzero intercept b_0 = -1).
4. Verification of COMPAS 130+-factor typographical error probability (>50% at 1%).
"""

import math
import numpy as np
import sympy as sp


def verify_symbolic_monotonicity() -> None:
    b_k, x_ik, rest = sp.symbols("b_k x_ik rest", real=True)
    x_pos = sp.Symbol("x_pos", positive=True)
    loss_i = sp.log(1 + sp.exp(-(rest + b_k * x_pos)))
    dloss_dbk = sp.simplify(sp.diff(loss_i, b_k))
    # dloss_dbk = -x_pos / (exp(b_k*x_pos + rest) + 1), strictly negative for all real b_k when x_pos > 0
    assert dloss_dbk.equals(-x_pos / (sp.exp(b_k * x_pos + rest) + 1))
    assert dloss_dbk.is_negative is True
    # Since d(loss_i)/d(b_k) < 0 everywhere on R for x_pos > 0, loss_i is strictly decreasing in b_k,
    # so for any b_k < 0 we have loss_i(b_k) > loss_i(0). For x_ik = 0, loss_i is constant in b_k.
    loss_zero_x = sp.log(1 + sp.exp(-(rest + b_k * 0)))
    assert sp.diff(loss_zero_x, b_k) == 0
    print(f"[PASS] Symbolic derivative d/db_k log(1 + exp(-(rest + b_k*x_ik))) = {dloss_dbk} < 0 for x_ik > 0")
    print("[PASS] Symbolic proof: for any b_k < 0 and x_ik > 0, loss(b_k) > loss(0) strictly.")


def verify_numeric_fig4_contradiction() -> None:
    # Construct synthetic binary data obeying Figure 4's logical structure:
    # f1: priors >= 2, f2: priors >= 5 (implies f1), f3: local ordinance,
    # f4: age 18-24, f5: age >= 40 (mutually exclusive with f4)
    rng = np.random.default_rng(0)
    n = 500
    priors = rng.integers(0, 8, size=n)
    age = rng.integers(18, 60, size=n)
    X = np.column_stack(
        [
            (priors >= 2).astype(float),
            (priors >= 5).astype(float),
            rng.integers(0, 2, size=n).astype(float),
            ((age >= 18) & (age <= 24)).astype(float),
            (age >= 40).astype(float),
        ]
    )

    def paper_objective(b: np.ndarray, lam: float = 0.01) -> float:
        eta = X @ b
        return float(np.mean(np.log1p(np.exp(-eta))) + lam * np.sum(b != 0))

    b_fig4 = np.array([1, 1, 1, 1, -1])
    b_drop_neg = np.array([1, 1, 1, 1, 0])
    b_all_ten = np.array([10, 10, 10, 10, 10])

    v_fig4 = paper_objective(b_fig4)
    v_drop = paper_objective(b_drop_neg)
    v_ten = paper_objective(b_all_ten)
    assert v_drop < v_fig4, "Setting b_5=0 must strictly beat b_5=-1"
    assert v_ten < v_drop, "Setting b_j=10 dominates on label-free objective"
    print(
        f"[PASS] Numeric check (lam=0.01): paper_obj(Fig4 b=[1,1,1,1,-1])={v_fig4:.6f} "
        f"> paper_obj([1,1,1,1,0])={v_drop:.6f} > paper_obj([10,10,10,10,10])={v_ten:.6f}"
    )


def verify_fig4_intercept() -> None:
    reported = {-1: 11.9, 0: 26.9, 1: 50.0, 2: 73.1, 3: 88.1, 4: 95.3}
    max_err_with_intercept = 0.0
    max_err_without_intercept = 0.0
    for s, pct in reported.items():
        with_b0 = 100.0 / (1.0 + math.exp(-(s - 1)))
        without_b0 = 100.0 / (1.0 + math.exp(-s))
        max_err_with_intercept = max(max_err_with_intercept, abs(with_b0 - pct))
        max_err_without_intercept = max(max_err_without_intercept, abs(without_b0 - pct))
        assert round(with_b0, 1) == pct, f"Mismatch at SCORE={s}: {with_b0:.3f}% vs {pct}%"
    print(
        f"[PASS] Figure 4 RISK table matches 1/(1+exp(-(SCORE - 1))) to 0.1% "
        f"(max diff={max_err_with_intercept:.4f}%, vs {max_err_without_intercept:.2f}% without b_0=-1)"
    )


def verify_compas_typo_prob() -> None:
    p_at_least_one = 1.0 - (1.0 - 0.01) ** 130
    assert p_at_least_one > 0.5
    print(f"[PASS] COMPAS typo check: 1 - 0.99^130 = {p_at_least_one:.6f} (> 0.50)")


if __name__ == "__main__":
    verify_symbolic_monotonicity()
    verify_numeric_fig4_contradiction()
    verify_fig4_intercept()
    verify_compas_typo_prob()
    print("ALL CHECKS COMPLETED SUCCESSFULLY")
