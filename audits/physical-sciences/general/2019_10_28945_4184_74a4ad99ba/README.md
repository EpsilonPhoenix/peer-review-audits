# Audit Report: A New Typology Design of Performance Metrics to Measure Errors in Machine Learning Regression Algorithms

## Executive Summary

- **Paper ID:** `10_28945_4184_74a4ad99ba`
- **Status:** `completed`
- **Authors:** Alexei Botchkarev
- **Year:** 2019
- **Venue:** Interdisciplinary Journal of Information, Knowledge, and Management
- **Discipline:** Physical Sciences
- **DOI:** `10.28945/4184`
- **arXiv ID:** `1809.03006`
- **Paper Type:** `methodological`
- **Identification Strategy:** Conceptual / qualitative literature review and morphological typology design (no empirical experiments or causal identification)
- **Generated At:** 2026-12-28 21:47:46 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 5 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 5 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Performance Metrics Framework] (Tables: table_6, table_11, table_12): The proposed performance metrics framework organizes regression, forecasting, and prognostics metrics into four categories: primary metrics, extended metrics, composite metrics, and hybrid sets of metrics.
  > we propose a framework of metrics which includes four (4) categories: primary metrics, extended metrics, composite metrics, and hybrid sets of metrics.
- **`C2`** [Abstract; Primary Metrics Typology; Visualising Typology; Concluding Remarks] (Tables: table_2, table_6, table_7, table_8, table_9, table_10, table_11): Primary metrics are governed by a three-component morphological typology and generic formula m = G_z { N_z [ D_z(A_j, P_j) ] }: point distance (D), normalization (N), and aggregation (G), which covers over 40 commonly used primary metrics.
  > The suggested typology has been shown to cover most of the commonly used primary metrics – total of over 40.
- **`C3`** [Literature Review, Table 1] (Tables: table_1): Surveys over 25 years show a shift from MSE/RMSE (34% in 1982 to 6-10% in 1995-2007) toward MAPE (15% in 1982 to 44-52% in 1995-2007), while MAE remained second in all surveys.
  > In the 1980s, the prevalence of the MSE/RMSE was quite clear with 34 percent – almost twice as high as of the other two metrics. However, in the 1990s, MAPE moved in the leading position and kept it in the 2000s with over 40 percent.
- **`C4`** [Methods of determining a point distance, D (Logarithmic quotient error)] (Tables: table_2, table_10): Logarithmic quotient error D4 = ln(P_j/A_j) is claimed to be symmetric with respect to swapping actual and predicted values and dimensionless.
  > The error is symmetric (to the change of actual and predicted values in the formula) and dimensionless (e.g. Tornqvist et al, 1985; Tofallis, 2015).
- **`C5`** [Appendix 2; Appendix 3] (Tables: table_6, table_7, table_8, table_9, table_10, table_11, table_12, table_13): Mathematical definitions of over 40 primary, extended, and composite metrics are compiled in Appendix 2 and alternative definitions for RAE, MRAE, RSE, and RRSE are given in Appendix 3.
  > Table 3 demonstrates that 40 primary metrics have been conveniently ordered and organized by their components shedding light on the properties of the metrics.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 5)

### [HIGH] MSPE, MdSPE, RMSPE, and RMdSPE misplace the percentage scaling factor 100 (`tkt_f7ebf3a23542`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Appendix 2 (page 34, PDF raw visual check confirmed), MSPE and MdSPE multiply squared relative errors (|e_j|/|A_j|)^2 by 100 instead of 100^2 = 10,000, yielding values 100x smaller than squared percentage errors. Similarly, RMSPE and RMdSPE place 100 inside the square root rather than outside, yielding 10 * sqrt(...) instead of 100 * sqrt(...) — a 10x error relative to percentage units.

**Evidence Anchors:**
- **Location:** Appendix 2, p. 34 (MSPE row) (`appendix`, file `parsed/paper.md`)
> MSPE = 100
> 2
> n
> n ∑(|ej|
> |Aj|)
> j
- **Location:** Appendix 2, p. 34 (RMSPE & RMdSPE rows) (`appendix`, file `parsed/paper.md`)
> 100
> n ∑(|ej|
> RMSPE = √
> |Aj|)
> j
> 2
> j=1,n(|ej|
> RMdSPE = √100 ∗Md
> |Aj|)

**Math / Logic Trace:**

