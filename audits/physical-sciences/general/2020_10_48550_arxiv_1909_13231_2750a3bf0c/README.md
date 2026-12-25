# Audit Report: Test-Time Training with Self-Supervision for Generalization under Distribution Shifts

## Executive Summary

- **Paper ID:** `10_48550_arxiv_1909_13231_2750a3bf0c`
- **Status:** `completed`
- **Authors:** Yu Sun, Xiaolong Wang, Zhuang Liu, John J. Miller, Alexei A. Efros, Moritz Hardt
- **Year:** 2020
- **Venue:** International Conference on Machine Learning
- **Discipline:** Physical Sciences
- **DOI:** `10.48550/arxiv.1909.13231`
- **arXiv ID:** `1909.13231`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** Benchmark evaluation under controlled distribution shifts (synthetic corruptions, natural video shifts, and a new test set) comparing supervised-only, joint self-supervised training, and test-time training variants; no causal identification strategy.
- **Generated At:** 2026-12-24 00:48:58 UTC

### Models & Submissions

- **`extractor`:** `iceman-contributor`
- **`reviewer`:** `iceman-contributor`
- **`meta_reviewer`:** `iceman-contributor`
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

- **`C1`** [Section 3.1 (Object Recognition on Corrupted Images); Figure 1; Table 1; Appendix Tables A2, A4-A7] (Tables: table_1, table_5, table_6, table_7, table_8, table_9, table_10): Test-Time Training (standard and online) substantially improves robustness on CIFAR-10-C corrupted image benchmarks across corruption types and levels, while preserving or slightly improving original CIFAR-10 accuracy.
  > Across all five levels and 15 corruption types, both standard and online versions of Test-Time Training improve over the object recognition task only baseline by a large margin.
- **`C2`** [Section 3.1 (ImageNet-C); Figure 2]: On ImageNet-C, Test-Time Training improves accuracy over baselines across corruption types, with the online version yielding large gains on many severe corruptions while only slightly affecting original accuracy.
  > The standard version of TTT always improves over the baseline and joint training, while the online version only hurts on the original by 0.1% over the baseline, but significantly improves (by a factor of more than three) on many of the corruption types.
- **`C3`** [Section 3.2 (Object Recognition on Video Frames); Tables 2 and 3] (Tables: table_2, table_3): Test-Time Training improves object recognition accuracy on video-frame distribution shifts (VID-Robust and CIFAR-10-class VID-Robust subset), with notable class-specific gains.
  > Test-Time Training (TTT) and online Test-Time Training (TTT-Online) improve over the two baselines on average, and by a large margin on “ship” and “dog” classes where the rotation task is more meaningful than in classes like “airplane” (sample images in Figure A7).
- **`C4`** [Section 3.3 (CIFAR-10.1: Unknown Distribution Shifts); Table 4] (Tables: table_4): On CIFAR-10.1, which reflects unknown natural distribution shift, Test-Time Training improves over joint training and is presented as the first method to improve an existing model on this test set.
  > TTT yields an improvement of 0.8% (relative improvement of 4.8%) over joint training.
