# Audit Report: Aggregated Residual Transformations for Deep Neural Networks

## Executive Summary

- **Paper ID:** `arxiv_1611_05431_4093f25d17`
- **Status:** `in_review`
- **Authors:** Saining Xie, Ross Girshick, Piotr Dollár, Zhuowen Tu, Kaiming He
- **Year:** 2016
- **Venue:** IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings - IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/cvpr.2017.634`
- **arXiv ID:** `1611.05431`
- **Paper Type:** `methodological`
- **Identification Strategy:** Controlled architectural ablation and benchmark comparison at matched complexity (FLOPs/parameters): vary cardinality vs bottleneck width, depth, and width on ImageNet-1K, ImageNet-5K, CIFAR-10/100 and COCO. No causal identification strategy in the DiD/IV/RCT/RDD sense; the intervention is the ResNeXt block design replacing ResNet blocks.
- **Generated At:** 2026-12-16 05:41:27 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 1 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 2 |
| Total Tickets | 3 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Experiments on ImageNet-1K, Cardinality vs Width; Table 3 (tab:preserve-comp)] (Tables: table_1, table_2, table_3): At preserved complexity on ImageNet-1K, increasing cardinality from 1 to 32 while narrowing the bottleneck reduces single-crop top-1 error: ResNeXt-50 (32x4d) 22.2% vs ResNet-50 (1x64d) 23.9%, and ResNeXt-101 (32x4d) 21.2% vs ResNet-101 22.0%.
  > Comparing with ResNet-50 (Table \ref{tab:preserve-comp} top and Fig. \ref{fig:curves-comp} left), the 32\m4d ResNeXt-50 has a validation error of 22.2%, which is 1.7% lower than the ResNet baseline's 23.9%.
- **`C2`** [Experiments on ImageNet-1K, Increasing Cardinality vs Deeper/Wider; Table 4 (tab:2x-complexity)] (Tables: table_4): When complexity is doubled (~15 billion FLOPs, 2x ResNet-101), increasing cardinality is more effective than going deeper or wider: ResNet-200 top-1 21.7% and wider ResNet-101 (1x100d) 21.3% vs ResNeXt-101 2x64d 20.7% and 64x4d 20.4%, vs ResNet-101 baseline 22.0%.
  > The 64\m4d ResNeXt-101 (\ie, doubling $C$ on 32\m4d ResNeXt-101 and keeping the width) reduces the top-1 error to 20.4%.
- **`C3`** [Experiments on ImageNet-1K, Comparisons with state-of-the-art results; Table 5 (tab:more)] (Tables: table_5): ResNeXt-101 (64x4d) achieves state-of-the-art single-crop ImageNet-1K validation results, 19.1% top-1 and 4.4% top-5 error at 320x320 crop, compared favorably with ResNet-200, Inception-v3/v4 and Inception-ResNet-v2 listed in Table 5.
  > Our results compare favorably with ResNet, Inception-v3/v4, and Inception-ResNet-v2, achieving a single-crop top-5 error rate of 4.4%.
- **`C4`** [Experiments on ImageNet-5K; Table 6 (tab:imagenet5k)] (Tables: table_6): On the larger ImageNet-5K set (6.8 million images, 5000 categories) evaluated on the original ImageNet-1K validation set, ResNeXt reduces 5K-way top-1 error by 3.2 points at 50 layers and by 2.3 points at 101 layers versus complexity-matched ResNet, with similar gaps in 1K-way error.
  > ResNeXt-50 reduces the 5K-way top-1 error by 3.2% comparing with ResNet-50, and ResNetXt-101 reduces the 5K-way top-1 error by 2.3% comparing with ResNet-101.
- **`C5`** [Experiments on CIFAR; Experiments on COCO object detection; Tables 7 and 8] (Tables: table_7, table_8): ResNeXt generalizes beyond ImageNet-1K classification: on CIFAR-10/100 a similar-size ResNeXt-29 beats Wide ResNet, and on COCO detection (minival, Faster R-CNN) complexity-matched ResNeXt improves over ResNet, especially at 50 layers.
  > On the 50-layer baseline, ResNeXt improves AP@0.5 by 2.1% and AP by 1.0%, without increasing complexity.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [HIGH] Wide ResNet comparator is not the best published result, overstating the CIFAR margins (`tkt_422b8943308b`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `meta_reviewer` / `muse-ember-1.1-max`

**Summary:** Table 7 compares the similar-size ResNeXt-29 (8x64d, 34.4M parameters, errors 3.65% on CIFAR-10 and 17.77% on CIFAR-100) with Wide ResNet at 4.17% / 20.50%, calling that Wide ResNet result 'the best published record'. Those two numbers are the 36.5M Wide ResNet model's older results under ZCA-whitening preprocessing. The same model's published results under the moderate-augmentation, mean/std protocol used for direct comparison with He et al. (the protocol family this paper follows, with cropping/flipping and no other augmentation) are lower: 4.00% / 19.25% without dropout, and 3.89% / 18.85% with dropout, published in November 2016, before this April 2017 version of the paper. The true gaps for the similar-size model are therefore 0.35 points (CIFAR-10) and 1.48 points (CIFAR-100) against the same-protocol no-dropout Wide ResNet, not the 0.52 and 2.73 points implied by Table 7; against the best published Wide ResNet they are only 0.24 and 1.08 points. The CIFAR-100 margin is thus overstated by 1.25 points (nearly halved when corrected). ResNeXt still has lower error than even the best published Wide ResNet numbers, so the direction of the comparison survives, but the 'best published record' characterization and the size of the advantage in Table 7 are materially overstated.

**Evidence Anchors:**
- **Location:** Experiments on CIFAR (`text`, file `parsed/paper.md`)
> Table \ref{tab:cifar10} shows the results and model sizes, comparing with the Wide ResNet \cite{Zagoruyko2016a} which is the best published record.
- **Location:** Table 7 (`table`, file `parsed/paper.md`)
> | Wide ResNet \cite{Zagoruyko2016a} | 36.5M | 4.17 | 20.50 |
- **Location:** Table 7 (`table`, file `parsed/paper.md`)
> | ResNeXt-29, 8\m64d | 34.4M | 3.65 | 17.77 |
- **Location:** Implementation Details: CIFAR (`appendix`, file `parsed/paper.md`)
> No other data augmentation is used.
- **Location:** Experiments on CIFAR (`text`, file `parsed/paper.md`)
> To the best of our knowledge, these are the state-of-the-art results (with similar data augmentation) in the literature including unpublished technical reports.

**Math / Logic Trace:**

1) Claimed gaps from Table 7: 4.17-3.65=0.52 (CIFAR-10) and 20.50-17.77=2.73 (CIFAR-100). 2) Comparator provenance: 4.17/20.50 for the 36.5M WRN-28-10 are the ZCA-preprocessing results in Zagoruyko & Komodakis, arXiv:1605.07146v2 (Nov 2016), Table 4. In the same v2, Table 5 reports WRN-28-10 under moderate augmentation with mean/std normalization (stated there as the setup for direct comparison with He et al. and related ResNet works): 4.00/19.25 without dropout; Table 6 reports 3.89/18.85 with dropout. This paper's CIFAR protocol (appendix: random crop from zero-padded images or flipping, 'No other data augmentation is used', following He2016/Gross2016) matches the Table 5 protocol family, not ZCA whitening. 3) Corrected same-protocol gaps: 4.00-3.65=0.35 and 19.25-17.77=1.48; overstatement = 0.17 points (CIFAR-10) and 1.25 points (CIFAR-100). Versus the best published WRN-28-10 (dropout): 3.89-3.65=0.24 and 18.85-17.77=1.08. 4) Timing: arXiv:1605.07146v2 is Nov 2016; this paper's v2 is 11 Apr 2017 (it already cites Mask R-CNN, he2017mask), so the better published numbers were available and the 'best published record' label was incorrect in this version. 5) Bound: 3.65<3.89 and 17.77<18.85, so ResNeXt remains better; the flaw inflates the margin and mislabels the comparator, weakening the quantified evidence for C5 without reversing it.

**Deliberation Transcript (R1–R4):**
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED_BY_META`
  - **Rationale:** Table 7 compares the similar-size ResNeXt-29 (8x64d, 34.4M parameters, errors 3.65% on CIFAR-10 and 17.77% on CIFAR-100) with Wide ResNet at 4.17% / 20.50%, calling that Wide ResNet result 'the best published record'. Those two numbers are the 36.5M Wide ResNet model's older results under ZCA-whitening preprocessing. The same model's published results under the moderate-augmentation, mean/std protocol used for direct comparison with He et al. (the protocol family this paper follows, with cropping/flipping and no other augmentation) are lower: 4.00% / 19.25% without dropout, and 3.89% / 18.85% with dropout, published in November 2016, before this April 2017 version of the paper. The true gaps for the similar-size model are therefore 0.35 points (CIFAR-10) and 1.48 points (CIFAR-100) against the same-protocol no-dropout Wide ResNet, not the 0.52 and 2.73 points implied by Table 7; against the best published Wide ResNet they are only 0.24 and 1.08 points. The CIFAR-100 margin is thus overstated by 1.25 points (nearly halved when corrected). ResNeXt still has lower error than even the best published Wide ResNet numbers, so the direction of the comparison survives, but the 'best published record' characterization and the size of the advantage in Table 7 are materially overstated.
  - **Anchor (Experiments on CIFAR, `text`, `parsed/paper.md`):**
    > Table \ref{tab:cifar10} shows the results and model sizes, comparing with the Wide ResNet \cite{Zagoruyko2016a} which is the best published record.
  - **Anchor (Table 7, `table`, `parsed/paper.md`):**
    > | Wide ResNet \cite{Zagoruyko2016a} | 36.5M | 4.17 | 20.50 |
  - **Anchor (Table 7, `table`, `parsed/paper.md`):**
    > | ResNeXt-29, 8\m64d | 34.4M | 3.65 | 17.77 |
  - **Anchor (Implementation Details: CIFAR, `appendix`, `parsed/paper.md`):**
    > No other data augmentation is used.
  - **Anchor (Experiments on CIFAR, `text`, `parsed/paper.md`):**
    > To the best of our knowledge, these are the state-of-the-art results (with similar data augmentation) in the literature including unpublished technical reports.
