# Audit Report: Loneliness and social isolation interventions for older adults: a scoping review of reviews

## Executive Summary

- **Paper ID:** `10_1186_s12889_020_8251_6_6941b75578`
- **Status:** `completed`
- **Authors:** Olujoke A. Fakoya, Noleen K. McCorry, Michael Donnelly
- **Year:** 2020
- **Venue:** BMC Public Health
- **Discipline:** Social Sciences
- **DOI:** `10.1186/s12889-020-8251-6`
- **PMCID:** `PMC7020371`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Scoping review of reviews (Arksey & O'Malley / Levac / PRISMA-ScR framework) searching CINAHL, Embase, and Medline plus Google/Google Scholar and backward citation chaining
- **Generated At:** 2026-12-28 21:51:07 UTC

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

- **`C1`** [Abstract and Literature search (sec:sec10)]: Thirty-three reviews met inclusion criteria (485 unique database records screened, 46 full-text assessed, 30 excluded [12 no categorisation, 15 not reviews, 3 wrong objective], plus 17 from backward citation chaining).
  > As such, 33 citations were included in the scoping review (see Fig. 1).
- **`C2`** [Results, Type of reviews (sec:sec12)]: Of the 33 included reviews, 14 were systematic reviews (10 English-only, 2 any language, 1 English/Italian, 1 four languages).
  > Of those reviews which employed a systematic means of selecting eligible primary research (n = 14), ten papers included only studies published in English, two review papers included studies published in any language, one review included studies published in English and Italian [34], and 1 included studies published in English, French, Italian and Spanish [41].
- **`C3`** [Results, Concept of loneliness and social isolation (sec:sec13)]: Twenty-eight of 33 reviews focused on social isolation (n=4), loneliness (n=11), or both (n=13), with the remaining 5 covering loneliness plus other outcomes or related concepts.
  > In terms of the consideration of the concepts of loneliness and social isolation, most reviews (28/33) could be assigned to one of three categories
- **`C4`** [Results, Population characteristics (sec:sec14)]: Twenty-four of 33 reviews focused solely on older populations; 21 covered both community and long-term care settings, 6 community-only, 3 institutional-only, and 3 did not report residential status.
  > The majority of reviews (21 in total) included populations of both community-dwelling individuals and those living in long-term care
- **`C5`** [Results, Categorisation of interventions (sec:sec16)]: Twenty-one of 33 reviews reported a rationale for their intervention categorisation, while 12 did not; 20 reviews categorised interventions by group vs one-to-one delivery.
  > The rationale for the categorisation of interventions was reported in the majority of reviews (n = 21).

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_f1690736e3f2` | `sample_drift` | `HIGH` | sec:sec15 | max_N=24 | min_analysis_N=10 (-14, -58.3%) | Unexplained sample size drop from 24 (sec:sec14) to 10 (sec:sec15): drop of 14 observations (58.3%) with no nearby exclusion/attrition explanation. (`n = 24 (sec:sec14) -> n = 10 (sec:sec15)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
