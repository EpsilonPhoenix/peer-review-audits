# Audit Report: Comparative analysis of Student's live online learning readiness during the coronavirus (COVID-19) pandemic in the higher education sector

## Executive Summary

- **Paper ID:** `10_1016_j_compedu_2021_104211_c97acde1e2`
- **Status:** `completed`
- **Authors:** Yuk Ming Tang, Pen Chung Chen, Kris M. Y. Law, C.H. Wu, Yui‐yip Lau, Jieqi Guan, Dan He, G.T.S. Ho
- **Year:** 2021
- **Venue:** Computers & Education
- **Discipline:** Social Sciences
- **DOI:** `10.1016/j.compedu.2021.104211`
- **PMCID:** `PMC8049721`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Cross-sectional survey (N = 913 valid responses from 1,189 distributed) analyzed with confirmatory factor analysis (CFA), multi-group analysis (MGA), independent samples t-tests, MANOVA, and Fisher's LSD post hoc tests.
- **Generated At:** 2026-12-28 21:56:12 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 4 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 4 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 4.1 Validity test and Tables 2, 4] (Tables: tbl2, tbl4): The five-factor CFA model of live online learning readiness exhibits acceptable reliability and fit (Cronbach's alpha = 0.927, CR 0.785-0.932, AVE 0.486-0.661, chi2/df = 4.90, RMSEA = 0.065, CFI = 0.904, SRMR = 0.044).
  > The measured composite reliability (CR) for the factors ranged from 0.785 to 0.932, which were higher than the target threshold of 0.7 suggested by Bacon et al. (1995).
- **`C2`** [Section 4.2 and Table 6] (Tables: tbl6): There are no statistically significant gender differences between male (n = 383) and female (n = 530) students across the five online learning readiness factors (p = 0.189 to 0.864).
  > However, the differences (p-value range from 0.189 to 0.864, >0.05) between the two tested groups were not significant.
- **`C3`** [Section 4.3 and Table 7] (Tables: tbl7): MANOVA shows significant differences across education levels (SD n = 323, UG n = 372, PG n = 218) in overall readiness (F = 1.660, p = 0.013) and on four of five factors: technology readiness, learner control, self-directed learning, and motivation.
  > Students' education levels made a significant difference in the students' readiness for live online learning (F = 1.660, p = 0.013 < 0.05).
- **`C4`** [Section 4.3 and Table 8] (Tables: tbl8): Fisher's LSD post hoc tests show PG students score significantly higher than UG and SD students on technology readiness, learner control, self-directed learning, and motivation, and higher than SD on online communication self-efficacy.
  > It was revealed that PG students had significant differences to UG and SD students in most of the measurement factors including technology readiness
- **`C5`** [Section 4.1 and Table 2] (Tables: tbl2): Table 2 reports the confirmatory factor loadings, Cronbach's alphas, CR, and AVE for all five factors and 35 items.
  > The values for the average variance extracted (AVE) ranged from 0.486 to 0.661.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_e825fbdb438c` | `sample_drift` | `HIGH` | sec:sec4 | max_N=1189 | min_analysis_N=162 (-1027, -86.4%) | Unexplained sample size drop from 1189 (sec:sec4) to 162 (sec:sec4): drop of 1027 observations (86.4%) with no nearby exclusion/attrition explanation. (`1189 students (sec:sec4) -> N = 162 (sec:sec4)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 4)

### [HIGH] Reported Wilks' Lambda of 6.18 exceeds mathematical upper bound of 1.0 (`tkt_ce53d7e18991`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Section 4.3, the MANOVA section reports: 'Wilks' Lambda and Hotelling's Trace for the education levels difference were 6.18 and 6.23, respectively.' By definition, Wilks' Lambda is a ratio of generalized variances (|W| / |T|) bounded strictly in [0, 1], so 6.18 is impossible. Hotelling's Trace of 6.23 is also implausibly large given F = 1.660 and N = 913 across 3 groups.

**Evidence Anchors:**
- **Location:** Section 4.3 (p. 10) (`text`, file `parsed/paper.md`)
> Wilks' Lambda and Hotelling's Trace for the education levels difference were 6.18 and 6.23, respectively.

