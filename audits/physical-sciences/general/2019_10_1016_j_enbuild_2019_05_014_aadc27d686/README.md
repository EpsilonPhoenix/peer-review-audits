# Audit Report: Energy poverty and indoor cooling: An overlooked issue in Europe

## Executive Summary

- **Paper ID:** `10_1016_j_enbuild_2019_05_014_aadc27d686`
- **Status:** `completed`
- **Authors:** Harriet Thomson, Neil Simcock, Stefan Bouzarovski, Saška Petrova
- **Year:** 2019
- **Venue:** Energy and Buildings
- **Discipline:** Physical Sciences
- **DOI:** `10.1016/j.enbuild.2019.05.014`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Mixed-methods descriptive analysis combining EU-SILC 2007/2012 macro-level indicators across EU-28 countries, a 2015 neighborhood questionnaire survey (N=2,337 across 4 cities), and 2016 semi-structured qualitative interviews (n=55 across 3 cities).
- **Generated At:** 2026-12-28 22:19:12 UTC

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
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Section 2 (sec:methods)]: The neighborhood survey collected data from 2,337 households across Budapest (521), Gdansk (598), Prague (620), and Skopje (598), complemented by 55 qualitative interviews in Gdansk (23), Budapest (17), and Skopje (15).
  > Using custombuilt survey data collected from 2,337 households in Gdaosk (Poland), Prague (Czech Republic), Budapest (Hungary) and Skopje (FYR Macedonia), along with in-depth qualitative fieldwork with 55 households in the same cities, this paper presents novel evidence on the issue of summertime energy poverty and space cooling difficulties.
- **`C2`** [Section 3.2 (sec:3_2_prevalence_of_inadequately_cooled_homes_in_e); Table 1] (Tables: table_1, table_2): In EU-SILC 2012, the share of households reporting their dwelling was not comfortably cool during summer ranged from 3.3% in the UK (4.3% income poor) to 49.5% in Bulgaria (70.7% income poor), with an EU average of 19.2% (26.3% income poor).
  > As depicted in Figure 2, there is a large degree of spatial variation, ranging from a low of 3.3% of the population in the UK, through to a high of 49.5% of the population in Bulgaria.
- **`C3`** [Section 3.2 (sec:3_2_prevalence_of_inadequately_cooled_homes_in_e); Table 1] (Tables: table_1, table_2): In EU-SILC 2007, air conditioning ownership was highest in Cyprus (77.1%), Malta (55.7%), and Greece (52.8%), vs 8.4% in Bulgaria and an EU average of 10.8%.
  > In terms of air conditioning facilities, as might be expected countries located in Southern Europe have the highest rates of air conditioning units, with 77.1% of homes in Cyprus featuring air conditioning, 55.7% in Malta, and 52.8% in Greece.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_ebf47c5f0ed4` | `sample_drift` | `HIGH` | sec:methods | max_N=2337 | min_analysis_N=15 (-2322, -99.4%) | Unexplained sample size drop from 2337 (sec:abstract) to 15 (sec:methods): drop of 2322 observations (99.4%) with no nearby exclusion/attrition explanation. (`2,337 households (sec:abstract) -> n=15 (sec:methods)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
