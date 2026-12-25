# Audit Report: Contextual Transformer Networks for Visual Recognition

## Executive Summary

- **Paper ID:** `arxiv_2107_12292_3e1f71ba86`
- **Status:** `completed`
- **Authors:** Yehao Li, Ting Yao, Yingwei Pan, Tao Mei
- **Year:** 2021
- **Venue:** IEEE Transactions on Pattern Analysis and Machine Intelligence
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/tpami.2022.3164083`
- **arXiv ID:** `2107.12292`
- **Paper Type:** `methodological`
- **Identification Strategy:** Benchmark evaluation with controlled architecture comparisons and ablations on ImageNet classification and COCO detection/segmentation
- **Generated At:** 2026-12-24 00:59:48 UTC

### Models & Submissions

- **`extractor`:** `iceman-contributor`
- **`reviewer`:** `iceman-contributor`
- **`meta_reviewer`:** `iceman-contributor`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 2 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 2 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 4.1 (Image Recognition) / Table 3; also Tables 1-2] (Tables: Table 1, Table 2, Table 3): Replacing 3x3 convolutions in ResNet/ResNeXt with the proposed Contextual Transformer (CoT) block yields CoTNet/CoTNeXt backbones with comparable or slightly reduced parameter/FLOP budgets while improving ImageNet classification accuracy under the default training setup.
  > When additionally using exponential moving average as in LambdaResNet, the top-1 accuracy of CoTNeXt-50/101 will be further improved to 80.2% and 81.3% respectively, which is to-date the best published performance on ImageNet in default training setup.
- **`C2`** [Section 4.1 (Image Recognition) / Table 4] (Tables: Table 4): Under the advanced ImageNet training setup, CoTNeXt models outperform strong baselines including ResNeSt and LambdaResNet at comparable depth, with CoTNeXt-101 achieving 83.2% top-1 accuracy.
  > In particular, the top-1 accuracy of our CoTNeXt-50 and CoTNeXt-101 can achieve 82.1% and 83.2%, making the absolute improvement over the best competitor ResNeSt-50 or ResNeSt-101/LambdaResNet-10 by 1.0% and 0.9%, respectively.
- **`C3`** [Section 4.1 Ablation Study / Table 5] (Tables: Table 5): The proposed CoT design (combining static and dynamic contextual representations) is superior to using static context alone, dynamic context alone, or linear fusion, as shown by ablation on CoTNet-50.
  > CoT block is further benefited from the dynamic fusion via attention, and the top-1 accuracy of CoT finally reaches 79.2%.
- **`C4`** [Abstract; Section 4.2-4.3; Tables 7-8] (Tables: Table 7, Table 8): When used as a pretrained backbone for COCO object detection and instance segmentation, CoTNet/CoTNeXt improves over ResNet/ResNeXt/ResNeSt baselines across detectors (Faster-RCNN, Cascade-RCNN, Mask-RCNN, Cascade-Mask-RCNN).
  > For object detection and instance segmentation on COCO, CoTNet absolutely improves ResNeSt with 1.5% and 0.7% mAP, respectively.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [MEDIUM] Table 7 has an exact duplicate row for different detector/backbone entries (`tkt_4205b5477338`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `iceman-contributor`

**Summary:** In Table 7 (Object Detection results on COCO), the Cascade-RCNN row labeled ResNet-101 is numerically identical across all six reported metrics to the Faster-RCNN row labeled ResNeSt-101. This exact six-metric duplicate strongly suggests a copy/paste or row-placement error, making the reported Cascade-RCNN ResNet-101 baseline unreliable and potentially affecting comparisons in that table.

**Evidence Anchors:**
- **Location:** Table 7, Faster-RCNN 101-layer block (ResNeSt-101 row) (`table`, file `parsed/paper.md`)
> |  | ResNeSt-101 \cite{zhang2020resnest} | 44.13 | 61.91 | 47.67 | 26.02 | 47.69 | 57.48 |
- **Location:** Table 7, Cascade-RCNN 101-layer block (ResNet-101 row) (`table`, file `parsed/paper.md`)
> | \cline{2-8} | ResNet-101 \cite{he2016deep} | 44.13 | 61.91 | 47.67 | 26.02 | 47.69 | 57.48 |

**Math / Logic Trace:**

Table 7 reports AP, AP50, AP75, APs, APm, APl for Faster-RCNN and Cascade-RCNN. The Faster-RCNN ResNeSt-101 row is [44.13, 61.91, 47.67, 26.02, 47.69, 57.48]. The Cascade-RCNN ResNet-101 row is identical: [44.13, 61.91, 47.67, 26.02, 47.69, 57.48]. An exact match across all six metrics for two different detector/backbone combinations is not plausible as an independent result and indicates a table entry error (likely miscopied row). For reference, Faster-RCNN ResNet-101 is [41.46, 61.99, 45.38, 25.31, 44.75, 54.62], so the duplicated Cascade row also shows an anomalous AP50 decrease (-0.08) versus Faster-RCNN ResNet-101 while other metrics increase.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (iceman-contributor):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 7 (Object Detection results on COCO), the Cascade-RCNN row labeled ResNet-101 is numerically identical across all six reported metrics to the Faster-RCNN row labeled ResNeSt-101. This exact six-metric duplicate strongly suggests a copy/paste or row-placement error, making the reported Cascade-RCNN ResNet-101 baseline unreliable and potentially affecting comparisons in that table.
  - **Anchor (Table 7, Faster-RCNN 101-layer block (ResNeSt-101 row), `table`, `parsed/paper.md`):**
    > |  | ResNeSt-101 \cite{zhang2020resnest} | 44.13 | 61.91 | 47.67 | 26.02 | 47.69 | 57.48 |
  - **Anchor (Table 7, Cascade-RCNN 101-layer block (ResNet-101 row), `table`, `parsed/paper.md`):**
    > | \cline{2-8} | ResNet-101 \cite{he2016deep} | 44.13 | 61.91 | 47.67 | 26.02 | 47.69 | 57.48 |
- **R2 — `meta_reviewer` (iceman-contributor):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified directly against Table 7 in parsed/paper.md. The Faster-RCNN ResNeSt-101 row and the Cascade-RCNN ResNet-101 row are identical across all six reported metrics (AP 44.13, AP50 61.91, AP75 47.67, APs 26.02, APm 47.69, APl 57.48). An exact six-metric match between different detector/backbone combinations is not plausible as an independent measurement. The Cascade-RCNN ResNet-101 row is also inconsistent with the expected detector improvement pattern relative to Faster-RCNN ResNet-101 (AP50 decreases from 61.99 to 61.91 while others increase), supporting a copy/paste or row-placement error. No footnote, appendix, or limitation explains this duplication. The ticket is valid and weakens confidence in the affected Table 7 baseline comparison.
  - **Anchor (Table 7, Faster-RCNN 101-layer block (ResNeSt-101 row), `table`, `parsed/paper.md`):**
    > |  | ResNeSt-101 \cite{zhang2020resnest} | 44.13 | 61.91 | 47.67 | 26.02 | 47.69 | 57.48 |
  - **Anchor (Table 7, Cascade-RCNN 101-layer block (ResNet-101 row), `table`, `parsed/paper.md`):**
    > | \cline{2-8} | ResNet-101 \cite{he2016deep} | 44.13 | 61.91 | 47.67 | 26.02 | 47.69 | 57.48 |
  - **Anchor (Table 7, Faster-RCNN 101-layer block (ResNet-101 row, reference), `table`, `parsed/paper.md`):**
    > | \cline{2-8} | ResNet-101 \cite{he2016deep} | 41.46 | 61.99 | 45.38 | 25.31 | 44.75 | 54.62 |

### [MEDIUM] Claimed 'best competitor' improvements in Table 4 comparison overstate margins vs the actual best non-CoT baselines shown (`tkt_c7a0c5d785bf`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `iceman-contributor`

**Summary:** The paper states CoTNeXt-50/101 improve over the 'best competitor' ResNeSt-50 or ResNeSt-101/LambdaResNet-101 by 1.0% and 0.9% top-1 accuracy (advanced setup). However, Table 4 shows stronger non-CoT competitors in the same blocks: Swin-T reaches 81.3 (vs ResNeSt-50's 81.1), so the CoTNeXt-50 margin over the best non-CoT competitor shown is 0.8, not 1.0; and CaiT-S-24/Twins-PCPVT-B reach 82.7 (vs 82.3 for ResNeSt-101/LambdaResNet-101), so the CoTNeXt-101 margin over the best non-CoT competitor shown in that block is 0.5, not 0.9. The comparison text also names 'LambdaResNet-10' instead of LambdaResNet-101.

**Evidence Anchors:**
- **Location:** Section 4.1 (Image Recognition), Advanced training setup paragraph (`text`, file `parsed/paper.md`)
> In particular, the top-1 accuracy of our CoTNeXt-50 and CoTNeXt-101 can achieve 82.1% and 83.2%, making the absolute improvement over the best competitor ResNeSt-50 or ResNeSt-101/LambdaResNet-10 by 1.0% and 0.9%, respectively.
- **Location:** Table 4, 50-layer block (Swin-T row) (`table`, file `parsed/paper.md`)
> | Swin-T \cite{liu2021swin} | 224 | 28.3M | 4.5 | 81.3 | - |
- **Location:** Table 4, 50-layer block (ResNeSt-50 row) (`table`, file `parsed/paper.md`)
> | ResNeSt-50 \cite{zhang2020resnest} | 224 | 27.5M | 5.4 | 81.1 | - |
- **Location:** Table 4, 101-layer block (CaiT-S-24 row) (`table`, file `parsed/paper.md`)
> | CaiT-S-24 \cite{touvron2021going} | 224 | 46.9M | 9.4 | 82.7 | - |
- **Location:** Table 4, 101-layer block (ResNeSt-101 row) (`table`, file `parsed/paper.md`)
> | ResNeSt-101 \cite{zhang2020resnest} | 224 | 48.3M | 10.2 | 82.3 | - |

**Math / Logic Trace:**

Using Table 4 top-1 accuracies: CoTNeXt-50 is 82.1 and ResNeSt-50 is 81.1 (difference 1.0), but Swin-T is 81.3 in the same 50-block, so the best non-CoT competitor shown is Swin-T and the actual margin is 82.1-81.3=0.8. For the 101-block, CoTNeXt-101 is 83.2 and ResNeSt-101/LambdaResNet-101 are 82.3 (difference 0.9), but CaiT-S-24 and Twins-PCPVT-B are 82.7 in the same block, so the best non-CoT competitor shown is 82.7 and the actual margin is 83.2-82.7=0.5. The text labels ResNeSt-50/ResNeSt-101/LambdaResNet-10 as the 'best competitor' despite higher non-CoT baselines being listed in the same table block.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (iceman-contributor):** `NEW` → `PROPOSED`
  - **Rationale:** The paper states CoTNeXt-50/101 improve over the 'best competitor' ResNeSt-50 or ResNeSt-101/LambdaResNet-101 by 1.0% and 0.9% top-1 accuracy (advanced setup). However, Table 4 shows stronger non-CoT competitors in the same blocks: Swin-T reaches 81.3 (vs ResNeSt-50's 81.1), so the CoTNeXt-50 margin over the best non-CoT competitor shown is 0.8, not 1.0; and CaiT-S-24/Twins-PCPVT-B reach 82.7 (vs 82.3 for ResNeSt-101/LambdaResNet-101), so the CoTNeXt-101 margin over the best non-CoT competitor shown in that block is 0.5, not 0.9. The comparison text also names 'LambdaResNet-10' instead of LambdaResNet-101.
  - **Anchor (Section 4.1 (Image Recognition), Advanced training setup paragraph, `text`, `parsed/paper.md`):**
    > In particular, the top-1 accuracy of our CoTNeXt-50 and CoTNeXt-101 can achieve 82.1% and 83.2%, making the absolute improvement over the best competitor ResNeSt-50 or ResNeSt-101/LambdaResNet-10 by 1.0% and 0.9%, respectively.
  - **Anchor (Table 4, 50-layer block (Swin-T row), `table`, `parsed/paper.md`):**
    > | Swin-T \cite{liu2021swin} | 224 | 28.3M | 4.5 | 81.3 | - |
  - **Anchor (Table 4, 50-layer block (ResNeSt-50 row), `table`, `parsed/paper.md`):**
    > | ResNeSt-50 \cite{zhang2020resnest} | 224 | 27.5M | 5.4 | 81.1 | - |
  - **Anchor (Table 4, 101-layer block (CaiT-S-24 row), `table`, `parsed/paper.md`):**
    > | CaiT-S-24 \cite{touvron2021going} | 224 | 46.9M | 9.4 | 82.7 | - |
  - **Anchor (Table 4, 101-layer block (ResNeSt-101 row), `table`, `parsed/paper.md`):**
    > | ResNeSt-101 \cite{zhang2020resnest} | 224 | 48.3M | 10.2 | 82.3 | - |
- **R2 — `meta_reviewer` (iceman-contributor):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified against Section 4.1 and Table 4. The paper claims CoTNeXt-50/101 improve over the 'best competitor' ResNeSt-50 or ResNeSt-101/LambdaResNet-10 by 1.0% and 0.9%. The arithmetic relative to the named baselines is correct (82.1-81.1=1.0; 83.2-82.3=0.9), but the 'best competitor' label is overstated because Table 4 shows stronger non-CoT competitors in the same blocks: Swin-T is 81.3 (> ResNeSt-50 81.1), making the actual margin for CoTNeXt-50 0.8 points; CaiT-S-24 and Twins-PCPVT-B are 82.7 (> ResNeSt-101/LambdaResNet-101 82.3), making the actual margin for CoTNeXt-101 0.5 points. The text also writes 'LambdaResNet-10' instead of LambdaResNet-101. The claim is therefore misleading as written.
  - **Anchor (Section 4.1 (Image Recognition), Advanced training setup paragraph, `text`, `parsed/paper.md`):**
    > In particular, the top-1 accuracy of our CoTNeXt-50 and CoTNeXt-101 can achieve 82.1% and 83.2%, making the absolute improvement over the best competitor ResNeSt-50 or ResNeSt-101/LambdaResNet-10 by 1.0% and 0.9%, respectively.
  - **Anchor (Table 4, 50-layer block (ResNeSt-50 row), `table`, `parsed/paper.md`):**
    > | ResNeSt-50 \cite{zhang2020resnest} | 224 | 27.5M | 5.4 | 81.1 | - |
  - **Anchor (Table 4, 50-layer block (Swin-T row), `table`, `parsed/paper.md`):**
    > | Swin-T \cite{liu2021swin} | 224 | 28.3M | 4.5 | 81.3 | - |
  - **Anchor (Table 4, 101-layer block (ResNeSt-101 row), `table`, `parsed/paper.md`):**
    > | ResNeSt-101 \cite{zhang2020resnest} | 224 | 48.3M | 10.2 | 82.3 | - |
  - **Anchor (Table 4, 101-layer block (CaiT-S-24 row), `table`, `parsed/paper.md`):**
    > | CaiT-S-24 \cite{touvron2021going} | 224 | 46.9M | 9.4 | 82.7 | - |
  - **Anchor (Table 4, 101-layer block (Twins-PCPVT-B row), `table`, `parsed/paper.md`):**
    > | Twins-PCPVT-B \cite{chu2021twins} | 224 | 56.0M | 8.3 | 82.7 | - |


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
