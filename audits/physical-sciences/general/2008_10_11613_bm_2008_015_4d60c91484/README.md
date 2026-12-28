# Audit Report: Confidence interval

## Executive Summary

- **Paper ID:** `10_11613_bm_2008_015_4d60c91484`
- **Status:** `completed`
- **Authors:** Ana-Maria Šimundić
- **Year:** 2008
- **Venue:** Biochemia Medica
- **Discipline:** Physical Sciences
- **DOI:** `10.11613/bm.2008.015`
- **Paper Type:** `other`
- **Identification Strategy:** Educational tutorial article explaining confidence intervals (Croatian and English bilingual text) using an illustrative N=121 cholesterol example (82 women, 39 men).
- **Generated At:** 2026-12-28 22:25:51 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 0 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 0 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Figure 1; What is confidence interval?; How to calculate a confidence interval?] (Tables: table_1): Using a sample of N=121 (mean cholesterol 5.7 ± 1.4 mmol/L), the paper reports 90% CI = 5.49-5.91, 95% CI = 5.46-5.96, and 99% CI = 5.38-6.03 mmol/L.
  > 95% CI = 5.46–5.96
- **`C2`** [Table 2] (Tables: table_2): Table 2 reports no statistically significant difference in cholesterol between men (n=39, mean 5.85) and women (n=82, mean 5.63): difference = 0.22, SE = 0.27, 95% CI = -0.322 to +0.757, t-test P = 0.426.
  > P = 0.426
- **`C3`** [Table 3] (Tables: table_3): Table 3 reports an illustrative OR=1.204 (95% CI 0.777-1.678) for cholesterol discriminating carotid artery stenosis (>50%), with 50.41% correctly classified.
  > Cholesterol | 1.204 | 0.777-1.678 | 50.41

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