If every observation has a 10% relative error (|e_j|/|A_j| = 0.10), the true percentage error is 10%. Thus MSPE = mean(10^2) = 100 and RMSPE = sqrt(100) = 10%. Using the paper's Appendix 2 formulas gives MSPE = 100 * 0.10^2 = 1.00 (100x too small) and RMSPE = sqrt(100 * 0.10^2) = 1.00 (10x too small). The same factor-of-100 and factor-of-10 errors affect MdSPE and RMdSPE.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Appendix 2 (page 34, PDF raw visual check confirmed), MSPE and MdSPE multiply squared relative errors (|e_j|/|A_j|)^2 by 100 instead of 100^2 = 10,000, yielding values 100x smaller than squared percentage errors. Similarly, RMSPE and RMdSPE place 100 inside the square root rather than outside, yielding 10 * sqrt(...) instead of 100 * sqrt(...) — a 10x error relative to percentage units.
  - **Anchor (Appendix 2, p. 34 (MSPE row), `appendix`, `parsed/paper.md`):**
    > MSPE = 100
    > 2
    > n
    > n ∑(|ej|
    > |Aj|)
    > j
  - **Anchor (Appendix 2, p. 34 (RMSPE & RMdSPE rows), `appendix`, `parsed/paper.md`):**
    > 100
    > n ∑(|ej|
    > RMSPE = √
    > |Aj|)
    > j
    > 2
    > j=1,n(|ej|
    > RMdSPE = √100 ∗Md
    > |Aj|)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently confirmed in the rendered source PDF (Appendix 2, p. 34). MSPE and MdSPE multiply squared relative errors by 100 instead of 100^2 = 10,000, and RMSPE and RMdSPE place 100 inside the square root instead of outside. No footnote or appendix caveat explains or corrects this scaling error.

### [HIGH] Manhattan Distance (MD) formula omits absolute value bars (`tkt_0b0779c82136`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Appendix 2 (page 30, confirmed visually in the source PDF), Manhattan Distance (City Block, L1-norm, Taxicab norm) is grouped under signed error D1 = A_j - P_j = e_j and written as MD = sum(e_j) without absolute values. Because positive and negative errors cancel, this formula is not a norm or distance metric and equals zero whenever errors balance.

**Evidence Anchors:**
- **Location:** Appendix 2, p. 30 (MD row) (`appendix`, file `parsed/paper.md`)
> MD
> Manhattan Distance (City
> Block, L1-norm, Taxicab
> norm)
> MD= ∑ ej

**Math / Logic Trace:**

By definition, the L1 (Manhattan / Taxicab) distance between vectors A and P is sum_{j=1}^n |A_j - P_j| = sum |e_j|. Omitting absolute value bars yields sum(e_j), which violates non-negativity and identity of indiscernibles. For A = [10, 20, 30] and P = [15, 15, 30], e = [-5, 5, 0], so the paper's formula returns MD = 0 instead of 10.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Appendix 2 (page 30, confirmed visually in the source PDF), Manhattan Distance (City Block, L1-norm, Taxicab norm) is grouped under signed error D1 = A_j - P_j = e_j and written as MD = sum(e_j) without absolute values. Because positive and negative errors cancel, this formula is not a norm or distance metric and equals zero whenever errors balance.
  - **Anchor (Appendix 2, p. 30 (MD row), `appendix`, `parsed/paper.md`):**
    > MD
    > Manhattan Distance (City
    > Block, L1-norm, Taxicab
    > norm)
    > MD= ∑ ej
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently confirmed in the rendered source PDF (Appendix 2, p. 30). Manhattan Distance (explicitly labeled City Block, L1-norm, Taxicab norm) is grouped under signed error D1 = A_j - P_j and printed as MD = sum(e_j) without absolute values. That expression fails norm axioms and cancels opposing errors to zero.

### [MEDIUM] D4 = ln(P_j / A_j) is antisymmetric, not symmetric (`tkt_b28521d5b5d8`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In the section on logarithmic quotient error (page 12), the paper states that D4 = ln(P_j/A_j) is symmetric with respect to swapping actual and predicted values. In fact, ln(A_j/P_j) = -ln(P_j/A_j): it is antisymmetric (skew-symmetric). Only the absolute log quotient error D5 = |ln(P_j/A_j)| is invariant (symmetric) under swapping A_j and P_j.

**Evidence Anchors:**
- **Location:** Methods of determining a point distance, D (p. 12) (`text`, file `parsed/paper.md`)
> The error is symmetric (to the
> change of actual and predicted values in the formula) and dimensionless (e.g. Tornqvist et al,
> 1985; Tofallis, 2015).

**Math / Logic Trace:**

For any A_j > 0, P_j > 0 with A_j != P_j, D4(P_j, A_j) = ln(A_j/P_j) = -ln(P_j/A_j) = -D4(A_j, P_j) != D4(A_j, P_j). Thus D4 is antisymmetric rather than symmetric in the sense of leaving the result unchanged when A_j and P_j are swapped (unlike D5 = |ln(P_j/A_j)|).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In the section on logarithmic quotient error (page 12), the paper states that D4 = ln(P_j/A_j) is symmetric with respect to swapping actual and predicted values. In fact, ln(A_j/P_j) = -ln(P_j/A_j): it is antisymmetric (skew-symmetric). Only the absolute log quotient error D5 = |ln(P_j/A_j)| is invariant (symmetric) under swapping A_j and P_j.
  - **Anchor (Methods of determining a point distance, D (p. 12), `text`, `parsed/paper.md`):**
    > The error is symmetric (to the
    > change of actual and predicted values in the formula) and dimensionless (e.g. Tornqvist et al,
    > 1985; Tofallis, 2015).
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed verbatim on p. 12. Although the cited literature sometimes refers to log-ratios as symmetric in magnitude, D4 = ln(P_j/A_j) is mathematically antisymmetric (skew-symmetric): swapping A_j and P_j negates its sign. Only D5 = |ln(P_j/A_j)| is invariant under swapping A_j and P_j. Remains a minor precision issue.

