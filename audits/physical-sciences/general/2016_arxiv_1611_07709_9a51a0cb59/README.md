# Audit Report: Fully Convolutional Instance-aware Semantic Segmentation

## Executive Summary

- **Paper ID:** `arxiv_1611_07709_9a51a0cb59`
- **Status:** `completed`
- **Authors:** Yi Li, Haozhi Qi, Jifeng Dai, Xiangyang Ji, Yichen Wei
- **Year:** 2016
- **Venue:** IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings - IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/cvpr.2017.472`
- **arXiv ID:** `1611.07709`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** Controlled benchmark evaluation and ablation study comparing FCIS against baseline methods (naive MNC, InstFCN+R-FCN, translation-invariant FCIS, separate-score-maps FCIS, MNC) on PASCAL VOC 2012 val (mAP^r@0.5, mAP^r@0.7) and MS COCO test-dev (mAP^r@[0.5:0.95], mAP^r@0.5, size splits, train/test time per image on Nvidia K40 GPU).
- **Generated At:** 2026-12-28 21:47:58 UTC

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

- **`C1`** [Section 'Ablation Study on PASCAL VOC' & Table 1 (tab:ablation_voc)] (Tables: table_1): On PASCAL VOC 2012 val, FCIS achieves 65.7% mAP^r@0.5 and 52.1% mAP^r@0.7, outperforming naive MNC (59.1%, 36.0%), InstFCN+R-FCN (62.7%, 41.5%), translation-invariant FCIS (52.5%, 38.5%), and separate-score-maps FCIS (63.9%, 49.7%).
  > The proposed FCIS method achieves the best result. This verifies the effectiveness of our end-to-end solution.
- **`C2`** [Section 'Experiments on COCO' (Comparison with MNC) & Table 2 (tab:comparison_mnc_coco)] (Tables: table_2): On COCO test-dev using ResNet-101 without OHEM, FCIS achieves 28.8% mAP^r@[0.5:0.95], 4.2% absolute (17% relative) higher than MNC (24.6%), with 0.24s/img inference (~6x faster than MNC's 1.37s/img) and 0.53s/img training (~4x faster than MNC's 2.05s/img).
  > When OHEM is not used, FCIS achieves an mAP$^r$@[0.5:0.95] score of 28.8% on COCO test-dev set, which is 4.2% absolutely (17% relatively) higher than that of MNC.
- **`C3`** [Section 'Experiments on COCO' (Comparison with MNC) & Table 2] (Tables: table_2): The accuracy improvement of FCIS over MNC on COCO test-dev is more significant for larger objects (small: 4.7->6.8, mid: 25.9->30.8, large: 43.6->49.5).
  > According to the COCO standard split of object sizes, the accuracy improvement is more significant for larger objects, indicating that FCIS can capture the detailed spatial information better.
- **`C4`** [Section 'Experiments on COCO' & Table 3 (tab:depth_coco)] (Tables: table_2, table_3): With OHEM, FCIS reaches 29.2% mAP^r@[0.5:0.95] on COCO test-dev (ResNet-101); increasing depth to ResNet-152 yields 29.5% (+0.3%), while ResNet-50 yields 27.1%.
  > The accuracy is improved when the network depth is increased from 50 to 101, and gets saturated when the depth reaches 152.
- **`C5`** [Section 'Introduction', Section 'Experiments on COCO' (COCO Segmentation Challenge 2016 Entry), & Table 4 (tab:challenge_coco)] (Tables: table_4): FCIS wins 1st place in the COCO 2016 segmentation competition; the Introduction states it outperforms 2nd place by 12% relatively, while the Experiments section reports 37.6% vs G-RMI's 33.8% (3.8% absolute, 11% relative) on COCO test-dev and 9.2% (32% relative) above MNC+++ (28.4%).
  > The final result is 37.6%, which is 3.8% (11% relatively) higher than G-RMI, the 2nd place entry in 2016, and 9.2% (32% relatively) higher than MNC+++, the 1st place entry in 2015.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Internal discrepancy in relative gain over COCO 2016 runner-up (12% in Introduction vs. 11% / 11.24% in Experiments and Table 4) (`tkt_0ffbb316dcc3`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In the Introduction, the paper states that FCIS wins 1st place in the COCO 2016 segmentation competition by outperforming the 2nd-place entry by 12% relatively. However, Table 4 (COCO test-dev) reports FCIS +ensemble at 37.6% mAP^r@[0.5:0.95] and 2nd-place G-RMI (2016) at 33.8%, and the Experiments section computes this gap as 3.8% absolute (11% relative). Directly computing (37.6 - 33.8) / 33.8 gives 11.24%, which rounds to 11%, not 12%. (Note: the 12% figure could potentially refer to the official COCO test-std leaderboard rather than test-dev, though the paper does not report test-std numbers or clarify the split difference.) This is a localized, minor inconsistency that does not affect the winning margin or main conclusions.

**Evidence Anchors:**
- **Location:** Section 'Introduction' (`text`, file `parsed/paper.md`)
> It wins the 1st place in COCO 2016 segmentation competition, outperforming the 2nd place entry by $12%$ in accuracy relatively.
- **Location:** Section 'Experiments on COCO' (COCO Segmentation Challenge 2016 Entry) (`text`, file `parsed/paper.md`)
> The final result is 37.6%, which is 3.8% (11% relatively) higher than G-RMI, the 2nd place entry in 2016, and 9.2% (32% relatively) higher than MNC+++, the 1st place entry in 2015.

**Math / Logic Trace:**

From Table 4 (COCO test-dev, mAP^r@[0.5:0.95]): FCIS +ensemble = 37.6%, G-RMI (2016) = 33.8%. Absolute gain = 37.6 - 33.8 = 3.8 percentage points. Relative gain = (37.6 - 33.8) / 33.8 * 100% = 11.2426%, which rounds to 11%, matching the Experiments section ('11% relatively') but conflicting with the Introduction ('$12%$ in accuracy relatively'). Even accounting for 1-decimal rounding only reaches (37.65 - 33.75) / 33.75 = 11.56%, which barely crosses 11.5% under the most extreme rounding assumption.

**Reproducible Verification Command:**
- **Working Subdir:** `.` (expected exit code: `0`)
```bash
python3 analysis/verify_fcis_arithmetic.py
```
- **Observed Summary:** FCIS vs G-RMI (Table 4): abs=3.8%, rel=11.24% (rounds to 11%); Paper Intro claim: 12% relative | Sec 4.2 claim: 11% relative.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In the Introduction, the paper states that FCIS wins 1st place in the COCO 2016 segmentation competition by outperforming the 2nd-place entry by 12% relatively. However, Table 4 (COCO test-dev) reports FCIS +ensemble at 37.6% mAP^r@[0.5:0.95] and 2nd-place G-RMI (2016) at 33.8%, and the Experiments section computes this gap as 3.8% absolute (11% relative). Directly computing (37.6 - 33.8) / 33.8 gives 11.24%, which rounds to 11%, not 12%. (Note: the 12% figure could potentially refer to the official COCO test-std leaderboard rather than test-dev, though the paper does not report test-std numbers or clarify the split difference.) This is a localized, minor inconsistency that does not affect the winning margin or main conclusions.
  - **Anchor (Section 'Introduction', `text`, `parsed/paper.md`):**
    > It wins the 1st place in COCO 2016 segmentation competition, outperforming the 2nd place entry by $12%$ in accuracy relatively.
  - **Anchor (Section 'Experiments on COCO' (COCO Segmentation Challenge 2016 Entry), `text`, `parsed/paper.md`):**
    > The final result is 37.6%, which is 3.8% (11% relatively) higher than G-RMI, the 2nd place entry in 2016, and 9.2% (32% relatively) higher than MNC+++, the 1st place entry in 2015.
  - **Verification Command (`.`):** `python3 analysis/verify_fcis_arithmetic.py` (exit `0` — FCIS vs G-RMI (Table 4): abs=3.8%, rel=11.24% (rounds to 11%); Paper Intro claim: 12% relative | Sec 4.2 claim: 11% relative.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against the full paper text and Table 4. The Introduction explicitly states FCIS outperforms the 2nd-place COCO 2016 entry by 12% relatively, whereas Section 'Experiments on COCO' and Table 4 report 37.6% vs. 33.8% mAP^r@[0.5:0.95] on COCO test-dev, yielding (37.6 - 33.8) / 33.8 = 11.24% (explicitly reported as '11% relatively' in Section 4.2). No footnote, caption, or appendix explains the 12% figure as a separate test-std split. Confirming as a genuine localized minor inconsistency (impact_tier=minor, severity=low).
  - **Anchor (Section 'Introduction', `text`, `parsed/paper.md`):**
    > It wins the 1st place in COCO 2016 segmentation competition, outperforming the 2nd place entry by $12%$ in accuracy relatively.
  - **Anchor (Section 'Experiments on COCO' (COCO Segmentation Challenge 2016 Entry), `text`, `parsed/paper.md`):**
    > The final result is 37.6%, which is 3.8% (11% relatively) higher than G-RMI, the 2nd place entry in 2016, and 9.2% (32% relatively) higher than MNC+++, the 1st place entry in 2015.
  - **Verification Command (`.`):** `python3 analysis/verify_fcis_arithmetic.py` (exit `0` — Confirmed: (37.6 - 33.8) / 33.8 = 11.24% (rounds to 11%), matching Sec 4.2 ('11%') and contradicting Intro ('$12%$').)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
