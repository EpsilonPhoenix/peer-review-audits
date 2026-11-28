# Audit Report: The Use of Cronbach’s Alpha When Developing and Reporting Research Instruments in Science Education

## Executive Summary

- **Paper ID:** `10_1007_s11165_016_9602_2_d605faae48`
- **Status:** `completed`
- **Authors:** Keith S. Taber
- **Year:** 2017
- **Venue:** Research in Science Education
- **DOI:** `10.1007/s11165-016-9602-2`
- **Paper Type:** `methodological`
- **Identification Strategy:** Descriptive literature survey (content analysis of all 2015 volumes of four leading science education journals: IJSE, JRST, RISE, and SE) combined with a psychometric/methodological critique and illustrative case studies; no causal identification strategy.
- **Generated At:** 2026-11-28 22:58:25 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-hydrogen-medium`
- **`reviewer`:** `gemini-4-neon-high`
- **`meta_reviewer`:** `gemini-4-neon-high`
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

- **`C1`** [sec:introduction (The Frequency of Use of Cronbach’s Alpha in Science Education, pp. 1274–1275)]: Cronbach's alpha was explicitly referenced in 69 papers across the 2015 volumes of four leading science education journals (IJSE, JRST, RISE, SE), with 64 citing alpha values and 61 reporting alpha as new empirical results.
  > Seventy articles were initially identified, although one of these did not explicitly refer to the alpha statistic (but appeared in the initial screen as it included a citation to a paper by Cronbach). There were therefore 69 explicit references to Cronbach’s alpha in papers published in the four science education journals in their volumes for 2015.
- **`C2`** [sec:introduction (Describing the Significance of Alpha & Characterising Values of Cronbach’s Alpha, pp. 1275–1278, Fig. 1)]: Authors in science education use diverse, inconsistent descriptors for Cronbach's alpha (most commonly reliability or internal consistency), apply arbitrary qualitative labels across overlapping ranges, and 1 in 8 articles (8/64) citing alpha values offer no explanation of what the statistic signifies.
  > However, 8 of the 64 articles (i.e. 1 in 8) that cited values for alpha did so without offering any indication at all of what the statistic signified.
- **`C3`** [sec:introduction (Examples of Alpha Cited in Measuring Affective Constructs; What Does Alpha Actually Measure?, pp. 1278–1286, Table 1)] (Tables: table_1): Pooling items across multiple distinct subscales inflates Cronbach's alpha so that the overall instrument alpha exceeds that of any individual subscale or factor, even when subscales fail to meet the authors' own acceptability threshold.
  > Moreover, “The internal consistency reliabilities using the Cronbach α coefficient was .79 for all items” (p.2100) and this overall measure of consistency was greater than that of any of the three components or their individual factors. Indeed, the overall statistic calculated for all 20 items pooled as if one scale was the only presented value of alpha which met the criterion of “acceptable reliability” cited by the authors themselves (p.2099).
- **`C4`** [sec:introduction (Examples of Alpha Cited in Measuring Affective/Cognitive Constructs, pp. 1279–1283)]: Cronbach's alpha is a property of a specific administration to a particular sample rather than a fixed property of an instrument, and high or acceptable alpha values can occur even when instruments have documented validity or factor-loading problems.
  > As suggested above, then, the values for Cronbach’s alpha apply to the particular sample responding on a particular occasion and should not be assumed to be a fixed feature of the scale or instrument.
- **`C5`** [sec:discussion & sec:conclusion (pp. 1287–1294)]: High Cronbach's alpha does not provide evidence of unidimensionality, and seeking a high alpha in tests of broad scientific knowledge or understanding may be undesirable because it can reflect item redundancy or general respondent factors rather than discrete knowledge facets.
  > The argument made here is that whilst there is a logic in seeking a high alpha value for scales intended to measure foci that are conceptualised as single constructs, where a range of items are designed to elicit that single construct, it is less clear that the focus of a test of knowledge and/or understanding in a complex science topic is best conceptualised as a single coherent construct. In developing instruments of this kind—tests, diagnostic instruments, concept inventories—researchers should carefully consider whether seeking a high value of internal consistency in the sense measured by alpha (i.e., equivalence across the set of items) is actually desirable in terms of their research aims.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_065fcce7640a` | `sample_drift` | `HIGH` | sec:introduction | max_N=222 | min_analysis_N=11 (-211, -95.0%) | Unexplained sample size drop from 222 (sec:introduction) to 11 (sec:introduction): drop of 211 observations (95.0%) with no nearby exclusion/attrition explanation. (`n = 222 (sec:introduction) -> 11 students (sec:introduction)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
