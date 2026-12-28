# Audit Report: An Overview of Voice Conversion and Its Challenges: From Statistical Modeling to Deep Learning

## Executive Summary

- **Paper ID:** `10_1109_taslp_2020_3038524_abc1cdafe7`
- **Status:** `completed`
- **Authors:** Berrak Şişman, Junichi Yamagishi, Simon A. King, Haizhou Li
- **Year:** 2020
- **Venue:** IEEE/ACM Transactions on Audio, Speech, and Language Processing
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/taslp.2020.3038524`
- **arXiv ID:** `2008.03648`
- **Paper Type:** `review_survey`
- **Identification Strategy:** None (comprehensive tutorial/survey of voice conversion methods, evaluation metrics, and Voice Conversion Challenges)
- **Generated At:** 2026-12-28 22:12:42 UTC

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

- **`C1`** [Section VII-B (Overview of the 2016 Voice Conversion Challenge) & Table I] (Tables: TABLE I): The 2016 Voice Conversion Challenge (VCC 2016) used 162 parallel training utterances, 4 source and 4 target speakers (plus 2 unused), 54 test utterances, and 17 participating teams, with the best GMM + waveform filtering system achieving ~3.0 MOS naturalness and ~70% speaker similarity.
  > In the 2016 challenge, 17 participants submitted their conversion results. Two hundreds native listeners of English joined the listening tests. It is reported that the best system using GMM and waveform filtering obtained an average of 3.0 in the five-point scale evaluation for the naturalness judgement, and about 70% of its converted speech samples are judged to be the same as target speakers by listeners.
- **`C2`** [Section VII-C (Overview of the 2018 Voice Conversion Challenge) & Table I] (Tables: TABLE I): VCC 2018 introduced parallel and non-parallel tasks with 81 training utterances each, 12 total speakers (4 shared targets, 4 parallel sources, 4 non-parallel sources), 35 test utterances, 23 participants (11 also in non-parallel), and 260 listeners, reaching ~4.1 MOS and ~80% speaker similarity.
  > In the 2018 challenge, 23 participants submitted their conversion results to the parallel conversion task, with 11 of them additionally participating in the non-parallel conversion task.
- **`C3`** [Section VII-D (Overview of the 2020 Voice Conversion Challenge) & Table I] (Tables: TABLE I): VCC 2020 featured a monolingual task (20 paired + 50 unpaired utterances, 4x4=16 models, 31 participants) and a cross-lingual task (70 unpaired utterances, 4x6=24 models, 28 participants), with 25 test utterances each and best cross-lingual MOS > 4.0.
  > In the 2020 challenge, 31 participants submitted their results to the first task, and 28 participants submitted their results to the second task.
- **`C4`** [Section VI (Evaluation of Voice Conversion)]: Objective evaluation metrics (MCD, PCC, RMSE, FFE, GPE) do not always correlate with human perception, motivating subjective tests (MOS, DMOS, MUSHRA, AB/ABX/XAB, BWS) and learned non-intrusive metrics (Quality-Net, MOSNet, FDSD, KDSD).
  > We note that, such metrics are not always correlated with human perception partly because they measure the distortion of acoustic features rather than the waveform that humans actually listen to.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_71fd0e185090` | `sample_drift` | `HIGH` | sec:vii_voice_conversion_challenges | max_N=31 | min_analysis_N=17 (-14, -45.2%) | Unexplained sample size drop from 31 (sec:vii_voice_conversion_challenges) to 17 (sec:vii_voice_conversion_challenges): drop of 14 observations (45.2%) with no nearby exclusion/attrition explanation. (`31 participants (sec:vii_voice_conversion_challenges) -> 17 participants (sec:vii_voice_conversion_challenges)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
