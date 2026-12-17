# Audit Report: Revisiting Event-Study Designs: Robust and Efficient Estimation

## Executive Summary

- **Paper ID:** `10_1093_restud_rdae007_a5661e229f`
- **Status:** `completed`
- **Authors:** Борусяк Кирилл Константинович, Xavier Jaravel, Jann Spiess
- **Year:** 2024
- **Venue:** The Review of Economic Studies
- **Discipline:** Physical Sciences
- **DOI:** `10.1093/restud/rdae007`
- **arXiv ID:** `2108.12419v5`
- **Paper Type:** `theoretical_formal`
- **Identification Strategy:** Staggered difference-in-differences / event-study designs under parallel trends and no anticipation (Assumptions 1' and 2; generalized Assumption 1') with unrestricted treatment-effect heterogeneity in the benchmark; the efficient estimator imputes untreated potential outcomes from untreated observations only. In the Section 5 application, identification uses quasi-random 2008 U.S. tax-rebate timing by Social Security number disbursement schedule, with household and week fixed effects (interacted with disbursement method in the preferred specification) and clustered standard errors.
- **Generated At:** 2026-12-17 22:32:54 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 5 total (5 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 3 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 3 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 3.3, Proposition 3 and Table 1] (Tables: Table 1): In a two-cohort staggered-adoption example satisfying parallel trends and no anticipation, the static two-way fixed-effects estimand is tau_A2 + (1/2)tau_B3 - (1/2)tau_A3, so the early-treated unit's long-run effect receives a negative weight of -1/2 ('forbidden comparison' bias).
  > weight (−1/2). Thus, larger long-run effects make the coefficient smaller.
- **`C2`** [Section 3.2, Proposition 1; Section 3.4, Proposition 5] (Tables: Table 1): Without a never-treated group, the fully dynamic event-study specification is not point-identified (only up to a linear trend in horizons), and dynamic effects at horizons at or beyond the gap between earliest and latest event dates (H-bar = max E_i - min E_i) are not identified under parallel trends and no anticipation with unrestricted heterogeneity; conventional long-run estimates in that range are driven by extrapolation/homogeneity restrictions.
  > point-identified in the fully dynamic specification. In particular, for any κ ∈R, the path
