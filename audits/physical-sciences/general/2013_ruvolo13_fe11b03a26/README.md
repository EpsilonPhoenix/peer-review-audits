# Audit Report: ruvolo13

## Executive Summary

- **Paper ID:** `ruvolo13_fe11b03a26`
- **Status:** `completed`
- **Authors:** Paul Ruvolo, Eric Eaton
- **Year:** 2013
- **Venue:** International Conference on Machine Learning
- **Discipline:** Physical Sciences
- **Paper Type:** `methodological`
- **Identification Strategy:** Empirical benchmark evaluation of ELLA vs batch GO-MTL, OMTL, and single-task learning (STL) across 4 multi-task datasets (Land Mine: 29 tasks, Facial Expr.: 21 tasks, Synthetic: 100 tasks, London Schools: 139 tasks) with 10 random 50/50 splits
- **Generated At:** 2026-12-28 22:19:55 UTC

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
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract & Table 1] (Tables: Table 1): ELLA achieves 97.74%–99.73% of batch multi-task learning (GO-MTL) accuracy across the four benchmark datasets.
  > 99.73 ± 0.7%
99.37 ± 3.1%
97.74 ± 2.7%
98.90 ± 1.5%
- **`C2`** [Abstract & Table 2] (Tables: Table 2): ELLA learns all tasks sequentially in over 1,000x less time than batch GO-MTL (1,350x to 5,026x speedup) and learns a new task in 38,400x to 502,600x less time.
  > 1,350±58
1,828±100
5,026±685
2,721±225
- **`C3`** [Table 2] (Tables: Table 2): In Table 2, the Synthetic Data STL All Tasks speedup is 156,489±17,564 and New Task speedup is reported as 1.6E6±1.8E5.
  > 3,342±409
8,511±1,107
156,489±17,564
36,000±4,800
- **`C4`** [Section 4.1 (Data Sets)] (Tables: Table 2): The four evaluation datasets contain 100 synthetic tasks, 29 land mine geographical regions, 21 facial expression tasks, and 139 London schools.
  > The data set consists of a total of 14,820 data instances divided into 29 different geographical regions.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Table 2 understates Synthetic Data STL 'New Task' speedup by 10x (1.6E6±1.8E5 instead of 1.6E7±1.8E6) (`tkt_cdc9f9dae4a4`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Across Table 2, each method's 'New Task (speedup)' equals its 'All Tasks (speedup)' multiplied by the dataset's task count T_max (Land Mine: 29, Facial Expr.: 21, Syn. Data: 100, London Sch.: 139). Checking all 10 reported pairs shows exact agreement to rounding (ratios 29.00, 29.00, 29.00; 21.01, 20.99, 21.00; 100.00; 139.00, 138.89), except Synthetic Data STL: All Tasks speedup is 156,489±17,564, so multiplying by T_max = 100 gives 1.56E7±1.76E6 (rounding to 1.6E7±1.8E6). Table 2 reports 1.6E6±1.8E5 (ratio 10.22)—an exact factor-of-10 exponent typo in both the mean and standard deviation. The paper's main ELLA claims are unaffected (minor impact).

**Evidence Anchors:**
- **Location:** Table 2, row 'Syn. Data', column 'STL All Tasks (speedup)' (`table`, file `parsed/tables/table_2.json`)
> 156,489±17,564
- **Location:** Table 2, row 'Syn. Data', column 'STL New Task (speedup)' (`table`, file `parsed/tables/table_2.json`)
> 1.6E6±1.8E5

**Math / Logic Trace:**

Land Mine (T=29): ELLA 39150/1350=29.00, OMTL 638/22=29.00, STL 96918/3342=29.00. Facial Expr. (T=21): ELLA 38400/1828=21.01, OMTL 19900/948=20.99, STL 178719/8511=21.00. London Sch. (T=139): ELLA 378219/2721=139.00, STL 5.0E6/36000=138.89. Syn. Data (T=100): ELLA 502600/5026=100.00, STL 1.6E6/156489=10.22. Expected STL New Task = 156489 * 100 = 1.56489e7 ± 1.7564e6 ≈ 1.6E7 ± 1.8E6.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_table2.py
```
- **Observed Summary:** All 9 other ratios match T_max (29, 21, 100, 139); Syn. Data STL ratio is 10.22 (1.6E6±1.8E5 vs expected 1.6E7±1.8E6).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Across Table 2, each method's 'New Task (speedup)' equals its 'All Tasks (speedup)' multiplied by the dataset's task count T_max (Land Mine: 29, Facial Expr.: 21, Syn. Data: 100, London Sch.: 139). Checking all 10 reported pairs shows exact agreement to rounding (ratios 29.00, 29.00, 29.00; 21.01, 20.99, 21.00; 100.00; 139.00, 138.89), except Synthetic Data STL: All Tasks speedup is 156,489±17,564, so multiplying by T_max = 100 gives 1.56E7±1.76E6 (rounding to 1.6E7±1.8E6). Table 2 reports 1.6E6±1.8E5 (ratio 10.22)—an exact factor-of-10 exponent typo in both the mean and standard deviation. The paper's main ELLA claims are unaffected (minor impact).
  - **Anchor (Table 2, row 'Syn. Data', column 'STL All Tasks (speedup)', `table`, `parsed/tables/table_2.json`):**
    > 156,489±17,564
  - **Anchor (Table 2, row 'Syn. Data', column 'STL New Task (speedup)', `table`, `parsed/tables/table_2.json`):**
    > 1.6E6±1.8E5
  - **Verification Command (`analysis`):** `python3 verify_table2.py` (exit `0` — All 9 other ratios match T_max (29, 21, 100, 139); Syn. Data STL ratio is 10.22 (1.6E6±1.8E5 vs expected 1.6E7±1.8E6).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 2 and Section 4.1 via verify_table2.py: across all 4 datasets and 3 methods, New Task speedup = T_max * All Tasks speedup (ratios 29.00, 21.00, 100.00, 139.00), except Synthetic Data STL (T=100), which reports 1.6E6±1.8E5 (ratio 10.22) instead of 156,489*100 = 1.56E7 ± 1.76E6 (1.6E7±1.8E6). Unmistakable factor-of-10 exponent typo with minor impact (ELLA's main claims are unaffected).
  - **Anchor (Table 2, row 'Syn. Data', column 'STL New Task (speedup)', `table`, `parsed/tables/table_2.json`):**
    > 1.6E6±1.8E5
  - **Verification Command (`analysis`):** `python3 verify_table2.py` (exit `0` — Confirmed: Syn. Data STL ratio is 10.22 instead of 100.00 (1.6E6±1.8E5 vs 1.6E7±1.8E6).)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
