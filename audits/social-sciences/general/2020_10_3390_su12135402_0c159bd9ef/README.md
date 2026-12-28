# Audit Report: Smart Digital Marketing Capabilities for Sustainable Property Development: A Case of Malaysia

## Executive Summary

- **Paper ID:** `10_3390_su12135402_0c159bd9ef`
- **Status:** `completed`
- **Authors:** Sheen Low, Fahim Ullah, Sara Shirowzhan, Samad M. E. Sepasgozar, Chyi Lin Lee
- **Year:** 2020
- **Venue:** Sustainability
- **Discipline:** Social Sciences
- **DOI:** `10.3390/su12135402`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Online questionnaire survey (N=279 Malaysian property development representatives) analyzed with descriptive statistics and PLS-SEM (SmartPLS) in two model specifications (MTAM and modified MTAM)
- **Generated At:** 2026-12-28 22:21:33 UTC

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
| Deterministic Forensics Flags | 3 |
| Flags by Severity | medium: 3 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Section 4; Table 7] (Tables: Table 7): The sample consists of 279 Malaysian property development representatives (Table 7: Gender 160+119=279; Age 124+70+75=269 with 75 reported as 30.5%; Job/Role 136+103+40=279 with Others 40 reported as 13.3%).
  > The model and hypothetical relationships of critical factors are tested using structural modeling, reliability, and validity techniques using a sample of 279 Malaysian property development sector representatives.
- **`C2`** [Tables 12 and 14] (Tables: Table 12, Table 14): In the initial MTAM PLS-SEM model (Tables 12 and 14), all seven hypothesized paths are significant at p < 0.05, and ATU -> ST (beta=0.605, VIF=1, f2=0.577) explains R2=0.366 of ST.
  > Table 14. Summary of the structural model, including estimated path coefficients with t-value.
- **`C3`** [Tables 15 and 16] (Tables: Table 15, Table 16): In the modified MTAM PLS-SEM model (Tables 15 and 16), Table 15 reports rho_A values of 1.533 (EOU) and 1.451 (PU) and ATU R2=0.671, while Table 16 reports the sole incoming path EF->ATU with beta=0.774, VIF=1, and f2=1.49 (implying R2=0.599).
  > Table 15. Results of the reliability and validity tests.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_013c98e31eb5` | `table_math` | `MEDIUM` | table:table_11 | expected 100% | 597.90% | Percentage column 'No' in table_11 sums to 597.90% instead of 100% (tolerance ±0.70%). (`Column 'No' percentages (14 rows)`) |
| `flg_9c1cb6f2e8f5` | `table_math` | `MEDIUM` | table:table_11 | expected 100% | 797.20% | Percentage column 'Yes' in table_11 sums to 797.20% instead of 100% (tolerance ±0.70%). (`Column 'Yes' percentages (14 rows)`) |
| `flg_a8cfb887e29e` | `table_math` | `MEDIUM` | table:table_8 | expected 100% | 499.85% | Percentage column 'Percentage' in table_8 sums to 499.85% instead of 100% (tolerance ±0.12%). (`Column 'Percentage' percentages (23 rows)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [HIGH] Modified MTAM Table 15 reports ATU R^2 = 0.671, contradicting Table 16's sole predictor EF→ATU (β = 0.774, f^2 = 1.49 ⇒ R^2 = 0.599) (`tkt_2c6b51d40d68`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In the modified MTAM PLS-SEM model, Table 16 reports only a single incoming structural path into ATU: EF→ATU with β = 0.774, Inner VIF = 1.000, and f^2 = 1.49. For a single-predictor standardized regression, R^2 must equal β^2 = 0.774^2 = 0.5991, and f^2 = R^2 / (1 - R^2) = 0.5991 / 0.4009 = 1.494 ≈ 1.49 (matching Table 16). However, Table 15 reports ATU R^2 = 0.671, which is +0.0719 higher and would require f^2 = 0.671 / 0.329 = 2.040. By contrast, the initial model's single-predictor path ATU→ST (Table 14: β = 0.605, VIF = 1, f^2 = 0.577) matches Table 12 (R^2 = 0.366) exactly (0.605^2 = 0.3660, f^2 = 0.577).

**Evidence Anchors:**
- **Location:** Table 15 (ATU row: R2 = 0.671) (`table`, file `parsed/tables/table_18.json`)
> Table 15. Results of the reliability and validity tests.
- **Location:** Table 16 (EF→ATU row: β = 0.774, VIF = 1, f2 = 1.49) (`table`, file `parsed/tables/table_19.json`)
> Table 16. Summary of the structural model, including estimated path coefficients with t-values.

