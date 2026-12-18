# Audit Report: Minimum sample size for developing a multivariable prediction model: PART II ‐ binary and time‐to‐event outcomes

## Executive Summary

- **Paper ID:** `10_1002_sim_7992_7ba9a6f626`
- **Status:** `in_review`
- **Authors:** Richard D Riley, Kym I E Snell, Joie Ensor, Danielle L. Burke, Frank E. Harrell, Karel G.M. Moons, Gary S. Collins
- **Year:** 2018
- **Venue:** Statistics in Medicine
- **Discipline:** Physical Sciences
- **DOI:** `10.1002/sim.7992`
- **PMCID:** `PMC6519266`
- **Paper Type:** `methodological`
- **Identification Strategy:** No causal identification strategy; analytic derivation of closed-form minimum-sample-size formulae (Equation 11 for shrinkage, Equation 26 for Nagelkerke R2 difference, Equations 27-28 for precise overall risk) conditional on prespecified anticipated Cox-Snell R2, target shrinkage and outcome proportion/rate, illustrated with two worked examples using previously published models
- **Generated At:** 2026-12-18 01:37:27 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 1 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 1 |
| Total Tickets | 2 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Introduction (sec:introduction); Additional Sample Size Criteria (sec:methods_4, sec:and_adjusted_r2, sec:criterion_iii_ensure_precise_estimate_of_overall)]: The minimum sample size (n, number of events E, and events per predictor parameter EPP) for developing a binary or time-to-event prediction model should be the largest n/E needed to meet all three criteria: (i) global shrinkage factor SVH >= 0.9, (ii) absolute apparent-vs-adjusted Nagelkerke R2 difference <= 0.05, and (iii) precise estimation of overall risk/intercept in the population (recommended margin of error <= 0.05). Criteria (i)-(ii) require prespecifying anticipated Cox-Snell R2_CS_adj.
  > We propose that the minimum values of n and E (and subsequently the minimum number of events per predictor parameter, EPP) should be calculated to meet the following three criteria: (i) small optimism in predictor effect estimates as defined by a global shrinkage factor of ≥0.9, (ii) small absolute difference of ≤0.05 in the model's apparent and adjusted Nagelkerke's R2, and (iii) precise estimation of the overall risk in the population.
- **`C2`** [Section 2 Criterion (i) (sec:methods_2, Equation 11) and Translating the calculated sample size to events/EPP (sec:methods_3)]: Criterion (i) is operationalised by Equation (11), n = p / [(SVH-1) ln(1 - R2_CS_adj/SVH)], for p candidate predictor parameters, target shrinkage SVH and prespecified adjusted Cox-Snell R2. Hypothetical illustration: p=20, R2_CS_adj=0.1, SVH=0.9 gives n=1698; at outcome proportion 0.1 this is E=169.8 and EPP=8.5, whereas at proportion 0.3 it is E=509.4 and EPP=25.5, showing required EPP depends on outcome proportion/maximum R2, not a fixed 10 EPP rule.
  > With 20 predictor parameters, the required EPP = (1698 × 0.1)/20 = 8.5.
- **`C3`** [Section 3 R2_CS_adj based on previous information (sec:cs_adj_based_on_previous_information through sec:using_values_of_the_c_statistic_to_derive_r2); Table 2] (Tables: table_2): The required prespecified R2_CS_adj (and max(R2_CS_app)) should be obtained from previous prediction-model studies in the same/similar population, outcome and time point, converting as needed from likelihood ratio/log-likelihoods (Equations 4,6,12-13), Nagelkerke R2 (Equations 14-15,23), McFadden R2 (Equation 16), O'Quigley R2 (Equations 17-18), Royston R2_D/D (Equations 19-21) and the C statistic via Jinks Equation (22) D=5.50(C-0.5)+10.26(C-0.5)^3, tabulated in Table 2 for C=0.50 to 0.92.
  > We recommend using R2 CS_adj values from previous prediction model studies for the same (or similar) population, considering the same (or similar) outcomes and time points of interest.