**Math / Logic Trace:**

Wilks' Lambda = det(W)/det(T) lies in [0, 1]. Reported value 6.18 > 1.0 is mathematically impossible.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Section 4.3, the MANOVA section reports: 'Wilks' Lambda and Hotelling's Trace for the education levels difference were 6.18 and 6.23, respectively.' By definition, Wilks' Lambda is a ratio of generalized variances (|W| / |T|) bounded strictly in [0, 1], so 6.18 is impossible. Hotelling's Trace of 6.23 is also implausibly large given F = 1.660 and N = 913 across 3 groups.
  - **Anchor (Section 4.3 (p. 10), `text`, `parsed/paper.md`):**
    > Wilks' Lambda and Hotelling's Trace for the education levels difference were 6.18 and 6.23, respectively.
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified verbatim in Section 4.3: Wilks' Lambda = 6.18 is mathematically impossible since Wilks' Lambda is bounded strictly in [0, 1].
  - **Anchor (Section 4.3 (p. 10), `text`, `parsed/paper.md`):**
    > Wilks' Lambda and Hotelling's Trace for the education levels difference were 6.18 and 6.23, respectively.

### [MEDIUM] Table 8 reports UG-SD mean difference for Technology Readiness as -0.579 instead of -0.058 (10x decimal error) (`tkt_66d00e1bf72a`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** By exact arithmetic identity, (UG - SD) = (PG - SD) - (PG - UG). In Table 8, Technology Readiness reports PG - UG = 0.174 and PG - SD = 0.116, implying UG - SD = -0.058. However, the table reports -0.579 (an error of -0.521, consistent with a 10x decimal shift of -0.0579). All other rows satisfy the identity within rounding (<= 0.001).

**Evidence Anchors:**
- **Location:** Table 8 (`table`, file `parsed/paper.md`)
> | Technology readiness | 0.174** | 0.116* | −0.579 | PG > UG; PG > SD |

**Math / Logic Trace:**

TR: expected UG - SD = 0.116 - 0.174 = -0.058 vs reported -0.579 (diff = -0.521). Compare LC (-0.045 vs -0.045), OC (+0.021 vs +0.021), SDL (+0.013 vs +0.013), MFL (-0.029 vs -0.030).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** By exact arithmetic identity, (UG - SD) = (PG - SD) - (PG - UG). In Table 8, Technology Readiness reports PG - UG = 0.174 and PG - SD = 0.116, implying UG - SD = -0.058. However, the table reports -0.579 (an error of -0.521, consistent with a 10x decimal shift of -0.0579). All other rows satisfy the identity within rounding (<= 0.001).
  - **Anchor (Table 8, `table`, `parsed/paper.md`):**
    > | Technology readiness | 0.174** | 0.116* | −0.579 | PG > UG; PG > SD |
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified in Table 8: PG-UG = 0.174 and PG-SD = 0.116 imply UG-SD = -0.058, whereas the table reports -0.579 (10x decimal-shift error on -0.0579).
  - **Anchor (Table 8, `table`, `parsed/paper.md`):**
    > | Technology readiness | 0.174** | 0.116* | −0.579 | PG > UG; PG > SD |

### [MEDIUM] Table 2 Composite Reliability (CR) for Online Communication is 0.785 instead of 0.878 (`tkt_455a929dde28`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Using the standard formula CR = (sum(lambda))^2 / ((sum(lambda))^2 + sum(1 - lambda^2)) and AVE = sum(lambda^2)/k, Table 2 reproduces exact CR and AVE to 3 decimal places for Technology Readiness (0.867 / 0.486), Learner Control (0.932 / 0.661), Self-Directed Learning (0.901 / 0.532), and Motivation for Learning (0.931 / 0.629). For Online Communication self-efficacy (loadings 0.76, 0.72, 0.73, 0.81, 0.82), AVE matches (0.591) but CR computes to 0.878, not the reported 0.785 (which is also lower than Cronbach's alpha = 0.838).

