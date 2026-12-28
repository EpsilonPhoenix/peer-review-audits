# Audit Report: Unusual purchasing behavior during the early stages of the COVID-19 pandemic: The stimulus-organism-response approach

## Executive Summary

- **Paper ID:** `10_1016_j_jretconser_2020_102224_b040550068`
- **Status:** `completed`
- **Authors:** Samuli Laato, A.K.M. Najmul Islam, Ali Farooq, Amandeep Dhir
- **Year:** 2020
- **Venue:** Journal of Retailing and Consumer Services
- **Discipline:** Social Sciences
- **DOI:** `10.1016/j.jretconser.2020.102224`
- **PMCID:** `PMC7373404`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Cross-sectional online survey (N = 211 Finnish university students and employees, March 19-25, 2020) analyzed with PLS-SEM (SmartPLS) under the Stimulus-Organism-Response (S-O-R) framework.
- **Generated At:** 2026-12-28 21:52:08 UTC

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
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 5 (Data analysis and results), Appendix 1] (Tables: undtbl1, undtbl2): All reflective constructs satisfy the Fornell-Larcker convergent validity criteria, including individual item loadings >= 0.70, composite reliability (CR) >= 0.80, and AVE >= 0.50.
  > For CRs, the recommended threshold is 0.8 (Fornell and Larcker, 1981). The results in Appendix 1 show that the data meet this criterion.
- **`C2`** [Section 5 (Data analysis and results), Figure 2] (Tables: tbl2): Intention to self-isolate has a strong positive direct effect on intention to make unusual purchases (H12: beta = 0.33, p < 0.001).
  > Finally, H12 was supported; intention to self-isolate (beta = 0.33, p < 0.001) had a direct effect on intention to make unusual purchases.
- **`C3`** [Section 5 (Data analysis and results), Figure 2] (Tables: tbl2): Exposure to online information sources increases information overload (H1: beta = 0.35, p < 0.001) and cyberchondria (H2: beta = 0.18, p < 0.01), and information overload strongly predicts cyberchondria (H5: beta = 0.57, p < 0.001).
  > Information overload (beta = 0.57, p < 0.001) had a positive effect on cyberchondria; thus, H5 was supported.
- **`C4`** [Section 5 (Data analysis and results), Figure 2] (Tables: tbl2): Perceived severity significantly increases intention to self-isolate (H6: beta = 0.18, p < 0.01) and unusual purchases (H7: beta = 0.16, p < 0.05); cyberchondria significantly increases intention to self-isolate (H8: beta = 0.13, p < 0.05) and unusual purchases (H9: beta = 0.16, p < 0.05).
  > Cyberchondria (beta = 0.13, p < 0.05) had a positive impact on intention to self-isolate. Thus, H8 was supported.
