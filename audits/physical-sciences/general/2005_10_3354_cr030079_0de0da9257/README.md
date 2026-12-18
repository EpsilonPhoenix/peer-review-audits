# Audit Report: Advantages of the mean absolute error (MAE) over the root mean square error (RMSE) in assessing average model performance

## Executive Summary

- **Paper ID:** `10_3354_cr030079_0de0da9257`
- **Status:** `completed`
- **Authors:** Cort J. Willmott, Kenji Matsuura
- **Year:** 2005
- **Venue:** Climate Research
- **Discipline:** Physical Sciences
- **DOI:** `10.3354/cr030079`
- **Paper Type:** `theoretical_formal`
- **Identification Strategy:** No causal identification strategy; analytical mathematical derivation with a hypothetical numerical illustration (Table 1) and an illustrative re-use of published pairwise precipitation-field differences (Fig. 1, from Fekete et al. 2004)
- **Generated At:** 2026-12-17 23:39:15 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 2 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 2 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract and Section 3 (Assessment of MAE and RMSE)]: RMSE is not a measure of average error alone: for a set of errors it varies with three characteristics - the average-error magnitude (MAE), the variability within the distribution of error magnitudes, and the square root of the number of errors (n^1/2) - and is bounded by MAE <= RMSE <= n^1/2 * MAE, whereas MAE is an unambiguous measure of average error.
  > average error). RMSE varies with the variability within the distribution of error magnitudes and with
- **`C2`** [Section 3 and Table 1] (Tables: Table 1 (table_1)): In the hypothetical Table 1 example, with the total absolute error held fixed at 8 and MAE fixed at 2 in all five cases of 4 errors, RMSE nevertheless rises steadily from 2.0 to 4.0 (sum of squared errors 16, 20, 28, 50, 64) as error is concentrated into fewer, larger errors and error-magnitude variance increases from zero to its maximum.
  > Table 1. Five hypothetical sets (cases) of 4 errors, and their
- **`C3`** [Section 3 and Fig. 1]: Illustratively, for 10 MAE/RMSE pairs computed from pairwise differences among 5 mean-annual global precipitation fields (Fekete et al. 2004), RMSE is always larger than MAE and the RMSE-MAE difference grows with MAE but not monotonically; because n (grid area) is constant across these pairs, that scatter is attributed solely to differing error-magnitude variances.
  > (Fig. 1) that RMSE is always larger than MAE, and that
- **`C4`** [Abstract and Section 4 (Concluding Remarks)]: Because RMSE confounds average error with error-magnitude variability and n^1/2, it should no longer be reported as a measure of average model performance; dimensioned evaluations and intercomparisons of average model-performance error should instead be based on MAE.
  > such measures no longer be reported in the literature.
