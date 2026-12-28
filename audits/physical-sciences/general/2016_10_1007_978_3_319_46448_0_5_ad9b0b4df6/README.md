# Audit Report: Learning to Refine Object Segments

## Executive Summary

- **Paper ID:** `10_1007_978_3_319_46448_0_5_ad9b0b4df6`
- **Status:** `completed`
- **Authors:** Pedro O. Pinheiro, Tsung-Yi Lin, Ronan Collobert, Piotr Dollár
- **Year:** 2016
- **Venue:** Lecture Notes in Computer Science
- **Discipline:** Physical Sciences
- **DOI:** `10.1007/978-3-319-46448-0_5`
- **arXiv ID:** `1603.08695v2`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** Controlled ablation and benchmark evaluation of SharpMask vs DeepMask and competing proposal/segmentation baselines on MS COCO validation set
- **Generated At:** 2026-12-28 21:58:33 UTC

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

- **`C1`** [Abstract and Table 3 (p. 13)] (Tables: table_3): SharpMask improves average recall over DeepMask on COCO validation (Table 3): segmentation proposals AR10 15.6 vs 12.6, AR100 27.6 vs 24.5, AR1K 35.5 vs 33.1, AUC 20.9 vs 18.3.
  > Building on the recent DeepMask network for generating object proposals, we show accuracy improvements of 10- 20% in average recall for various setups.
- **`C2`** [Table 1 (p. 11)] (Tables: table_1): In Table 1, SharpMask (W=160, P=4, D=39, F=128) achieves AR 39.3 in 0.75s vs DeepMask AR 36.6 in 1.32s.
  > Additionally, by optimizing the overall network architecture, our approach, which we call SharpMask, is 50% faster than the original DeepMask network (under .8s per image).
- **`C3`** [Table 2 (p. 12)] (Tables: table_2): In Table 2, Head C reduces scoring head runtime from 0.27s (DeepMask) to 0.01s (total 0.46s vs 1.59s) while improving AUC from 18.3 to 19.4.
  > Table 2: All model variants of the head have similar performance.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
