# Audit Report: Supersparse linear integer models for optimized medical scoring systems

## Executive Summary

- **Paper ID:** `10_1007_s10994_015_5528_6_c0185d8b67`
- **Status:** `completed`
- **Authors:** Berk Ustun, Cynthia D Rudin
- **Year:** 2015
- **Venue:** Machine Learning
- **Discipline:** Physical Sciences
- **DOI:** `10.1007/s10994-015-5528-6`
- **arXiv ID:** `1502.04269`
- **Paper Type:** `methodological`
- **Identification Strategy:** Integer-programming method (SLIM) evaluated via 10-fold cross-validation against baseline classifiers on a Massachusetts General Hospital sleep apnea dataset (Tables 1-3) and 8 UCI/benchmark datasets (Tables 4-5).
- **Generated At:** 2026-12-28 22:18:58 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 4 total (3 passed, 1 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 1 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 1 |
| Deterministic Forensics Flags | 7 |
| Flags by Severity | medium: 7 |

### Extracted Load-Bearing Claims

- **`C1`** [Tables 1-3 (pp. 16-17)] (Tables: table_1, table_2, table_3): SLIM produces a 5-feature integer scoring system for sleep apnea screening that achieves 61.4% mean 10-CV test TPR and 20.9% mean test FPR, satisfying 100% of operational constraints (Max FPR, Model Size, Signs) with a single instance (no parameter tuning).
  > SLIM scoring systems are built by solving an integer program that directly encodes measures of accuracy (the 0–1 loss) and sparsity (the l0-seminorm) while restricting coefficients to coprime integers.
- **`C2`** [Table 1 (p. 16)] (Tables: table_1): Table 1 reports the hyperparameter grid sizes (# Instances) used to train baseline models, including 975000 instances for Elastic Net from 39 values of W+, 1000 values of lambda, and 19 values of alpha.
  > 39 values of W + ∈{0.025, 0.05, . . . , 0.975} × 1000 values of λ chosen by glmnet × 19 values of α ∈{0.05, 0.10, . . . , 0.95}
- **`C3`** [Tables 4 & 5 (pp. 20-21)] (Tables: table_5, table_5_2): The paper benchmarks SLIM against 8 baseline classifiers across 8 standard datasets (adult, breastcancer, bankruptcy, haberman, heart, mammo, mushroom, spambase) ranging from N=250 to N=32,561.
  > Table 4: Datasets used in the numerical experiments.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_18093db4f08b` | `table_math` | `MEDIUM` | table:table_2 | expected 100% | 27.40% | Percentage column 'CONSTRAINTS' in table_2 sums to 27.40% instead of 100% (tolerance ±0.10%). (`Column 'CONSTRAINTS' percentages (2 rows)`) |
| `flg_3cc8b4caa671` | `table_math` | `MEDIUM` | table:table_2 | expected 100% | 73.50% | Percentage column 'OBJECTIVE' in table_2 sums to 73.50% instead of 100% (tolerance ±0.10%). (`Column 'OBJECTIVE' percentages (2 rows)`) |
| `flg_43e8a02dea72` | `table_math` | `MEDIUM` | table:table_3 | expected 100% | 105.80% | Percentage column '% of Instances that Satisfied' in table_3 sums to 105.80% instead of 100% (tolerance ±0.45%). (`Column '% of Instances that Satisfied' percentages (9 rows)`) |
| `flg_9c6a2d05848a` | `table_math` | `MEDIUM` | table:table_3 | expected 100% | 105.80% | Percentage column 'col_4' in table_3 sums to 105.80% instead of 100% (tolerance ±0.45%). (`Column 'col_4' percentages (9 rows)`) |
| `flg_a116de0b2362` | `table_math` | `MEDIUM` | table:table_3 | expected 100% | 193.30% | Percentage column 'col_2' in table_3 sums to 193.30% instead of 100% (tolerance ±0.45%). (`Column 'col_2' percentages (9 rows)`) |
| `flg_c06622da872f` | `table_math` | `MEDIUM` | table:table_2 | expected 100% | 76.40% | Percentage column 'col_7' in table_2 sums to 76.40% instead of 100% (tolerance ±0.10%). (`Column 'col_7' percentages (2 rows)`) |
| `flg_f0c77d220f0e` | `table_math` | `MEDIUM` | table:table_2 | expected 100% | 24.50% | Percentage column 'col_8' in table_2 sums to 24.50% instead of 100% (tolerance ±0.10%). (`Column 'col_8' percentages (2 rows)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Table 1 Elastic Net hyperparameter grid reports 975,000 instances instead of 741,000 (39 x 1,000 x 19) (`tkt_729f0940a311`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Table 1 (p. 16), the Elastic Net row lists '# Instances' as 975000 while specifying the parameter grid as 39 values of W+ x 1000 values of lambda x 19 values of alpha, which equals 741,000 (a discrepancy of +234,000, equal to 39 x 1000 x 25 from the adjacent SVM rows' 25-value C grid). All other 8 rows of Table 1 match their stated grid products exactly. This is a minor reporting arithmetic error that does not affect SLIM's sleep-apnea model or main findings.

**Evidence Anchors:**
- **Location:** Table 1 (p. 16), Elastic Net row (`table`, file `parsed/tables/table_1.json`)
> 39 values of W + ∈{0.025, 0.05, . . . , 0.975}
- **Location:** Table 1 (p. 16), Elastic Net row (`table`, file `parsed/tables/table_1.json`)
> × 19 values of α ∈{0.05, 0.10, . . . , 0.95}
- **Location:** Table 1 (p. 16), Elastic Net '# Instances' cell (`table`, file `parsed/tables/table_1.json`)
> 975000

**Math / Logic Trace:**

Number of grid points for W+ in {0.025, 0.05, ..., 0.975} = 0.975 / 0.025 = 39. Number of lambda values = 1000. Number of alpha values in {0.05, 0.10, ..., 0.95} = 0.95 / 0.05 = 19. Product = 39 * 1000 * 19 = 741,000. Reported value = 975,000 = 39 * 1000 * 25. Difference = +234,000.

**Reproducible Verification Command:**
- **Working Subdir:** `.` (expected exit code: `0`)
```bash
python3 analysis/verify_table1_instances.py
```
- **Observed Summary:** All rows match except Elastic Net: reported=975000, computed=741000, diff=+234000.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 1 (p. 16), the Elastic Net row lists '# Instances' as 975000 while specifying the parameter grid as 39 values of W+ x 1000 values of lambda x 19 values of alpha, which equals 741,000 (a discrepancy of +234,000, equal to 39 x 1000 x 25 from the adjacent SVM rows' 25-value C grid). All other 8 rows of Table 1 match their stated grid products exactly. This is a minor reporting arithmetic error that does not affect SLIM's sleep-apnea model or main findings.
  - **Anchor (Table 1 (p. 16), Elastic Net row, `table`, `parsed/tables/table_1.json`):**
    > 39 values of W + ∈{0.025, 0.05, . . . , 0.975}
  - **Anchor (Table 1 (p. 16), Elastic Net row, `table`, `parsed/tables/table_1.json`):**
    > × 19 values of α ∈{0.05, 0.10, . . . , 0.95}
  - **Anchor (Table 1 (p. 16), Elastic Net '# Instances' cell, `table`, `parsed/tables/table_1.json`):**
    > 975000
  - **Verification Command (`.`):** `python3 analysis/verify_table1_instances.py` (exit `0` — All rows match except Elastic Net: reported=975000, computed=741000, diff=+234000.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 1 (p. 16) in both parsed/tables/table_1.json and parsed/paper.md. The Elastic Net row specifies 39 values of W+ x 1000 values of lambda x 19 values of alpha = 741,000, yet reports '# Instances' as 975000 (off by +234,000, matching 39 x 1000 x 25 from the adjacent SVM rows). All other 8 rows match exactly. Minor reporting arithmetic error that does not affect SLIM's sleep-apnea model or main findings.
  - **Verification Command (`.`):** `python3 analysis/verify_table1_instances.py` (exit `0` — Confirmed Elastic Net mismatch: reported=975000, computed=741000, diff=+234000.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
