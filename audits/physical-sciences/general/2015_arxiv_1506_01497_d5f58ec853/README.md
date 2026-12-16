# Audit Report: Faster R-CNN: Towards Real-Time Object Detection with Region Proposal Networks

## Executive Summary

- **Paper ID:** `arxiv_1506_01497_d5f58ec853`
- **Status:** `in_review`
- **Authors:** Shaoqing Ren, Kaiming He, Ross Girshick, Jian Sun
- **Year:** 2015
- **Venue:** IEEE Transactions on Pattern Analysis and Machine Intelligence
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/tpami.2016.2577031`
- **arXiv ID:** `1506.01497`
- **Paper Type:** `methodological`
- **Identification Strategy:** No causal identification strategy (not DiD/IV/RCT/RDD/OLS on observational units); algorithmic method evaluated by controlled benchmark experiments and ablation studies comparing proposal methods, backbones, feature sharing, anchors, loss weighting, and training data on PASCAL VOC 2007/2012 and MS COCO test sets, with mAP and wall-clock timing as outcomes.
- **Generated At:** 2026-12-16 05:40:47 UTC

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
| In Progress | 1 |
| Total Tickets | 4 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Introduction; Experiments on PASCAL VOC, timing paragraph; Table 5 (table_5)] (Tables: table_5): Faster R-CNN with VGG-16 runs at 5 fps including all steps on a GPU with only 300 proposals per image, because the shared RPN adds only about 10 ms; the VGG system totals 198 ms per image and the ZF system totals 59 ms (17 fps).
  > our detection system has a frame rate of 5fps (including all steps) on a GPU, while achieving state-of-the-art object detection accuracy on PASCAL VOC 2007, 2012, and MS COCO datasets with only 300 proposals per image
- **`C2`** [Experiments on PASCAL VOC; Table 2 (table_2)] (Tables: table_2): On PASCAL VOC 2007 with the ZF network, shared RPN+Fast R-CNN reaches 59.9% mAP using up to 300 test proposals, above Selective Search at 58.7% and EdgeBoxes at 58.6% (both 2000 proposals) under Fast R-CNN; unshared RPN+ZF reaches 58.7%.
  > RPN with Fast R-CNN achieves competitive results, with an mAP of 59.9% while using up to 300 proposals
- **`C3`** [Experiments on PASCAL VOC, Performance of VGG-16; Tables 3 and 6 (table_3, table_6)] (Tables: table_3, table_6): On PASCAL VOC 2007 with VGG-16 trained on VOC 2007 trainval, shared RPN reaches 69.9% mAP with 300 proposals, versus 68.5% for unshared RPN+VGG and a 66.9% Selective Search baseline (68.1% using the released repository, per Table 3 footnote); training on VOC07+12 raises shared RPN+VGG to 73.2%.
  > For the feature-shared variant, the result is 69.9%---better than the strong SS baseline, yet with nearly cost-free proposals.
- **`C4`** [Experiments on MS COCO; Table 11 (table_11)] (Tables: table_11): On MS COCO test-dev when trained on COCO train, Faster R-CNN reaches 42.1% mAP@0.5 and 21.5% mAP@[.5,.95], which is 2.8 and 2.2 points above the paper's own Fast R-CNN (Selective Search) implementation at 39.3% and 19.3%; training on COCO trainval reaches 42.7% and 21.9%.
  > Using the COCO training set to train, Faster R-CNN has 42.1% mAP@0.5 and 21.5% mAP@[.5, .95] on the COCO test-dev set.
- **`C5`** [From MS COCO to PASCAL VOC; Tables 3, 4 and 12 (table_3, table_4, table_12)] (Tables: table_12, table_3, table_4): COCO training transfers to PASCAL VOC: a COCO-only model (no VOC data) scores 76.1% mAP on VOC 2007 test and 73.0% on VOC 2012 test, above VOC-only training (73.2% on VOC 2007 for VOC07+12); fine-tuning the COCO model on VOC raises VOC 2007 to 78.8% (+5.6 points over 73.2%) and VOC 2012 to 75.9%.
  > Doing so leads to 78.8% mAP on the PASCAL VOC 2007 test set.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [MEDIUM] Shared-versus-unshared gain is attributed to proposal quality although extra training steps also change (`tkt_f76e3b749f05`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper compares a shared system scoring 59.9% with an unshared system scoring 58.7% on the smaller network, and 69.9% with 68.5% on VGG-16, and explains the gain as improved proposal quality from using detector-tuned features. But the unshared run stops after step 2 of the four-step training procedure, while the shared run continues through step 3, which retrains the proposal-specific layers, and step 4, which retrains the detector-specific layers again. So two things change together: features are shared and the detector gets an extra round of fine-tuning on new proposals. No test in the paper isolates proposal quality for shared versus unshared proposals with a fixed detector, unlike the plug-in tests used elsewhere. The scores themselves are reported correctly; the stated reason for the difference is not isolated.

**Evidence Anchors:**
- **Location:** Experiments on PASCAL VOC, ablation experiments on the region proposal network (`text`, file `parsed/paper.md`)
> To do this, we stop after the second step in the 4-step training process.
- **Location:** Experiments on PASCAL VOC, ablation experiments on the region proposal network (`text`, file `parsed/paper.md`)
> We observe that this is because in the third step when the detector-tuned features are used to fine-tune the RPN, the proposal quality is improved.
- **Location:** Faster R-CNN, sharing features, four-step alternating training (`text`, file `parsed/paper.md`)
> In the third step, we use the detector network to initialize RPN training, but we fix the shared convolutional layers and only fine-tune the layers unique to RPN.
- **Location:** Faster R-CNN, sharing features, four-step alternating training (`text`, file `parsed/paper.md`)
> Finally, keeping the shared convolutional layers fixed, we fine-tune the unique layers of Fast R-CNN.

**Math / Logic Trace:**

Observed gaps: smaller network 59.9 - 58.7 = 1.2 points; VGG-16 69.9 - 68.5 = 1.4 points. Treatment assignment: unshared = stop after step 2; shared = steps 3 and 4 as well. Step 3 changes proposal-specific layers and step 4 changes detector-specific layers, so the 1.2 and 1.4 point gaps are the joint effect of sharing, retrained proposal layers, and a retrained detector. Attributing the whole gap to improved proposal quality requires a comparison holding the detector fixed, which the paper does not report for shared versus unshared proposals. This weakens the mechanism claim, not the descriptive scores.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper compares a shared system scoring 59.9% with an unshared system scoring 58.7% on the smaller network, and 69.9% with 68.5% on VGG-16, and explains the gain as improved proposal quality from using detector-tuned features. But the unshared run stops after step 2 of the four-step training procedure, while the shared run continues through step 3, which retrains the proposal-specific layers, and step 4, which retrains the detector-specific layers again. So two things change together: features are shared and the detector gets an extra round of fine-tuning on new proposals. No test in the paper isolates proposal quality for shared versus unshared proposals with a fixed detector, unlike the plug-in tests used elsewhere. The scores themselves are reported correctly; the stated reason for the difference is not isolated.
  - **Anchor (Experiments on PASCAL VOC, ablation experiments on the region proposal network, `text`, `parsed/paper.md`):**
    > To do this, we stop after the second step in the 4-step training process.
  - **Anchor (Experiments on PASCAL VOC, ablation experiments on the region proposal network, `text`, `parsed/paper.md`):**
    > We observe that this is because in the third step when the detector-tuned features are used to fine-tune the RPN, the proposal quality is improved.
  - **Anchor (Faster R-CNN, sharing features, four-step alternating training, `text`, `parsed/paper.md`):**
    > In the third step, we use the detector network to initialize RPN training, but we fix the shared convolutional layers and only fine-tune the layers unique to RPN.
  - **Anchor (Faster R-CNN, sharing features, four-step alternating training, `text`, `parsed/paper.md`):**
    > Finally, keeping the shared convolutional layers fixed, we fine-tune the unique layers of Fast R-CNN.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Consensus flaw (mechanism attribution, not the descriptive scores). I verified the four-step description and the ablation text in full. The unshared run stops after step 2, when the two networks are separate. The shared run then adds step 3, which retrains the RPN-specific layers on detector-tuned features, and step 4, which retrains the Fast R-CNN-specific layers with the shared convolutions fixed, i.e. the final detector is retrained on the new step-3 proposals. The paper attributes the gain to improved proposal quality in step 3, but Table 2 contains plug-in tests holding an SS-trained detector fixed for unshared RPN variants and for RPN+VGG, yet no test holding a fixed detector while swapping shared versus unshared RPN proposals. The 1.2-point ZF gap (59.9-58.7) and 1.4-point VGG gap (69.9-68.5) are therefore the joint effect of sharing, retrained proposal layers, and a retrained detector, so attributing the whole gap to proposal quality alone is not identified. No footnote, appendix, or replication file in the workspace supplies the missing fixed-detector comparison.
  - **Anchor (Experiments on PASCAL VOC, ablation experiments on the region proposal network, `text`, `parsed/paper.md`):**
    > To do this, we stop after the second step in the 4-step training process.
  - **Anchor (Experiments on PASCAL VOC, ablation experiments on the region proposal network, `text`, `parsed/paper.md`):**
    > We observe that this is because in the third step when the detector-tuned features are used to fine-tune the RPN, the proposal quality is improved.
  - **Anchor (Faster R-CNN, sharing features, four-step alternating training, `text`, `parsed/paper.md`):**
    > In the third step, we use the detector network to initialize RPN training, but we fix the shared convolutional layers and only fine-tune the layers unique to RPN.
  - **Anchor (Faster R-CNN, sharing features, four-step alternating training, `text`, `parsed/paper.md`):**
    > Finally, keeping the shared convolutional layers fixed, we fine-tune the unique layers of Fast R-CNN.
  - **Anchor (VOC 2007 ZF results and ablation table (Table 2), `table`, `parsed/paper.md`):**
    > | RPN+ZF, shared | 2000 | RPN+ZF, shared | 300 | 59.9 |
  - **Anchor (VOC 2007 ZF results and ablation table (Table 2), `table`, `parsed/paper.md`):**
    > | RPN+ZF, unshared | 2000 | RPN+ZF, unshared | 300 | 58.7 |
  - **Verification Command (`analysis`):** `python3 -c "print(f'zf={59.9-58.7:.1f} vgg={69.9-68.5:.1f}')"` (exit `0` — prints zf=1.2 vgg=1.4; these are the joint shared-vs-unshared gaps whose attribution to proposal quality alone is not isolated)

### [LOW] Claim that duplicate removal does not harm accuracy rests on a test that also changes proposal count twenty-fold (`tkt_3482bc4ba013`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** For a detector trained with Selective Search proposals, the paper says that using 6,000 proposals without duplicate removal gives a comparable score of 55.2% and suggests duplicate removal does not harm accuracy. In the same table, that fixed detector scores 56.8% with 300 proposals with duplicate removal and 56.3% with 1,000 proposals, so the no-removal score is 1.6 and 1.1 points lower. The comparison also changes the proposal count from 300 to 6,000 at the same time as it turns duplicate removal off, and the table has no same-count comparison. The separate suggestion about fewer false alarms is not backed by any false-alarm count in the table.

**Evidence Anchors:**
- **Location:** Experiments on PASCAL VOC, ablation experiments on the region proposal network (`text`, file `parsed/paper.md`)
> On the other extreme, using the top-ranked 6000 RPN proposals (without NMS) has a comparable mAP (55.2%), suggesting NMS does not harm the detection mAP and may reduce false alarms.
- **Location:** VOC 2007 ZF results and ablation table (`table`, file `parsed/paper.md`)
> | SS | 2000 | RPN+ZF | 300 | 56.8 |
- **Location:** VOC 2007 ZF results and ablation table (`table`, file `parsed/paper.md`)
> | SS | 2000 | RPN+ZF | 1000 | 56.3 |
- **Location:** VOC 2007 ZF results and ablation table (`table`, file `parsed/paper.md`)
> | SS | 2000 | RPN+ZF (no NMS) | 6000 | 55.2 |

**Math / Logic Trace:**

Fixed Selective-Search-trained detector: 56.8% at 300 proposals with duplicate removal, 56.3% at 1,000 with removal, 55.2% at 6,000 without removal. Gaps to the no-removal score are 56.8 - 55.2 = 1.6 points and 56.3 - 55.2 = 1.1 points, the same size as the 1.2 point shared-versus-unshared gap the paper treats as meaningful. Proposal count changes by a factor of 20 (6,000 / 300) together with removal status, so the effect of removal alone is not identified, and 'comparable' understates the observed drop.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** For a detector trained with Selective Search proposals, the paper says that using 6,000 proposals without duplicate removal gives a comparable score of 55.2% and suggests duplicate removal does not harm accuracy. In the same table, that fixed detector scores 56.8% with 300 proposals with duplicate removal and 56.3% with 1,000 proposals, so the no-removal score is 1.6 and 1.1 points lower. The comparison also changes the proposal count from 300 to 6,000 at the same time as it turns duplicate removal off, and the table has no same-count comparison. The separate suggestion about fewer false alarms is not backed by any false-alarm count in the table.
  - **Anchor (Experiments on PASCAL VOC, ablation experiments on the region proposal network, `text`, `parsed/paper.md`):**
    > On the other extreme, using the top-ranked 6000 RPN proposals (without NMS) has a comparable mAP (55.2%), suggesting NMS does not harm the detection mAP and may reduce false alarms.
  - **Anchor (VOC 2007 ZF results and ablation table, `table`, `parsed/paper.md`):**
    > | SS | 2000 | RPN+ZF | 300 | 56.8 |
  - **Anchor (VOC 2007 ZF results and ablation table, `table`, `parsed/paper.md`):**
    > | SS | 2000 | RPN+ZF | 1000 | 56.3 |
  - **Anchor (VOC 2007 ZF results and ablation table, `table`, `parsed/paper.md`):**
    > | SS | 2000 | RPN+ZF (no NMS) | 6000 | 55.2 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Consensus flaw (minor, auxiliary claim). For the fixed SS-trained detector, Table 2 reports 56.8% with 300 test proposals with duplicate removal, 56.3% with 1000, and 55.2% with the top-ranked 6000 proposals without duplicate removal. Turning duplicate removal off therefore coincides with a twenty-fold proposal-count increase (6000/300) and with drops of 1.6 and 1.1 points, the same magnitude as gaps the paper treats as meaningful elsewhere. There is no same-count comparison, so the effect of duplicate removal alone is not identified despite the hedged wording 'comparable' and 'suggesting'. The accompanying suggestion about reducing false alarms is likewise not backed by any false-alarm count in the table, which reports only mAP. This weakens only the duplicate-removal interpretation, not the main shared-system score.
  - **Anchor (Experiments on PASCAL VOC, ablation experiments on the region proposal network, `text`, `parsed/paper.md`):**
    > On the other extreme, using the top-ranked 6000 RPN proposals (without NMS) has a comparable mAP (55.2%), suggesting NMS does not harm the detection mAP and may reduce false alarms.
  - **Anchor (VOC 2007 ZF results and ablation table (Table 2), `table`, `parsed/paper.md`):**
    > | SS | 2000 | RPN+ZF | 300 | 56.8 |
  - **Anchor (VOC 2007 ZF results and ablation table (Table 2), `table`, `parsed/paper.md`):**
    > | SS | 2000 | RPN+ZF | 1000 | 56.3 |
  - **Anchor (VOC 2007 ZF results and ablation table (Table 2), `table`, `parsed/paper.md`):**
    > | SS | 2000 | RPN+ZF (no NMS) | 6000 | 55.2 |
  - **Verification Command (`analysis`):** `python3 -c "print(f'gap300={56.8-55.2:.1f} gap1000={56.3-55.2:.1f} ratio={6000//300}')"` (exit `0` — prints gap300=1.6 gap1000=1.1 ratio=20; count and duplicate-removal status change together)

### [LOW] Equivalence, insensitivity, and small-gap claims are drawn from single stochastic runs with no variability reported (`tkt_d3b628726d48`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Training in this paper is stochastic: new layers start from random weights and each training batch randomly samples 256 anchors. Yet each ablation cell is reported once, with no repeated runs, spread, or seed information. On that basis the paper calls 69.8% and 69.9% 'as good as' each other and describes the result as insensitive to the loss weight, even though the gaps invoked are as small as 0.1 to 1.0 points and outside one tested range the loss-weight score falls by 2.7 points. The single-run scores are what they are, but equivalence and insensitivity are general claims that one run per setting cannot establish.

**Evidence Anchors:**
- **Location:** Experiments on PASCAL VOC, sensitivities to hyper-parameters (`text`, file `parsed/paper.md`)
> Using just 3 scales with 1 aspect ratio (69.8%) is as good as using 3 scales with 3 aspect ratios on this dataset
- **Location:** Experiments on PASCAL VOC, sensitivities to hyper-parameters (`text`, file `parsed/paper.md`)
> This demonstrates that the result is insensitive to $\lambda$ in a wide range.
- **Location:** Faster R-CNN, training region proposal networks (`text`, file `parsed/paper.md`)
> Instead, we randomly sample 256 anchors in an image to compute the loss function of a mini-batch
- **Location:** Faster R-CNN, training region proposal networks (`text`, file `parsed/paper.md`)
> We randomly initialize all new layers by drawing weights from a zero-mean Gaussian distribution with standard deviation 0.01.

**Math / Logic Trace:**

Anchor gap: 69.9 - 69.8 = 0.1 points, described as 'as good as'. Loss-weight scores at 1, 10, and 100 are 68.9, 69.9, and 69.1, a range of exactly 1.0 point, described as insensitive; at 0.1 the score is 67.2, which is 2.7 points below the default. Single-anchor scores are 65.8 and 66.7, drops of 4.1 and 3.2 points. With random initialization and random batch sampling and one reported run per cell, a 0.1 point gap cannot support an equivalence conclusion and a 1.0 point range cannot support a general insensitivity conclusion without run-to-run spread.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Training in this paper is stochastic: new layers start from random weights and each training batch randomly samples 256 anchors. Yet each ablation cell is reported once, with no repeated runs, spread, or seed information. On that basis the paper calls 69.8% and 69.9% 'as good as' each other and describes the result as insensitive to the loss weight, even though the gaps invoked are as small as 0.1 to 1.0 points and outside one tested range the loss-weight score falls by 2.7 points. The single-run scores are what they are, but equivalence and insensitivity are general claims that one run per setting cannot establish.
  - **Anchor (Experiments on PASCAL VOC, sensitivities to hyper-parameters, `text`, `parsed/paper.md`):**
    > Using just 3 scales with 1 aspect ratio (69.8%) is as good as using 3 scales with 3 aspect ratios on this dataset
  - **Anchor (Experiments on PASCAL VOC, sensitivities to hyper-parameters, `text`, `parsed/paper.md`):**
    > This demonstrates that the result is insensitive to $\lambda$ in a wide range.
  - **Anchor (Faster R-CNN, training region proposal networks, `text`, `parsed/paper.md`):**
    > Instead, we randomly sample 256 anchors in an image to compute the loss function of a mini-batch
  - **Anchor (Faster R-CNN, training region proposal networks, `text`, `parsed/paper.md`):**
    > We randomly initialize all new layers by drawing weights from a zero-mean Gaussian distribution with standard deviation 0.01.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Consensus flaw (minor). Training is stochastic by the paper's own description (random Gaussian initialization of new layers and random sampling of 256 anchors per mini-batch), yet Tables 8 and 9 report a single value per ablation cell and the full text reports no seed, repeated runs, or spread anywhere. The arithmetic is correct: the anchor gap is 0.1 points (69.9 vs 69.8, described as 'as good as'), the loss-weight range over lambda 1 to 100 is 1.0 point (68.9, 69.9, 69.1, described as insensitive), and the score at lambda 0.1 is 2.7 points below the default. The qualifiers 'on this dataset' and the bounded 1-to-100 range limit the scope of the claims but supply no run-to-run variability, which is what an equivalence or insensitivity conclusion requires. The single-run descriptive scores stand; the general equivalence/insensitivity conclusions are overstated. No footnote, appendix, or replication file remedies this.
  - **Anchor (Experiments on PASCAL VOC, sensitivities to hyper-parameters, `text`, `parsed/paper.md`):**
    > Using just 3 scales with 1 aspect ratio (69.8%) is as good as using 3 scales with 3 aspect ratios on this dataset, suggesting that scales and aspect ratios are not disentangled dimensions for the detection accuracy.
  - **Anchor (Experiments on PASCAL VOC, sensitivities to hyper-parameters, `text`, `parsed/paper.md`):**
    > This demonstrates that the result is insensitive to $\lambda$ in a wide range.
  - **Anchor (Experiments on PASCAL VOC, sensitivities to hyper-parameters, `text`, `parsed/paper.md`):**
    > when $\lambda$ is within a scale of about two orders of magnitude (1 to 100)
  - **Anchor (Faster R-CNN, training region proposal networks, `text`, `parsed/paper.md`):**
    > Instead, we randomly sample 256 anchors in an image to compute the loss function of a mini-batch
  - **Anchor (Faster R-CNN, training region proposal networks, `text`, `parsed/paper.md`):**
    > We randomly initialize all new layers by drawing weights from a zero-mean Gaussian distribution with standard deviation 0.01.
  - **Verification Command (`analysis`):** `python3 -c "l={0.1:67.2,1:68.9,10:69.9,100:69.1}; print(f'anchor_gap={69.9-69.8:.1f} lambda_range_1_100={max(l[1],l[10],l[100])-min(l[1],l[10],l[100]):.1f} lambda0.1_gap={l[10]-l[0.1]:.1f}')"` (exit `0` — prints anchor_gap=0.1 lambda_range_1_100=1.0 lambda0.1_gap=2.7; single-run gaps invoked for equivalence/insensitivity language with no reported variability)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (1)

### [HIGH] VGG comparison uses the older weaker Selective Search score as the headline baseline (`tkt_6cdef031df3b`)

- **Verdict:** `CHALLENGED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The VOC 2007 VGG-16 table compares the proposed system with a Selective Search score of 66.9% mean average precision, and the text describes the new scores as above that baseline. A footnote to the same table says that using the authors' released code, the Selective Search result is higher, at 68.1%. Against 68.1%, the shared system's lead is 1.8 points rather than 3.0 points, and the unshared system's lead is only 0.4 points rather than 1.6 points. The footnote discloses the newer number, but the main table and text still present the weaker 66.9% score as the comparator, so the size of the improvement is overstated.

