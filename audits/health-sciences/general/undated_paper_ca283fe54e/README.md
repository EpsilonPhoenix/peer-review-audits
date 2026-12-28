# Audit Report: paper

## Executive Summary

- **Paper ID:** `paper_ca283fe54e`
- **Status:** `in_review`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Multinational retrospective and prospective longitudinal cohort validation of a pre-trained 12-lead ECG image deep-learning model (LVSD detector) for predicting incident heart failure hospitalization using Cox proportional hazards models, Fine-Gray competing-risk subdistribution hazard models, and Harrell's c-statistic compared against PCP-HF.
- **Generated At:** 2026-12-28 22:15:42 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 3 total (2 passed, 1 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 0 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 4 |
| Total Tickets | 4 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Methods (sec:methods); Results (sec:results); Table 1] (Tables: table_1): Across multinational cohorts free of baseline HF (YNHHS N=231,285, UKB N=42,141 [Abstract: 42,741], ELSA-Brasil N=13,454), 4,472, 46, and 31 primary HF hospitalizations occurred over median follow-ups of 4.5, 3.1, and 4.2 years, respectively.
  > A total of 231,285 individuals constituted the study cohort at YNHHS, with a median
age of 57 years (IQR 42, 70) and 130,941 (56.6%) were women, and 85,559 (37.0%)
were non-White.
- **`C2`** [Abstract; Results (sec:results); Table 2] (Tables: table_2): A positive AI-ECG screen (>0.1 probability) was associated with a 4-fold higher age- and sex-adjusted hazard of incident HF in YNHHS (aHR 3.88, 95% CI 3.63-4.14), 13-fold in UKB (aHR 12.85, 95% CI 6.87-24.02), and 24-fold in ELSA-Brasil (aHR 23.50, 95% CI 11.09-49.81).
  > A positive AI-ECG screen portended a
4-fold higher risk of incident HF among YNHHS patients (age-, sex-adjusted HR
[aHR] 3.88 [95% CI, 3.63-4.14]).
- **`C3`** [Results (sec:results); Table 2] (Tables: table_2): Associations remained consistent after additionally adjusting for hypertension and diabetes and accounting for the competing risk of death via Fine-Gray subdistribution hazard models.
  > Accounting for the competing risk of death, in addition to age and sex, a positive
