# Audit Report: Fully convolutional networks for semantic segmentation

## Executive Summary

- **Paper ID:** `10_1109_cvpr_2015_7298965_4e6ed44b78`
- **Status:** `in_review`
- **Authors:** Jonathan Long, Evan Shelhamer, Trevor Darrell
- **Year:** 2015
- **Venue:** IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings - IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/cvpr.2015.7298965`
- **arXiv ID:** `1605.06211v1`
- **Paper Type:** `methodological`
- **Identification Strategy:** Benchmark comparison on standard segmentation datasets with controlled ablation experiments; no causal identification strategy (not DiD, IV, RCT, RDD, or OLS)
- **Generated At:** 2026-12-17 22:53:51 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 4 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 4 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 5 RESULTS, PASCAL VOC discussion and Table 4] (Tables: Table 4): FCN-8s achieves 67.2% mean IU on PASCAL VOC 2012 test (67.5% on VOC 2011 test), about 30% relative improvement over the previous best SDS (51.6% on VOC 2012, 52.6% on VOC 2011), with inference of ~100 ms versus ~50 s for SDS.
  > Our FCN gives a 30% relative improvement on the previous best
- **`C2`** [Section 4.3 Combining what and where, and Table 3] (Tables: Table 3, parsed/tables/table_2.json): The skip architecture improves PASCAL VOC 2011 segval (subset of 736 non-intersecting images) mean IU from 63.6 for single-stream FCN-32s to 65.0 for FCN-16s and 65.5 for staged FCN-8s (65.4 all-at-once), showing finer-stride fusion helps over the coarse baseline.
  > With FCN-16s validation score improves to 65.0 mean
- **`C3`** [Section 4.1 From classifier to dense FCN and Table 1] (Tables: Table 1): Among convolutionalised classification nets fine-tuned for segmentation on PASCAL VOC 2011 validation, FCN-VGG16 is best at 56.0 mean IU (100 ms forward time, 16 conv. layers, 134M parameters), ahead of FCN-GoogLeNet at 42.5 mean IU (20 ms) and FCN-AlexNet at 39.8 mean IU (16 ms), so VGG16 is selected as the base network.
  > at 56.0 mean IU on val, compared to 52.6 on test [14].
- **`C4`** [Section 4.4 Experimental framework (Fine-tuning; More training data) and Table 3] (Tables: Table 3, parsed/tables/table_2.json): Full fine-tuning and extra training data are load-bearing: fine-tuning only the output classifier yields only 73% of full fine-tuning performance (fixed-feature FCN-32s 46.6 vs 63.6 mean IU), and training FCN-32s on the larger 8,498-image PASCAL set improves subset validation mean IU from 57.7 to 63.6 (FCN-AlexNet from 39.8 to 48.0).
  > alone yields only 73% of the full fine-tuning performance
- **`C5`** [Section 5 RESULTS, NYUDv2 / SIFT Flow / PASCAL-Context and Tables 5, 6, 7] (Tables: Table 5, Table 6, Table 7, parsed/tables/table_3.json, parsed/tables/table_4.json): FCN generalises across datasets: on NYUDv2 late-fusion RGB-HHA reaches 33.3 mean IU versus Gupta et al. 28.6; on SIFT Flow FCN-8s reaches 85.9 pixel accuracy, 41.2 mean IU and 94.6 geometric accuracy; on PASCAL-Context 59-class FCN-8s reaches 39.1 mean IU, a relative improvement of more than 10% over the previous best CFM at 34.4.
  > relative improvement of more than 10%.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 4)

### [HIGH] Table 8 reference score cannot be reconciled with the FCN-32s score (`tkt_a012341bdfb8`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 3 gives FCN-32s at 63.6 mean IU, where Section 4 says the mean is taken over all classes including background (21 classes, including the 21st output channel added for PASCAL). Table 8 says its scores exclude background (20 foreground classes) and describes its Reference row as FCN-32s with the same architecture and optimization, yet lists 84.8. Excluding one class cannot do that: a 20-class foreground average of 84.8 already totals 1696 points, more than the 1335.6 points implied by a 21-class average of 63.6, which would force the background class score to be negative. Table 8 must therefore rest on a different evaluation set or scoring rule that the caption and Section 6.1 text do not disclose, so its Reference row cannot be compared directly with Table 3.

**Evidence Anchors:**
- **Location:** Section 4, metric definition (`text`, file `parsed/paper.md`)
> over all classes, including background.
- **Location:** Section 4.1, adapted classifier output (`text`, file `parsed/paper.md`)
> We append a 1 × 1 convolution with channel dimension 21
- **Location:** Section 6.1, Table 8 caption (`table`, file `parsed/paper.md`)
> mean intersection over union metric excluding background. The
- **Location:** Section 6.1, Table 8 caption (`table`, file `parsed/paper.md`)
> architecture and optimization are fixed to those of FCN-32s (Reference)
- **Location:** Section 4.3, Table 3 FCN-32s row (`table`, file `parsed/paper.md`)
> 63.6
- **Location:** Section 6.1, Table 8 Reference row (`table`, file `parsed/paper.md`)
> 84.8

**Math / Logic Trace:**

Including-background mean: 21 classes x 63.6 = 1335.6 total points. Excluding-background mean: 20 foreground classes x 84.8 = 1696.0 total points. Implied background score = 1335.6 - 1696.0 = -360.4, impossible for an intersection-over-union percentage that lies between 0 and 100. Equivalently, even with a background score of 0, the including-background mean would have to be at least 1696.0/21 = 80.7619, not the reported 63.6. Hence the Table 8 Reference number cannot describe the same predictions scored only by dropping background.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 3 gives FCN-32s at 63.6 mean IU, where Section 4 says the mean is taken over all classes including background (21 classes, including the 21st output channel added for PASCAL). Table 8 says its scores exclude background (20 foreground classes) and describes its Reference row as FCN-32s with the same architecture and optimization, yet lists 84.8. Excluding one class cannot do that: a 20-class foreground average of 84.8 already totals 1696 points, more than the 1335.6 points implied by a 21-class average of 63.6, which would force the background class score to be negative. Table 8 must therefore rest on a different evaluation set or scoring rule that the caption and Section 6.1 text do not disclose, so its Reference row cannot be compared directly with Table 3.
  - **Anchor (Section 4, metric definition, `text`, `parsed/paper.md`):**
    > over all classes, including background.
  - **Anchor (Section 4.1, adapted classifier output, `text`, `parsed/paper.md`):**
    > We append a 1 × 1 convolution with channel dimension 21
  - **Anchor (Section 6.1, Table 8 caption, `table`, `parsed/paper.md`):**
    > mean intersection over union metric excluding background. The
  - **Anchor (Section 6.1, Table 8 caption, `table`, `parsed/paper.md`):**
    > architecture and optimization are fixed to those of FCN-32s (Reference)
  - **Anchor (Section 4.3, Table 3 FCN-32s row, `table`, `parsed/paper.md`):**
    > 63.6
  - **Anchor (Section 6.1, Table 8 Reference row, `table`, `parsed/paper.md`):**
    > 84.8
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified and no defense found in Section 6.1, the Table 8 caption, footnotes, or tables. Table 3 FCN-32s is 63.6 mean IU over all 21 classes including background, while Table 8 Reference is described as FCN-32s architecture/optimization fixed but scored excluding background at 84.8 over 20 foreground classes. That implies 21*63.6=1335.6 total points versus 20*84.8=1696.0 foreground points and an implied background IU of -360.4, impossible for IU in [0,100]; equivalently the including-background mean would have to be at least 80.76 even if background IU were 0. The paper nowhere discloses a different evaluation set or scoring rule for Table 8, so the Reference row cannot be reconciled with, or directly compared to, Table 3 as presented.
  - **Anchor (Section 4, metric definition, `text`, `parsed/paper.md`):**
    > over all classes, including background.
  - **Anchor (Section 4.1, adapted classifier output, `text`, `parsed/paper.md`):**
    > We append a 1 × 1 convolution with channel dimension 21
  - **Anchor (Section 6.1, Table 8 caption, `table`, `parsed/paper.md`):**
    > mean intersection over union metric excluding background. The
  - **Anchor (Section 6.1, Table 8 caption, `table`, `parsed/paper.md`):**
    > architecture and optimization are fixed to those of FCN-32s (Reference)
  - **Anchor (Section 4.3, Table 3 FCN-32s row, `table`, `parsed/paper.md`):**
    > 63.6
  - **Anchor (Section 6.1, Table 8 Reference row, `table`, `parsed/paper.md`):**
    > 84.8

### [HIGH] NYUDv2 evaluated only with the coarse FCN-32s, despite overview claiming the skip architecture on each dataset (`tkt_d9135ccdf9b1`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `meta_reviewer` / `muse-ember-1.1-max`

**Summary:** The opening of Section 5 says the FCN skip architecture is evaluated on each dataset and that all experiments follow the same network architecture. For NYUDv2, however, the paragraph and Table 5 report only FCN-32s variants (RGB, RGB-D, HHA and late-fusion RGB-HHA); there is no FCN-16s or FCN-8s row. The NYUDv2 numbers themselves (RGB-HHA 33.3 mean IU versus Gupta et al. 28.6) are transparently labelled, so the flaw is not arithmetic: it is that the cross-dataset generalisation framing attributes the NYUDv2 result to the skip architecture and to a common architecture, when that dataset only tests the coarse single-stream model with late fusion.

**Evidence Anchors:**
- **Location:** Section 5 RESULTS, opening paragraph (`text`, file `parsed/paper.md`)
> architecture on each of these datasets, and then extend it
- **Location:** Section 5 RESULTS, opening paragraph (`text`, file `parsed/paper.md`)
> All experiments follow the same network architecture and
- **Location:** Section 5 RESULTS, NYUDv2 paragraph (`text`, file `parsed/paper.md`)
> we train our unmodified coarse model (FCN-32s) on RGB
- **Location:** Table 5 caption (`table`, file `parsed/paper.md`)
> Results on NYUDv2. RGB-D is early-fusion of the RGB and depth
- **Location:** Table 5, NYUDv2 late-fusion row (`table`, file `parsed/paper.md`)
> FCN-32s RGB-HHA

**Math / Logic Trace:**

Overview logic: skip architecture on each dataset + same architecture for all experiments. Table 5 NYUDv2 rows extracted in the script are FCN-32s RGB, FCN-32s RGB-D, FCN-32s HHA and FCN-32s RGB-HHA. Count of 16s/8s skip rows is 0 and all rows start with FCN-32s, so NYUDv2 does not evaluate the finer skip architecture. The 33.3 versus 28.6 mean IU comparison remains a coarse-model late-fusion result, not evidence for the skip architecture on NYUDv2.

**Deliberation Transcript (R1–R4):**
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED_BY_META`
  - **Rationale:** The opening of Section 5 says the FCN skip architecture is evaluated on each dataset and that all experiments follow the same network architecture. For NYUDv2, however, the paragraph and Table 5 report only FCN-32s variants (RGB, RGB-D, HHA and late-fusion RGB-HHA); there is no FCN-16s or FCN-8s row. The NYUDv2 numbers themselves (RGB-HHA 33.3 mean IU versus Gupta et al. 28.6) are transparently labelled, so the flaw is not arithmetic: it is that the cross-dataset generalisation framing attributes the NYUDv2 result to the skip architecture and to a common architecture, when that dataset only tests the coarse single-stream model with late fusion.
  - **Anchor (Section 5 RESULTS, opening paragraph, `text`, `parsed/paper.md`):**
    > architecture on each of these datasets, and then extend it
  - **Anchor (Section 5 RESULTS, opening paragraph, `text`, `parsed/paper.md`):**
    > All experiments follow the same network architecture and
  - **Anchor (Section 5 RESULTS, NYUDv2 paragraph, `text`, `parsed/paper.md`):**
    > we train our unmodified coarse model (FCN-32s) on RGB
  - **Anchor (Table 5 caption, `table`, `parsed/paper.md`):**
    > Results on NYUDv2. RGB-D is early-fusion of the RGB and depth
  - **Anchor (Table 5, NYUDv2 late-fusion row, `table`, `parsed/paper.md`):**
    > FCN-32s RGB-HHA