- **`C3`** [Section 4.1, Theorems 1-2 (also Section 4.2-4.4 for consistency/asymptotic normality, conservative clustered standard errors, and OLS pre-trend test on untreated observations)]: Under Assumptions 1', 2 and 3', the OLS-based estimator of Theorem 1 is unbiased for any pre-specified weighted sum of treatment effects and is the (unique) efficient linear unbiased estimator under spherical errors (Assumption 4); with unrestricted heterogeneity (null Assumption 3') it has the imputation representation of Theorem 2: fit unit/effect parameters on untreated observations only, impute Y(0) for treated observations, and average the implied effects with the target weights.
  > robust estimator can be implemented using a transparent “imputation” procedure. First, the unit
- **`C4`** [Section 5.2.1 and 5.2.3, Table 2 (NielsenIQ panel: 21,760 households / 1,131,520 obs. without disbursement-method FEs; 21,690 / 1,127,880 with; imputation columns 5-6 use 631,040 / 536,553 obs.)] (Tables: Table 2): In the Broda and Parker (2014b) tax-rebate application, the monthly-binned OLS specification is upward biased relative to robust estimators because it places a very large weight on the first weeks after receipt and negative weights on later weeks within each month; the preferred imputation estimate (with disbursement-method fixed effects) is $30.54 (SE 9.08) in the contemporaneous month and $41.97 (SE 46.56) as a three-month total, versus $47.57 (SE 9.15) and $94.35 (SE 33.54) for the binned specification with the same fixed effects.
  > NielsenIQ products is $30.5, corresponding to the imputation estimator with disbursement
- **`C5`** [Section 5.2.3, Table 3; Abstract and Conclusion (Section 6)] (Tables: Table 3, Table 2): Rescaling the preferred imputation estimate as in Broda and Parker (2014b) / Laibson et al. (2022) roughly halves the macroeconomic magnitudes relative to the replicated Broda-Parker estimates: first-quarter total MPX 24.8-36.6% vs 50.8-74.8%, non-durable MPX 6.9-10.2% vs 14.1-20.8%, and notional MPC 7.8-11.4% vs 15.9-23.4%; the spending response is concentrated in the first month (no evidence beyond 2-4 weeks in the robust imputation estimates).
  > our preferred estimates are half as large, between 25 and 37%.40

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [MEDIUM] Proposition 6 Step 1 requires individually unbiased imputations that need not exist (`tkt_8f24268e81b2`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 4.1 states that any linear estimator unbiased for a weighted sum of effects can be obtained by first estimating, for every treated observation, its untreated outcome with an unbiased estimator that uses untreated observations only, and then averaging. That step is impossible for the paper's own identified difference estimand in footnote 20, tau_A4 - tau_B4: the difference of the two effects is identified, but neither individual untreated outcome at t=4 can be estimated unbiasedly from untreated data, because the period-4 effect never appears in any untreated observation. Proposition 6 as stated therefore needs either an extra condition that each weighted effect is individually identified, or a weakening of Step 1 to require only that the weighted sum of imputations be unbiased. The main efficient estimator for identified weighted sums in Theorems 1-2 is unaffected, because arbitrary normalizations cancel in the aggregate, but the generality claimed for Proposition 6 does not hold as written.

**Evidence Anchors:**
- **Location:** Section 4.1, Proposition 6 statement (`text`)
> Proposition 6 (Imputation representation for all unbiased estimators).
- **Location:** Section 4.1, Proposition 6 statement (`text`)
> that is, a null Assumption 3) can be obtained via imputation:
- **Location:** Section 4.1, Proposition 6, Step 1 (`text`)
> by some unbiased linear estimator
- **Location:** Section 4.1, Proposition 6, Step 1 (`text`)
> using data from the untreated observations only.
- **Location:** Section 3.4, footnote 20 on Proposition 5 (`footnote`)
> τA4 −τB4 would be identified (by (YA4 −YB4) −(YA1 −YB1)), even though neither τA4 nor τB4 is identified.

**Math / Logic Trace:**

Counterexample from the paper's footnote 20: extend Table 1 to t=4 (A treated at t=2, B at t=3), and take the estimand tau_w = tau_A4 - tau_B4 (weights 1 and -1, allowed for difference estimands in Section 2). The linear estimator (YA4-YB4) - (YA1-YB1) is unbiased for this difference under Assumptions 1' and 2 with arbitrary heterogeneity, since its expectation is (alpha_A+beta_4+tau_A4) - (alpha_B+beta_4+tau_B4) - (alpha_A+beta_1) + (alpha_B+beta_1) = tau_A4 - tau_B4. Untreated observations are only A1, B1, B2, with expectations alpha_A+beta_1, alpha_B+beta_1, alpha_B+beta_2 in parameters [alpha_A, alpha_B, beta_1, beta_2, beta_3, beta_4]. A linear estimator from these three observations can unbiasedly estimate E[Y_A4(0)]=alpha_A+beta_4 only if coefficients c satisfy c @ U = (1,0,0,0,0,1), where U is the 3x6 untreated expectation matrix; beta_4 never appears in U, so the smallest possible mismatch is 1.0 and no such estimator exists (same for E[Y_B4(0)]). By contrast alpha_A-alpha_B is in the row space of U with mismatch 0.0, which is why the aggregate difference is identified. Hence Proposition 6 Step 1, which requires an individually unbiased imputation for every treated observation, cannot be carried out for this unbiased linear estimator of an identified estimand, contradicting the proposition as stated; only a jointly/weighted-unbiased version of the step holds.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 4.1 states that any linear estimator unbiased for a weighted sum of effects can be obtained by first estimating, for every treated observation, its untreated outcome with an unbiased estimator that uses untreated observations only, and then averaging. That step is impossible for the paper's own identified difference estimand in footnote 20, tau_A4 - tau_B4: the difference of the two effects is identified, but neither individual untreated outcome at t=4 can be estimated unbiasedly from untreated data, because the period-4 effect never appears in any untreated observation. Proposition 6 as stated therefore needs either an extra condition that each weighted effect is individually identified, or a weakening of Step 1 to require only that the weighted sum of imputations be unbiased. The main efficient estimator for identified weighted sums in Theorems 1-2 is unaffected, because arbitrary normalizations cancel in the aggregate, but the generality claimed for Proposition 6 does not hold as written.
  - **Anchor (Section 4.1, Proposition 6 statement, `text`):**
    > Proposition 6 (Imputation representation for all unbiased estimators).
  - **Anchor (Section 4.1, Proposition 6 statement, `text`):**
    > that is, a null Assumption 3) can be obtained via imputation:
  - **Anchor (Section 4.1, Proposition 6, Step 1, `text`):**
    > by some unbiased linear estimator
  - **Anchor (Section 4.1, Proposition 6, Step 1, `text`):**
    > using data from the untreated observations only.
  - **Anchor (Section 3.4, footnote 20 on Proposition 5, `footnote`):**
    > τA4 −τB4 would be identified (by (YA4 −YB4) −(YA1 −YB1)), even though neither τA4 nor τB4 is identified.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified by linear algebra using the paper's own footnote 20 example. The difference tau_A4 - tau_B4 (weights 1 and -1, an allowed difference estimand) is identified and unbiasedly estimated by (YA4-YB4) - (YA1-YB1), because the period-4 effect cancels in the difference. But the untreated observations are only A1, B1 and B2, whose expectations involve alpha_A, alpha_B, beta_1 and beta_2 only; beta_4 appears in none of them. Hence no linear estimator from untreated data can be unbiased for E[Y_A4(0)] = alpha_A + beta_4 or for E[Y_B4(0)] = alpha_B + beta_4 (smallest possible coefficient mismatch 1.0 in both cases), while alpha_A - alpha_B, the combination the aggregate difference needs, is estimable with mismatch 0. Proposition 6 Step 1 requires an individually unbiased imputation for every treated observation, so it cannot be carried out for this identified estimand as written; only a weaker requirement that the weighted sum of imputations be unbiased would hold. The Section 4 assumption that the target weighted sum is identified is satisfied by this example, and I found no footnote, limitation, discussion or conclusion text restricting Proposition 6 to individually identified effects. The main aggregate efficient estimator in Theorems 1-2 survives because arbitrary normalizations cancel in the weighted sum, so the flaw is in the generality of Proposition 6 Step 1 as stated, as ticketed.
  - **Anchor (Section 4.1, Proposition 6 statement, `text`):**
    > Proposition 6 (Imputation representation for all unbiased estimators).
  - **Anchor (Section 4.1, Proposition 6 statement, `text`):**
    > that is, a null Assumption 3) can be obtained via imputation:
  - **Anchor (Section 4.1, Proposition 6, Step 1, `text`):**
    > For every treated observation, estimate expected untreated potential outcomes
  - **Anchor (Section 4.1, Proposition 6, Step 1, `text`):**
    > by some unbiased linear estimator
  - **Anchor (Section 4.1, Proposition 6, Step 1, `text`):**
    > using data from the untreated observations only.
  - **Anchor (Section 3.4, footnote 20 on Proposition 5, `footnote`):**
    > τA4 −τB4 would be identified (by (YA4 −YB4) −(YA1 −YB1)), even though neither τA4 nor τB4 is identified.

