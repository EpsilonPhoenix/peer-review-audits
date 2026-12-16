# Audit Report: Root mean square error (RMSE) or mean absolute error (MAE)? – Arguments against avoiding RMSE in the literature

## Executive Summary

- **Paper ID:** `10_5194_gmd_7_1247_2014_7eb42d7810`
- **Status:** `completed`
- **Authors:** Tianfeng Chai, Roland R. Draxler
- **Year:** 2014
- **Venue:** Geoscientific model development
- **DOI:** `10.5194/gmd-7-1247-2014`
- **Paper Type:** `methodological`
- **Identification Strategy:** Mathematical/analytical derivation (L1/L2 vector norms and triangle inequality) combined with a Monte Carlo simulation of N(0, 1) Gaussian pseudo-errors across varying sample sizes.
- **Generated At:** 2026-11-28 23:12:27 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-hydrogen-medium`
- **`reviewer`:** `gemini-4-neon-high`
- **`meta_reviewer`:** `gemini-4-neon-high`
- **Submissions:** 4 total (4 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 4 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 4 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 2 (Interpretation of RMSE and MAE), p. 1248, Table 1] (Tables: table_1): When errors are unbiased and follow a zero-mean, unit-variance Gaussian distribution with sample size n >= 100, RMSE reconstructs the error distribution's standard deviation within 5% of the true value (SE = 1), whereas MAE converges to 0.80 (approximating sqrt(2/pi), the mean of the half-normal distribution).
  > When there are more samples, reconstructing the error distribution using RMSEs will be even more reliable.
- **`C2`** [Section 2 (Interpretation of RMSE and MAE), p. 1248, Table 1] (Tables: table_1): Neither RMSE nor MAE is robust when the sample size is very small (n = 4 or n = 10), exhibiting large variability across random seeds.
  > It should be noted that all statistics are less useful when there are only a limited number of error samples.
- **`C3`** [Section 3 (Triangle inequality of a metric), p. 1249, Eqs. (3)-(7)]: RMSE satisfies the triangle inequality required for a distance metric (proven via the L2-norm of n-dimensional error vectors, |epsilon|_2 = sqrt(n) * RMSE), whereas the counterexample cited by Willmott et al. (2009) applies to MSE rather than RMSE.
  > the mean square error (MSE), which cannot be used as a distance metric, rather than the RMSE.
- **`C4`** [Section 4 (Summary and discussion), pp. 1249-1250] (Tables: table_1): RMSE is not ambiguous in its meaning and is more appropriate than MAE when model errors follow a normal distribution, for gradient/sensitivity calculations and data assimilation cost functions, and for discriminating among models when large errors matter, though a combination of metrics is often required.
  > We present that the RMSE is not ambiguous in its meaning, and it is more appropriate to use than the MAE when model errors follow a normal distribution.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 4)

### [MEDIUM] Mathematically impossible RMSE < MAE entry in Table 1 (n = 4, 4th realization) (`tkt_e4044a0c2c29`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `gemini-4-neon-high`

**Summary:** In Table 1 (row n = 4), the 4th paired realization reports RMSE = 1.02 alongside MAE = 1.16, violating the Cauchy-Schwarz / Jensen inequality (RMSE >= MAE) that the paper itself states in Section 1. Visual inspection of the source PDF (raw/paper.pdf, p. 2) confirms this is printed verbatim in the published paper and is not a parser/OCR artifact; it remains impossible even after allowing for worst-case 2-decimal rounding or truncation.

**Evidence Anchors:**
- **Location:** Table 1, row n = 4 (p. 1248) (`table`, file `parsed/tables/table_1.json`)
> 4 | 0.92, 0.65, 1.48, 1.02, 0.79 | 0.70, 0.57, 1.33, 1.16, 0.76
- **Location:** Table 1 caption (p. 1248) (`text`, file `parsed/paper.md`)
> Five sets
> of errors of size n are generated with different random seeds.
- **Location:** Section 1 (p. 1247) (`text`, file `parsed/paper.md`)
> When
> both metrics are calculated, the RMSE is by deﬁnition never
> smaller than the MAE.

**Math / Logic Trace:**

1. For any real error vector e = (e_1, ..., e_n), Cauchy-Schwarz gives (sum_{i=1}^n |e_i|)^2 <= n * sum_{i=1}^n e_i^2, so MAE = (1/n) sum |e_i| <= sqrt((1/n) sum e_i^2) = RMSE. 2. Table 1's caption specifies 'Five sets of errors of size n are generated with different random seeds' (i.e., five paired realizations per n, not ten independent draws). Seed-by-seed pairing is independently confirmed by strong positive correlations across positions (n=4: r=0.9093, exact 1-sided permutation p=0.0167, and excluding seed 4, r=0.9750; n=10: r=0.8988, p=0.0250; n=100: r=0.5885, p=0.1500; n=1000: r=0.8770, p=0.0500; Fisher combined p=0.001355 across n in {4,10,100,1000}, and p=0.008701 even excluding n=4). 3. At n=4, seed 4 reports RMSE = 1.02 and MAE = 1.16 (RMSE - MAE = -0.14, ratio RMSE/MAE = 0.8793 < 1). 4. Even under worst-case 2-decimal rounding (true RMSE <= 1.025, true MAE >= 1.155), true RMSE <= 1.025 < 1.155 <= true MAE (minimum impossible gap = 0.130). Under truncation (true RMSE < 1.03, true MAE >= 1.16), the gap is still > 0.130. 5. Direct inspection of raw/paper.pdf page 2 confirms the published table prints '0.92, 0.65, 1.48, 1.02, 0.79' and '0.70, 0.57, 1.33, 1.16, 0.76'.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
uv run python verify_t1_table1_impossible.py
```
- **Observed Summary:** VIOLATION CONFIRMED: n=4 seed 4 has RMSE=1.02 < MAE=1.16 (diff=-0.14, ratio=0.8793; min gap >= 0.130 after +/-0.005 rounding); pairing confirmed by Fisher combined permutation p=0.001355 (p=0.008701 excluding n=4).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-neon-high):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 1 (row n = 4), the 4th paired realization reports RMSE = 1.02 alongside MAE = 1.16, violating the Cauchy-Schwarz / Jensen inequality (RMSE >= MAE) that the paper itself states in Section 1. Visual inspection of the source PDF (raw/paper.pdf, p. 2) confirms this is printed verbatim in the published paper and is not a parser/OCR artifact; it remains impossible even after allowing for worst-case 2-decimal rounding or truncation.
  - **Anchor (Table 1, row n = 4 (p. 1248), `table`, `parsed/tables/table_1.json`):**
    > 4 | 0.92, 0.65, 1.48, 1.02, 0.79 | 0.70, 0.57, 1.33, 1.16, 0.76
  - **Anchor (Table 1 caption (p. 1248), `text`, `parsed/paper.md`):**
    > Five sets
    > of errors of size n are generated with different random seeds.
  - **Anchor (Section 1 (p. 1247), `text`, `parsed/paper.md`):**
    > When
    > both metrics are calculated, the RMSE is by deﬁnition never
    > smaller than the MAE.
  - **Verification Command (`analysis`):** `uv run python verify_t1_table1_impossible.py` (exit `0` — VIOLATION CONFIRMED: n=4 seed 4 has RMSE=1.02 < MAE=1.16 (diff=-0.14, ratio=0.8793; min gap >= 0.130 after +/-0.005 rounding); pairing confirmed by Fisher combined permutation p=0.001355 (p=0.008701 excluding n=4).)