**Math / Logic Trace:**

EF→ATU is the sole path into ATU (Inner VIF = 1). Standardized single-predictor identity: R^2 = β^2 = 0.774^2 = 0.5991; f^2 = R^2/(1-R^2) = 1.494 (matches Table 16's 1.49). Table 15's reported R^2 = 0.671 implies f^2 = 0.671/0.329 = 2.040 (discrepancy +0.0719 in R^2).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_sem_r2.py
```
- **Observed Summary:** EF→ATU β^2 = 0.5991 (f^2 = 1.494, matching Table 16) vs. Table 15 ATU R^2 = 0.671 (implied f^2 = 2.040).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In the modified MTAM PLS-SEM model, Table 16 reports only a single incoming structural path into ATU: EF→ATU with β = 0.774, Inner VIF = 1.000, and f^2 = 1.49. For a single-predictor standardized regression, R^2 must equal β^2 = 0.774^2 = 0.5991, and f^2 = R^2 / (1 - R^2) = 0.5991 / 0.4009 = 1.494 ≈ 1.49 (matching Table 16). However, Table 15 reports ATU R^2 = 0.671, which is +0.0719 higher and would require f^2 = 0.671 / 0.329 = 2.040. By contrast, the initial model's single-predictor path ATU→ST (Table 14: β = 0.605, VIF = 1, f^2 = 0.577) matches Table 12 (R^2 = 0.366) exactly (0.605^2 = 0.3660, f^2 = 0.577).
  - **Anchor (Table 15 (ATU row: R2 = 0.671), `table`, `parsed/tables/table_18.json`):**
    > Table 15. Results of the reliability and validity tests.
  - **Anchor (Table 16 (EF→ATU row: β = 0.774, VIF = 1, f2 = 1.49), `table`, `parsed/tables/table_19.json`):**
    > Table 16. Summary of the structural model, including estimated path coefficients with t-values.
  - **Verification Command (`analysis`):** `python3 verify_sem_r2.py` (exit `0` — EF→ATU β^2 = 0.5991 (f^2 = 1.494, matching Table 16) vs. Table 15 ATU R^2 = 0.671 (implied f^2 = 2.040).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified using single-predictor standardized regression identities: Table 16 lists EF→ATU as the sole path into ATU (VIF=1, beta=0.774, f^2=1.49), which yields R^2 = 0.774^2 = 0.5991 and f^2 = 0.5991/0.4009 = 1.494. Table 15's ATU R^2 = 0.671 is +0.0719 higher and would require f^2 = 2.040. Confirmed (major).
  - **Anchor (Table 15 (ATU row: R2 = 0.671), `table`, `parsed/tables/table_18.json`):**
    > Table 15. Results of the reliability and validity tests.
  - **Verification Command (`analysis`):** `python3 verify_sem_r2.py` (exit `0` — EF→ATU implies R^2 = 0.5991 (f^2 = 1.494) vs. Table 15 R^2 = 0.671 (implied f^2 = 2.040).)

### [MEDIUM] Improper reliability coefficients (rho_A > 1.0) in Table 15 for EOU (1.533) and PU (1.451) (`tkt_6f61d4ae8993`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Table 15 reports Dijkstra–Henseler's reliability coefficient rho_A = 1.533 for Ease of Use (EOU) and rho_A = 1.451 for Perceived Usefulness (PU). Because rho_A is a reliability coefficient bounded above by 1.0 for properly specified reflective constructs, values of 1.533 and 1.451 indicate improper/anomalous PLS-SEM estimates (such as extreme suppressor weights or misspecification) in the modified model.

**Evidence Anchors:**
- **Location:** Table 15 (EOU and PU rows: rho_A = 1.533 and 1.451) (`table`, file `parsed/tables/table_18.json`)
> Table 15. Results of the reliability and validity tests.

**Math / Logic Trace:**

In PLS-SEM, Dijkstra–Henseler's rho_A measures construct reliability (expected range [0, 1]). Table 15 lists EOU rho_A = 1.533 (+0.533 above 1.0) and PU rho_A = 1.451 (+0.451 above 1.0), whereas the initial model (Table 12) reported EOU rho_A = 0.770 and PU rho_A = 0.663.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Table 15 reports Dijkstra–Henseler's reliability coefficient rho_A = 1.533 for Ease of Use (EOU) and rho_A = 1.451 for Perceived Usefulness (PU). Because rho_A is a reliability coefficient bounded above by 1.0 for properly specified reflective constructs, values of 1.533 and 1.451 indicate improper/anomalous PLS-SEM estimates (such as extreme suppressor weights or misspecification) in the modified model.
  - **Anchor (Table 15 (EOU and PU rows: rho_A = 1.533 and 1.451), `table`, `parsed/tables/table_18.json`):**
    > Table 15. Results of the reliability and validity tests.
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 15 (table_18.json): EOU rho_A = 1.533 and PU rho_A = 1.451 both exceed 1.0, violating the valid upper bound for Dijkstra–Henseler reliability and indicating improper/anomalous modified-model estimation. Confirmed (major).
  - **Anchor (Table 15 (EOU and PU rows: rho_A = 1.533 and 1.451), `table`, `parsed/tables/table_18.json`):**
    > Table 15. Results of the reliability and validity tests.

### [LOW] Table 7 demographic errors: Age sums to 269 (not 279) and Job/Role percentages mismatch counts (sum = 99.4%) (`tkt_d4e0b48a37c0`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Table 7 (N = 279), the three Respondents' Age counts are 124 (20-30), 70 (31-40), and 75 (41 and above), which sum to 269—10 respondents short of 279. The reported percentage for '41 and above' is 30.5%, whereas 75/279 = 26.88% (note that 85/279 = 30.47% ≈ 30.5%, suggesting a typo of 75 for 85). In Job/Role, Marketing is 136/279 = 48.75% (reported 49.1%) and Others is 40/279 = 14.34% (reported 13.3%, off by -1.04 pp); the reported percentages sum to 99.4%. In Company names, Asia Green Development is 58/279 = 20.79% (reported 21.0%) and reported percentages sum to 100.5%.

**Evidence Anchors:**
- **Location:** Table 7 (Respondents' Age and Job/Role rows) (`table`, file `parsed/tables/table_8.json`)
> Table 7. The demographics of the respondents and their companies’ details.

**Math / Logic Trace:**

Age: 124 + 70 + 75 = 269 (diff -10 vs. N=279); 75/279 = 26.88% vs. 30.5% reported (85/279 = 30.47%). Job/Role: 136/279 = 48.75% (rep 49.1%), 103/279 = 36.92% (rep 37.0%), 40/279 = 14.34% (rep 13.3%); sum = 99.4%.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_table7_demographics.py
```
- **Observed Summary:** Age freq sum = 269 (missing 10; 75/279=26.88% vs 30.5%); Job/Role Others 40/279=14.34% vs 13.3%.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 7 (N = 279), the three Respondents' Age counts are 124 (20-30), 70 (31-40), and 75 (41 and above), which sum to 269—10 respondents short of 279. The reported percentage for '41 and above' is 30.5%, whereas 75/279 = 26.88% (note that 85/279 = 30.47% ≈ 30.5%, suggesting a typo of 75 for 85). In Job/Role, Marketing is 136/279 = 48.75% (reported 49.1%) and Others is 40/279 = 14.34% (reported 13.3%, off by -1.04 pp); the reported percentages sum to 99.4%. In Company names, Asia Green Development is 58/279 = 20.79% (reported 21.0%) and reported percentages sum to 100.5%.
  - **Anchor (Table 7 (Respondents' Age and Job/Role rows), `table`, `parsed/tables/table_8.json`):**
    > Table 7. The demographics of the respondents and their companies’ details.
  - **Verification Command (`analysis`):** `python3 verify_table7_demographics.py` (exit `0` — Age freq sum = 269 (missing 10; 75/279=26.88% vs 30.5%); Job/Role Others 40/279=14.34% vs 13.3%.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 7 (table_8.json): Age frequencies sum to 124+70+75 = 269 (10 short of N=279; 75/279 = 26.88% vs. 30.5% reported), and Job/Role 'Others' reports 40/279 as 13.3% instead of 14.34% (sum = 99.4%). Confirmed (minor).
  - **Anchor (Table 7 (Respondents' Age and Job/Role rows), `table`, `parsed/tables/table_8.json`):**
    > Table 7. The demographics of the respondents and their companies’ details.
  - **Verification Command (`analysis`):** `python3 verify_table7_demographics.py` (exit `0` — Age freq sum=269 (missing 10); Job/Role Others 40/279=14.34% vs. 13.3%.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