**Evidence Anchors:**
- **Location:** Table 2 (`table`, file `parsed/paper.md`)
> | Online Communication self-efficacy |  |  |  | 0.838 | 0.785 | 0.591 |

**Math / Logic Trace:**

OC loadings = [0.76, 0.72, 0.73, 0.81, 0.82]. sum(lambda) = 3.84, sum(lambda)^2 = 14.7456, sum(1 - lambda^2) = 2.0430. CR = 14.7456 / 16.7886 = 0.878 (reported 0.785, diff = -0.093). AVE = 2.9570 / 5 = 0.591 (exact match).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Using the standard formula CR = (sum(lambda))^2 / ((sum(lambda))^2 + sum(1 - lambda^2)) and AVE = sum(lambda^2)/k, Table 2 reproduces exact CR and AVE to 3 decimal places for Technology Readiness (0.867 / 0.486), Learner Control (0.932 / 0.661), Self-Directed Learning (0.901 / 0.532), and Motivation for Learning (0.931 / 0.629). For Online Communication self-efficacy (loadings 0.76, 0.72, 0.73, 0.81, 0.82), AVE matches (0.591) but CR computes to 0.878, not the reported 0.785 (which is also lower than Cronbach's alpha = 0.838).
  - **Anchor (Table 2, `table`, `parsed/paper.md`):**
    > | Online Communication self-efficacy |  |  |  | 0.838 | 0.785 | 0.591 |
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified from Table 2 factor loadings: CR and AVE match to 0.000 for TR, LC, SDL, and MFL, and AVE matches for OC (0.591), but OC CR computes to 0.878 vs reported 0.785.
  - **Anchor (Table 2, `table`, `parsed/paper.md`):**
    > | Online Communication self-efficacy |  |  |  | 0.838 | 0.785 | 0.591 |

### [MEDIUM] Section 5.2 Discussion contradicts Abstract, Results, and Table 6 on gender differences (`tkt_cea0fa124c33`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The Abstract, Section 4.2, Table 6, Section 5.4, and Conclusions all report no statistically significant gender differences on any of the five factors (p values range from 0.189 to 0.864). However, Section 5.2 opens by stating: 'Our results have shown the significant difference between males and females with respect to the five contributing factors.' Forensic flag flg_e825fbdb438c (1189 -> 162) is dismissed as a false positive because N = 162 is the Social Sciences faculty subgroup.

**Evidence Anchors:**
- **Location:** Section 5.2 Discussion (`text`, file `parsed/paper.md`)
> Our results have shown the significant difference between males and females with respect to the five contributing factors.
- **Location:** Section 4.2 Results (`text`, file `parsed/paper.md`)
> However, the differences (p-value range from 0.189 to 0.864, >0.05) between the two tested groups were not significant.

**Math / Logic Trace:**

All five gender t-tests in Table 6 are non-significant (p = 0.189 to 0.864), contradicting Section 5.2's claim of 'the significant difference between males and females with respect to the five contributing factors.'

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The Abstract, Section 4.2, Table 6, Section 5.4, and Conclusions all report no statistically significant gender differences on any of the five factors (p values range from 0.189 to 0.864). However, Section 5.2 opens by stating: 'Our results have shown the significant difference between males and females with respect to the five contributing factors.' Forensic flag flg_e825fbdb438c (1189 -> 162) is dismissed as a false positive because N = 162 is the Social Sciences faculty subgroup.
  - **Anchor (Section 5.2 Discussion, `text`, `parsed/paper.md`):**
    > Our results have shown the significant difference between males and females with respect to the five contributing factors.
  - **Anchor (Section 4.2 Results, `text`, `parsed/paper.md`):**
    > However, the differences (p-value range from 0.189 to 0.864, >0.05) between the two tested groups were not significant.
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified verbatim: Section 5.2 opens by stating results showed 'the significant difference between males and females with respect to the five contributing factors,' directly contradicting Abstract, Section 4.2, Table 6 (all p = 0.189 to 0.864), and Conclusions.
  - **Anchor (Section 5.2 Discussion, `text`, `parsed/paper.md`):**
    > Our results have shown the significant difference between males and females with respect to the five contributing factors.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
