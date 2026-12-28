# Audit Report: Students’ Perception towards E-Learning during COVID-19 Pandemic in India: An Empirical Study

## Executive Summary

- **Paper ID:** `10_3390_su13010057_32c2abe181`
- **Status:** `completed`
- **Authors:** Mohammed Arshad Khan, Vivek Vivek, Mohammed Kamalun Nabi, Maysoon Khojah, Muhammad Adeel Ahmed Tahir
- **Year:** 2020
- **Venue:** Sustainability
- **Discipline:** Social Sciences
- **DOI:** `10.3390/su13010057`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Cross-sectional online survey (N = 184 university students in NCT Delhi, India) analyzed with descriptive Likert-scale percentages, Cronbach's alpha, and second-order Confirmatory Factor Analysis (CFA) in AMOS 24.
- **Generated At:** 2026-12-28 22:16:02 UTC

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
| Deterministic Forensics Flags | 15 |
| Flags by Severity | high: 1, medium: 14 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 4.4, Table 4] (Tables: Table 4): The second-order CFA measurement model for Students' Perceptions of E-learning achieves strong overall model fit (chi-square p = 0.134/0.135, CMIN/DF = 2.041, RMSEA = 0.020, SRMR = 0.022, GFI = 0.910, AGFI = 0.849, CFI = 0.967, TLI = 0.957, NFI = 0.937).
  > Table 4 shows that Chi-square p-value is 0.135 (more than 5%) and CMIN/DF value is 2.041 (less than 3) which reveals that data is suitable for the model fit.
- **`C2`** [Section 4.4, Table 7] (Tables: Table 7): Students exhibit strongly positive behavioural intention toward e-learning: 79.9% use e-learning to assist learning (BIE12), 85.3% to update subject knowledge (BIE13), and 86.9% as an autonomous free-learning tool (BIE14).
  > The findings listed in Table 7 shows that 79.9% of respondent students are using e-learning as an aid of their learning; 85.3% of respondent students are using e-learning for updating their subject knowledge and keep track of amendments if any; 86.9% of respondent students are using e-learning as a free-learning tool.
- **`C3`** [Section 4.4, Tables 5 and 6] (Tables: Table 5, Table 6): All four sub-constructs (PUE, PSE, PEE, BIE) have statistically significant factor loadings (all p < 0.001) and meet convergent validity and reliability thresholds (CR > 0.70, AVE > 0.50).
  > As per the validity and reliability analysis (Table 6), the Composite Reliability (CR) of each latent construct is more than the acceptable limit of 0.70.
