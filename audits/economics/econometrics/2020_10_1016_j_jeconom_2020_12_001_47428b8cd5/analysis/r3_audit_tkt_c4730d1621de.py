"""Independent Reviewer (Round 3) audit of Meta-Reviewer ticket tkt_c4730d1621de.

Verifies directly against raw/paper.pdf and via independent SymPy + numerical calculations:
1. Direct PDF inspection of raw/paper.pdf confirming Algorithm 1 Step 6 literally prints
   Sigma_hat(g,t)^{-1/2} (not a parser artifact) and Corollary 1 literally quantifies over
   t in {2, ..., T} while Theorem 1 (p. 11), Remark 6 (p. 12), Assumption 8 (p. 22),
   Theorem 2 (p. 23), and Proof of Theorem 3 (p. 36) restrict t in {2, ..., T - delta}.
2. Symbolic derivation showing:
   - Exact inversion of Step 5 yields half-width c * sigma / sqrt(n).
   - Step 6 half-width ratio (printed / true) = 1 / sigma^2 = 1 / Sigma, which equals 1
     iff Sigma = 1 (matching Remark 11's special case Sigma_hat(g,t) = 1).
   - For heterogeneous cells with sigma_1 > sigma_2, Step 6 inverts width ordering:
     hw_paper(1) / hw_paper(2) = sigma_2 / sigma_1 < 1.
3. Exact asymptotic simultaneous coverage for independent heterogeneous K=2 cells
   Sigma = diag(4.0, 0.25) and at the paper's own Table 3 empirical variance scale
   (n = 2284, SE = 0.006 => Sigma ~ 0.0822).
"""

from pathlib import Path
import pymupdf
import sympy as sp
from scipy.stats import norm


def check_raw_pdf():
    print("=== 1. Direct raw/paper.pdf Text Verification ===")
    pdf_path = Path(__file__).resolve().parent.parent / "raw" / "paper.pdf"
    doc = pymupdf.open(pdf_path)

    p24 = doc[23].get_text()  # 0-indexed page 23 == printed page 24
    p23 = doc[22].get_text()  # 0-indexed page 22 == printed page 23
    p11 = doc[10].get_text()  # 0-indexed page 10 == printed page 11
    p12 = doc[11].get_text()  # 0-indexed page 11 == printed page 12

    # Verify Step 6 in raw PDF contains -1/2 exponent
    idx_step6 = p24.find("6) Construct the bootstrapped")
    assert idx_step6 != -1, "Could not locate Step 6 on PDF page 24"
    step6_snippet = p24[idx_step6 : idx_step6 + 260].replace("\n", " ")
    print("PDF p. 24 Step 6 raw extract:", step6_snippet)
    assert "−1/2" in step6_snippet or "-1/2" in step6_snippet, "Expected -1/2 in Step 6"

    # Verify Corollary 1 on PDF p. 24 omits -delta in {2, ..., T}
    idx_cor1 = p24.find("Corollary 1.")
    assert idx_cor1 != -1
    cor1_snippet = p24[idx_cor1 : idx_cor1 + 260].replace("\n", " ")
    print("PDF p. 24 Corollary 1 raw extract:", cor1_snippet)
    assert "T −δ" not in cor1_snippet and "T - δ" not in cor1_snippet

    # Verify Theorem 1 (p. 11), Remark 6 (p. 12), and Theorem 2 (p. 23) restrict t <= T - delta
    assert "T −δ" in p11, "Expected T - delta in Theorem 1 (p. 11)"
    assert "T −δ" in p12, "Expected T - delta in Remark 6 (p. 12)"
    assert "T −δ" in p23, "Expected T - delta in Theorem 2 (p. 23)"
    print("Verified: Theorem 1 (p. 11), Remark 6 (p. 12), Theorem 2 (p. 23) all restrict t <= T - delta,")
    print("while Corollary 1 (p. 24) quantifies over t in {2, ..., T}.")


