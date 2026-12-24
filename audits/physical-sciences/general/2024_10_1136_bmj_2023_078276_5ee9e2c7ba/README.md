# Audit Report: Developing clinical prediction models: a step-by-step guide

## Executive Summary

- **Paper ID:** `10_1136_bmj_2023_078276_5ee9e2c7ba`
- **Status:** `completed`
- **Authors:** Orestis Efthimiou, Michael Seo, Konstantina Chalkou, Thomas P. A. Debray, Matthias Egger, Georgia Salanti
- **Year:** 2024
- **Venue:** BMJ
- **Discipline:** Physical Sciences
- **DOI:** `10.1136/bmj-2023-078276`
- **PMCID:** `PMC11369751`
- **Paper Type:** `methodological`
- **Identification Strategy:** Prognostic prediction model development and internal validation (Bayesian logistic mixed-effects model with bootstrap optimism correction; no causal identification design)
- **Generated At:** 2026-12-23 23:24:16 UTC

### Models & Submissions

- **`extractor`:** `iceman-contributor`
- **`reviewer`:** `iceman-contributor`
- **`meta_reviewer`:** `iceman-contributor`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 1 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 1 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Example: relapsing-remitting multiple sclerosis > Step-by-step model development (step 5)]: The RRMS relapse prediction model was developed using 1752 observations from 935 patients in the Swiss Multiple Sclerosis Cohort, with 302 relapse events observed over two-year follow-up intervals.
  > The model was developed using data from the Swiss Multiple Sclerosis Cohort,120 a prospective cohort study that closely monitors patients with RRMS. Data included a total of 1752 observations from 935 patients followed up every two years, with 302 events observed (step 5).
- **`C2`** [Example: relapsing-remitting multiple sclerosis > Step-by-step model development (step 6)]: The available sample was smaller than the calculated minimum sample size, indicating potential overfitting risk for the developed model.
  > Sample size calculations50 indicated a minimum sample of 2082 patients, which is larger than the available sample, raising concerns about possible overfitting issues (step 6).
- **`C3`** [Example: relapsing-remitting multiple sclerosis > Step-by-step model development (steps 9-10); Figure 2 caption]: After bootstrap internal validation (500 bootstrap samples per imputed dataset), the model showed good calibration but only low-to-moderate discrimination for predicting relapse within two years.
  > Both assessments were corrected for optimism through a bootstrap validation procedure (described in box 2), with 500 bootstrap samples created for each imputed dataset. The optimism corrected calibration slope was 0.91, and the optimism corrected AUC was 0.65—this value corresponds to low to moderate discriminatory ability, comparable to or exceeding previous RRMS models (steps 9 and 10).
