# Audit Report: Knowledge, attitudes, and practices towards COVID-19 among Chinese residents during the rapid rise period of the COVID-19 outbreak: a quick online cross-sectional survey

## Executive Summary

- **Paper ID:** `10_7150_ijbs_45221_b892610016`
- **Status:** `completed`
- **Authors:** Bao‐Liang Zhong, Wei Ping Luo, Hai-Mei Li, Qian-Qian Zhang, Xiao-Ge Liu, Wen-Tian Li, Yi Li
- **Year:** 2020
- **Venue:** International Journal of Biological Sciences
- **Discipline:** Social Sciences
- **DOI:** `10.7150/ijbs.45221`
- **PMCID:** `PMC7098034`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Cross-sectional online convenience survey conducted 27 January-1 February 2020 (recruitment via authors' WeChat/Weibo networks and Hubei local media, no probability sampling); descriptive independent-samples t-tests, one-way ANOVA and chi-square comparisons, multivariable linear regression for the 0-12 COVID-19 knowledge score, and backward-stepwise multivariable binary logistic regression for attitudes and practices. No experimental or quasi-experimental identification strategy and no causal design.
- **Generated At:** 2026-12-18 00:15:21 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 6 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 6 |
| Deterministic Forensics Flags | 117 |
| Flags by Severity | medium: 117 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Results; Measures/Table 1 (12-item questionnaire in text); paper Table 4 (parsed table_3) for attitudes and paper Table 6 (parsed table_5) for practices] (Tables: table_1, table_3, table_5): In this predominantly female, well-educated online sample, respondents showed high COVID-19 knowledge, optimistic attitudes, and cautious preventive practices: mean knowledge score 10.8 of 12 (90% correct), 90.8% agreed COVID-19 would finally be successfully controlled, 97.1% had confidence China can win the battle against COVID-19, 96.4% had not visited a crowded place in recent days, and 98.0% wore a mask when going out.
  > The overall correct rate of the knowledge questionnaire was 90%.
- **`C2`** [Results text; paper Table 2 (parsed table_1, unadjusted knowledge by demographics) and paper Table 3 (parsed table_2, multiple linear regression)] (Tables: table_1, table_2): Lower COVID-19 knowledge scores were independently associated with male sex, younger age, never-married status, lower education, and (versus mental labor) unemployment or being a student in multivariable linear regression.
  > | Gender (male vs. female) | -0.284 | 0.037 | 7.591 | <0.001 |