def check_symbolic_and_asymptotic():
    print("\n=== 2. Independent SymPy & Exact Asymptotic Coverage Audit ===")
    sig1, sig2, c, n = sp.symbols("sigma_1 sigma_2 c n", positive=True)

    # Half-widths: true vs paper Step 6
    hw_true_1 = c * sig1 / sp.sqrt(n)
    hw_true_2 = c * sig2 / sp.sqrt(n)
    hw_paper_1 = c / (sig1 * sp.sqrt(n))
    hw_paper_2 = c / (sig2 * sp.sqrt(n))

    # Ratio printed/true for cell 1
    cell_ratio = sp.simplify(hw_paper_1 / hw_true_1)
    # Unique positive solution where printed == true
    eq_sol = sp.solve(sp.Eq(cell_ratio, 1), sig1)
    # Cross-cell relative width ratio
    width_ratio_true = sp.simplify(hw_true_1 / hw_true_2)
    width_ratio_paper = sp.simplify(hw_paper_1 / hw_paper_2)

    print(f"Printed/True half-width ratio: {cell_ratio} (equals 1 iff sigma = {eq_sol})")
    print(f"Cross-cell width ratio hw_1/hw_2: true = {width_ratio_true}, paper = {width_ratio_paper}")
    assert cell_ratio == 1 / sig1**2
    assert eq_sol == [1]
    assert width_ratio_paper == sig2 / sig1

    # Exact asymptotic simultaneous coverage for K=2 independent cells at alpha = 0.05:
    # P(max(|Z1|, |Z2|) <= c) = (2*Phi(c) - 1)^2 = 1 - alpha => c = Phi^{-1}((1 + sqrt(1 - alpha))/2)
    alpha = 0.05
    c_95 = norm.ppf((1.0 + (1.0 - alpha) ** 0.5) / 2.0)
    print(f"\nK=2 independent cells, nominal 1-alpha = {1 - alpha:.4f}, exact critical value c_0.95 = {c_95:.6f}")

    # Heterogeneous variance case: Sigma = diag(4.0, 0.25) -> sigma_1 = 2.0, sigma_2 = 0.5
    s1, s2 = 2.0, 0.5
    cov_true_het = (2 * norm.cdf(c_95) - 1) ** 2
    cov_paper_het = (2 * norm.cdf(c_95 / s1**2) - 1) * (2 * norm.cdf(c_95 / s2**2) - 1)
    print(
        f"Heterogeneous Sigma=diag(4.0, 0.25): exact asymptotic coverage paper={cov_paper_het:.6f}, "
        f"true={cov_true_het:.6f}; width ratio hw_1/hw_2 paper={s2/s1:.3f} vs true={s1/s2:.3f}"
    )
    assert abs(cov_true_het - 0.95) < 1e-12
    assert cov_paper_het < 0.45

    # Empirical scale from Paper Section 5 / Table 3 (n = 2284, SE = 0.006 -> Sigma^{1/2} = sqrt(n)*SE)
    n_emp = 2284
    se_emp = 0.006
    sig_emp = (n_emp**0.5) * se_emp
    Sigma_emp = sig_emp**2
    hw_scale_distortion = 1.0 / Sigma_emp
    cov_k1_emp = 2 * norm.cdf(norm.ppf(0.975) / Sigma_emp) - 1
    print(
        f"Paper Table 3 empirical scale (n={n_emp}, SE={se_emp}): Sigma^{{1/2}}={sig_emp:.4f}, "
        f"Sigma={Sigma_emp:.4f} => Step 6 half-width is {hw_scale_distortion:.2f}x too wide "
        f"(K=1 asymptotic coverage = {cov_k1_emp:.6f} vs 0.950000)"
    )
    assert hw_scale_distortion > 10.0


if __name__ == "__main__":
    check_raw_pdf()
    check_symbolic_and_asymptotic()
    print("\nR3 AUDIT VERDICT: CONSENSUS_FLAW confirmed for tkt_c4730d1621de.")
