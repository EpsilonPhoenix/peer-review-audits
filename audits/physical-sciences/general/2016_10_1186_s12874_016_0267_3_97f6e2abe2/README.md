# Audit Report: No rationale for 1 variable per 10 events criterion for binary logistic regression analysis

## Executive Summary

- **Paper ID:** `10_1186_s12874_016_0267_3_97f6e2abe2`
- **Status:** `completed`
- **Authors:** Maarten van Smeden, Joris A. H. de Groot, Karel G.M. Moons, Gary S. Collins, Douglas G. Altman, Marinus J.C. Eijkemans, Johannes B. Reitsma
- **Year:** 2016
- **Venue:** BMC Medical Research Methodology
- **Discipline:** Physical Sciences
- **DOI:** `10.1186/s12874-016-0267-3`
- **PMCID:** `PMC5122171`
- **Paper Type:** `methodological`
- **Identification Strategy:** Monte Carlo simulation study comparing maximum likelihood logistic regression and Firth's penalized likelihood correction across 465 scenarios (Studies Ia-Id, IIa, IIb)
- **Generated At:** 2026-12-28 22:09:19 UTC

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
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Results - Part I (sec13), Table 2, Figures 2-4] (Tables: tab1, tab2): Small-sample bias in maximum likelihood logit coefficients depends on true effect size, total sample size, and number of covariates in addition to EPV, does not strictly reach zero even at EPV=150, and is not affected by covariate correlation; Firth's correction keeps bias close to zero and reduces MSE and CI width.
  > Bias in the logit coefficient did not reduce strictly to zero even for EPV as large as 150.
- **`C2`** [Results - Part II (sec14), Table 3, Figure 5] (Tables: tab3): In Study IIa (single binary covariate), removing separated datasets versus retaining them produces noticeably different bias, MSE, and CI width for low EPV, with separation occurring frequently at EPV <= 16 and rarely at EPV >= 18.
  > Between these approaches the calculated bias and MSE for EPV values between 4 and 18 were noticeably different.
- **`C3`** [Results - Part II (sec14), Table 4] (Tables: tab4): In Study IIb (single continuous covariate, EPV=4, beta1=log(4), 1:1 ratio), the prevalence of separated datasets detected via the re-estimation tracing method is reported as 5.8% in text (8.06% in Table 4), and different separation detection and convergence criteria yield widely divergent bias, MSE, and CI width.
  > In this single scenario study, the prevalence of separated data sets was 5.8% (as detected through the preferred re-estimation process, see Appendix).
- **`C4`** [Abstract, Discussion (sec18), Conclusion (sec19)] (Tables: tab1, tab2, tab3, tab4): Evidence supporting the 10 EPV minimal sample size rule for binary logistic regression is weak because previous simulation studies differed in design factors and did not adequately address separated datasets.
  > We conclude that the evidence underlying the EPV = 10 rule as a minimal sample size criterion for binary logistic regression analysis is weak.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 4)

### [HIGH] Table 3 reports unscaled proportions as relative bias (%) and has mismatched EPV column headers (`tkt_3e544cd2cc24`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Table 3 (Study IIa, single binary covariate), the rows labeled 'Average relative bias (%)' (and its max/min) are actually unscaled proportions (bias / beta_1), off by a factor of 100 from percentages (e.g., max bias 7.074 / log(4) = 5.103 reported as '5.103' rather than '510.3%'). In addition, Table 3 column headers state EPV ranges '15 to 30', '35 to 50', and '55 to 150', which contradict Methods Study IIa ('EPV values between 6 and 30, at incremental steps of size 2') and Results Part II ('EPV values between 4 and 18').

