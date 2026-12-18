# Audit Report: Cascaded Pyramid Network for Multi-Person Pose Estimation

## Executive Summary

- **Paper ID:** `arxiv_1711_07319_5dcb7e3344`
- **Status:** `in_review`
- **Authors:** Yilun Chen, Zhicheng Wang, Yuxiang Peng, Zhiqiang Zhang, Gang Yu, Jian Sun
- **Year:** 2017
- **Venue:** IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings - IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/cvpr.2018.00742`
- **arXiv ID:** `1711.07319`
- **Paper Type:** `methodological`
- **Identification Strategy:** Supervised benchmark evaluation with ablation experiments (no causal identification): models trained on MS COCO trainval and evaluated on COCO minival, test-dev, and test-challenge using OKS-based AP in a top-down detector-plus-pose-estimator pipeline
- **Generated At:** 2026-12-18 02:38:35 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 3 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 2 |
| Total Tickets | 5 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Introduction; Conclusion; Tables 9 and 10] (Tables: table_9, table_10): CPN achieves state-of-the-art COCO keypoint results of 73.0 AP on test-dev and 72.1 AP on test-challenge, a 19% relative improvement over 60.5 from the COCO 2016 keypoint challenge winner.
  > we achieve state-of-art results on the COCO keypoint benchmark, with average precision at 73.0 on the COCO test-dev dataset and 72.1 on the COCO test-challenge dataset, which is a 19% relative improvement compared with 60.5 from the COCO 2016 keypoint challenge.
- **`C2`** [Ablation Experiment, Cascaded Pyramid Network; Table 3] (Tables: table_3): On COCO minival, adding RefineNet to GlobalNet raises AP from 66.6 to 68.6, and with online hard keypoint mining to 69.4, outperforming the 8-stage hourglass (66.9 AP) at far lower cost (6.20G vs 19.48G FLOPs).
  > After refined by the RefineNet, it increases 2.0 AP and yields the results of 68.6 AP. Furthermore, when online hard keypoints mining is applied in RefineNet, our network finally achieves 69.4 AP.
- **`C3`** [Ablation Experiment, Online Hard Keypoints Mining; Tables 6 and 7] (Tables: table_6, table_7): Online hard keypoint mining in RefineNet improves overall AP by 0.8 points to 69.4 over normal L2 loss, with the best result at M=8 hard keypoints per person.
  > when online hard keypoints mining is applied in RefineNet, the performance of overall network increases 0.8 AP and finally achieves 69.4 AP comparing to normal l2 loss.
- **`C4`** [Ablation Experiment, Person Detector; Tables 1 and 2] (Tables: table_1, table_2): In the top-down pipeline, Soft-NMS surpasses hard NMS on both detection and keypoint AP, and keypoint AP saturates as detector AP rises (69.4 to 69.8 despite much higher detection AP), implying hard-keypoint accuracy matters more than extra boxes.
  > From the table, we can see that Soft-NMS \cite{softNMS} surpasses the hard NMS method on the performance of both detection and keypoints detection.
- **`C5`** [Results on MS COCO Keypoints Challenge; Tables 9, 10 and 11] (Tables: table_9, table_10, table_11): The headline 73.0 test-dev AP and 72.1 test-challenge AP come from ensembled CPN+ models; a single CPN model achieves 72.1 AP on test-dev, without extra training data in either case.
  > Without extra data involved in training, we achieve 72.1 AP using a single model of CPN and 73.0 using ensembled models of CPN with different ground truth heatmaps.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [MEDIUM] Winning ablation settings rest on 0.1-0.4 point single-score margins with no repeat-run spread (`tkt_1a4aaf64e951`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `multiple_comparisons`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The ablation choices rest on single reported scores with no repeat runs or spread measure. The mined count M=8 is called best although it leads the next choices by only 0.4 points (69.4 versus 69.0 in Table 6); the chosen RefineNet design leads the one-bottleneck design by only 0.2 points (69.4 versus 69.2 in Table 4); and adding the second feature level improves the score by only 0.1 points (68.4 versus 68.3 in Table 5). All of these choices were compared on the same COCO minival set, so picking the largest of several single scores can reward run-to-run noise. This does not overturn the larger arithmetic gains (2.0 points for RefineNet without mining and 0.8 points for mining), but the ranking of the winning settings is not established.

**Evidence Anchors:**
- **Location:** Online Hard Keypoints Mining section (`text`)
> For $M = 8$, the performance of second stage achieves the best result for the balanced training between hard keypoints and simple keypoints.
- **Location:** Table 6, mined-count sweep row (M = 6, 8, 10, 12, 14, 17) (`table`)
> | AP (OKS) | 68.8 | 69.4 | 69.0 | 69.0 | 69.0 | 68.6 |
- **Location:** Table 4, one-bottleneck RefineNet design row (`table`)
> | GlobalNet + 1 bottleneck +Concat | 69.2 | 6.92G |
- **Location:** Table 4, chosen RefineNet design row (`table`)
> | ours (CPN) | 69.4 | 6.20G |
- **Location:** Table 5, C2-only connection row (`table`)
> | $C_2$ | 68.3 | 5.02G |
- **Location:** Table 5, C2 to C3 connection row (`table`)
> | $C_2\sim C_3$ | 68.4 | 5.50G |
- **Location:** Ablation Experiment opening paragraph (`text`)
> Unless otherwise specified, all experiments are evaluated on MS COCO minival dataset in this subsection.

**Math / Logic Trace:**

Arithmetic plus selection logic, no file reads: (1) Table 6 gives AP 69.4 at M=8 and 69.0 at M=10, 12 and 14, so the winning margin is 69.4 - 69.0 = 0.4 AP after searching 6 mined counts. (2) Table 4 gives 69.4 for the chosen design versus 69.2 for the one-bottleneck design, a margin of 0.2 AP across 3 RefineNet designs. (3) Table 5 gives 68.4 for C2~C3 versus 68.3 for C2 only, a margin of 0.1 AP across 4 connection choices. (4) The ablation opening states all experiments in the subsection use the same COCO minival set, and the paper reports one score per setting with no repeated runs and no spread, so none of these three winning margins can be separated from run-to-run variation, and selecting the maximum of several single scores is biased upward by noise. (5) For scale, the larger gains do check out arithmetically (68.6 - 66.6 = 2.0 AP for RefineNet without mining; 69.4 - 68.6 = 0.8 AP for mining), hence major for the best-setting sub-claims in C2/C3 but not critical to the headline direction of those claims.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The ablation choices rest on single reported scores with no repeat runs or spread measure. The mined count M=8 is called best although it leads the next choices by only 0.4 points (69.4 versus 69.0 in Table 6); the chosen RefineNet design leads the one-bottleneck design by only 0.2 points (69.4 versus 69.2 in Table 4); and adding the second feature level improves the score by only 0.1 points (68.4 versus 68.3 in Table 5). All of these choices were compared on the same COCO minival set, so picking the largest of several single scores can reward run-to-run noise. This does not overturn the larger arithmetic gains (2.0 points for RefineNet without mining and 0.8 points for mining), but the ranking of the winning settings is not established.
  - **Anchor (Online Hard Keypoints Mining section, `text`):**
    > For $M = 8$, the performance of second stage achieves the best result for the balanced training between hard keypoints and simple keypoints.
  - **Anchor (Table 6, mined-count sweep row (M = 6, 8, 10, 12, 14, 17), `table`):**
    > | AP (OKS) | 68.8 | 69.4 | 69.0 | 69.0 | 69.0 | 68.6 |
  - **Anchor (Table 4, one-bottleneck RefineNet design row, `table`):**
    > | GlobalNet + 1 bottleneck +Concat | 69.2 | 6.92G |
  - **Anchor (Table 4, chosen RefineNet design row, `table`):**
    > | ours (CPN) | 69.4 | 6.20G |
  - **Anchor (Table 5, C2-only connection row, `table`):**
    > | $C_2$ | 68.3 | 5.02G |
  - **Anchor (Table 5, C2 to C3 connection row, `table`):**
    > | $C_2\sim C_3$ | 68.4 | 5.50G |
  - **Anchor (Ablation Experiment opening paragraph, `text`):**
    > Unless otherwise specified, all experiments are evaluated on MS COCO minival dataset in this subsection.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Arithmetic and the absence claim both verify. The winning margins are 69.4 - 69.0 = 0.4 AP for M=8 over the next mined counts, 69.4 - 69.2 = 0.2 AP for the chosen RefineNet design over the one-bottleneck design, and 68.4 - 68.3 = 0.1 AP for the first added feature level, all selected on the same COCO minival set with one reported score per setting and no repeated runs, seeds, spread or error bars anywhere in the text, tables or footnotes. Partial defenses do not rescue the accuracy rankings: the chosen Table 4 design is cheaper (6.20G versus 6.92G FLOPs), which supports choosing it on efficiency grounds, and Table 5's cumulative C2-to-C2~C5 gain is 1.1 AP, yet the authors still claim accuracy outperformance and monotonic improvement, and M=8 has no cost advantage. The larger gains (68.6 - 66.6 = 2.0 AP and 69.4 - 68.6 = 0.8 AP) check out arithmetically, so the ticket is correctly scoped to the unestablished ranking of winning settings.
  - **Anchor (Online Hard Keypoints Mining section, `text`):**
    > For $M = 8$, the performance of second stage achieves the best result for the balanced training between hard keypoints and simple keypoints.
  - **Anchor (Table 6, mined-count sweep row (M = 6, 8, 10, 12, 14, 17), `table`):**
    > | AP (OKS) | 68.8 | 69.4 | 69.0 | 69.0 | 69.0 | 68.6 |
  - **Anchor (Table 4, one-bottleneck RefineNet design row, `table`):**
    > | GlobalNet + 1 bottleneck +Concat | 69.2 | 6.92G |
  - **Anchor (Table 4, chosen RefineNet design row, `table`):**
    > | ours (CPN) | 69.4 | 6.20G |
  - **Anchor (Table 5, C2-only connection row, `table`):**
    > | $C_2$ | 68.3 | 5.02G |
  - **Anchor (Table 5, C2 to C3 connection row, `table`):**
    > | $C_2\sim C_3$ | 68.4 | 5.50G |
  - **Anchor (Table 5, C2 to C5 connection row, `table`):**
    > | $C_2\sim C_5$ | 69.4 | 6.20G |
  - **Anchor (Ablation Experiment opening paragraph, `text`):**
    > Unless otherwise specified, all experiments are evaluated on MS COCO minival dataset in this subsection.
  - **Anchor (Cascaded Pyramid Network ablation, Design Choices of RefineNet, `text`):**
    > We find that our RefineNet structure can effectively achieve more than 2 points gain compared with GlobalNet only and for refinement of keypoints and also outperforms other design implementations followed by GlobalNet.
  - **Anchor (Cascaded Pyramid Network ablation, feature-level connections discussion, `text`):**
    > We can find that the performance improves as more levels of features are utilized.

### [LOW] Wrong extra compute stated for the square input size (`tkt_909878693af2`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the Data Pre-processing discussion, the paper says the square input size works as well as the default rectangular size but costs almost 2G more FLOPs. Table 8 shows only one model at both sizes, the 8-stage Hourglass: 19.5G FLOPs at 256x192 and 25.9G FLOPs at 256x256, a difference of 6.4G, not almost 2G. The CPN rows in Table 8 are at 256x192 and 384x288, with no 256x256 row, so if the sentence was meant to describe CPN, the cited table does not provide that comparison. The direction of the point is unchanged (the square input is more expensive and its AP, 67.1 versus 66.9, is similar), but the stated extra cost is wrong by 4.4G for the tabled comparison.

**Evidence Anchors:**
- **Location:** Data Pre-processing section (`text`)
> it's worth noting that the input size $256\times 192$ actually works as well as $256\times 256$ which costs more computations of almost 2G FLOPs using the same cropping strategy.
- **Location:** Table 8 (`table`)
> | 8-stage Hourglass | $256\times 192$ | 19.5G | 66.9 |
- **Location:** Table 8 (`table`)
> | 8-stage Hourglass | $256\times 256$ | 25.9G | 67.1 |
- **Location:** Table 8 (`table`)
> | CPN (ResNet-50) | $256\times 192$ | 6.2G | 69.4 |
- **Location:** Table 8 (`table`)
> | CPN (ResNet-50) | $384\times 288$ | 13.9G | 71.6 |

**Math / Logic Trace:**

Table 8 gives 25.9G FLOPs for the 8-stage Hourglass at 256x256 and 19.5G FLOPs at 256x192. Subtracting gives 25.9 - 19.5 = 6.4G, which is 4.4G above the stated almost 2G and 3.20 times 2.0G. No CPN row at 256x256 appears in Table 8; the CPN rows shown use 256x192 and 384x288. Therefore the sentence's cost figure does not match the only both-sizes comparison in the table it cites, and would be unsupported by that table if it referred to CPN.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the Data Pre-processing discussion, the paper says the square input size works as well as the default rectangular size but costs almost 2G more FLOPs. Table 8 shows only one model at both sizes, the 8-stage Hourglass: 19.5G FLOPs at 256x192 and 25.9G FLOPs at 256x256, a difference of 6.4G, not almost 2G. The CPN rows in Table 8 are at 256x192 and 384x288, with no 256x256 row, so if the sentence was meant to describe CPN, the cited table does not provide that comparison. The direction of the point is unchanged (the square input is more expensive and its AP, 67.1 versus 66.9, is similar), but the stated extra cost is wrong by 4.4G for the tabled comparison.
  - **Anchor (Data Pre-processing section, `text`):**
    > it's worth noting that the input size $256\times 192$ actually works as well as $256\times 256$ which costs more computations of almost 2G FLOPs using the same cropping strategy.
  - **Anchor (Table 8, `table`):**
    > | 8-stage Hourglass | $256\times 192$ | 19.5G | 66.9 |
  - **Anchor (Table 8, `table`):**
    > | 8-stage Hourglass | $256\times 256$ | 25.9G | 67.1 |
  - **Anchor (Table 8, `table`):**
    > | CPN (ResNet-50) | $256\times 192$ | 6.2G | 69.4 |
  - **Anchor (Table 8, `table`):**
    > | CPN (ResNet-50) | $384\times 288$ | 13.9G | 71.6 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** I independently verified the mismatch in the full text, tables, and table footnotes, and found no appendix, footnote, or other passage explaining a different referent or cost basis. The Data Pre-processing sentence cites Table 8 and states that the square $256\times 256$ input costs almost 2G more FLOPs than $256\times 192$. The only model tabled at both sizes is the 8-stage Hourglass, at 19.5G and 25.9G FLOPs, so the tabled difference is 25.9 - 19.5 = 6.4G, which is 4.4G above 2.0G and 3.20 times as large. The CPN rows in Table 8 are tabled at $256\times 192$ and $384\times 288$, with no $256\times 256$ row, so a CPN reading would also be unsupported by the cited table. The qualitative point is unchanged because the Hourglass AP values are similar (67.1 vs 66.9) and the square input is more expensive under either reading, which supports the ticket's minor/minor-impact framing rather than a larger flaw.
  - **Anchor (Data Pre-processing section, `text`):**
    > it's worth noting that the input size $256\times 192$ actually works as well as $256\times 256$ which costs more computations of almost 2G FLOPs using the same cropping strategy.
  - **Anchor (Table 8, `table`):**
    > | 8-stage Hourglass | $256\times 192$ | 19.5G | 66.9 |
  - **Anchor (Table 8, `table`):**
    > | 8-stage Hourglass | $256\times 256$ | 25.9G | 67.1 |
  - **Anchor (Table 8, `table`):**
    > | CPN (ResNet-50) | $256\times 192$ | 6.2G | 69.4 |
  - **Anchor (Table 8, `table`):**
    > | CPN (ResNet-50) | $384\times 288$ | 13.9G | 71.6 |
  - **Verification Command (`analysis`):** `python3 -c 'square=25.9;rect=19.5;diff=round(square-rect,1);print(diff);print(round(diff-2.0,1));print(round(diff/2.0,2))'` (exit `0` — Prints 6.4, 4.4, and 3.2: the Table 8 Hourglass square-minus-rectangle FLOPs difference is 6.4G, i.e. 4.4G above the stated almost 2G and 3.20 times 2.0G.)

### [LOW] Claimed superiority over OHEM is not backed by any OHEM result in the mining comparisons (`tkt_37635966e572`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the Online Hard Keypoints Mining section, the authors write that their method is more stable than OHEM (online hard example mining) and outperforms the OHEM strategy in accuracy. Tables 6 and 7, however, only compare their own keypoint-level mining (called L2 loss* in Table 7) against ordinary L2 loss and against different choices of the mined count M; no row reports a pose model trained with OHEM, and no stability measure is given. The supported comparison is the 0.8-point gain over ordinary L2 loss (69.4 versus 68.6), so this unsupported superiority claim is a localized problem rather than a refutation of the mining gain itself.

**Evidence Anchors:**
- **Location:** Online Hard Keypoints Mining section (`text`)
> As a result, our method is more stable, and outperforms OHEM strategy in accuracy.
- **Location:** Table 7 caption (loss-function comparison) (`table`)
> ``L2 loss*'' means L2 loss with online hard keypoints mining.
- **Location:** Table 7, row pairing L2 loss in GlobalNet with L2 loss* in RefineNet (`table`)
> | L2 loss | L2 loss* | 69.4 |

**Math / Logic Trace:**

Logic check, no file reads: (1) The quoted sentence asserts two comparisons against OHEM: greater stability and higher accuracy. (2) Table 7 defines its starred loss as the authors' own online hard keypoint mining, not OHEM, and its five rows are only the combinations of no loss / ordinary L2 loss / L2 loss* across the two stages, with scores 68.2, 68.6, 68.5, 69.4 and 69.1. (3) Table 6 varies only the mined count M (6, 8, 10, 12, 14, 17). (4) Counting every row label in Tables 3-7 hardcoded in the verification script gives 23 labels and 0 rows naming an OHEM pose-loss comparator, so no OHEM accuracy value exists from which a difference, or any stability ordering, could be computed. (5) The separate mining-versus-ordinary-L2 comparison is computable and correct: 69.4 - 68.6 = 0.8 AP, which is why the impact is minor rather than critical for claim C3.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the Online Hard Keypoints Mining section, the authors write that their method is more stable than OHEM (online hard example mining) and outperforms the OHEM strategy in accuracy. Tables 6 and 7, however, only compare their own keypoint-level mining (called L2 loss* in Table 7) against ordinary L2 loss and against different choices of the mined count M; no row reports a pose model trained with OHEM, and no stability measure is given. The supported comparison is the 0.8-point gain over ordinary L2 loss (69.4 versus 68.6), so this unsupported superiority claim is a localized problem rather than a refutation of the mining gain itself.
  - **Anchor (Online Hard Keypoints Mining section, `text`):**
    > As a result, our method is more stable, and outperforms OHEM strategy in accuracy.
  - **Anchor (Table 7 caption (loss-function comparison), `table`):**
    > ``L2 loss*'' means L2 loss with online hard keypoints mining.
  - **Anchor (Table 7, row pairing L2 loss in GlobalNet with L2 loss* in RefineNet, `table`):**
    > | L2 loss | L2 loss* | 69.4 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independent full-text, table, footnote and conclusion check confirms the flaw and finds no valid defense. The text asserts both greater stability and higher accuracy than OHEM, but Tables 6 and 7 compare only the authors' own keypoint-level mining (defined as L2 loss*) against ordinary L2 loss and against different mined counts M; no pose model trained with an OHEM strategy and no stability measure are reported. The only other OHEM mention in the paper is a detector configuration in Table 2, confounded with backbone, NMS and multiscale changes, not an isolated pose-loss comparator. The separately supported comparison, 69.4 - 68.6 = 0.8 AP versus ordinary L2 loss, checks out, so the ticket is correctly scoped as a real but localized minor flaw.
  - **Anchor (Online Hard Keypoints Mining section, `text`):**
    > As a result, our method is more stable, and outperforms OHEM strategy in accuracy.
  - **Anchor (Table 7 caption (loss-function comparison), `table`):**
    > ``L2 loss*'' means L2 loss with online hard keypoints mining.
  - **Anchor (Table 7, row pairing L2 loss in GlobalNet with L2 loss* in RefineNet, `table`):**
    > | L2 loss | L2 loss* | 69.4 |
  - **Anchor (Table 2 caption, detector configurations (the only other OHEM mention in the paper), `table`):**
    > FPN-2: Res101 with Soft-NMS and OHEM \cite{ohem} applied


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (2)

### [HIGH] Abstract and conclusion present ensembled CPN+ scores without identifying them as ensemble results (`tkt_8ed6ab3fb552`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The abstract, introduction and conclusion report 73.0 AP on COCO test-dev and 72.1 AP on COCO test-challenge as results of the proposed algorithm, without saying these are ensemble scores. The results section and Table 11 show that a single CPN model scores 72.1 AP on test-dev and has no reported single-model score on test-challenge (shown as '-'), while the ensembled CPN+ models score 73.0 and 72.1. Ensembling adds 0.9 AP on test-dev and 1.8 AP on the minival split, both larger than the 0.7 AP margin over the next listed competitor (oks*, 71.4 AP) in the test-challenge table, so the paper does not show that a single model would keep the same test-challenge ranking. The full ensembled system still leads the listed tables, but the headline presentation overstates what was shown for a single model.

**Evidence Anchors:**
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> we achieve state-of-art results on the COCO keypoint benchmark, with average precision at 73.0 on the COCO test-dev dataset and 72.1 on the COCO test-challenge dataset, which is a 19% relative improvement compared with 60.5 from the COCO 2016 keypoint challenge.
- **Location:** Results on MS COCO Keypoints Challenge (`text`, file `parsed/paper.md`)
> Without extra data involved in training, we achieve 72.1 AP using a single model of CPN and 73.0 using ensembled models of CPN with different ground truth heatmaps.
- **Location:** Table 11 (`table`, file `parsed/paper.md`)
> | Ours (CPN) | 72.7 | 72.1 | - |
- **Location:** Table 11 (`table`, file `parsed/paper.md`)
> | Ours (CPN+) | 74.5 | 73.0 | 72.1 |
- **Location:** Table 11 caption (`table`, file `parsed/paper.md`)
> ``+'' indicates ensembled model.
- **Location:** Table 9 (`table`, file `parsed/paper.md`)
> | oks* | 71.4 | 89.4 | 78.1 | 65.9 | 79.1 | 77.2 | 93.6 | 83.4 | 71.8 | 84.5 |

**Math / Logic Trace:**

From Table 11: ensembled minus single on test-dev = 73.0 - 72.1 = 0.9 AP; on minival = 74.5 - 72.7 = 1.8 AP. Single-model test-challenge AP is '-' (not reported) while ensembled AP is 72.1. From Table 9, the next competitor oks* has 71.4 AP, so the ensembled test-challenge margin is only 72.1 - 71.4 = 0.7 AP, smaller than both observed ensemble gains (0.9 and 1.8 AP). Therefore a single-model test-challenge ranking cannot be inferred, and the abstract/conclusion wording that attaches the ensemble scores to the algorithm generally, with no ensemble qualifier, is misleading even though the results section and tables disclose the '+' ensembling.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The abstract, introduction and conclusion report 73.0 AP on COCO test-dev and 72.1 AP on COCO test-challenge as results of the proposed algorithm, without saying these are ensemble scores. The results section and Table 11 show that a single CPN model scores 72.1 AP on test-dev and has no reported single-model score on test-challenge (shown as '-'), while the ensembled CPN+ models score 73.0 and 72.1. Ensembling adds 0.9 AP on test-dev and 1.8 AP on the minival split, both larger than the 0.7 AP margin over the next listed competitor (oks*, 71.4 AP) in the test-challenge table, so the paper does not show that a single model would keep the same test-challenge ranking. The full ensembled system still leads the listed tables, but the headline presentation overstates what was shown for a single model.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > we achieve state-of-art results on the COCO keypoint benchmark, with average precision at 73.0 on the COCO test-dev dataset and 72.1 on the COCO test-challenge dataset, which is a 19% relative improvement compared with 60.5 from the COCO 2016 keypoint challenge.
  - **Anchor (Results on MS COCO Keypoints Challenge, `text`, `parsed/paper.md`):**
    > Without extra data involved in training, we achieve 72.1 AP using a single model of CPN and 73.0 using ensembled models of CPN with different ground truth heatmaps.
  - **Anchor (Table 11, `table`, `parsed/paper.md`):**
    > | Ours (CPN) | 72.7 | 72.1 | - |
  - **Anchor (Table 11, `table`, `parsed/paper.md`):**
    > | Ours (CPN+) | 74.5 | 73.0 | 72.1 |
  - **Anchor (Table 11 caption, `table`, `parsed/paper.md`):**
    > ``+'' indicates ensembled model.
  - **Anchor (Table 9, `table`, `parsed/paper.md`):**
    > | oks* | 71.4 | 89.4 | 78.1 | 65.9 | 79.1 | 77.2 | 93.6 | 83.4 | 71.8 | 84.5 |

### [MEDIUM] Final tables change the pose backbone and detector together without isolating either effect (`tkt_e4e6e7d89072`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The ablation experiments use a ResNet-50 pose model with a detector whose person AP is 55.3 on COCO minival and reach 69.4 AP. The final leaderboard tables switch to a ResNet-Inception pose backbone and a stronger detector whose person AP is 62.9, and the single final model reaches 72.7 AP on minival. In the detector sweep, raising the detector to the same 62.9 person AP raises the 69.4 ablation score only to 69.8 AP (+0.4). That leaves a +2.9 AP gap between the detector-matched ablation score and the final single-model score that is not isolated between the backbone change and any other undisclosed final settings (for example, the final input size is not stated in the results section or the final table captions, even though a larger input alone gives 71.6 AP for the ResNet-50 model in Table 8). The tables therefore support a claim about the full submitted system, but cannot by themselves credit the jump from the ablation results to the final scores to the proposed CPN design alone.

**Evidence Anchors:**
- **Location:** Person Detector ablation (`text`, file `parsed/paper.md`)
> we use the same detector with a general AP of 41.1 and person AP of 55.3 on the COCO minival dataset in the ablation experiments by default
- **Location:** Table 3 (`table`, file `parsed/paper.md`)
> | CPN (ResNet-50) | 69.4 | 6.20G | 102 MB |
- **Location:** Table 9 caption (`table`, file `parsed/paper.md`)
> CPN and CPN+ in this table all use the backbone of ResNet-Inception \cite{resinc} framework.
- **Location:** Table 9 caption (`table`, file `parsed/paper.md`)
> The human detector of Ours+ is a detector that has an AP of 62.9 of human class on COCO minival dataset.
- **Location:** Table 2 (`table`, file `parsed/paper.md`)
> | ensemble-2 | 52.1 | 62.9 | 74.7 | 69.8 |
- **Location:** Table 2 (`table`, file `parsed/paper.md`)
> | FPN-2 | 41.1 | 55.3 | 67.0 | 69.4 |
- **Location:** Table 11 (`table`, file `parsed/paper.md`)
> | Ours (CPN) | 72.7 | 72.1 | - |

**Math / Logic Trace:**

Ablation single CPN (ResNet-50, detector person AP 55.3): 69.4 minival AP (Table 3). Final single CPN (ResNet-Inception per caption, detector person AP 62.9): 72.7 minival AP (Table 11), a jump of 72.7 - 69.4 = 3.3 AP with two system components changed at once. Table 2 detector sweep starting at the same 69.4 score reaches only 69.8 when detector person AP rises 55.3 -> 62.9, i.e. 69.8 - 69.4 = +0.4 AP. Residual gap = 72.7 - 69.8 = 2.9 AP, which the paper does not decompose between the ResNet-Inception backbone and other final settings; Table 8 also shows input size alone can move the ResNet-50 model to 71.6 AP, and the final input size is not stated for Tables 9-11. Hence the final-vs-ablation gain is not identified as an effect of the CPN design.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The ablation experiments use a ResNet-50 pose model with a detector whose person AP is 55.3 on COCO minival and reach 69.4 AP. The final leaderboard tables switch to a ResNet-Inception pose backbone and a stronger detector whose person AP is 62.9, and the single final model reaches 72.7 AP on minival. In the detector sweep, raising the detector to the same 62.9 person AP raises the 69.4 ablation score only to 69.8 AP (+0.4). That leaves a +2.9 AP gap between the detector-matched ablation score and the final single-model score that is not isolated between the backbone change and any other undisclosed final settings (for example, the final input size is not stated in the results section or the final table captions, even though a larger input alone gives 71.6 AP for the ResNet-50 model in Table 8). The tables therefore support a claim about the full submitted system, but cannot by themselves credit the jump from the ablation results to the final scores to the proposed CPN design alone.
  - **Anchor (Person Detector ablation, `text`, `parsed/paper.md`):**
    > we use the same detector with a general AP of 41.1 and person AP of 55.3 on the COCO minival dataset in the ablation experiments by default
  - **Anchor (Table 3, `table`, `parsed/paper.md`):**
    > | CPN (ResNet-50) | 69.4 | 6.20G | 102 MB |
  - **Anchor (Table 9 caption, `table`, `parsed/paper.md`):**
    > CPN and CPN+ in this table all use the backbone of ResNet-Inception \cite{resinc} framework.
  - **Anchor (Table 9 caption, `table`, `parsed/paper.md`):**
    > The human detector of Ours+ is a detector that has an AP of 62.9 of human class on COCO minival dataset.
  - **Anchor (Table 2, `table`, `parsed/paper.md`):**
    > | ensemble-2 | 52.1 | 62.9 | 74.7 | 69.8 |
  - **Anchor (Table 2, `table`, `parsed/paper.md`):**
    > | FPN-2 | 41.1 | 55.3 | 67.0 | 69.4 |
  - **Anchor (Table 11, `table`, `parsed/paper.md`):**
    > | Ours (CPN) | 72.7 | 72.1 | - |


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