- **`C5`** [Section 4 (Concluding Remarks)]: Previous model-performance evaluations and intercomparisons based primarily on RMSE (or related sum-of-squares measures) are questionable and should be reconsidered, as are other commonly used bivariate statistics sharing RMSE's reliance on the sum of squares (e.g. certain correlation and skill measures).
  > primarily on RMSE or related measures, are questionable and should be reconsidered. Other commonly

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [HIGH] RMSE does not generally increase with sqrt(n); a widening upper bound is conflated with the actual value (`tkt_1b82e641fb6e`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper repeatedly presents the square root of the number of errors as a third driver that makes RMSE generally rise and vary across studies with different sample sizes, areas, or time spans. That overstates the proven bound. Repeating the Table 1 Case 5 errors (0, 0, 0, 8) 25 times raises the count from 4 to 100 and raises the upper bound from 4 to 20, but the average error magnitude stays at 2 and RMSE stays at 4. Only the largest possible RMSE for a given average magnitude grows with the count; the actual RMSE does not generally grow. The separate point that RMSE rises with spread when the average magnitude is held fixed, shown correctly in Table 1, is not affected.

**Evidence Anchors:**
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> the square root of the number of errors (n1/2), as well as with the average-error magnitude (MAE).
- **Location:** Section 3 (`text`, file `parsed/paper.md`)
> fixed at MAE, it also is true that RMSE generally
- **Location:** Section 3 (`text`, file `parsed/paper.md`)
> increases with n1/2. It is interesting to note that, when
- **Location:** Section 3 (`text`, file `parsed/paper.md`)
> will vary with the square root of n (or of the area covered or the time domain) as well as with MAE and the
- **Location:** Section 4 (Concluding Remarks) (`text`, file `parsed/paper.md`)
> and, it tends to grow larger than MAE with n1/2, since

**Math / Logic Trace:**

Let a_i = |e_i|. Then MAE = (1/n) sum(a_i) and MSE = (1/n) sum(a_i^2) = Var_pop(a) + MAE^2, so RMSE is exactly determined by MAE and Var_pop(a); n adds no independent term once those two quantities are fixed. The inequality RMSE <= sqrt(n) * MAE is only an upper bound, attained when all magnitude is in one error while the others are zero. A rising upper bound does not imply that the actual RMSE rises. Counterexamples in the standalone script: Table 1 Case 5 repeated 25 times goes from n=4 to n=100 with MAE=2, Var_pop(|e|)=12 and RMSE=4 in both cases, while sqrt(n)*MAE rises from 4 to 20; equal errors [2,2,2,2] and [2] repeated 100 times both give RMSE=2; and [0,8] (n=2) and [0,0,8,8] (n=4) share MAE=4 and Var_pop(|e|)=16 and both give RMSE=5.656854249492381. The correct narrower statement is that the possible range of RMSE for a given MAE widens with n, not that RMSE generally increases with sqrt(n) or automatically varies with sample size, area, or time span across studies.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper repeatedly presents the square root of the number of errors as a third driver that makes RMSE generally rise and vary across studies with different sample sizes, areas, or time spans. That overstates the proven bound. Repeating the Table 1 Case 5 errors (0, 0, 0, 8) 25 times raises the count from 4 to 100 and raises the upper bound from 4 to 20, but the average error magnitude stays at 2 and RMSE stays at 4. Only the largest possible RMSE for a given average magnitude grows with the count; the actual RMSE does not generally grow. The separate point that RMSE rises with spread when the average magnitude is held fixed, shown correctly in Table 1, is not affected.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > the square root of the number of errors (n1/2), as well as with the average-error magnitude (MAE).
  - **Anchor (Section 3, `text`, `parsed/paper.md`):**
    > fixed at MAE, it also is true that RMSE generally
  - **Anchor (Section 3, `text`, `parsed/paper.md`):**
    > increases with n1/2. It is interesting to note that, when
  - **Anchor (Section 3, `text`, `parsed/paper.md`):**
    > will vary with the square root of n (or of the area covered or the time domain) as well as with MAE and the
  - **Anchor (Section 4 (Concluding Remarks), `text`, `parsed/paper.md`):**
    > and, it tends to grow larger than MAE with n1/2, since
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed after checking the full text, Table 1, the sole footnote, and the concluding remarks: no passage qualifies the claim. With a_i=|e_i|, MSE = MAE^2 + Var_pop(a), so RMSE is fixed by MAE and error-magnitude variance; n adds no independent term once those are fixed. The paper itself proves only that the upper bound sqrt(n)*MAE widens while the lower bound MAE is fixed, then infers that RMSE generally increases/tends to grow with sqrt(n) and will vary across different n, areas, or time spans. My independent recomputation hardcoding Table 1 Case 5 errors [0,0,0,8] gives (n,MAE,RMSE,sqrt(n)*MAE) = (4,2.0,4.0,4.0) and, on repeating the same errors 25 times, (100,2.0,4.0,20.0): n and the bound rise sharply while MAE and RMSE are unchanged. Equal errors [2]*100 also give RMSE 2.0. The hedged words generally/tends do not rescue the claim, since replicating or drawing from the same error distribution leaves expected MSE unchanged. Only the possible range widens with n. The reviewer correctly leaves the separate, correct Table 1 point (RMSE rises with error-magnitude variance at fixed MAE) intact, so the ticket is not overstated.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > the square root of the number of errors (n1/2), as well as with the average-error magnitude (MAE).
  - **Anchor (Section 3, `text`, `parsed/paper.md`):**
    > RMSE increasing with n1/2, while the lower limit is
  - **Anchor (Section 3, `text`, `parsed/paper.md`):**
    > fixed at MAE, it also is true that RMSE generally
  - **Anchor (Section 3, `text`, `parsed/paper.md`):**
    > increases with n1/2. It is interesting to note that, when
  - **Anchor (Section 3, `text`, `parsed/paper.md`):**
    > will vary with the square root of n (or of the area covered or the time domain) as well as with MAE and the
  - **Anchor (Section 4 (Concluding Remarks), `text`, `parsed/paper.md`):**
    > and, it tends to grow larger than MAE with n1/2, since
  - **Verification Command (`analysis`):** `python3 -c "import math; base=[0,0,0,8]; f=lambda e:(len(e),sum(abs(x) for x in e)/len(e),math.sqrt(sum(x*x for x in e)/len(e)),math.sqrt(len(e))*sum(abs(x) for x in e)/len(e)); print(f(base)); print(f(base*25)); print(f([2]*100))"` (exit `0` — (4, 2.0, 4.0, 4.0); (100, 2.0, 4.0, 20.0); (100, 2.0, 2.0, 20.0) for (n, MAE, RMSE, sqrt(n)*MAE): raising n from 4 to 100 leaves MAE and RMSE unchanged while only the upper bound rises.)

### [LOW] Extending the RMSE critique to correlation and skill measures is asserted without derivation or example (`tkt_610c0806bfdc`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the concluding remarks the paper also calls unnamed correlation and skill measures questionable because they share a reliance on the sum of squares, but it gives no definition, derivation, or example for them. Sharing squared terms alone does not transfer the RMSE argument: correlation is centered and scaled, and in the script example it stays at 0.9827076298 when the pairs are repeated 50 times (count rising from 4 to 200) or when both variables are multiplied by 10, even though sums of squared values rise from 30 to 1500 or 3000. This does not prove those other measures are always appropriate; it shows that the reason stated in the paper does not establish that they have the same average-versus-spread and sample-size confounding.

**Evidence Anchors:**
- **Location:** Section 4 (Concluding Remarks) (`text`, file `parsed/paper.md`)
> primarily on RMSE or related measures, are questionable and should be reconsidered. Other commonly
- **Location:** Section 4 (Concluding Remarks) (`text`, file `parsed/paper.md`)
> the sum of squares (e.g. certain correlation and skill
- **Location:** Section 4 (Concluding Remarks) (`text`, file `parsed/paper.md`)
> measures) also are questionable model-performance

**Math / Logic Trace:**

The RMSE result proved in the paper is specific to an unnormalized, dimensioned error magnitude: MSE = MAE^2 + Var_pop(|e|). Correlation instead centers each variable and divides by the product of standard deviations, so repeating every pair k times multiplies numerator and denominator by the same factor k, and multiplying both variables by a positive constant c multiplies numerator and denominator by c^2; both cancel. The script demonstrates this with observed [1,2,3,4] and predicted [1,2,3,5]: correlation is 0.9827076298 at n=4, at n=200 after 50-fold repetition, and after 10-fold rescaling, while the sum of squared observed values changes from 30.0 to 1500.0 or 3000.0. Skill measures are not defined in the paper and are typically normalized relative to a baseline, so the RMSE identity cannot be transferred to them merely because squared terms appear. The closing extension is therefore unsupported as written, although this trace does not by itself validate any particular correlation or skill measure for model evaluation.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the concluding remarks the paper also calls unnamed correlation and skill measures questionable because they share a reliance on the sum of squares, but it gives no definition, derivation, or example for them. Sharing squared terms alone does not transfer the RMSE argument: correlation is centered and scaled, and in the script example it stays at 0.9827076298 when the pairs are repeated 50 times (count rising from 4 to 200) or when both variables are multiplied by 10, even though sums of squared values rise from 30 to 1500 or 3000. This does not prove those other measures are always appropriate; it shows that the reason stated in the paper does not establish that they have the same average-versus-spread and sample-size confounding.
  - **Anchor (Section 4 (Concluding Remarks), `text`, `parsed/paper.md`):**
    > primarily on RMSE or related measures, are questionable and should be reconsidered. Other commonly
  - **Anchor (Section 4 (Concluding Remarks), `text`, `parsed/paper.md`):**
    > the sum of squares (e.g. certain correlation and skill
  - **Anchor (Section 4 (Concluding Remarks), `text`, `parsed/paper.md`):**
    > measures) also are questionable model-performance
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed after a full-text search: the concluding sentence is the only mention of correlation or skill measures in the paper. There is no definition, derivation, worked example, footnote, appendix, or table supporting the extension, and no qualifying discussion elsewhere. Sharing squared terms alone does not transfer the RMSE identity to these statistics: Pearson correlation centers and scales each variable, so it is unchanged by repeating every pair or by rescaling. My independent recomputation with observed [1,2,3,4] and predicted [1,2,3,5] gives correlation 0.9827076298 at n=4, at n=200 after 50-fold repetition, and after multiplying both variables by 10, while the sum of squared observed values rises from 30.0 to 1500.0 or 3000.0. The word certain does not supply the missing argument. The reviewer is carefully scoped: this shows only that the stated reason does not establish the same confounding for correlation/skill measures, not that any such measure is always appropriate. Minor tier is appropriate for this unsupported closing extension.
  - **Anchor (Section 4 (Concluding Remarks), `text`, `parsed/paper.md`):**
    > primarily on RMSE or related measures, are questionable and should be reconsidered. Other commonly
  - **Anchor (Section 4 (Concluding Remarks), `text`, `parsed/paper.md`):**
    > the sum of squares (e.g. certain correlation and skill
  - **Anchor (Section 4 (Concluding Remarks), `text`, `parsed/paper.md`):**
    > measures) also are questionable model-performance
  - **Verification Command (`analysis`):** `python3 -c "import math; c=lambda x,y: sum((a-sum(x)/len(x))*(b-sum(y)/len(y)) for a,b in zip(x,y))/math.sqrt(sum((a-sum(x)/len(x))**2 for a in x)*sum((b-sum(y)/len(y))**2 for b in y)); o=[1.,2.,3.,4.]; p=[1.,2.,3.,5.]; print(round(c(o,p),10)); print(round(c(o*50,p*50),10)); print(round(c([10*v for v in o],[10*v for v in p]),10)); print(sum(v*v for v in o), sum(v*v for v in o*50), sum((10*v)**2 for v in o))"` (exit `0` — 0.9827076298; 0.9827076298; 0.9827076298; 30.0 1500.0 3000.0: correlation is unchanged by 50-fold repetition (n=4 to 200) or 10-fold rescaling even though sums of squared observed values rise from 30.0 to 1500.0 or 3000.0.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