**Evidence Anchors:**
- **Location:** Table 3, Average relative bias (%) row (`table`, file `parsed/tables/tab3.json`)
> Average relative bias (%) | -0.087 | 2.110 | 0.079 | 0.145 | 0.048 | 0.049
- **Location:** Table 3, max relative bias (%) row (`table`, file `parsed/tables/tab3.json`)
> max | 0.091 | 5.103 | 0.095 | 0.317 | 0.061 | 0.069
- **Location:** Table 3, column headers (`table`, file `parsed/tables/tab3.json`)
> EPV / Separated data removed | 15 to 30 / Yes | 15 to 30 / No | 35 to 50 / Yes | 35 to 50 / No | 55 to 150 / Yes | 55 to 150 / No
- **Location:** Methods - IIa. Binary single covariate (`text`, file `parsed/paper.md`)
> We considered EPV values between 6 and 30, at incremental steps of size 2

**Math / Logic Trace:**

In Study IIa, true coefficients are log(1), log(2)=0.6931, and log(4)=1.3863. Dividing reported bias by true beta_1 without multiplying by 100 reproduces Table 3's 'relative bias (%)' entries to 3 decimals: -0.556/log(4) = -0.4011 vs reported -0.401; 7.074/log(4) = 5.1028 vs reported 5.103; 0.234/log(2) = 0.3376 vs reported 0.338; 0.439/log(4) = 0.3167 vs reported 0.317; 0.056/log(2) = 0.0808 vs reported 0.081; 0.096/log(4) = 0.0692 vs reported 0.069; 0.022/log(2) = 0.0317 vs reported 0.032. Every value is therefore a fraction (e.g., 510.3% written as 5.103), off by 100x. Separately, the column headers ('15 to 30', '35 to 50', '55 to 150') match Table 2's Ia/Ib headers rather than Study IIa's stated design (EPV 6 to 30) or text (EPV 4 to 18).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 3 (Study IIa, single binary covariate), the rows labeled 'Average relative bias (%)' (and its max/min) are actually unscaled proportions (bias / beta_1), off by a factor of 100 from percentages (e.g., max bias 7.074 / log(4) = 5.103 reported as '5.103' rather than '510.3%'). In addition, Table 3 column headers state EPV ranges '15 to 30', '35 to 50', and '55 to 150', which contradict Methods Study IIa ('EPV values between 6 and 30, at incremental steps of size 2') and Results Part II ('EPV values between 4 and 18').
  - **Anchor (Table 3, Average relative bias (%) row, `table`, `parsed/tables/tab3.json`):**
    > Average relative bias (%) | -0.087 | 2.110 | 0.079 | 0.145 | 0.048 | 0.049
  - **Anchor (Table 3, max relative bias (%) row, `table`, `parsed/tables/tab3.json`):**
    > max | 0.091 | 5.103 | 0.095 | 0.317 | 0.061 | 0.069
  - **Anchor (Table 3, column headers, `table`, `parsed/tables/tab3.json`):**
    > EPV / Separated data removed | 15 to 30 / Yes | 15 to 30 / No | 35 to 50 / Yes | 35 to 50 / No | 55 to 150 / Yes | 55 to 150 / No
  - **Anchor (Methods - IIa. Binary single covariate, `text`, `parsed/paper.md`):**
    > We considered EPV values between 6 and 30, at incremental steps of size 2
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 3 and Methods/Results text. All relative bias values in Table 3 equal bias/log(2) or bias/log(4) without multiplying by 100 (e.g., 7.074/log(4)=5.1028 vs reported 5.103), confirming a 100x scaling/labeling error. No footnote explains unscaled proportions. Likewise, Table 3 column headers ('15 to 30', '35 to 50', '55 to 150') contradict Methods Study IIa ('EPV values between 6 and 30') and Results ('EPV values between 4 and 18').

### [MEDIUM] Study IIb separation prevalence contradicts between Results text (5.8%) and Table 4 (8.06%) (`tkt_eabcaeeefc76`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Study IIb (single continuous covariate, EPV=4, beta_1=log(4), 10,000 simulated datasets), the Results text states that the prevalence of separated datasets detected via the preferred re-estimation process was 5.8%, whereas Table 4 ('Tracing / Default', footnote b defining the same re-estimation process) reports 8.06% of datasets removed—a discrepancy of 2.26 percentage points (226 datasets, ratio 1.39x).

