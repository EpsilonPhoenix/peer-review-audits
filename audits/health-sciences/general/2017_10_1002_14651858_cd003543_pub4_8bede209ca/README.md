# Audit Report: Interventions to improve antibiotic prescribing practices for hospital inpatients

## Executive Summary

- **Paper ID:** `10_1002_14651858_cd003543_pub4_8bede209ca`
- **Status:** `completed`
- **Authors:** Peter G Davey, Charis Marwick, Claire Scott, Esmita Charani, Kirsty McNeil, Erwin M. Brown, Ian Malcolm Gould, Craig Robert Ramsay, Susan Michie
- **Year:** 2017
- **Venue:** Cochrane Database of Systematic Reviews
- **Discipline:** Health Sciences
- **DOI:** `10.1002/14651858.cd003543.pub4`
- **PMCID:** `PMC6464541`
- **Paper Type:** `meta_analysis`
- **Identification Strategy:** Cochrane systematic review and meta-analysis / meta-regression of 221 studies (58 RCTs and 163 non-randomised studies: NRT, CBA, ITS, case-control, cohort, qualitative) evaluating antibiotic prescribing interventions in hospital inpatients using GRADE certainty assessment.
- **Generated At:** 2026-12-28 22:04:05 UTC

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
| Deterministic Forensics Flags | 22 |
| Flags by Severity | critical: 1, high: 1, medium: 20 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract > Main results]: The review includes 221 studies (58 RCTs and 163 non-randomised studies), predominantly from North America (96) and Europe (87), followed by Asia (19), South America (8), Australia (8), and East Asia (3).
  > This review includes 221 studies (58 RCTs, and 163 NRS).
- **`C2`** [Abstract > Main results]: Interventions increase compliance with antibiotic prescribing policy by a risk difference of 15% (95% CI 14% to 16%; 29 RCTs; 23,394 participants; high-certainty evidence), from 43% to 58%.
  > RD 15%, 95% confidence interval (CI) 14% to 16%; 23,394 participants; high-certainty evidence
- **`C3`** [Abstract > Main results]: Duration of antibiotic treatment decreases by 1.95 days (95% CI 2.22 to 1.67; 14 RCTs; 3,318 participants; high-certainty evidence) from 11.0 days.
  > The duration of antibiotic treatment decreased by 1.95 days (95% CI 2.22 to 1.67; 14 RCTs; 3318 participants; high-certainty evidence) from 11.0 days.
- **`C4`** [Abstract > Main results]: Mortality risk is similar between intervention and control groups (11% in both arms; RD 0%, 95% CI -1% to 0%; 28 RCTs; 15,827 participants; moderate-certainty evidence), and length of stay probably decreases by 1.12 days (95% CI 0.7 to 1.54; 15 RCTs; 3,834 participants; moderate-certainty evidence).
  > Antibiotic stewardship interventions probably reduce length of stay by 1.12 days (95% CI 0.7 to 1.54 days; 15 RCTs; 3834 participants; moderate-certainty evidence).
