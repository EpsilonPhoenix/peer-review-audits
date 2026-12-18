# Audit Report: Two-way fixed effects, the two-way mundlak regression, and difference-in-differences estimators

## Executive Summary

- **Paper ID:** `10_1007_s00181_025_02807_z_679784ac30`
- **Status:** `completed`
- **Authors:** Jeffrey M. Wooldridge
- **Year:** 2025
- **Venue:** Empirical Economics
- **Discipline:** Physical Sciences
- **DOI:** `10.1007/s00181-025-02807-z`
- **Paper Type:** `theoretical_formal`
- **Identification Strategy:** Formal algebraic equivalence results applied to staggered difference-in-differences under conditional no anticipation, conditional parallel trends, no bad controls, and linear conditional-mean assumptions (Section 4, Assumptions NA/CNA, NBC, CPT, LIN); the Section 9 illustration is an observational staggered-adoption DiD on a county panel, with cohort-specific linear trends used to relax parallel trends.
- **Generated At:** 2026-12-17 23:22:04 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 5 total (5 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 2 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 2 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Section 3, Theorem 3.1 and Corollary 3.2, equations (3.1)-(3.3); Appendix A proof]: The two-way Mundlak pooled OLS regression (3.2), which adds unit-specific time averages and period-specific cross-sectional averages, reproduces the TWFE coefficients when the double-demeaned cross-product matrix in (3.3) is nonsingular; dropping time-constant or time-only controls does not change the coefficients on the two-way-varying regressors.
  > Theorem 3.1 Let ˆβT W M be the K × 1 vector of coefficients on xit from the two-way Mundlak regression in (3.2), and let ˆβT W FE be the TWFE estimator from the
- **`C2`** [Section 5.1, Proposition 5.2, equation (5.4); Sections 5.2-5.5, equations (5.6)-(5.16)]: For staggered interventions with a balanced panel and time-constant covariates, cohort imputation, pooled OLS on cohort dummies, extended TWFE, random effects, and Borusyak-Jaravel-Spiess TWFE imputation are numerically identical estimators of the cohort-by-period ATTs tau_gt (Proposition 5.2, equation 5.16).
  > ˆτgt = ̃τgt, g = q, . . . , T ; t = g, . . . , T .