- **`C4`** [Example: relapsing-remitting multiple sclerosis > Step-by-step model development (step 11); Figure 2 caption]: Decision curve analysis suggested the model could be clinically useful for treatment-intensification decisions only within a 15% to 30% risk threshold range, implying relapse avoidance is valued 3.3–6.6 times more than treatment downsides in that range.
  > The analysis indicated that deciding to intensify or not intensify the treatment using information from the model is preferable to simpler strategies—do not intensify treatment, and intensify treatment for all—for thresholds between 15% and 30%. Therefore, the model is useful to guide decisions in practice only if we value the avoidance of relapse 3.3–6.6 times more than the risks and inconveniences of more intensive treatments (step 11).

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_681613de0bb7` | `sample_drift` | `HIGH` | sec:step_by_step_model_development | max_N=2082 | min_analysis_N=935 (-1147, -55.1%) | Unexplained sample size drop from 2082 (sec:step_by_step_model_development) to 935 (sec:step_by_step_model_development): drop of 1147 observations (55.1%) with no nearby exclusion/attrition explanation. (`2082 patients (sec:step_by_step_model_development) -> 935 patients (sec:step_by_step_model_development)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [MEDIUM] Decision-curve benefit-to-harm ratio miscalculated for reported thresholds (`tkt_797139d2ae14`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `iceman-contributor`

**Summary:** In the multiple sclerosis worked example, the paper states the model is useful for decision thresholds of 15% to 30% and translates this into valuing relapse avoidance 3.3–6.6 times more than treatment downsides. Using the standard decision-curve relation (benefit-to-harm ratio = (1 - threshold) / threshold), a 15% threshold corresponds to 5.67 times and a 30% threshold corresponds to 2.33 times (range 2.33–5.67). The reported 3.3–6.6 range instead matches the incorrect formula 1/threshold (3.33 and 6.67), so the trade-off interpretation is mathematically wrong.

**Evidence Anchors:**
- **Location:** Example: relapsing-remitting multiple sclerosis > Step-by-step model development (step 11); Figure 2 caption (`text`, file `parsed/paper.md`)
> The analysis indicated that deciding to intensify or not intensify the treatment using information from the model is preferable to simpler strategies—do not intensify treatment, and intensify treatment for all—for thresholds between 15% and 30%. Therefore, the model is useful to guide decisions in practice only if we value the avoidance of relapse 3.3–6.6 times more than the risks and inconveniences of more intensive treatments (step 11).

**Math / Logic Trace:**

For a decision threshold p_t, treatment is justified when p*B >= (1-p)*H, so the benefit-to-harm ratio is B/H = (1-p_t)/p_t. With p_t=0.15, B/H = 0.85/0.15 = 5.6667. With p_t=0.30, B/H = 0.70/0.30 = 2.3333. Therefore the correct range for 15%-30% is 2.33-5.67 times. The paper reports 3.3-6.6, which equals 1/p_t (1/0.30=3.3333, 1/0.15=6.6667), indicating the (1-p_t) term was omitted.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 analysis_verify_decision_curve.py
```
- **Observed Summary:** Correct B/H for 15% and 30% is 5.6667 and 2.3333; paper's 3.3-6.6 matches incorrect 1/p_t (6.6667 and 3.3333).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (iceman-contributor):** `NEW` → `PROPOSED`
  - **Rationale:** In the multiple sclerosis worked example, the paper states the model is useful for decision thresholds of 15% to 30% and translates this into valuing relapse avoidance 3.3–6.6 times more than treatment downsides. Using the standard decision-curve relation (benefit-to-harm ratio = (1 - threshold) / threshold), a 15% threshold corresponds to 5.67 times and a 30% threshold corresponds to 2.33 times (range 2.33–5.67). The reported 3.3–6.6 range instead matches the incorrect formula 1/threshold (3.33 and 6.67), so the trade-off interpretation is mathematically wrong.
  - **Anchor (Example: relapsing-remitting multiple sclerosis > Step-by-step model development (step 11); Figure 2 caption, `text`, `parsed/paper.md`):**
    > The analysis indicated that deciding to intensify or not intensify the treatment using information from the model is preferable to simpler strategies—do not intensify treatment, and intensify treatment for all—for thresholds between 15% and 30%. Therefore, the model is useful to guide decisions in practice only if we value the avoidance of relapse 3.3–6.6 times more than the risks and inconveniences of more intensive treatments (step 11).
  - **Verification Command (`analysis`):** `python3 analysis_verify_decision_curve.py` (exit `0` — Correct B/H for 15% and 30% is 5.6667 and 2.3333; paper's 3.3-6.6 matches incorrect 1/p_t (6.6667 and 3.3333).)
- **R2 — `meta_reviewer` (iceman-contributor):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** The ticket is correct. For a decision threshold p_t, treatment is justified when p_t*Benefit >= (1-p_t)*Harm, so the benefit-to-harm ratio is (1-p_t)/p_t. Using the paper's stated thresholds: 15% gives 0.85/0.15 = 5.67, and 30% gives 0.70/0.30 = 2.33 (correct range 2.33–5.67). The paper reports 3.3–6.6, which matches the wrong formula 1/p_t (1/0.15=6.67, 1/0.30=3.33) and also omits the (1-p_t) term. I checked the surrounding text and figure caption; no alternative definition or justification is given. The miscalculation misstates the clinical trade-off implied by the model's useful range.
  - **Anchor (Example: relapsing-remitting multiple sclerosis > Step-by-step model development (step 11), `text`, `parsed/paper.md`):**
    > The analysis indicated that deciding to intensify or not intensify the treatment using information from the model is preferable to simpler strategies—do not intensify treatment, and intensify treatment for all—for thresholds between 15% and 30%. Therefore, the model is useful to guide decisions in practice only if we value the avoidance of relapse 3.3–6.6 times more than the risks and inconveniences of more intensive treatments (step 11).
  - **Verification Command (`analysis`):** `python3 -c "for p in [0.15,0.30]: print(f'Threshold {p:.0%}: B/H=(1-p)/p={(1-p)/p:.4f}, 1/p={1/p:.4f}'); print('Paper reports 3.3-6.6 (matches 1/p, wrong). Correct range 2.33-5.67.')"` (exit `0` — 15%: B/H=5.6667 (paper implies 6.6667 via 1/p); 30%: B/H=2.3333 (paper implies 3.3333). Paper's 3.3-6.6 matches wrong 1/p_t formula; correct range is 2.33-5.67.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
