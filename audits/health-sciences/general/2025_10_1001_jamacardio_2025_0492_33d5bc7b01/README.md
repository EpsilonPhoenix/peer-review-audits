# Audit Report: Artificial Intelligence–Enabled Prediction of Heart Failure Risk From Single-Lead Electrocardiograms

## Executive Summary

- **Paper ID:** `10_1001_jamacardio_2025_0492_33d5bc7b01`
- **Status:** `completed`
- **Authors:** Lovedeep Singh Dhingra, Arya Aminorroaya, Aline F Pedroso, Akshay Khunte, Veer Sangha, Daniel McIntyre, Clara Kayei Chow, Folkert Wouter Asselbergs, Luísa Campos Caldeira Brant, Sandhi Maria Barreto, Antônio Luiz Pinho Ribeiro, Harlan M. Krumholz, Evangelos K. Oikonomou, Rohan Khera
- **Year:** 2025
- **Venue:** JAMA Cardiology
- **Discipline:** Health Sciences
- **DOI:** `10.1001/jamacardio.2025.0492`
- **PMCID:** `PMC12004248`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Multicohort prognostic evaluation (retrospective outpatient EHR cohort YNHHS and prospective population-based cohorts UKB and ELSA-Brasil) applying a pretrained noise-adapted CNN on lead I ECGs, with Cox proportional hazards, Fine-Gray competing-risk models, Harrell's C-statistic differences, IDI, and NRI against PCP-HF.
- **Generated At:** 2026-12-28 22:13:22 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 2 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 2 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Methods (sec:methods); Results (sec:results)]: The study evaluated 194,340 YNHHS patients, 42,741 (42,141 in Results) UKB participants, and 13,454 ELSA-Brasil participants without baseline HF, observing 3,929, 46, and 31 incident HF hospitalizations respectively.
  > There were 194,340 YNHHS patients (age 56 years [IQR, 41-69], 112,082 women [58%]), 42,741 UKB participants (65 years [59-71], 21,795 women [52%]), and 13,454 ELSA-Brasil participants (56 years [41-69], 7,348 women [55%]) with baseline ECGs.
- **`C2`** [Abstract; Results (sec:results); Table 1] (Tables: table_1): A positive single-lead AI-ECG screen (>0.08) was associated with a 3- to 7-fold higher hazard of new-onset HF across cohorts after adjusting for age, sex, comorbidities, and competing risk of death.
  > A positive AI-ECG screen was associated with a 3- to 7-fold higher risk for HF, and each 0.1 increment in the model probability portended a 27-65% higher hazard across cohorts, independent of age, sex, comorbidities, and competing risk of death.
- **`C3`** [Results (sec:results); Table 1] (Tables: table_1): Each 0.1 increment in AI-ECG probability was associated with a 27-65% higher adjusted hazard for HF across cohorts after accounting for competing risk of death.
  > Across the YNHHS network, each 0.1 increment in the model output probability portended a 28% higher hazard of developing HF, adjusted for age, sex, comorbidities, and accounting for the competing risk of death (aHR 1.28 [95% CI, 1.26-1.30]; Table 1).
- **`C4`** [Abstract; Results (sec:results); Table 2]: Adding AI-ECG probability to PCP-HF significantly improved Harrell's C-statistic across all three cohorts (delta C = 0.112 in YNHHS, 0.114 in UKB, 0.114 in ELSA-Brasil).
  > Across all cohorts, incorporating model probability with PCP-HF yielded a statistically significant improvement in discrimination over the use of PCP-HF alone (ΔC-statistic in YNHHS: 0.112 [95% CI, 0.091-0.134]; UKB: 0.114 [95% CI, 0.027-0.200]; ELSA-Brasil: 0.114 [95% CI, 0.034-0.194]; Table 2).