**Evidence Anchors:**
- **Location:** Experiments on PASCAL VOC, Performance of VGG-16, VOC 2007 VGG-16 results table footnote (`footnote`, file `parsed/paper.md`)
> $^\dag$: this number was reported in \cite{Girshick2015a}; using the repository provided by this paper, this result is higher (68.1).
- **Location:** Experiments on PASCAL VOC, Performance of VGG-16 (`text`, file `parsed/paper.md`)
> Using RPN+VGG, the result is 68.5% for unshared features, slightly higher than the SS baseline.
- **Location:** Experiments on PASCAL VOC, Performance of VGG-16 (`text`, file `parsed/paper.md`)
> For the feature-shared variant, the result is 69.9%---better than the strong SS baseline, yet with nearly cost-free proposals.
- **Location:** VOC 2007 VGG-16 results table (`table`, file `parsed/paper.md`)
> | SS | 2000 | 07 | 66.9$^\dag$ |

**Math / Logic Trace:**

1) Table baseline as printed: 66.9. 2) Footnote baseline with the released code: 68.1. Difference = 68.1 - 66.9 = 1.2 points. 3) Shared system: 69.9 - 66.9 = 3.0 as printed, but 69.9 - 68.1 = 1.8 against the released-code baseline. 4) Unshared system: 68.5 - 66.9 = 1.6 as printed, but 68.5 - 68.1 = 0.4 against the released-code baseline. The direction of the shared-system result does not change, but its reported margin is inflated by 1.2 points and the unshared margin is inflated fourfold in relative terms.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The VOC 2007 VGG-16 table compares the proposed system with a Selective Search score of 66.9% mean average precision, and the text describes the new scores as above that baseline. A footnote to the same table says that using the authors' released code, the Selective Search result is higher, at 68.1%. Against 68.1%, the shared system's lead is 1.8 points rather than 3.0 points, and the unshared system's lead is only 0.4 points rather than 1.6 points. The footnote discloses the newer number, but the main table and text still present the weaker 66.9% score as the comparator, so the size of the improvement is overstated.
  - **Anchor (Experiments on PASCAL VOC, Performance of VGG-16, VOC 2007 VGG-16 results table footnote, `footnote`, `parsed/paper.md`):**
    > $^\dag$: this number was reported in \cite{Girshick2015a}; using the repository provided by this paper, this result is higher (68.1).
  - **Anchor (Experiments on PASCAL VOC, Performance of VGG-16, `text`, `parsed/paper.md`):**
    > Using RPN+VGG, the result is 68.5% for unshared features, slightly higher than the SS baseline.
  - **Anchor (Experiments on PASCAL VOC, Performance of VGG-16, `text`, `parsed/paper.md`):**
    > For the feature-shared variant, the result is 69.9%---better than the strong SS baseline, yet with nearly cost-free proposals.
  - **Anchor (VOC 2007 VGG-16 results table, `table`, `parsed/paper.md`):**
    > | SS | 2000 | 07 | 66.9$^\dag$ |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** Challenged as overstated and already addressed in the table itself. The arithmetic in the ticket is correct (69.9-68.1=1.8 and 68.5-68.1=0.4, versus 3.0 and 1.6 against the printed 66.9), but the 66.9 cell carries a dagger whose caption footnote in the same table explicitly gives the released-repository Selective Search value of 68.1, so the corrected comparator is disclosed where the table is read. The text makes only qualitative claims that remain true against 68.1: 68.5 is indeed slightly higher (+0.4) and 69.9 is indeed better than the baseline (+1.8), and the text states no numeric +3.0 margin. Presenting the published Girshick value with an explicit daggered correction is at most an ordering/emphasis choice, not a major undisclosed headline flaw; the direction of the shared-system result and even of the unshared result is unchanged.
  - **Anchor (Experiments on PASCAL VOC, Performance of VGG-16, VOC 2007 VGG-16 results table footnote, `footnote`, `parsed/paper.md`):**
    > $^\dag$: this number was reported in \cite{Girshick2015a}; using the repository provided by this paper, this result is higher (68.1).
  - **Anchor (VOC 2007 VGG-16 results table (Table 3), `table`, `parsed/paper.md`):**
    > | SS | 2000 | 07 | 66.9$^\dag$ |
  - **Anchor (Experiments on PASCAL VOC, Performance of VGG-16, `text`, `parsed/paper.md`):**
    > Using RPN+VGG, the result is 68.5% for unshared features, slightly higher than the SS baseline.
  - **Anchor (Experiments on PASCAL VOC, Performance of VGG-16, `text`, `parsed/paper.md`):**
    > For the feature-shared variant, the result is 69.9%---better than the strong SS baseline, yet with nearly cost-free proposals.
  - **Verification Command (`analysis`):** `python3 -c "print(f'shared_vs_68.1={69.9-68.1:.1f} unshared_vs_68.1={68.5-68.1:.1f}')"` (exit `0` — prints shared_vs_68.1=1.8 unshared_vs_68.1=0.4; both systems remain above the corrected 68.1 baseline)


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