- **R3 — `reviewer` (muse-ember-1.1-max):** `PROPOSED_BY_META` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in Section 5 and Table 5. The opening paragraph says the FCN skip architecture is evaluated on each dataset and that all experiments follow the same network architecture, but the NYUDv2 paragraph says the authors train their unmodified coarse model (FCN-32s) and Table 5 lists only FCN-32s RGB, FCN-32s RGB-D, FCN-32s HHA and FCN-32s RGB-HHA, with no FCN-16s or FCN-8s row. The recomputation in the verification command confirms 0 skip-architecture rows and that all NYUDv2 rows are FCN-32s; the late-fusion 33.3 versus Gupta et al. 28.6 mean IU (16.4% relative) remains a coarse-model late-fusion result, not evidence that the skip architecture generalises to NYUDv2. I searched for a defense in the NYUDv2 text/Table 5 and found none; Table 7's FCN-16s/FCN-8s rows on PASCAL-Context only underscore that NYUDv2 omits them. Agree CONSENSUS_FLAW.
  - **Anchor (Section 5 RESULTS, opening paragraph, `text`, `parsed/paper.md`):**
    > architecture on each of these datasets, and then extend it
  - **Anchor (Section 5 RESULTS, opening paragraph, `text`, `parsed/paper.md`):**
    > All experiments follow the same network architecture and
  - **Anchor (Section 5 RESULTS, NYUDv2 paragraph, `text`, `parsed/paper.md`):**
    > we train our unmodified coarse model (FCN-32s) on RGB
  - **Anchor (Table 5 caption, `table`, `parsed/paper.md`):**
    > Results on NYUDv2. RGB-D is early-fusion of the RGB and depth
  - **Anchor (Table 5, NYUDv2 late-fusion row, `table`, `parsed/paper.md`):**
    > FCN-32s RGB-HHA
  - **Anchor (Table 5, NYUDv2 early-fusion row, `table`, `parsed/paper.md`):**
    > FCN-32s RGB-D
  - **Verification Command (`analysis`):** `python3 -c 'models=["FCN-32s RGB","FCN-32s RGB-D","FCN-32s HHA","FCN-32s RGB-HHA"]; skip=[m for m in models if "16s" in m or "8s" in m]; print("NYUDv2 models in Table 5:", models); print("NYUDv2 skip-architecture (16s/8s) rows:", len(skip)); print("All NYUDv2 rows are FCN-32s:", all(m.startswith("FCN-32s") for m in models)); print(f"Late-fusion relative gain over Gupta (33.3 vs 28.6): {(33.3-28.6)/28.6*100:.1f}%")'` (exit `0` — NYUDv2 models in Table 5: ['FCN-32s RGB', 'FCN-32s RGB-D', 'FCN-32s HHA', 'FCN-32s RGB-HHA']; NYUDv2 skip-architecture (16s/8s) rows: 0; All NYUDv2 rows are FCN-32s: True; Late-fusion relative gain over Gupta (33.3 vs 28.6): 16.4%)