- **R2 — `meta_reviewer` (gemini-4-neon-high):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently confirmed via direct visual inspection of raw/paper.pdf (page 2, Table 1) and mathematical verification in meta_verify_r2.py. In Table 1 row n = 4, the printed RMSEs are '0.92, 0.65, 1.48, 1.02, 0.79' and MAEs are '0.70, 0.57, 1.33, 1.16, 0.76', confirming this is not an OCR/parser artifact. Position 4 gives RMSE = 1.02 < MAE = 1.16 (diff = -0.14; worst-case 2-decimal rounding still leaves true RMSE <= 1.025 < 1.155 <= true MAE, impossible gap >= 0.130). Even under the strongest adversarial defense—relaxing seed-by-seed ordering to allow ANY bijection between the 5 RMSEs and 5 MAEs—0 out of all 5! = 120 permutations satisfy RMSE >= MAE (even with +/-0.005 rounding tolerance), because two MAEs (1.16, 1.33) exceed 1.02 while only one RMSE (1.48) exceeds 1.02 (Hall's Marriage Theorem / Pigeonhole Principle). Moreover, the caption explicitly states 'Five sets of errors of size n are generated with different random seeds' (not ten independent sets), and independent exact 1-sided permutation correlation tests confirm seed-by-seed pairing across rows (n=4: r=0.9093, p=0.0167; n=10: r=0.8988, p=0.0250; n=100: r=0.5885, p=0.1500; n=1000: r=0.8770, p=0.0500; Fisher combined p=0.001355 across n in {4,10,100,1000}, and p=0.003463 including n=10000). No footnote, caveat, or discussion addresses this contradiction of the Cauchy-Schwarz / Jensen inequality stated in Section 1.
  - **Anchor (Table 1, row n = 4 (p. 1248), `table`, `parsed/tables/table_1.json`):**
    > 4 | 0.92, 0.65, 1.48, 1.02, 0.79 | 0.70, 0.57, 1.33, 1.16, 0.76
  - **Anchor (Table 1 caption (p. 1248), `text`, `parsed/paper.md`):**
    > Five sets
    > of errors of size n are generated with different random seeds.
  - **Anchor (Section 1 (p. 1247), `text`, `parsed/paper.md`):**
    > When
    > both metrics are calculated, the RMSE is by deﬁnition never
    > smaller than the MAE.
  - **Verification Command (`analysis`):** `uv run python meta_verify_r2.py` (exit `0` — Confirmed n=4 pos 4 RMSE=1.02 < MAE=1.16 (min gap 0.130 after rounding), 0/120 valid permutations even with +/-0.005 rounding, and Fisher combined pairing p=0.001355 (0.003463 incl. n=10000).)

### [MEDIUM] Overstated n >= 100 'within 5%' RMSE accuracy claim contradicts exact chi-square sampling distribution (`tkt_e578dd795fc1`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `gemini-4-neon-high`

**Summary:** Generalizing from only 5 Monte Carlo realizations in Table 1, Section 2 claims that once n >= 100, RMSE reconstructs the Gaussian error standard deviation within 5% of the true value (SE = 1). Exact chi-square sampling theory for i.i.d. N(0, 1) errors shows that at n = 100, RMSE falls within 5% of 1.0 only 52.0% of the time (48.0% failure rate), its expected absolute error is 5.64%, its 95% sampling interval is [0.862, 1.138] (+/-13.8%), and achieving 95% probability of being within 5% actually requires n >= 768.

**Evidence Anchors:**
- **Location:** Section 2 (p. 1248) (`text`, file `parsed/paper.md`)
> When the sample size reaches 100 or above, us-
> ing the calculated RMSEs one can re-construct the error dis-
> tribution close to its “truth” or “exact solution”, with its stan-
> dard deviation within 5 % to its truth (i.e., SE = 1).
- **Location:** Section 4 (p. 1249) (`text`, file `parsed/paper.md`)
> Table 1 shows that with enough samples (n ≥100),
> including those outliers, one can closely re-construct the er-
> ror distribution.

**Math / Logic Trace:**

1. Under the paper's exact simulation model, e_1, ..., e_n ~ i.i.d. N(0, 1), so n * RMSE^2 = sum_{i=1}^n e_i^2 ~ chi^2_n. 2. At n = 100, P(0.95 <= RMSE <= 1.05) = F_{chi^2_100}(100 * 1.05^2) - F_{chi^2_100}(100 * 0.95^2) = F_{chi^2_100}(110.25) - F_{chi^2_100}(90.25) = 0.5200 (48.0% of samples violate the 5% bound). Even with 2-decimal rounding ([0.945, 1.055)), coverage is only 56.29%. 3. The exact 95% sampling interval of RMSE at n = 100 is [sqrt(chi^2_{100, 0.025}/100), sqrt(chi^2_{100, 0.975}/100)] = [0.8615, 1.1382] (+/-13.8%, nearly 3x wider than 5%), E[|RMSE - 1|] = 0.0564 (5.64% > 5%), and P(|RMSE - 1| > 0.10) = 15.72%. 4. Obtaining P(|RMSE - 1| <= 0.05) >= 0.90 requires n >= 541, and >= 0.95 requires n >= 768. 5. All 5 seeds at n = 100 in Table 1 ([1.05, 1.03, 1.03, 1.00, 1.04]) happened to land within 5% by chance (exact probability 0.5200^5 = 0.0380; rounded 0.5629^5 = 0.0565), leading to an invalid general sample-size rule.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
uv run python verify_t2_n100_coverage.py
```
- **Observed Summary:** At n=100, exact P(|RMSE-1|<=0.05)=0.5200 (48.0% fail; rounded 0.5629), 95% CI=[0.8615, 1.1382], E[|RMSE-1|]=0.0564, P(|RMSE-1|>0.10)=0.1572; >=90% coverage requires n>=541 and >=95% requires n>=768.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-neon-high):** `NEW` → `PROPOSED`
  - **Rationale:** Generalizing from only 5 Monte Carlo realizations in Table 1, Section 2 claims that once n >= 100, RMSE reconstructs the Gaussian error standard deviation within 5% of the true value (SE = 1). Exact chi-square sampling theory for i.i.d. N(0, 1) errors shows that at n = 100, RMSE falls within 5% of 1.0 only 52.0% of the time (48.0% failure rate), its expected absolute error is 5.64%, its 95% sampling interval is [0.862, 1.138] (+/-13.8%), and achieving 95% probability of being within 5% actually requires n >= 768.
  - **Anchor (Section 2 (p. 1248), `text`, `parsed/paper.md`):**
    > When the sample size reaches 100 or above, us-
    > ing the calculated RMSEs one can re-construct the error dis-
    > tribution close to its “truth” or “exact solution”, with its stan-
    > dard deviation within 5 % to its truth (i.e., SE = 1).
  - **Anchor (Section 4 (p. 1249), `text`, `parsed/paper.md`):**
    > Table 1 shows that with enough samples (n ≥100),
    > including those outliers, one can closely re-construct the er-
    > ror distribution.
  - **Verification Command (`analysis`):** `uv run python verify_t2_n100_coverage.py` (exit `0` — At n=100, exact P(|RMSE-1|<=0.05)=0.5200 (48.0% fail; rounded 0.5629), 95% CI=[0.8615, 1.1382], E[|RMSE-1|]=0.0564, P(|RMSE-1|>0.10)=0.1572; >=90% coverage requires n>=541 and >=95% requires n>=768.)
- **R2 — `meta_reviewer` (gemini-4-neon-high):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently confirmed against exact chi-square sampling theory and full-text context (Sections 2 and 4). Attempting the best adversarial defense—that the authors were only summarizing the 5 realizations in Table 1—fails because Section 2 states this as a general rule ('When the sample size reaches 100 or above, using the calculated RMSEs one can re-construct the error distribution close to its "truth" or "exact solution", with its standard deviation within 5 % to its truth (i.e., SE = 1)') and Section 4 reiterates it as a methodological conclusion ('Table 1 shows that with enough samples (n >= 100), including those outliers, one can closely re-construct the error distribution'). Nor can it be defended as referring to bias E[RMSE] (at n=10, E[RMSE]=0.9754 is already within 2.5% of 1, yet the text explicitly deems n=10 non-robust). Under the paper's exact i.i.d. N(0, 1) model, n*RMSE^2 ~ chi^2_n, and independent calculation in meta_verify_r2.py reproduces every Reviewer figure: at n=100, exact P(|RMSE-1|<=0.05)=0.520005 (48.0% failure rate; rounded [0.945, 1.055] coverage is still only 0.562856), 95% sampling interval is [0.8615, 1.1382] (+/-13.8%), E[|RMSE-1|]=0.056419 (>5%), P(|RMSE-1|>0.10)=0.157180, and achieving 90% or 95% probability within 5% requires n>=541 or n>=768 respectively. Generalizing from 5 lucky seeds (joint probability 0.0380 exact / 0.0565 rounded) produces an invalid general sample-size rule.
  - **Anchor (Section 2 (p. 1248), `text`, `parsed/paper.md`):**
    > When the sample size reaches 100 or above, us-
    > ing the calculated RMSEs one can re-construct the error dis-
    > tribution close to its “truth” or “exact solution”, with its stan-
    > dard deviation within 5 % to its truth (i.e., SE = 1).
  - **Anchor (Section 4 (p. 1249), `text`, `parsed/paper.md`):**
    > Table 1 shows that with enough samples (n ≥100),
    > including those outliers, one can closely re-construct the er-
    > ror distribution.
  - **Verification Command (`analysis`):** `uv run python meta_verify_r2.py` (exit `0` — Exact chi^2_100 verification: P(|RMSE-1|<=0.05)=0.520005 (rounded 0.562856), 95% CI=[0.861521, 1.138250], E[|RMSE-1|]=0.056419, P(|RMSE-1|>0.10)=0.157180; >=90% requires n>=541, >=95% requires n>=768.)

### [MEDIUM] Section 2 falsely claims MAE is suitable for uniformly distributed errors; RMSE actually beats MAE more strongly on uniform than on normal errors (MAE is optimal for Laplace errors) (`tkt_84884daecf58`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `meta_reviewer` / `gemini-4-neon-high`

**Summary:** Concluding Section 2's distributional argument for RMSE over MAE, the paper claims that 'The MAE is suitable to describe uniformly distributed errors. Because model errors are likely to have a normal distribution rather than a uniform distribution, the RMSE is a better metric to present than the MAE for such a type of data.' This gets statistical estimation theory backwards: for zero-mean uniform errors U(-a, a), the maximum likelihood estimator is the L_infinity norm (max |e_i|), and comparing MAE vs. RMSE directly shows RMSE is 1.67x more efficient than MAE for scale estimation (ARE = 3/5 = 0.60, an even larger advantage for RMSE than under normal errors where ARE = 0.876) and L2 (mean) is 3.0x more efficient than L1 (median) for location estimation. The error distribution for which MAE is the optimal MLE metric—and beats RMSE—is the heavy-tailed Laplace (double-exponential) distribution, not the uniform distribution.

**Evidence Anchors:**
- **Location:** Section 2 (p. 1248) (`text`, file `parsed/paper.md`)
> The MAE is suitable to describe uniformly distributed
> errors. Because model errors are likely to have a normal dis-
> tribution rather than a uniform distribution, the RMSE is a
> better metric to present than the MAE for such a type of data.

**Math / Logic Trace:**

1. Let errors e_1, ..., e_n be i.i.d. from a zero-mean symmetric scale family. 2. For Uniform(-a, a): (a) The complete sufficient statistic and MLE for a is M = max_i |e_i| (L_infinity norm), with Var(M/a) = O(1/n^2), not MAE (L1). (b) Comparing MAE vs. RMSE directly as scale estimators: |e| ~ U(0, a) has E[|e|] = a/2 and Var(|e|) = a^2/12, so a_hat_MAE = 2*MAE has exact relative variance n*Var(a_hat_MAE/a) = 1/3 = 0.3333. Meanwhile e^2 has E[e^2] = a^2/3 and Var(e^2) = 4a^4/45, so by the delta method a_hat_RMSE = sqrt(3)*RMSE has asymptotic relative variance n*Var(a_hat_RMSE/a) = Var(e^2)/(4*(E[e^2])^2) = 1/5 = 0.2000. Thus ARE(MAE vs. RMSE) = 3/5 = 0.6000 (MAE has 5/3 = 1.6667x larger variance than RMSE; confirmed at n=100 over 200,000 Monte Carlo trials: MSE ratio = 1.6583, while L_inf MLE MSE is ~20x smaller than RMSE). (c) For location estimation under U(-a, a), the L1/MAE minimizer (sample median) has asymptotic variance a^2/n vs. a^2/(3n) for the L2/RMSE minimizer (sample mean), i.e., ARE = 1/3 (3.0x worse). 3. Compare with Normal(0, sigma^2): for scale estimation, n*Var(sigma_hat_MAE/sigma) = pi/2 - 1 = 0.5708 vs. n*Var(sigma_hat_RMSE/sigma) = 1/2 = 0.5000, giving ARE(MAE vs. RMSE) = 1/(pi - 2) = 0.8760 (variance ratio 1.1416x), and location ARE = 2/pi = 0.6366. Hence RMSE actually outperforms MAE by a LARGER margin on uniform errors than on normal errors! 4. Conversely, for Laplace(0, b) with f(e) = (1/(2b))*exp(-|e|/b), MAE is the exact MLE and sufficient statistic for b with n*Var(b_hat_MAE/b) = 1 vs. 5/4 = 1.25 for RMSE (scale ARE = 1.25; location ARE = 2.0). Framing the choice as 'normal vs. uniform' misstates the statistical theory of L1 vs. L2 metrics and omits the actual heavy-tailed/Laplacian regime where MAE outperforms RMSE.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
uv run python verify_m1_uniform_mae.py
```
- **Observed Summary:** SymPy + 200k MC check confirmed: on Uniform(-a,a), scale ARE(MAE vs RMSE)=3/5=0.60 (MC n=100 MSE ratio 1.6583) and location ARE=1/3, worse than on Normal (scale ARE=0.8760, location ARE=0.6366), whereas on Laplace(0,b), MAE beats RMSE (scale ARE=1.25, location ARE=2.0).

**Deliberation Transcript (R1–R4):**
- **R2 — `meta_reviewer` (gemini-4-neon-high):** `NEW` → `PROPOSED_BY_META`
  - **Rationale:** Concluding Section 2's distributional argument for RMSE over MAE, the paper claims that 'The MAE is suitable to describe uniformly distributed errors. Because model errors are likely to have a normal distribution rather than a uniform distribution, the RMSE is a better metric to present than the MAE for such a type of data.' This gets statistical estimation theory backwards: for zero-mean uniform errors U(-a, a), the maximum likelihood estimator is the L_infinity norm (max |e_i|), and comparing MAE vs. RMSE directly shows RMSE is 1.67x more efficient than MAE for scale estimation (ARE = 3/5 = 0.60, an even larger advantage for RMSE than under normal errors where ARE = 0.876) and L2 (mean) is 3.0x more efficient than L1 (median) for location estimation. The error distribution for which MAE is the optimal MLE metric—and beats RMSE—is the heavy-tailed Laplace (double-exponential) distribution, not the uniform distribution.
  - **Anchor (Section 2 (p. 1248), `text`, `parsed/paper.md`):**
    > The MAE is suitable to describe uniformly distributed
    > errors. Because model errors are likely to have a normal dis-
    > tribution rather than a uniform distribution, the RMSE is a
    > better metric to present than the MAE for such a type of data.
  - **Verification Command (`analysis`):** `uv run python verify_m1_uniform_mae.py` (exit `0` — SymPy + 200k MC check confirmed: on Uniform(-a,a), scale ARE(MAE vs RMSE)=3/5=0.60 (MC n=100 MSE ratio 1.6583) and location ARE=1/3, worse than on Normal (scale ARE=0.8760, location ARE=0.6366), whereas on Laplace(0,b), MAE beats RMSE (scale ARE=1.25, location ARE=2.0).)
- **R3 — `reviewer` (gemini-4-neon-high):** `PROPOSED_BY_META` → `CONSENSUS_FLAW`
  - **Rationale:** Independent verification confirms that Section 2 (p. 1248) commits a genuine statistical-theory error by claiming that 'The MAE is suitable to describe uniformly distributed errors' and framing the RMSE-vs-MAE choice as 'normal distribution rather than a uniform distribution.' First, checking both parsed/paper.md (lines 207-214) and raw/paper.pdf (p. 1248) confirms the quote is verbatim, 'uniform' appears nowhere else in the manuscript, and 'Laplace' / 'double-exponential' is never mentioned—so no footnote or later caveat mitigates the claim. Second, within the Generalized Normal (Subbotin) scale family f(e) proportional to exp(-|e/alpha|^beta), MAE (L1) is the MLE and sufficient statistic for Laplace errors (beta = 1, excess kurtosis +3), RMSE (L2) is the MLE for Normal errors (beta = 2, excess kurtosis 0), and MaxAE (L_infinity) is the complete sufficient statistic and MLE for Uniform(-a, a) errors (beta -> infinity, excess kurtosis -6/5, with UMVUE variance 1/(n(n+2)) = O(1/n^2)). Moving from Normal to Uniform moves in the opposite direction of MAE's optimality: symbolically, scale ARE(MAE vs RMSE) drops from 1/(pi - 2) = 0.8760 on Normal to 3/5 = 0.6000 on Uniform (whereas it is 5/4 = 1.2500 on Laplace), and location ARE(L1 median vs L2 mean) drops from 2/pi = 0.6366 on Normal to 1/3 = 0.3333 on Uniform (whereas it is 2.0 on Laplace). Third, independent finite-sample Monte Carlo (100,000 trials) across all Table 1 sample sizes n in {4, 10, 100, 1000} confirms that MAE never outperforms RMSE on Uniform(-1, 1) even in small samples: MSE(2*MAE)/MSE(sqrt(3)*RMSE) = 1.4668 (n=4), 1.5866 (n=10), 1.6567 (n=100), and 1.6661 (n=1000), and location MSE(median)/MSE(mean) = 1.6060 (n=4) up to 2.9847 (n=1000), while L_infinity dominates both. The medium severity and math_derivation_error classification are appropriate.
  - **Anchor (Section 2 (p. 1248, concluding paragraph), `text`, `parsed/paper.md`):**
    > Condensing a set of error values into a single number, ei-
    > ther the RMSE or the MAE, removes a lot of information.
    > The best statistics metrics should provide not only a perfor-
    > mance measure but also a representation of the error distribu-
    > tion. The MAE is suitable to describe uniformly distributed
    > errors. Because model errors are likely to have a normal dis-
    > tribution rather than a uniform distribution, the RMSE is a
    > better metric to present than the MAE for such a type of data.
  - **Verification Command (`analysis`):** `uv run python r3_audit_m1.py` (exit `0` — Confirmed verbatim quote in parsed/paper.md with no other occurrences of 'uniform' or 'Laplace'. Symbolic Generalized Normal check confirms scale ARE(MAE vs RMSE) = 5/4=1.25 (Laplace, kurt=+3), 1/(pi-2)=0.8760 (Normal, kurt=0), 3/5=0.6000 (Uniform, kurt=-6/5), and L_inf UMVUE variance = 1/(n(n+2)). Finite-sample MC (100k trials) on Uniform(-1,1) confirms MSE(2*MAE)/MSE(sqrt(3)*RMSE) = 1.4668 (n=4), 1.5866 (n=10), 1.6567 (n=100), 1.6661 (n=1000), and location MSE(median)/MSE(mean) = 1.6060 to 2.9847, strictly worse than RMSE and L_inf at every tested n.)

### [LOW] Footnote 1 misdefines the standard error of the mean as the sample standard deviation (missing 1/sqrt(n)) (`tkt_4e74e8a156e4`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `gemini-4-neon-high`

**Summary:** Footnote 1 (p. 1248) defines 'the SE of mean' as the square root of the bias-corrected sample variance, SE = sqrt((1/(n-1)) * sum_{i=1}^n (e_i - e_bar)^2). That formula is the sample standard deviation s, not the standard error of the mean (SEM = s / sqrt(n)), omitting the 1/sqrt(n) factor and additionally conflating an unbiased population mean (E[e_i] = 0) with a zero sample mean (e_bar = 0).

**Evidence Anchors:**
- **Location:** Section 2, Footnote 1 (p. 1248) (`footnote`, file `parsed/paper.md`)
> 1For unbiased error distributions, the standard error (SE) is
> equivalent to the RMSE as the sample mean is assumed to be
> zero. For an unknown error distribution, the SE of mean is the
> square root of the “bias-corrected sample variance”. That is, SE =

**Math / Logic Trace:**

1. Footnote 1 (verified visually on raw/paper.pdf p. 2) states: 'For an unknown error distribution, the SE of mean is the square root of the "bias-corrected sample variance". That is, SE = sqrt((1/(n-1)) sum_{i=1}^n (e_i - e_bar)^2), where e_bar = (1/n) sum_{i=1}^n e_i.' 2. The written formula is the sample standard deviation s = sqrt(s^2), which estimates the individual-error standard deviation sigma. 3. The standard error of the mean (SEM) is s / sqrt(n) = sqrt((1/(n(n-1))) sum_{i=1}^n (e_i - e_bar)^2), which is smaller by a factor of sqrt(n) (e.g., 10x smaller at n = 100 and 1000x smaller at n = 1,000,000) and converges to 0 rather than sigma = 1. 4. Additionally, the first sentence states that for unbiased error distributions SE equals RMSE 'as the sample mean is assumed to be zero'; unbiasedness means population E[e_i] = 0, not sample mean e_bar = 0 (and also replaces denominator n - 1 with n when the population mean is known to be 0).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
uv run python verify_t3_footnote1_sem.py
```
- **Observed Summary:** Symbolic check confirms Footnote 1's formula gives sample SD s instead of standard error of the mean s/sqrt(n), overstating SEM by a factor of sqrt(n).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-neon-high):** `NEW` → `PROPOSED`
  - **Rationale:** Footnote 1 (p. 1248) defines 'the SE of mean' as the square root of the bias-corrected sample variance, SE = sqrt((1/(n-1)) * sum_{i=1}^n (e_i - e_bar)^2). That formula is the sample standard deviation s, not the standard error of the mean (SEM = s / sqrt(n)), omitting the 1/sqrt(n) factor and additionally conflating an unbiased population mean (E[e_i] = 0) with a zero sample mean (e_bar = 0).
  - **Anchor (Section 2, Footnote 1 (p. 1248), `footnote`, `parsed/paper.md`):**
    > 1For unbiased error distributions, the standard error (SE) is
    > equivalent to the RMSE as the sample mean is assumed to be
    > zero. For an unknown error distribution, the SE of mean is the
    > square root of the “bias-corrected sample variance”. That is, SE =
  - **Verification Command (`analysis`):** `uv run python verify_t3_footnote1_sem.py` (exit `0` — Symbolic check confirms Footnote 1's formula gives sample SD s instead of standard error of the mean s/sqrt(n), overstating SEM by a factor of sqrt(n).)
- **R2 — `meta_reviewer` (gemini-4-neon-high):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently confirmed by inspecting Footnote 1 directly on raw/paper.pdf (page 2, bottom of right column) and parsed/paper.md (lines 215-228). While geosciences papers sometimes informally use 'standard error' to mean the standard error of the estimate (RMSE/SD), Footnote 1 explicitly writes 'the SE of mean is the square root of the "bias-corrected sample variance"' and prints the exact formula SE = sqrt((1/(n-1)) * sum_{i=1}^n (e_i - e_bar)^2). That formula is unambiguously the sample standard deviation s, NOT the standard error of the mean (SEM = s / sqrt(n)), omitting the 1/sqrt(n) factor and overstating SEM by sqrt(n). Furthermore, the first sentence of Footnote 1 conflates an unbiased population error distribution (E[e_i] = 0) with a zero sample mean ('as the sample mean is assumed to be zero'), whereas setting e_bar = 0 in the 1/(n-1) formula still differs from RMSE's 1/n denominator (knowing the population mean is 0 removes the degree-of-freedom penalty and yields denominator n for the sample SD, not SEM). The Reviewer's 'low' severity rating is well-calibrated.
  - **Anchor (Section 2, Footnote 1 (p. 1248), `footnote`, `parsed/paper.md`):**
    > 1For unbiased error distributions, the standard error (SE) is
    > equivalent to the RMSE as the sample mean is assumed to be
    > zero. For an unknown error distribution, the SE of mean is the
    > square root of the “bias-corrected sample variance”. That is, SE =
  - **Verification Command (`analysis`):** `uv run python meta_verify_r2.py` (exit `0` — Confirmed symbolically that Footnote 1 defines sample SD s = sqrt((1/(n-1)) sum (e_i - e_bar)^2) as 'the SE of mean', exceeding true SEM = s/sqrt(n) by factor sqrt(n).)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