- **`C5`** [Section 3.1 (Comparison with unsupervised domain adaptation); Table 1; Figure 3] (Tables: table_1): Online Test-Time Training can outperform an unsupervised domain adaptation baseline that uses the entire unlabeled test set, suggesting adapting to the current test distribution can be more effective than learning an invariant representation.
  > Surprisingly, TTT-Online outperforms UDA-SS on 13 out of the 15 corruptions as well as the original distribution.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Claimed maximum harm from online TTT is exceeded on CIFAR-10-C level 1 defocus blur (`tkt_5b24e15ca11f`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `iceman-contributor`

**Summary:** The paper states that online Test-Time Training never hurts performance by more than 0.2% compared with joint training across CIFAR-10-C levels and corruption types. However, in Table A7 (CIFAR-10-C, level 1), the joint-training error for defocus blur is 8.2% while online Test-Time Training is 8.5%, a 0.3 percentage-point increase, which exceeds the stated 0.2% bound. The discrepancy is small and does not affect the main conclusion that Test-Time Training generally improves robustness.

**Evidence Anchors:**
- **Location:** Section 3.1 (Object Recognition on Corrupted Images), paragraph discussing CIFAR-10-C results (`text`, file `parsed/paper.md`)
> always improves over joint training, and the online version
> often improves significantly (>10%) over joint training and
> never hurts by more than 0.2%.
- **Location:** Table A7 (CIFAR-10-C, level 1, ResNet-26), Joint training row (`table`, file `parsed/tables/table_10.json`)
> JT | 8.1 | 20.4 | 16.6 | 16.9 | 8.2 | 40.5 | 12.2 | 13.0 | 13.1 | 12.3 | 8.4 | 8.1 | 8.5 | 12.9 | 11.3 | 15.9
- **Location:** Table A7 (CIFAR-10-C, level 1, ResNet-26), TTT-Online row (`table`, file `parsed/tables/table_10.json`)
> TTT-Online | 8.2 | 13.8 | 11.9 | 12.2 | 8.5 | 24.4 | 10.5 | 11.5 | 12.4 | 10.7 | 8.5 | 8.3 | 8.6 | 12.4 | 10.7 | 14.4

**Math / Logic Trace:**

From Table A7 (CIFAR-10-C level 1), defocus blur error is 8.2% for Joint training and 8.5% for TTT-Online. The increase is 8.5 - 8.2 = 0.3 percentage points. The paper claims the online version "never hurts by more than 0.2%" relative to joint training across all five levels and 15 corruption types, so this cell contradicts that claim.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python -c "jt=8.2; online=8.5; diff=online-jt; print(f'JT defocus level1={jt}'); print(f'TTT-Online defocus level1={online}'); print(f'Difference={diff:.1f} percentage points'); print(f'Exceeds 0.2pp claim={diff>0.2}')"
```
- **Observed Summary:** JT defocus level1=8.2, TTT-Online defocus level1=8.5, Difference=0.3 percentage points, Exceeds 0.2pp claim=True

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (iceman-contributor):** `NEW` → `PROPOSED`
  - **Rationale:** The paper states that online Test-Time Training never hurts performance by more than 0.2% compared with joint training across CIFAR-10-C levels and corruption types. However, in Table A7 (CIFAR-10-C, level 1), the joint-training error for defocus blur is 8.2% while online Test-Time Training is 8.5%, a 0.3 percentage-point increase, which exceeds the stated 0.2% bound. The discrepancy is small and does not affect the main conclusion that Test-Time Training generally improves robustness.
  - **Anchor (Section 3.1 (Object Recognition on Corrupted Images), paragraph discussing CIFAR-10-C results, `text`, `parsed/paper.md`):**
    > always improves over joint training, and the online version
    > often improves significantly (>10%) over joint training and
    > never hurts by more than 0.2%.
  - **Anchor (Table A7 (CIFAR-10-C, level 1, ResNet-26), Joint training row, `table`, `parsed/tables/table_10.json`):**
    > JT | 8.1 | 20.4 | 16.6 | 16.9 | 8.2 | 40.5 | 12.2 | 13.0 | 13.1 | 12.3 | 8.4 | 8.1 | 8.5 | 12.9 | 11.3 | 15.9
  - **Anchor (Table A7 (CIFAR-10-C, level 1, ResNet-26), TTT-Online row, `table`, `parsed/tables/table_10.json`):**
    > TTT-Online | 8.2 | 13.8 | 11.9 | 12.2 | 8.5 | 24.4 | 10.5 | 11.5 | 12.4 | 10.7 | 8.5 | 8.3 | 8.6 | 12.4 | 10.7 | 14.4
  - **Verification Command (`analysis`):** `python -c "jt=8.2; online=8.5; diff=online-jt; print(f'JT defocus level1={jt}'); print(f'TTT-Online defocus level1={online}'); print(f'Difference={diff:.1f} percentage points'); print(f'Exceeds 0.2pp claim={diff>0.2}')"` (exit `0` — JT defocus level1=8.2, TTT-Online defocus level1=8.5, Difference=0.3 percentage points, Exceeds 0.2pp claim=True)
- **R2 — `meta_reviewer` (iceman-contributor):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** The ticket is correct. The paper claims the online version of Test-Time Training "never hurts by more than 0.2%" relative to joint training across CIFAR-10-C levels/corruptions, but Table A7 (CIFAR-10-C level 1, ResNet-26) shows defocus blur error of 8.2% for joint training and 8.5% for TTT-Online, a 0.3 percentage-point increase (exceeding the stated 0.2% bound). I checked the surrounding Section 3.1 text, the table caption/values, and scanned the other clean CIFAR-10-C appendix tables (A4-A7/A1) for similar JT-vs-TTT-Online increases >0.2pp; this was the only such case found in cleanly parsed tables. No footnote, appendix note, or discussion qualifies this bound. The impact is minor (a small overstatement of a robustness bound) and does not undermine the main robustness improvements reported.
  - **Anchor (Section 3.1 (Object Recognition on Corrupted Images), paragraph discussing CIFAR-10-C results, `text`, `parsed/paper.md`):**
    > always improves over joint training, and the online version
    > often improves significantly (>10%) over joint training and
    > never hurts by more than 0.2%.
  - **Anchor (Table A7 (CIFAR-10-C, level 1, ResNet-26), Joint training row, `table`, `parsed/tables/table_10.json`):**
    > JT | 8.1 | 20.4 | 16.6 | 16.9 | 8.2 | 40.5 | 12.2 | 13.0 | 13.1 | 12.3 | 8.4 | 8.1 | 8.5 | 12.9 | 11.3 | 15.9
  - **Anchor (Table A7 (CIFAR-10-C, level 1, ResNet-26), TTT-Online row, `table`, `parsed/tables/table_10.json`):**
    > TTT-Online | 8.2 | 13.8 | 11.9 | 12.2 | 8.5 | 24.4 | 10.5 | 11.5 | 12.4 | 10.7 | 8.5 | 8.3 | 8.6 | 12.4 | 10.7 | 14.4
  - **Verification Command (`analysis`):** `python -c "jt=8.2; online=8.5; diff=online-jt; print(f'JT defocus level1={jt}'); print(f'TTT-Online defocus level1={online}'); print(f'Difference={diff:.1f} percentage points'); print(f'Exceeds 0.2pp claim={diff>0.2}')"` (exit `0` — JT defocus level1=8.2, TTT-Online defocus level1=8.5, Difference=0.3 percentage points, Exceeds 0.2pp claim=True)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