### [HIGH] SIFT Flow joint-model equivalence and speed claim has no independent-net comparison in the paper (`tkt_0d50320ba8b4`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `meta_reviewer` / `muse-ember-1.1-max`

**Summary:** The SIFT Flow paragraph states that the joint two-headed net performs as well on both semantic and geometric tasks as two independently trained nets and is essentially as fast as each independent net, then says Table 6 shows better performance on both tasks. The paper displays no independent-net scores or timings for SIFT Flow: the only FCN row in Table 6 is the joint FCN-8s. Comparator coverage is also sparse, with no prior mean IU rows and only one prior geometric-accuracy row (90.8 versus FCN-8s 94.6). The pixel-accuracy advantage over the best prior reported row (85.9 versus 78.6) is supported, but the equivalence/speed claim and the broad both-tasks superiority framing are not demonstrated by the evidence shown.

**Evidence Anchors:**
- **Location:** Section 5 RESULTS, SIFT Flow paragraph (`text`, file `parsed/paper.md`)
> well on both tasks as two independently trained nets, while
- **Location:** Section 5 RESULTS, SIFT Flow paragraph (`text`, file `parsed/paper.md`)
> learning and inference are essentially as fast as each independent net by itself. The results in Table 6, computed on
- **Location:** Section 5 RESULTS, final sentence of SIFT Flow paragraph (`text`, file `parsed/paper.md`)
> show better performance on both tasks.
- **Location:** Table 6 caption (`table`, file `parsed/paper.md`)
> Results on SIFT Flow6 with semantics (center) and geometry (right).