- **`C5`** [Abstract > Main results (Heterogeneity of intervention effect)]: Effect-modifier analyses of 29 RCTs and 91 ITS studies show enablement and restriction are independently associated with larger effect sizes; feedback appeared in 4/23 (17%) enabling RCTs and 20/43 (47%) enabling ITS studies, and enablement appeared in 13/29 (45%) restrictive ITS studies.
  > Feedback was included in 4 (17%) of 23 RCTs and 20 (47%) of 43 ITS studies of enabling interventions and was associated with greater intervention effect.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_be7973fc1d27` | `prompt_injection` | `CRITICAL` | pdf:page_2 | — | — | Concealed PDF text containing reviewer/prompt keywords detected (white_text) (`Interventions to improve antibiotic prescribing practices for hospital inpatients (Review)`) |
| `flg_dce9700d35ad` | `sample_drift` | `HIGH` | sec:results_3 | max_N=17728 | min_analysis_N=100 (-17628, -99.4%) | Unexplained sample size drop from 17728 (sec:methods_61) to 100 (sec:results_3): drop of 17628 observations (99.4%) with no nearby exclusion/attrition explanation. (`17,728 patients (sec:methods_61) -> 100 participants (sec:results_3)`) |
| `flg_07bf35de02d3` | `table_math` | `MEDIUM` | table:table_385 | expected 100% | 128.20% | Percentage column 'col_17' in table_385 sums to 128.20% instead of 100% (tolerance ±0.25%). (`Column 'col_17' percentages (5 rows)`) |
| `flg_17dbda016daf` | `table_math` | `MEDIUM` | table:table_374 | expected 100% | 127.70% | Percentage column 'col_18' in table_374 sums to 127.70% instead of 100% (tolerance ±0.40%). (`Column 'col_18' percentages (8 rows)`) |
| `flg_2fe426422df9` | `table_math` | `MEDIUM` | table:table_384 | expected 100% | 109.60% | Percentage column 'col_23' in table_384 sums to 109.60% instead of 100% (tolerance ±0.45%). (`Column 'col_23' percentages (9 rows)`) |
| `flg_32fb99a76c24` | `table_math` | `MEDIUM` | table:table_387 | expected 100% | 200.00% | Percentage column 'col_22' in table_387 sums to 200.00% instead of 100% (tolerance ±0.40%). (`Column 'col_22' percentages (8 rows)`) |
| `flg_3c79775303bc` | `table_math` | `MEDIUM` | table:table_377 | expected 100% | 200.10% | Percentage column 'col_18' in table_377 sums to 200.10% instead of 100% (tolerance ±0.25%). (`Column 'col_18' percentages (5 rows)`) |
| `flg_449c7aa5c57d` | `table_math` | `MEDIUM` | table:table_369 | expected 100% | 67.50% | Percentage column 'col_22' in table_369 sums to 67.50% instead of 100% (tolerance ±1.00%). (`Column 'col_22' percentages (20 rows)`) |
| `flg_4c921a28c90e` | `table_math` | `MEDIUM` | table:table_388 | expected 100% | 43.30% | Percentage column 'col_17' in table_388 sums to 43.30% instead of 100% (tolerance ±0.80%). (`Column 'col_17' percentages (16 rows)`) |
| `flg_52aa545e3719` | `table_math` | `MEDIUM` | table:table_386 | expected 100% | 7.90% | Percentage column 'col_21' in table_386 sums to 7.90% instead of 100% (tolerance ±0.15%). (`Column 'col_21' percentages (3 rows)`) |
| `flg_65c4935036ef` | `table_math` | `MEDIUM` | table:table_376 | expected 100% | 135.30% | Percentage column 'col_11' in table_376 sums to 135.30% instead of 100% (tolerance ±0.10%). (`Column 'col_11' percentages (2 rows)`) |
| `flg_7e01beb887f9` | `table_math` | `MEDIUM` | table:table_379 | expected 100% | 42.50% | Percentage column 'col_13' in table_379 sums to 42.50% instead of 100% (tolerance ±0.20%). (`Column 'col_13' percentages (4 rows)`) |
| `flg_814e33e33a0f` | `table_math` | `MEDIUM` | table:table_370 | expected 100% | 17.40% | Percentage column 'col_16' in table_370 sums to 17.40% instead of 100% (tolerance ±0.25%). (`Column 'col_16' percentages (5 rows)`) |
| `flg_8321f6a74582` | `table_math` | `MEDIUM` | table:table_380 | expected 100% | 42.20% | Percentage column 'col_19' in table_380 sums to 42.20% instead of 100% (tolerance ±0.80%). (`Column 'col_19' percentages (16 rows)`) |
| `flg_a62f764b646e` | `table_math` | `MEDIUM` | table:table_378 | expected 100% | 39.00% | Percentage column 'col_20' in table_378 sums to 39.00% instead of 100% (tolerance ±1.05%). (`Column 'col_20' percentages (21 rows)`) |
| `flg_afd57eef5020` | `table_math` | `MEDIUM` | table:table_371 | expected 100% | 65.00% | Percentage column 'col_20' in table_371 sums to 65.00% instead of 100% (tolerance ±0.80%). (`Column 'col_20' percentages (16 rows)`) |
| `flg_b620e721d52d` | `table_math` | `MEDIUM` | table:table_375 | expected 100% | 129.30% | Percentage column 'col_19' in table_375 sums to 129.30% instead of 100% (tolerance ±0.35%). (`Column 'col_19' percentages (7 rows)`) |
| `flg_bb38404f725b` | `table_math` | `MEDIUM` | table:table_373 | expected 100% | 88.30% | Percentage column 'col_20' in table_373 sums to 88.30% instead of 100% (tolerance ±0.60%). (`Column 'col_20' percentages (12 rows)`) |
| `flg_e06c05781fcd` | `table_math` | `MEDIUM` | table:table_382 | expected 100% | 53.10% | Percentage column 'col_22' in table_382 sums to 53.10% instead of 100% (tolerance ±0.25%). (`Column 'col_22' percentages (5 rows)`) |
| `flg_f0bbd8867a33` | `table_math` | `MEDIUM` | table:table_381 | expected 100% | 30.20% | Percentage column 'col_13' in table_381 sums to 30.20% instead of 100% (tolerance ±0.20%). (`Column 'col_13' percentages (4 rows)`) |
| `flg_fea387128c71` | `table_math` | `MEDIUM` | table:table_372 | expected 100% | 16.00% | Percentage column 'col_14' in table_372 sums to 16.00% instead of 100% (tolerance ±0.25%). (`Column 'col_14' percentages (5 rows)`) |
| `flg_ff9ea6a4049d` | `table_math` | `MEDIUM` | table:table_389 | expected 100% | 125.10% | Percentage column 'col_18' in table_389 sums to 125.10% instead of 100% (tolerance ±0.35%). (`Column 'col_18' percentages (7 rows)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
