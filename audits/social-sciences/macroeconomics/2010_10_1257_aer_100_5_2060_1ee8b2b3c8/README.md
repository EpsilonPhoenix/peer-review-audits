# Audit Report: Inherited Trust and Growth

## Executive Summary

- **Paper ID:** `10_1257_aer_100_5_2060_1ee8b2b3c8`
- **Status:** `completed`
- **Authors:** Yann Algan, Pierre Cahuc
- **Year:** 2010
- **Venue:** American Economic Review
- **Discipline:** Social Sciences
- **DOI:** `10.1257/aer.100.5.2060`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Two-period within-country fixed effects panel regression (1935 and 2000) using inherited trust of second-, third-, and fourth-generation US immigrants (GSS 1977-2004, N=11,026) as a time-varying proxy for inherited trust in source countries.
- **Generated At:** 2026-12-28 21:57:30 UTC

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
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Table I] (Tables: table_i): Inherited trust of US immigrants' descendants varies significantly across source countries and over time (1935 vs 2000), estimated on N=11,026 GSS observations across 24 source countries plus Africa.
  > Swedish ancestors - 1935 : Reference
- **`C2`** [Table 6] (Tables: table_8): Within-country changes in inherited trust between 1935 and 2000 are strongly positively associated with income per capita (Table 6, N=48 or N=46 excluding Africa), with coefficients between 23,930.95*** and 41,007.70***.
  > Inherited trust in 1935 and 2000
- **`C3`** [Table 11] (Tables: table_11_2): The positive effect of inherited trust on income per capita persists after adding cultural controls in Table 11 (N=46, R2=0.87-0.90), including inherited attitudes toward work, business confidence, government intervention, and gender division of work.
  > Table 11—Inherited Trust and Income Per Capita in 1935 and 2000: Additional Controls (I)
