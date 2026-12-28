# Audit Report: Patient‐reported outcome measures (PROMs): A review of generic and condition‐specific measures and a discussion of trends and issues

## Executive Summary

- **Paper ID:** `10_1111_hex_13254_37bc800b32`
- **Status:** `completed`
- **Authors:** Kate Churruca, Chiara Pomare, Louise A. Ellis, Janet C. Long, Suzanna B. Henderson, Lisa Ellen Murphy, Christopher J. Leahy, Jeffrey Braithwaite
- **Year:** 2021
- **Venue:** Health Expectations
- **Discipline:** Social Sciences
- **DOI:** `10.1111/hex.13254`
- **PMCID:** `PMC8369118`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Rapid critical review across MEDLINE, EMBASE, PsycINFO, CINAHL (1989–2019), grey literature, and snowballing
- **Generated At:** 2026-12-28 21:50:55 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 2 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 2 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Results (sec:hex13254_sec_0012), Table 2] (Tables: hex13254_tbl_0002): From 6,453 database citations (3,450 after deduplication), 255 PROMs were identified plus 200 from additional searches (455 total evaluated), yielding 315 included validated English-language PROMs across 17 disease/generic groups.
  > A further 200 PROMs were identified through additional searches, amounting to 455 PROMs evaluated. Of these, 315 met all inclusion criteria and were included in this review (Appendix S1).
- **`C2`** [Results (sec:hex13254_sec_0012)]: Almost half of included PROMs were originally developed in the USA (n=147, 46.8%), followed by the UK (n=81, 25.8%), Canada (n=29, 9.2%), and Australia (n=12, 3.8%), with 33 (10.5%) validated simultaneously in multiple countries.
  > although almost half had been developed in the United States of America (n = 147, 46.8%), followed by the United Kingdom (n = 81, 25.8%), Canada (n = 29, 9.2%) and Australia (n = 12, 3.8%). Thirty‐three (10.5%) PROMs had been simultaneously validated in multiple countries
- **`C3`** [Results (sec:hex13254_sec_0012), Table 3] (Tables: hex13254_tbl_0002, hex13254_tbl_0003): Validation papers received an overall average of 43.7 citations per year (min=0, max=1102.4, median=11.3, SD=108.1), led by mental health (254.1 cites/yr), generic PROMs (54.7), and blood and metabolic (47.0).
  > Overall, validation papers received an average of 43.7 cites per year, but there was a high degree of skewedness (min = 0, max = 1102.4, mdn = 11.3, SD = 108.1).
