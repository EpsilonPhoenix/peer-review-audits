# Audit Report: Predicting Outcome after Traumatic Brain Injury: Development and International Validation of Prognostic Scores Based on Admission Characteristics

## Executive Summary

- **Paper ID:** `10_1371_journal_pmed_0050165_5f41581cb9`
- **Status:** `completed`
- **Authors:** Ewout Willem Steyerberg, Nino A. Mushkudiani, Pablo Perel, Isabella Butcher, Juan Lü, Gillian S. McHugh, Gordon D. Murray, Anthony Marmarou, Ian Roberts, J. Dik F. Habbema, Andrew I.R. Maas
- **Year:** 2008
- **Venue:** PLoS Medicine
- **Discipline:** Health Sciences
- **DOI:** `10.1371/journal.pmed.0050165`
- **PMCID:** `PMC2494563`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Proportional odds and binary logistic regression prognostic modeling with multiple imputation (MICE, 10 datasets), internal leave-one-study-out cross-validation, and external validation on MRC CRASH trial data
- **Generated At:** 2026-12-28 21:59:40 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 4 total (3 passed, 1 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 2 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 2 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Methods (Patients)] (Tables: pmed_0050165_t001): Prognostic models for 6-month mortality and unfavorable outcome (GOS) after moderate/severe TBI (GCS ≤ 12) were developed in 8,509 patients across 11 IMPACT studies (using 3-month GOS in 1,611 patients, 19%) and externally validated in 6,681 MRC CRASH trial patients.
  > Prognostic models were developed in 8,509 patients with severe or moderate TBI
- **`C2`** [Methods (Predictors and Model Development)] (Tables: pmed_0050165_t002): Three nested models were developed using chained-equation multiple imputation (10 datasets): core (n = 8,509; 1,383/25,527 imputed, 5%), extended (n = 6,999; 7,477/55,992 imputed, 13%), and lab (n = 3,554; 2,965/35,540 imputed, 8%).
  > In total, 1,383 of the required 25,527 values (5%) in the core model were imputed
- **`C3`** [Results] (Tables: pmed_0050165_t001): Six-month mortality was 28% in IMPACT and 32% in CRASH (placebo: 988/3,287, 30%; high-income: 405/1,588, 26%), while unfavorable outcomes were 48% in IMPACT and 47% in CRASH (placebo: 1,524/3,287, 46%; high-income: 747/1,588, 47%).
  > Six-month mortality was 28% in IMPACT and 32% in CRASH
- **`C4`** [Abstract; Results (Cross-Validation and External Validation)] (Tables: pmed_0050165_t003): The core model (age, motor score, pupillary reactivity) achieved cross-validated AUCs of 0.66–0.84 in IMPACT and external-validation AUCs of 0.776 (mortality) and 0.780 (unfavorable) in CRASH; adding CT characteristics improved external AUCs to 0.801 and 0.796 (n = 5,309).
  > External validation confirmed that the discriminative ability of the model was adequate
