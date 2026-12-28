# Audit Report: Global-scale evaluation of 22 precipitation datasets using gauge observations and hydrological modeling

## Executive Summary

- **Paper ID:** `10_5194_hess_21_6201_2017_fb308d07a5`
- **Status:** `completed`
- **Authors:** Hylke E. Beck, Noemi Vergopolan, Ming Pan, Vincenzo Levizzani, Albert I. J. M. van Dijk, Graham P. Weedon, Luca Brocca, Florian Pappenberger, George J. Huffman, Eric F. Wood
- **Year:** 2017
- **Venue:** Hydrology and earth system sciences
- **Discipline:** Physical Sciences
- **DOI:** `10.5194/hess-21-6201-2017`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Observational benchmark evaluation: 13 non-gauge-corrected gridded precipitation (P) datasets evaluated against 76,086 daily gauge records (2000-2016) across temporal and climate-index metrics; 9 gauge-corrected P datasets evaluated via lumped HBV conceptual hydrological model calibration (NSE on 3-day mean discharge Q) across 9,053 catchments (<50,000 km^2, 2000-2012), with 8,220 catchments summarized across all datasets in Table 3.
- **Generated At:** 2026-12-28 22:10:07 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 4 total (3 passed, 1 failed)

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

- **`C1`** [Abstract; Section 3.1; Table 2] (Tables: Table 2): Among the 13 uncorrected precipitation datasets evaluated against 76,086 daily gauges, MSWEP-ng V1.2 and V2.0 achieved the best temporal correlations (R3day, Rmonthly, RSPI-6), followed by reanalyses and CHIRP V2.0, passive microwave/soil-moisture estimates, and thermal infrared estimates.
  > Among the uncorrected P datasets, the satellite- and reanalysis-based MSWEP-ng V1.2 and V2.0 datasets generally showed the best temporal correlations with the gauge observations
- **`C2`** [Abstract; Section 3.1; Table 2] (Tables: Table 2): MSWEP-ng V2.0 achieved the lowest median annual precipitation trend error, and two reanalyses (ERA-Interim and JRA-55) achieved lower trend errors than all satellite-only datasets.
  > Two of the three reanalyses (ERA-Interim and JRA-55) unexpectedly obtained lower trend errors than the satellite datasets.
- **`C3`** [Abstract; Section 3.3; Table 3] (Tables: table_1): Among the 9 gauge-corrected precipitation datasets evaluated via HBV calibration, MSWEP V2.0, MSWEP V1.2, and CPC Unified (incorporating daily gauge data) achieved the highest overall median calibration NSE scores and performed best in the largest shares of catchments.
  > The overall performance ranking of the datasets from best to worst (% of catchments in which the dataset performed best between parentheses) is MSWEP V2.0 (45.5 %), MSWEP V1.2 (21.5 %), CPC Unified (15.9 %), WFDEI-CRU (5.0 %), TMPA 3B42 V7 (3.3 %), CMORPH-CRT V1.0 (2.6 %), CHIRPS V2.0 (2.5 %), PERSIANN-CDR V1R1 (2.1 %), and GPCP-1DD V1.2 (1.6 %).
- **`C4`** [Abstract; Section 3.3; Table 3] (Tables: table_1): The paper claims that gauge-corrected datasets directly incorporating temporally coarser gauge data (CHIRPS V2.0, GPCP-1DD V1.2, TMPA 3B42 V7, and WFDEI-CRU) outperformed PERSIANN-CDR V1R1, which indirectly incorporates gauge data through GPCP.
  > Next best results were obtained with P estimates directly incorporating temporally coarser gauge data (CHIRPS V2.0, GPCP-1DD V1.2, TMPA 3B42 V7, and WFDEI-CRU), which in turn outperformed the one indirectly incorporating gauge data through another multi-source dataset (PERSIANN-CDR V1R1).