- **`C4`** [Results (sec:hex13254_sec_0012)]: Published reports of clinical/policy use were found for 51 (16.2%) PROMs, subsequent research use for 270 (85.7%) PROMs, and no evidence of subsequent use for 45 PROMs.
  > For 51 (16.2%) PROMs, published reports were able to be found online, indicating the use of these PROMs for clinical or policy purposes. Two‐hundred and seventy (85.7%) of the included PROMs had been used in subsequent research studies. This left 45 PROMs with no evidence online to indicate subsequent use following validation

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_6a682e2459e0` | `sample_drift` | `HIGH` | sec:hex13254_sec_0012 | max_N=3450 | min_analysis_N=12 (-3438, -99.7%) | Unexplained sample size drop from 3450 (sec:hex13254_sec_0012) to 12 (sec:hex13254_sec_0012): drop of 3438 observations (99.7%) with no nearby exclusion/attrition explanation. (`n = 3450 (sec:hex13254_sec_0012) -> n = 12 (sec:hex13254_sec_0012)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [LOW] Weighted mean citations/year from Table 2 and Table 3 (44.46) exceeds reported overall mean (43.7) (`tkt_377e238b63bd`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Results report an overall average of 43.7 citations per year across the 315 validation papers. Weighting the 17 condition-group averages in Table 3 by their exact counts in Table 2 (sum = 315) yields 44.46 citations/year (rounding bound [44.41, 44.51] from 1-decimal rounding in Table 3), an excess of 0.76 citations/year (239.4 total cites/year) that cannot be explained by rounding. This could reflect missing citation data, unequal group-level denominators, or an undisclosed weighting/calculation difference (the underlying dataset Appendix S1 is external).

**Evidence Anchors:**
- **Location:** Results (Section 3) (`text`, file `parsed/paper.md`)
> Overall, validation papers received an average of 43.7 cites per year, but there was a high degree of skewedness (min = 0, max = 1102.4, mdn = 11.3, SD = 108.1).

**Math / Logic Trace:**

sum_{g=1}^{17} n_g * mu_g = 42*28.4 + 39*54.7 + 32*39.0 + 30*14.2 + 25*24.8 + 23*254.1 + 22*16.7 + 20*24.5 + 15*15.0 + 14*34.7 + 13*11.5 + 10*7.7 + 10*8.7 + 7*29.4 + 7*30.6 + 4*36.2 + 2*47.0 = 14,004.9. Dividing by N=315 gives 44.46 (worst-case 1-decimal rounding interval [44.41, 44.51]), which differs from reported 43.7 by +0.76 cites/year (239.4 total excess).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_prom_math.py
```
- **Observed Summary:** Weighted mean from Table 2 x Table 3 is 44.46 [44.41, 44.51] vs reported 43.70 (+0.76 cites/yr discrepancy).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Results report an overall average of 43.7 citations per year across the 315 validation papers. Weighting the 17 condition-group averages in Table 3 by their exact counts in Table 2 (sum = 315) yields 44.46 citations/year (rounding bound [44.41, 44.51] from 1-decimal rounding in Table 3), an excess of 0.76 citations/year (239.4 total cites/year) that cannot be explained by rounding. This could reflect missing citation data, unequal group-level denominators, or an undisclosed weighting/calculation difference (the underlying dataset Appendix S1 is external).
  - **Anchor (Results (Section 3), `text`, `parsed/paper.md`):**
    > Overall, validation papers received an average of 43.7 cites per year, but there was a high degree of skewedness (min = 0, max = 1102.4, mdn = 11.3, SD = 108.1).
  - **Verification Command (`analysis`):** `python3 verify_prom_math.py` (exit `0` — Weighted mean from Table 2 x Table 3 is 44.46 [44.41, 44.51] vs reported 43.70 (+0.76 cites/yr discrepancy).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified using Table 2 counts (sum = 315) and Table 3 group means. The weighted average is 44.46 citations/year (worst-case 1-decimal rounding interval [44.41, 44.51]), which exceeds the reported overall mean of 43.7 by 0.76 citations/year (239.4 total excess). No missing citation counts or alternative denominators are disclosed in the text or Table 3. Confirmed minor reporting inconsistency; Appendix S1 is external.
  - **Anchor (Results (Section 3), `text`, `parsed/paper.md`):**
    > Overall, validation papers received an average of 43.7 cites per year, but there was a high degree of skewedness (min = 0, max = 1102.4, mdn = 11.3, SD = 108.1).
  - **Verification Command (`analysis`):** `python3 verify_prom_math.py` (exit `0` — Weighted mean 44.46 [44.41, 44.51] exceeds reported 43.70 by +0.76 cites/year.)

### [LOW] Country-of-origin percentages use denominator 314 instead of the 315 included PROMs (`tkt_438eda80a21d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `sample_size_drift`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Results report USA (n=147, 46.8%), UK (n=81, 25.8%), Canada (n=29, 9.2%), Australia (n=12, 3.8%), and multi-country (n=33, 10.5%). Using the stated total N=315 yields 46.7% for USA (147/315=46.67%) and 25.7% for UK (81/315=25.71%), whereas N=314 reproduces every single reported percentage exactly (46.8%, 25.8%, 9.2%, 3.8%, 10.5%). No missing country value is disclosed in the text.

**Evidence Anchors:**
- **Location:** Results (Section 3) (`text`, file `parsed/paper.md`)
> almost half had been developed in the United States of America (n = 147, 46.8%), followed by the United Kingdom (n = 81, 25.8%), Canada (n = 29, 9.2%) and Australia (n = 12, 3.8%). Thirty‐three (10.5%) PROMs had been simultaneously validated in multiple countries

**Math / Logic Trace:**

USA: 147/315=46.67% vs 147/314=46.82% (reported 46.8%). UK: 81/315=25.71% vs 81/314=25.80% (reported 25.8%). Canada: 29/314=9.24% (9.2%). Australia: 12/314=3.82% (3.8%). Multi-country: 33/314=10.51% (10.5%). Consistent with 1 undisclosed missing observation for country of origin.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_prom_math.py
```
- **Observed Summary:** All five country percentages match N=314 exactly; USA and UK round 0.1 pp lower under N=315.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Results report USA (n=147, 46.8%), UK (n=81, 25.8%), Canada (n=29, 9.2%), Australia (n=12, 3.8%), and multi-country (n=33, 10.5%). Using the stated total N=315 yields 46.7% for USA (147/315=46.67%) and 25.7% for UK (81/315=25.71%), whereas N=314 reproduces every single reported percentage exactly (46.8%, 25.8%, 9.2%, 3.8%, 10.5%). No missing country value is disclosed in the text.
  - **Anchor (Results (Section 3), `text`, `parsed/paper.md`):**
    > almost half had been developed in the United States of America (n = 147, 46.8%), followed by the United Kingdom (n = 81, 25.8%), Canada (n = 29, 9.2%) and Australia (n = 12, 3.8%). Thirty‐three (10.5%) PROMs had been simultaneously validated in multiple countries
  - **Verification Command (`analysis`):** `python3 verify_prom_math.py` (exit `0` — All five country percentages match N=314 exactly; USA and UK round 0.1 pp lower under N=315.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified: all five reported country-of-origin percentages (46.8%, 25.8%, 9.2%, 3.8%, 10.5%) match denominator N=314 exactly (46.82%, 25.80%, 9.24%, 3.82%, 10.51%), whereas N=315 yields 46.7% for USA (147/315=46.67%) and 25.7% for UK (81/315=25.71%). No missing country value is disclosed. Minor denominator inconsistency with no impact on qualitative conclusions.
  - **Anchor (Results (Section 3), `text`, `parsed/paper.md`):**
    > almost half had been developed in the United States of America (n = 147, 46.8%), followed by the United Kingdom (n = 81, 25.8%), Canada (n = 29, 9.2%) and Australia (n = 12, 3.8%). Thirty‐three (10.5%) PROMs had been simultaneously validated in multiple countries
  - **Verification Command (`analysis`):** `python3 verify_prom_math.py` (exit `0` — All five country percentages match N=314; USA and UK differ by 0.1 pp under N=315.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