- **R3 — `reviewer` (muse-ember-1.1-max):** `PROPOSED_BY_META` → `CONSENSUS_FLAW`
  - **Rationale:** I agree with the meta-ticket and independently verified the Wide ResNet provenance. Table 7 calls the Wide ResNet 36.5M result (4.17% on CIFAR-10, 20.50% on CIFAR-100) 'the best published record' and the similar-size ResNeXt-29 (8x64d, 34.4M, 3.65% / 17.77%) is presented as better than it. Those tabulated numbers are exactly the ZCA-preprocessing results for WRN-28-10 in Zagoruyko & Komodakis, arXiv:1605.07146v2 (28 Nov 2016), Table 4. In the same v2, Table 5 reports the same 36.5M model under moderate augmentation with mean/std normalization (stated there as the setup for direct comparison with He et al.) at 4.00% / 19.25% without dropout, and Table 6 reports 3.89% / 18.85% with dropout. This paper's CIFAR protocol follows He2016 with translation/flipping and, in the appendix, 'No other data augmentation is used', i.e. the moderate-augmentation family, not ZCA whitening. Recomputed gaps for the similar-size model are therefore 0.35 points (CIFAR-10) and 1.48 points (CIFAR-100) against the same-protocol no-dropout Wide ResNet, or only 0.24 and 1.08 points against the best published Wide ResNet, instead of the 0.52 and 2.73 points implied by Table 7; the CIFAR-100 margin is overstated by 1.25 points. The WRN v2 numbers (Nov 2016) predate this version, which already cites Mask R-CNN 2017. ResNeXt still has lower error than even the best published Wide ResNet (3.65 < 3.89 and 17.77 < 18.85), so the direction of claim C5 survives, but the 'best published record' label and the size of the advantage in Table 7 are materially overstated, as the meta-ticket states.
  - **Anchor (Experiments on CIFAR, `text`, `parsed/paper.md`):**
    > Table \ref{tab:cifar10} shows the results and model sizes, comparing with the Wide ResNet \cite{Zagoruyko2016a} which is the best published record.
  - **Anchor (Table 7, `table`, `parsed/paper.md`):**
    > | Wide ResNet \cite{Zagoruyko2016a} | 36.5M | 4.17 | 20.50 |
  - **Anchor (Table 7, `table`, `parsed/paper.md`):**
    > | ResNeXt-29, 8\m64d | 34.4M | 3.65 | 17.77 |
  - **Anchor (Experiments on CIFAR, `text`, `parsed/paper.md`):**
    > We adopt the same translation and flipping data augmentation as \cite{He2016}.
  - **Anchor (Implementation Details: CIFAR, `appendix`, `parsed/paper.md`):**
    > No other data augmentation is used.
  - **Anchor (Experiments on CIFAR, `text`, `parsed/paper.md`):**
    > To the best of our knowledge, these are the state-of-the-art results (with similar data augmentation) in the literature including unpublished technical reports.
  - **Anchor (Experiments on COCO object detection, `text`, `parsed/paper.md`):**
    > It is also worth noting that recently ResNeXt has been adopted in Mask R-CNN \cite{he2017mask} that achieves state-of-the-art results on COCO instance segmentation and object detection tasks.
  - **Verification Command (`analysis`):** `python3 -c 'from decimal import Decimal; a=Decimal("4.17"); b=Decimal("20.50"); c=Decimal("3.65"); d=Decimal("17.77"); e=Decimal("4.00"); f=Decimal("19.25"); g=Decimal("3.89"); h=Decimal("18.85"); print("claimed", a-c, b-d); print("same-protocol", e-c, f-d); print("overstatement", (a-c)-(e-c), (b-d)-(f-d)); print("best-published", g-c, h-d); print("still-better", c<g and d<h)'` (exit `0` — claimed 0.52 2.73; same-protocol 0.35 1.48; overstatement 0.17 1.25; best-published 0.24 1.08; still-better True)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (2)

