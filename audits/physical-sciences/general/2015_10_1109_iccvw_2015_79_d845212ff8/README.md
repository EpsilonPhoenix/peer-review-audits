# Audit Report: The Visual Object Tracking VOT2015 Challenge Results

## Executive Summary

- **Paper ID:** `10_1109_iccvw_2015_79_d845212ff8`
- **Status:** `completed`
- **Authors:** Matej Kristan, Jiří Matas, Aleš Leonardis, Michael Felsberg, Luka Čehovin Zajc, Gustavo Fernandez, Tomáš Vojíř, Gustav Hager, Georg Nebehay, Roman P. Pflugfelder, Abhinav Gupta, Adel Bibi, Alan Lukežič, Álvaro García‐Martín, Amir Saffari, Alfredo Petrosino, Andrés Solís Montero
- **Year:** 2015
- **Venue:** IEEE International Conference on Computer Vision Workshops
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/iccvw.2015.79`
- **Paper Type:** `methodological`
- **Identification Strategy:** Standardized multi-tracker benchmark evaluation using automated attribute-balanced sequence sampling, reset-based accuracy/robustness metrics, and expected average overlap ranking
- **Generated At:** 2026-12-28 21:54:21 UTC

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

- **`C1`** [Abstract; Section 1.2; Section 4.4]: VOT2015 evaluates 62 short-term single-object visual trackers on a newly constructed dataset of rotated bounding-box annotated sequences with per-frame visual attribute labels, making it the largest short-term tracking benchmark to date.
  > Results of 62 trackers are presented.
- **`C2`** [Section 2; Algorithm 1] (Tables: table_1): The automated sequence selection protocol encodes each of the 356 candidate sequences as an 11D binary visual-attribute vector, clusters them via Affinity Propagation into K = 28 clusters, and iteratively selects the most difficult underrepresented sequences up to size M.
  > This resulted in K = 28 sequence clusters, where each cluster k contained a different number of sequences Nk.
- **`C3`** [Section 3; Section 4.4]: Trackers are evaluated with reset-based accuracy (average overlap ignoring 10 frames after re-initialization) and robustness (failures re-initialized after 5 frames), with stochastic trackers run 15 times per sequence, and ranked by expected average overlap.
  > Stochastic trackers are run 15 times on each sequence to obtain a better statistics on performance measures.
- **`C4`** [Section 4.4 (Results)]: The top-two trackers on the sequence-pooled AR-rank and AR-raw plots are CNN-based (MDNet and DeepSRDCF), with MDNet ranked best overall by expected average overlap score.
  > the best submitted tracker of the challenge according to the expected average overlap score is the MDNet (A.29) tracker.
- **`C5`** [Section 4.4 (Results)]: MDNet outperforms DeepSRDCF slightly in both accuracy and robustness on AR-raw plots and exceeds the second-best tracker in expected average overlap by a decent margin, at the cost of very slow tracking speed.
  > According to the AR-raw plots, the MDNet slightly outperforms the DeepSRDCF in accuracy as well as robustness.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