**Math / Logic Trace:**

Hardcoded Table 6 prior reported values: pixel accuracy has 6 prior rows [76.7, 75.6, 78.6, 72.3, 78.5, 77.7], mean IU has 0 prior rows, geometric accuracy has 1 prior row [90.8]. The script prints counts 6, 0 and 1, and advantages 85.9-78.6=7.3 points for pixel accuracy and 94.6-90.8=3.8 points for geometry. No independent-net semantic/geometric scores or times are displayed anywhere in the SIFT Flow evidence, so equality with independently trained nets and essentially equal speed cannot be verified from the single joint FCN-8s row.

**Deliberation Transcript (R1–R4):**
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED_BY_META`
  - **Rationale:** The SIFT Flow paragraph states that the joint two-headed net performs as well on both semantic and geometric tasks as two independently trained nets and is essentially as fast as each independent net, then says Table 6 shows better performance on both tasks. The paper displays no independent-net scores or timings for SIFT Flow: the only FCN row in Table 6 is the joint FCN-8s. Comparator coverage is also sparse, with no prior mean IU rows and only one prior geometric-accuracy row (90.8 versus FCN-8s 94.6). The pixel-accuracy advantage over the best prior reported row (85.9 versus 78.6) is supported, but the equivalence/speed claim and the broad both-tasks superiority framing are not demonstrated by the evidence shown.
  - **Anchor (Section 5 RESULTS, SIFT Flow paragraph, `text`, `parsed/paper.md`):**
    > well on both tasks as two independently trained nets, while
  - **Anchor (Section 5 RESULTS, SIFT Flow paragraph, `text`, `parsed/paper.md`):**
    > learning and inference are essentially as fast as each independent net by itself. The results in Table 6, computed on
  - **Anchor (Section 5 RESULTS, final sentence of SIFT Flow paragraph, `text`, `parsed/paper.md`):**
    > show better performance on both tasks.
  - **Anchor (Table 6 caption, `table`, `parsed/paper.md`):**
    > Results on SIFT Flow6 with semantics (center) and geometry (right).
- **R3 — `reviewer` (muse-ember-1.1-max):** `PROPOSED_BY_META` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in the SIFT Flow paragraph and Table 6. The text claims the two-headed joint net performs as well on both tasks as two independently trained nets while learning and inference are essentially as fast as each independent net by itself, and that Table 6 shows better performance on both tasks. Table 6 contains only one FCN row, the joint FCN-8s, and displays no independent-net scores or timings, so equivalence and speed cannot be checked from the evidence shown. Comparator coverage is also sparse: the verification command hardcodes Table 6's reported prior values (pixel accuracy [76.7, 75.6, 78.6, 72.3, 78.5, 77.7], mean IU [], geometric [90.8]) and prints 6 prior pixel rows, 0 prior mean-IU rows and 1 prior geometric row, with supported advantages of only 85.9-78.6=7.3 pixel points and 94.6-90.8=3.8 geometric points versus the sole prior geometric row. The pixel-accuracy advantage is supported, but the joint-vs-independent equivalence/speed claim and broad both-tasks superiority framing are not demonstrated. Agree CONSENSUS_FLAW.
  - **Anchor (Section 5 RESULTS, SIFT Flow paragraph, `text`, `parsed/paper.md`):**
    > well on both tasks as two independently trained nets, while
  - **Anchor (Section 5 RESULTS, SIFT Flow paragraph, `text`, `parsed/paper.md`):**
    > learning and inference are essentially as fast as each independent net by itself. The results in Table 6, computed on
  - **Anchor (Section 5 RESULTS, final sentence of SIFT Flow paragraph, `text`, `parsed/paper.md`):**
    > show better performance on both tasks.
  - **Anchor (Table 6 caption, `table`, `parsed/paper.md`):**
    > Results on SIFT Flow6 with semantics (center) and geometry (right).
  - **Anchor (Section 5 RESULTS, SIFT Flow paragraph, `text`, `parsed/paper.md`):**
    > We learn a two-headed version of FCN-32/16/8s with semantic and
  - **Verification Command (`analysis`):** `python3 -c 'prior_pixel=[76.7,75.6,78.6,72.3,78.5,77.7]; prior_mean_iu=[]; prior_geom=[90.8]; print("prior pixel-accuracy rows reported:", len(prior_pixel)); print("prior mean-IU rows reported:", len(prior_mean_iu)); print("prior geometric-accuracy rows reported:", len(prior_geom)); print(f"FCN-8s pixel advantage over best prior pixel row (78.6): {85.9-max(prior_pixel):.1f} points"); print(f"FCN-8s geometric advantage over sole prior geometric row (90.8): {94.6-prior_geom[0]:.1f} points"); print("independent-net semantic/geometric scores reported for SIFT Flow equivalence claim: 0")'` (exit `0` — prior pixel-accuracy rows reported: 6; prior mean-IU rows reported: 0; prior geometric-accuracy rows reported: 1; FCN-8s pixel advantage over best prior pixel row (78.6): 7.3 points; FCN-8s geometric advantage over sole prior geometric row (90.8): 3.8 points; independent-net semantic/geometric scores reported for SIFT Flow equivalence claim: 0)

### [LOW] Momentum equivalence value is rounded past the point where it changes meaning (`tkt_460e1235dde9`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 6.2 derives that momentum and batch size match when p^(1/k) = p'^(1/k'), then says momentum 0.9 with batch size 20 is approximately equivalent to momentum 0.9^(1/20) (about 0.99) with batch size one, the heavy setting used in Table 2. The exact value is 0.994746, and at momentum values this close to 1, rounding to 0.99 is not harmless: the effective averaging history 1/(1-p) images is 200 images for batch size 20 at momentum 0.9 and 190.3 images for the exact batch-size-one equivalent, but only 100 images at momentum 0.99. At a lag of 200 examples the intended weight is 0.3487, whereas 0.99 gives 0.1340. The empirical heavy-learning result still stands as a comparison of that specific setting, but the stated theoretical equivalence does not hold for the value actually used.

**Evidence Anchors:**
- **Location:** Section 6.2, momentum and batch size equivalence (`text`, file `parsed/paper.md`)
> size k′ if p(1/k) = p′(1/k′). Note that this is not an exact
- **Location:** Section 6.2, worked momentum example (`text`, file `parsed/paper.md`)
> approximately equivalent training regime uses momentum
- **Location:** Section 6.2, worked momentum example (`text`, file `parsed/paper.md`)
> 0.9(1/20) ≈0.99 and a batch size of one, resulting in online
- **Location:** Section 4.2, Table 2 heavy-learning row (`table`, file `parsed/paper.md`)
> FCN-heavy

**Math / Logic Trace:**

Exact equivalent momentum for batch size one: 0.9^(1/20) = 0.994746. Effective history 1/(1-p) in images: batch 20 at p=0.9 gives 20/(1-0.9)=200.0; exact equivalent at batch 1 gives 1/(1-0.994746)=190.3; the used value 0.99 at batch 1 gives 1/(1-0.99)=100.0. Weight at 200-example lag: batch 20 gives 0.9^10=0.3487, exact equivalent gives 0.994746^200=0.3487, used 0.99 gives 0.99^200=0.1340.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 6.2 derives that momentum and batch size match when p^(1/k) = p'^(1/k'), then says momentum 0.9 with batch size 20 is approximately equivalent to momentum 0.9^(1/20) (about 0.99) with batch size one, the heavy setting used in Table 2. The exact value is 0.994746, and at momentum values this close to 1, rounding to 0.99 is not harmless: the effective averaging history 1/(1-p) images is 200 images for batch size 20 at momentum 0.9 and 190.3 images for the exact batch-size-one equivalent, but only 100 images at momentum 0.99. At a lag of 200 examples the intended weight is 0.3487, whereas 0.99 gives 0.1340. The empirical heavy-learning result still stands as a comparison of that specific setting, but the stated theoretical equivalence does not hold for the value actually used.
  - **Anchor (Section 6.2, momentum and batch size equivalence, `text`, `parsed/paper.md`):**
    > size k′ if p(1/k) = p′(1/k′). Note that this is not an exact
  - **Anchor (Section 6.2, worked momentum example, `text`, `parsed/paper.md`):**
    > approximately equivalent training regime uses momentum
  - **Anchor (Section 6.2, worked momentum example, `text`, `parsed/paper.md`):**
    > 0.9(1/20) ≈0.99 and a batch size of one, resulting in online
  - **Anchor (Section 4.2, Table 2 heavy-learning row, `table`, `parsed/paper.md`):**
    > FCN-heavy
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed: 0.9^(1/20)=0.994746, not functionally 0.99. The 1/(1-p) effective history is 200.0 images for batch 20 at momentum 0.9 and 190.3 images for the exact batch-size-one equivalent, but only 100.0 images at the used 0.99; the weight at a 200-example lag is 0.3487 for the intended/exact regimes versus 0.1340 at 0.99. The authors' generic 'not an exact equivalence' caveat addresses update frequency, but does not cure this specific rounding: near momentum 1, rounding 0.994746 to 0.99 roughly halves the averaging horizon, so the stated equivalence to the Table 2 heavy setting (batch 1, momentum 0.99) does not hold quantitatively. This is a minor flaw only; the empirical heavy-learning comparison for its actual setting is unaffected.
  - **Anchor (Section 6.2, momentum and batch size equivalence, `text`, `parsed/paper.md`):**
    > size k′ if p(1/k) = p′(1/k′). Note that this is not an exact
  - **Anchor (Section 6.2, worked momentum example, `text`, `parsed/paper.md`):**
    > approximately equivalent training regime uses momentum
  - **Anchor (Section 6.2, worked momentum example, `text`, `parsed/paper.md`):**
    > 0.9(1/20) ≈0.99 and a batch size of one, resulting in online
  - **Anchor (Section 4.2, Table 2 heavy-learning row, `table`, `parsed/paper.md`):**
    > FCN-heavy


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