- **`C5`** [Section 5 (Data analysis and results), Figure 2] (Tables: tbl2): Isolation self-efficacy positively predicts intention to self-isolate (H10: beta = 0.40, p < 0.001), whereas purchasing self-efficacy has no significant effect on unusual purchases (H11: n.s.).
  > H10 was supported; self-isolation self-efficacy (beta = 0.40, p < 0.001) had a statistically significant effect on intention to self-isolate. In contrast, H11 was not supported.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_8ea457635b36` | `sample_drift` | `HIGH` | sec:sec4_2 | max_N=227 | min_analysis_N=11 (-216, -95.2%) | Unexplained sample size drop from 227 (sec:sec4_2) to 11 (sec:sec4_2): drop of 216 observations (95.2%) with no nearby exclusion/attrition explanation. (`227 respondents (sec:sec4_2) -> 11 respondents (sec:sec4_2)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [HIGH] Composite reliability (CR) falls below stated 0.80 threshold for two constructs and Perceived Severity CR (0.70) contradicts its loadings (0.60, 0.81) (`tkt_3635c26f0692`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Section 5 explicitly claims that all reflective constructs meet the recommended composite reliability threshold of CR >= 0.80 ('For CRs, the recommended threshold is 0.8 (Fornell and Larcker, 1981). The results in Appendix 1 show that the data meet this criterion.'). However, Appendix 1 itself reports CR = 0.70 for Perceived severity and CR = 0.76 for Intention to make unusual purchases—both below 0.80. Moreover, recomputing CR directly from Perceived severity's two retained standardized loadings (0.60 and 0.81) yields 0.6689 (maximum possible under 2-decimal rounding [0.6049, 0.8149] is 0.6751), which cannot round to the reported 0.70.

**Evidence Anchors:**
- **Location:** Section 5 (Data analysis and results) (`text`)
> For CRs, the recommended threshold is 0.8 (Fornell and Larcker, 1981). The results in Appendix 1 show that the data meet this criterion.
- **Location:** Appendix 1 (`table`)
> Perceived severity (Ling et al., 2019) CR: 0.70 AVE: 0.51 | The negative impact of the coronavirus (COVID-19) is very high. | 0.60
- **Location:** Appendix 1 (`table`)
> Intention to make unusual purchases CR: 0.76 AVE: 0.61 (Adapted from Van et al., 2010) | Purchase hygiene products such as face masks and/or hand wash or sanitizers to protect me | 0.72

**Math / Logic Trace:**

Using the standard Fornell-Larcker formula CR = (sum l_i)^2 / ((sum l_i)^2 + sum (1 - l_i^2)): (1) For Perceived severity with retained loadings l = [0.60, 0.81], sum(l) = 1.41, (sum l)^2 = 1.9881, sum(1 - l^2) = 0.64 + 0.3439 = 0.9839, giving CR = 1.9881 / (1.9881 + 0.9839) = 0.6689. Even at upper rounding bounds [0.6049, 0.8149], max CR = 0.6751 < 0.695, incompatible with reported CR = 0.70 and far below stated threshold 0.80. (2) For Intention to make unusual purchases with l = [0.72, 0.83], CR = 0.7519 (reported 0.76), also strictly below the stated 0.80 threshold. AVE checks pass (PS AVE = 0.5081 vs 0.51; UP AVE = 0.6037 vs 0.61).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_cr_threshold.py
```
- **Observed Summary:** Perceived severity CR = 0.6689 (rounding interval [0.6626, 0.6751]) vs reported 0.70; Unusual purchases CR = 0.7519 vs reported 0.76; both < stated 0.80 threshold.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Section 5 explicitly claims that all reflective constructs meet the recommended composite reliability threshold of CR >= 0.80 ('For CRs, the recommended threshold is 0.8 (Fornell and Larcker, 1981). The results in Appendix 1 show that the data meet this criterion.'). However, Appendix 1 itself reports CR = 0.70 for Perceived severity and CR = 0.76 for Intention to make unusual purchases—both below 0.80. Moreover, recomputing CR directly from Perceived severity's two retained standardized loadings (0.60 and 0.81) yields 0.6689 (maximum possible under 2-decimal rounding [0.6049, 0.8149] is 0.6751), which cannot round to the reported 0.70.
  - **Anchor (Section 5 (Data analysis and results), `text`):**
    > For CRs, the recommended threshold is 0.8 (Fornell and Larcker, 1981). The results in Appendix 1 show that the data meet this criterion.
  - **Anchor (Appendix 1, `table`):**
    > Perceived severity (Ling et al., 2019) CR: 0.70 AVE: 0.51 | The negative impact of the coronavirus (COVID-19) is very high. | 0.60
  - **Anchor (Appendix 1, `table`):**
    > Intention to make unusual purchases CR: 0.76 AVE: 0.61 (Adapted from Van et al., 2010) | Purchase hygiene products such as face masks and/or hand wash or sanitizers to protect me | 0.72
  - **Verification Command (`analysis`):** `python3 verify_cr_threshold.py` (exit `0` — Perceived severity CR = 0.6689 (rounding interval [0.6626, 0.6751]) vs reported 0.70; Unusual purchases CR = 0.7519 vs reported 0.76; both < stated 0.80 threshold.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Section 5 and Appendix 1. Section 5 explicitly adopts CR >= 0.80 and claims 'The results in Appendix 1 show that the data meet this criterion.' Appendix 1 reports CR = 0.70 (Perceived severity) and CR = 0.76 (Intention to make unusual purchases), both strictly below 0.80. Recomputing CR from Perceived severity's retained loadings [0.60, 0.81] yields 0.6689 (upper rounding bound 0.6751), which cannot round to 0.70 and falls below even a relaxed 0.70 exploratory cutoff. No footnote, limitation, or appendix reconciles this discrepancy.
  - **Anchor (Section 5 (Data analysis and results), `text`):**
    > For CRs, the recommended threshold is 0.8 (Fornell and Larcker, 1981). The results in Appendix 1 show that the data meet this criterion.
  - **Verification Command (`analysis`):** `python3 verify_cr_threshold.py` (exit `0` — Confirmed PS CR = 0.6689 (interval [0.6626, 0.6751]) vs reported 0.70 and UP CR = 0.7519 vs reported 0.76.)

### [MEDIUM] Two retained items violate the stated 0.70 loading cutoff and Information Overload loadings differ between Appendix 1 and Appendix 2 (`tkt_35ad5a1dbe92`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Section 5 states that individual item loadings must be at least 0.70 and lists the three items removed for failing this criterion (one purchasing self-efficacy, one cyberchondria, and one perceived severity item). However, Appendix 1 and Appendix 2 retain Perceived severity item PS1 with loading 0.60 (0.10 below the stated cutoff) and Intention to self-isolate item SI3 with loading 0.69 (0.01 below the cutoff). In addition, the three Information Overload loadings differ between Appendix 1 (0.83, 0.85, 0.75) and Appendix 2 (0.80, 0.86, 0.77).

**Evidence Anchors:**
- **Location:** Section 5 (Data analysis and results) (`text`)
> Following the Fornell and Larcker (1981) criteria, the loadings of the individual items must be at least 0.7 for the data to be considered valid. The analysis showed one purchasing self-efficacy item, one cyberchondria item, and one perceived severity item did not meet this criterion. Therefore, we removed these items from the respective scales.
- **Location:** Appendix 2 (`table`)
> PS1 | 0.11 | 0.30 | 0.07 | 0.10 | 0.60 | 0.20 | 0.09 | 0.00
- **Location:** Appendix 2 (`table`)
> SI3 | 0.69 | 0.10 | -0.01 | 0.07 | 0.17 | 0.35 | -0.00 | 0.15

**Math / Logic Trace:**

Comparing Appendix 1 and Appendix 2 against the stated 0.70 threshold: PS1 = 0.60 (< 0.70, diff = -0.10) and SI3 = 0.69 (< 0.70, diff = -0.01). Comparing Information Overload loadings across Appendix 1 vs Appendix 2: IO1 (0.83 vs 0.80, diff -0.03), IO2 (0.85 vs 0.86, diff +0.01), IO3 (0.75 vs 0.77, diff +0.02).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_loadings_mismatch.py
```
- **Observed Summary:** PS1=0.60 (-0.10) and SI3=0.69 (-0.01) are below 0.70; IO loadings differ between App 1 [0.83,0.85,0.75] and App 2 [0.80,0.86,0.77].

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Section 5 states that individual item loadings must be at least 0.70 and lists the three items removed for failing this criterion (one purchasing self-efficacy, one cyberchondria, and one perceived severity item). However, Appendix 1 and Appendix 2 retain Perceived severity item PS1 with loading 0.60 (0.10 below the stated cutoff) and Intention to self-isolate item SI3 with loading 0.69 (0.01 below the cutoff). In addition, the three Information Overload loadings differ between Appendix 1 (0.83, 0.85, 0.75) and Appendix 2 (0.80, 0.86, 0.77).
  - **Anchor (Section 5 (Data analysis and results), `text`):**
    > Following the Fornell and Larcker (1981) criteria, the loadings of the individual items must be at least 0.7 for the data to be considered valid. The analysis showed one purchasing self-efficacy item, one cyberchondria item, and one perceived severity item did not meet this criterion. Therefore, we removed these items from the respective scales.
  - **Anchor (Appendix 2, `table`):**
    > PS1 | 0.11 | 0.30 | 0.07 | 0.10 | 0.60 | 0.20 | 0.09 | 0.00
  - **Anchor (Appendix 2, `table`):**
    > SI3 | 0.69 | 0.10 | -0.01 | 0.07 | 0.17 | 0.35 | -0.00 | 0.15
  - **Verification Command (`analysis`):** `python3 verify_loadings_mismatch.py` (exit `0` — PS1=0.60 (-0.10) and SI3=0.69 (-0.01) are below 0.70; IO loadings differ between App 1 [0.83,0.85,0.75] and App 2 [0.80,0.86,0.77].)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Section 5, Appendix 1, and Appendix 2. Both appendices retain PS1 (0.60) and SI3 (0.69) despite the stated 0.70 loading requirement and claim that only three other items were removed. Additionally, Information Overload loadings differ between Appendix 1 (0.83, 0.85, 0.75) and Appendix 2 (0.80, 0.86, 0.77). Minor impact (does not overturn the main S-O-R conclusion, since AVE >= 0.50 and sqrt(AVE) > off-diagonal r for all constructs), but a clear internal reporting inconsistency.
  - **Anchor (Section 5 (Data analysis and results), `text`):**
    > Following the Fornell and Larcker (1981) criteria, the loadings of the individual items must be at least 0.7 for the data to be considered valid.
  - **Verification Command (`analysis`):** `python3 verify_loadings_mismatch.py` (exit `0` — Confirmed PS1=0.60, SI3=0.69 < 0.70 and IO loadings differ between Appendix 1 and Appendix 2.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