- **`C4`** [Section 5.1 A diagnostic prediction model for chronic Chagas disease (sec:a_diagnostic_prediction_model_for_chronic_chagas through sec:methods_5, Steps 1-6)]: Worked diagnostic example (chronic Chagas disease, updating Brasil et al.): p=24 (14 original + 10 new), prevalence 0.174, validation n=138 with 24 events, C=0.91 and Nagelkerke R2_app=0.48 implying max(R2_CS_app)=0.60 and R2_CS_adj=0.288. Criterion (i) SVH=0.90 requires n=623; criterion (ii) requires SVH>=0.906 so requires n=668; criterion (iii) requires n=221. Minimum is therefore 668 participants, 116.2 events, EPP=4.84 (rounded in abstract to at least 4.8), well below the 10 EPP rule of thumb.
  > Therefore, 668 subjects are required to meet criterion (ii), exceeding the 623 subjects required for criterion (i).
- **`C5`** [Section 5.2 A prognostic model to predict recurrence of VTE (sec:a_prognostic_model_to_predict_a_recurrence_of_vt through sec:methods_7, Steps 1-6) and Predictor Effects (sec:predictor_effects)]: Worked prognostic example (recurrent VTE after first VTE, updating Ensor et al.): p=25, author-supplied R2_CS_app=0.056 in Ensor development data (n=1200, p=6, 2483 person-years, 161 events) implies R2_CS_adj=0.051 and max(R2_CS_app)=0.37 under exponential approximation; indirect C-statistic route (C=0.69 -> D=1.115 -> R2_D_app=0.229 -> R2_CS_app=0.052) is close. Criterion (i) SVH=0.90 requires n=4286; criterion (ii) requires only SVH>=0.73 so is non-binding; criterion (iii) 2-year risk CI 0.113 to 0.131 vs true 0.122 is satisfied. Minimum 4286 participants implies about 8872 person-years, about 577 events and EPP about 23, over twice the 10 EPP rule (where EPP=10 gives shrinkage only 0.79); an optional 95%-power predictor-effect check for age would raise n to 4718.
  > Then, the required 4286 participants corresponds to about 4286 × 2.07 = 8872 person-years of follow-up, and 8872 × 0.065 ≈577 outcome events, and thus an EPP of 577/25 ≈23.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_243d7e942e25` | `sample_drift` | `HIGH` | sec:criterion_iii_ensure_precise_estimate_of_overall | max_N=4286 | min_analysis_N=96 (-4190, -97.8%) | Unexplained sample size drop from 4286 (sec:methods_6) to 96 (sec:criterion_iii_ensure_precise_estimate_of_overall): drop of 4190 observations (97.8%) with no nearby exclusion/attrition explanation. (`4286 participants (sec:methods_6) -> 96 individuals (sec:criterion_iii_ensure_precise_estimate_of_overall)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [MEDIUM] Wrong sign in exponential null log-likelihood understates maximum Cox-Snell R2 in the VTE example (`tkt_e3640dd49c82`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the recurrent VTE worked example, the paper's exponential-model step adds a term that should be subtracted. For an exponential model the log-likelihood is events times log(rate) minus rate times total person-years, so at the fitted rate (161 events over 2483 person-years) the null log-likelihood is -601.47, not the paper's -279.47. Feeding the corrected value into the paper's own maximum-R2 formula gives 0.633, not 0.37. Two downstream numbers in the example therefore change: the adjusted Nagelkerke proportion is about 0.081 (8%) rather than 0.14 (14%), and the shrinkage needed for criterion (ii) is about 0.62 rather than 0.73. The headline sample size is unchanged, because criterion (ii) is non-binding either way (both values are below 0.90) and criterion (i) still drives the required 4286 participants.

**Evidence Anchors:**
- **Location:** Section 3, Equation (13) for the exponential null log-likelihood (`text`, file `parsed/paper.md`)
> ln Lnull = E ln(λ) + λT = E ln
- **Location:** Section 5.2, Step 2: calculating max(R2_CS_app) for the Ensor model (`text`, file `parsed/paper.md`)
> + E = 161 ln(161∕2483) + 161 = −279.47,
- **Location:** Section 5.2, Step 2: Nagelkerke proportion for the adjusted R2 (`text`, file `parsed/paper.md`)
> CS_app) ≈0.051/0.37 = 0.14
- **Location:** Section 5.2, Step 4: criterion (ii) shrinkage threshold (`text`, file `parsed/paper.md`)
> 0.051 + (0.05 × 0.37) = 0.73.