- **`C3`** [Abstract; Results; paper Table 4 descriptive attitudes by knowledge score (parsed table_3) and paper Table 5 multiple binary logistic regression on attitudes (parsed table_4)] (Tables: table_3, table_4): Higher COVID-19 knowledge scores were associated with lower odds of negative or uncertain attitudes (disagreeing that COVID-19 would be finally controlled, answering 'don't know' to that item, and reporting no confidence China can win) in multivariable binary logistic regression.
  > | COVID-19 knowledge score | 0.82 (0.77, 0.88) | <0.001 |
- **`C4`** [Results text; paper Table 5 multiple binary logistic regression on attitudes (parsed table_4), with descriptive breakdowns in paper Table 4 (parsed table_3)] (Tables: table_3, table_4): Attitudes also varied by demographic characteristics after adjustment: marital status 'others' predicted disagreeing on final success; female sex, younger age, higher education, unemployment, student status and Hubei residence predicted 'don't know' on final success; and higher education predicted reporting no confidence of winning, despite higher education also predicting higher knowledge.
  > | Marital status (others* vs. married) | 2.00 (1.01, 3.96) | 0.046 |
- **`C5`** [Results text; paper Table 6 descriptive practices (parsed table_5) and paper Table 7 multiple binary logistic regression on practices (parsed table_6)] (Tables: table_5, table_6): Riskier practices (going to a crowded place and not wearing a mask when leaving home) were associated with male sex and with selected demographic groups, and higher COVID-19 knowledge scores were associated with lower odds of both risky practices in backward-stepwise binary logistic regression.
  > | COVID-19 knowledge score | 0.90 (0.85, 0.96) | 0.001 |

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_00a46a9187a0` | `table_math` | `MEDIUM` | table:table_5 | coef=1284, se=98.3, stars='none' | \|t\|=13.06, p=0.0000 | Regression cell mismatch in table_5 (, ): coef=1284, se=98.3 implies \|t\|=13.06 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 1284 (98.3)`) |
| `flg_029e648b6af2` | `table_math` | `MEDIUM` | table:table_5 | coef=3683, se=96.7, stars='none' | \|t\|=38.09, p=0.0000 | Regression cell mismatch in table_5 (Place of current residence, ): coef=3683, se=96.7 implies \|t\|=38.09 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Place of current residence []: 3683 (96.7)`) |
| `flg_069f1bd23434` | `table_math` | `MEDIUM` | table:table_5 | coef=3464, se=96.9, stars='none' | \|t\|=35.75, p=0.0000 | Regression cell mismatch in table_5 (, ): coef=3464, se=96.9 implies \|t\|=35.75 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 3464 (96.9)`) |
| `flg_0ae73cb0a72c` | `table_math` | `MEDIUM` | table:table_5 | coef=38, se=1.0, stars='none' | \|t\|=38.00, p=0.0000 | Regression cell mismatch in table_5 (Marital status, ): coef=38, se=1.0 implies \|t\|=38.00 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Marital status []: 38 (1.0)`) |
| `flg_0e21c91e1e1d` | `table_math` | `MEDIUM` | table:table_5 | coef=123, se=4.4, stars='none' | \|t\|=27.95, p=0.0000 | Regression cell mismatch in table_5 (Age-groups (years), Practices, n (%) or mean (standard deviation)): coef=123, se=4.4 implies \|t\|=27.95 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Age-groups (years) [Practices, n (%) or mean (standard deviation)]: 123 (4.4)`) |
| `flg_10e37b0f69be` | `table_math` | `MEDIUM` | table:table_3 | coef=3471, se=97.1, stars='none' | \|t\|=35.75, p=0.0000 | Regression cell mismatch in table_3 (, ): coef=3471, se=97.1 implies \|t\|=35.75 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 3471 (97.1)`) |
| `flg_114aa88a9c45` | `table_math` | `MEDIUM` | table:table_5 | coef=119, se=3.1, stars='none' | \|t\|=38.39, p=0.0000 | Regression cell mismatch in table_5 (Marital status, Practices, n (%) or mean (standard deviation)): coef=119, se=3.1 implies \|t\|=38.39 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Marital status [Practices, n (%) or mean (standard deviation)]: 119 (3.1)`) |
| `flg_150a26bb9820` | `table_math` | `MEDIUM` | table:table_5 | coef=15, se=3.3, stars='none' | \|t\|=4.55, p=0.0000 | Regression cell mismatch in table_5 (, Practices, n (%) or mean (standard deviation)): coef=15, se=3.3 implies \|t\|=4.55 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0002 < 0.1); psych: missing_stars (p_max=0.0002 < 0.05)). (` [Practices, n (%) or mean (standard deviation)]: 15 (3.3)`) |
| `flg_18ed2698380c` | `table_math` | `MEDIUM` | table:table_3 | coef=17, se=1.4, stars='none' | \|t\|=12.14, p=0.0000 | Regression cell mismatch in table_3 (Education, ): coef=17, se=1.4 implies \|t\|=12.14 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Education []: 17 (1.4)`) |
| `flg_1b71606a821f` | `table_math` | `MEDIUM` | table:table_5 | coef=3717, se=96.9, stars='none' | \|t\|=38.36, p=0.0000 | Regression cell mismatch in table_5 (Marital status, ): coef=3717, se=96.9 implies \|t\|=38.36 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Marital status []: 3717 (96.9)`) |
| `flg_1ba3230fe9b7` | `table_math` | `MEDIUM` | table:table_3 | coef=1200, se=98.6, stars='none' | \|t\|=12.17, p=0.0000 | Regression cell mismatch in table_3 (Education, ): coef=1200, se=98.6 implies \|t\|=12.17 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Education []: 1200 (98.6)`) |
| `flg_1c5812f31bd3` | `table_math` | `MEDIUM` | table:table_5 | coef=110, se=3.1, stars='none' | \|t\|=35.48, p=0.0000 | Regression cell mismatch in table_5 (, Practices, n (%) or mean (standard deviation)): coef=110, se=3.1 implies \|t\|=35.48 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` [Practices, n (%) or mean (standard deviation)]: 110 (3.1)`) |
| `flg_20f5e007e389` | `table_math` | `MEDIUM` | table:table_5 | coef=2625, se=95.7, stars='none' | \|t\|=27.43, p=0.0000 | Regression cell mismatch in table_5 (, ): coef=2625, se=95.7 implies \|t\|=27.43 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 2625 (95.7)`) |
| `flg_224856953b43` | `table_math` | `MEDIUM` | table:table_5 | coef=125, se=4.0, stars='none' | \|t\|=31.25, p=0.0000 | Regression cell mismatch in table_5 (, Practices, n (%) or mean (standard deviation)): coef=125, se=4.0 implies \|t\|=31.25 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` [Practices, n (%) or mean (standard deviation)]: 125 (4.0)`) |
| `flg_230e24016ebc` | `table_math` | `MEDIUM` | table:table_5 | coef=98, se=3.5, stars='none' | \|t\|=28.00, p=0.0000 | Regression cell mismatch in table_5 (Age-groups (years), ): coef=98, se=3.5 implies \|t\|=28.00 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Age-groups (years) []: 98 (3.5)`) |
| `flg_25aaad9ccb36` | `table_math` | `MEDIUM` | table:table_5 | coef=2723, se=96.5, stars='none' | \|t\|=28.22, p=0.0000 | Regression cell mismatch in table_5 (Age-groups (years), ): coef=2723, se=96.5 implies \|t\|=28.22 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Age-groups (years) []: 2723 (96.5)`) |
| `flg_27365f8196a7` | `table_math` | `MEDIUM` | table:table_3 | coef=2540, se=90.0, stars='none' | \|t\|=28.22, p=0.0000 | Regression cell mismatch in table_3 (Age-group (years), Attitudes, n (%) or mean (standard deviation)): coef=2540, se=90.0 implies \|t\|=28.22 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Age-group (years) [Attitudes, n (%) or mean (standard deviation)]: 2540 (90.0)`) |
| `flg_29348689a111` | `table_math` | `MEDIUM` | table:table_5 | coef=127, se=3.3, stars='none' | \|t\|=38.48, p=0.0000 | Regression cell mismatch in table_5 (Place of current residence, Practices, n (%) or mean (standard deviation)): coef=127, se=3.3 implies \|t\|=38.48 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Place of current residence [Practices, n (%) or mean (standard deviation)]: 127 (3.3)`) |
| `flg_2e0c5bf55f20` | `table_math` | `MEDIUM` | table:table_3 | coef=37, se=3.1, stars='none' | \|t\|=11.94, p=0.0000 | Regression cell mismatch in table_3 (Occupation, ): coef=37, se=3.1 implies \|t\|=11.94 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Occupation []: 37 (3.1)`) |
| `flg_2ec7bb9c2469` | `table_math` | `MEDIUM` | table:table_3 | coef=103, se=2.9, stars='none' | \|t\|=35.52, p=0.0000 | Regression cell mismatch in table_3 (, ): coef=103, se=2.9 implies \|t\|=35.52 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 103 (2.9)`) |
| `flg_30ac3887773d` | `table_math` | `MEDIUM` | table:table_3 | coef=3249, se=90.9, stars='none' | \|t\|=35.74, p=0.0000 | Regression cell mismatch in table_3 (, Attitudes, n (%) or mean (standard deviation)): coef=3249, se=90.9 implies \|t\|=35.74 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` [Attitudes, n (%) or mean (standard deviation)]: 3249 (90.9)`) |
| `flg_35d0c5c12c31` | `table_math` | `MEDIUM` | table:table_3 | coef=2938, se=96.5, stars='none' | \|t\|=30.45, p=0.0000 | Regression cell mismatch in table_3 (, ): coef=2938, se=96.5 implies \|t\|=30.45 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 2938 (96.5)`) |
| `flg_36d2521e4965` | `table_math` | `MEDIUM` | table:table_3 | coef=3695, se=97.0, stars='none' | \|t\|=38.09, p=0.0000 | Regression cell mismatch in table_3 (Place of current, ): coef=3695, se=97.0 implies \|t\|=38.09 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Place of current []: 3695 (97.0)`) |
| `flg_3b18fb2c0e99` | `table_math` | `MEDIUM` | table:table_3 | coef=85, se=3.0, stars='none' | \|t\|=28.33, p=0.0000 | Regression cell mismatch in table_3 (Age-group (years), ): coef=85, se=3.0 implies \|t\|=28.33 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Age-group (years) []: 85 (3.0)`) |
| `flg_3d2a28704b6b` | `table_math` | `MEDIUM` | table:table_5 | coef=2698, se=95.6, stars='none' | \|t\|=28.22, p=0.0000 | Regression cell mismatch in table_5 (Age-groups (years), ): coef=2698, se=95.6 implies \|t\|=28.22 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Age-groups (years) []: 2698 (95.6)`) |
| `flg_3fcba35e1ab2` | `table_math` | `MEDIUM` | table:table_3 | coef=1223, se=91.0, stars='none' | \|t\|=13.44, p=0.0000 | Regression cell mismatch in table_3 (, Attitudes, n (%) or mean (standard deviation)): coef=1223, se=91.0 implies \|t\|=13.44 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` [Attitudes, n (%) or mean (standard deviation)]: 1223 (91.0)`) |
| `flg_43c0e183b69d` | `table_math` | `MEDIUM` | table:table_3 | coef=2650, se=96.6, stars='none' | \|t\|=27.43, p=0.0000 | Regression cell mismatch in table_3 (, ): coef=2650, se=96.6 implies \|t\|=27.43 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 2650 (96.6)`) |
| `flg_46644a526a5f` | `table_math` | `MEDIUM` | table:table_5 | coef=35, se=2.6, stars='none' | \|t\|=13.46, p=0.0000 | Regression cell mismatch in table_5 (, Practices, n (%) or mean (standard deviation)): coef=35, se=2.6 implies \|t\|=13.46 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` [Practices, n (%) or mean (standard deviation)]: 35 (2.6)`) |
| `flg_473907eb4218` | `table_math` | `MEDIUM` | table:table_5 | coef=3541, se=99.1, stars='none' | \|t\|=35.73, p=0.0000 | Regression cell mismatch in table_5 (, ): coef=3541, se=99.1 implies \|t\|=35.73 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 3541 (99.1)`) |
| `flg_4865f893c6f5` | `table_math` | `MEDIUM` | table:table_5 | coef=2993, se=98.4, stars='none' | \|t\|=30.42, p=0.0000 | Regression cell mismatch in table_5 (, ): coef=2993, se=98.4 implies \|t\|=30.42 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 2993 (98.4)`) |
| `flg_4dd46ad55af6` | `table_math` | `MEDIUM` | table:table_5 | coef=106, se=3.5, stars='none' | \|t\|=30.29, p=0.0000 | Regression cell mismatch in table_5 (, Practices, n (%) or mean (standard deviation)): coef=106, se=3.5 implies \|t\|=30.29 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` [Practices, n (%) or mean (standard deviation)]: 106 (3.5)`) |
| `flg_52f00017fe72` | `table_math` | `MEDIUM` | table:table_5 | coef=1171, se=98.3, stars='none' | \|t\|=11.91, p=0.0000 | Regression cell mismatch in table_5 (Occupation, ): coef=1171, se=98.3 implies \|t\|=11.91 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Occupation []: 1171 (98.3)`) |
| `flg_539d4ee30d9b` | `table_math` | `MEDIUM` | table:table_3 | coef=388, se=86.0, stars='none' | \|t\|=4.51, p=0.0000 | Regression cell mismatch in table_3 (, Attitudes, n (%) or mean (standard deviation)): coef=388, se=86.0 implies \|t\|=4.51 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0001 < 0.1); psych: missing_stars (p_max=0.0001 < 0.05)). (` [Attitudes, n (%) or mean (standard deviation)]: 388 (86.0)`) |
| `flg_548c9a527327` | `table_math` | `MEDIUM` | table:table_5 | coef=53, se=3.8, stars='none' | \|t\|=13.95, p=0.0000 | Regression cell mismatch in table_5 (, ): coef=53, se=3.8 implies \|t\|=13.95 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 53 (3.8)`) |
| `flg_55797cefb3c2` | `table_math` | `MEDIUM` | table:table_5 | coef=2937, se=96.5, stars='none' | \|t\|=30.44, p=0.0000 | Regression cell mismatch in table_5 (, ): coef=2937, se=96.5 implies \|t\|=30.44 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 2937 (96.5)`) |
| `flg_55c24065c19e` | `table_math` | `MEDIUM` | table:table_5 | coef=115, se=3.0, stars='none' | \|t\|=38.33, p=0.0000 | Regression cell mismatch in table_5 (, Practices, n (%) or mean (standard deviation)): coef=115, se=3.0 implies \|t\|=38.33 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` [Practices, n (%) or mean (standard deviation)]: 115 (3.0)`) |
| `flg_593beacea1bc` | `table_math` | `MEDIUM` | table:table_3 | coef=2295, se=96.9, stars='none' | \|t\|=23.68, p=0.0000 | Regression cell mismatch in table_3 (Gender, ): coef=2295, se=96.9 implies \|t\|=23.68 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Gender []: 2295 (96.9)`) |
| `flg_5b2bdd8d3a21` | `table_math` | `MEDIUM` | table:table_5 | coef=19, se=3.7, stars='none' | \|t\|=5.14, p=0.0000 | Regression cell mismatch in table_5 (, Practices, n (%) or mean (standard deviation)): coef=19, se=3.7 implies \|t\|=5.14 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` [Practices, n (%) or mean (standard deviation)]: 19 (3.7)`) |
| `flg_5e09e37ce796` | `table_math` | `MEDIUM` | table:table_5 | coef=14, se=4.2, stars='none' | \|t\|=3.33, p=0.0009 | Regression cell mismatch in table_5 (, Practices, n (%) or mean (standard deviation)): coef=14, se=4.2 implies \|t\|=3.33 (p=0.0009), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0034 < 0.1); psych: missing_stars (p_max=0.0034 < 0.05)). (` [Practices, n (%) or mean (standard deviation)]: 14 (4.2)`) |
| `flg_5e3110bd0e5a` | `table_math` | `MEDIUM` | table:table_5 | coef=22, se=1.7, stars='none' | \|t\|=12.94, p=0.0000 | Regression cell mismatch in table_5 (, ): coef=22, se=1.7 implies \|t\|=12.94 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 22 (1.7)`) |
| `flg_5eba7a2ba1d5` | `table_math` | `MEDIUM` | table:table_5 | coef=143, se=3.1, stars='none' | \|t\|=46.13, p=0.0000 | Regression cell mismatch in table_5 (, Practices, n (%) or mean (standard deviation)): coef=143, se=3.1 implies \|t\|=46.13 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` [Practices, n (%) or mean (standard deviation)]: 143 (3.1)`) |
| `flg_6033a1d31cfa` | `table_math` | `MEDIUM` | table:table_3 | coef=115, se=3.0, stars='none' | \|t\|=38.33, p=0.0000 | Regression cell mismatch in table_3 (Place of current, ): coef=115, se=3.0 implies \|t\|=38.33 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Place of current []: 115 (3.0)`) |
| `flg_612498df6e17` | `table_math` | `MEDIUM` | table:table_3 | coef=3507, se=91.4, stars='none' | \|t\|=38.37, p=0.0000 | Regression cell mismatch in table_3 (Marital status, Attitudes, n (%) or mean (standard deviation)): coef=3507, se=91.4 implies \|t\|=38.37 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Marital status [Attitudes, n (%) or mean (standard deviation)]: 3507 (91.4)`) |
| `flg_6154a7031cf1` | `table_math` | `MEDIUM` | table:table_5 | coef=1262, se=96.6, stars='none' | \|t\|=13.06, p=0.0000 | Regression cell mismatch in table_5 (, ): coef=1262, se=96.6 implies \|t\|=13.06 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 1262 (96.6)`) |
| `flg_61e838c040ab` | `table_math` | `MEDIUM` | table:table_5 | coef=436, se=96.7, stars='none' | \|t\|=4.51, p=0.0000 | Regression cell mismatch in table_5 (, ): coef=436, se=96.7 implies \|t\|=4.51 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0001 < 0.1); psych: missing_stars (p_max=0.0001 < 0.05)). (` []: 436 (96.7)`) |
| `flg_64d4b49e1ccc` | `table_math` | `MEDIUM` | table:table_3 | coef=1185, se=90.7, stars='none' | \|t\|=13.07, p=0.0000 | Regression cell mismatch in table_3 (, Attitudes, n (%) or mean (standard deviation)): coef=1185, se=90.7 implies \|t\|=13.07 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` [Attitudes, n (%) or mean (standard deviation)]: 1185 (90.7)`) |
| `flg_64f65c9396a5` | `table_math` | `MEDIUM` | table:table_3 | coef=32, se=2.5, stars='none' | \|t\|=12.80, p=0.0000 | Regression cell mismatch in table_3 (, ): coef=32, se=2.5 implies \|t\|=12.80 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 32 (2.5)`) |
| `flg_68a661b735d7` | `table_math` | `MEDIUM` | table:table_5 | coef=50, se=1.6, stars='none' | \|t\|=31.25, p=0.0000 | Regression cell mismatch in table_5 (, ): coef=50, se=1.6 implies \|t\|=31.25 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 50 (1.6)`) |
| `flg_69ca59638f49` | `table_math` | `MEDIUM` | table:table_5 | coef=1150, se=94.5, stars='none' | \|t\|=12.17, p=0.0000 | Regression cell mismatch in table_5 (Education, ): coef=1150, se=94.5 implies \|t\|=12.17 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Education []: 1150 (94.5)`) |
| `flg_6f6f76c58a9a` | `table_math` | `MEDIUM` | table:table_5 | coef=109, se=4.6, stars='none' | \|t\|=23.70, p=0.0000 | Regression cell mismatch in table_5 (Gender, Practices, n (%) or mean (standard deviation)): coef=109, se=4.6 implies \|t\|=23.70 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Gender [Practices, n (%) or mean (standard deviation)]: 109 (4.6)`) |
| `flg_6f73b126b32b` | `table_math` | `MEDIUM` | table:table_3 | coef=4086, se=90.0, stars='none' | \|t\|=45.40, p=0.0000 | Regression cell mismatch in table_3 (, Attitudes, n (%) or mean (standard deviation)): coef=4086, se=90.0 implies \|t\|=45.40 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` [Attitudes, n (%) or mean (standard deviation)]: 4086 (90.0)`) |
| `flg_71279213aeaf` | `table_math` | `MEDIUM` | table:table_3 | coef=18, se=4.0, stars='none' | \|t\|=4.50, p=0.0000 | Regression cell mismatch in table_3 (, ): coef=18, se=4.0 implies \|t\|=4.50 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0002 < 0.1); psych: missing_stars (p_max=0.0002 < 0.05)). (` []: 18 (4.0)`) |
| `flg_75d362522ae1` | `table_math` | `MEDIUM` | table:table_3 | coef=1361, se=98.1, stars='none' | \|t\|=13.87, p=0.0000 | Regression cell mismatch in table_3 (, ): coef=1361, se=98.1 implies \|t\|=13.87 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 1361 (98.1)`) |
| `flg_7a12cf3d82ad` | `table_math` | `MEDIUM` | table:table_5 | coef=2654, se=96.7, stars='none' | \|t\|=27.45, p=0.0000 | Regression cell mismatch in table_5 (, ): coef=2654, se=96.7 implies \|t\|=27.45 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 2654 (96.7)`) |
| `flg_7fe0890306db` | `table_math` | `MEDIUM` | table:table_3 | coef=3430, se=90.0, stars='none' | \|t\|=38.11, p=0.0000 | Regression cell mismatch in table_3 (Place of current, Attitudes, n (%) or mean (standard deviation)): coef=3430, se=90.0 implies \|t\|=38.11 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Place of current [Attitudes, n (%) or mean (standard deviation)]: 3430 (90.0)`) |
| `flg_838a0e143866` | `table_math` | `MEDIUM` | table:table_5 | coef=51, se=4.3, stars='none' | \|t\|=11.86, p=0.0000 | Regression cell mismatch in table_5 (Occupation, Practices, n (%) or mean (standard deviation)): coef=51, se=4.3 implies \|t\|=11.86 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Occupation [Practices, n (%) or mean (standard deviation)]: 51 (4.3)`) |
| `flg_858f1e32fed0` | `table_math` | `MEDIUM` | table:table_5 | coef=2975, se=96.0, stars='none' | \|t\|=30.99, p=0.0000 | Regression cell mismatch in table_5 (, ): coef=2975, se=96.0 implies \|t\|=30.99 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 2975 (96.0)`) |
| `flg_86a138f705d9` | `table_math` | `MEDIUM` | table:table_3 | coef=433, se=96.0, stars='none' | \|t\|=4.51, p=0.0000 | Regression cell mismatch in table_3 (, ): coef=433, se=96.0 implies \|t\|=4.51 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0001 < 0.1); psych: missing_stars (p_max=0.0001 < 0.05)). (` []: 433 (96.0)`) |
| `flg_880f991db464` | `table_math` | `MEDIUM` | table:table_5 | coef=3825, se=98.6, stars='none' | \|t\|=38.79, p=0.0000 | Regression cell mismatch in table_5 (, ): coef=3825, se=98.6 implies \|t\|=38.79 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 3825 (98.6)`) |
| `flg_89855675a23f` | `table_math` | `MEDIUM` | table:table_3 | coef=4418, se=97.3, stars='none' | \|t\|=45.41, p=0.0000 | Regression cell mismatch in table_3 (, ): coef=4418, se=97.3 implies \|t\|=45.41 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 4418 (97.3)`) |
| `flg_8b45389881c9` | `table_math` | `MEDIUM` | table:table_5 | coef=442, se=98.0, stars='none' | \|t\|=4.51, p=0.0000 | Regression cell mismatch in table_5 (, ): coef=442, se=98.0 implies \|t\|=4.51 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0001 < 0.1); psych: missing_stars (p_max=0.0001 < 0.05)). (` []: 442 (98.0)`) |
| `flg_8c7786684a10` | `table_math` | `MEDIUM` | table:table_3 | coef=1274, se=97.5, stars='none' | \|t\|=13.07, p=0.0000 | Regression cell mismatch in table_3 (, ): coef=1274, se=97.5 implies \|t\|=13.07 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 1274 (97.5)`) |
| `flg_8ced69bed2c2` | `table_math` | `MEDIUM` | table:table_3 | coef=1301, se=96.8, stars='none' | \|t\|=13.44, p=0.0000 | Regression cell mismatch in table_3 (, ): coef=1301, se=96.8 implies \|t\|=13.44 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 1301 (96.8)`) |
| `flg_96e2f0b46600` | `table_math` | `MEDIUM` | table:table_5 | coef=119, se=4.3, stars='none' | \|t\|=27.67, p=0.0000 | Regression cell mismatch in table_5 (, Practices, n (%) or mean (standard deviation)): coef=119, se=4.3 implies \|t\|=27.67 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` [Practices, n (%) or mean (standard deviation)]: 119 (4.3)`) |
| `flg_9cc1ae293fff` | `table_math` | `MEDIUM` | table:table_3 | coef=9, se=1.7, stars='none' | \|t\|=5.29, p=0.0000 | Regression cell mismatch in table_3 (, ): coef=9, se=1.7 implies \|t\|=5.29 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 9 (1.7)`) |
| `flg_9fd0320e4cdc` | `table_math` | `MEDIUM` | table:table_3 | coef=293, se=88.8, stars='none' | \|t\|=3.30, p=0.0010 | Regression cell mismatch in table_3 (, Attitudes, n (%) or mean (standard deviation)): coef=293, se=88.8 implies \|t\|=3.30 (p=0.0010), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0026 < 0.1); psych: missing_stars (p_max=0.0026 < 0.05)). (` [Attitudes, n (%) or mean (standard deviation)]: 293 (88.8)`) |
| `flg_a064f1965756` | `table_math` | `MEDIUM` | table:table_3 | coef=3018, se=97.4, stars='none' | \|t\|=30.99, p=0.0000 | Regression cell mismatch in table_3 (residence, ): coef=3018, se=97.4 implies \|t\|=30.99 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`residence []: 3018 (97.4)`) |
| `flg_a139d81d200e` | `table_math` | `MEDIUM` | table:table_5 | coef=3011, se=97.1, stars='none' | \|t\|=31.01, p=0.0000 | Regression cell mismatch in table_5 (, ): coef=3011, se=97.1 implies \|t\|=31.01 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 3011 (97.1)`) |
| `flg_a72d8b4c047b` | `table_math` | `MEDIUM` | table:table_5 | coef=1177, se=96.7, stars='none' | \|t\|=12.17, p=0.0000 | Regression cell mismatch in table_5 (Education, ): coef=1177, se=96.7 implies \|t\|=12.17 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Education []: 1177 (96.7)`) |
| `flg_abc05e582c23` | `table_math` | `MEDIUM` | table:table_5 | coef=44, se=3.4, stars='none' | \|t\|=12.94, p=0.0000 | Regression cell mismatch in table_5 (, Practices, n (%) or mean (standard deviation)): coef=44, se=3.4 implies \|t\|=12.94 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` [Practices, n (%) or mean (standard deviation)]: 44 (3.4)`) |
| `flg_b27026d048cc` | `table_math` | `MEDIUM` | table:table_3 | coef=26, se=1.9, stars='none' | \|t\|=13.68, p=0.0000 | Regression cell mismatch in table_3 (, ): coef=26, se=1.9 implies \|t\|=13.68 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 26 (1.9)`) |
| `flg_b5a5da3cefef` | `table_math` | `MEDIUM` | table:table_3 | coef=105, se=3.5, stars='none' | \|t\|=30.00, p=0.0000 | Regression cell mismatch in table_3 (, ): coef=105, se=3.5 implies \|t\|=30.00 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 105 (3.5)`) |
| `flg_b8670b96db0f` | `table_math` | `MEDIUM` | table:table_3 | coef=124, se=2.7, stars='none' | \|t\|=45.93, p=0.0000 | Regression cell mismatch in table_3 (, ): coef=124, se=2.7 implies \|t\|=45.93 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 124 (2.7)`) |
| `flg_b93f22cf3477` | `table_math` | `MEDIUM` | table:table_5 | coef=90, se=3.3, stars='none' | \|t\|=27.27, p=0.0000 | Regression cell mismatch in table_5 (, ): coef=90, se=3.3 implies \|t\|=27.27 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 90 (3.3)`) |
| `flg_b952e104ab5a` | `table_math` | `MEDIUM` | table:table_3 | coef=1078, se=90.5, stars='none' | \|t\|=11.91, p=0.0000 | Regression cell mismatch in table_3 (Occupation, Attitudes, n (%) or mean (standard deviation)): coef=1078, se=90.5 implies \|t\|=11.91 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Occupation [Attitudes, n (%) or mean (standard deviation)]: 1078 (90.5)`) |
| `flg_badaeb87521a` | `table_math` | `MEDIUM` | table:table_3 | coef=73, se=3.1, stars='none' | \|t\|=23.55, p=0.0000 | Regression cell mismatch in table_3 (Gender, ): coef=73, se=3.1 implies \|t\|=23.55 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Gender []: 73 (3.1)`) |
| `flg_bc4b7ab73134` | `table_math` | `MEDIUM` | table:table_5 | coef=9, se=2.0, stars='none' | \|t\|=4.50, p=0.0000 | Regression cell mismatch in table_5 (, ): coef=9, se=2.0 implies \|t\|=4.50 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0003 < 0.1); psych: missing_stars (p_max=0.0003 < 0.05)). (` []: 9 (2.0)`) |
| `flg_bcc3219c4e42` | `table_math` | `MEDIUM` | table:table_5 | coef=1316, se=94.9, stars='none' | \|t\|=13.87, p=0.0000 | Regression cell mismatch in table_5 (, ): coef=1316, se=94.9 implies \|t\|=13.87 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 1316 (94.9)`) |
| `flg_bec4b502fe6d` | `table_math` | `MEDIUM` | table:table_3 | coef=2753, se=90.5, stars='none' | \|t\|=30.42, p=0.0000 | Regression cell mismatch in table_3 (, Attitudes, n (%) or mean (standard deviation)): coef=2753, se=90.5 implies \|t\|=30.42 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` [Attitudes, n (%) or mean (standard deviation)]: 2753 (90.5)`) |
| `flg_bfdd238d665b` | `table_math` | `MEDIUM` | table:table_3 | coef=10.8, se=1.5, stars='none' | \|t\|=7.20, p=0.0000 | Regression cell mismatch in table_3 (COVID-19, ): coef=10.8, se=1.5 implies \|t\|=7.20 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`COVID-19 []: 10.8 (1.5)`) |
| `flg_c3600ea7e42a` | `table_math` | `MEDIUM` | table:table_5 | coef=33, se=0.9, stars='none' | \|t\|=36.67, p=0.0000 | Regression cell mismatch in table_5 (, ): coef=33, se=0.9 implies \|t\|=36.67 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 33 (0.9)`) |
| `flg_c3fc5cf2002c` | `table_math` | `MEDIUM` | table:table_5 | coef=71, se=5.1, stars='none' | \|t\|=13.92, p=0.0000 | Regression cell mismatch in table_5 (, Practices, n (%) or mean (standard deviation)): coef=71, se=5.1 implies \|t\|=13.92 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` [Practices, n (%) or mean (standard deviation)]: 71 (5.1)`) |
| `flg_c88b1a9e7af4` | `table_math` | `MEDIUM` | table:table_3 | coef=482, se=93.6, stars='none' | \|t\|=5.15, p=0.0000 | Regression cell mismatch in table_3 (, Attitudes, n (%) or mean (standard deviation)): coef=482, se=93.6 implies \|t\|=5.15 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` [Attitudes, n (%) or mean (standard deviation)]: 482 (93.6)`) |
| `flg_c89bb45cbf86` | `table_math` | `MEDIUM` | table:table_5 | coef=10.8, se=1.5, stars='none' | \|t\|=7.20, p=0.0000 | Regression cell mismatch in table_5 (COVID-19 knowledge score, ): coef=10.8, se=1.5 implies \|t\|=7.20 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`COVID-19 knowledge score []: 10.8 (1.5)`) |
| `flg_c997354ca72f` | `table_math` | `MEDIUM` | table:table_3 | coef=319, se=96.7, stars='none' | \|t\|=3.30, p=0.0010 | Regression cell mismatch in table_3 (, ): coef=319, se=96.7 implies \|t\|=3.30 (p=0.0010), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0026 < 0.1); psych: missing_stars (p_max=0.0026 < 0.05)). (` []: 319 (96.7)`) |
| `flg_c9cb2fa6d286` | `table_math` | `MEDIUM` | table:table_3 | coef=82, se=2.6, stars='none' | \|t\|=31.54, p=0.0000 | Regression cell mismatch in table_3 (residence, ): coef=82, se=2.6 implies \|t\|=31.54 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`residence []: 82 (2.6)`) |
| `flg_ca586980bc27` | `table_math` | `MEDIUM` | table:table_5 | coef=508, se=98.6, stars='none' | \|t\|=5.15, p=0.0000 | Regression cell mismatch in table_5 (, ): coef=508, se=98.6 implies \|t\|=5.15 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 508 (98.6)`) |
| `flg_cc0a9c58d053` | `table_math` | `MEDIUM` | table:table_3 | coef=92, se=2.4, stars='none' | \|t\|=38.33, p=0.0000 | Regression cell mismatch in table_3 (Marital status, ): coef=92, se=2.4 implies \|t\|=38.33 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Marital status []: 92 (2.4)`) |
| `flg_cfeacfea7181` | `table_math` | `MEDIUM` | table:table_3 | coef=506, se=98.3, stars='none' | \|t\|=5.15, p=0.0000 | Regression cell mismatch in table_3 (, ): coef=506, se=98.3 implies \|t\|=5.15 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 506 (98.3)`) |
| `flg_d18052317349` | `table_math` | `MEDIUM` | table:table_5 | coef=20, se=1.7, stars='none' | \|t\|=11.76, p=0.0000 | Regression cell mismatch in table_5 (Occupation, ): coef=20, se=1.7 implies \|t\|=11.76 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Occupation []: 20 (1.7)`) |
| `flg_d1f62de9bc15` | `table_math` | `MEDIUM` | table:table_5 | coef=3761, se=98.7, stars='none' | \|t\|=38.11, p=0.0000 | Regression cell mismatch in table_5 (Place of current residence, ): coef=3761, se=98.7 implies \|t\|=38.11 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Place of current residence []: 3761 (98.7)`) |
| `flg_d49c88e8805b` | `table_math` | `MEDIUM` | table:table_3 | coef=2841, se=91.6, stars='none' | \|t\|=31.02, p=0.0000 | Regression cell mismatch in table_3 (residence, Attitudes, n (%) or mean (standard deviation)): coef=2841, se=91.6 implies \|t\|=31.02 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`residence [Attitudes, n (%) or mean (standard deviation)]: 2841 (91.6)`) |
| `flg_d9b375dbbe69` | `table_math` | `MEDIUM` | table:table_3 | coef=2736, se=97.0, stars='none' | \|t\|=28.21, p=0.0000 | Regression cell mismatch in table_3 (Age-group (years), ): coef=2736, se=97.0 implies \|t\|=28.21 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Age-group (years) []: 2736 (97.0)`) |
| `flg_dbfddb851c83` | `table_math` | `MEDIUM` | table:table_5 | coef=1318, se=98.1, stars='none' | \|t\|=13.44, p=0.0000 | Regression cell mismatch in table_5 (, ): coef=1318, se=98.1 implies \|t\|=13.44 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 1318 (98.1)`) |
| `flg_dddb65aa4a09` | `table_math` | `MEDIUM` | table:table_5 | coef=67, se=5.5, stars='none' | \|t\|=12.18, p=0.0000 | Regression cell mismatch in table_5 (Education, Practices, n (%) or mean (standard deviation)): coef=67, se=5.5 implies \|t\|=12.18 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Education [Practices, n (%) or mean (standard deviation)]: 67 (5.5)`) |
| `flg_e11de2b39677` | `table_math` | `MEDIUM` | table:table_3 | coef=116, se=3.0, stars='none' | \|t\|=38.67, p=0.0000 | Regression cell mismatch in table_3 (, ): coef=116, se=3.0 implies \|t\|=38.67 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 116 (3.0)`) |
| `flg_e2bb9f279978` | `table_math` | `MEDIUM` | table:table_5 | coef=320, se=97.0, stars='none' | \|t\|=3.30, p=0.0010 | Regression cell mismatch in table_5 (, ): coef=320, se=97.0 implies \|t\|=3.30 (p=0.0010), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0026 < 0.1); psych: missing_stars (p_max=0.0026 < 0.05)). (` []: 320 (97.0)`) |
| `flg_e353eb7460f9` | `table_math` | `MEDIUM` | table:table_5 | coef=4476, se=98.5, stars='none' | \|t\|=45.44, p=0.0000 | Regression cell mismatch in table_5 (, ): coef=4476, se=98.5 implies \|t\|=45.44 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 4476 (98.5)`) |
| `flg_e45c616a5a0f` | `table_math` | `MEDIUM` | table:table_3 | coef=1154, se=96.9, stars='none' | \|t\|=11.91, p=0.0000 | Regression cell mismatch in table_3 (Occupation, ): coef=1154, se=96.9 implies \|t\|=11.91 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Occupation []: 1154 (96.9)`) |
| `flg_e85f5cbed477` | `table_math` | `MEDIUM` | table:table_3 | coef=2185, se=92.3, stars='none' | \|t\|=23.67, p=0.0000 | Regression cell mismatch in table_3 (Gender, Attitudes, n (%) or mean (standard deviation)): coef=2185, se=92.3 implies \|t\|=23.67 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Gender [Attitudes, n (%) or mean (standard deviation)]: 2185 (92.3)`) |
| `flg_e897c5246e27` | `table_math` | `MEDIUM` | table:table_3 | coef=94, se=3.4, stars='none' | \|t\|=27.65, p=0.0000 | Regression cell mismatch in table_3 (, ): coef=94, se=3.4 implies \|t\|=27.65 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 94 (3.4)`) |
| `flg_ead7db1eb799` | `table_math` | `MEDIUM` | table:table_5 | coef=72, se=3.0, stars='none' | \|t\|=24.00, p=0.0000 | Regression cell mismatch in table_5 (Gender, ): coef=72, se=3.0 implies \|t\|=24.00 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Gender []: 72 (3.0)`) |
| `flg_eb931d4aca44` | `table_math` | `MEDIUM` | table:table_3 | coef=1110, se=91.2, stars='none' | \|t\|=12.17, p=0.0000 | Regression cell mismatch in table_3 (Education, Attitudes, n (%) or mean (standard deviation)): coef=1110, se=91.2 implies \|t\|=12.17 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Education [Attitudes, n (%) or mean (standard deviation)]: 1110 (91.2)`) |
| `flg_ebc1d4f1fcfa` | `table_math` | `MEDIUM` | table:table_3 | coef=3744, se=97.6, stars='none' | \|t\|=38.36, p=0.0000 | Regression cell mismatch in table_3 (Marital status, ): coef=3744, se=97.6 implies \|t\|=38.36 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Marital status []: 3744 (97.6)`) |
| `flg_ec76ecb4b419` | `table_math` | `MEDIUM` | table:table_3 | coef=10.8, se=1.5, stars='none' | \|t\|=7.20, p=0.0000 | Regression cell mismatch in table_3 (COVID-19, Attitudes, n (%) or mean (standard deviation)): coef=10.8, se=1.5 implies \|t\|=7.20 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`COVID-19 [Attitudes, n (%) or mean (standard deviation)]: 10.8 (1.5)`) |
| `flg_ece257cc2e2e` | `table_math` | `MEDIUM` | table:table_3 | coef=1271, se=91.6, stars='none' | \|t\|=13.88, p=0.0000 | Regression cell mismatch in table_3 (, Attitudes, n (%) or mean (standard deviation)): coef=1271, se=91.6 implies \|t\|=13.88 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` [Attitudes, n (%) or mean (standard deviation)]: 1271 (91.6)`) |
| `flg_f020b3c57de0` | `table_math` | `MEDIUM` | table:table_3 | coef=3534, se=91.1, stars='none' | \|t\|=38.79, p=0.0000 | Regression cell mismatch in table_3 (, Attitudes, n (%) or mean (standard deviation)): coef=3534, se=91.1 implies \|t\|=38.79 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` [Attitudes, n (%) or mean (standard deviation)]: 3534 (91.1)`) |
| `flg_f2e92c012c68` | `table_math` | `MEDIUM` | table:table_3 | coef=3765, se=97.0, stars='none' | \|t\|=38.81, p=0.0000 | Regression cell mismatch in table_3 (, ): coef=3765, se=97.0 implies \|t\|=38.81 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 3765 (97.0)`) |
| `flg_f3583f8d4f50` | `table_math` | `MEDIUM` | table:table_5 | coef=40, se=3.3, stars='none' | \|t\|=12.12, p=0.0000 | Regression cell mismatch in table_5 (Education, ): coef=40, se=3.3 implies \|t\|=12.12 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Education []: 40 (3.3)`) |
| `flg_f429d486c55a` | `table_math` | `MEDIUM` | table:table_3 | coef=2471, se=90.1, stars='none' | \|t\|=27.43, p=0.0000 | Regression cell mismatch in table_3 (, Attitudes, n (%) or mean (standard deviation)): coef=2471, se=90.1 implies \|t\|=27.43 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` [Attitudes, n (%) or mean (standard deviation)]: 2471 (90.1)`) |
| `flg_f43045cac9a7` | `table_math` | `MEDIUM` | table:table_5 | coef=1334, se=96.2, stars='none' | \|t\|=13.87, p=0.0000 | Regression cell mismatch in table_5 (, ): coef=1334, se=96.2 implies \|t\|=13.87 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (` []: 1334 (96.2)`) |
| `flg_f465d94c3626` | `table_math` | `MEDIUM` | table:table_5 | coef=3798, se=99.0, stars='none' | \|t\|=38.36, p=0.0000 | Regression cell mismatch in table_5 (Marital status, ): coef=3798, se=99.0 implies \|t\|=38.36 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Marital status []: 3798 (99.0)`) |
| `flg_f4793b0de2c4` | `table_math` | `MEDIUM` | table:table_5 | coef=2296, se=97.0, stars='none' | \|t\|=23.67, p=0.0000 | Regression cell mismatch in table_5 (Gender, ): coef=2296, se=97.0 implies \|t\|=23.67 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Gender []: 2296 (97.0)`) |
| `flg_f6300aa5a18b` | `table_math` | `MEDIUM` | table:table_5 | coef=49, se=1.3, stars='none' | \|t\|=37.69, p=0.0000 | Regression cell mismatch in table_5 (Place of current residence, ): coef=49, se=1.3 implies \|t\|=37.69 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Place of current residence []: 49 (1.3)`) |
| `flg_fa6af79f2452` | `table_math` | `MEDIUM` | table:table_5 | coef=1140, se=95.7, stars='none' | \|t\|=11.91, p=0.0000 | Regression cell mismatch in table_5 (Occupation, ): coef=1140, se=95.7 implies \|t\|=11.91 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Occupation []: 1140 (95.7)`) |
| `flg_fbc9f43e4dec` | `table_math` | `MEDIUM` | table:table_5 | coef=2259, se=95.4, stars='none' | \|t\|=23.68, p=0.0000 | Regression cell mismatch in table_5 (Gender, ): coef=2259, se=95.4 implies \|t\|=23.68 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Gender []: 2259 (95.4)`) |
| `flg_fc602a6cc267` | `table_math` | `MEDIUM` | table:table_5 | coef=10.3, se=2.2, stars='none' | \|t\|=4.68, p=0.0000 | Regression cell mismatch in table_5 (COVID-19 knowledge score, Practices, n (%) or mean (standard deviation)): coef=10.3, se=2.2 implies \|t\|=4.68 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0001 < 0.1); psych: missing_stars (p_max=0.0001 < 0.05)). (`COVID-19 knowledge score [Practices, n (%) or mean (standard deviation)]: 10.3 (2.2)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 6)

### [HIGH] Results text overstates the marital-status association as P<0.001 (Table 5: P=0.046) (`tkt_04c0c890f6fd`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `statcheck_decision_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Results text states that marital status 'others' (versus married) was associated with disagreeing that COVID-19 would finally be controlled, giving an odds ratio of 2.00 with P<0.001. Table 5 gives the same odds ratio, 2.00, with a 95% confidence interval of 1.01 to 3.96 and P=0.046: a result that only just clears the 0.05 threshold, not an overwhelming one. Recomputing the P value from the reported odds ratio and confidence interval gives about 0.047, matching the table. The knowledge-score result in the same sentence (odds ratio 0.82) genuinely is P<0.001, which may explain the copy error. The marital-status finding remains nominally significant and the main knowledge conclusion is unaffected, but the strength of this secondary demographic claim is overstated in the text by orders of magnitude.

**Evidence Anchors:**
- **Location:** Results text, attitudes paragraph, disagreement sentence (`text`)
> marital status of “others” (vs. married, OR: 2.00,
- **Location:** Results text, attitudes paragraph, disagreement sentence (P value attached to marital status) (`text`)
> P<0.001) and COVID-19 knowledge score (OR: 0.82,
- **Location:** Paper Table 5, A1 disagree panel, Marital status row (`table`)
> | Marital status (others* vs. married) | 2.00 (1.01, 3.96) | 0.046 |

**Math / Logic Trace:**

Table 5: OR 2.00, 95% CI 1.01 to 3.96, P=0.046. SE(log OR) = (ln 3.96 - ln 1.01)/(2 x 1.959964) = 0.3486. z = ln(2.00)/0.3486 = 1.989. Two-sided Wald P = 0.04674, matching Table 5. Allowing every reported number to be rounded to 2 decimal places still confines P to [0.04497, 0.04855]. No rounding explanation can produce P<0.001. The P<0.001 in the text attaches to the marital-status odds ratio, while the knowledge-score odds ratio (0.82) in the same sentence is the one that is genuinely below 0.001.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Results text states that marital status 'others' (versus married) was associated with disagreeing that COVID-19 would finally be controlled, giving an odds ratio of 2.00 with P<0.001. Table 5 gives the same odds ratio, 2.00, with a 95% confidence interval of 1.01 to 3.96 and P=0.046: a result that only just clears the 0.05 threshold, not an overwhelming one. Recomputing the P value from the reported odds ratio and confidence interval gives about 0.047, matching the table. The knowledge-score result in the same sentence (odds ratio 0.82) genuinely is P<0.001, which may explain the copy error. The marital-status finding remains nominally significant and the main knowledge conclusion is unaffected, but the strength of this secondary demographic claim is overstated in the text by orders of magnitude.
  - **Anchor (Results text, attitudes paragraph, disagreement sentence, `text`):**
    > marital status of “others” (vs. married, OR: 2.00,
  - **Anchor (Results text, attitudes paragraph, disagreement sentence (P value attached to marital status), `text`):**
    > P<0.001) and COVID-19 knowledge score (OR: 0.82,
  - **Anchor (Paper Table 5, A1 disagree panel, Marital status row, `table`):**
    > | Marital status (others* vs. married) | 2.00 (1.01, 3.96) | 0.046 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed independently and no footnote, appendix or Discussion passage defends the text value. The Results sentence attaches P<0.001 to the marital-status 'others' odds ratio of 2.00, whereas Table 5 reports the same OR 2.00 (95% CI 1.01 to 3.96) with P=0.046. Recomputing from the OR and CI gives SE(log OR)=0.3486, z=1.989 and two-sided Wald P=0.0467; allowing 2-decimal rounding of OR/CI confines P to about [0.0450, 0.0486], far from <0.001. The P<0.001 in the same sentence genuinely belongs to the knowledge-score OR 0.82. The secondary finding remains nominally significant, but its strength is overstated in the text.
  - **Anchor (Results text, attitudes paragraph, disagreement sentence, `text`):**
    > marital status of “others” (vs. married, OR: 2.00,
  - **Anchor (Results text, attitudes paragraph, disagreement sentence (P value attached to marital status), `text`):**
    > P<0.001) and COVID-19 knowledge score (OR: 0.82,
  - **Anchor (Paper Table 5, A1 disagree panel, Marital status row, `table`):**
    > | Marital status (others* vs. married) | 2.00 (1.01, 3.96) | 0.046 |

### [HIGH] Results text repeats the crowded-place male effect for not wearing a mask (Table 7 differs) (`tkt_0adea9a2a3fa`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Results text gives the male-versus-female odds ratio as 1.37 with P=0.019 twice in consecutive sentences: first, correctly, for going to a crowded place, and then again verbatim for not wearing a mask when leaving home. Table 7 reports the not-wearing-a-mask result as an odds ratio of 1.89 (95% confidence interval 1.32 to 2.63) with P=0.001. The direction and nominal significance are the same, so the qualitative finding stands, but anyone quoting the text will cite the wrong effect size: the text understates the reported odds ratio by 0.52, and the table value is about 38% higher than the text value. The knowledge-score result for mask wearing in the same sentence (odds ratio 0.78) does match Table 7.

**Evidence Anchors:**
- **Location:** Results text, practices paragraph, crowded-place sentence (`text`)
> (vs. female, OR: 1.37, P=0.019), occupation of
- **Location:** Results text, practices paragraph, not-wearing-a-mask sentence (`text`)
> Male gender (vs. female, OR: 1.37, P=0.019),
- **Location:** Results text, practices paragraph, end of not-wearing-a-mask sentence (`text`)
> not wearing a mask outside (Table 7).
- **Location:** Paper Table 7, P2 not wearing a mask panel, Gender row (`table`)
> 1.89 (1.32, 2.63)

**Math / Logic Trace:**

Text, crowded place: male vs female OR 1.37, P=0.019 (matches Table 7 crowded-place panel). Text, not wearing a mask: male vs female OR 1.37, P=0.019 (identical pair). Table 7, not wearing a mask: OR 1.89 (1.32, 2.63), P=0.001. 1.89/1.37 = 1.3796, difference 0.52. The identical text pair therefore cannot be the correct report of both outcomes; the mask sentence appears to repeat the crowded-place values.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Results text gives the male-versus-female odds ratio as 1.37 with P=0.019 twice in consecutive sentences: first, correctly, for going to a crowded place, and then again verbatim for not wearing a mask when leaving home. Table 7 reports the not-wearing-a-mask result as an odds ratio of 1.89 (95% confidence interval 1.32 to 2.63) with P=0.001. The direction and nominal significance are the same, so the qualitative finding stands, but anyone quoting the text will cite the wrong effect size: the text understates the reported odds ratio by 0.52, and the table value is about 38% higher than the text value. The knowledge-score result for mask wearing in the same sentence (odds ratio 0.78) does match Table 7.
  - **Anchor (Results text, practices paragraph, crowded-place sentence, `text`):**
    > (vs. female, OR: 1.37, P=0.019), occupation of
  - **Anchor (Results text, practices paragraph, not-wearing-a-mask sentence, `text`):**
    > Male gender (vs. female, OR: 1.37, P=0.019),
  - **Anchor (Results text, practices paragraph, end of not-wearing-a-mask sentence, `text`):**
    > not wearing a mask outside (Table 7).
  - **Anchor (Paper Table 7, P2 not wearing a mask panel, Gender row, `table`):**
    > 1.89 (1.32, 2.63)
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed independently. The Results text gives male vs female OR 1.37, P=0.019 for going to a crowded place and then repeats the identical pair verbatim for not wearing a mask, explicitly citing Table 7 for the latter sentence. Table 7 instead reports not wearing a mask as OR 1.89 (95% CI 1.32 to 2.63), P=0.001. The table-to-text ratio is 1.89/1.37 = 1.3796 (difference 0.52), so the identical text pair cannot correctly report both outcomes. Direction and significance are unchanged, but quoting the text cites the wrong effect size for mask wearing; no footnote or Discussion passage reconciles the two values.
  - **Anchor (Results text, practices paragraph, crowded-place sentence, `text`):**
    > (vs. female, OR: 1.37, P=0.019), occupation of
  - **Anchor (Results text, practices paragraph, not-wearing-a-mask sentence, `text`):**
    > Male gender (vs. female, OR: 1.37, P=0.019),
  - **Anchor (Results text, practices paragraph, end of not-wearing-a-mask sentence, `text`):**
    > not wearing a mask outside (Table 7).
  - **Anchor (Paper Table 7, P2 not wearing a mask panel, Gender row, `table`):**
    > 1.89 (1.32, 2.63)

### [HIGH] Backward-stepwise selection with unadjusted repeated testing leaves borderline secondary findings fragile (`tkt_d6ddd14d90f6`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `multiple_comparisons`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Attitude and practice models were built by backward stepwise selection (only retained, significant factors are shown in Tables 5 and 7), on top of at least 30 unadjusted omnibus tests: six demographic variables for knowledge in Table 2, six variables by two attitude outcomes in Table 4, and six by two practice outcomes in Table 6. The paper states a single two-sided 0.05 significance level with no allowance for repeated testing, and the stepwise removal criterion is not stated beyond that general level. Several reported secondary findings sit just below 0.05: unemployment and knowledge (P=0.040), marital status 'others' and disagreement (P=0.046), students and 'don't know' (P=0.043), age 30-49 and 'don't know' (P=0.048), and male sex and crowded places (P=0.019). Even a simple Bonferroni allowance for just the 30 omnibus tests (alpha = 0.0017) would not retain any of these, and the actual number of candidate coefficients searched by the stepwise procedure was larger. Post-selection P values from stepwise searches are also known to be too optimistic for the retained variables. By contrast, the headline knowledge-score odds ratios (0.75 to 0.90) imply Wald P values well below 0.0017, so the main knowledge associations survive this concern; the fragile part is the set of borderline demographic claims built around them.

**Evidence Anchors:**
- **Location:** Statistical analysis section, description of logistic-regression factor selection (`text`)
> Factors were selected with a
> backward
> stepwise
> method.
- **Location:** Statistical analysis section, significance level sentence (`text`)
> The statistical significance level was set at p < 0.05
- **Location:** Paper Table 3, unemployment row (`table`)
> | Occupation (unemployment vs. mental labor) | -0.158 | 0.077 | 2.055 | 0.040 |
- **Location:** Paper Table 5, A1 unknown panel, students row (`table`)
> | Occupation (students vs. mental labor) | 0.73 (0.53, 0.99) | 0.043 |
- **Location:** Paper Table 5, A1 unknown panel, age 30-49 row (`table`)
> | Age-group (30-49 vs. 50+ years) | 1.54 (1.01, 2.37) | 0.048 |

**Math / Logic Trace:**

Omnibus test count before modelling: Table 2 tests knowledge by 6 demographic variables = 6 tests; Table 4 tests 2 attitude outcomes by 6 variables = 12; Table 6 tests 2 practice outcomes by 6 variables = 12; minimum total m = 30, before counting any regression coefficients screened by backward stepwise selection. Bonferroni alpha = 0.05/30 = 0.001667. Borderline reported P values 0.040, 0.046, 0.043, 0.048, 0.019 and 0.007 all exceed 0.001667, and their Bonferroni-adjusted P values (30 x P, capped at 1) are 1.000, 1.000, 1.000, 1.000, 0.570 and 0.210. Wald P values implied by the reported confidence intervals for the five knowledge-score odds ratios are about 5.7e-09, 6.5e-17, 3.0e-17, 6.9e-04 and 3.3e-14, all below 0.001667, so the central knowledge associations are not the fragile element.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Attitude and practice models were built by backward stepwise selection (only retained, significant factors are shown in Tables 5 and 7), on top of at least 30 unadjusted omnibus tests: six demographic variables for knowledge in Table 2, six variables by two attitude outcomes in Table 4, and six by two practice outcomes in Table 6. The paper states a single two-sided 0.05 significance level with no allowance for repeated testing, and the stepwise removal criterion is not stated beyond that general level. Several reported secondary findings sit just below 0.05: unemployment and knowledge (P=0.040), marital status 'others' and disagreement (P=0.046), students and 'don't know' (P=0.043), age 30-49 and 'don't know' (P=0.048), and male sex and crowded places (P=0.019). Even a simple Bonferroni allowance for just the 30 omnibus tests (alpha = 0.0017) would not retain any of these, and the actual number of candidate coefficients searched by the stepwise procedure was larger. Post-selection P values from stepwise searches are also known to be too optimistic for the retained variables. By contrast, the headline knowledge-score odds ratios (0.75 to 0.90) imply Wald P values well below 0.0017, so the main knowledge associations survive this concern; the fragile part is the set of borderline demographic claims built around them.
  - **Anchor (Statistical analysis section, description of logistic-regression factor selection, `text`):**
    > Factors were selected with a
    > backward
    > stepwise
    > method.
  - **Anchor (Statistical analysis section, significance level sentence, `text`):**
    > The statistical significance level was set at p < 0.05
  - **Anchor (Paper Table 3, unemployment row, `table`):**
    > | Occupation (unemployment vs. mental labor) | -0.158 | 0.077 | 2.055 | 0.040 |
  - **Anchor (Paper Table 5, A1 unknown panel, students row, `table`):**
    > | Occupation (students vs. mental labor) | 0.73 (0.53, 0.99) | 0.043 |
  - **Anchor (Paper Table 5, A1 unknown panel, age 30-49 row, `table`):**
    > | Age-group (30-49 vs. 50+ years) | 1.54 (1.01, 2.37) | 0.048 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed as correctly scoped. The Methods state backward stepwise selection for attitude/practice logistic models and a single two-sided p<0.05 level, with no multiplicity allowance and no stated stepwise removal criterion beyond that level; Tables 5 and 7 present only retained 'significantly associated' factors. The Discussion/Limitations address representativeness and the two simple attitude/practice items, but never multiplicity or post-selection optimism. Counting only the omnibus comparisons already printed (6 demographic variables for knowledge in Table 2, 6x2 attitude outcomes in Table 4, 6x2 practice outcomes in Table 6) gives m>=30 and Bonferroni alpha=0.05/30=0.001667, which none of the borderline secondary results (P=0.040, 0.046, 0.043, 0.048, 0.019, 0.007) survives, before counting coefficients screened by stepwise search. By contrast the knowledge-score Wald P values implied by their CIs are all below 0.001667, so the ticket correctly leaves the headline knowledge associations intact and targets only the fragile borderline demographic claims.
  - **Anchor (Statistical analysis section, description of logistic-regression factor selection (backward stepwise method follows on the next lines), `text`):**
    > Factors were selected with a
  - **Anchor (Statistical analysis section, significance level sentence, `text`):**
    > The statistical significance level was set at p < 0.05
  - **Anchor (Paper Table 3, unemployment row, `table`):**
    > | Occupation (unemployment vs. mental labor) | -0.158 | 0.077 | 2.055 | 0.040 |
  - **Anchor (Paper Table 5, A1 unknown panel, students row, `table`):**
    > | Occupation (students vs. mental labor) | 0.73 (0.53, 0.99) | 0.043 |
  - **Anchor (Paper Table 5, A1 unknown panel, age 30-49 row, `table`):**
    > | Age-group (30-49 vs. 50+ years) | 1.54 (1.01, 2.37) | 0.048 |
  - **Anchor (Paper Table 5 caption (retained significant factors only), `table`):**
    > Table 5. Results of multiple binary logistic regression analysis on factors significantly associated with attitudes towards COVID-19

### [HIGH] One-time survey associations are presented as a basis for health-education effectiveness (`tkt_0c7592fd5503`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Knowledge, attitudes and practices were each measured once, at the same time, in an online convenience survey run from 27 January to 1 February 2020, with no intervention, no follow-up and no randomisation. The abstract nevertheless concludes that health education programmes aimed at improving COVID-19 knowledge 'are helpful for' residents to hold optimistic attitudes and maintain appropriate practices, and the discussion and summary likewise present raising knowledge as a route to improving attitudes and practices. A one-time correlation cannot distinguish knowledge causing cautious behaviour from cautious, health-conscious people seeking out knowledge, and it cannot rule out confounding by education and other demographics; indeed, in the paper's own adjusted models higher education predicts higher knowledge yet also predicts more 'don't know' answers and less confidence. The descriptive and associational results can stand, but the programme-effectiveness implication does not follow from this design.

**Evidence Anchors:**
- **Location:** Abstract, concluding sentences (`text`)
> Health education programs aimed at improving COVID-19 knowledge are helpful for
- **Location:** Abstract, concluding sentences (completion of the health-education claim) (`text`)
> Chinese residents to hold optimistic attitudes and maintain appropriate practices.
- **Location:** Participants section, opening sentence (`text`)
> This cross-sectional survey was conducted from
- **Location:** Discussion, paragraph on knowledge and attitudes/practices (health-education interpretation) (`text`)
> which may also result in improvements in their

**Math / Logic Trace:**

Design logic: a single cross-sectional measurement of knowledge (X), attitudes and practices (Y) identifies only their contemporaneous association. At least three causal structures generate the same association: (1) X causes Y (the paper's implied programme logic), (2) Y causes X (people already taking precautions seek information), and (3) a common cause such as education causes both (the paper's Table 5 shows education predicts knowledge and, after adjustment, also predicts 'don't know' answers and no confidence, in the opposite direction to the simple programme story). With no intervention, temporal ordering or exogenous variation in knowledge, structures (1)-(3) cannot be separated, so claims that health-education programmes 'are helpful for' attitudes and practices exceed what the design can support. The associational odds ratios themselves are not challenged by this point.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Knowledge, attitudes and practices were each measured once, at the same time, in an online convenience survey run from 27 January to 1 February 2020, with no intervention, no follow-up and no randomisation. The abstract nevertheless concludes that health education programmes aimed at improving COVID-19 knowledge 'are helpful for' residents to hold optimistic attitudes and maintain appropriate practices, and the discussion and summary likewise present raising knowledge as a route to improving attitudes and practices. A one-time correlation cannot distinguish knowledge causing cautious behaviour from cautious, health-conscious people seeking out knowledge, and it cannot rule out confounding by education and other demographics; indeed, in the paper's own adjusted models higher education predicts higher knowledge yet also predicts more 'don't know' answers and less confidence. The descriptive and associational results can stand, but the programme-effectiveness implication does not follow from this design.
  - **Anchor (Abstract, concluding sentences, `text`):**
    > Health education programs aimed at improving COVID-19 knowledge are helpful for
  - **Anchor (Abstract, concluding sentences (completion of the health-education claim), `text`):**
    > Chinese residents to hold optimistic attitudes and maintain appropriate practices.
  - **Anchor (Participants section, opening sentence, `text`):**
    > This cross-sectional survey was conducted from
  - **Anchor (Discussion, paragraph on knowledge and attitudes/practices (health-education interpretation), `text`):**
    > which may also result in improvements in their
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed as correctly scoped to the programme-effectiveness implication only. Knowledge, attitudes and practices were measured once in a cross-sectional online convenience survey (27 January-1 February 2020) with no intervention, follow-up, temporal ordering or randomisation, so knowledge-causing-behaviour cannot be separated from reverse causation (cautious people seeking information) or common causes such as education. The Limitations/Discussion candidly address representativeness and crude two-item measures but contain no causal/temporality caveat that rescues the claims. The abstract and summary still state without hedging that health education programmes aimed at improving knowledge 'are helpful for' optimistic attitudes and appropriate practices, and the Discussion speaks of improving knowledge via health education which may result in improvements in attitudes and practices. The descriptive/associational odds ratios themselves are not challenged by this ticket.
  - **Anchor (Abstract, concluding sentences, `text`):**
    > Health education programs aimed at improving COVID-19 knowledge are helpful for
  - **Anchor (Abstract, concluding sentences (completion of the health-education claim), `text`):**
    > Chinese residents to hold optimistic attitudes and maintain appropriate practices.
  - **Anchor (Participants section, opening sentence, `text`):**
    > This cross-sectional survey was conducted from
  - **Anchor (Discussion, paragraph on knowledge and attitudes/practices (health-education interpretation), `text`):**
    > which may also result in improvements in their

### [LOW] Table 2 marital-status percentage for 'Others' is arithmetically impossible (`tkt_6cc8da2a6931`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Table 2, the 'Others' marital-status group is listed as 330 (33.0). With the final analysed sample of 6,910, 330 people are 4.8% of the sample, not 33.0%. The three reported marital-status percentages (55.5%, 39.7% and 33.0%) sum to 128.2%, although marital status partitions the sample into mutually exclusive groups whose shares must sum to 100%. The underlying counts are correct (3,836 + 2,744 + 330 = 6,910) and the group size of 330 is used consistently in the later tables, so this is a wrong percentage rather than a wrong group size, and it does not change the findings.

**Evidence Anchors:**
- **Location:** Paper Table 2, Marital status row, Others group (`table`)
> Others* | 330(33.0)
- **Location:** Paper Table 2, Marital status row, Married group (`table`)
> 3836(55.5)
- **Location:** Paper Table 2, Marital status row, Never-married group (`table`)
> 2744(39.7)
- **Location:** Results text, sample flow paragraph (`text`)
> virus, the final sample consisted of 6910 participants.

**Math / Logic Trace:**

Final sample n = 6,910. Others count = 330. 330/6,910 x 100 = 4.7757%, which rounds to 4.8%, not the reported 33.0%. Reported marital percentages: 55.5 + 39.7 + 33.0 = 128.2%, impossible for a partition. Counts: 3,836 + 2,744 + 330 = 6,910, so the count (not the percentage) is the internally consistent number.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 2, the 'Others' marital-status group is listed as 330 (33.0). With the final analysed sample of 6,910, 330 people are 4.8% of the sample, not 33.0%. The three reported marital-status percentages (55.5%, 39.7% and 33.0%) sum to 128.2%, although marital status partitions the sample into mutually exclusive groups whose shares must sum to 100%. The underlying counts are correct (3,836 + 2,744 + 330 = 6,910) and the group size of 330 is used consistently in the later tables, so this is a wrong percentage rather than a wrong group size, and it does not change the findings.
  - **Anchor (Paper Table 2, Marital status row, Others group, `table`):**
    > Others* | 330(33.0)
  - **Anchor (Paper Table 2, Marital status row, Married group, `table`):**
    > 3836(55.5)
  - **Anchor (Paper Table 2, Marital status row, Never-married group, `table`):**
    > 2744(39.7)
  - **Anchor (Results text, sample flow paragraph, `text`):**
    > virus, the final sample consisted of 6910 participants.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed independently. The final analysed sample is 6910 and the marital-status counts 3836 + 2744 + 330 sum to 6910, but 330/6910*100 = 4.7757% (4.8%), not the printed 33.0%. The reported shares 55.5 + 39.7 + 33.0 = 128.2% cannot describe a partition of one sample. The Table 2 footnote only defines who 'Others' includes and gives no alternative denominator, and the count 330 is used consistently elsewhere, so this is a wrong percentage that does not change the findings.
  - **Anchor (Paper Table 2, Marital status row, Others group, `table`):**
    > 330(33.0)
  - **Anchor (Paper Table 2, Marital status row, Married group, `table`):**
    > 3836(55.5)
  - **Anchor (Paper Table 2, Marital status row, Never-married group, `table`):**
    > 2744(39.7)
  - **Anchor (Results text, sample-flow paragraph, `text`):**
    > virus, the final sample consisted of 6910 participants.

### [LOW] Two reported test values are inconsistent with their companion statistics beyond rounding (`tkt_a4aedc035705`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Two regression rows do not add up internally, even after allowing for rounding of the printed numbers. In Table 3, the middle-school row reports a coefficient of -1.346, a standard error of 0.060 and t = 22.030, but 1.346/0.060 = 22.43, and no values that round to the printed coefficient and standard error can give a t below about 22.24; the standard error implied by the coefficient and t is 0.0611, not 0.060. In Table 7, the male row for not wearing a mask reports an odds ratio of 1.89 with a 95% confidence interval of 1.32 to 2.63 and P=0.001, but the odds ratio and interval imply a Wald P value of about 0.0003, and every value consistent with rounding the printed numbers gives P below 0.0004, which would round to 0.000, not 0.001. Both results remain highly significant either way, so the findings are unchanged; at least one number in each row is misreported.

**Evidence Anchors:**
- **Location:** Paper Table 3, middle school and below row (`table`)
> | Education (middle school and below vs. master’s degree and above) | -1.346 | 0.060 | 22.030 | <0.001 |
- **Location:** Paper Table 7, P2 not wearing a mask panel, Gender row (odds ratio and confidence interval) (`table`)
> 1.89 (1.32, 2.63)

**Math / Logic Trace:**

(a) |coef|/SE = 1.346/0.060 = 22.4333, not 22.030. Rounding-feasible t range: coefficient in [1.3455, 1.3465], SE in [0.0595, 0.0605], so t must lie in [22.240, 22.630]; reported 22.030 is outside. SE implied by coef/t = 1.346/22.030 = 0.0611, which rounds to 0.061, not the printed 0.060. (b) SE(log OR) = (ln 2.63 - ln 1.32)/(2 x 1.959964) = 0.1759; z = ln(1.89)/0.1759 = 3.62; Wald P = 0.000295. Rounding-feasible P range for OR/CI printed to 2 dp is [0.000247, 0.000350]; a reported P of 0.001 must come from [0.0005, 0.0015), which is disjoint from the feasible range. All other Table 3 t values and all other exactly reported Table 5/Table 7 P values do overlap their rounding-feasible ranges.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Two regression rows do not add up internally, even after allowing for rounding of the printed numbers. In Table 3, the middle-school row reports a coefficient of -1.346, a standard error of 0.060 and t = 22.030, but 1.346/0.060 = 22.43, and no values that round to the printed coefficient and standard error can give a t below about 22.24; the standard error implied by the coefficient and t is 0.0611, not 0.060. In Table 7, the male row for not wearing a mask reports an odds ratio of 1.89 with a 95% confidence interval of 1.32 to 2.63 and P=0.001, but the odds ratio and interval imply a Wald P value of about 0.0003, and every value consistent with rounding the printed numbers gives P below 0.0004, which would round to 0.000, not 0.001. Both results remain highly significant either way, so the findings are unchanged; at least one number in each row is misreported.
  - **Anchor (Paper Table 3, middle school and below row, `table`):**
    > | Education (middle school and below vs. master’s degree and above) | -1.346 | 0.060 | 22.030 | <0.001 |
  - **Anchor (Paper Table 7, P2 not wearing a mask panel, Gender row (odds ratio and confidence interval), `table`):**
    > 1.89 (1.32, 2.63)
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed independently; both inconsistencies exceed rounding and no footnote explains either. (a) Table 3 middle-school row: |coef|/SE = 1.346/0.060 = 22.4333, not the printed t=22.030; allowing 3-decimal rounding (coef in [1.3455,1.3465], SE in [0.0595,0.0605]) confines t to [22.240, 22.630], and the SE implied by coef/t is 1.346/22.030 = 0.0611, not 0.060. (b) Table 7 male mask row: OR 1.89 (1.32, 2.63) gives SE(log OR)=0.1759, z=3.62 and Wald P=0.000295; allowing 2-decimal rounding confines P to about [0.000247, 0.000350], whereas a reported P=0.001 must come from [0.0005, 0.0015), a disjoint interval. At least one number in each row is misreported, but both results remain highly significant, so this is a minor reporting error that does not change the findings.
  - **Anchor (Paper Table 3, middle school and below row, `table`):**
    > | Education (middle school and below vs. master’s degree and above) | -1.346 | 0.060 | 22.030 | <0.001 |
  - **Anchor (Paper Table 7, P2 not wearing a mask panel, Gender row (odds ratio and confidence interval; reported P=0.001 on the same row), `table`):**
    > 1.89 (1.32, 2.63)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