- **`C4`** [Table 12] (Tables: table_15): The positive effect of inherited trust on income per capita persists after adding preschool enrollment, nonreligious share, and religious fractionalization in Table 12 (N=46, R2=0.68-0.83).
  > Table 12—Inherited Trust and Income Per Capita in 1935 and 2000: Additional Controls (II)

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_eb50757fc1ef` | `sample_drift` | `HIGH` | sec:results | max_N=11026 | min_analysis_N=10 (-11016, -99.9%) | Unexplained sample size drop from 11026 (table:table_i) to 10 (sec:results): drop of 11016 observations (99.9%) with no nearby exclusion/attrition explanation. (`Observations [] = 11026 (table:table_i) -> 10 observations (sec:results)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [HIGH] Severe significance star mismatches in Tables 11 and 12 (e.g., t=0.25 marked **, t=-1.40 marked **, t=-1.06 marked *) (`tkt_4684bb62bfac`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `statcheck_decision_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Checking reported coef/SE ratios against significance stars in Tables 11 and 12 (both N=46 with country fixed effects) reveals multiple impossible star assignments using the normal approximation as a lower bound on two-tailed t-distribution p-values: (1) Table 12 Col (2), Initial income per capita 1870 and 1930: 0.24** (SE 0.95), t = +0.253, p >= 0.8006; (2) Table 11 Col (2), Political institutions 1930 and 2000: -134.57** (SE 95.97), t = -1.402, p >= 0.1609; (3) Table 11 Col (3), Political institutions 1930 and 2000: -120.21* (SE 113.74), t = -1.057, p >= 0.2906; (4) Table 11 Col (5), Inherited trust 1935 and 2000: 31,429.61* (SE 10,778.15), t = +2.916, p_normal = 0.0035 (under-starred as * rather than **). These errors distort control significance in Tables 11 and 12, though the core positive inherited-trust finding remains statistically significant in all specifications.

**Evidence Anchors:**
- **Location:** Table 12 (`table`)
> Table 12—Inherited Trust and Income Per Capita in 1935 and 2000: Additional Controls (II)
- **Location:** Table 11, Col (2), Political institutions in 1930 and 2000 (`table`)
> −134.57**
- **Location:** Table 11, Col (3), Political institutions in 1930 and 2000 (`table`)
> −120.21*

**Math / Logic Trace:**

For any finite df, the two-tailed t-distribution p-value exceeds the standard normal two-tailed p-value erfc(|t|/sqrt(2)). Computing t = coef / SE: Table 12 Col (2) Initial income: 0.24 / 0.95 = +0.253 -> p_normal = 0.8006 (reported **, p<0.05). Table 11 Col (2) Political institutions: -134.57 / 95.97 = -1.402 -> p_normal = 0.1609 (reported **, p<0.05). Table 11 Col (3) Political institutions: -120.21 / 113.74 = -1.057 -> p_normal = 0.2906 (reported *, p<0.10). Table 11 Col (5) Inherited trust: 31429.61 / 10778.15 = +2.916 -> p_normal = 0.0035 (reported *).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_star_mismatches.py
```
- **Observed Summary:** 3 over-starred (p_normal = 0.8006, 0.1609, 0.2906) and 1 under-starred (t=2.916, p_normal=0.0035) coefficients in Tables 11 and 12.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Checking reported coef/SE ratios against significance stars in Tables 11 and 12 (both N=46 with country fixed effects) reveals multiple impossible star assignments using the normal approximation as a lower bound on two-tailed t-distribution p-values: (1) Table 12 Col (2), Initial income per capita 1870 and 1930: 0.24** (SE 0.95), t = +0.253, p >= 0.8006; (2) Table 11 Col (2), Political institutions 1930 and 2000: -134.57** (SE 95.97), t = -1.402, p >= 0.1609; (3) Table 11 Col (3), Political institutions 1930 and 2000: -120.21* (SE 113.74), t = -1.057, p >= 0.2906; (4) Table 11 Col (5), Inherited trust 1935 and 2000: 31,429.61* (SE 10,778.15), t = +2.916, p_normal = 0.0035 (under-starred as * rather than **). These errors distort control significance in Tables 11 and 12, though the core positive inherited-trust finding remains statistically significant in all specifications.
  - **Anchor (Table 12, `table`):**
    > Table 12—Inherited Trust and Income Per Capita in 1935 and 2000: Additional Controls (II)
  - **Anchor (Table 11, Col (2), Political institutions in 1930 and 2000, `table`):**
    > −134.57**
  - **Anchor (Table 11, Col (3), Political institutions in 1930 and 2000, `table`):**
    > −120.21*
  - **Verification Command (`analysis`):** `python3 verify_star_mismatches.py` (exit `0` — 3 over-starred (p_normal = 0.8006, 0.1609, 0.2906) and 1 under-starred (t=2.916, p_normal=0.0035) coefficients in Tables 11 and 12.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Tables 11 and 12. Even under the standard normal lower bound (exact finite-df t-distribution p-values are strictly larger), three control coefficients are clearly over-starred (Table 12 Col 2 Initial income: 0.24/0.95 = 0.253, p_normal = 0.8006, marked **; Table 11 Col 2 Political institutions: -134.57/95.97 = -1.402, p_normal = 0.1609, marked **; Table 11 Col 3 Political institutions: -120.21/113.74 = -1.057, p_normal = 0.2906, marked *), and Table 11 Col 5 Inherited trust (31,429.61/10,778.15 = 2.916, p_normal = 0.0035) is under-starred as *. No footnote indicates non-standard star thresholds or one-tailed tests. Core positive inherited-trust conclusion remains intact, making this a major reporting flaw in Tables 11 and 12.
  - **Anchor (Table 12, `table`):**
    > Table 12—Inherited Trust and Income Per Capita in 1935 and 2000: Additional Controls (II)
  - **Verification Command (`analysis`):** `python3 verify_star_mismatches.py` (exit `0` — Confirmed 3 over-starred (p_normal = 0.8006, 0.1609, 0.2906) and 1 under-starred (t=2.916) coefficients in Tables 11 and 12.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
