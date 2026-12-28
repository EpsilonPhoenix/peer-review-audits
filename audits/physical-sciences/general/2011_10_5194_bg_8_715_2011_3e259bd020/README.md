# Audit Report: Age structure and disturbance legacy of North American forests

## Executive Summary

- **Paper ID:** `10_5194_bg_8_715_2011_3e259bd020`
- **Status:** `completed`
- **Authors:** Yude Pan, Jing Ming Chen, Richard A. Birdsey, K. McCullough, Liming He, Feng Deng
- **Year:** 2011
- **Venue:** Biogeosciences
- **Discipline:** Physical Sciences
- **DOI:** `10.5194/bg-8-715-2011`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Spatial data integration combining national forest inventories (CanFI, FIA), fire databases (LFDB), and satellite remote sensing (SPOT-VEGETATION, NASA LEDAPS) to produce a continental North American forest age map and area-weighted NEP carbon-uptake tables for the Northeast US.
- **Generated At:** 2026-12-28 22:22:23 UTC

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

- **`C1`** [sec:abstract; sec:methods; Table 1] (Tables: table_1): The paper compiles a continental North American forest age map with companion age standard-deviation map by combining forest inventories, fire records, and satellite disturbance datasets.
  > In this study, we compiled the first continental forest age map of North America by combining forest inventory data, historical fire data, optical satellite data and the dataset from NASA’s Landsat Ecosystem Disturbance Adaptive Processing System (LEDAPS) project.