### [LOW] Introduction misstates the non-durable MPX range from Table 3 (`tkt_3bcc22c98a25`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The introduction says the rescaled spending response is 8-11% for non-durables, but Table 3 in Section 5.2.3 reports 6.9-10.2% for the non-durable MPX under the preferred imputation estimator and 7.8-11.4% for the notional MPC. The 8-11% figure is the rounded notional MPC range, not the non-durable range (which rounds to 7-10%). The Table 3 values and the main conclusion that the preferred estimates are about half the Broda-Parker replication are unaffected, but a reader citing the introduction would overstate the non-durable range by 1.1 percentage points at the low end and 0.8 points at the high end.

**Evidence Anchors:**
- **Location:** Introduction, summary of the Section 5 application findings (`text`)
> 8–11% for non-durables
- **Location:** Table 3, Non-durable MPX row (`table`)
> | Non-durable MPX | 14.1–20.8% | 6.9–10.2% |
- **Location:** Table 3, Notional MPC row (`table`)
> | Notional MPC | 15.9–23.4% | 7.8–11.4% |

**Math / Logic Trace:**

Table 3 preferred (imputation) column: non-durable MPX = 6.9-10.2%, which rounds to 7-10%; notional MPC = 7.8-11.4%, which rounds to 8-11%. The introduction attributes 8-11% to non-durables. Step 1: rounded non-durable range is 7-10%, not 8-11%. Step 2: rounded notional range is exactly 8-11%, matching the introduction's numbers. Step 3: differences are 8.0-6.9=1.1 percentage points (low end) and 11.0-10.2=0.8 points (high end). Therefore the introduction appears to have attached the rounded notional MPC range to the non-durable MPX label. Table 3 itself is internally consistent (see checks), so this is a localized prose error with no effect on the Section 5 estimates.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The introduction says the rescaled spending response is 8-11% for non-durables, but Table 3 in Section 5.2.3 reports 6.9-10.2% for the non-durable MPX under the preferred imputation estimator and 7.8-11.4% for the notional MPC. The 8-11% figure is the rounded notional MPC range, not the non-durable range (which rounds to 7-10%). The Table 3 values and the main conclusion that the preferred estimates are about half the Broda-Parker replication are unaffected, but a reader citing the introduction would overstate the non-durable range by 1.1 percentage points at the low end and 0.8 points at the high end.
  - **Anchor (Introduction, summary of the Section 5 application findings, `text`):**
    > 8–11% for non-durables
  - **Anchor (Table 3, Non-durable MPX row, `table`):**
    > | Non-durable MPX | 14.1–20.8% | 6.9–10.2% |
  - **Anchor (Table 3, Notional MPC row, `table`):**
    > | Notional MPC | 15.9–23.4% | 7.8–11.4% |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in the paper text and tables. The introduction states '8–11% for non-durables', but Table 3 (imputation column) reports non-durable MPX of 6.9–10.2% and notional MPC of 7.8–11.4%. Rounded to the nearest percent, the non-durable range is 7–10% (6.9 rounds to 7, 10.2 rounds to 10), while the notional MPC range is exactly 8–11% (7.8 rounds to 8, 11.4 rounds to 11). This matches the conclusion, which correctly attributes 8–11% to the notional MPC. No footnote, appendix, or surrounding Section 5.2.3 discussion defends the introduction's attribution; Section 5.2.3 and footnotes 40–42 consistently distinguish the non-durable MPX (third row of Table 3, total MPX divided by 3.6) from the notional MPC (fourth row, total MPX divided by 3.2). Table 3 itself is internally consistent (24.8/3.6=6.9 and 36.6/3.6=10.2; 24.8/3.2=7.8 and 36.6/3.2=11.4 after rounding), so this is a localized prose misattribution in the introduction that overstates the non-durable low end by 1.1 percentage points (8.0-6.9) and the high end by 0.8 points (11.0-10.2), with no effect on the Section 5 estimates. Minor impact only.
  - **Anchor (Introduction, summary of the Section 5 application findings, `text`):**
    > 8–11% for non-durables
  - **Anchor (Table 3, Non-durable MPX row, `table`):**
    > | Non-durable MPX | 14.1–20.8% | 6.9–10.2% |
  - **Anchor (Table 3, Notional MPC row, `table`):**
    > | Notional MPC | 15.9–23.4% | 7.8–11.4% |
  - **Anchor (Conclusion (Section 6), summary of empirical application, `text`):**
    > the notional MPC is between 8 and 11% in the first quarter
  - **Verification Command (`analysis`):** `/home/epsilon/Desktop/auto-peer-review/.venv/bin/python -c "print(round(6.9), round(10.2), round(7.8), round(11.4))"` (exit `0` — Prints '7 10 8 11': Table 3 non-durable MPX 6.9-10.2% rounds to 7-10%, while notional MPC 7.8-11.4% rounds to 8-11%, matching the introduction's misattributed range.)

### [LOW] Sign error in the printed static-estimator formula in Section 3.3 (`tkt_cb7f06ef417b`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Proposition 3 itself is correct: in the two-unit example in Table 1, the standard static estimator puts weight 1 on the early unit's first effect, weight 1/2 on the late unit's effect, and weight -1/2 on the early unit's long-run effect. But the sentence that follows writes the estimator as a combination of the period-by-period outcome differences with the opposite overall sign. Evaluated on the expected outcomes in Table 1, the printed expression gives the negative of the static regression coefficient; for example, when every treated effect equals 10, the printed expression returns -10 instead of 10. This is a localized sign error in the illustrative formula and does not change Proposition 3's conclusion or any later result.

**Evidence Anchors:**
- **Location:** Section 3.3, discussion following Proposition 3 (`text`)
> weight (−1/2). Thus, larger long-run effects make the coefficient smaller.
- **Location:** Section 3.3, paragraph following Proposition 3 giving the static estimator formula (`text`)
> = (YB2 −YA2) −1
- **Location:** Section 3.3, paragraph following Proposition 3 giving the static estimator formula (`text`)
> 2(YB1 −YA1) −1
- **Location:** Section 3.3, paragraph following Proposition 3 giving the static estimator formula (`text`)
> 2(YB3 −YA3).18

**Math / Logic Trace:**

Step 1: Table 1 (unit A treated at t=2, unit B at t=3, beta_1=0) gives expected outcomes alpha_A, alpha_A+beta_2+tau_A2, alpha_A+beta_3+tau_A3 for A and alpha_B, alpha_B+beta_2, alpha_B+beta_3+tau_B3 for B. Step 2: Direct OLS of Y on unit effects, period effects and the treatment indicator for these expected outcomes returns tau_A2 + (1/2)tau_B3 - (1/2)tau_A3, exactly Proposition 3; e.g. with alpha_A=2, alpha_B=5, beta=(0,3,7), tau_A2=4, tau_A3=9, tau_B3=6 both OLS and Proposition 3 give 2.5. Step 3: The formula printed in the following paragraph, (YB2-YA2) - (1/2)(YB1-YA1) - (1/2)(YB3-YA3), expands to -(tau_A2 + (1/2)tau_B3 - (1/2)tau_A3) plus the same unit and period terms, i.e. it is the negative of the OLS estimator in this design; in the numeric example it gives -2.5, and in the homogeneous case tau=10 for all treated observations it gives -10 instead of 10. Therefore the printed expression has an overall sign error, while Proposition 3's estimand and negative weight are correct.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Proposition 3 itself is correct: in the two-unit example in Table 1, the standard static estimator puts weight 1 on the early unit's first effect, weight 1/2 on the late unit's effect, and weight -1/2 on the early unit's long-run effect. But the sentence that follows writes the estimator as a combination of the period-by-period outcome differences with the opposite overall sign. Evaluated on the expected outcomes in Table 1, the printed expression gives the negative of the static regression coefficient; for example, when every treated effect equals 10, the printed expression returns -10 instead of 10. This is a localized sign error in the illustrative formula and does not change Proposition 3's conclusion or any later result.
  - **Anchor (Section 3.3, discussion following Proposition 3, `text`):**
    > weight (−1/2). Thus, larger long-run effects make the coefficient smaller.
  - **Anchor (Section 3.3, paragraph following Proposition 3 giving the static estimator formula, `text`):**
    > = (YB2 −YA2) −1
  - **Anchor (Section 3.3, paragraph following Proposition 3 giving the static estimator formula, `text`):**
    > 2(YB1 −YA1) −1
  - **Anchor (Section 3.3, paragraph following Proposition 3 giving the static estimator formula, `text`):**
    > 2(YB3 −YA3).18
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. Proposition 3 itself is correct: a direct regression on the Table 1 expected outcomes returns tau_A2 + (1/2)tau_B3 - (1/2)tau_A3, e.g. 2.5 for alpha_A=2, alpha_B=5, beta=(0,3,7), tau_A2=4, tau_A3=9, tau_B3=6. The formula printed immediately afterwards, (YB2-YA2) - (1/2)(YB1-YA1) - (1/2)(YB3-YA3), returns -2.5 on the same numbers and -10 instead of 10 when every treated effect equals 10, i.e. exactly the negative of the static coefficient. I checked the surrounding discussion, footnote 18, the introduction limitations, and the conclusion: none corrects or redefines the printed expression, and footnote 18 only discusses negative weights in general. This is therefore a localized sign error in the illustrative formula (minor tier, as ticketed) that does not overturn Proposition 3 or any later result.
  - **Anchor (Section 3.3, discussion following Proposition 3, `text`):**
    > weight (−1/2). Thus, larger long-run effects make the coefficient smaller.
  - **Anchor (Section 3.3, paragraph following Proposition 3 giving the static estimator formula, `text`):**
    > = (YB2 −YA2) −1
  - **Anchor (Section 3.3, paragraph following Proposition 3 giving the static estimator formula, `text`):**
    > 2(YB1 −YA1) −1
  - **Anchor (Section 3.3, paragraph following Proposition 3 giving the static estimator formula, `text`):**
    > 2(YB3 −YA3).18


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