- **`C5`** [Section 3.2; Table 2] (Tables: Table 2): MSWEP-ng V2.0 substantially outperformed all other uncorrected datasets in annual number of dry days error and 99th/99.9th percentile daily P errors due to CDF corrections introduced in V2.
  > In terms of the annual number of dry days, the datasets exhibited a particularly large spread in performance, with MSWEP-ng V2.0 outperforming the other datasets by a sub-stantial margin (Table 2 and Fig. S7).

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_34903e44e79d` | `sample_drift` | `HIGH` | sec:methods_2 | max_N=51271 | min_analysis_N=24815 (-26456, -51.6%) | Unexplained sample size drop from 51271 (sec:methods_2) to 24815 (sec:methods_2): drop of 26456 observations (51.6%) with no nearby exclusion/attrition explanation. (`n = 51271 (sec:methods_2) -> n = 24815 (sec:methods_2)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [MEDIUM] GPCP-1DD V1.2 underperforms PERSIANN-CDR V1R1 despite Abstract and Section 3.3 claiming the opposite (`tkt_b14477d3ee83`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Both the Abstract and Section 3.3 claim that gauge-corrected datasets directly incorporating temporally coarser gauge data—explicitly naming CHIRPS V2.0, GPCP-1DD V1.2, TMPA 3B42 V7, and WFDEI-CRU—outperformed PERSIANN-CDR V1R1, which indirectly incorporates gauge data via GPCP. However, in the paper's own Table 3 (p. 11) and Section 3.3 best-catchment share ranking, GPCP-1DD V1.2 actually scores strictly below PERSIANN-CDR V1R1 overall (median NSE 0.27 vs 0.31; best in 1.6% vs 2.1% of catchments). Across the five Köppen-Geiger climate zones, GPCP-1DD V1.2 trails in Tropical (A: 0.22 vs 0.26, n=289), Temperate (C: 0.27 vs 0.30, n=3,491), and Cold (D: 0.28 vs 0.33, n=4,041), ties in Dry (B: 0.12 vs 0.12, n=384), and leads only in Polar (E: 0.23 vs 0.19, n=14).

**Evidence Anchors:**
- **Location:** Abstract (`text`)
> Next best results were obtained with P estimates directly incorporating temporally coarser gauge data (CHIRPS V2.0, GPCP-1DD V1.2, TMPA 3B42 V7, and WFDEI-CRU), which in turn outperformed the one indirectly incorporating gauge data through another multi-source dataset (PERSIANN-CDR V1R1).
- **Location:** Section 3.3 (`text`)
> The overall performance ranking of the datasets from best to worst (% of catchments in which the dataset performed best between parentheses) is MSWEP V2.0 (45.5 %), MSWEP V1.2 (21.5 %), CPC Unified (15.9 %), WFDEI-CRU (5.0 %), TMPA 3B42 V7 (3.3 %), CMORPH-CRT V1.0 (2.6 %), CHIRPS V2.0 (2.5 %), PERSIANN-CDR V1R1 (2.1 %), and GPCP-1DD V1.2 (1.6 %).
- **Location:** Table 3 (p. 11) (`table`)
> All | 8220 | 0.45 | 0.17 | 0.54 | 0.27 | 0.58 | 0.62 | 0.31 | 0.41 | 0.35

**Math / Logic Trace:**

Compare GPCP-1DD V1.2 against PERSIANN-CDR V1R1 across all reported summary metrics:
- Table 3 All (n=8220): 0.27 - 0.31 = -0.04
- Tropical (A, n=289): 0.22 - 0.26 = -0.04
- Dry (B, n=384): 0.12 - 0.12 = 0.00
- Temperate (C, n=3491): 0.27 - 0.30 = -0.03
- Cold (D, n=4041): 0.28 - 0.33 = -0.05
- Polar (E, n=14): 0.23 - 0.19 = +0.04
- Best-catchment share (Section 3.3): 1.6% - 2.1% = -0.5 pp.
On both primary overall metrics, GPCP-1DD V1.2 ranks strictly below PERSIANN-CDR V1R1, contradicting the stated hierarchy in the Abstract and Section 3.3.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_t1.py
```
- **Observed Summary:** Confirmed GPCP-1DD V1.2 < PERSIANN-CDR V1R1 in overall NSE (0.27 vs 0.31) and best-catchment share (1.6% vs 2.1%), and in 3 of 5 climate zones (tying in 1, leading only in Polar E with n=14).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Both the Abstract and Section 3.3 claim that gauge-corrected datasets directly incorporating temporally coarser gauge data—explicitly naming CHIRPS V2.0, GPCP-1DD V1.2, TMPA 3B42 V7, and WFDEI-CRU—outperformed PERSIANN-CDR V1R1, which indirectly incorporates gauge data via GPCP. However, in the paper's own Table 3 (p. 11) and Section 3.3 best-catchment share ranking, GPCP-1DD V1.2 actually scores strictly below PERSIANN-CDR V1R1 overall (median NSE 0.27 vs 0.31; best in 1.6% vs 2.1% of catchments). Across the five Köppen-Geiger climate zones, GPCP-1DD V1.2 trails in Tropical (A: 0.22 vs 0.26, n=289), Temperate (C: 0.27 vs 0.30, n=3,491), and Cold (D: 0.28 vs 0.33, n=4,041), ties in Dry (B: 0.12 vs 0.12, n=384), and leads only in Polar (E: 0.23 vs 0.19, n=14).
  - **Anchor (Abstract, `text`):**
    > Next best results were obtained with P estimates directly incorporating temporally coarser gauge data (CHIRPS V2.0, GPCP-1DD V1.2, TMPA 3B42 V7, and WFDEI-CRU), which in turn outperformed the one indirectly incorporating gauge data through another multi-source dataset (PERSIANN-CDR V1R1).
  - **Anchor (Section 3.3, `text`):**
    > The overall performance ranking of the datasets from best to worst (% of catchments in which the dataset performed best between parentheses) is MSWEP V2.0 (45.5 %), MSWEP V1.2 (21.5 %), CPC Unified (15.9 %), WFDEI-CRU (5.0 %), TMPA 3B42 V7 (3.3 %), CMORPH-CRT V1.0 (2.6 %), CHIRPS V2.0 (2.5 %), PERSIANN-CDR V1R1 (2.1 %), and GPCP-1DD V1.2 (1.6 %).
  - **Anchor (Table 3 (p. 11), `table`):**
    > All | 8220 | 0.45 | 0.17 | 0.54 | 0.27 | 0.58 | 0.62 | 0.31 | 0.41 | 0.35
  - **Verification Command (`analysis`):** `python3 verify_t1.py` (exit `0` — Confirmed GPCP-1DD V1.2 < PERSIANN-CDR V1R1 in overall NSE (0.27 vs 0.31) and best-catchment share (1.6% vs 2.1%), and in 3 of 5 climate zones (tying in 1, leading only in Polar E with n=14).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified verbatim in Abstract, Section 3.3, and Table 3 (p. 11). While the four listed datasets (CHIRPS V2.0, GPCP-1DD V1.2, TMPA 3B42 V7, WFDEI-CRU) beat PERSIANN-CDR V1R1 on average as a group (mean of medians = 0.37 vs 0.31), GPCP-1DD V1.2 individually ranks strictly below PERSIANN-CDR V1R1 on both overall metrics (median NSE 0.27 vs 0.31; best-catchment share 1.6% vs 2.1%), and trails or ties in 4 of 5 climate zones (leading only in Polar E, n=14). Neither the Abstract nor Section 3.3 discloses this exception, nor do they explain omitting CMORPH-CRT V1.0 from the hierarchy sentence. Confirmed as a genuine discrepancy, though its impact on the main conclusion (superiority of daily-gauge-corrected datasets such as MSWEP V2.0) is minor/localized.
  - **Anchor (Section 3.3, `text`):**
    > Thus, the datasets directly incorporating daily gauge data (CPC Unified, and MSWEP V1.2 and V2.0) overall outperformed the ones directly incorporating 5-day (CHIRPS V2.0) or monthly (GPCP-1DD V1.2, TMPA 3B42 V7, and WFDEI-CRU) gauge data, which in turn outperformed PERSIANN-CDR V1R1.
  - **Anchor (Table 3 (p. 11), `table`):**
    > All | 8220 | 0.45 | 0.17 | 0.54 | 0.27 | 0.58 | 0.62 | 0.31 | 0.41 | 0.35
  - **Verification Command (`analysis`):** `python3 verify_t1.py` (exit `0` — Confirmed GPCP-1DD V1.2 < PERSIANN-CDR V1R1 in overall NSE (0.27 vs 0.31) and % best (1.6% vs 2.1%).)

### [LOW] Table 3 climate-zone catchment counts sum to 8,219 rather than reported All total of 8,220 (`tkt_90ca9741bb86`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Table 3 (p. 11), the catchment counts across the five Köppen-Geiger categories are Tropical (A) = 289, Dry (B) = 384, Temperate (C) = 3,491, Cold (D) = 4,041, and Polar (E) = 14. These sum to 8,219, which is 1 catchment fewer than the reported 'All' row count of 8,220. This could reflect an unclassified/coastal catchment omitted from the five categories without a footnote, or a minor tabulation discrepancy.

**Evidence Anchors:**
- **Location:** Table 3 (p. 11) (`table`)
> All | 8220 | 0.45 | 0.17 | 0.54 | 0.27 | 0.58 | 0.62 | 0.31 | 0.41 | 0.35
- **Location:** Table 3 (p. 11) (`table`)
> Tropical (A) | 289 | 0.40 | 0.31 | 0.25 | 0.22 | 0.43 | 0.53 | 0.26 | 0.31 | 0.13
- **Location:** Table 3 (p. 11) (`table`)
> Polar (E) | 14 | 0.17 | −2.62 | −0.14 | 0.23 | 0.52 | 0.42 | 0.19 | 0.17 | 0.32

**Math / Logic Trace:**

289 (A) + 384 (B) + 3491 (C) + 4041 (D) + 14 (E) = 8219. Reported 'All' = 8220. Difference = 8219 - 8220 = -1 catchment.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_t2.py
```
- **Observed Summary:** Table 3 zone counts sum to 8219 vs reported All of 8220 (diff = -1); Table 2 gauge split 51271 + 24815 = 76086 matches exactly.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 3 (p. 11), the catchment counts across the five Köppen-Geiger categories are Tropical (A) = 289, Dry (B) = 384, Temperate (C) = 3,491, Cold (D) = 4,041, and Polar (E) = 14. These sum to 8,219, which is 1 catchment fewer than the reported 'All' row count of 8,220. This could reflect an unclassified/coastal catchment omitted from the five categories without a footnote, or a minor tabulation discrepancy.
  - **Anchor (Table 3 (p. 11), `table`):**
    > All | 8220 | 0.45 | 0.17 | 0.54 | 0.27 | 0.58 | 0.62 | 0.31 | 0.41 | 0.35
  - **Anchor (Table 3 (p. 11), `table`):**
    > Tropical (A) | 289 | 0.40 | 0.31 | 0.25 | 0.22 | 0.43 | 0.53 | 0.26 | 0.31 | 0.13
  - **Anchor (Table 3 (p. 11), `table`):**
    > Polar (E) | 14 | 0.17 | −2.62 | −0.14 | 0.23 | 0.52 | 0.42 | 0.19 | 0.17 | 0.32
  - **Verification Command (`analysis`):** `python3 verify_t2.py` (exit `0` — Table 3 zone counts sum to 8219 vs reported All of 8220 (diff = -1); Table 2 gauge split 51271 + 24815 = 76086 matches exactly.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified Table 3 (p. 11) catchment counts: 289 + 384 + 3491 + 4041 + 14 = 8,219, which is 1 fewer than the reported All total of 8,220 (0.012% difference). No footnote or text passage explains an unclassified or omitted catchment. Confirmed as a genuine but negligible minor tabulation discrepancy.
  - **Anchor (Table 3 (p. 11), `table`):**
    > All | 8220 | 0.45 | 0.17 | 0.54 | 0.27 | 0.58 | 0.62 | 0.31 | 0.41 | 0.35
  - **Anchor (Table 3 (p. 11), `table`):**
    > Cold (D) | 4041 | 0.44 | −0.05 | 0.53 | 0.28 | 0.58 | 0.61 | 0.33 | 0.39 | 0.42
  - **Verification Command (`analysis`):** `python3 verify_t2.py` (exit `0` — Confirmed Table 3 zone sum is 8,219 vs reported All of 8,220 (diff = -1).)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