- **`C2`** [Table 2; Table 3; Table 4] (Tables: table_2, table_3, table_4): Area-weighted NEP for Northeast US forests under current age structure (Table 3a / Table 3b) totals 76,005,763 Mg C yr^-1 (~76 Tg C yr^-1, Table 3) and 60,459,898 Mg C yr^-1 (~61 Tg C yr^-1, Table 4), supporting a regional range of 60-76 Tg C.
  > 76 005 763 Mg C yr−1 ≈76 Tg C yr−1

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [MEDIUM] Table 3a Aspen-birch age 66-75 NEP is 10x too large (849,334 instead of 84,934 Mg C/yr), doubling the Aspen-birch total and inflating the regional total by 764,400 Mg C/yr (`tkt_d17bb49938d8`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Table 3a (area-weighted NEP, Mg C yr^-1), the Aspen-birch age 66-75 cell is reported as 849,334 Mg C/yr. Dividing by the corresponding area in Table 2 (51,475 ha) yields 16.50 Mg C/ha/yr — exactly 10x higher than the monotonic adjacent age-class rates (46-55: 1.82; 56-65: 1.72; 76-85: 1.59; 86-95: 1.54 Mg C/ha/yr) and yielding an impossible (T3a-T3b)/T2 difference of 15.03 vs 0.26 (56-65) and 0.11 (76-85). Because 51,475 * 1.65 = 84,933.75, this is a 10x entry error (849,334 vs 84,934) that propagates directly into the Aspen-birch Total (1,525,713 vs 761,313, a 2.00x inflation) and the Regional total (76,005,763 vs 75,241,363 Mg C/yr, +764,400 Mg C/yr). Note also Table 3b reports 60,459,898 Mg C/yr ≈ 61 Tg C/yr (rounds to 60).

**Evidence Anchors:**
- **Location:** Table 2 (Northeast US area, ha) (`table`, file `parsed/tables/table_2.json`)
> 66–75 | 51 475 | 2 755 381 | 1 456 706 | 28 519 | 389 419 | 171 313
- **Location:** Table 3a (Area-weighted NEP, Mg C/yr) (`table`, file `parsed/tables/table_3.json`)
> 66–75 849 334 | 4 133 072 2 840 577 | 42 779 564 658 | 174 739
- **Location:** Table 3a Totals (`table`, file `parsed/tables/table_3.json`)
> Total 1 525 713 | 34 891 161 32 164 847 | 514 829 5 514 014 | 1 395 199
- **Location:** Table 3a Regional total (`table`, file `parsed/tables/table_3.json`)
> Regional total | 76 005 763 Mg C yr−1 ≈76 Tg C yr−1

**Math / Logic Trace:**

Aspen-birch NEP intensity T3a/T2 (Mg C/ha/yr) by age class: 46-55 = 100,611/55,281 = 1.82; 56-65 = 110,090/64,006 = 1.72; 66-75 = 849,334/51,475 = 16.50; 76-85 = 54,378/34,200 = 1.59; 86-95 = 28,318/18,388 = 1.54. Meanwhile T3b/T2 at 66-75 is 75,668/51,475 = 1.47 (smoothly between 1.46 and 1.48). Thus (T3a-T3b)/T2 jumps from 0.26 (56-65) to 15.03 (66-75) to 0.11 (76-85). Since 51,475 * 1.65 = 84,933.75, replacing 849,334 with 84,934 reduces the Aspen-birch total by 764,400 Mg C/yr (1,525,713 -> 761,313, a 2.00x inflation) and reduces the Regional total from 76,005,763 to 75,241,363 Mg C/yr (~75 Tg C/yr vs reported ~76 Tg C/yr).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_tables_p13.py
```
- **Observed Summary:** T3a/T2 at 66-75 is 16.50 vs 1.72 (56-65) and 1.59 (76-85); 51,475*1.65=84,933.75 vs reported 849,334; Aspen-birch total inflated 2.00x (1,525,713 vs 761,313); Regional total +764,400 Mg C/yr.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 3a (area-weighted NEP, Mg C yr^-1), the Aspen-birch age 66-75 cell is reported as 849,334 Mg C/yr. Dividing by the corresponding area in Table 2 (51,475 ha) yields 16.50 Mg C/ha/yr — exactly 10x higher than the monotonic adjacent age-class rates (46-55: 1.82; 56-65: 1.72; 76-85: 1.59; 86-95: 1.54 Mg C/ha/yr) and yielding an impossible (T3a-T3b)/T2 difference of 15.03 vs 0.26 (56-65) and 0.11 (76-85). Because 51,475 * 1.65 = 84,933.75, this is a 10x entry error (849,334 vs 84,934) that propagates directly into the Aspen-birch Total (1,525,713 vs 761,313, a 2.00x inflation) and the Regional total (76,005,763 vs 75,241,363 Mg C/yr, +764,400 Mg C/yr). Note also Table 3b reports 60,459,898 Mg C/yr ≈ 61 Tg C/yr (rounds to 60).
  - **Anchor (Table 2 (Northeast US area, ha), `table`, `parsed/tables/table_2.json`):**
    > 66–75 | 51 475 | 2 755 381 | 1 456 706 | 28 519 | 389 419 | 171 313
  - **Anchor (Table 3a (Area-weighted NEP, Mg C/yr), `table`, `parsed/tables/table_3.json`):**
    > 66–75 849 334 | 4 133 072 2 840 577 | 42 779 564 658 | 174 739
  - **Anchor (Table 3a Totals, `table`, `parsed/tables/table_3.json`):**
    > Total 1 525 713 | 34 891 161 32 164 847 | 514 829 5 514 014 | 1 395 199
  - **Anchor (Table 3a Regional total, `table`, `parsed/tables/table_3.json`):**
    > Regional total | 76 005 763 Mg C yr−1 ≈76 Tg C yr−1
  - **Verification Command (`analysis`):** `python3 verify_tables_p13.py` (exit `0` — T3a/T2 at 66-75 is 16.50 vs 1.72 (56-65) and 1.59 (76-85); 51,475*1.65=84,933.75 vs reported 849,334; Aspen-birch total inflated 2.00x (1,525,713 vs 761,313); Regional total +764,400 Mg C/yr.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Tables 2, 3a, and 3b. No footnote explains an anomalous 10x jump in Aspen-birch age 66-75 NEP intensity (16.50 vs 1.72 and 1.59 Mg C/ha/yr; (T3a-T3b)/T2 = 15.03 vs 0.26 and 0.11). Because 51,475 * 1.65 = 84,933.75, 849,334 is unambiguously a 10x entry error that doubles the Aspen-birch column total (1,525,713 vs 761,313) and inflates the Regional total by +764,400 Mg C/yr (76.01 vs 75.24 Tg C/yr). Confirmed minor impact since the paper's continental forest age map and overall 60-75 Tg C conclusion remain intact.
  - **Anchor (Table 3a (Area-weighted NEP, Mg C/yr), `table`, `parsed/tables/table_3.json`):**
    > 66–75 849 334 | 4 133 072 2 840 577 | 42 779 564 658 | 174 739
  - **Verification Command (`analysis`):** `python3 verify_tables_p13.py` (exit `0` — T3a/T2 at 66-75 is 16.50 vs 1.72 (56-65) and 1.59 (76-85); 51,475*1.65=84,933.75 vs reported 849,334; Aspen-birch total inflated 2.00x (1,525,713 vs 761,313); Regional total +764,400 Mg C/yr.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