screen was associated with an aHR of 3.54 (95% CI, 3.30-3.79) for incident HF
(Table 2).
- **`C4`** [Results — Comparison with PCP-HF (sec:results); Table 3] (Tables: table_3): AI-ECG discrimination (Harrell's c-statistic) for incident HF was 0.718 (0.697-0.738) in YNHHS (vs 0.601 for PCP-HF, p<0.001), 0.769 (0.670-0.867) in UKB (vs 0.740, p=0.71), and 0.810 (0.714-0.907) in ELSA-Brasil (vs 0.821, p=0.89).
  > In YNHHS, the AI-ECG model had a model discrimination based on Harrel’s c-
statistic of 0.718 (0.697-0.738), compared with 0.601 (0.581-0.621) for PCP-HF
score (p <0.001; Table 3).
- **`C5`** [Abstract; Results — Comparison with PCP-HF (sec:results); Table 3] (Tables: table_3): Adding AI-ECG model output probability to PCP-HF significantly improved Harrell's c-statistic across all three cohorts: +0.147 (0.124-0.170, p<0.001) in YNHHS, +0.127 (0.032-0.223, p=0.008) in UKB, and +0.106 (0.030-0.181, p=0.006) in ELSA-Brasil.
  > Across all cohorts, incorporating model probability with PCP-HF
yielded a statistically significant improvement in discrimination over the use of PCP-
HF alone (YNHHS: 0.147 [95% CI, 0.124-0.170]; UKB: 0.127 [95% CI, 0.032-0.223];
ELSA-Brasil: 0.106 [95% CI, 0.030-0.181]; Table 3).

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_f425feb965e3` | `sample_drift` | `HIGH` | sec:results | max_N=325319 | min_analysis_N=31 (-325288, -100.0%) | Unexplained sample size drop from 325319 (sec:methods) to 31 (sec:results): drop of 325288 observations (100.0%) with no nearby exclusion/attrition explanation. (`325,319 patients (sec:methods) -> 31 people (sec:results)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (4)

### [MEDIUM] Two dropped minus signs in Table 3 (ELSA-Brasil c-statistic differences and 95% CI) (`tkt_1c1e56ea9251`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Table 3 (ELSA-Brasil column), the baseline PCP-HF c-statistic is 0.821. For AI-ECG alone (0.810), the difference is 0.810 - 0.821 = -0.011, yet the table prints +0.010 (-0.149 to 0.130), whose midpoint is -0.0095. For AI-ECG + Age + Sex (0.881, diff +0.060, P=0.23), the table prints a 95% CI of (0.039 to 0.159), which excludes zero and is severely asymmetric around 0.060; restoring the minus sign to -0.039 makes the CI exactly symmetric (0.060 +/- 0.099) and reproduces z=1.188, P=0.235 (matching reported P=0.23). Both errors are typographic sign omissions that do not alter the paper's conclusions about AI-ECG + PCP-HF (+0.106, P=0.006).

**Evidence Anchors:**
- **Location:** Table 3 (page 28), ELSA-Brasil, AI-ECG Model Output Probability (`text`, file `parsed/paper.md`)
> 0.810
> (0.714-0.907)
> 0.010
> (-0.149-0.130)
> 0.89
- **Location:** Table 3 (page 28), ELSA-Brasil, AI-ECG Model Output Probability + Age + Sex (`text`, file `parsed/paper.md`)
> (0.039-0.159)

**Math / Logic Trace:**

ELSA-Brasil AI-ECG vs PCP-HF: 0.810 - 0.821 = -0.011 (midpoint of [-0.149, 0.130] is -0.0095); table prints 0.010. ELSA-Brasil AI-ECG+Age+Sex: printed CI [0.039, 0.159] has midpoint 0.099 != 0.060 and excludes 0 (implied p=0.050 vs reported p=0.23). Corrected CI [-0.039, 0.159] has midpoint 0.060, SE=(0.159-(-0.039))/(2*1.96)=0.0505, z=0.060/0.0505=1.188, p=0.2349.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_table3_signs.py
```
- **Observed Summary:** Confirmed both dropped minus signs in Table 3 ELSA-Brasil rows; restoring -0.039 reproduces reported P=0.23.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 3 (ELSA-Brasil column), the baseline PCP-HF c-statistic is 0.821. For AI-ECG alone (0.810), the difference is 0.810 - 0.821 = -0.011, yet the table prints +0.010 (-0.149 to 0.130), whose midpoint is -0.0095. For AI-ECG + Age + Sex (0.881, diff +0.060, P=0.23), the table prints a 95% CI of (0.039 to 0.159), which excludes zero and is severely asymmetric around 0.060; restoring the minus sign to -0.039 makes the CI exactly symmetric (0.060 +/- 0.099) and reproduces z=1.188, P=0.235 (matching reported P=0.23). Both errors are typographic sign omissions that do not alter the paper's conclusions about AI-ECG + PCP-HF (+0.106, P=0.006).
  - **Anchor (Table 3 (page 28), ELSA-Brasil, AI-ECG Model Output Probability, `text`, `parsed/paper.md`):**
    > 0.810
    > (0.714-0.907)
    > 0.010
    > (-0.149-0.130)
    > 0.89
  - **Anchor (Table 3 (page 28), ELSA-Brasil, AI-ECG Model Output Probability + Age + Sex, `text`, `parsed/paper.md`):**
    > (0.039-0.159)
  - **Verification Command (`analysis`):** `python3 verify_table3_signs.py` (exit `0` — Confirmed both dropped minus signs in Table 3 ELSA-Brasil rows; restoring -0.039 reproduces reported P=0.23.)

### [LOW] UKB sample size reported as 42,741 in Abstract vs 42,141 in Methods, Results, and Table 1 (`tkt_943307cb273f`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `sample_size_drift`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The Abstract reports 42,741 people in UKB, whereas Methods explicitly gives 42,366 identified minus 225 excluded = 42,141, matching Results (42,141) and Table 1 (42141). This 600-participant discrepancy appears to be a typo in the Abstract (e.g., transcribing '7' for '1'). It does not affect the underlying results.

**Evidence Anchors:**
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> In UKB and ELSA-Brasil,
> among 42,741 and 13,454 people, 46 and 31 developed HF over a follow-up of 3.1
> (2.1-4.5) and 4.2 (3.7-4.5) years, respectively.
- **Location:** Methods — Study Population (sec:methods) (`text`, file `parsed/paper.md`)
> In the UKB, we identified all 42,366 participants who had undergone a
> protocolized ECG as a part of the study procedures. Using the linked national EHR
> data from the UK, we excluded 225 participants who had been hospitalized with the
> record indicating an HF diagnosis code before the baseline ECG.
- **Location:** Results (sec:results) (`text`, file `parsed/paper.md`)
> In UKB, 42,141 included participants had a median age of 65 years (IQR 59-71),
> 21795 (51.7%) were women, and 40,691 (96.6%) were of White race. Over a median
> follow-up of 3.1 years (IQR 2.1-4.5), 46 (0.1%) had a HF hospitalization event and
> 346 (0.8%) died (Table 1).

**Math / Logic Trace:**

Methods: 42,366 - 225 = 42,141. Abstract: 42,741. Difference: 42,741 - 42,141 = 600.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_cohorts_and_deaths.py
```
- **Observed Summary:** Confirmed UKB flow 42,366 - 225 = 42,141 vs Abstract 42,741 (diff = 600).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The Abstract reports 42,741 people in UKB, whereas Methods explicitly gives 42,366 identified minus 225 excluded = 42,141, matching Results (42,141) and Table 1 (42141). This 600-participant discrepancy appears to be a typo in the Abstract (e.g., transcribing '7' for '1'). It does not affect the underlying results.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > In UKB and ELSA-Brasil,
    > among 42,741 and 13,454 people, 46 and 31 developed HF over a follow-up of 3.1
    > (2.1-4.5) and 4.2 (3.7-4.5) years, respectively.
  - **Anchor (Methods — Study Population (sec:methods), `text`, `parsed/paper.md`):**
    > In the UKB, we identified all 42,366 participants who had undergone a
    > protocolized ECG as a part of the study procedures. Using the linked national EHR
    > data from the UK, we excluded 225 participants who had been hospitalized with the
    > record indicating an HF diagnosis code before the baseline ECG.
  - **Anchor (Results (sec:results), `text`, `parsed/paper.md`):**
    > In UKB, 42,141 included participants had a median age of 65 years (IQR 59-71),
    > 21795 (51.7%) were women, and 40,691 (96.6%) were of White race. Over a median
    > follow-up of 3.1 years (IQR 2.1-4.5), 46 (0.1%) had a HF hospitalization event and
    > 346 (0.8%) died (Table 1).
  - **Verification Command (`analysis`):** `python3 verify_cohorts_and_deaths.py` (exit `0` — Confirmed UKB flow 42,366 - 225 = 42,141 vs Abstract 42,741 (diff = 600).)

### [LOW] YNHHS death count mismatch: 17,542 in Results text vs 17,380 in Table 1 (`tkt_26926f55b2da`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In the first paragraph of Results, the authors state 17,542 (7.5%) YNHHS patients died and cite Table 1, yet Table 1 lists 17,380 (7.5%) deaths. Using N=231,285, 17,542 corresponds to 7.58% (which rounds to 7.6%), whereas 17,380 corresponds to 7.51% (which rounds to 7.5%), indicating Table 1 is likely the updated figure and the Results prose was not updated.

**Evidence Anchors:**
- **Location:** Results (sec:results) (`text`, file `parsed/paper.md`)
> Over a median follow-up of 4.5 years (IQR 2.5-6.6), 4472 (1.9%)
> had a primary HF hospitalization, 9645 (4.2%) had a primary HF hospitalization or an
> echocardiogram with a LVEF under 50% on subsequent echocardiogram, and
> 17,542 (7.5%) died (Table 1).
- **Location:** Table 1 (page 26), YNHHS, Death N (%) (`table`, file `parsed/tables/table_1.json`)
> 17380 (7.5)

**Math / Logic Trace:**

17,542 - 17,380 = 162 deaths. 17,542/231,285 = 7.585% (rounds to 7.6%); 17,380/231,285 = 7.515% (rounds to 7.5%).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_cohorts_and_deaths.py
```
- **Observed Summary:** Confirmed 162-death discrepancy between Results text (17,542; 7.58%) and Table 1 (17,380; 7.51%).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In the first paragraph of Results, the authors state 17,542 (7.5%) YNHHS patients died and cite Table 1, yet Table 1 lists 17,380 (7.5%) deaths. Using N=231,285, 17,542 corresponds to 7.58% (which rounds to 7.6%), whereas 17,380 corresponds to 7.51% (which rounds to 7.5%), indicating Table 1 is likely the updated figure and the Results prose was not updated.
  - **Anchor (Results (sec:results), `text`, `parsed/paper.md`):**
    > Over a median follow-up of 4.5 years (IQR 2.5-6.6), 4472 (1.9%)
    > had a primary HF hospitalization, 9645 (4.2%) had a primary HF hospitalization or an
    > echocardiogram with a LVEF under 50% on subsequent echocardiogram, and
    > 17,542 (7.5%) died (Table 1).
  - **Anchor (Table 1 (page 26), YNHHS, Death N (%), `table`, `parsed/tables/table_1.json`):**
    > 17380 (7.5)
  - **Verification Command (`analysis`):** `python3 verify_cohorts_and_deaths.py` (exit `0` — Confirmed 162-death discrepancy between Results text (17,542; 7.58%) and Table 1 (17,380; 7.51%).)

### [LOW] 1,366 ELSA-Brasil participants (9.0%) omitted from Methods exclusion accounting (`tkt_7f8844760d1e`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `undisclosed_exclusion`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Methods states that 15,105 ELSA-Brasil participants had a baseline ECG, excluding 227 with HF at baseline and 58 with LVEF <50%, referring readers to Figure S2. However, 15,105 - 227 - 58 = 14,820, leaving 1,366 participants (9.04%) unexplained in the main text before arriving at N=13,454 in the Abstract, Results, and Table 1. Because Supplementary Figure S2 is not included in the main preprint PDF, these exclusions may be documented in the supplement; we grade this as minor pending verification of Figure S2.

**Evidence Anchors:**
- **Location:** Methods — Study Population (sec:methods) (`text`, file `parsed/paper.md`)
> Similarly, in ELSA-
> Brasil, we identified all 15,105 participants with a protocolized ECG at baseline,
> excluding 227 with HF at baseline and 58 with an LVEF of less than 50% noted on
> the baseline echocardiogram (Figure S2).
- **Location:** Results (sec:results) (`text`, file `parsed/paper.md`)
> In ELSA-Brasil, the median age of the 13,454 included participants was 51 years
> (IQR 45-58) and 7348 (54.6%) women. A total of 31 people developed HF, and 229
> died over a median follow-up of 4.2 years (IQR 3.7-4.5).

**Math / Logic Trace:**

15,105 - 227 - 58 = 14,820. Reported final cohort N = 13,454. Unaccounted difference: 14,820 - 13,454 = 1,366 (9.04% of 15,105).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_cohorts_and_deaths.py
```
- **Observed Summary:** Confirmed 15,105 - 227 - 58 = 14,820 vs reported 13,454 (1,366 unaccounted in main text).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Methods states that 15,105 ELSA-Brasil participants had a baseline ECG, excluding 227 with HF at baseline and 58 with LVEF <50%, referring readers to Figure S2. However, 15,105 - 227 - 58 = 14,820, leaving 1,366 participants (9.04%) unexplained in the main text before arriving at N=13,454 in the Abstract, Results, and Table 1. Because Supplementary Figure S2 is not included in the main preprint PDF, these exclusions may be documented in the supplement; we grade this as minor pending verification of Figure S2.
  - **Anchor (Methods — Study Population (sec:methods), `text`, `parsed/paper.md`):**
    > Similarly, in ELSA-
    > Brasil, we identified all 15,105 participants with a protocolized ECG at baseline,
    > excluding 227 with HF at baseline and 58 with an LVEF of less than 50% noted on
    > the baseline echocardiogram (Figure S2).
  - **Anchor (Results (sec:results), `text`, `parsed/paper.md`):**
    > In ELSA-Brasil, the median age of the 13,454 included participants was 51 years
    > (IQR 45-58) and 7348 (54.6%) women. A total of 31 people developed HF, and 229
    > died over a median follow-up of 4.2 years (IQR 3.7-4.5).
  - **Verification Command (`analysis`):** `python3 verify_cohorts_and_deaths.py` (exit `0` — Confirmed 15,105 - 227 - 58 = 14,820 vs reported 13,454 (1,366 unaccounted in main text).)


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