- **`C3`** [Section 4, Assumptions NA/CNA, NBC, CPT, LIN, equations (4.10)-(4.20), Procedure 4.1]: Under conditional no anticipation, no bad controls, conditional parallel trends, linear conditional means in the never-treated state, and random sampling across units, the cohort-by-period ATTs tau_gt are identified and the Procedure 4.1 cohort-imputation estimator is consistent (and conditionally unbiased) as N grows with fixed T.
  > Under Assumptions CNA, NBC, CPT, LIN, and random sampling across i (which
- **`C4`** [Section 6, equations (6.1)-(6.7); Section 6.1 on pre-trend testing]: The leads-and-lags (event-study) version of the flexible regression (6.4) is equivalent across pooled OLS on cohort dummies, random effects, and extended TWFE (the Sun-Abraham estimator), and its coefficients are identical to the Callaway-Sant'Anna (2021) regression-adjustment long-difference estimators using never-treated units as controls.
  > can also be viewed as a fully flexible extension of the Sun and Abraham (2021) TWFE
- **`C5`** [Section 9, Table 1 and Figures 1-2; equations (7.1)-(7.7) for aggregation] (Tables: Table 1): In the Walmart siting application, pre-treatment trends violate parallel trends, and allowing cohort-specific linear heterogeneous trends sharply reduces the estimated effects on log county retail employment: the exposure-weighted average ATT falls from 0.0935 (lags only) and 0.0728 (leads and lags) to 0.0260 (heterogeneous trends), about 2.6 percent.
  > effect across all horizons is about 2.6% (t statistic ≈2.71).

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [LOW] Long-difference main covariate coefficient is mislabeled as the moderating effect (`tkt_d3a2873ed4e2`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Section 6, after presenting the long-difference regression (6.5), the paper states that the coefficients on the centered covariates in that regression are the same as the moderating effects in the long leads-and-lags regression (6.4). That is not correct for the main covariate coefficients as written. In (6.5) the main covariate coefficient is the never-treated group's trend slope between the reference period and period s, whereas the moderating effect in (6.4) equals the coefficient on the treated-group interaction with the centered covariates in (6.5). The equivalence of the treatment-effect and pre-trend coefficients themselves is correct, so this is a localized mislabeling of one secondary coefficient mapping rather than a failure of the main event-study equivalence.

**Evidence Anchors:**
- **Location:** Section 6, discussion of equation (6.5) (`text`, file `parsed/paper.md`)
> the coefficients on ̇xig in (6.5) are the same as the moderating effects on dgi · f st · ̇xig
- **Location:** Section 6, equation (6.5) (`text`, file `parsed/paper.md`)
> yis −yi,g−1 on 1, dgi, ̇xig, dgi · ̇xig using dgi = 1 or d∞i = 1.

**Math / Logic Trace:**

For fixed cohort g and period s, write the (6.4) never-treated trend slope from reference period g-1 to s as pi_s - pi_{g-1} (with pi_1 = 0 normalization when g-1 = 1) and the moderating effect as delta_gs. In the long difference y_is - y_i,g-1, never-treated units have covariate slope pi_s - pi_{g-1}, while cohort-g units have slope (pi_s - pi_{g-1}) + delta_gs because their outcome additionally contains delta_gs * (x_i - xbar_g). Regression (6.5) regresses on 1, dg, xdot_ig, dg*xdot_ig, which is a reparameterization of separate intercepts and slopes by group. Hence the main xdot_ig coefficient equals pi_s - pi_{g-1}, while the dg*xdot_ig interaction coefficient equals the treated-minus-control slope difference delta_gs. The main coefficient therefore equals the moderating effect only in the special case pi_s = pi_{g-1}. The verification script builds data exactly in the (6.4) span with pi_t = 0.3*t and delta_4,5 = 0.8: the (6.4) moderating effect and the (6.5) interaction both equal 0.8000, while the (6.5) main covariate coefficient equals 0.6000 (= pi_5 - pi_3), a difference of -0.2000.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Section 6, after presenting the long-difference regression (6.5), the paper states that the coefficients on the centered covariates in that regression are the same as the moderating effects in the long leads-and-lags regression (6.4). That is not correct for the main covariate coefficients as written. In (6.5) the main covariate coefficient is the never-treated group's trend slope between the reference period and period s, whereas the moderating effect in (6.4) equals the coefficient on the treated-group interaction with the centered covariates in (6.5). The equivalence of the treatment-effect and pre-trend coefficients themselves is correct, so this is a localized mislabeling of one secondary coefficient mapping rather than a failure of the main event-study equivalence.
  - **Anchor (Section 6, discussion of equation (6.5), `text`, `parsed/paper.md`):**
    > the coefficients on ̇xig in (6.5) are the same as the moderating effects on dgi · f st · ̇xig
  - **Anchor (Section 6, equation (6.5), `text`, `parsed/paper.md`):**
    > yis −yi,g−1 on 1, dgi, ̇xig, dgi · ̇xig using dgi = 1 or d∞i = 1.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** I independently verified this in the full Section 6 context and found no valid defence in the surrounding text, Section 6.1, or Appendix A. For fixed cohort g and period s, regression (6.5) on 1, dg, xdot_ig, dg*xdot_ig is saturated by group: the main xdot_ig coefficient is the never-treated slope change pi_s - pi_{g-1} between the reference period and s, while the dg*xdot_ig interaction coefficient is the treated-minus-control slope difference, i.e. the (6.4) moderating effect delta_gs. The paper itself defines delta_gs as the coefficient on dgi*f_st*xdot_ig in (6.4), and Section 6.1 correctly links including dgi*f_st*xdot_ig in (6.4) to including dgi*xdot_ig in (6.5), which confirms the interaction (not the main effect) is the moderator mapping. Re-running the deterministic exact-model script independently gives (6.4) moderating effect 0.8000, (6.5) main xdot coefficient 0.6000 (= pi_5-pi_3 with pi_t=0.3t), and (6.5) interaction 0.8000. The main coefficient would equal the moderating effect only in the special case pi_s=pi_{g-1}. This is a minor localized mislabelling: the tau/theta equivalence between (6.4) and (6.5) is unaffected.
  - **Anchor (Section 6, discussion of equation (6.5), `text`, `parsed/paper.md`):**
    > the coefficients on ̇xig in (6.5) are the same as the moderating effects on dgi · f st · ̇xig
  - **Anchor (Section 6, equation (6.5), `text`, `parsed/paper.md`):**
    > yis −yi,g−1 on 1, dgi, ̇xig, dgi · ̇xig using dgi = 1 or d∞i = 1.
  - **Anchor (Section 6, paragraph following equation (6.5), `text`, `parsed/paper.md`):**
    > Interestingly, the estimates ̆τgs and ̆δgs—the coefficients on dgi · f st · ̇xig for s = g,
  - **Anchor (Section 6.1, discussion of including dgi*f_st*xdot_ig terms, `text`, `parsed/paper.md`):**
    > dgi · ̇xig in (6.5).

### [LOW] Worked one-year exposure weight uses the wrong cohort weight for the last cohort (`tkt_51e9835d564f`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 7 defines exposure-time weights that are positive and sum to one, with the e=1 weight for cohort g given by N_g divided by the total number of units in cohorts q through T-1. In the worked example for the one-year exposure effect, however, the final term is printed with the e=0 weight for cohort T-1, whose denominator includes cohort T. The correct subscript is the e=1 weight. The general formulas (7.5)-(7.6) stated just above are correct, so the aggregation method itself is sound; only the literal worked example is misprinted.

**Evidence Anchors:**
- **Location:** Section 7, worked exposure-time weights after equation (7.6) (`text`, file `parsed/paper.md`)
> ˆτω,1 = ˆωq1 · ˆτq,q+1 + ˆωq+1,1 · ˆτq+1,q+2 + · · · + ˆωT −1,0 · ˆτT −1,T
- **Location:** Section 7, definition of the e=1 weights (`text`, file `parsed/paper.md`)
> ˆωg1 = Ng/
- **Location:** Section 7, definition of the e=1 weights (`text`, file `parsed/paper.md`)
> Nq + · · · + NT −1
- **Location:** Section 7, text following equation (7.6) (`text`, file `parsed/paper.md`)
> these are positive and sum to one for each exposure time. The first two weighted

**Math / Logic Trace:**

Let S_{T-1} = N_q + ... + N_{T-1} and S_T = S_{T-1} + N_T. The paper's e=1 definition gives omega_{T-1,1} = N_{T-1}/S_{T-1}, whereas the e=0 weight used in the printed example is omega_{T-1,0} = N_{T-1}/S_T. The shortfall is omega_{T-1,1} - omega_{T-1,0} = N_{T-1}*N_T/(S_{T-1}*S_T) > 0 whenever both cohorts are nonempty, so the printed example weights sum to 1 - N_{T-1}*N_T/(S_{T-1}*S_T) < 1, contradicting the stated sum-to-one property. With four cohorts of 10 units each the correct e=1 weights are 1/3, 1/3, 1/3 (sum 1.0000), while using the printed e=0 weight 0.2500 for the last cohort gives a sum of 0.9167, as shown by the verification script.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 7 defines exposure-time weights that are positive and sum to one, with the e=1 weight for cohort g given by N_g divided by the total number of units in cohorts q through T-1. In the worked example for the one-year exposure effect, however, the final term is printed with the e=0 weight for cohort T-1, whose denominator includes cohort T. The correct subscript is the e=1 weight. The general formulas (7.5)-(7.6) stated just above are correct, so the aggregation method itself is sound; only the literal worked example is misprinted.
  - **Anchor (Section 7, worked exposure-time weights after equation (7.6), `text`, `parsed/paper.md`):**
    > ˆτω,1 = ˆωq1 · ˆτq,q+1 + ˆωq+1,1 · ˆτq+1,q+2 + · · · + ˆωT −1,0 · ˆτT −1,T
  - **Anchor (Section 7, definition of the e=1 weights, `text`, `parsed/paper.md`):**
    > ˆωg1 = Ng/
  - **Anchor (Section 7, definition of the e=1 weights, `text`, `parsed/paper.md`):**
    > Nq + · · · + NT −1
  - **Anchor (Section 7, text following equation (7.6), `text`, `parsed/paper.md`):**
    > these are positive and sum to one for each exposure time. The first two weighted
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** I independently verified this against the Section 7 weight definitions and found no defence elsewhere in the text or appendix. The e=0 weights have denominator Nq+...+NT, whereas the e=1 weights omega_g1 have denominator Nq+...+N_{T-1}. The worked one-year exposure example nevertheless prints the last term with omega_{T-1,0} instead of omega_{T-1,1}. With cohort sizes Nq=N_{q+1}=N_{T-1}=NT=10, the correct e=1 weights are 1/3, 1/3, 1/3 (sum 1.0000), but substituting the printed e=0 weight 0.2500 for the last cohort gives a sum of 0.9167, contradicting the stated sum-to-one property; the shortfall is N_{T-1}*NT/((Nq+...+N_{T-1})*(Nq+...+NT)) > 0 whenever both cohorts are nonempty. The general formulas (7.5)-(7.6) are correct, so this is a minor misprint confined to the literal worked example and does not undermine the aggregation method.
  - **Anchor (Section 7, worked exposure-time weights after equation (7.6), `text`, `parsed/paper.md`):**
    > ˆτω,1 = ˆωq1 · ˆτq,q+1 + ˆωq+1,1 · ˆτq+1,q+2 + · · · + ˆωT −1,0 · ˆτT −1,T
  - **Anchor (Section 7, definition of the e=0 weights, `text`, `parsed/paper.md`):**
    > ˆωg0 = Ng/
  - **Anchor (Section 7, denominator of the e=0 weights, `text`, `parsed/paper.md`):**
    > Nq + · · · + NT
  - **Anchor (Section 7, definition of the e=1 weights, `text`, `parsed/paper.md`):**
    > ˆωg1 = Ng/
  - **Anchor (Section 7, denominator of the e=1 weights, `text`, `parsed/paper.md`):**
    > Nq + · · · + NT −1
  - **Anchor (Section 7, text following equation (7.6), `text`, `parsed/paper.md`):**
    > these are positive and sum to one for each exposure time. The first two weighted


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