### [MEDIUM] MRAE Option 2 in Appendix 3 introduces an erroneous 1/n factor (`tkt_00bdd4dfc12e`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Appendix 3 (page 37, visually confirmed in the PDF), the alternative formula for Mean Relative Absolute Error (MRAE, Option 2) divides the sum of absolute errors by n times the sum of absolute deviations from the mean, which equals RAE_Option2 / n. For constant error magnitude, this quantity decays as O(1/n) rather than measuring an average relative error.

**Evidence Anchors:**
- **Location:** Appendix 3, p. 37 (MRAE Option 2) (`appendix`, file `parsed/paper.md`)
> Option 2
> ∑
> | ej|
> n
> j=1
> n∑
> |Aj−A̅|
> n
> j=1
> MRAE=

**Math / Logic Trace:**

When both numerator and denominator are already sums over j=1..n, their ratio sum(|e_j|)/sum(|A_j - A_bar|) is already equivalent to mean(|e_j|)/mean(|A_j - A_bar|), because the two 1/n factors cancel. Including an extra 1/n in the denominator produces RAE / n, which depends arbitrarily on sample size n (e.g., 0.10 at n=4, 0.01 at n=40, 0.001 at n=400 for constant |e|=2).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Appendix 3 (page 37, visually confirmed in the PDF), the alternative formula for Mean Relative Absolute Error (MRAE, Option 2) divides the sum of absolute errors by n times the sum of absolute deviations from the mean, which equals RAE_Option2 / n. For constant error magnitude, this quantity decays as O(1/n) rather than measuring an average relative error.
  - **Anchor (Appendix 3, p. 37 (MRAE Option 2), `appendix`, `parsed/paper.md`):**
    > Option 2
    > ∑
    > | ej|
    > n
    > j=1
    > n∑
    > |Aj−A̅|
    > n
    > j=1
    > MRAE=
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently confirmed in the rendered source PDF (Appendix 3, p. 37). MRAE Option 2 places an extra factor of n in the denominator (sum(|e_j|) / (n * sum(|A_j - A_bar|))), turning it into RAE / n, which shrinks as O(1/n) with constant error magnitude. No alternative convention justifies that factor.

### [LOW] GRMSE formula is algebraically identical to GMAE (`tkt_8cea4fbeea46`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Appendix 2 (page 34, visually confirmed in the PDF), Geometric Root Mean Squared Error (GRMSE) is listed as a distinct squared-error metric, (prod_{j=1}^n e_j^2)^{1/(2n)}. For all real errors e_j, (e_j^2)^{1/(2n)} = |e_j|^{1/n}, so GRMSE is mathematically identical to GMAE and does not exhibit squared-error outlier sensitivity.

**Evidence Anchors:**
- **Location:** Appendix 2, p. 34 (GRMSE row) (`appendix`, file `parsed/paper.md`)
> GRMSE= √∏
> ej
> 2
> n
> 2n
> j=1

**Math / Logic Trace:**

By the laws of exponents for real e_j, (prod_{j=1}^n e_j^2)^{1/(2n)} = (prod_{j=1}^n |e_j|^2)^{1/(2n)} = (prod_{j=1}^n |e_j|)^{2/(2n)} = (prod_{j=1}^n |e_j|)^{1/n} = GMAE. Thus GRMSE as written is an exact algebraic duplicate of GMAE.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Appendix 2 (page 34, visually confirmed in the PDF), Geometric Root Mean Squared Error (GRMSE) is listed as a distinct squared-error metric, (prod_{j=1}^n e_j^2)^{1/(2n)}. For all real errors e_j, (e_j^2)^{1/(2n)} = |e_j|^{1/n}, so GRMSE is mathematically identical to GMAE and does not exhibit squared-error outlier sensitivity.
  - **Anchor (Appendix 2, p. 34 (GRMSE row), `appendix`, `parsed/paper.md`):**
    > GRMSE= √∏
    > ej
    > 2
    > n
    > 2n
    > j=1
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently confirmed in the rendered source PDF (Appendix 2, p. 34). By basic laws of exponents for real errors, (prod e_j^2)^{1/(2n)} simplifies identically to (prod |e_j|)^{1/n} = GMAE. Listing GRMSE under D3 as a distinct squared-error metric is mathematically redundant.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
