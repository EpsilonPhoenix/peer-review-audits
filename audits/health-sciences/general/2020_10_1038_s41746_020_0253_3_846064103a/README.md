# Audit Report: Presenting machine learning model information to clinical end users with model facts labels

## Executive Summary

- **Paper ID:** `10_1038_s41746_020_0253_3_846064103a`
- **Status:** `completed`
- **Authors:** Mark Sendak, Michael C. Gao, Nathan Brajer, Suresh Balu
- **Year:** 2020
- **Venue:** npj Digital Medicine
- **Discipline:** Health Sciences
- **DOI:** `10.1038/s41746-020-0253-3`
- **PMCID:** `PMC7090057`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Conceptual perspective and framework proposal (no empirical estimation, regression, or quantitative hypothesis test); illustrates the proposed 'Model Facts' label with an example sepsis prediction model
- **Generated At:** 2026-12-28 22:12:03 UTC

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

- **`C1`** [Introduction (sec1)]: Using a clinical ML model for a task outside its trained intended use (such as the Microsoft Research pneumonia/asthma example) can cause inappropriate treatment and patient harm.
  > The model found that patients with asthma were at lower risk of death, due to the fact that patients with asthma were admitted to the intensive care unit and received appropriately escalated care.
- **`C2`** [Standard reporting of machine learning models (sec2)]: AUC alone provides no actionable guidance to clinical end users because it ignores outcome prevalence and provides no calibration information.
  > For a clinical end user receiving an alert prompted by a machine learning model, AUC is a measure that provides no actionable guidance.
- **`C3`** [The 'Model Facts' label (sec4), Figure 1]: The proposed 1-page 'Model Facts' label collates model name/locale/version, summary, calculation mechanism, validation and performance, uses and directions, warnings, and other information for front-line clinicians at the implementation stage.
  > The purpose is to collate relevant, actionable information in 1-page to ensure that front-line clinicians know how, when, how not, and when not to incorporate model output into clinical decisions.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
