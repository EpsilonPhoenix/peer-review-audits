# Audit Report: R-FCN: Object Detection via Region-based Fully Convolutional Networks

## Executive Summary

- **Paper ID:** `10_48550_arxiv_1605_06409_69e6125fdb`
- **Status:** `in_review`
- **Authors:** Jifeng Dai, Yi Li, Kaiming He, Jian Zhong Sun
- **Year:** 2016
- **Venue:** neural information processing systems
- **Discipline:** Physical Sciences
- **DOI:** `10.48550/arxiv.1605.06409`
- **arXiv ID:** `1605.06409`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** Controlled benchmark experiments and ablations comparing detector architectures on PASCAL VOC and MS COCO (no observational causal identification strategy)
- **Generated At:** 2026-12-17 22:56:22 UTC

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
| In Progress | 1 |
| Total Tickets | 2 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Experiments on PASCAL VOC / Comparisons with Other Fully Convolutional Strategies, paper Table 2 (parsed table_3) and Table 3 (parsed table_4)] (Tables: table_3, table_4): Position-sensitive score maps are necessary for a fully convolutional detector to match Faster R-CNN: R-FCN (7x7) reaches 76.6% mAP on VOC 2007 test, on par with standard Faster R-CNN ResNet-101 at 76.4%, whereas naive Faster R-CNN after conv5 reaches only 68.9% (61.7% at 1x1), class-specific RPN 67.6%, and R-FCN without position-sensitivity (k=1) fails to converge.
  > Its mAP (76.6%) is
on par with the standard Faster R-CNN’s (76.4%, Table 3).
- **`C2`** [Comparisons with Faster R-CNN Using ResNet-101, paper Table 3 (parsed table_4) and Table 4 (parsed table_5)] (Tables: table_4, table_5): R-FCN is faster in training and testing and OHEM is essentially cost-free for it: test time 0.17 vs 0.42 sec/img for Faster R-CNN (about 2.5x) and vs 3.36 sec/img for Faster R-CNN +++ (about 20x) on a K40 GPU; train time 0.45 vs 1.2 sec/img without OHEM, 0.45 sec/img with OHEM on 300 RoIs (79.5% VOC07 mAP) and 0.46 sec/img with 2000 RoIs (79.3%), versus Faster R-CNN OHEM 1.5 sec/img at 300 RoIs.
  > 300 RoIs at test time, Faster R-CNN takes 0.42s per image, 2.5× slower than our R-FCN that takes
0.17s per image (on a K40 GPU; this number is 0.11s on a Titan X GPU).
- **`C3`** [Our approach / A trous and stride ablation table (parsed table_2, unnumbered table in text)] (Tables: table_2): Reducing ResNet-101 effective stride from 32 to 16 with the a trous trick on conv5 improves R-FCN (7x7, no OHEM) VOC 2007 mAP to 76.6%, 2.6 points above conv5 stride=32 at 74.0% and above conv4 stride=16 at 72.5%.
  > à trous trick improves mAP by 2.6 points.
- **`C4`** [Introduction and Comparisons with Faster R-CNN Using ResNet-101, paper Tables 4-5 (parsed table_5, table_6) and detailed per-class Table 7 (parsed table_10)] (Tables: table_5, table_6, table_10): With multi-scale training and COCO training, R-FCN reaches 83.6% mAP on PASCAL VOC 2007 test and 82.0% on VOC 2012 test at 0.17 sec/img, close to Faster R-CNN +++ (85.6% VOC07 and 83.8% VOC12 at 3.36 sec/img, which also uses COCO plus iterative box regression, context and multi-scale testing) and above the Faster R-CNN baselines without those additions (76.4% VOC07, 73.8% VOC12).
  > results of 83.6% mAP on the PASCAL VOC 2007 set and 82.0% the 2012 set. Meanwhile, our results