- **`C5`** [Abstract; Results (Cross-Validation and External Validation)]: Outcomes in CRASH were systematically worse than predicted (Hosmer-Lemeshow p < 0.001), whereas calibration was near perfect in patients from high-income countries (Hosmer-Lemeshow p > 0.1 for extended mortality n = 1,351 and core unfavorable n = 1,466).
  > Outcomes in CRASH were systematically poorer than those predicted for both the core and core + CT models

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [LOW] Pupillary reactivity subgroup counts sum to 8,519 instead of total cohort N = 8,509 (+10 patients) (`tkt_25390055689a`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `sample_size_drift`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Methods (Predictors and Model Development), the paper states that pupillary reactivity was not recorded in two trials (n = 1,045) and was nearly complete in the other studies (338 missing among 7,474 patients). Summing these two disjoint subsets yields 1,045 + 7,474 = 8,519 patients—10 more than the stated development cohort of N = 8,509 (confirmed by 8,509 × 3 = 25,527 required values in the core model). Because 1,045 + 338 = 1,383 matches the exact reported number of imputed core-model values, the 7,474 figure is likely a minor typo for 7,464.

**Evidence Anchors:**
- **Location:** Methods (Predictors and Model Development), paragraph 2 (`text`)
> Pupillary reactivity was not recorded in two trials (n = 1,045), but were nearly complete in the other studies (338 missing values among 7,474 patients).
- **Location:** Methods (Predictors and Model Development), paragraph 4 (`text`)
> In total, 1,383 of the required 25,527 values (5%) in the core model were imputed

**Math / Logic Trace:**

1,045 + 7,474 = 8,519 vs stated N = 8,509 (diff = +10). Meanwhile 8,509 * 3 = 25,527 (exact) and 1,045 + 338 = 1,383 (exact). Extended (6,999 * 8 = 55,992) and Lab (3,554 * 10 = 35,540) denominators are also exact.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Methods (Predictors and Model Development), the paper states that pupillary reactivity was not recorded in two trials (n = 1,045) and was nearly complete in the other studies (338 missing among 7,474 patients). Summing these two disjoint subsets yields 1,045 + 7,474 = 8,519 patients—10 more than the stated development cohort of N = 8,509 (confirmed by 8,509 × 3 = 25,527 required values in the core model). Because 1,045 + 338 = 1,383 matches the exact reported number of imputed core-model values, the 7,474 figure is likely a minor typo for 7,464.
  - **Anchor (Methods (Predictors and Model Development), paragraph 2, `text`):**
    > Pupillary reactivity was not recorded in two trials (n = 1,045), but were nearly complete in the other studies (338 missing values among 7,474 patients).
  - **Anchor (Methods (Predictors and Model Development), paragraph 4, `text`):**
    > In total, 1,383 of the required 25,527 values (5%) in the core model were imputed
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Methods (Predictors and Model Development): 1,045 + 7,474 = 8,519, which exceeds the stated development cohort N = 8,509 by 10 patients. Since 8,509 * 3 = 25,527 and 1,045 + 338 = 1,383 are both exact, 7,474 appears to be a minor typo for 7,464. Confirmed as a minor reporting error with no effect on the fitted models.
  - **Anchor (Methods (Predictors and Model Development), paragraph 2, `text`):**
    > Pupillary reactivity was not recorded in two trials (n = 1,045), but were nearly complete in the other studies (338 missing values among 7,474 patients).

### [LOW] Transposed glucose and hemoglobin values between Results worked example and Figure 3 caption (`tkt_dda0b11a3846`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In the Results worked example for the 35-year-old illustrative patient, the text states 'When glucose is 10 mmol/l and Hb 11 g/dl, the lab model score increases by 2 + 2 to 14 points... (Figure 3).' However, the caption of Figure 3 states 'glucose 11 mmol/l, and Hb 10 g/dl.' The values for glucose and hemoglobin are transposed between the main text and the figure caption.

**Evidence Anchors:**
- **Location:** Results, paragraph 3 (`text`)
> When glucose is 10 mmol/l and Hb 11 g/dl, the lab model score increases by 2 + 2 to 14 points
- **Location:** Figure 3 caption (`text`)
> glucose 11 mmol/l, and Hb 10 g/dl.

**Math / Logic Trace:**

Direct textual contradiction between Results ('glucose is 10 mmol/l and Hb 11 g/dl') and Figure 3 caption ('glucose 11 mmol/l, and Hb 10 g/dl') for the same illustrative patient.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In the Results worked example for the 35-year-old illustrative patient, the text states 'When glucose is 10 mmol/l and Hb 11 g/dl, the lab model score increases by 2 + 2 to 14 points... (Figure 3).' However, the caption of Figure 3 states 'glucose 11 mmol/l, and Hb 10 g/dl.' The values for glucose and hemoglobin are transposed between the main text and the figure caption.
  - **Anchor (Results, paragraph 3, `text`):**
    > When glucose is 10 mmol/l and Hb 11 g/dl, the lab model score increases by 2 + 2 to 14 points
  - **Anchor (Figure 3 caption, `text`):**
    > glucose 11 mmol/l, and Hb 10 g/dl.
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified directly in the text: Results states 'glucose is 10 mmol/l and Hb 11 g/dl' while the Figure 3 caption states 'glucose 11 mmol/l, and Hb 10 g/dl.' Confirmed as a minor transposition error in the illustrative worked example.
  - **Anchor (Figure 3 caption, `text`):**
    > glucose 11 mmol/l, and Hb 10 g/dl.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