**Evidence Anchors:**
- **Location:** Results - Part II, paragraph 3 (`text`, file `parsed/paper.md`)
> In this single scenario study, the prevalence of separated data sets was 5.8% (as detected through the preferred re-estimation process, see Appendix).
- **Location:** Table 4, Data sets removed (%) row (`table`, file `parsed/tables/tab4.json`)
> Data sets removed (%) | 0 | 8.06 | 16.64 | 5.12 | 0.34 | 6.29 | 0.09
- **Location:** Table 4 footnote b (`footnote`, file `parsed/tables/tab4.json`)
> bcriterion: re-estimation process, variance of scaled standard errors >20 (see Appendix)

**Math / Logic Trace:**

Out of 10,000 simulated datasets, 5.8% corresponds to 580 datasets while 8.06% corresponds to 806 datasets. The difference is 2.26 percentage points (226 datasets, or 39.0% higher in Table 4 than in the prose).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Study IIb (single continuous covariate, EPV=4, beta_1=log(4), 10,000 simulated datasets), the Results text states that the prevalence of separated datasets detected via the preferred re-estimation process was 5.8%, whereas Table 4 ('Tracing / Default', footnote b defining the same re-estimation process) reports 8.06% of datasets removed—a discrepancy of 2.26 percentage points (226 datasets, ratio 1.39x).
  - **Anchor (Results - Part II, paragraph 3, `text`, `parsed/paper.md`):**
    > In this single scenario study, the prevalence of separated data sets was 5.8% (as detected through the preferred re-estimation process, see Appendix).
  - **Anchor (Table 4, Data sets removed (%) row, `table`, `parsed/tables/tab4.json`):**
    > Data sets removed (%) | 0 | 8.06 | 16.64 | 5.12 | 0.34 | 6.29 | 0.09
  - **Anchor (Table 4 footnote b, `footnote`, `parsed/tables/tab4.json`):**
    > bcriterion: re-estimation process, variance of scaled standard errors >20 (see Appendix)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Results Part II paragraph 3, Table 4, footnote b, and the Appendix. Both refer to the identical single-scenario Study IIb and the identical re-estimation tracing method (variance of scaled SE > 20), yet text reports 5.8% separated datasets while Table 4 reports 8.06% removed (a 2.26 pp / 226-dataset discrepancy).

### [MEDIUM] Table 2 Study Ic/Id (EPV 6-10, ML) average bias (0.069) is inconsistent with average relative bias (8.4%) (`tkt_44b658f735ce`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** All scenarios in Studies Ic and Id use a single fixed true effect size of exp(beta_1) = 2 (beta_1 = log(2) = 0.6931). Therefore, average relative bias (%) must equal (average bias / log(2)) * 100. For the 'Study Ic and Id / 6 to 10 / beta1ML' column, average bias = 0.069 implies 9.95% relative bias rather than the reported 8.4% (a -1.55 pp discrepancy), whereas all other ML cells and max/min bounds agree within rounding error.

**Evidence Anchors:**
- **Location:** Table 2, Average bias row (`table`, file `parsed/tables/tab2.json`)
> Average bias | 0.084 | 0.002 | 0.038 | 0.001 | 0.016 | 0.000 | 0.069 | 0.002 | 0.033 | 0.000 | 0.020 | 0.000
- **Location:** Table 2, Average relative bias (%) row (`table`, file `parsed/tables/tab2.json`)
> Average relative bias (%) | 7.8 | 0.1 | 3.6 | 0.1 | 1.5 | 0.0 | 8.4 | 0.4 | 4.8 | 0 | 2.9 | 0

**Math / Logic Trace:**

