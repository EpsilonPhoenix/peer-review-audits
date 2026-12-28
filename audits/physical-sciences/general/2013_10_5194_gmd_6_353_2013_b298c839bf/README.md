# Audit Report: Air quality modelling using the Met Office Unified Model (AQUM OS24-26): model description and initial evaluation

## Executive Summary

- **Paper ID:** `10_5194_gmd_6_353_2013_b298c839bf`
- **Status:** `completed`
- **Authors:** Nick Savage, Paul Agnew, L. S. Davis, Carlos Ordóñez, R. Thorpe, C. E. Johnson, Fiona M. O’Connor, Mohit Dalvi
- **Year:** 2013
- **Venue:** Geoscientific model development
- **Discipline:** Physical Sciences
- **DOI:** `10.5194/gmd-6-353-2013`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Model-to-observation verification study comparing AQUM operational air quality forecasts (and MACC ensemble / nested boundary-condition configurations) against automated UK surface monitoring sites over 1 May 2010–30 April 2011 and selected ozone episodes.
- **Generated At:** 2026-12-28 22:24:29 UTC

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

- **`C1`** [Abstract and Table 2 (page 8)] (Tables: table_2): Over the year-long trial (1 May 2010–30 April 2011), AQUM over-predicts ozone with a mean bias of 8.38 μg m⁻³ (RMSE 22.80, r = 0.68, 55 sites) and under-predicts NO2 (-6.10), PM10 (-9.17), and PM2.5 (-3.41).
  > Table 2. Model performance metrics for the period 1 May 2010–
- **`C2`** [Table 7 (page 16)] (Tables: table_7): In the 5-month comparison with the MACC ensemble (Table 7, 60 sites), AQUM ozone has Mean observation = 44.71 μg m⁻³, Mean model = 60.99 μg m⁻³, Bias = 13.28 μg m⁻³, and RMSE = 22.66 μg m⁻³, whereas MACC has Mean observation = 47.75, Mean model = 51.85, Bias = 4.10, and RMSE = 15.71.
  > Table 7. AQUM performance metrics for ozone forecasts over the
- **`C3`** [Table 3 (page 8)] (Tables: table_3): Seasonal ozone performance shows highest bias in summer (20.03 μg m⁻³, RMSE 26.69) and lowest bias in winter (-0.41 μg m⁻³, RMSE 19.19).
  > Table 3. Seasonal variation of model performance metrics for ozone

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Table 7 AQUM Mean observation (44.71) contradicts Bias (13.28) and Mean model (60.99) by exactly 3.00 μg m⁻³ (`tkt_97d8a32bf630`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Table 7 (page 16), AQUM reports Mean observation = 44.71 μg m⁻³, Mean model = 60.99 μg m⁻³, and Bias = 13.28 μg m⁻³. Exact arithmetic gives Mean model − Mean observation = 60.99 − 44.71 = 16.28 μg m⁻³, which differs from the reported Bias by exactly 3.00 μg m⁻³ (while the other 17/18 columns across Tables 2–7 satisfy Bias = Mean model − Mean observation within 0.02 μg m⁻³). The exact RMSE identity (RMSE² = Bias² + SD_obs² + SD_mod² − 2r·SD_obs·SD_mod) confirms Bias = 13.28 (yielding RMSE = 22.73 vs. reported 22.66; using 16.28 yields 24.61) and implies Mean observation should be 47.71 μg m⁻³, matching the MACC Ensemble Mean observation of 47.75 on the same 60 sites.

**Evidence Anchors:**
- **Location:** Table 7, AQUM Bias (page 16) (`table`)
> 13.28
- **Location:** Table 7, AQUM Mean observation (page 16) (`table`)
> 44.71
- **Location:** Table 7, AQUM Mean model (page 16) (`table`)
> 60.99

**Math / Logic Trace:**

By definition, Bias = Mean_model − Mean_obs. For Table 7 AQUM: 60.99 − 44.71 = 16.28 ≠ 13.28 (discrepancy = −3.00 μg m⁻³). Check via exact variance decomposition RMSE = sqrt(Bias² + SD_obs² + SD_mod² − 2·r·SD_obs·SD_mod) with r = 0.62, SD_obs = 21.04, SD_mod = 21.29: Bias = 13.28 gives RMSE = 22.73 (matches reported 22.66 within rounding of r), whereas Bias = 16.28 gives RMSE = 24.61 (off by 1.95). Therefore Mean_obs has a digit typo: 44.71 instead of 60.99 − 13.28 = 47.71, which also matches MACC Ensemble Mean_obs = 47.75 on the same 60 sites.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 7 (page 16), AQUM reports Mean observation = 44.71 μg m⁻³, Mean model = 60.99 μg m⁻³, and Bias = 13.28 μg m⁻³. Exact arithmetic gives Mean model − Mean observation = 60.99 − 44.71 = 16.28 μg m⁻³, which differs from the reported Bias by exactly 3.00 μg m⁻³ (while the other 17/18 columns across Tables 2–7 satisfy Bias = Mean model − Mean observation within 0.02 μg m⁻³). The exact RMSE identity (RMSE² = Bias² + SD_obs² + SD_mod² − 2r·SD_obs·SD_mod) confirms Bias = 13.28 (yielding RMSE = 22.73 vs. reported 22.66; using 16.28 yields 24.61) and implies Mean observation should be 47.71 μg m⁻³, matching the MACC Ensemble Mean observation of 47.75 on the same 60 sites.
  - **Anchor (Table 7, AQUM Bias (page 16), `table`):**
    > 13.28
  - **Anchor (Table 7, AQUM Mean observation (page 16), `table`):**
    > 44.71
  - **Anchor (Table 7, AQUM Mean model (page 16), `table`):**
    > 60.99
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 7 (page 16): AQUM reports Mean observation = 44.71, Mean model = 60.99, and Bias = 13.28, leaving a 3.00 μg m⁻³ discrepancy (60.99 - 44.71 = 16.28). The exact RMSE identity matches Bias = 13.28 (22.73 vs reported 22.66; using 16.28 gives 24.61), and MACC Ensemble on the same 60 sites has Mean observation = 47.75, confirming 44.71 is a digit typo for 47.71. Severity is minor because it is a localized typo that does not alter conclusions.
  - **Anchor (Table 7, AQUM Mean observation (page 16), `table`):**
    > 44.71


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
