# Audit Report: Knowledge, Attitude and Practice Towards COVID-19 Among Chronic Disease Patients at Addis Zemen Hospital, Northwest Ethiopia

## Executive Summary

- **Paper ID:** `10_2147_idr_s258736_daf67af113`
- **Status:** `completed`
- **Authors:** Yonas Akalu, Birhanu Ayelign, Meseret Derbew Molla
- **Year:** 2020
- **Venue:** Infection and Drug Resistance
- **Discipline:** Social Sciences
- **DOI:** `10.2147/idr.s258736`
- **PMCID:** `PMC7322118`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Cross-sectional interviewer-administered KAP survey of 404 chronic disease patients (March 2 - April 10, 2020) at Addis Zemen Hospital, Ethiopia, analyzed with bivariable and multivariable logistic regression (COR and AOR with 95% CI; p < 0.2 entry criterion, p < 0.05 significance).
- **Generated At:** 2026-12-28 22:17:41 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 3 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 3 |
| Deterministic Forensics Flags | 2 |
| Flags by Severity | high: 1, medium: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Results (Knowledge); Table 2; Table 3] (Tables: t0002, t0003, t0006): The prevalence of poor knowledge was 33.9% (n=137) and poor practice was 47.3% (n=191); however, Table 2 labels 137 (33.9%) as Good and 151 (37.4%) as Poor, while Results prose labels 151 as good and 116 as poor.
  > The prevalence of poor knowledge was 33.9% (95% CI (29.3–38.5%). Only 151 (37.4%) study participants had good knowledge while the remaining 116 (28.7%) had poor knowledge.
- **`C2`** [Abstract; Results (Associated Factors of Poor Knowledge); Table 3] (Tables: t0003): Age (AOR=1.05, 95% CI 1.01-1.08), unable to read/write (AOR=7.1, 1.58-31.93), rural residence (AOR=19.0, 6.87-52.66), and monthly income (AOR=0.8, 0.79-0.89, claimed per 1 ETB) were associated with poor knowledge.
  > A one ETB increase in monthly income was associated with a 20% decrease (AOR=0.8, 95% CI (0.79–0.89) in the likelihood of having poor knowledge (Table 3).
- **`C3`** [Abstract; Results (Factors Associated with Poor Practice); Table 6] (Tables: t0006): Unmarried status (AOR=3.9), cannot read/write (AOR=2.7), read/write (AOR=3.5), rural residence (AOR=2.7), income <7252 ETB (AOR=2.3), and poor knowledge (AOR=8.6) were significantly associated with poor practice.
  > Participants with poor knowledge about COVID-19 were 8.6 times (8.6 (3.81–19.45)) more likely to have poor practice (Table 6).

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_458a9cb1e61e` | `sample_drift` | `HIGH` | sec:s0001 | max_N=404 | min_analysis_N=19 (-385, -95.3%) | Unexplained sample size drop from 404 (sec:s0003_s2002) to 19 (sec:s0001): drop of 385 observations (95.3%) with no nearby exclusion/attrition explanation. (`n=404 (sec:s0003_s2002) -> 19 patients (sec:s0001)`) |
| `flg_8b72798eb846` | `table_math` | `MEDIUM` | table:t0001 | expected 100% | 979.80% | Percentage column '%' in t0001 sums to 979.80% instead of 100% (tolerance ±0.16%). (`Column '%' percentages (32 rows)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [HIGH] Table 2 reverses Good vs Poor knowledge labels relative to Abstract, Results, and Table 3, and Q2 sums to 304 (`tkt_2425b0299aec`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Across the Abstract, Results, and Table 3, poor knowledge prevalence is reported as 33.9% (n=137 Yes vs n=267 No). However, Table 2 reports the opposite mapping: Good = 137 (33.9%), Moderate = 116 (28.7%), and Poor = 151 (37.4%). Worse, the Results prose states: 'The prevalence of poor knowledge was 33.9% ... Only 151 (37.4%) study participants had good knowledge while the remaining 116 (28.7%) had poor knowledge' — assigning the label 'poor knowledge' twice and swapping Good and Poor. Separately, Table 2 item 2 reports 126 (31.2%), 76 (43.6%), and 102 (25.3%), summing to 304 rather than N=404 (76/404 = 18.81%, whereas 176/404 = 43.56%).

**Evidence Anchors:**
- **Location:** Results (Knowledge) (`text`)
> The prevalence of poor knowledge was 33.9% (95% CI (29.3–38.5%). Only 151 (37.4%) study participants had good knowledge while the remaining 116 (28.7%) had poor knowledge.
- **Location:** Table 2 (`table`)
> Good | 137 (33.9) |  |  |
- **Location:** Table 2 (`table`)
> Poor | 151 (37.4) |  |  |
- **Location:** Table 2 (Q2) (`table`)
> 2 | Unlike the common cold, stuffy nose, runny nose, and sneezing are less common in persons infected with the COVID-19 virus | 126 (31.2) | 76 (43.6) | 102 (25.3)

**Math / Logic Trace:**

Table 2 summary: Good=137 (33.9%), Moderate=116 (28.7%), Poor=151 (37.4%), sum=404. Table 3 header: Poor Knowledge Yes=137 (33.9%), No=267 (116+151=267). Thus Table 2 swaps Good and Poor labels. For Q2: 126+76+102=304 != 404; 76/404=18.81% vs reported 43.6% (176/404=43.56%).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_p7_t1.py
```
- **Observed Summary:** Confirmed Table 2 swaps Good/Poor labels vs Abstract/Table 3 and Q2 sums to 304 instead of 404.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Across the Abstract, Results, and Table 3, poor knowledge prevalence is reported as 33.9% (n=137 Yes vs n=267 No). However, Table 2 reports the opposite mapping: Good = 137 (33.9%), Moderate = 116 (28.7%), and Poor = 151 (37.4%). Worse, the Results prose states: 'The prevalence of poor knowledge was 33.9% ... Only 151 (37.4%) study participants had good knowledge while the remaining 116 (28.7%) had poor knowledge' — assigning the label 'poor knowledge' twice and swapping Good and Poor. Separately, Table 2 item 2 reports 126 (31.2%), 76 (43.6%), and 102 (25.3%), summing to 304 rather than N=404 (76/404 = 18.81%, whereas 176/404 = 43.56%).
  - **Anchor (Results (Knowledge), `text`):**
    > The prevalence of poor knowledge was 33.9% (95% CI (29.3–38.5%). Only 151 (37.4%) study participants had good knowledge while the remaining 116 (28.7%) had poor knowledge.
  - **Anchor (Table 2, `table`):**
    > Good | 137 (33.9) |  |  |
  - **Anchor (Table 2, `table`):**
    > Poor | 151 (37.4) |  |  |
  - **Anchor (Table 2 (Q2), `table`):**
    > 2 | Unlike the common cold, stuffy nose, runny nose, and sneezing are less common in persons infected with the COVID-19 virus | 126 (31.2) | 76 (43.6) | 102 (25.3)
  - **Verification Command (`analysis`):** `python3 verify_p7_t1.py` (exit `0` — Confirmed Table 2 swaps Good/Poor labels vs Abstract/Table 3 and Q2 sums to 304 instead of 404.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in Table 2, Table 3, and Results text. Table 2 lists Good=137 (33.9%), Moderate=116 (28.7%), Poor=151 (37.4%), while Abstract/Results/Table 3 treat n=137 as Poor knowledge (No=267=116+151). Results prose also calls both 33.9% and 28.7% 'poor knowledge'. In addition, Table 2 Q2 sums to 126+76+102=304 instead of 404 (76/404=18.81%, not 43.6%). Confirmed genuine major reporting flaw.
  - **Anchor (Table 2, `table`):**
    > Good | 137 (33.9) |  |  |
  - **Anchor (Table 2 (Q2), `table`):**
    > 2 | Unlike the common cold, stuffy nose, runny nose, and sneezing are less common in persons infected with the COVID-19 virus | 126 (31.2) | 76 (43.6) | 102 (25.3)
  - **Verification Command (`analysis`):** `python3 verify_p7_t1.py` (exit `0` — Confirmed Table 2 swaps Good/Poor labels and Q2 sums to 304.)

### [MEDIUM] Table 3 inverts Sex COR (1.2 vs 0.85) and text misinterprets monthly income AOR=0.8 as per 1 ETB (`tkt_d2304e0cfbcb`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** From Table 3's own 2x2 counts for poor knowledge (Female: 50 Yes / 108 No; Male [ref=1]: 87 Yes / 159 No), the crude odds ratio for Female vs Male is (50*159)/(108*87) = 0.85 (95% CI 0.55-1.29). The reported COR of 1.2 (0.78-1.80) is the reciprocal (Male vs Female = 1.18, 95% CI 0.77-1.81), indicating an inverted reference category. Additionally, the text interprets monthly income AOR=0.8 (95% CI 0.79-0.89) as 'A one ETB increase in monthly income was associated with a 20% decrease', which is mathematically impossible given income ranges 1,500-21,000 ETB (0.8^100 = 2.04e-10; 0.8^1000 = 1.23e-97). The predictor was clearly rescaled (e.g., per 1,000 ETB) without disclosure. (Also minor: prose interprets Age AOR=1.05 as '6%' rather than 5%.)

**Evidence Anchors:**
- **Location:** Table 3 (`table`)
> Male | 87(35.4) | 159 (64.6) | 1 |
- **Location:** Table 3 (`table`)
> Female | 50 (31.7) | 108 (68.4) | 1.2 (0.78–1.80) |
- **Location:** Results (Associated Factors of Poor Knowledge) (`text`)
> A one ETB increase in monthly income was associated with a 20% decrease (AOR=0.8, 95% CI (0.79–0.89) in the likelihood of having poor knowledge (Table 3).

**Math / Logic Trace:**

Sex COR (Female vs Male): (50 * 159) / (108 * 87) = 7950 / 9396 = 0.8461 (95% CI 0.55-1.29). Reciprocal (Male vs Female): 9396 / 7950 = 1.1819 (95% CI 0.77-1.81) ~ reported 1.2 (0.78-1.80). Income scaling: if AOR=0.8 per 1 ETB, a 100 ETB increase gives 0.8^100 = 2.04e-10 and a 1000 ETB increase gives 0.8^1000 = 1.23e-97.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_p7_t2.py
```
- **Observed Summary:** Confirmed Sex COR is inverted (0.85 calc vs 1.2 reported; inverse 1.18) and income AOR=0.8 cannot be per 1 ETB.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** From Table 3's own 2x2 counts for poor knowledge (Female: 50 Yes / 108 No; Male [ref=1]: 87 Yes / 159 No), the crude odds ratio for Female vs Male is (50*159)/(108*87) = 0.85 (95% CI 0.55-1.29). The reported COR of 1.2 (0.78-1.80) is the reciprocal (Male vs Female = 1.18, 95% CI 0.77-1.81), indicating an inverted reference category. Additionally, the text interprets monthly income AOR=0.8 (95% CI 0.79-0.89) as 'A one ETB increase in monthly income was associated with a 20% decrease', which is mathematically impossible given income ranges 1,500-21,000 ETB (0.8^100 = 2.04e-10; 0.8^1000 = 1.23e-97). The predictor was clearly rescaled (e.g., per 1,000 ETB) without disclosure. (Also minor: prose interprets Age AOR=1.05 as '6%' rather than 5%.)
  - **Anchor (Table 3, `table`):**
    > Male | 87(35.4) | 159 (64.6) | 1 |
  - **Anchor (Table 3, `table`):**
    > Female | 50 (31.7) | 108 (68.4) | 1.2 (0.78–1.80) |
  - **Anchor (Results (Associated Factors of Poor Knowledge), `text`):**
    > A one ETB increase in monthly income was associated with a 20% decrease (AOR=0.8, 95% CI (0.79–0.89) in the likelihood of having poor knowledge (Table 3).
  - **Verification Command (`analysis`):** `python3 verify_p7_t2.py` (exit `0` — Confirmed Sex COR is inverted (0.85 calc vs 1.2 reported; inverse 1.18) and income AOR=0.8 cannot be per 1 ETB.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified from Table 3 2x2 counts: Female vs Male COR is (50*159)/(108*87) = 0.85 (0.55-1.29), while reported 1.2 (0.78-1.80) matches the inverse (Male vs Female = 1.18). The Results prose claim that AOR=0.8 applies per 1 ETB increase in monthly income (range 1,500-21,000 ETB) is mathematically impossible (0.8^100=2.04e-10). Confirmed genuine flaw.
  - **Anchor (Table 3, `table`):**
    > Female | 50 (31.7) | 108 (68.4) | 1.2 (0.78–1.80) |
  - **Anchor (Results (Associated Factors of Poor Knowledge), `text`):**
    > A one ETB increase in monthly income was associated with a 20% decrease (AOR=0.8, 95% CI (0.79–0.89) in the likelihood of having poor knowledge (Table 3).
  - **Verification Command (`analysis`):** `python3 verify_p7_t2.py` (exit `0` — Confirmed Sex COR inversion and impossible per-1-ETB income AOR interpretation.)

### [MEDIUM] Table 6 Age AOR (0.9) lies outside its own 95% CI (0.96-1.01) and Occupation 'Others' counts (4,8) contradict COR 2.5 (`tkt_16d56818cbbb`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Table 6 reports two mathematically inconsistent entries. First, Age AOR is reported as 0.9 with 95% CI (0.96-1.01); a point estimate cannot lie outside its own confidence interval (geometric mean = 0.985, suggesting ~0.98 or 0.99 was truncated to 1 decimal place). Second, Occupation counts sum to 189 Yes and 215 No instead of the header totals 191 Yes and 213 No. Recomputing COR for 'Others' from the printed counts (4 Yes, 8 No vs Gov Employee 24 Yes, 59 No) yields 1.23 (95% CI 0.34-4.47), not the reported 2.5 (0.72-8.38). Shifting 2 observations to (6 Yes, 6 No) restores both the table sums (191/213) and the exact reported COR=2.46 (0.72-8.39), showing that (4, 8) was likely copy-pasted from Table 3's 'Others' row.

**Evidence Anchors:**
- **Location:** Table 6 (`table`)
> Age (in years)a | 58.4±13.9 | 54.8±12.9 | 1.02(1.01–1.03) | 0.9(0.96–1.01)
- **Location:** Table 6 (`table`)
> Othersb | 4(33.3) | 8(66.6) | 2.5(0.72–8.38) | 0.7(0.14–3.36)

**Math / Logic Trace:**

1) Age AOR=0.9 < lower CI bound 0.96 (impossible; sqrt(0.96*1.01)=0.9847). 2) Occupation column sums: Yes = 19+24+35+70+37+4 = 189 (vs 191, -2); No = 78+59+38+11+21+8 = 215 (vs 213, +2). 3) Others COR with (4,8) vs (24,59): (4*59)/(8*24) = 1.23 (0.34-4.47) != 2.5 (0.72-8.38). With (6,6) vs (24,59): (6*59)/(6*24) = 2.46 (0.72-8.39), matching reported 2.5 (0.72-8.38).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_p7_t3.py
```
- **Observed Summary:** Confirmed Age AOR 0.9 is outside (0.96, 1.01) and Table 6 Others (4,8) gives COR 1.23 vs 2.5 reported (6,6 restores 191/213 and COR 2.46).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Table 6 reports two mathematically inconsistent entries. First, Age AOR is reported as 0.9 with 95% CI (0.96-1.01); a point estimate cannot lie outside its own confidence interval (geometric mean = 0.985, suggesting ~0.98 or 0.99 was truncated to 1 decimal place). Second, Occupation counts sum to 189 Yes and 215 No instead of the header totals 191 Yes and 213 No. Recomputing COR for 'Others' from the printed counts (4 Yes, 8 No vs Gov Employee 24 Yes, 59 No) yields 1.23 (95% CI 0.34-4.47), not the reported 2.5 (0.72-8.38). Shifting 2 observations to (6 Yes, 6 No) restores both the table sums (191/213) and the exact reported COR=2.46 (0.72-8.39), showing that (4, 8) was likely copy-pasted from Table 3's 'Others' row.
  - **Anchor (Table 6, `table`):**
    > Age (in years)a | 58.4±13.9 | 54.8±12.9 | 1.02(1.01–1.03) | 0.9(0.96–1.01)
  - **Anchor (Table 6, `table`):**
    > Othersb | 4(33.3) | 8(66.6) | 2.5(0.72–8.38) | 0.7(0.14–3.36)
  - **Verification Command (`analysis`):** `python3 verify_p7_t3.py` (exit `0` — Confirmed Age AOR 0.9 is outside (0.96, 1.01) and Table 6 Others (4,8) gives COR 1.23 vs 2.5 reported (6,6 restores 191/213 and COR 2.46).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in Table 6: Age AOR=0.9 lies strictly below its own 95% CI lower bound of 0.96 (geometric mean 0.985), and Occupation counts sum to 189/215 instead of 191/213 with 'Others' (4,8) yielding COR 1.23 (0.34-4.47) instead of reported 2.5 (0.72-8.38); substituting (6,6) restores both table totals and COR 2.46 (0.72-8.39). Confirmed genuine flaw.
  - **Anchor (Table 6, `table`):**
    > Age (in years)a | 58.4±13.9 | 54.8±12.9 | 1.02(1.01–1.03) | 0.9(0.96–1.01)
  - **Anchor (Table 6, `table`):**
    > Othersb | 4(33.3) | 8(66.6) | 2.5(0.72–8.38) | 0.7(0.14–3.36)
  - **Verification Command (`analysis`):** `python3 verify_p7_t3.py` (exit `0` — Confirmed Age AOR 0.9 outside (0.96-1.01) and Others (4,8) COR mismatch (1.23 vs 2.5).)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
