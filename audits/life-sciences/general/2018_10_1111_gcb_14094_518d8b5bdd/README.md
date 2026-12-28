# Audit Report: Prediction of enteric methane production, yield, and intensity in dairy cattle using an intercontinental database

## Executive Summary

- **Paper ID:** `10_1111_gcb_14094_518d8b5bdd`
- **Status:** `completed`
- **Authors:** Mutian Niu, Ermias Kebreab, Alexander Nikolov Hristov, Joonpyo Oh, Claudia Arndt, A. Bannink, A.R. Bayat, André F. Brito, Tommy M. Boland, D. P. Casper, Les A. Crompton, Jan Dijkstra, Maguy Eugène, Philip C. Garnsworthy, Md Najmul Haque, Anne Louise Frydendahl Hellwing, Pekka J Huhtanen, Michael Kreuzer, Bjoern Kuhla, Peter Lund, Jørgen Øgaard Madsen, Cécile Martin, Shelby C. McClelland, Mark McGee, Peter J. Moate, Stefan M. Muetzel, Camila Muñoz, Padraig O’Kiely, Nico Peiren, C.K. Reynolds, Angela Schwarm, Kevin J. Shingfield, Tonje Marie Storlien, Martin Riis Weisbjerg, David R. Yáñez-Ruíz, Zhongtang Yu
- **Year:** 2018
- **Venue:** Global Change Biology
- **Discipline:** Life Sciences
- **DOI:** `10.1111/gcb.14094`
- **PMCID:** `PMC6055644`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Linear mixed-effects regression models (random study effect) predicting enteric methane production, yield, and intensity across an intercontinental dairy cattle database (EU, US, AU), evaluated via cross-validation metrics (RMSPE%, RSR, MB%, SB%, CCC)
- **Generated At:** 2026-12-28 22:20:07 UTC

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

- **`C1`** [Section 2 / Table 1] (Tables: gcb14094_tbl_0001): The refined complete intercontinental database comprises n=2,566 records (EU n=1,423, US n=1,084, plus AU), with mean CH4 production of 369 g/day (SD 100.7), EU 392 g/day (SD 88.8), and US 340 g/day (SD 109.3).
  > Table 1: Summary statistics of the refined complete data set in different regions
- **`C2`** [Results / Tables 2-4] (Tables: gcb14094_tbl_0002, gcb14094_tbl_0003, gcb14094_tbl_0004): Intercontinental, EU, and US CH4 production prediction equations (Equations 1-35) achieve RMSPE of 14.8%-23.8% and RSR of 0.62-0.81 across regions, including US Equation (35) (Animal_no_DMI_C, n=1,084).
  > The RMSPE to standard deviation of observed values ratio (RSR) was calculated as shown in Equation (vii),
- **`C3`** [Results / Tables 5-6] (Tables: gcb14094_tbl_0005, gcb14094_tbl_0006): Intercontinental prediction equations for CH4 yield (g/kg DMI, Table 5) and CH4 intensity (g/kg ECM, Table 6) show lower predictive power (RSR 0.88-1.00, CCC 0.04-0.37) than production equations.
  > Similarly, smaller RSR indicates better model predictive ability given the variability of data.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_2c5ca28bc410` | `sample_drift` | `HIGH` | sec:gcb14094_sec_0003 | max_N=3015 | min_analysis_N=32 (-2983, -98.9%) | Unexplained sample size drop from 3015 (sec:gcb14094_sec_0003) to 32 (sec:gcb14094_sec_0003): drop of 2983 observations (98.9%) with no nearby exclusion/attrition explanation. (`n = 3,015 (sec:gcb14094_sec_0003) -> n = 32 (sec:gcb14094_sec_0003)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Table 4 Eq. (35) US reports RSR=0.72 despite RMSPE=21.1% implying RSR=0.66 (`tkt_cca13b232c26`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Across 153 evaluation rows in Tables 2-6, 152 satisfy the identity RSR = (RMSPE%/100) * mean_obs / SD_obs within +/-0.025 using Table 1's regional means and SDs. The sole outlier is Table 4, Eq. (35) (Animal_no_DMI_C) evaluated on US (mean=340, SD=109.3), where RMSPE=21.1% implies RSR=0.656 (0.66) rather than the reported 0.72 (diff +0.064). Equivalently, RSR=0.72 implies RMSPE=23.1%, which aligns more closely with the lower CCC=0.66 reported on that row.

**Evidence Anchors:**
- **Location:** Table 4, Equation (35), US row (`table`, file `parsed/tables/gcb14094_tbl_0004.json`)
> 1,084 | US | 21.1 | 0.72 | 0.08 | 0.23 | 0.66
- **Location:** Table 1, CH4 (g/day per cow) row (`table`, file `parsed/tables/gcb14094_tbl_0001.json`)
> CH4 (g/day per cow) | 369 | 79 | 729 | 100.7 | 392 | 169 | 701 | 88.8 | 340 | 79 | 729 | 109.3

**Math / Logic Trace:**

By definition (Eq. vii), RSR = RMSPE / S_o = (RMSPE% / 100) * mean_o / S_o. For US CH4 production (Table 1: mean_o = 340 g/day, S_o = 109.3 g/day), RMSPE% = 21.1% yields RSR = 0.211 * 340 / 109.3 = 0.656 (~0.66), differing from reported 0.72 by +0.064. Conversely, RSR = 0.72 implies RMSPE% = 0.72 * 109.3 / 340 * 100 = 23.15%. By contrast, Eq. (25) US has RMSPE=21.0% and RSR=0.65.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Across 153 evaluation rows in Tables 2-6, 152 satisfy the identity RSR = (RMSPE%/100) * mean_obs / SD_obs within +/-0.025 using Table 1's regional means and SDs. The sole outlier is Table 4, Eq. (35) (Animal_no_DMI_C) evaluated on US (mean=340, SD=109.3), where RMSPE=21.1% implies RSR=0.656 (0.66) rather than the reported 0.72 (diff +0.064). Equivalently, RSR=0.72 implies RMSPE=23.1%, which aligns more closely with the lower CCC=0.66 reported on that row.
  - **Anchor (Table 4, Equation (35), US row, `table`, `parsed/tables/gcb14094_tbl_0004.json`):**
    > 1,084 | US | 21.1 | 0.72 | 0.08 | 0.23 | 0.66
  - **Anchor (Table 1, CH4 (g/day per cow) row, `table`, `parsed/tables/gcb14094_tbl_0001.json`):**
    > CH4 (g/day per cow) | 369 | 79 | 729 | 100.7 | 392 | 169 | 701 | 88.8 | 340 | 79 | 729 | 109.3
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 1 (US CH4 mean=340, SD=109.3) and Table 4 Eq. (35) US (RMSPE=21.1%, RSR=0.72). By Eq. (vii), RSR = 0.211 * 340 / 109.3 = 0.656 (~0.66), differing from reported 0.72 by +0.064—the sole mismatch among 153 checked rows across Tables 2-6.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
