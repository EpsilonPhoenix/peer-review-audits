# Audit Report: Prognostic models for outcome prediction in patients with chronic obstructive pulmonary disease: systematic review and critical appraisal

## Executive Summary

- **Paper ID:** `10_1136_bmj_l5358_59e78d24b6`
- **Status:** `completed`
- **Authors:** Vanesa Bellou, Lazaros Belbasis, Athanasios K. Konstantinidis, Ioanna Tzoulaki, Evangelos Evangelou
- **Year:** 2019
- **Venue:** BMJ
- **Discipline:** Health Sciences
- **DOI:** `10.1136/bmj.l5358`
- **PMCID:** `PMC6776831`
- **Paper Type:** `meta_analysis`
- **Identification Strategy:** Systematic review (PubMed through November 2018 + hand search) mapping and critically appraising COPD prognostic models via PROBAST, plus random-effects meta-analysis of C statistics on the logit scale for 12 externally validated models.
- **Generated At:** 2026-12-28 22:21:25 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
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

- **`C1`** [Abstract] (Tables: tbl2): The systematic search yielded 228 eligible articles describing the development of 408 prognostic models across outpatients (n=239; 59%), hospital admissions (n=155; 38%), and emergency department (n=14; 3%).
  > The 408 prognostic models were developed in three clinical settings: outpatients (n=239; 59%), patients admitted to hospital (n=155; 38%), and patients attending the emergency department (n=14; 3%).
- **`C2`** [Abstract and Table 2] (Tables: tbl2): Of the 408 prognostic models, 100 (25%) were internally validated and 91 (23%) examined the calibration of the developed model.
  > Of the 408 prognostic models, 100 (25%) were internally validated and 91 (23%) examined the calibration of the developed model.
- **`C3`** [Abstract and Table 6] (Tables: tbl6): A meta-analysis of C statistics was performed for 12 prognostic models, with summary estimates ranging from 0.611 (DOSE, readmission or mortality) to 0.769 (APACHE II, mortality).
  > A meta-analysis of C statistics was performed for 12 prognostic models, and the summary estimates ranged from 0.611 to 0.769.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_57e78d5fa01d` | `sample_drift` | `HIGH` | sec:sec16 | max_N=239 | min_analysis_N=34 (-205, -85.8%) | Unexplained sample size drop from 239 (sec:abstract) to 34 (sec:sec16): drop of 205 observations (85.8%) with no nearby exclusion/attrition explanation. (`n=239 (sec:abstract) -> n=34 (sec:sec16)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Abstract reports 91/408 calibrated models as 23% instead of 22% (22.30%) (`tkt_906693a514f0`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The abstract states that '91 (23%) examined the calibration of the developed model' out of 408 prognostic models. Exact division gives 91 / 408 = 22.30%, which rounds to 22%, not 23%. Combined with Table 2's report that 317 (78%) models had no calibration (317 / 408 = 77.70%), the abstract's rounded percentage yields 23% + 78% = 101%, whereas the exact Table 2 breakdown (74 + 5 + 8 + 4 = 91) rounds to 18% + 1% + 2% + 1% = 22%. This is a localized rounding error that does not alter the paper's substantive findings.

**Evidence Anchors:**
- **Location:** Abstract (`text`)
> Of the 408 prognostic models, 100 (25%) were internally validated and 91 (23%) examined the calibration of the developed model.
- **Location:** Table 2, Model calibration — None (`table`)
> 317 (78)

**Math / Logic Trace:**

In Table 2 (Model calibration, Total = 408): Hosmer-Lemeshow test = 74 (18%), Calibration plot = 5 (1%), More than one method = 8 (2%), Other = 4 (1%), None = 317 (78%). Calibrated total = 74 + 5 + 8 + 4 = 91. 91 / 408 = 0.223039 = 22.30%, which rounds to 22% (not 23%). Meanwhile 317 / 408 = 77.70%, rounding to 78%. Thus the abstract's 23% exceeds Table 2's complement (100% - 78% = 22%) and makes the binary partition sum to 101%.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The abstract states that '91 (23%) examined the calibration of the developed model' out of 408 prognostic models. Exact division gives 91 / 408 = 22.30%, which rounds to 22%, not 23%. Combined with Table 2's report that 317 (78%) models had no calibration (317 / 408 = 77.70%), the abstract's rounded percentage yields 23% + 78% = 101%, whereas the exact Table 2 breakdown (74 + 5 + 8 + 4 = 91) rounds to 18% + 1% + 2% + 1% = 22%. This is a localized rounding error that does not alter the paper's substantive findings.
  - **Anchor (Abstract, `text`):**
    > Of the 408 prognostic models, 100 (25%) were internally validated and 91 (23%) examined the calibration of the developed model.
  - **Anchor (Table 2, Model calibration — None, `table`):**
    > 317 (78)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against the Abstract and Table 2: 91 / 408 = 22.30% (rounds to 22%, not 23%). Combined with Table 2's None = 317 (78%), the abstract's 23% creates a 101% binary partition and disagrees with Table 2's individual rounded category shares (18% + 1% + 2% + 1% = 22%). Severity is minor because it is a localized 0.70 percentage-point rounding error.
  - **Anchor (Abstract, `text`):**
    > Of the 408 prognostic models, 100 (25%) were internally validated and 91 (23%) examined the calibration of the developed model.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