are achieved at a test-time speed of 170ms per image using ResNet-101, which is 2.5× to 20× faster
than the Faster R-CNN + ResNet-101 counterpart in [9].
- **`C5`** [Experiments on MS COCO, paper Table 6 (parsed table_9)] (Tables: table_9): On MS COCO, single-scale R-FCN is comparable to Faster R-CNN on val (AP@0.5 48.9 / AP 27.6 vs 48.4 / 27.2) at 0.17 vs 0.42 sec/img and is better on small objects (APsmall 8.9 vs 6.6); multi-scale train/test R-FCN reaches AP@0.5 53.2 / AP 31.5 on test-dev at 1.00 sec/img versus Faster R-CNN +++ at 55.7 / 34.9 and 3.36 sec/img.
  > This is comparable to the Faster R-CNN baseline (48.4%/27.2%), but ours is 2.5× faster testing.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [HIGH] Table 2 comparisons do not isolate position-sensitive score maps from head, pooling and capacity changes (`tkt_0c5b72f3d8f2`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Table 2 of the paper, R-FCN with 7 by 7 bins scores 76.6% on VOC 2007, compared with 68.9% for the naive Faster R-CNN, 67.6% for the class-specific RPN and 76.4% for standard Faster R-CNN, and the text says the failure of the single-bin R-FCN further demonstrates the importance of position-sensitivity. Those rivals are not single-change versions of R-FCN: the naive model pools features after conv5 and then applies a learned 21-class layer to each region, whereas R-FCN has no learned layer after its pooling and pools score maps by averaging; the class-specific RPN is a differently trained dense detector whose classifier is replaced and which is placed on conv5. The single-bin R-FCN also shrinks the final scoring layer from 1,029 channels (49 bins times 21 classes) to 21 channels, and the paper itself reports that the similarly single-bin naive model does converge, reaching 61.7%, because it pools rich features into a learned layer. The reported scores can stand, but Table 2 does not isolate position-sensitive score maps as the cause of the gain.

**Evidence Anchors:**
- **Location:** Our approach (`text`, file `parsed/paper.md`)
> maps for each category, and thus has a k2(C + 1)-channel output layer with C object categories (+1
- **Location:** Our approach (`text`, file `parsed/paper.md`)
> Figure 1, where a color represents a pair of (i, j). Eqn.(1) performs average pooling (as we use
- **Location:** Our approach (`text`, file `parsed/paper.md`)
> that shepherds learning of the score maps for object detection. There is no learnable layer after
- **Location:** Experiments on PASCAL VOC / Comparisons with Other Fully Convolutional Strategies (`text`, file `parsed/paper.md`)
> layer (after conv5). An inexpensive 21-class fc layer is evaluated on each RoI (so this variant is
- **Location:** Experiments on PASCAL VOC / Comparisons with Other Fully Convolutional Strategies (`text`, file `parsed/paper.md`)
> Class-specific RPN. This RPN is trained following [18], except that the 2-class (object or not)
- **Location:** Experiments on PASCAL VOC / Comparisons with Other Fully Convolutional Strategies (`text`, file `parsed/paper.md`)
> comparisons, for this class-specific RPN we use ResNet-101’s conv5 layers with the à trous trick.
- **Location:** Experiments on PASCAL VOC / Comparisons with Other Fully Convolutional Strategies (`text`, file `parsed/paper.md`)
> R-FCN. This is equivalent to global pooling within each RoI.
- **Location:** Experiments on PASCAL VOC / Comparisons with Other Fully Convolutional Strategies (`text`, file `parsed/paper.md`)
> The importance of position-sensitivity is further demonstrated by setting k = 1, for which R-FCN is
- **Location:** Experiments on PASCAL VOC / Comparisons with Other Fully Convolutional Strategies (`text`, file `parsed/paper.md`)
> unable to converge. In this degraded case, no spatial information can be explicitly captured within
- **Location:** Experiments on PASCAL VOC / Comparisons with Other Fully Convolutional Strategies (`text`, file `parsed/paper.md`)
> an RoI. Moreover, we report that naïve Faster R-CNN is able to converge if its RoI pooling output
- **Location:** Experiments on PASCAL VOC / Comparisons with Other Fully Convolutional Strategies (`text`, file `parsed/paper.md`)
> resolution is 1 × 1, but the mAP further drops by a large margin to 61.7% (Table 2).

**Math / Logic Trace:**

1) Channel count: VOC has C=20 classes plus background (21). The paper's formula k^2(C+1) gives 21 scoring channels at k=1 and 49*21=1029 at k=7 (49 times as many); the sibling box head 4k^2 gives 4 vs 196 channels. So the k=1 test changes head size/capacity together with the number of spatial bins. 2) Internal contrast: both R-FCN at k=1 and naive Faster R-CNN at 1x1 have a single bin and no explicit within-region spatial bins, yet the reported outcomes differ (fail vs a converged 61.7%), and they differ in documented architecture: the naive model applies a learned 21-class layer per region after pooling conv5 features, while R-FCN has no learnable layer after pooling and uses average pooling of per-class score maps (global pooling within the region at k=1). Bin count alone therefore cannot explain both outcomes; the head/pooling differences co-vary with the result. 3) Other Table 2 rivals likewise differ in more than position-sensitive maps: the naive model has a post-pooling learned layer, and the class-specific RPN is a dense detector trained with its classifier replaced and placed on conv5 with the a trous trick. Hence the gaps 76.6-68.9=7.7 points and 76.6-67.6=9.0 points establish that the whole R-FCN design performs well, not that position-sensitive score maps alone explain the gain. No arithmetic error in the reported mAP values is alleged.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 2 of the paper, R-FCN with 7 by 7 bins scores 76.6% on VOC 2007, compared with 68.9% for the naive Faster R-CNN, 67.6% for the class-specific RPN and 76.4% for standard Faster R-CNN, and the text says the failure of the single-bin R-FCN further demonstrates the importance of position-sensitivity. Those rivals are not single-change versions of R-FCN: the naive model pools features after conv5 and then applies a learned 21-class layer to each region, whereas R-FCN has no learned layer after its pooling and pools score maps by averaging; the class-specific RPN is a differently trained dense detector whose classifier is replaced and which is placed on conv5. The single-bin R-FCN also shrinks the final scoring layer from 1,029 channels (49 bins times 21 classes) to 21 channels, and the paper itself reports that the similarly single-bin naive model does converge, reaching 61.7%, because it pools rich features into a learned layer. The reported scores can stand, but Table 2 does not isolate position-sensitive score maps as the cause of the gain.
  - **Anchor (Our approach, `text`, `parsed/paper.md`):**
    > maps for each category, and thus has a k2(C + 1)-channel output layer with C object categories (+1
  - **Anchor (Our approach, `text`, `parsed/paper.md`):**
    > Figure 1, where a color represents a pair of (i, j). Eqn.(1) performs average pooling (as we use
  - **Anchor (Our approach, `text`, `parsed/paper.md`):**
    > that shepherds learning of the score maps for object detection. There is no learnable layer after
  - **Anchor (Experiments on PASCAL VOC / Comparisons with Other Fully Convolutional Strategies, `text`, `parsed/paper.md`):**
    > layer (after conv5). An inexpensive 21-class fc layer is evaluated on each RoI (so this variant is
  - **Anchor (Experiments on PASCAL VOC / Comparisons with Other Fully Convolutional Strategies, `text`, `parsed/paper.md`):**
    > Class-specific RPN. This RPN is trained following [18], except that the 2-class (object or not)
  - **Anchor (Experiments on PASCAL VOC / Comparisons with Other Fully Convolutional Strategies, `text`, `parsed/paper.md`):**
    > comparisons, for this class-specific RPN we use ResNet-101’s conv5 layers with the à trous trick.
  - **Anchor (Experiments on PASCAL VOC / Comparisons with Other Fully Convolutional Strategies, `text`, `parsed/paper.md`):**
    > R-FCN. This is equivalent to global pooling within each RoI.
  - **Anchor (Experiments on PASCAL VOC / Comparisons with Other Fully Convolutional Strategies, `text`, `parsed/paper.md`):**
    > The importance of position-sensitivity is further demonstrated by setting k = 1, for which R-FCN is
  - **Anchor (Experiments on PASCAL VOC / Comparisons with Other Fully Convolutional Strategies, `text`, `parsed/paper.md`):**
    > unable to converge. In this degraded case, no spatial information can be explicitly captured within
  - **Anchor (Experiments on PASCAL VOC / Comparisons with Other Fully Convolutional Strategies, `text`, `parsed/paper.md`):**
    > an RoI. Moreover, we report that naïve Faster R-CNN is able to converge if its RoI pooling output
  - **Anchor (Experiments on PASCAL VOC / Comparisons with Other Fully Convolutional Strategies, `text`, `parsed/paper.md`):**
    > resolution is 1 × 1, but the mAP further drops by a large margin to 61.7% (Table 2).
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed after checking the full text, tables, and conclusion (no appendix, footnote, or limitation provides a capacity-matched control). The paper does use Table 2 as evidence for the mechanism, stating that the importance of position-sensitivity is 'further demonstrated' by k=1 and that the results indicate the position-sensitive strategy encodes useful spatial information. That attribution is not isolated: (1) changing k from 1 to 7 necessarily changes the final scoring layer from 1*21=21 to 49*21=1029 channels (and the sibling box layer from 4 to 196), so head capacity/optimisation co-varies with bin count and no control holds the 49-map bank fixed while removing the bin-to-map assignment; (2) the naive rival pools conv5 features and then applies a learned 21-class layer per region, whereas R-FCN has no learnable layer after pooling and averages score maps, so head placement and pooling co-vary with the 76.6 vs 68.9 gap; (3) most tellingly, both single-bin variants lack within-region spatial bins yet naive 1x1 converges at 61.7% while R-FCN k=1 reportedly fails, which bin count alone cannot explain and which points to the documented head/pooling difference; (4) the class-specific RPN is a differently trained dense detector with its classifier replaced, placed on conv5 with the a trous trick, and the paper itself likens it to dense sliding-window Fast R-CNN. The reported system scores can stand, but Table 2 establishes that the whole R-FCN design works well, not that position-sensitive score maps alone cause the gain. No valid defence in the text cures this identification gap.
  - **Anchor (Our approach, `text`, `parsed/paper.md`):**
    > maps for each category, and thus has a k2(C + 1)-channel output layer with C object categories (+1
  - **Anchor (Our approach, `text`, `parsed/paper.md`):**
    > Figure 1, where a color represents a pair of (i, j). Eqn.(1) performs average pooling (as we use
  - **Anchor (Our approach, `text`, `parsed/paper.md`):**
    > that shepherds learning of the score maps for object detection. There is no learnable layer after
  - **Anchor (Experiments on PASCAL VOC / Comparisons with Other Fully Convolutional Strategies, `text`, `parsed/paper.md`):**
    > layer (after conv5). An inexpensive 21-class fc layer is evaluated on each RoI (so this variant is
  - **Anchor (Experiments on PASCAL VOC / Comparisons with Other Fully Convolutional Strategies, `text`, `parsed/paper.md`):**
    > Class-specific RPN. This RPN is trained following [18], except that the 2-class (object or not)
  - **Anchor (Experiments on PASCAL VOC / Comparisons with Other Fully Convolutional Strategies, `text`, `parsed/paper.md`):**
    > comparisons, for this class-specific RPN we use ResNet-101’s conv5 layers with the à trous trick.
  - **Anchor (Experiments on PASCAL VOC / Comparisons with Other Fully Convolutional Strategies, `text`, `parsed/paper.md`):**
    > class-specific RPN is similar to a special form of Fast R-CNN [6] that uses dense sliding windows as
  - **Anchor (Experiments on PASCAL VOC / Comparisons with Other Fully Convolutional Strategies, `text`, `parsed/paper.md`):**
    > These results indicate that our positionsensitive strategy manages to encode useful spatial information for locating objects, without using
  - **Anchor (Experiments on PASCAL VOC / Comparisons with Other Fully Convolutional Strategies, `text`, `parsed/paper.md`):**
    > R-FCN without position-sensitivity. By setting k = 1 we remove the position-sensitivity of the
  - **Anchor (Experiments on PASCAL VOC / Comparisons with Other Fully Convolutional Strategies, `text`, `parsed/paper.md`):**
    > R-FCN. This is equivalent to global pooling within each RoI.
  - **Anchor (Experiments on PASCAL VOC / Comparisons with Other Fully Convolutional Strategies, `text`, `parsed/paper.md`):**
    > The importance of position-sensitivity is further demonstrated by setting k = 1, for which R-FCN is
  - **Anchor (Experiments on PASCAL VOC / Comparisons with Other Fully Convolutional Strategies, `text`, `parsed/paper.md`):**
    > unable to converge. In this degraded case, no spatial information can be explicitly captured within
  - **Anchor (Experiments on PASCAL VOC / Comparisons with Other Fully Convolutional Strategies, `text`, `parsed/paper.md`):**
    > an RoI. Moreover, we report that naïve Faster R-CNN is able to converge if its RoI pooling output
  - **Anchor (Experiments on PASCAL VOC / Comparisons with Other Fully Convolutional Strategies, `text`, `parsed/paper.md`):**
    > resolution is 1 × 1, but the mAP further drops by a large margin to 61.7% (Table 2).
  - **Verification Command (`analysis`):** `python3 -c "print('k=1 scoring channels', 1*21); print('k=7 scoring channels', 49*21); print('k=7 minus naive 7x7', round(76.6-68.9,1)); print('k=7 minus class-specific RPN', round(76.6-67.6,1))"` (exit `0` — Prints k=1 scoring channels 21, k=7 scoring channels 1029, R-FCN 7x7 minus naive 7x7 = 7.7 points, and R-FCN 7x7 minus class-specific RPN = 9.0 points, confirming the capacity co-variation and reported gaps hardcoded from the paper.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (1)

### [LOW] COCO prose misattributes plain R-FCN test-dev scores to multi-scale training (`tkt_ac64c7adc19a`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the MS COCO section, the text says the multi-scale-trained (yet single-scale-tested) model scored 51.5 AP@0.5 / 29.2 AP on test-dev. In Table 6, those values belong to plain R-FCN trained on trainval, while the multi-scale-train row is 51.9 / 29.9. The error is 0.4 and 0.7 points, and it makes the later multi-scale-testing gain (up to 53.2 / 31.5) look like 1.7 / 2.3 points instead of the table's 1.3 / 1.6. The headline multi-scale result itself is unchanged, so this is a localized reporting error.

**Evidence Anchors:**
- **Location:** Experiments on MS COCO (`text`, file `parsed/paper.md`)
> multi-scale trained (yet single-scale tested) R-FCN has a result of 49.1%/27.8% on the val set and
- **Location:** Experiments on MS COCO (`text`, file `parsed/paper.md`)
> 51.5%/29.2% on the test-dev set.
- **Location:** Table 6: Comparisons on MS COCO dataset using ResNet-101 (`table`, file `parsed/paper.md`)
> | R-FCN | trainval | test-dev | 51.5 | 29.2 | 10.3 | 32.4 | 43.3 | 0.17 |
- **Location:** Table 6: Comparisons on MS COCO dataset using ResNet-101 (`table`, file `parsed/paper.md`)
> | R-FCN multi-sc train | trainval | test-dev | 51.9 | 29.9 | 10.8 | 32.8 | 45.0 | 0.17 |

**Math / Logic Trace:**

Prose claim for multi-scale-trained test-dev is (51.5, 29.2). Table 6 multi-scale-train row is (51.9, 29.9), a difference of 0.4 AP@0.5 and 0.7 AP. The prose values instead exactly equal the plain R-FCN trainval/test-dev row (51.5, 29.2). Implied multi-scale-test gain from the prose value: 53.2-51.5=1.7 and 31.5-29.2=2.3. Correct gain from the table multi-scale-train row: 53.2-51.9=1.3 and 31.5-29.9=1.6.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the MS COCO section, the text says the multi-scale-trained (yet single-scale-tested) model scored 51.5 AP@0.5 / 29.2 AP on test-dev. In Table 6, those values belong to plain R-FCN trained on trainval, while the multi-scale-train row is 51.9 / 29.9. The error is 0.4 and 0.7 points, and it makes the later multi-scale-testing gain (up to 53.2 / 31.5) look like 1.7 / 2.3 points instead of the table's 1.3 / 1.6. The headline multi-scale result itself is unchanged, so this is a localized reporting error.
  - **Anchor (Experiments on MS COCO, `text`, `parsed/paper.md`):**
    > multi-scale trained (yet single-scale tested) R-FCN has a result of 49.1%/27.8% on the val set and
  - **Anchor (Experiments on MS COCO, `text`, `parsed/paper.md`):**
    > 51.5%/29.2% on the test-dev set.
  - **Anchor (Table 6: Comparisons on MS COCO dataset using ResNet-101, `table`, `parsed/paper.md`):**
    > | R-FCN | trainval | test-dev | 51.5 | 29.2 | 10.3 | 32.4 | 43.3 | 0.17 |
  - **Anchor (Table 6: Comparisons on MS COCO dataset using ResNet-101, `table`, `parsed/paper.md`):**
    > | R-FCN multi-sc train | trainval | test-dev | 51.9 | 29.9 | 10.8 | 32.8 | 45.0 | 0.17 |


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