- **`C5`** [Abstract; Results (sec:results); Table 3] (Tables: table_2): AI-ECG achieved positive IDI (0.078-0.238) and categorical NRI (20.1%-48.8%) over PCP-HF across all three cohorts.
  > Compared with the PCP-HF score, the AI model had a positive IDI across all study cohorts, with an IDI of 0.078 (95% CI, 0.003-0.160) for YNHHS, 0.165 (95% CI, 0.075-0.252) for UKB, and 0.238 (95% CI, 0.107-0.369) for ELSA-Brasil (Table 3).

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_d39783c13e9d` | `sample_drift` | `HIGH` | sec:results | max_N=255604 | min_analysis_N=13454 (-242150, -94.7%) | Unexplained sample size drop from 255604 (sec:methods) to 13454 (sec:results): drop of 242150 observations (94.7%) with no nearby exclusion/attrition explanation. (`255,604 individuals (sec:methods) -> 13,454 participants (sec:results)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [MEDIUM] Results text cites wrong Table 1/Table 3 values across all three cohorts and Table 2 has an asymmetric CI (`tkt_f9bdf5d014a2`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Multiple numbers in the Results prose contradict Tables 1, 2, and 3. For competing-risk Fine-Gray models, Results cite the non-competing-risk row from Table 1 for YNHHS per-0.1 increment (1.28 [1.26-1.30] vs 1.27 [1.25-1.28]), UKB positive screen (5.02 [2.77-9.09] vs 4.99 [2.81-8.87]), and ELSA-Brasil positive screen (7.71 [3.62-16.46] vs 6.53 [2.91-14.67]). Results also state '51% and 66% higher adjusted risk' immediately before citing aHR 1.49 and 1.65, and report ELSA-Brasil categorical NRI as 48.8% (18.8%-49.4%) instead of Table 3's 0.488 (0.188 to 0.741). In Table 2, the UKB marginal C-statistic difference for AI-ECG + Age + Sex reports an asymmetric 95% CI of (-0.106 - 0.202) around 0.096 (left width 0.202 vs right width 0.106, consistent with a sign/digit typo for -0.010).

**Evidence Anchors:**
- **Location:** Results (sec:results) (`text`, file `parsed/paper.md`)
> This association was consistent even after accounting for the comorbidities and the competing risk of death (aHR 7.71 [95% CI, 3.62-16.46]; Table 1).
- **Location:** Results (sec:results) (`text`, file `parsed/paper.md`)
> Across both UKB and ELSA-Brasil cohorts, a 0.1 increment in model probability was associated with 51% and 66% higher adjusted risk of HF (aHR 1.49 [95% CI, 1.36-1.63] and aHR 1.65 [95% CI, 1.46-1.87], respectively, Table 1), respectively.
- **Location:** Results (sec:results) (`text`, file `parsed/paper.md`)
> 48.8% (95% CI, 18.8%-49.4%) in ELSA-Brasil.

**Math / Logic Trace:**

Table 1 competing-risk rows (bottom row) report: YNHHS per 0.1 = 1.27 (1.25-1.28) vs text 1.28 (1.26-1.30); UKB positive screen = 4.99 (2.81-8.87) vs text 5.02 (2.77-9.09); ELSA-Brasil positive screen = 6.53 (2.91-14.67) vs text 7.71 (3.62-16.46). For Table 3, ELSA-Brasil categorical NRI is 0.488 (0.188 to 0.741) vs text '18.8%-49.4%' (copy-pasted from UKB's upper bound). For Table 2 (UKB, AI-ECG + Age + Sex), ΔC = 0.096 with reported 95% CI [-0.106, 0.202]: left half-width = 0.202, right half-width = 0.106 (asymmetry = 0.096). A symmetric CI using the right half-width is [-0.010, 0.202], giving z = 0.096/(0.106/1.96) = 1.775, p = 0.076 (matching reported p = 0.07).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Multiple numbers in the Results prose contradict Tables 1, 2, and 3. For competing-risk Fine-Gray models, Results cite the non-competing-risk row from Table 1 for YNHHS per-0.1 increment (1.28 [1.26-1.30] vs 1.27 [1.25-1.28]), UKB positive screen (5.02 [2.77-9.09] vs 4.99 [2.81-8.87]), and ELSA-Brasil positive screen (7.71 [3.62-16.46] vs 6.53 [2.91-14.67]). Results also state '51% and 66% higher adjusted risk' immediately before citing aHR 1.49 and 1.65, and report ELSA-Brasil categorical NRI as 48.8% (18.8%-49.4%) instead of Table 3's 0.488 (0.188 to 0.741). In Table 2, the UKB marginal C-statistic difference for AI-ECG + Age + Sex reports an asymmetric 95% CI of (-0.106 - 0.202) around 0.096 (left width 0.202 vs right width 0.106, consistent with a sign/digit typo for -0.010).
  - **Anchor (Results (sec:results), `text`, `parsed/paper.md`):**
    > This association was consistent even after accounting for the comorbidities and the competing risk of death (aHR 7.71 [95% CI, 3.62-16.46]; Table 1).
  - **Anchor (Results (sec:results), `text`, `parsed/paper.md`):**
    > Across both UKB and ELSA-Brasil cohorts, a 0.1 increment in model probability was associated with 51% and 66% higher adjusted risk of HF (aHR 1.49 [95% CI, 1.36-1.63] and aHR 1.65 [95% CI, 1.46-1.87], respectively, Table 1), respectively.
  - **Anchor (Results (sec:results), `text`, `parsed/paper.md`):**
    > 48.8% (95% CI, 18.8%-49.4%) in ELSA-Brasil.
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 1, Table 2, Table 3, and Results prose. Results repeatedly cite the non-competing-risk row of Table 1 when describing competing-risk Fine-Gray models (YNHHS per 0.1: 1.28 vs 1.27; UKB positive screen: 5.02 vs 4.99; ELSA-Brasil positive screen: 7.71 vs 6.53), misstate ELSA-Brasil categorical NRI upper CI (49.4% vs Table 3's 0.741), and report UKB ΔC-statistic for AI-ECG+Age+Sex with an asymmetric CI (-0.106 to 0.202 around 0.096, consistent with a typo for -0.010). Impact correctly rated minor because all HRs and ΔC-statistics remain strongly positive and significant.
  - **Anchor (Results (sec:results), `text`, `parsed/paper.md`):**
    > 48.8% (95% CI, 18.8%-49.4%) in ELSA-Brasil.

### [LOW] Abstract reports wrong UKB sample size (42,741 vs 42,141) and copy-pastes YNHHS median age/IQR onto ELSA-Brasil (`tkt_c4013957ab5e`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The Abstract reports 42,741 UKB participants, which exceeds the Methods exclusion arithmetic (42,366 − 225 = 42,141) and Results text (42,141) by 600 participants. In the same sentence, the Abstract reports ELSA-Brasil median age/IQR as '56 years [41-69]', duplicating YNHHS's exact median age/IQR, whereas Results report ELSA-Brasil median age as 51 years (IQR, 45-58).

**Evidence Anchors:**
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> There were 194,340 YNHHS patients (age 56 years [IQR, 41-69], 112,082 women [58%]), 42,741 UKB participants (65 years [59-71], 21,795 women [52%]), and 13,454 ELSA-Brasil participants (56 years [41-69], 7,348 women [55%]) with baseline ECGs.
- **Location:** Results (sec:results) (`text`, file `parsed/paper.md`)
> The 42,141 UKB participants had a median age of 65 years (IQR, 59-71), including 21,795 (51.7%) women, with 40,691 (96.6%) identifying as White and 304 (0.7%) as Black.
- **Location:** Results (sec:results) (`text`, file `parsed/paper.md`)
> From ELSA-Brasil, the 13,454 participants had a median age of 51 years (IQR, 45-58), comprising 7,348 (54.6%) women, 6,920 (51.4%) adults identifying as White, 2,130 (15.8%) as Black, and 3,767 (28.0%) as “Pardo”.

**Math / Logic Trace:**

YNHHS: 255,604 - 47,720 - 11,954 - 1,590 = 194,340 (matches Abstract and Results). UKB: 42,366 - 225 = 42,141 (matches Results; Abstract says 42,741, difference = +600). ELSA-Brasil: 13,739 - 227 - 58 = 13,454 (matches Abstract and Results). Age/IQR copy-paste: Abstract gives ELSA-Brasil 56 [41-69] (identical to YNHHS) vs Results 51 [45-58].

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The Abstract reports 42,741 UKB participants, which exceeds the Methods exclusion arithmetic (42,366 − 225 = 42,141) and Results text (42,141) by 600 participants. In the same sentence, the Abstract reports ELSA-Brasil median age/IQR as '56 years [41-69]', duplicating YNHHS's exact median age/IQR, whereas Results report ELSA-Brasil median age as 51 years (IQR, 45-58).
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > There were 194,340 YNHHS patients (age 56 years [IQR, 41-69], 112,082 women [58%]), 42,741 UKB participants (65 years [59-71], 21,795 women [52%]), and 13,454 ELSA-Brasil participants (56 years [41-69], 7,348 women [55%]) with baseline ECGs.
  - **Anchor (Results (sec:results), `text`, `parsed/paper.md`):**
    > The 42,141 UKB participants had a median age of 65 years (IQR, 59-71), including 21,795 (51.7%) women, with 40,691 (96.6%) identifying as White and 304 (0.7%) as Black.
  - **Anchor (Results (sec:results), `text`, `parsed/paper.md`):**
    > From ELSA-Brasil, the 13,454 participants had a median age of 51 years (IQR, 45-58), comprising 7,348 (54.6%) women, 6,920 (51.4%) adults identifying as White, 2,130 (15.8%) as Black, and 3,767 (28.0%) as “Pardo”.
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified: Methods exclusion arithmetic gives UKB N = 42,366 - 225 = 42,141 (matching Results), whereas Abstract says 42,741 (+600 error). Abstract also duplicates YNHHS's exact median age/IQR (56 years [41-69]) onto ELSA-Brasil, contradicting Results (51 years, IQR 45-58). Impact correctly rated minor.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > There were 194,340 YNHHS patients (age 56 years [IQR, 41-69], 112,082 women [58%]), 42,741 UKB participants (65 years [59-71], 21,795 women [52%]), and 13,454 ELSA-Brasil participants (56 years [41-69], 7,348 women [55%]) with baseline ECGs.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
