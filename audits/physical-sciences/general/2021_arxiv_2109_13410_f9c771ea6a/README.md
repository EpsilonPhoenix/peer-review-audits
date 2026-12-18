# Audit Report: KITTI-360: A Novel Dataset and Benchmarks for Urban Scene Understanding in 2D and 3D

## Executive Summary

- **Paper ID:** `arxiv_2109_13410_f9c771ea6a`
- **Status:** `in_review`
- **Authors:** Yiyi Liao, Jun Xie, Andreas Geiger
- **Year:** 2021
- **Venue:** IEEE Transactions on Pattern Analysis and Machine Intelligence
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/tpami.2022.3179507`
- **arXiv ID:** `2109.13410`
- **Paper Type:** `methodological`
- **Identification Strategy:** No causal identification strategy; empirical dataset/benchmark evaluation and ablation studies against baselines on manually annotated and held-out test splits
- **Generated At:** 2026-12-18 01:56:50 UTC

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
| In Progress | 4 |
| Total Tickets | 7 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Introduction; Dataset & Benchmarks] (Tables: table_1): KITTI-360 provides a large suburban driving dataset with richer modalities, accurate geo-localized poses, and coherent dense semantic instance annotations in both 2D and 3D, built by labeling 3D scenes with bounding primitives and transferring labels to 2D.
  > resulting in over 150k images and 1B 3D points with coherent semantic instance annotations across 2D and 3D.
- **`C2`** [Label Transfer Evaluation > Quantitative Evaluation > Static Objects and Dynamic Objects; Conclusion] (Tables: table_2, table_7, table_8): The proposed joint 2D/3D CRF label-transfer method outperforms 2D-to-2D and 3D-to-2D label-transfer baselines on both static and dynamic objects when evaluated against manually annotated ground truth.
  > In the presence of 3D data, our method yields better results compared to several 2D label transfer baselines while lowering the annotation time.
- **`C3`** [Annotation > Annotation Time; Label Transfer Evaluation > Annotation Time Comparison]: Annotating scenes in 3D with the WebGL tool is far faster per image than 2D pixel annotation: about 0.75 minutes per image versus 7 minutes for coarse 2D semantic instance annotation and 1.5 hours for pixel-accurate Cityscapes-style annotation.
  > On average, annotating one full batch ($\sim$ 240 frames) in 3D required about 3 hours. Thus, our annotators spend only 3 $\times$ 60 $/$ 240 = 0.75 minutes for ``annotating'' one image.
- **`C4`** [Label Transfer Evaluation > Quantitative Evaluation > Ablation Study and Label Uncertainty; Instance Segmentation Transfer] (Tables: table_3, table_9, table_10): The label-transfer model's entropy-based uncertainty estimates are well calibrated: restricting predictions to the most confident pixels substantially raises mIoU and accuracy, and each model component (local appearance, 3D points, pairwise terms, primitive constraints) improves performance in ablation.
  > Note how this helps to boost our performance to $94.3%$ mIoU and $98.4%$ accuracy when predicting at $70%$ pixel density, demonstrating that our uncertainty estimates are well calibrated.
- **`C5`** [Dataset & Benchmarks (Semantic Scene Understanding, Novel View Synthesis, Semantic SLAM); Conclusion] (Tables: table_4, table_5, table_6, table_11, table_12): On the new benchmarks, existing baseline methods perform reasonably on well-established observation-conditioned tasks such as 2D/3D segmentation, but struggle on the newly introduced tasks requiring joint geometry, appearance and semantic recovery: semantic scene completion, novel view appearance/semantic synthesis, and semantic SLAM. 3D semantic segmentation baselines also trail 2D ones.
  > However, it is much harder to solve tasks that require jointly recovering the geometry, appearance and estimating the semantics as in the newly introduced tasks for semantic scene completion, novel view appearance/semantic synthesis and semantic SLAM.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [HIGH] 2D-versus-3D semantic segmentation difficulty claim rests on non-comparable benchmark aggregates (`tkt_e94f3c364771`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper concludes that 3D semantic segmentation is harder than 2D after comparing its 2D and 3D benchmark tables. Those averages are not like-for-like. The 2D average covers 17 classes (19 minus Train and Bus) on perspective images, including Sky and Rider, using ResNet-101 FCN and PSPNet with COCO-subset and ImageNet pretraining respectively. The 3D average covers only 15 classes because Sky and Rider are also dropped, is trained and evaluated only in static regions, and uses PointNet and PointNet++ reimplementations with no comparable pretraining described. Recomputing the printed 2D per-class scores on the shared 15 classes changes FCN from 54.0 to 53.2 and PSPNet from 64.9 to 64.2, so even the denominator differs. The 2D-3D gap could therefore reflect the class list, the static-only test population, the input representation, or unequal baselines rather than intrinsic difficulty of irregular point clouds. This weakens the difficulty claim; it does not by itself overturn the dataset or the within-2D ranking.

**Evidence Anchors:**
- **Location:** Discussion under Semantic Scene Understanding (`text`, file `parsed/paper.md`)
> Our results show that 3D semantic segmentation is harder than 2D semantic segmentation.
- **Location:** 3D Semantic Segmentation benchmark description (`text`, file `parsed/paper.md`)
> comparing \tabref{tab:benchmark_2d_semantic} and \tabref{tab:benchmark_3d_semantic} shows that the 3D semantic segmentation baselines
- **Location:** Appendix, Benchmark of 2D Semantic Segmentation, Evaluation Metrics (`text`, file `parsed/paper.md`)
> we omit two classes, ``Train'' and ``Bus'' during evaluation since these two classes are rarely observed in the test region
- **Location:** Appendix, Benchmark of 3D Semantic Segmentation, Evaluation Metric (`text`, file `parsed/paper.md`)
> Note that there is no ``Sky'' point in 3D, thus it is also discarded. Moreover, since we train and evaluate only in static regions, we ignore ``Rider'' as it only appears as a dynamic object.
- **Location:** Appendix, Benchmark of 2D Semantic Segmentation, Baselines (`text`, file `parsed/paper.md`)
> The model is pre-trained on a subset of the Microsoft COCO dataset.
- **Location:** Appendix, Benchmark of 2D Semantic Segmentation, Baselines (`text`, file `parsed/paper.md`)
> The model is pre-trained on the ImageNet dataset.
- **Location:** Appendix, Benchmark of 3D Semantic Segmentation, Baselines (`text`, file `parsed/paper.md`)
> we adopt a faithful Pytorch reimplementation
- **Location:** 2D Semantic Segmentation per-class table, FCN row (`table`, file `parsed/paper.md`)
> FCN \cite{Long2015CVPR} | 95.6 | 84.5 | 84.1 | 43.4 | 38.6 | 31.1 | 0.0 | 38.0 | 90.6 | 85.7 | 91.2 | 40.5 | 29.3 | 94.6 | 42.4 | 28.4 | 0.0 | 54.0
- **Location:** 2D Semantic Segmentation per-class table, PSPNet row (`table`, file `parsed/paper.md`)
> PSPNet \cite{Zhao2017CVPR} | 96.6 | 87.3 | 87.0 | 65.0 | 55.6 | 40.1 | 0.0 | 43.0 | 92.6 | 88.4 | 91.9 | 55.5 | 48.3 | 95.6 | 60.4 | 52.1 | 44.1 | 64.9
- **Location:** Semantic Scene Understanding introduction (`text`, file `parsed/paper.md`)
> we establish these standard 2D benchmarks to investigate whether there is a performance gap between methods operating in 2D and 3D.

**Math / Logic Trace:**

Step 1 (class denominators): the 2D evaluation provides 19 classes and omits Train and Bus, leaving 17 classes in the per-class table. Step 2: the 3D evaluation omits Train and Bus and additionally discards Sky and ignores Rider, leaving 19-4=15 classes, and adds a static-regions-only restriction absent from the 2D description. Step 3 (recomputation, script output): the printed 2D per-class values average to FCN 54.0000 and PSPNet 64.9118 over 17 classes, matching the reported 54.0 and 64.9; on the shared 15-class subset (dropping Sky and Rider) they average to FCN 53.1667 and PSPNet 64.2200, drops of 0.8333 and 0.6918 points. Step 4 (baseline confounding): the 2D models described are ResNet-101 FCN/PSPNet with COCO-subset/ImageNet pretraining, whereas the 3D models are PointNet/PointNet++ PyTorch reimplementations with no comparable pretraining stated, and the inputs differ (images versus point locations and colours). Therefore an aggregate 3D-below-2D gap in the two tables cannot identify intrinsic task difficulty: class-set, test-population, input, and baseline effects are all entangled with the 2D/3D contrast. A like-for-like claim would need the same class list and population and comparable baselines, or a per-class comparison on the shared classes.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper concludes that 3D semantic segmentation is harder than 2D after comparing its 2D and 3D benchmark tables. Those averages are not like-for-like. The 2D average covers 17 classes (19 minus Train and Bus) on perspective images, including Sky and Rider, using ResNet-101 FCN and PSPNet with COCO-subset and ImageNet pretraining respectively. The 3D average covers only 15 classes because Sky and Rider are also dropped, is trained and evaluated only in static regions, and uses PointNet and PointNet++ reimplementations with no comparable pretraining described. Recomputing the printed 2D per-class scores on the shared 15 classes changes FCN from 54.0 to 53.2 and PSPNet from 64.9 to 64.2, so even the denominator differs. The 2D-3D gap could therefore reflect the class list, the static-only test population, the input representation, or unequal baselines rather than intrinsic difficulty of irregular point clouds. This weakens the difficulty claim; it does not by itself overturn the dataset or the within-2D ranking.
  - **Anchor (Discussion under Semantic Scene Understanding, `text`, `parsed/paper.md`):**
    > Our results show that 3D semantic segmentation is harder than 2D semantic segmentation.
  - **Anchor (3D Semantic Segmentation benchmark description, `text`, `parsed/paper.md`):**
    > comparing \tabref{tab:benchmark_2d_semantic} and \tabref{tab:benchmark_3d_semantic} shows that the 3D semantic segmentation baselines
  - **Anchor (Appendix, Benchmark of 2D Semantic Segmentation, Evaluation Metrics, `text`, `parsed/paper.md`):**
    > we omit two classes, ``Train'' and ``Bus'' during evaluation since these two classes are rarely observed in the test region
  - **Anchor (Appendix, Benchmark of 3D Semantic Segmentation, Evaluation Metric, `text`, `parsed/paper.md`):**
    > Note that there is no ``Sky'' point in 3D, thus it is also discarded. Moreover, since we train and evaluate only in static regions, we ignore ``Rider'' as it only appears as a dynamic object.
  - **Anchor (Appendix, Benchmark of 2D Semantic Segmentation, Baselines, `text`, `parsed/paper.md`):**
    > The model is pre-trained on a subset of the Microsoft COCO dataset.
  - **Anchor (Appendix, Benchmark of 2D Semantic Segmentation, Baselines, `text`, `parsed/paper.md`):**
    > The model is pre-trained on the ImageNet dataset.
  - **Anchor (Appendix, Benchmark of 3D Semantic Segmentation, Baselines, `text`, `parsed/paper.md`):**
    > we adopt a faithful Pytorch reimplementation
  - **Anchor (2D Semantic Segmentation per-class table, FCN row, `table`, `parsed/paper.md`):**
    > FCN \cite{Long2015CVPR} | 95.6 | 84.5 | 84.1 | 43.4 | 38.6 | 31.1 | 0.0 | 38.0 | 90.6 | 85.7 | 91.2 | 40.5 | 29.3 | 94.6 | 42.4 | 28.4 | 0.0 | 54.0
  - **Anchor (2D Semantic Segmentation per-class table, PSPNet row, `table`, `parsed/paper.md`):**
    > PSPNet \cite{Zhao2017CVPR} | 96.6 | 87.3 | 87.0 | 65.0 | 55.6 | 40.1 | 0.0 | 43.0 | 92.6 | 88.4 | 91.9 | 55.5 | 48.3 | 95.6 | 60.4 | 52.1 | 44.1 | 64.9
  - **Anchor (Semantic Scene Understanding introduction, `text`, `parsed/paper.md`):**
    > we establish these standard 2D benchmarks to investigate whether there is a performance gap between methods operating in 2D and 3D.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** I independently checked the main discussion, the benchmark appendix and Tables 4 and 11. The authors do explain why classes are dropped, but that explanation does not make the two averages comparable, and no shared-class or matched-baseline comparison is offered to support the conclusion that 3D segmentation itself is harder. The 2D table has 17 classes (19 minus Train and Bus, including Sky and Rider); the 3D evaluation drops Sky and Rider as well, leaving 15 classes, and is restricted to static regions. Recomputing Table 11 gives FCN 54.0000 and PSPNet 64.9118 over 17 classes, versus 53.1667 and 64.2200 over the shared 15 classes, confirming the reviewer's arithmetic and a denominator difference of about 0.7 to 0.8 points. The larger identification problem remains: the 2D baselines are ResNet-101 FCN and PSPNet with subset-of-COCO and ImageNet pretraining on images, while the 3D baselines are PointNet and PointNet++ PyTorch reimplementations on point locations and colors with no comparable pretraining described, on a static-only population. Class list, test population, input representation and baseline maturity are therefore entangled with the 2D/3D contrast, so the gap between the two benchmark tables cannot show that 3D semantic segmentation itself is harder. This weakens that discussion claim; it does not overturn the within-2D ranking or the dataset itself.
  - **Anchor (Discussion under Semantic Scene Understanding, `text`, `parsed/paper.md`):**
    > Our results show that 3D semantic segmentation is harder than 2D semantic segmentation.
  - **Anchor (3D Semantic Segmentation benchmark description, `text`, `parsed/paper.md`):**
    > comparing \tabref{tab:benchmark_2d_semantic} and \tabref{tab:benchmark_3d_semantic} shows that the 3D semantic segmentation baselines
  - **Anchor (Appendix, Benchmark of 2D Semantic Segmentation, Evaluation Metrics, `appendix`, `parsed/paper.md`):**
    > we omit two classes, ``Train'' and ``Bus'' during evaluation since these two classes are rarely observed in the test region
  - **Anchor (Appendix, Benchmark of 3D Semantic Segmentation, Evaluation Metric, `appendix`, `parsed/paper.md`):**
    > Note that there is no ``Sky'' point in 3D, thus it is also discarded. Moreover, since we train and evaluate only in static regions, we ignore ``Rider'' as it only appears as a dynamic object.
  - **Anchor (Appendix, Benchmark of 2D Semantic Segmentation, Baselines, `appendix`, `parsed/paper.md`):**
    > The model is pre-trained on a subset of the Microsoft COCO dataset.
  - **Anchor (Appendix, Benchmark of 2D Semantic Segmentation, Baselines, `appendix`, `parsed/paper.md`):**
    > The model is pre-trained on the ImageNet dataset.
  - **Anchor (Appendix, Benchmark of 3D Semantic Segmentation, Baselines, `appendix`, `parsed/paper.md`):**
    > we adopt a faithful Pytorch reimplementation
  - **Anchor (2D Semantic Segmentation per-class table, FCN row, `table`, `parsed/paper.md`):**
    > FCN \cite{Long2015CVPR} | 95.6 | 84.5 | 84.1 | 43.4 | 38.6 | 31.1 | 0.0 | 38.0 | 90.6 | 85.7 | 91.2 | 40.5 | 29.3 | 94.6 | 42.4 | 28.4 | 0.0 | 54.0
  - **Anchor (2D Semantic Segmentation per-class table, PSPNet row, `table`, `parsed/paper.md`):**
    > PSPNet \cite{Zhao2017CVPR} | 96.6 | 87.3 | 87.0 | 65.0 | 55.6 | 40.1 | 0.0 | 43.0 | 92.6 | 88.4 | 91.9 | 55.5 | 48.3 | 95.6 | 60.4 | 52.1 | 44.1 | 64.9
  - **Anchor (Semantic Scene Understanding introduction, `text`, `parsed/paper.md`):**
    > we establish these standard 2D benchmarks to investigate whether there is a performance gap between methods operating in 2D and 3D.

### [MEDIUM] Fused 3D generated-label confidence ignores frame disagreement and assigns certainty to unseen points (`tkt_76955c1bdf82`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** For 3D labels, uncertainty is described as coming from the entropy of each point's label probabilities, and those confidences weight the 3D segmentation score. The fusion rule, however, first takes a majority label over frames and then averages confidence only over frames that already agree with that majority, deleting the dissenting frames from the certainty calculation. In a 51-to-49 split where each frame is 0.99 confident in its own label, the rule reports 0.99 for the majority label although averaging probabilities over all frames can give that label at most 0.5098. The same rule assigns confidence 1.0 to a point seen in no frame at all if a single class labels it uniquely. Contested and unseen points therefore enter the weighted 3D score as if certain, unlike the per-pixel entropy confidence used for images, so the weighted 3D scores are not calibrated in the way described.

**Evidence Anchors:**
- **Location:** Label Transfer Method, inference description (`text`, file `parsed/paper.md`)
> we obtain an uncertainty estimate for each pixel/3D point by computing the entropy over the respective marginal distribution.
- **Location:** Appendix, Accumulation of Inferred 3D Label (`text`, file `parsed/paper.md`)
> we take the majority of its inferred classes as its final label. The confidence of this 3D point is also averaged over confidence values of these points of the majority label.
- **Location:** Appendix, Accumulation of Inferred 3D Label (`text`, file `parsed/paper.md`)
> If a 3D point is not visible in any of the frames but is uniquely labeled by a single class, we assign this unique label to the 3D point and a confidence value of $1.0$.
- **Location:** Appendix, Benchmark of 3D Semantic Segmentation, Evaluation Metric (`text`, file `parsed/paper.md`)
> For 3D semantic segmentation, we also evaluate confidence weighted mIoU using \eqref{eq:weighted_iou}.
- **Location:** Appendix, Benchmark of 2D Semantic Segmentation, Evaluation Metrics, weighted IoU definition (`text`, file `parsed/paper.md`)
> IoU = \frac{ \sum_{i\in{\{TP\}}}c_{i} }{ \sum_{i\in{\{TP, FP, FN\}}}c_{i}}
- **Location:** Semantic Scene Understanding introduction (`text`, file `parsed/paper.md`)
> using the inferred semantic/instance segmentation maps as pseudo ground-truth

**Math / Logic Trace:**

Step 1: the paper defines benchmark confidence from the entropy of the label marginal distribution and uses it as the weight c_i in IoU = sum over true positives of c_i divided by sum over the union of c_i. Step 2: for accumulated 3D points the stated fusion rule keeps the majority label but averages confidence only over majority-label observations, so dissenting frames contribute to the vote count but not to the reported certainty. Step 3 (script): take 51 frames labelling a point A with marginal probability 0.99 for A and 49 frames labelling it B with probability 0.99 for B. Majority-only averaging reports 0.9900 for A. Averaging the A-marginal over all 100 frames can be at most (51*0.99 + 49*0.01)/100 = 0.5098, because in the B frames the A probability is at most 1-0.99=0.01; the rule therefore overstates the fused A certainty by at least 0.4802 in this example. Step 4: the same rule assigns confidence 1.0000 to a point with zero observing frames. Hence contested points can receive near-maximum weight and unseen points maximum weight in the confidence-weighted 3D IoU, contradicting the entropy-of-marginals description and making the 3D weights non-comparable to the per-pixel image confidences. The script encodes exactly these stated rules and the arithmetic above; it contains no workspace file reads.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** For 3D labels, uncertainty is described as coming from the entropy of each point's label probabilities, and those confidences weight the 3D segmentation score. The fusion rule, however, first takes a majority label over frames and then averages confidence only over frames that already agree with that majority, deleting the dissenting frames from the certainty calculation. In a 51-to-49 split where each frame is 0.99 confident in its own label, the rule reports 0.99 for the majority label although averaging probabilities over all frames can give that label at most 0.5098. The same rule assigns confidence 1.0 to a point seen in no frame at all if a single class labels it uniquely. Contested and unseen points therefore enter the weighted 3D score as if certain, unlike the per-pixel entropy confidence used for images, so the weighted 3D scores are not calibrated in the way described.
  - **Anchor (Label Transfer Method, inference description, `text`, `parsed/paper.md`):**
    > we obtain an uncertainty estimate for each pixel/3D point by computing the entropy over the respective marginal distribution.
  - **Anchor (Appendix, Accumulation of Inferred 3D Label, `text`, `parsed/paper.md`):**
    > we take the majority of its inferred classes as its final label. The confidence of this 3D point is also averaged over confidence values of these points of the majority label.
  - **Anchor (Appendix, Accumulation of Inferred 3D Label, `text`, `parsed/paper.md`):**
    > If a 3D point is not visible in any of the frames but is uniquely labeled by a single class, we assign this unique label to the 3D point and a confidence value of $1.0$.
  - **Anchor (Appendix, Benchmark of 3D Semantic Segmentation, Evaluation Metric, `text`, `parsed/paper.md`):**
    > For 3D semantic segmentation, we also evaluate confidence weighted mIoU using \eqref{eq:weighted_iou}.
  - **Anchor (Appendix, Benchmark of 2D Semantic Segmentation, Evaluation Metrics, weighted IoU definition, `text`, `parsed/paper.md`):**
    > IoU = \frac{ \sum_{i\in{\{TP\}}}c_{i} }{ \sum_{i\in{\{TP, FP, FN\}}}c_{i}}
  - **Anchor (Semantic Scene Understanding introduction, `text`, `parsed/paper.md`):**
    > using the inferred semantic/instance segmentation maps as pseudo ground-truth
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** I checked the inference description, the appendix accumulation rule for inferred 3D labels, and the 3D benchmark metric section. No passage reintroduces dissenting frames into the fused confidence or qualifies the majority-only average. The paper first describes pixel/3D-point uncertainty as entropy over the marginal distribution and then uses confidence as the weight in weighted IoU, but the stated 3D fusion rule takes the majority label and averages confidence only over frames already carrying that majority label, deleting disagreement from certainty. The reviewer's example is arithmetically correct: 51 frames at 0.99 for one label and 49 frames at 0.99 for another give a reported 0.99 under that rule, whereas averaging the majority marginal over all 100 frames can be at most (51*0.99 + 49*0.01)/100 = 0.5098, an overstatement of at least 0.4802. The same appendix assigns confidence 1.0 to a point visible in no frame if uniquely labeled, even though the paper describes its 3D annotations as sparse and noisy due to overlapping bounding primitives. Contested points can therefore receive near-maximum weight and unseen points maximum weight in the confidence-weighted 3D mIoU on pseudo-ground-truth labels, contrary to the entropy description. The shorter statement in the 3D metric appendix about averaging confidence over multiple frames does not cure the detailed majority-only rule.
  - **Anchor (Label Transfer Method, inference description, `text`, `parsed/paper.md`):**
    > we obtain an uncertainty estimate for each pixel/3D point by computing the entropy over the respective marginal distribution.
  - **Anchor (Appendix, Accumulation of Inferred 3D Label, `appendix`, `parsed/paper.md`):**
    > we take the majority of its inferred classes as its final label. The confidence of this 3D point is also averaged over confidence values of these points of the majority label.
  - **Anchor (Appendix, Accumulation of Inferred 3D Label, `appendix`, `parsed/paper.md`):**
    > If a 3D point is not visible in any of the frames but is uniquely labeled by a single class, we assign this unique label to the 3D point and a confidence value of $1.0$.
  - **Anchor (Appendix, Benchmark of 3D Semantic Segmentation, Evaluation Metric, `appendix`, `parsed/paper.md`):**
    > For 3D semantic segmentation, we also evaluate confidence weighted mIoU using \eqref{eq:weighted_iou}.
  - **Anchor (Appendix, Benchmark of 3D Semantic Segmentation, Evaluation Metric, `appendix`, `parsed/paper.md`):**
    > Here, the confidence of each 3D point is obtained by averaging the confidence of 3D points on multiple frames
  - **Anchor (Appendix, Benchmark of 2D Semantic Segmentation, Evaluation Metrics, weighted IoU definition, `appendix`, `parsed/paper.md`):**
    > IoU = \frac{ \sum_{i\in{\{TP\}}}c_{i} }{ \sum_{i\in{\{TP, FP, FN\}}}c_{i}}
  - **Anchor (Semantic Scene Understanding introduction, `text`, `parsed/paper.md`):**
    > using the inferred semantic/instance segmentation maps as pseudo ground-truth
  - **Anchor (Label Transfer Method overview, `text`, `parsed/paper.md`):**
    > Note that our 3D annotations are sparse and noisy, \ie, 3D points can carry none, one or multiple labels due to overlapping bounding primitives in 3D.

### [LOW] Text overstates ORB-SLAM2 pose error as exceeding two meters (`tkt_a3ce804393fe`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the Semantic SLAM section, the text says that for both tested methods the absolute pose error exceeds 2 meters in general. The localization results do not support that wording for ORB-SLAM2: its errors on the four test sequences are 1.53, 2.22, 2.12 and 1.79 meters, so two of the four are below 2 meters and the average is 1.915 meters. The wording is correct for SUMA++, whose four errors are all above 2 meters with an average of 3.13 meters. The table values themselves appear correct and the broader conclusion is unchanged (both methods still have large errors of roughly two meters or more in most cases, and ORB-SLAM2 still has the lower pose error on every test sequence), so this is a localized wording error rather than a result-changing flaw.

**Evidence Anchors:**
- **Location:** Semantic SLAM > Localization (`text`)
> For both methods, the APE exceeds 2 meters and the RPE is around 2% in general.
- **Location:** Semantic SLAM localization table, test sequence 0 row (`table`)
> 0 | 1.53 $\pm$ 0.74 | 2.42 $\pm$ 1.34 | 2.27 $\pm$ 1.38 | 2.66 $\pm$ 2.12 \tabularnewline
- **Location:** Semantic SLAM localization table, test sequence 3 row (`table`)
> 3 | 1.79 $\pm$ 0.96 | 1.72 $\pm$ 1.22 | 2.77 $\pm$ 1.44 | 2.88 $\pm$ 2.42 \tabularnewline |

**Math / Logic Trace:**

ORB-SLAM2 APE values from the localization table are [1.53, 2.22, 2.12, 1.79] m. Mean = (1.53 + 2.22 + 2.12 + 1.79) / 4 = 7.66 / 4 = 1.915 m, which is below 2 m. Sorted values are [1.53, 1.79, 2.12, 2.22], so the median is (1.79 + 2.12) / 2 = 1.955 m, also below 2 m, and 2 of the 4 sequences (1.53 m and 1.79 m) are below 2 m. By contrast SUMA++ values are [2.27, 2.87, 4.62, 2.77] m, mean = 12.53 / 4 = 3.1325 m, with 0 of 4 sequences below 2 m. Hence the claim that the error exceeds 2 m for both methods in general holds for SUMA++ but not for ORB-SLAM2 under the mean, the median, or a majority-of-sequences reading.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the Semantic SLAM section, the text says that for both tested methods the absolute pose error exceeds 2 meters in general. The localization results do not support that wording for ORB-SLAM2: its errors on the four test sequences are 1.53, 2.22, 2.12 and 1.79 meters, so two of the four are below 2 meters and the average is 1.915 meters. The wording is correct for SUMA++, whose four errors are all above 2 meters with an average of 3.13 meters. The table values themselves appear correct and the broader conclusion is unchanged (both methods still have large errors of roughly two meters or more in most cases, and ORB-SLAM2 still has the lower pose error on every test sequence), so this is a localized wording error rather than a result-changing flaw.
  - **Anchor (Semantic SLAM > Localization, `text`):**
    > For both methods, the APE exceeds 2 meters and the RPE is around 2% in general.
  - **Anchor (Semantic SLAM localization table, test sequence 0 row, `table`):**
    > 0 | 1.53 $\pm$ 0.74 | 2.42 $\pm$ 1.34 | 2.27 $\pm$ 1.38 | 2.66 $\pm$ 2.12 \tabularnewline
  - **Anchor (Semantic SLAM localization table, test sequence 3 row, `table`):**
    > 3 | 1.79 $\pm$ 0.96 | 1.72 $\pm$ 1.22 | 2.77 $\pm$ 1.44 | 2.88 $\pm$ 2.42 \tabularnewline |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against the main Semantic SLAM text, Table 6, the Discussion, and the appendix Localization section: no footnote or appendix passage redefines 'in general' or pools the sequences by length. The authors state they report each test sequence without averaging, so a per-sequence reading is appropriate. ORB-SLAM2 APE values are 1.53, 2.22, 2.12 and 1.79 m: the mean is 7.66/4 = 1.915 m, the median is (1.79+2.12)/2 = 1.955 m, both below 2 m, and 2 of the 4 sequences are below 2 m. SUMA++ values (2.27, 2.87, 4.62, 2.77 m; mean 3.1325 m) do all exceed 2 m. The claim therefore fails for ORB-SLAM2 under the mean, median and majority-of-sequences readings, while the table values themselves and the broader conclusion (ORB-SLAM2 still has the lower APE on every sequence) are unchanged. This confirms the ticket as a minor, localized wording flaw.
  - **Anchor (Semantic SLAM > Localization, `text`):**
    > For both methods, the APE exceeds 2 meters and the RPE is around 2% in general.
  - **Anchor (Semantic SLAM > Localization, `text`):**
    > We consider four test sequences for this task and report the evaluation results on each test sequence without averaging.
  - **Anchor (Semantic SLAM localization table, test sequence 0 row, `table`):**
    > 0 | 1.53 $\pm$ 0.74 | 2.42 $\pm$ 1.34 | 2.27 $\pm$ 1.38 | 2.66 $\pm$ 2.12 \tabularnewline
  - **Anchor (Semantic SLAM localization table, test sequence 1 row, `table`):**
    > 1 | 2.22 $\pm$ 0.78 | 2.46 $\pm$ 1.37 | 2.87 $\pm$ 1.50 | 2.43 $\pm$ 1.80 \tabularnewline
  - **Anchor (Semantic SLAM localization table, test sequence 2 row, `table`):**
    > 2 | 2.12 $\pm$ 0.94 | 1.50 $\pm$ 1.01 | 4.62 $\pm$ 4.24 | 2.90 $\pm$ 2.90 \tabularnewline
  - **Anchor (Semantic SLAM localization table, test sequence 3 row, `table`):**
    > 3 | 1.79 $\pm$ 0.96 | 1.72 $\pm$ 1.22 | 2.77 $\pm$ 1.44 | 2.88 $\pm$ 2.42 \tabularnewline |


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (4)

### [MEDIUM] Main-text and appendix ablation tables report different scores for the same static-object experiments (`tkt_274b2d73be18`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The main-text ablation table ('Semantic Instance Segmentation Transfer Ablation') and the appendix per-class ablation table ('Ablation Study on Semantic Segmentation of Static Objects') purport to describe the same experiment on the same 120 static-object images, yet every intermediate semantic row differs: LA is 67.6 in the main text but 68.7 in the appendix, LA+PW+CO is 76.8 versus 79.2, and LA+PW+CO+3D is 78.2 versus 80.8 (accuracy differs too, e.g. LA+PW+CO+3D 92.4 versus 93.0). Only the Full Model row agrees (81.2/93.1). The appendix values are the exact means of their own 14 per-class scores, so the main-text intermediate rows cannot be reconciled with the appendix data. Readers therefore cannot tell which component gains the paper actually measured, even though the ranking of rows and the Full Model headline result are unchanged.

**Evidence Anchors:**
- **Location:** Main-text ablation table 'Semantic Instance Segmentation Transfer Ablation', LA row, semantic columns (`table`)
> {\small LA } | 67.6 | 88.7 | 72.3 | 86.7 \tabularnewline
- **Location:** Appendix ablation table 'Ablation Study on Semantic Segmentation of Static Objects', LA row: 14 per-class scores then mIoU 68.7, Acc 89.1 (`table`)
> {\small LA } | 95.4 | 34.0 | 48.5 | 66.6 | 88.4 | 82.8 | 91.8 | 54.2 | 88.9 | 61.7 | 53.8 | 52.0 | 53.6 | 89.6 | 68.7 | 89.1 \tabularnewline
- **Location:** Main-text ablation table, LA+PW+CO+3D row, semantic columns (`table`)
> {\small LA+PW+CO+3D } | 78.2 | 92.4 | 83.6 | 91.7\tabularnewline
- **Location:** Appendix ablation table, LA+PW+CO+3D row: 14 per-class scores then mIoU 80.8, Acc 93.0 (`table`)
> {\small LA+PW+CO+3D } | 95.1 | 72.7 | 84.0 | 67.3 | 90.3 | 84.1 | 92.2 | 93.1 | 90.8 | 77.3 | 63.0 | 72.1 | 56.7 | 92.8 | 80.8 | 93.0 \tabularnewline

**Math / Logic Trace:**

For each ablation row, average the appendix's 14 per-class IoU scores: LA gives 68.66 (reported 68.7), LA+3D 71.65 (71.7), LA+PW 67.54 (67.5), LA+PW+CO 79.21 (79.2), LA+PW+CO+3D 80.82 (80.8), Full Model 81.23 (81.2) - the appendix is internally consistent to rounding. The main-text semantic mIoU for the identical row labels is lower in every intermediate case (67.6, 70.4, 66.6, 76.8, 78.2), a gap of 0.9 to 2.6 points, with matching accuracy gaps of 0.3 to 0.7 points. The Full Model row (81.2/93.1) and all instance and confidence-filtered rows agree across the two tables, so this is not a wholesale definition difference; the intermediate semantic rows in one of the two tables are simply different numbers for the same runs.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The main-text ablation table ('Semantic Instance Segmentation Transfer Ablation') and the appendix per-class ablation table ('Ablation Study on Semantic Segmentation of Static Objects') purport to describe the same experiment on the same 120 static-object images, yet every intermediate semantic row differs: LA is 67.6 in the main text but 68.7 in the appendix, LA+PW+CO is 76.8 versus 79.2, and LA+PW+CO+3D is 78.2 versus 80.8 (accuracy differs too, e.g. LA+PW+CO+3D 92.4 versus 93.0). Only the Full Model row agrees (81.2/93.1). The appendix values are the exact means of their own 14 per-class scores, so the main-text intermediate rows cannot be reconciled with the appendix data. Readers therefore cannot tell which component gains the paper actually measured, even though the ranking of rows and the Full Model headline result are unchanged.
  - **Anchor (Main-text ablation table 'Semantic Instance Segmentation Transfer Ablation', LA row, semantic columns, `table`):**
    > {\small LA } | 67.6 | 88.7 | 72.3 | 86.7 \tabularnewline
  - **Anchor (Appendix ablation table 'Ablation Study on Semantic Segmentation of Static Objects', LA row: 14 per-class scores then mIoU 68.7, Acc 89.1, `table`):**
    > {\small LA } | 95.4 | 34.0 | 48.5 | 66.6 | 88.4 | 82.8 | 91.8 | 54.2 | 88.9 | 61.7 | 53.8 | 52.0 | 53.6 | 89.6 | 68.7 | 89.1 \tabularnewline
  - **Anchor (Main-text ablation table, LA+PW+CO+3D row, semantic columns, `table`):**
    > {\small LA+PW+CO+3D } | 78.2 | 92.4 | 83.6 | 91.7\tabularnewline
  - **Anchor (Appendix ablation table, LA+PW+CO+3D row: 14 per-class scores then mIoU 80.8, Acc 93.0, `table`):**
    > {\small LA+PW+CO+3D } | 95.1 | 72.7 | 84.0 | 67.3 | 90.3 | 84.1 | 92.2 | 93.1 | 90.8 | 77.3 | 63.0 | 72.1 | 56.7 | 92.8 | 80.8 | 93.0 \tabularnewline

### [LOW] Paper claims every model component increases performance, but the pairwise pixel term alone decreases it (`tkt_25cdf1724ad2`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the ablation text the authors state that each component is able to increase performance. Their own numbers contradict this for the pixel pairwise term (PW): adding PW alone to the appearance-only model (LA) lowers semantic mIoU from 67.6 to 66.6 and accuracy from 88.7 to 87.9 in the main-text table, and from 68.7 to 67.5 mIoU and 89.1 to 88.2 accuracy in the appendix table. Instance accuracy also falls (86.7 to 85.8). PW only appears beneficial once the 3D primitive constraints are also present, and the design contains no row isolating PW in that combined setting, so the blanket 'each component increases performance' statement is not supported as written. The Full Model remains the best row, so the main transfer result is unaffected; only the component-by-component attribution is overstated.

**Evidence Anchors:**
- **Location:** Label Transfer Evaluation, Ablation Study paragraph (`text`)
> We note that each component is able to increase performance.
- **Location:** Label Transfer Evaluation, Ablation Study paragraph describing the component chain (`text`)
> we incrementally add the terms $\varphi^{\cL}$,$\psi^{\cP, \cL}$ related to the 3D points (``3D''), the semantic pairwise term $\psi^{\cP,\cP}$ between pixels (``PW'')
- **Location:** Main-text ablation table, LA+PW row (semantic mIoU 66.6, Acc 87.9, below the LA row's 67.6/88.7) (`table`)
> {\small LA+PW } | 66.6 | 87.9 | 72.9 | 85.8\tabularnewline

**Math / Logic Trace:**

Main-text semantic scores: LA (mIoU 67.6, Acc 88.7) minus LA+PW (66.6, 87.9) gives deltas of -1.0 mIoU and -0.8 accuracy when PW is the only addition. Appendix semantic scores give the same direction: LA 68.7/89.1 to LA+PW 67.5/88.2, deltas -1.2 and -0.9. Instance accuracy likewise drops 86.7 to 85.8. Whichever of the two conflicting tables is correct (see companion ticket), adding PW alone hurts, which directly contradicts the sentence claiming each component increases performance. The large gain in the table comes at the LA+PW to LA+PW+CO step (+10.2 main-text / +11.7 appendix mIoU), i.e. when the primitive constraints are added together with PW, not from PW by itself.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the ablation text the authors state that each component is able to increase performance. Their own numbers contradict this for the pixel pairwise term (PW): adding PW alone to the appearance-only model (LA) lowers semantic mIoU from 67.6 to 66.6 and accuracy from 88.7 to 87.9 in the main-text table, and from 68.7 to 67.5 mIoU and 89.1 to 88.2 accuracy in the appendix table. Instance accuracy also falls (86.7 to 85.8). PW only appears beneficial once the 3D primitive constraints are also present, and the design contains no row isolating PW in that combined setting, so the blanket 'each component increases performance' statement is not supported as written. The Full Model remains the best row, so the main transfer result is unaffected; only the component-by-component attribution is overstated.
  - **Anchor (Label Transfer Evaluation, Ablation Study paragraph, `text`):**
    > We note that each component is able to increase performance.
  - **Anchor (Label Transfer Evaluation, Ablation Study paragraph describing the component chain, `text`):**
    > we incrementally add the terms $\varphi^{\cL}$,$\psi^{\cP, \cL}$ related to the 3D points (``3D''), the semantic pairwise term $\psi^{\cP,\cP}$ between pixels (``PW'')
  - **Anchor (Main-text ablation table, LA+PW row (semantic mIoU 66.6, Acc 87.9, below the LA row's 67.6/88.7), `table`):**
    > {\small LA+PW } | 66.6 | 87.9 | 72.9 | 85.8\tabularnewline

### [LOW] Dynamic-object evaluation omits all 3D-to-2D baselines, so superiority there rests only on weak 2D baselines (`tkt_5b1e3a07ba09`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** For stationary scenes the paper compares against 3D-to-2D baselines (projected primitives, mesh and points plus graph cuts), and the best of those reaches 72.6 mIoU on static objects. For moving objects, however, every one of those 3D baselines is left unevaluated (shown as '--'), as are the fully connected CRF and PSPNet, leaving only three 2D-to-2D propagation baselines, the best of which scores just 37.2 mIoU against the proposed method's 63.5. The text explains the omission only for the two semantic-only methods; the dynamic per-class table caption even promises a 3D-to-2D (bottom) section that does not appear. The paper's carefully scoped sentence - outperforming all 2D label transfer baselines on dynamic objects - is supported, but any broader reading that the method beats the 3D-to-2D competitors on dynamic objects as well is not demonstrated, because those competitors were never run there even though dynamic 3D primitives are available to the proposed method itself.

**Evidence Anchors:**
- **Location:** Label Transfer Evaluation, Dynamic Objects paragraph (`text`)
> We evaluate our method on dynamic objects against 2D label transfer baselines. Here, we consider all static regions as a single background class during evaluation.
- **Location:** Caption of the per-class dynamic-object results table (appendix), which lists no 3D-to-2D rows (`table`)
> We compare our method to 2D label transfer baselines (top) and to 3D to 2D label transfer baselines (bottom) on $120$ consecutive images that contain dynamic objects.
- **Location:** Main-text baseline comparison table, 3D Points + GC row: static mIoU 72.6 with '--' in both dynamic columns (`table`)
> {\small 3D Points + GC } | 3D | 72.6 | 87.8 | -- | --\tabularnewline

**Math / Logic Trace:**

Label-source column of the baseline table: the three 3D-to-2D baselines are 3D Primitives + GC (static mIoU 49.4), 3D Mesh + GC (66.8) and 3D Points + GC (72.6); all three show '--' for dynamic mIoU and accuracy. The only baselines with dynamic numbers are Label Prop. (37.2), Sparse Track. + GC (8.2) and 3D Prop. + GC (14.5), so the best evaluated dynamic baseline trails the proposed method (63.5) by 26.3 points - a comparison against the weakest field, while the strongest static competitor (72.6 static mIoU, only 8.6 behind the proposed 81.2) has no dynamic result at all. Hence dynamic superiority over 3D-to-2D methods is asserted by the table layout/caption but never measured.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** For stationary scenes the paper compares against 3D-to-2D baselines (projected primitives, mesh and points plus graph cuts), and the best of those reaches 72.6 mIoU on static objects. For moving objects, however, every one of those 3D baselines is left unevaluated (shown as '--'), as are the fully connected CRF and PSPNet, leaving only three 2D-to-2D propagation baselines, the best of which scores just 37.2 mIoU against the proposed method's 63.5. The text explains the omission only for the two semantic-only methods; the dynamic per-class table caption even promises a 3D-to-2D (bottom) section that does not appear. The paper's carefully scoped sentence - outperforming all 2D label transfer baselines on dynamic objects - is supported, but any broader reading that the method beats the 3D-to-2D competitors on dynamic objects as well is not demonstrated, because those competitors were never run there even though dynamic 3D primitives are available to the proposed method itself.
  - **Anchor (Label Transfer Evaluation, Dynamic Objects paragraph, `text`):**
    > We evaluate our method on dynamic objects against 2D label transfer baselines. Here, we consider all static regions as a single background class during evaluation.
  - **Anchor (Caption of the per-class dynamic-object results table (appendix), which lists no 3D-to-2D rows, `table`):**
    > We compare our method to 2D label transfer baselines (top) and to 3D to 2D label transfer baselines (bottom) on $120$ consecutive images that contain dynamic objects.
  - **Anchor (Main-text baseline comparison table, 3D Points + GC row: static mIoU 72.6 with '--' in both dynamic columns, `table`):**
    > {\small 3D Points + GC } | 3D | 72.6 | 87.8 | -- | --\tabularnewline

### [LOW] Higher scores after discarding the least confident 30% of pixels show ranking, not calibration (`tkt_5e7a2f3a5688`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper argues its uncertainty estimates are well calibrated because keeping only the 70% most confident pixels raises semantic mIoU from 81.2 to 94.3 and accuracy from 93.1 to 98.4. That experiment only shows the entropy ranking separates easier pixels from harder ones: the implied accuracy on the discarded 30% is about 80.7%, well below the kept pixels' 98.4%. Calibration is a stronger property - predicted confidence matching empirical accuracy within confidence levels - and no such comparison (no reliability bins, no expected-versus-observed accuracy) is reported anywhere. The numbers are also not comparable at face value, because the 70% figures are computed on a reduced, easier pixel subset. The entropy score may still be useful for ranking and for the confidence weighting used later, but the 'well calibrated' conclusion is not demonstrated by the evidence given.

**Evidence Anchors:**
- **Location:** Label Transfer Evaluation, Label Uncertainty paragraph (`text`)
> Sorting all pixels according to their entropy allows us to predict the most certain regions in the image.
- **Location:** Label Transfer Evaluation, Label Uncertainty paragraph (`text`)
> Note how this helps to boost our performance to $94.3%$ mIoU and $98.4%$ accuracy when predicting at $70%$ pixel density, demonstrating that our uncertainty estimates are well calibrated.

**Math / Logic Trace:**

Overall accuracy is a coverage-weighted average of kept-pixel and dropped-pixel accuracy. At full coverage accuracy is 93.1; at 70% coverage the kept pixels score 98.4. Solving 93.1 = 0.70*98.4 + 0.30*x gives x = 80.7% for the dropped pixels. So the experiment demonstrates that high-entropy (dropped) pixels are less accurate than low-entropy (kept) pixels - a ranking/discrimination property that holds for any monotone rescaling of the confidence score, calibrated or not. Calibration would require, for pixels grouped by predicted confidence, that mean predicted confidence equals the fraction correct in each group; neither predicted-confidence values nor bin-wise accuracies are reported, and entropy alone (a spread measure over class probabilities, not itself a probability of correctness) cannot establish it. The claim therefore overstates what the 70%-density numbers prove.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper argues its uncertainty estimates are well calibrated because keeping only the 70% most confident pixels raises semantic mIoU from 81.2 to 94.3 and accuracy from 93.1 to 98.4. That experiment only shows the entropy ranking separates easier pixels from harder ones: the implied accuracy on the discarded 30% is about 80.7%, well below the kept pixels' 98.4%. Calibration is a stronger property - predicted confidence matching empirical accuracy within confidence levels - and no such comparison (no reliability bins, no expected-versus-observed accuracy) is reported anywhere. The numbers are also not comparable at face value, because the 70% figures are computed on a reduced, easier pixel subset. The entropy score may still be useful for ranking and for the confidence weighting used later, but the 'well calibrated' conclusion is not demonstrated by the evidence given.
  - **Anchor (Label Transfer Evaluation, Label Uncertainty paragraph, `text`):**
    > Sorting all pixels according to their entropy allows us to predict the most certain regions in the image.
  - **Anchor (Label Transfer Evaluation, Label Uncertainty paragraph, `text`):**
    > Note how this helps to boost our performance to $94.3%$ mIoU and $98.4%$ accuracy when predicting at $70%$ pixel density, demonstrating that our uncertainty estimates are well calibrated.


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