- **`C4`** [Section 4.3, Table 3] (Tables: Table 3): The top perceived benefits of e-learning among the 184 surveyed students are ease and quick sharing of educational material (73.4% agree/strongly agree) and updated learning material (68.5%), while the lowest is improved collaboration and interactivity (33.2%).
  > The analysis of Table 3 depicts that the highest response rate was 73.4% with regard to “Ease and Quick Share of Educational Material”.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_c16cfca4a564` | `sample_drift` | `HIGH` | sec:4_2_reliability_of_the_latent_constructs | max_N=184 | min_analysis_N=10 (-174, -94.6%) | Unexplained sample size drop from 184 (sec:methods) to 10 (sec:4_2_reliability_of_the_latent_constructs): drop of 174 observations (94.6%) with no nearby exclusion/attrition explanation. (`184 students (sec:methods) -> 10 Students (sec:4_2_reliability_of_the_latent_constructs)`) |
| `flg_010ce5cd0ca4` | `table_math` | `MEDIUM` | table:table_4 | expected 100% | 62.90% | Percentage column 'SD(1)' in table_4 sums to 62.90% instead of 100% (tolerance ±0.50%). (`Column 'SD(1)' percentages (10 rows)`) |
| `flg_2645414dae43` | `table_math` | `MEDIUM` | table:table_4 | expected 100% | 201.10% | Percentage column 'SA(5)' in table_4 sums to 201.10% instead of 100% (tolerance ±0.50%). (`Column 'SA(5)' percentages (10 rows)`) |
| `flg_321658016ad6` | `table_math` | `MEDIUM` | table:table_8 | expected 100% | 533.30% | Percentage column 'A(4)' in table_8 sums to 533.30% instead of 100% (tolerance ±0.70%). (`Column 'A(4)' percentages (14 rows)`) |
| `flg_4bb7af0e1194` | `table_math` | `MEDIUM` | table:table_8 | expected 100% | 149.00% | Percentage column 'D(2)' in table_8 sums to 149.00% instead of 100% (tolerance ±0.70%). (`Column 'D(2)' percentages (14 rows)`) |
| `flg_54ea05d12f42` | `table_math` | `MEDIUM` | table:table_8 | expected 100% | 916.30% | Percentage column 'Total(4 + 5)' in table_8 sums to 916.30% instead of 100% (tolerance ±0.70%). (`Column 'Total(4 + 5)' percentages (14 rows)`) |
| `flg_6b391791a0d6` | `table_math` | `MEDIUM` | table:table_8 | expected 100% | 229.90% | Percentage column 'Total(1 + 2)' in table_8 sums to 229.90% instead of 100% (tolerance ±0.70%). (`Column 'Total(1 + 2)' percentages (14 rows)`) |
| `flg_8f98adc4a6e5` | `table_math` | `MEDIUM` | table:table_4 | expected 100% | 189.00% | Percentage column 'Total(1 + 2)' in table_4 sums to 189.00% instead of 100% (tolerance ±0.50%). (`Column 'Total(1 + 2)' percentages (10 rows)`) |
| `flg_950bb0174137` | `table_math` | `MEDIUM` | table:table_8 | expected 100% | 307.50% | Percentage column 'SA(5)' in table_8 sums to 307.50% instead of 100% (tolerance ±0.70%). (`Column 'SA(5)' percentages (14 rows)`) |
| `flg_aeb22870404c` | `table_math` | `MEDIUM` | table:table_4 | expected 100% | 567.90% | Percentage column 'Total(4 + 5)' in table_4 sums to 567.90% instead of 100% (tolerance ±0.50%). (`Column 'Total(4 + 5)' percentages (10 rows)`) |
| `flg_bbf8a7e34899` | `table_math` | `MEDIUM` | table:table_8 | expected 100% | 329.30% | Percentage column 'N(3)' in table_8 sums to 329.30% instead of 100% (tolerance ±0.70%). (`Column 'N(3)' percentages (14 rows)`) |
| `flg_c1719a9778ec` | `table_math` | `MEDIUM` | table:table_1 | expected 100% | 600.00% | Percentage column 'Percentage' in table_1 sums to 600.00% instead of 100% (tolerance ±0.11%). (`Column 'Percentage' percentages (21 rows)`) |
| `flg_e0f99b1efd08` | `table_math` | `MEDIUM` | table:table_4 | expected 100% | 366.80% | Percentage column 'A(4)' in table_4 sums to 366.80% instead of 100% (tolerance ±0.50%). (`Column 'A(4)' percentages (10 rows)`) |
| `flg_e898299c3e92` | `table_math` | `MEDIUM` | table:table_4 | expected 100% | 243.10% | Percentage column 'N(3)' in table_4 sums to 243.10% instead of 100% (tolerance ±0.50%). (`Column 'N(3)' percentages (10 rows)`) |
| `flg_f99c4b61cccd` | `table_math` | `MEDIUM` | table:table_4 | expected 100% | 126.10% | Percentage column 'D(2)' in table_4 sums to 126.10% instead of 100% (tolerance ±0.50%). (`Column 'D(2)' percentages (10 rows)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [HIGH] Table 7 inflates Behavioural Intention agreement totals (BIE12-BIE14) by 21.7-28.8 percentage points by including Neutral responses (`tkt_34d695fd4ce5`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Table 7 ('Students' Perceptions of E-learning', N = 184), the column Total(4 + 5) is defined in the text as combining 'Agree' (4) and 'Strongly Agree' (5) while leaving 'Neutral' (3) separate. For the first 11 items (PUE1-PEE11), Total(4 + 5) correctly equals A(4) + SA(5). However, for all three Behavioural Intention items (BIE12-BIE14), the reported Total(4 + 5) equals N(3) + A(4) + SA(5): BIE12 reports 79.9% instead of 51.1% (+28.8 pp), BIE13 reports 85.3% instead of 60.3% (+25.0 pp), and BIE14 reports 86.9% instead of 65.2% (+21.7 pp). Section 4.4 repeats these exact inflated figures verbatim in the prose as positive student acceptance/usage rates, materially overstating the study's central conclusion regarding behavioural intention toward e-learning.

**Evidence Anchors:**
- **Location:** Section 4.4, paragraph discussing Table 7 (`text`, file `parsed/paper.md`)
> The findings listed in Table 7 shows that 79.9% of respondent students are using e-learning as an aid of their learning; 85.3% of respondent students are using e-learning for updating their subject knowledge and keep track of amendments if any; 86.9% of respondent students are using e-learning as a free-learning tool.
- **Location:** Section 4.4, paragraph introducing Table 7 (`text`, file `parsed/paper.md`)
> “Strongly Agree” & “Agree” are clubbed together to form one positive response i.e., Agree and “Strongly Disagree” and “Disagree” were also combined to get one response from the sample respondents which is “Disagree”. “Neutral” was left as it is.

**Math / Logic Trace:**

For each item, SD+D+N+A+SA = 100.0% and Total(1+2) = SD+D exactly. For BIE12: A(4)=35.3%, SA(5)=15.8%, N(3)=28.8%, so true Total(4+5) = 51.1%, whereas reported Total(4+5) = 79.9% = 28.8 + 35.3 + 15.8 (+28.8 pp). For BIE13: A(4)=36.4%, SA(5)=23.9%, N(3)=25.0%, so true Total(4+5) = 60.3%, whereas reported Total(4+5) = 85.3% = 25.0 + 36.4 + 23.9 (+25.0 pp). For BIE14: A(4)=39.7%, SA(5)=25.5%, N(3)=21.7%, so true Total(4+5) = 65.2%, whereas reported Total(4+5) = 86.9% = 21.7 + 39.7 + 25.5 (+21.7 pp).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_table7_bie_totals.py
```
- **Observed Summary:** Confirmed BIE12 (+28.8 pp), BIE13 (+25.0 pp), and BIE14 (+21.7 pp) reported Total(4+5) equals N(3)+A(4)+SA(5) instead of A(4)+SA(5).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 7 ('Students' Perceptions of E-learning', N = 184), the column Total(4 + 5) is defined in the text as combining 'Agree' (4) and 'Strongly Agree' (5) while leaving 'Neutral' (3) separate. For the first 11 items (PUE1-PEE11), Total(4 + 5) correctly equals A(4) + SA(5). However, for all three Behavioural Intention items (BIE12-BIE14), the reported Total(4 + 5) equals N(3) + A(4) + SA(5): BIE12 reports 79.9% instead of 51.1% (+28.8 pp), BIE13 reports 85.3% instead of 60.3% (+25.0 pp), and BIE14 reports 86.9% instead of 65.2% (+21.7 pp). Section 4.4 repeats these exact inflated figures verbatim in the prose as positive student acceptance/usage rates, materially overstating the study's central conclusion regarding behavioural intention toward e-learning.
  - **Anchor (Section 4.4, paragraph discussing Table 7, `text`, `parsed/paper.md`):**
    > The findings listed in Table 7 shows that 79.9% of respondent students are using e-learning as an aid of their learning; 85.3% of respondent students are using e-learning for updating their subject knowledge and keep track of amendments if any; 86.9% of respondent students are using e-learning as a free-learning tool.
  - **Anchor (Section 4.4, paragraph introducing Table 7, `text`, `parsed/paper.md`):**
    > “Strongly Agree” & “Agree” are clubbed together to form one positive response i.e., Agree and “Strongly Disagree” and “Disagree” were also combined to get one response from the sample respondents which is “Disagree”. “Neutral” was left as it is.
  - **Verification Command (`analysis`):** `python3 verify_table7_bie_totals.py` (exit `0` — Confirmed BIE12 (+28.8 pp), BIE13 (+25.0 pp), and BIE14 (+21.7 pp) reported Total(4+5) equals N(3)+A(4)+SA(5) instead of A(4)+SA(5).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 7 and Section 4.4 prose. All three Behavioural Intention items (BIE12, BIE13, BIE14) report Total(4+5) equal to N(3)+A(4)+SA(5) instead of A(4)+SA(5), inflating agreement by +28.8 pp (79.9% vs 51.1%), +25.0 pp (85.3% vs 60.3%), and +21.7 pp (86.9% vs 65.2%). No footnote or explanation justifies including Neutral responses, and Section 4.4 explicitly states Neutral was left separate and interprets the inflated values as positive usage/agreement rates.
  - **Anchor (Section 4.4, paragraph discussing Table 7, `text`, `parsed/paper.md`):**
    > The findings listed in Table 7 shows that 79.9% of respondent students are using e-learning as an aid of their learning; 85.3% of respondent students are using e-learning for updating their subject knowledge and keep track of amendments if any; 86.9% of respondent students are using e-learning as a free-learning tool.
  - **Verification Command (`analysis`):** `python3 verify_table7_bie_totals.py` (exit `0` — Confirmed BIE12 (+28.8 pp), BIE13 (+25.0 pp), and BIE14 (+21.7 pp) inflation from including Neutral N(3).)

### [HIGH] Table 4 reports mathematically incompatible CFA fit indices (CMIN/DF = 2.041, RMSEA = 0.020, chi-square p = 0.134/0.135 at N = 184) (`tkt_d6754455861e`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Table 4 ('CFA Model-Fit Summary') and Section 4.4, the authors report CMIN/DF = 2.041, RMSEA = 0.020, and chi-square p = 0.134 (0.135 in text) for their second-order CFA model estimated on N = 184 students. Under the exact definition of RMSEA, RMSEA = sqrt(max(0, (CMIN/DF - 1) / (N - 1))) = sqrt(1.041 / 183) = 0.0754 (or 0.0752 using N = 184), which is 3.77 times larger than the reported 0.020 and falls in the paper's own 'mediocre fit' range (0.05-0.10) rather than '<0.05 good fit'. Moreover, for a second-order CFA on 14 observed items with 4 first-order factors and 3 correlated error terms (105 sample moments, ~35 free parameters, df ~ 70), CMIN/DF = 2.041 implies chi-square = 142.87 and p = 6.46e-7, severely rejecting exact model fit. CMIN/DF = 2.041 cannot yield p >= 0.134 for any df >= 2. Additionally, Section 4.4 reports p = 0.135 while Table 4 reports 0.134.

**Evidence Anchors:**
- **Location:** Section 4.4, paragraph discussing Table 4 (`text`, file `parsed/paper.md`)
> Table 4 shows that Chi-square p-value is 0.135 (more than 5%) and CMIN/DF value is 2.041 (less than 3) which reveals that data is suitable for the model fit.
- **Location:** Section 4.4, paragraph discussing Table 4 (`text`, file `parsed/paper.md`)
> two indices of badness i.e., RMSEA = 0.020 (less than 0.10) and SRMR = 0.022 (less than 0.09) reveal that the data fits the model well because lower RMSEA and SRMR value indicates better fit.

**Math / Logic Trace:**

1) RMSEA exact algebraic identity (independent of df): RMSEA = sqrt(max(0, (chi2 - df) / (df * (N - 1)))) = sqrt((chi2/df - 1) / (N - 1)). Plugging CMIN/DF = 2.041 and N = 184 gives sqrt(1.041 / 183) = 0.0754 (0.0752 with denominator N). Reported RMSEA = 0.020 is impossible (would require CMIN/DF = 1 + 0.020^2 * 183 = 1.073). 2) Chi-square p-value: With 14 items (14*15/2 = 105 distinct covariances/variances), 4 first-order factors, 1 second-order factor, and 3 error covariances (e5<->e6, e5<->e7, e10<->e11), there are ~35 estimated parameters and df ~ 70. chi2 = 2.041 * 70 = 142.87 -> p = 6.46e-7. Even at df = 2, chi2 = 4.082 -> p = 0.130 < 0.134. Thus the three reported fit indices (CMIN/DF, RMSEA, chi2 p) cannot all come from the same AMOS model output.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_table4_cfa_fit.py
```
- **Observed Summary:** Confirmed CMIN/DF=2.041 at N=184 implies RMSEA=0.0754 (3.77x reported 0.020) and p=6.46e-7 at df=70 (cannot reach p>=0.134 for any df>=2).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 4 ('CFA Model-Fit Summary') and Section 4.4, the authors report CMIN/DF = 2.041, RMSEA = 0.020, and chi-square p = 0.134 (0.135 in text) for their second-order CFA model estimated on N = 184 students. Under the exact definition of RMSEA, RMSEA = sqrt(max(0, (CMIN/DF - 1) / (N - 1))) = sqrt(1.041 / 183) = 0.0754 (or 0.0752 using N = 184), which is 3.77 times larger than the reported 0.020 and falls in the paper's own 'mediocre fit' range (0.05-0.10) rather than '<0.05 good fit'. Moreover, for a second-order CFA on 14 observed items with 4 first-order factors and 3 correlated error terms (105 sample moments, ~35 free parameters, df ~ 70), CMIN/DF = 2.041 implies chi-square = 142.87 and p = 6.46e-7, severely rejecting exact model fit. CMIN/DF = 2.041 cannot yield p >= 0.134 for any df >= 2. Additionally, Section 4.4 reports p = 0.135 while Table 4 reports 0.134.
  - **Anchor (Section 4.4, paragraph discussing Table 4, `text`, `parsed/paper.md`):**
    > Table 4 shows that Chi-square p-value is 0.135 (more than 5%) and CMIN/DF value is 2.041 (less than 3) which reveals that data is suitable for the model fit.
  - **Anchor (Section 4.4, paragraph discussing Table 4, `text`, `parsed/paper.md`):**
    > two indices of badness i.e., RMSEA = 0.020 (less than 0.10) and SRMR = 0.022 (less than 0.09) reveal that the data fits the model well because lower RMSEA and SRMR value indicates better fit.
  - **Verification Command (`analysis`):** `python3 verify_table4_cfa_fit.py` (exit `0` — Confirmed CMIN/DF=2.041 at N=184 implies RMSEA=0.0754 (3.77x reported 0.020) and p=6.46e-7 at df=70 (cannot reach p>=0.134 for any df>=2).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified using the exact df-independent RMSEA identity and chi-square survival function. At N = 184 and CMIN/DF = 2.041, RMSEA = sqrt((2.041 - 1) / 183) = 0.0754 (0.0752 with denominator N), 3.77x the reported 0.020 and squarely in the authors' own 'mediocre fit' band (0.05-0.10). Moreover, for any df >= 2 (the 14-item second-order CFA with 3 error covariances has df ~ 70), CMIN/DF = 2.041 cannot produce p >= 0.134 (at df = 70, chi2 = 142.87, p = 6.46e-7). No methodological caveat, footnote, or appendix resolves this mathematical impossibility.
  - **Anchor (Section 4.4, paragraph discussing Table 4, `text`, `parsed/paper.md`):**
    > Table 4 shows that Chi-square p-value is 0.135 (more than 5%) and CMIN/DF value is 2.041 (less than 3) which reveals that data is suitable for the model fit.
  - **Verification Command (`analysis`):** `python3 verify_table4_cfa_fit.py` (exit `0` — Confirmed CMIN/DF=2.041 at N=184 implies RMSEA=0.0754 (vs 0.020) and p=6.46e-7 at df=70 (vs 0.134/0.135).)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