Because beta_1 = log(2) is constant across every scenario in Studies Ic and Id, linearity of the arithmetic mean requires mean((beta_hat - beta_1)/beta_1) = mean(beta_hat - beta_1)/beta_1. Plugging in 0.069 / log(2) * 100 = 9.95%, which differs from reported 8.4% by 1.55 percentage points (8.4% corresponds to an average bias of 0.0582). By contrast, 12-18 ML gives 0.033/log(2)*100 = 4.76% (reported 4.8%) and 20-30 ML gives 0.020/log(2)*100 = 2.89% (reported 2.9%).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** All scenarios in Studies Ic and Id use a single fixed true effect size of exp(beta_1) = 2 (beta_1 = log(2) = 0.6931). Therefore, average relative bias (%) must equal (average bias / log(2)) * 100. For the 'Study Ic and Id / 6 to 10 / beta1ML' column, average bias = 0.069 implies 9.95% relative bias rather than the reported 8.4% (a -1.55 pp discrepancy), whereas all other ML cells and max/min bounds agree within rounding error.
  - **Anchor (Table 2, Average bias row, `table`, `parsed/tables/tab2.json`):**
    > Average bias | 0.084 | 0.002 | 0.038 | 0.001 | 0.016 | 0.000 | 0.069 | 0.002 | 0.033 | 0.000 | 0.020 | 0.000
  - **Anchor (Table 2, Average relative bias (%) row, `table`, `parsed/tables/tab2.json`):**
    > Average relative bias (%) | 7.8 | 0.1 | 3.6 | 0.1 | 1.5 | 0.0 | 8.4 | 0.4 | 4.8 | 0 | 2.9 | 0
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Tables 1 and 2. Every scenario in Studies Ic and Id uses fixed beta_1 = log(2), so average relative bias (%) must equal average bias / log(2) * 100. For EPV 6-10 ML, 0.069 / log(2) * 100 = 9.95% rather than the reported 8.4% (-1.55 pp discrepancy), well beyond rounding error.

### [LOW] Table 1 Study Id sample size range (60 to 300) mismatches prevalence 1/4 (implies 48 to 240) (`tkt_60870037d39a`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Table 1 lists Study Id with P = 2 covariates, EPV = 6 to 30, and outcome prevalence = 1/4. With P = 2, events range from 12 to 60, so at prevalence 1/4 the total sample size range is N = 48 to 240, not 60 to 300 (which corresponds to prevalence 1/5).

**Evidence Anchors:**
- **Location:** Table 1, Outcome prevalence row (`table`, file `parsed/tables/tab1.json`)
> Outcome prevalence | 1/2 | 1/2 | 1/2,1/3,1/4,1/5,1/10 | 1/4
- **Location:** Table 1, Range sample size row (`table`, file `parsed/tables/tab1.json`)
> Range sample size | 30 to 300 | 60 to 1200 | 24 to 600 | 60 to 300

**Math / Logic Trace:**

Events = P * EPV. For Study Id (P=2, EPV=6..30), events = 12..60. Total sample size N = events / prevalence = (12..60) / (1/4) = 48..240. Reported 60..300 equals (12..60) / (1/5).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Table 1 lists Study Id with P = 2 covariates, EPV = 6 to 30, and outcome prevalence = 1/4. With P = 2, events range from 12 to 60, so at prevalence 1/4 the total sample size range is N = 48 to 240, not 60 to 300 (which corresponds to prevalence 1/5).
  - **Anchor (Table 1, Outcome prevalence row, `table`, `parsed/tables/tab1.json`):**
    > Outcome prevalence | 1/2 | 1/2 | 1/2,1/3,1/4,1/5,1/10 | 1/4
  - **Anchor (Table 1, Range sample size row, `table`, `parsed/tables/tab1.json`):**
    > Range sample size | 30 to 300 | 60 to 1200 | 24 to 600 | 60 to 300
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 1. With P=2 covariates, EPV 6 to 30 yields 12 to 60 events; at prevalence 1/4, total N must be 48 to 240, not 60 to 300 (which corresponds to prevalence 1/5).


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
