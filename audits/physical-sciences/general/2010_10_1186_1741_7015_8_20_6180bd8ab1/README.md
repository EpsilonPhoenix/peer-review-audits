# Audit Report: Reporting methods in studies developing prognostic models in cancer: a review

## Executive Summary

- **Paper ID:** `10_1186_1741_7015_8_20_6180bd8ab1`
- **Status:** `completed`
- **Authors:** Susan Mallett, Patrick J Royston, Susan J. Dutton, Rachel Waters, Douglas G. Altman
- **Year:** 2010
- **Venue:** BMC Medicine
- **Discipline:** Physical Sciences
- **DOI:** `10.1186/1741-7015-8-20`
- **PMCID:** `PMC2856521`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Systematic methodological review of 47 published articles (from 2005 in PubMed) developing new multivariable time-to-event prognostic models in cancer; descriptive frequencies, percentages, and medians/IQRs across Tables 1-4.
- **Generated At:** 2026-12-28 22:23:51 UTC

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

- **`C1`** [Abstract & Table 1] (Tables: t1): Of 47 reviewed cancer prognostic model studies, prospective cohort or RCT data were used in only 15 studies (reported in Abstract as 33%; Table 1 reports RCT 11% (5) and prospective cohort 21% (10)).
  > In 47 studies, prospective cohort or randomised controlled trial data were used for model development in only 33% (15) of studies.
- **`C2`** [Abstract & Table 1] (Tables: t1): In 30% (14/47) of studies fewer than 10 events per variable (EPV) were available, and EPV could not be calculated in a further 40% (19/47).
  > In 30% (14) of the studies insufficient data were available, having fewer than 10 events per variable (EPV) used in model development. EPV could not be calculated in a further 40% (19) of the studies.
- **`C3`** [Abstract & Table 3] (Tables: t3): The coding of candidate variables was reported in 68% (32/47) of studies, and only 1 article (2%) retained all continuous variables as continuous without categorisation.
  > The coding of candidate variables was only reported in 68% (32) of the studies.
- **`C4`** [Abstract & Table 4] (Tables: t4): Univariable statistical significance was used as a pre-screening test to select variables for multivariable modelling in 48% (21/43) of eligible studies.
  > A method that is not recommended, namely, using statistical significance in univariate analysis as a pre-screening test to select variables for inclusion in the multivariate model, was applied in 48% (21) of the studies.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_f8b89f3ad103` | `sample_drift` | `HIGH` | sec:results_2 | max_N=46 | min_analysis_N=33 (-13, -28.3%) | Unexplained sample size drop from 46 (sec:results_3) to 33 (sec:results_2): drop of 13 observations (28.3%) with no nearby exclusion/attrition explanation. (`n = 46 (sec:results_3) -> n = 33 (sec:results_2)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Abstract reports 15/47 prospective/RCT studies as 33% instead of 32% (31.91%) (`tkt_156a06c122c4`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In the Abstract, the paper states that 'In 47 studies, prospective cohort or randomised controlled trial data were used for model development in only 33% (15) of studies.' Exact division gives 15 / 47 = 31.91%, which rounds to 32% (and Table 1 lists RCT 11% (5) + prospective cohort 21% (10) = 32%, consistent with 100% - 68% retrospective). Reported 33% is off by +1.09 percentage points and cannot result from standard rounding, truncation, or ceiling of 15/47. This is a minor percentage-reporting typo that does not affect the study's conclusions.

**Evidence Anchors:**
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> In 47 studies, prospective cohort or randomised controlled trial data were used for model development in only 33% (15) of studies.
- **Location:** Table 1, Prospective cohort study (`table`, file `parsed/tables/t1.json`)
> 21 (10)
- **Location:** Table 1, RCT* (`table`, file `parsed/tables/t1.json`)
> 11 (5)

**Math / Logic Trace:**

Exact percentage: 15 / 47 = 0.3191489... = 31.91%. Standard rounding gives 32%; floor gives 31%; ceiling gives 32%. Table 1 sums to 11% (5) + 21% (10) = 32% (and 100% - 68% retrospective = 32%). Reported 33% differs by +1.09 percentage points and is inconsistent with N = 47.

**Reproducible Verification Command:**
- **Working Subdir:** `.` (expected exit code: `0`)
```bash
python3 analysis/verify_abstract_pcts.py
```
- **Observed Summary:** Prospective cohort or RCT (Abstract): rep=33% (15/47), exact=31.91%, diff=+1.09%.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In the Abstract, the paper states that 'In 47 studies, prospective cohort or randomised controlled trial data were used for model development in only 33% (15) of studies.' Exact division gives 15 / 47 = 31.91%, which rounds to 32% (and Table 1 lists RCT 11% (5) + prospective cohort 21% (10) = 32%, consistent with 100% - 68% retrospective). Reported 33% is off by +1.09 percentage points and cannot result from standard rounding, truncation, or ceiling of 15/47. This is a minor percentage-reporting typo that does not affect the study's conclusions.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > In 47 studies, prospective cohort or randomised controlled trial data were used for model development in only 33% (15) of studies.
  - **Anchor (Table 1, Prospective cohort study, `table`, `parsed/tables/t1.json`):**
    > 21 (10)
  - **Anchor (Table 1, RCT*, `table`, `parsed/tables/t1.json`):**
    > 11 (5)
  - **Verification Command (`.`):** `python3 analysis/verify_abstract_pcts.py` (exit `0` — Prospective cohort or RCT (Abstract): rep=33% (15/47), exact=31.91%, diff=+1.09%.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against the Abstract and Table 1 (t1.json). The Abstract reports '33% (15)' out of 47 studies, whereas 15/47 = 31.91% (32%), and Table 1 lists RCT 11% (5) + prospective cohort 21% (10) = 32% (complement of 68% retrospective). Confirmed minor percentage-reporting error.
  - **Verification Command (`.`):** `python3 analysis/verify_abstract_pcts.py` (exit `0` — Confirmed 15/47 = 31.91% vs reported 33% (+1.09 pp).)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
