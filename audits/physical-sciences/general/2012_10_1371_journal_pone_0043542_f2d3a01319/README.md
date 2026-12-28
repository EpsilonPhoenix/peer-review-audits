# Audit Report: Estimating Global “Blue Carbon” Emissions from Conversion and Degradation of Vegetated Coastal Ecosystems

## Executive Summary

- **Paper ID:** `10_1371_journal_pone_0043542_f2d3a01319`
- **Status:** `completed`
- **Authors:** Linwood H. Pendleton, Daniel C. Donato, Brian C. Murray, Stephen Crooks, W. Aaron Jenkins, Samantha Sifleet, Christopher Craft, James W. Fourqurean, J. Boone Kauffman, Núria Marbà, J. Patrick Megonigal, Emily Pidgeon, Dorothée Herr, David R. Gordon, Alexis Baldera
- **Year:** 2012
- **Venue:** PLoS ONE
- **Discipline:** Physical Sciences
- **DOI:** `10.1371/journal.pone.0043542`
- **PMCID:** `PMC3433453`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Global synthesis combining literature-derived area, conversion rate, and near-surface carbon stock ranges with 50,000-iteration Monte Carlo uncertainty propagation (normal and gamma priors) and social cost of carbon valuation
- **Generated At:** 2026-12-28 21:57:20 UTC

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

- **`C1`** [Introduction; Table 1] (Tables: pone_0043542_t001): Combined global extent of vegetated coastal ecosystems (tidal marshes, mangroves, seagrasses) is approximately 49 Mha (Table 1 reports 48.9 Mha central estimate; range 33.7–115.2 Mha).
  > Combined, these ecosystems cover approximately 49 million hectares
- **`C2`** [Abstract; Results and Discussion (CO2 emissions); Table 1] (Tables: pone_0043542_t001): Global conversion and degradation of tidal marshes, mangroves, and seagrasses releases 0.15–1.02 Pg CO2 yr^-1 (median 0.45 Pg CO2 yr^-1; 90% Monte Carlo CI), assuming 25%–100% loss of near-surface carbon.
  > release between 0.15 and 1.02 Pg (billion tons) of CO2 to the atmosphere, with a central estimate of 0.45 Pg CO2
- **`C3`** [Abstract; Results and Discussion (CO2 emissions)] (Tables: pone_0043542_t001): Blue carbon emissions are equivalent to 3%–19% of global deforestation emissions (5.5 Pg CO2 yr^-1) and offset 12%–80% of the global continental shelf carbon sink (1.26 Pg CO2 yr^-1).
  > an additional 3–19% above the most recent estimates of global emissions from deforestation
- **`C4`** [Abstract; Results and Discussion (Economic impacts); Table 1] (Tables: pone_0043542_t001): Applying a social cost of carbon (SCC) of US$ 41 per Mg CO2 yields annual global economic damages of US$ 6.1–41.9 billion yr^-1 (central US$ 18.5 billion yr^-1; rounded $6–42 billion in Abstract).
  > we estimate the current global cost of coastal ecosystem conversion to be between $6.1 and $42 billion incurred annually
- **`C5`** [Results and Discussion (Remaining Uncertainties)]: Sensitivity analysis indicates the largest uncertainty sources are tidal marsh global area (30%), mangrove conversion rate (18%), mangrove C-loss proportion (18%), and seagrass conversion rate (14%).
  > accounting for 30% of total uncertainty

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Table 1 central global extent total is 48.9 Mha instead of 49.6 Mha (`tkt_3e01e21f4ebe`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Table 1, the 'Global extent (Mha)' column reports minimum–maximum bounds that sum exactly (min: 2.2 + 13.8 + 17.7 = 33.7; max: 40 + 15.2 + 60 = 115.2). However, the central estimates sum to 5.1 (Tidal Marsh) + 14.5 (Mangroves) + 30 (Seagrass) = 49.6 Mha, whereas the 'Total' row reports 48.9 Mha (-0.7 Mha discrepancy). The Introduction rounds this to 'approximately 49 million hectares'. Because the Monte Carlo simulation runs separately per habitat type, this arithmetic discrepancy in the summary row does not affect the emissions or economic cost estimates.

**Evidence Anchors:**
- **Location:** Table 1, Total row (Global extent) (`table`)
> 33.7–115.2 (48.9)
- **Location:** Introduction, paragraph 2 (`text`)
> Combined, these ecosystems cover approximately 49 million hectares

**Math / Logic Trace:**

Min: 2.2 + 13.8 + 17.7 = 33.7 Mha (matches Table 1). Max: 40.0 + 15.2 + 60.0 = 115.2 Mha (matches Table 1). Central: 5.1 + 14.5 + 30.0 = 49.6 Mha vs Table 1 reported 48.9 Mha (difference = -0.7 Mha).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 1, the 'Global extent (Mha)' column reports minimum–maximum bounds that sum exactly (min: 2.2 + 13.8 + 17.7 = 33.7; max: 40 + 15.2 + 60 = 115.2). However, the central estimates sum to 5.1 (Tidal Marsh) + 14.5 (Mangroves) + 30 (Seagrass) = 49.6 Mha, whereas the 'Total' row reports 48.9 Mha (-0.7 Mha discrepancy). The Introduction rounds this to 'approximately 49 million hectares'. Because the Monte Carlo simulation runs separately per habitat type, this arithmetic discrepancy in the summary row does not affect the emissions or economic cost estimates.
  - **Anchor (Table 1, Total row (Global extent), `table`):**
    > 33.7–115.2 (48.9)
  - **Anchor (Introduction, paragraph 2, `text`):**
    > Combined, these ecosystems cover approximately 49 million hectares
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 1. While the min (2.2 + 13.8 + 17.7 = 33.7) and max (40 + 15.2 + 60 = 115.2) global extent totals are exact, the central estimates sum to 5.1 + 14.5 + 30.0 = 49.6 Mha, not the reported 48.9 Mha (-0.7 Mha). Confirmed as a genuine minor table arithmetic error that does not affect the per-habitat Monte Carlo emissions or economic cost estimates.
  - **Anchor (Table 1, Total row (Global extent), `table`):**
    > 33.7–115.2 (48.9)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