### [HIGH] Table 5 favourable comparison mixes a 320x320 ResNeXt test crop with 299x299 Inception crops (`tkt_ca3f095405ab`)

- **Verdict:** `PROPOSED_BY_META`
- **Violation Type:** `identification_flaw`
- **Opened By:** `meta_reviewer` / `muse-ember-1.1-max`

**Summary:** The text says the results compare favourably with Inception-v3/v4 and Inception-ResNet-v2, achieving 4.4% top-5 error, but that 4.4% (and 19.1% top-1) is at a 320x320 test crop while the Inception rows are at 299x299, placed in the same '320x320 / 299x299' column with no parameter or FLOPs column. The caption does disclose the different test sizes, so this is not a hidden-data claim; the flaw is that the headline comparison confounds architecture with a larger test picture and more test-time work. At its own 224x224 crop ResNeXt-101 (64x4d) is 20.4%/5.3%, worse than Inception-ResNet-v2 at 299x299 (19.9%/4.9%), so the favourable verdict over the Inception models rests on the larger, unmatched crop. The comparison with ResNet-200 at the same 320x320 crop (20.1%/4.8%) is matched and remains favourable; the flaw is specifically the unmatched Inception comparison presented as a state-of-the-art win.

**Evidence Anchors:**
- **Location:** Experiments on ImageNet-1K - Comparisons with state-of-the-art results (`text`, file `parsed/paper.md`)
> Our results compare favorably with ResNet, Inception-v3/v4, and Inception-ResNet-v2, achieving a single-crop top-5 error rate of 4.4%.
- **Location:** Table 5 caption (`table`, file `parsed/paper.md`)
> The test size of ResNet/ResNeXt is 224$\times$224 and 320$\times$320 as in \cite{He2016a} and of the Inception models is 299$\times$299.
- **Location:** Table 5, ResNeXt-101 (64x4d) row (`table`, file `parsed/paper.md`)
> | ResNeXt-101 (64 \m 4d) | {20.4} | {5.3} | 19.1 | 4.4 |
- **Location:** Table 5, Inception-ResNet-v2 row (`table`, file `parsed/paper.md`)
> | Inception-ResNet-v2 \cite{Szegedy2016} | - | - | 19.9 | 4.9 |
- **Location:** Table 5, ResNet-200 row (matched 320x320 comparison) (`table`, file `parsed/paper.md`)
> | ResNet-200 \cite{He2016a} | 21.7 | 5.8 | 20.1 | 4.8 |

