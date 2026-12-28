# Audit Report: The dominant role of semi-arid ecosystems in the trend and variability of the land CO 2 sink

## Executive Summary

- **Paper ID:** `10_1126_science_aaa1668_bbdd2d9fc4`
- **Status:** `completed`
- **Authors:** Anders Ahlström, Michael Raupach, Guy Schurgers, Benjamin Smith, Almut Arneth, Martin Jung, Markus Reichstein, Josep G. Canadell, Pierre Friedlingstein, Atul Kumar Jain, Etsushi Kato, Benjamin Poulter, Stephen A. Sitch, Benjamin David Stocker, Nicolas Viovy, Ying‐Ping Wang, Andrew J. Wiltshire, Sönke Zaehle, Ning Zeng
- **Year:** 2015
- **Venue:** Science
- **Discipline:** Physical Sciences
- **DOI:** `10.1126/science.aaa1668`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Global ecosystem model ensemble (LPJ-GUESS plus 9 TRENDY land-surface models) and an independent empirical flux-tower upscaled GPP product (1982-2011), partitioning global Net Biome Production (NBP) mean, linear trend, and interannual variability (IAV) across 6 MODIS land-cover classes using a covariance-weighted contribution index (Eq. 1).
- **Generated At:** 2026-12-28 21:54:50 UTC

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

- **`C1`** [Main Text (p. 895) & Fig. 1A]: Global NBP simulated by LPJ-GUESS agrees strongly with the independent Global Carbon Project (GCP) residual land CO2 flux estimate (r^2 = 0.62).
  > Global NBP, as simulated by LPJ-GUESS, shows strong agreement (r2 = 0.62) with the Global Carbon Project (GCP) estimate of the net land CO2 flux—an independent, bookkeeping-based estimate derived as the residual of emissions, atmospheric growth, and ocean uptake of CO2 (1) (Fig. 1A).
- **`C2`** [Main Text (p. 895-896) & Fig. 1D-E]: For 1982-2011, tropical forests account for the largest fraction of the mean sink (LPJ-GUESS: 26%, 0.33 of 1.23 Pg C yr^-1; TRENDY median: 24%), while semi-arid ecosystems dominate the positive trend (LPJ-GUESS: 57%, 0.04 of 0.07 Pg C yr^-2; TRENDY median: 51%).
  > In contrast, we find that semi-arid ecosystems dominate the positive global CO2 sink trend (57%, 0.04 Pg C year−2; global, 0.07 Pg C year−2) (Fig. 1E).
- **`C3`** [Main Text (p. 897) & Fig. 1F]: Semi-arid ecosystems account for the largest fraction of global NBP IAV (LPJ-GUESS: 39%; TRENDY median: 47%), exceeding tropical forests (19%/28%), extratropical forests (11%/6%), and grasslands/croplands (27%).
  > Semi-arid ecosystems were found to account for the largest fraction, 39%, of global NBP IAV, exceeding tropical forest (19%), extratropical forest (11%; all forest, 30%), and grasslands and croplands (27%) (Fig. 1F).
- **`C4`** [Main Text (p. 898)]: Global NBP IAV is driven predominantly by GPP anomalies (56% in LPJ-GUESS, median 90% in TRENDY), with semi-arid GPP anomalies alone contributing 39% (LPJ-GUESS) and median 65% (TRENDY).
  > Comparing different land cover classes, the GPP anomalies of semi-arid ecosystems alone contribute 39% in LPJ-GUESS and a median of 65% in the TRENDY model ensemble to global NBP IAV (fig. S7).

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
