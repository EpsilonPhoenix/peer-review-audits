# Audit Report: Political Aid Cycles

## Executive Summary

- **Paper ID:** `10_1257_aer_102_7_3516_9ff2935bff`
- **Status:** `completed`
- **Authors:** Michael Faye, Paul Niehaus
- **Year:** 2012
- **Venue:** American Economic Review
- **Discipline:** Social Sciences
- **DOI:** `10.1257/aer.102.7.3516`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Web appendix for panel fixed-effects regressions (donor-recipient, year, donor-year fixed effects; multi-way clustered SE by donor, recipient, and year) testing political aid cycles around recipient executive elections.
- **Generated At:** 2026-12-28 22:23:48 UTC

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
| Flags by Severity | medium: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [sec:specifications_exploiting_election_timing_one_wa; Table A.1] (Tables: table_1): Using election timing (available for 268 of 274 elections), Table A.1 reports statistically significant political aid cycles for both early (first 6 months) and late (last 6 months) elections, but not for first-3-months elections.
  > We estimate larger aid cycles for elections that take place later in the year, but economically and statistically significant cycles around early elections as well.
- **`C2`** [sec:specifications_using_aid_disbursements_our_prima; Table A.2] (Tables: table_2): Using aid disbursements instead of commitments (Table A.2), political aid cycles remain positive and statistically significant across specifications (N=15,315 / 13,495).
  > Estimated political cycles in aid disbursements are smaller than estimated cycles in commitments, but they remain economically and statistically significant.
- **`C3`** [sec:dropping_individual_observations_a_simple_way_to; sec:results] (Tables: table_4, table_5, table_6): Dropping 3 outlier observations (Table A.5) or the largest 3/5 aid recipients (Tables A.6, A.7) reduces magnitude but preserves positive estimated political aid cycles.
  > dropping these outliers reduces the estimated magnitude of aid cycles but they remain economically and statistically significant.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_1e60652975c2` | `sample_drift` | `MEDIUM` | table:table_1 | max_N=15315 | min_analysis_N=14435 (-880, -5.7%) | Unexplained sample size drop from 15315 (table:table_4) to 14435 (table:table_1): drop of 880 observations (5.7%) with no nearby exclusion/attrition explanation. (`N [I] = 15315 (table:table_4) -> N [Early = First 6 Months] = 14435 (table:table_1)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [MEDIUM] Degenerate zero standard errors (0.000***) reported under three-way clustering in Tables A.1 and A.2, including the key early-election interaction (`tkt_44e5c1af2acd`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Multiple regression coefficients in the web appendix report standard errors of exactly (0.000)*** under multi-way clustering by donor, recipient, and year (e.g., Table A.1 col 1 UN * Early Election = 25.946 (0.000)***; Table A.2 GDP = 0.218, 0.225, 0.224 (0.000)***; additional (0.000) SEs appear in Tables A.6 and A.8). Under Cameron-Gelbach-Miller multi-way clustering, non-positive-semidefinite variance estimates are frequently clamped at zero, producing undefined t-statistics and spurious *** (p<0.01) stars. This directly affects the paper's key claim in Table A.1 that early-year (first 6 months) elections exhibit statistically significant aid cycles: substituting the adjacent column's SE (14.401) gives t=1.802 (p=0.0716), not p<0.01.

**Evidence Anchors:**
- **Location:** Table A.1 (p. 5) (`table`, file `parsed/tables/table_1.json`)
> UN * Early Election | 25.946 | 3.316
- **Location:** Table A.1 (p. 5) (`table`, file `parsed/tables/table_1.json`)
> (0.000)∗∗∗ | (14.401)
- **Location:** Table A.2 (`table`, file `parsed/tables/table_2.json`)
> GDP 0.218 0.225 0.224 (0.000)∗∗∗ (0.000)∗∗∗ (0.000)∗∗∗
- **Location:** Table A.1 footnote (p. 5) (`footnote`, file `parsed/paper.md`)
> Robust standard errors in parenthesis are multi-way clustered by donor, recipient and year.

**Math / Logic Trace:**

In Table A.1 col 1, UN * Early Election = 25.946 with SE = 0.000*** (t = 25.946/0.000 is undefined). In Table A.2 cols 3, 6, 9, GDP = 0.218, 0.225, 0.224 all report SE = 0.000***. A genuine zero standard error for a non-constant regressor with N=14,435 to 15,315 is statistically impossible and reflects negative variance truncation from non-PSD three-way clustering. Comparing Table A.1 col 1 point estimate (25.946) against col 2's SE for the same interaction structure (14.401) yields t = 1.802, two-sided p = 0.0716 (failing p<0.05 and p<0.01).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_zero_se_p14.py
```
- **Observed Summary:** 4 degenerate 0.000*** SE entries in Tables A.1-A.2; sensitivity t=25.946/14.401=1.802 (p=0.0716, not p<0.01).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Multiple regression coefficients in the web appendix report standard errors of exactly (0.000)*** under multi-way clustering by donor, recipient, and year (e.g., Table A.1 col 1 UN * Early Election = 25.946 (0.000)***; Table A.2 GDP = 0.218, 0.225, 0.224 (0.000)***; additional (0.000) SEs appear in Tables A.6 and A.8). Under Cameron-Gelbach-Miller multi-way clustering, non-positive-semidefinite variance estimates are frequently clamped at zero, producing undefined t-statistics and spurious *** (p<0.01) stars. This directly affects the paper's key claim in Table A.1 that early-year (first 6 months) elections exhibit statistically significant aid cycles: substituting the adjacent column's SE (14.401) gives t=1.802 (p=0.0716), not p<0.01.
  - **Anchor (Table A.1 (p. 5), `table`, `parsed/tables/table_1.json`):**
    > UN * Early Election | 25.946 | 3.316
  - **Anchor (Table A.1 (p. 5), `table`, `parsed/tables/table_1.json`):**
    > (0.000)∗∗∗ | (14.401)
  - **Anchor (Table A.2, `table`, `parsed/tables/table_2.json`):**
    > GDP 0.218 0.225 0.224 (0.000)∗∗∗ (0.000)∗∗∗ (0.000)∗∗∗
  - **Anchor (Table A.1 footnote (p. 5), `footnote`, `parsed/paper.md`):**
    > Robust standard errors in parenthesis are multi-way clustered by donor, recipient and year.
  - **Verification Command (`analysis`):** `python3 verify_zero_se_p14.py` (exit `0` — 4 degenerate 0.000*** SE entries in Tables A.1-A.2; sensitivity t=25.946/14.401=1.802 (p=0.0716, not p<0.01).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in Tables A.1 and A.2. No footnote explains degenerate (0.000)*** standard errors; they reflect negative variance truncation under non-PSD three-way clustering (donor, recipient, year). This directly compromises the reported p<0.01 significance claim for UN * Early Election (First 6 Months) in Table A.1 col 1 (sensitivity with col 2 SE=14.401 gives t=1.802, p=0.0716). Note: forensics flag flg_1e60652975c2 (15,315 -> 14,435) is a false positive explained in the text by election timing data being available for 268 of 274 elections.
  - **Anchor (Table A.1 (p. 5), `table`, `parsed/tables/table_1.json`):**
    > UN * Early Election | 25.946 | 3.316
  - **Verification Command (`analysis`):** `python3 verify_zero_se_p14.py` (exit `0` — 4 degenerate 0.000*** SE entries in Tables A.1-A.2; sensitivity t=25.946/14.401=1.802 (p=0.0716, not p<0.01).)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