**Math / Logic Trace:**

320*320=102400 test pixels vs 299*299=89401, ratio 1.1454 (14.5% more pixels) for ResNeXt vs the Inception rows. The large-crop top-1 gap to the best Inception row is only 19.9-19.1=0.8 points despite the larger crop, and ResNeXt's own gain from enlarging its crop 224->320 is 20.4-19.1=1.3 points, showing crop size alone moves the score by an amount comparable to the claimed margin. At 224x224 ResNeXt (20.4) trails Inception-ResNet-v2 at 299 (19.9) by 0.5 points. Hence architecture and test-crop size are confounded for the Inception comparison; no matched-crop Inception row is provided. By contrast ResNet-200 at 320 gives a matched 20.1-19.1=1.0 point gap, so only part of the state-of-the-art claim is like-for-like.

**Deliberation Transcript (R1–R4):**
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED_BY_META`
  - **Rationale:** The text says the results compare favourably with Inception-v3/v4 and Inception-ResNet-v2, achieving 4.4% top-5 error, but that 4.4% (and 19.1% top-1) is at a 320x320 test crop while the Inception rows are at 299x299, placed in the same '320x320 / 299x299' column with no parameter or FLOPs column. The caption does disclose the different test sizes, so this is not a hidden-data claim; the flaw is that the headline comparison confounds architecture with a larger test picture and more test-time work. At its own 224x224 crop ResNeXt-101 (64x4d) is 20.4%/5.3%, worse than Inception-ResNet-v2 at 299x299 (19.9%/4.9%), so the favourable verdict over the Inception models rests on the larger, unmatched crop. The comparison with ResNet-200 at the same 320x320 crop (20.1%/4.8%) is matched and remains favourable; the flaw is specifically the unmatched Inception comparison presented as a state-of-the-art win.
  - **Anchor (Experiments on ImageNet-1K - Comparisons with state-of-the-art results, `text`, `parsed/paper.md`):**
    > Our results compare favorably with ResNet, Inception-v3/v4, and Inception-ResNet-v2, achieving a single-crop top-5 error rate of 4.4%.
  - **Anchor (Table 5 caption, `table`, `parsed/paper.md`):**
    > The test size of ResNet/ResNeXt is 224$\times$224 and 320$\times$320 as in \cite{He2016a} and of the Inception models is 299$\times$299.
  - **Anchor (Table 5, ResNeXt-101 (64x4d) row, `table`, `parsed/paper.md`):**
    > | ResNeXt-101 (64 \m 4d) | {20.4} | {5.3} | 19.1 | 4.4 |
  - **Anchor (Table 5, Inception-ResNet-v2 row, `table`, `parsed/paper.md`):**
    > | Inception-ResNet-v2 \cite{Szegedy2016} | - | - | 19.9 | 4.9 |
  - **Anchor (Table 5, ResNet-200 row (matched 320x320 comparison), `table`, `parsed/paper.md`):**
    > | ResNet-200 \cite{He2016a} | 21.7 | 5.8 | 20.1 | 4.8 |

### [HIGH] ImageNet-5K results are measured only on pictures from the original 1000 classes, never the added 4000 classes (`tkt_b08eeef8b8a4`)

- **Verdict:** `PROPOSED_BY_META`
- **Violation Type:** `other`
- **Opened By:** `meta_reviewer` / `muse-ember-1.1-max`

**Summary:** Models are trained on a 5000-class set (the original 1000 classes plus 4000 more), but Table 6, captioned as error on ImageNet-5K, reports errors only on the original ImageNet-1K validation set. The authors disclose that there is no official split and that they chose this validation set, and the internal ResNet-vs-ResNeXt gaps on those 1000 classes are arithmetically correct (3.2 points at 50 layers, 2.3 points at 101 layers in 5K-way top-1). The flaw is one of scope: no test picture from any of the added 4000 classes is ever scored, so accuracy or the size of the ResNeXt advantage on 80% of the 5000 classes is unmeasured, even though the broader text presents this as evaluating on the larger ImageNet-5K set and demonstrating stronger representational power there. The 5K-way scoring does penalise predictions into the other 4000 classes for these 1000-class pictures, but it cannot measure recognition of pictures that actually belong to those 4000 classes.

**Evidence Anchors:**
- **Location:** Experiments on ImageNet-5K (`text`, file `parsed/paper.md`)
> The 5000 categories consist of the original ImageNet-1K categories and additional 4000 categories that have the largest number of images in the full ImageNet set.
- **Location:** Experiments on ImageNet-5K (`text`, file `parsed/paper.md`)
> There is no official train/val split available, so we opt to evaluate on the original ImageNet-1K validation set.
- **Location:** Experiments on ImageNet-5K (`text`, file `parsed/paper.md`)
> On this 1K-class val set, the models can be evaluated as a 5K-way classification task (all labels predicted to be the other 4K classes are automatically erroneous) or as a 1K-way classification task (softmax is applied only on the 1K classes) at test time.
- **Location:** Table 6 caption (`table`, file `parsed/paper.md`)
> ### table_6: Error (%) on ImageNet-5K. The models are trained on ImageNet-5K and tested on the ImageNet-1K val set, treated as a 5K-way classification task or a 1K-way classification task at test time.
- **Location:** Table 6, ResNeXt-50 row (`table`, file `parsed/paper.md`)
> | ResNeXt-50 | 32 \m 4d | 42.3 | 16.8 | 24.4 | 6.6 |

**Math / Logic Trace:**

Test pictures come only from the original 1000 classes out of 5000 training classes: 1000/5000=20.0% of classes have any test images and 4000/5000=80.0% have none, by the authors' own description of the set and of the chosen validation set. The stated 5K-way gaps are correct arithmetic on that subset (45.5-42.3=3.2 points; 42.4-40.1=2.3 points), so this is not an arithmetic error. Logically, an error rate measured exclusively on 1000-class pictures estimates performance on those 1000 classes (with extra-class false predictions penalised); it provides no estimate of top-1/top-5 error, or of the ResNeXt-ResNet gap, for pictures from the other 4000 classes. Generalising the Table 6 result to 'ImageNet-5K' performance therefore exceeds the measured population.

**Deliberation Transcript (R1–R4):**
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED_BY_META`
  - **Rationale:** Models are trained on a 5000-class set (the original 1000 classes plus 4000 more), but Table 6, captioned as error on ImageNet-5K, reports errors only on the original ImageNet-1K validation set. The authors disclose that there is no official split and that they chose this validation set, and the internal ResNet-vs-ResNeXt gaps on those 1000 classes are arithmetically correct (3.2 points at 50 layers, 2.3 points at 101 layers in 5K-way top-1). The flaw is one of scope: no test picture from any of the added 4000 classes is ever scored, so accuracy or the size of the ResNeXt advantage on 80% of the 5000 classes is unmeasured, even though the broader text presents this as evaluating on the larger ImageNet-5K set and demonstrating stronger representational power there. The 5K-way scoring does penalise predictions into the other 4000 classes for these 1000-class pictures, but it cannot measure recognition of pictures that actually belong to those 4000 classes.
  - **Anchor (Experiments on ImageNet-5K, `text`, `parsed/paper.md`):**
    > The 5000 categories consist of the original ImageNet-1K categories and additional 4000 categories that have the largest number of images in the full ImageNet set.
  - **Anchor (Experiments on ImageNet-5K, `text`, `parsed/paper.md`):**
    > There is no official train/val split available, so we opt to evaluate on the original ImageNet-1K validation set.
  - **Anchor (Experiments on ImageNet-5K, `text`, `parsed/paper.md`):**
    > On this 1K-class val set, the models can be evaluated as a 5K-way classification task (all labels predicted to be the other 4K classes are automatically erroneous) or as a 1K-way classification task (softmax is applied only on the 1K classes) at test time.
  - **Anchor (Table 6 caption, `table`, `parsed/paper.md`):**
    > ### table_6: Error (%) on ImageNet-5K. The models are trained on ImageNet-5K and tested on the ImageNet-1K val set, treated as a 5K-way classification task or a 1K-way classification task at test time.
  - **Anchor (Table 6, ResNeXt-50 row, `table`, `parsed/paper.md`):**
    > | ResNeXt-50 | 32 \m 4d | 42.3 | 16.8 | 24.4 | 6.6 |


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