**Math / Logic Trace:**

Exponential log-likelihood: sum over individuals of [event indicator * ln(lambda) - lambda * time] = E*ln(lambda) - lambda*T. Maximised at lambda = E/T = 161/2483 = 0.064841, where lambda*T = E = 161. Hence lnLnull = 161*ln(161/2483) - 161 = -601.47. The paper (Equation 13 and Section 5.2 Step 2) instead adds the term: 161*ln(161/2483) + 161 = -279.47. Applying the paper's Equation (23), max(R2_CS_app) = 1 - exp(2*lnLnull/n) with n = 1200: correct value = 1 - exp(2*(-601.47)/1200) = 0.6330, versus the paper's 1 - exp(2*(-279.47)/1200) = 0.3724 (reported as 0.37). Downstream with the paper's rounded adjusted R2 of 0.051: Nagelkerke proportion = 0.051/0.6330 = 0.0806 (not 0.051/0.37 = 0.14), and Equation (26) threshold = 0.051/(0.051 + 0.05*0.6330) = 0.6171 (not 0.051/(0.051 + 0.05*0.37) = 0.7338). Both thresholds are below the criterion (i) target of 0.90, so criterion (ii) remains non-binding and the minimum n = 4286 from Equation (11) is unchanged; the error is localised to the reported maximum, the 14% interpretation, and the 0.73 threshold.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the recurrent VTE worked example, the paper's exponential-model step adds a term that should be subtracted. For an exponential model the log-likelihood is events times log(rate) minus rate times total person-years, so at the fitted rate (161 events over 2483 person-years) the null log-likelihood is -601.47, not the paper's -279.47. Feeding the corrected value into the paper's own maximum-R2 formula gives 0.633, not 0.37. Two downstream numbers in the example therefore change: the adjusted Nagelkerke proportion is about 0.081 (8%) rather than 0.14 (14%), and the shrinkage needed for criterion (ii) is about 0.62 rather than 0.73. The headline sample size is unchanged, because criterion (ii) is non-binding either way (both values are below 0.90) and criterion (i) still drives the required 4286 participants.
  - **Anchor (Section 3, Equation (13) for the exponential null log-likelihood, `text`, `parsed/paper.md`):**
    > ln Lnull = E ln(λ) + λT = E ln
  - **Anchor (Section 5.2, Step 2: calculating max(R2_CS_app) for the Ensor model, `text`, `parsed/paper.md`):**
    > + E = 161 ln(161∕2483) + 161 = −279.47,
  - **Anchor (Section 5.2, Step 2: Nagelkerke proportion for the adjusted R2, `text`, `parsed/paper.md`):**
    > CS_app) ≈0.051/0.37 = 0.14
  - **Anchor (Section 5.2, Step 4: criterion (ii) shrinkage threshold, `text`, `parsed/paper.md`):**
    > 0.051 + (0.05 × 0.37) = 0.73.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified and no valid defence found in the main text, Discussion, footnotes, or the SAS/Stata note after Equation (13). For a constant-rate (exponential) model the log-likelihood is events times log(rate) minus rate times total person-years, i.e. E*ln(lambda) - lambda*T. At the fitted rate lambda = 161/2483, lambda*T = E = 161, so the null log-likelihood is 161*ln(161/2483) - 161 = -601.47, not the paper's -279.47 obtained by adding 161. Using the paper's own maximum-R2 formula with n=1200 gives 0.6330, not 0.37; the adjusted Nagelkerke share is therefore 0.051/0.6330 = 0.0806 (about 8%, not 14%), and the criterion (ii) shrinkage threshold from Equation (26) is 0.051/(0.051+0.05*0.6330) = 0.6171, not 0.73. The SAS/Stata note does not rescue the plus sign: the constant described there is the sum of log survival times for people with events, added to both model and null log-likelihoods for a likelihood-ratio calculation and to be used or removed consistently; it is not +E, and the worked example computes the null log-likelihood directly from E and T. The error is real but localised and minor: both the reported 0.73 and the corrected 0.62 are below the criterion (i) target of 0.90, so criterion (ii) remains non-binding and the headline minimum of 4286 participants is unchanged.
  - **Anchor (Section 3, Equation (13) for the exponential null log-likelihood, `text`, `parsed/paper.md`):**
    > ln Lnull = E ln(λ) + λT = E ln
  - **Anchor (Section 5.2, Step 2: calculating max(R2_CS_app) for the Ensor model, `text`, `parsed/paper.md`):**
    > + E = 161 ln(161∕2483) + 161 = −279.47,
  - **Anchor (Section 3, note after Equation (13) on SAS/Stata constants (checked and found not to justify +E), `text`, `parsed/paper.md`):**
    > sum of the ln (survival times) for the noncensored individuals
  - **Anchor (Section 5.2, Step 2: Nagelkerke proportion for the adjusted R2, `text`, `parsed/paper.md`):**
    > CS_app) ≈0.051/0.37 = 0.14
  - **Anchor (Section 5.2, Step 4: criterion (ii) shrinkage threshold, `text`, `parsed/paper.md`):**
    > 0.051 + (0.05 × 0.37) = 0.73.
  - **Verification Command (`analysis`):** `python3 -c "import math; E=161; T=2483; n=1200; lam=E/T; lp=E*math.log(lam)+E; lc=E*math.log(lam)-lam*T; mp=1-math.exp(2*lp/n); mc=1-math.exp(2*lc/n); print(round(lp,2), round(lc,2), round(mp,4), round(mc,4), round(0.051/mc,4), round(0.051/(0.051+0.05*mc),4))"` (exit `0` — Prints -279.47 -601.47 0.3724 0.633 0.0806 0.6171: the paper's +E gives lnLnull=-279.47 and max R2=0.3724, whereas subtracting lambda*T=E gives lnLnull=-601.47, max R2=0.6330, adjusted Nagelkerke share 0.0806 and criterion (ii) threshold 0.6171.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (1)

### [HIGH] Equation (13) has the wrong sign for survival models (`tkt_3535eedce5e1`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.1 gives a formula for working out the no-predictor (null) log-likelihood for an exponential survival model from the number of events (E) and total follow-up time (T). The formula adds the event term instead of subtracting it: it should be E times ln(E/T) minus E, not plus E. Using the numbers in the paper's survival illustration (161 events in 2483 person-years among 1200 participants), the printed formula gives -279.47 and a maximum Cox-Snell R-squared of 0.37, whereas the correct formula gives -601.47 and 0.63. That maximum is used directly in Equation (26) for the second sample-size criterion, so survival studies following the printed formula can get the wrong required shrinkage and sample size. Binary-outcome models, which use the separate Equation (12), are not affected, and the main shrinkage sample-size formula itself is correct when the anticipated R-squared is supplied correctly.

**Evidence Anchors:**
- **Location:** Section 3.1, introduction to Equation (13) (`text`, file `parsed/paper.md`)
> Similarly, for an exponential survival model (equivalent to a Poisson model with ln (survival time) as an offset), the
- **Location:** Section 3.1, Equation (13) (`text`, file `parsed/paper.md`)
> ln Lnull = E ln(λ) + λT = E ln
- **Location:** Section 3.2, use of Equation (13) in later conversions (`text`, file `parsed/paper.md`)
> Recall that ln Lnull is derivable from other information, eg, using Equations (12) or (13) for logistic and exponential
- **Location:** Section 5.2, Ensor et al. model description (inputs used to illustrate Equation (13)) (`text`, file `parsed/paper.md`)
> The sample size was 1200 participants, with a median follow-up of 22 months, a total of 2483 person-years
- **Location:** Section 5.2, Step 2 calculation of the null log-likelihood (`text`, file `parsed/paper.md`)
> + E = 161 ln(161∕2483) + 161 = −279.47,

**Math / Logic Trace:**

For an exponential survival model, an event at time t contributes ln(lambda) - lambda*t to the log-likelihood and a censored observation contributes -lambda*t. Summing over all participants (dropping any event-time constant consistently from both the null and full models, as the paper itself instructs) gives ln L(lambda) = E ln(lambda) - lambda*T. The derivative is E/lambda - T, which is zero at lambda_hat = E/T, giving ln Lnull = E ln(E/T) - E. Equation (13) as printed instead has +lambda*T, hence +E at lambda_hat; its derivative E/lambda + T is positive for every lambda > 0, so the printed expression is unbounded above and has no maximiser, confirming the sign cannot be correct. The error is 2E in lnLnull. With the paper's survival numbers E=161, T=2483, n=1200: printed lnLnull=-279.4668 and, by Equation (23), max(R2_CS)=1-exp(2*(-279.4668)/1200)=0.372353; correct lnLnull=-601.4668 and max=0.633019. Equation (26) then requires shrinkage >= R2_CS_adj/(R2_CS_adj+0.05*max): for R2_CS_adj=0.051 this changes from 0.7326 (printed) to 0.6171 (correct), and for an illustrative R2_CS_adj=0.20 it changes from 0.9148 (printed, above the 0.90 criterion (i) threshold) to 0.8634 (correct, below it), so the sign error can change which criterion drives the minimum sample size for survival models. It does not affect binary models via Equation (12), nor Equation (11) itself when R2_CS_adj is correctly prespecified.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.1 gives a formula for working out the no-predictor (null) log-likelihood for an exponential survival model from the number of events (E) and total follow-up time (T). The formula adds the event term instead of subtracting it: it should be E times ln(E/T) minus E, not plus E. Using the numbers in the paper's survival illustration (161 events in 2483 person-years among 1200 participants), the printed formula gives -279.47 and a maximum Cox-Snell R-squared of 0.37, whereas the correct formula gives -601.47 and 0.63. That maximum is used directly in Equation (26) for the second sample-size criterion, so survival studies following the printed formula can get the wrong required shrinkage and sample size. Binary-outcome models, which use the separate Equation (12), are not affected, and the main shrinkage sample-size formula itself is correct when the anticipated R-squared is supplied correctly.
  - **Anchor (Section 3.1, introduction to Equation (13), `text`, `parsed/paper.md`):**
    > Similarly, for an exponential survival model (equivalent to a Poisson model with ln (survival time) as an offset), the
  - **Anchor (Section 3.1, Equation (13), `text`, `parsed/paper.md`):**
    > ln Lnull = E ln(λ) + λT = E ln
  - **Anchor (Section 3.2, use of Equation (13) in later conversions, `text`, `parsed/paper.md`):**
    > Recall that ln Lnull is derivable from other information, eg, using Equations (12) or (13) for logistic and exponential
  - **Anchor (Section 5.2, Ensor et al. model description (inputs used to illustrate Equation (13)), `text`, `parsed/paper.md`):**
    > The sample size was 1200 participants, with a median follow-up of 22 months, a total of 2483 person-years
  - **Anchor (Section 5.2, Step 2 calculation of the null log-likelihood, `text`, `parsed/paper.md`):**
    > + E = 161 ln(161∕2483) + 161 = −279.47,


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
