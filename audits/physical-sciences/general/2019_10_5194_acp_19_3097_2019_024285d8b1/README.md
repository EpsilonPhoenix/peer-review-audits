# Audit Report: From ERA-Interim to ERA5: the considerable impact of ECMWF's next-generation reanalysis on Lagrangian transport simulations

## Executive Summary

- **Paper ID:** `10_5194_acp_19_3097_2019_024285d8b1`
- **Status:** `completed`
- **Authors:** Lars Hoffmann, Gebhard Günther, Dan Li, Olaf Stein, Xue Wu, Sabine Grießbach, Yi Heng, Paul Konopka, Rolf H. Muller, Bärbel Vogel, Jonathon S. Wright
- **Year:** 2019
- **Venue:** Atmospheric chemistry and physics
- **Discipline:** Physical Sciences
- **DOI:** `10.5194/acp-19-3097-2019`
- **Paper Type:** `methodological`
- **Identification Strategy:** Comparative numerical trajectory experiments (24 sets of 10-day global forward trajectories of 10^6 particles in 2017) comparing ERA5 vs ERA-Interim using MPTRAC and CLaMS, benchmarked against parameterized diffusion and downsampling experiments.
- **Generated At:** 2026-12-28 22:11:05 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 0 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 0 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [sec:introduction; Table 1 (p. 3)] (Tables: table_1): ERA5 increases disk storage requirements by ~80x (450 GB vs 5.8 GB) and CPU/memory requirements by ~10x (3130 s vs 350 s; 5800 MB vs 530 MB) relative to ERA-Interim.
  > the computational time and main memory requirements increase by a factor of ∼10 and the total disk space required for input data increases by a factor of ∼80 for a typical simulation conducted for this study
- **`C2`** [sec:abstract; sec:results (Sect. 3.2)]: Spatial transport deviations (AHTD, AVTD) between ERA5 and ERA-Interim trajectories are up to an order of magnitude larger than parameterized diffusion after 1 day and 2-3x larger after 10 days.
  > After 1 day the transport deviations between ERA5 and ERA-Interim are up to an order of magnitude larger than the transport deviations due to diffusion and subgrid-scale wind fluctuations. After 10 days the differences are still larger by a factor of 2–3.
- **`C3`** [sec:abstract; sec:results (Sect. 3.3); Conclusions]: Global 1-day deviations between ERA5 and ERA-Interim trajectories reach up to ~3 K in temperature, ~30% in specific humidity, 1.6%-1.8% in potential temperature, and ~50% in potential vorticity.
  > Depending on the height range, the spatial differences between the trajectories map into deviations as large as 3 K in temperature, 30 % in specific humidity, 1.8 % in potential temperature, and 50 % in potential vorticity after 1 day.
- **`C4`** [sec:results (Sect. 3.4)]: ERA5 significantly improves conservation of potential temperature along stratospheric trajectories compared to ERA-Interim (1-day RTCE 0.2%-0.6% vs 0.4%-1.6%; 10-day RTCE 1.8%-4.5% vs 1.9%-6.2%).
  > Global median RTCEs of potential temperature after 1 day are in the range of 0.4 %–1.6 % for ERA-Interim, but as low as 0.2 %–0.6 % for ERA5 (Fig. 12c).
- **`C5`** [sec:results (Sect. 3.6)]: MPTRAC and CLaMS agree closely using ERA5 data: 1-day global AHTDs are <9 km (<1.5%) from troposphere to middle stratosphere and <30 km (<2.3%) in middle/upper stratosphere; AVTDs <40 m (<6%).
  > Nevertheless, the global AHTDs (RHTDs) between CLaMS and MPTRAC are less than 9 km (1.5 %) from the troposphere to the middle stratosphere and less than 30 km (2.3 %) in the middle and upper stratosphere at all latitudes.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
