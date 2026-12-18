# Audit Report: HoVer-Net: Simultaneous Segmentation and Classification of Nuclei in Multi-Tissue Histology Images

## Executive Summary

- **Paper ID:** `arxiv_1812_06499_e4dc785bec`
- **Status:** `in_review`
- **Authors:** Simon Graham, Quoc Dang Vu, Shan E Ahmed Raza, Ayesha Azam, Yee Wah Tsang, Jin Tae Kwak, Nasir Rajpoot
- **Year:** 2018
- **Venue:** Medical Image Analysis
- **Discipline:** Physical Sciences
- **DOI:** `10.1016/j.media.2019.101563`
- **arXiv ID:** `1812.06499`
- **Paper Type:** `methodological`
- **Identification Strategy:** No causal identification strategy; supervised deep-learning method development and benchmark evaluation with held-out train/test splits and cross-dataset generalisation tests (trained on one dataset, tested on unseen organs/centres), comparing HoVer-Net against re-implemented and published competing methods using DICE, AJI, PQ (=DQ x SQ) and classification F1 metrics
- **Generated At:** 2026-12-18 02:44:28 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 6 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 2 |
| Total Tickets | 8 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Comparative Analysis of Segmentation Methods; Table 3 (table_3)] (Tables: table_3): HoVer-Net achieves state-of-the-art nuclear instance segmentation compared to competing methods on Kumar, CoNSeP and CPM-17, with the highest PQ on all three datasets in Table 3.
  > Therefore, HoVer-Net achieves state-of-the art performance for nuclear instance segmentation compared to all competing methods on multiple datasets that consist of a variety of different tissue types.
- **`C2`** [Generalisation Study; Table 4 (table_4)] (Tables: table_4): When trained only on Kumar-Train, HoVer-Net generalises successfully to unseen organs, centres and difficult samples, achieving the highest PQ on Combined CPM, TNBC and all CoNSeP in the generalisation study.
  > We observe that our proposed model is able to successfully generalise to unseen data in all three cases.
- **`C3`** [Comparative Analysis of Classification Methods; Table 5 (table_5)] (Tables: table_5): HoVer-Net performs simultaneous nuclear instance segmentation and classification better than Micro-Net, Mask-RCNN, DIST and SC-CNN on CoNSeP and CRCHisto, with the best classification F1 for epithelial, inflammatory and spindle-shaped nuclei and a non-zero score for the rare miscellaneous class.
  > our approach achieves the best F$_1$ score for epithelial, inflammatory and spindle classes.
- **`C4`** [Appendix A Ablation Studies - Loss Terms; Table 6 (table_6)] (Tables: table_6): The proposed multi-term loss (adding HoVer gradient MSE loss Lb and Dice loss Ld to the standard MSE/BCE losses) improves all segmentation performance measures over the standard loss on Kumar and CoNSeP.
  > we observe an increase in all performance measures for our proposed multi-term loss strategy.
- **`C5`** [Appendix A Ablation Studies - Post Processing and Classification Branch; Tables 7 and 8 (table_7, table_8)] (Tables: table_7, table_8): Both the Sobel-based post-processing (Sobel energy and Sobel markers) and the dedicated nuclear classification (NC) branch improve HoVer-Net performance over the alternatives tested in ablations.
  > utilising a separate branch devoted to the task of nuclear classification leads to an improved overall performance of simultaneous nuclear instance segmentation and classification in both the CoNSeP and CRCHisto datasets.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 6)

### [HIGH] Table 6 AJI/DQ/SQ/PQ values are cyclically mislabelled (`tkt_4565c2fe1720`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Table 6 (Appendix A loss ablation), the printed PQ score is 0.145 to 0.160 higher than the detection score multiplied by the segmentation score for every row, even though the paper defines PQ as that product. The five numbers in each Proposed Loss row are exactly the same five numbers as the correctly labelled HoVer-Net row in Table 3 and the Sobel/Sobel row in Table 7, but rotated among the AJI, DQ, SQ and PQ columns. Rotating them back makes PQ match DQ times SQ within 0.003, as in the other tables. As printed, the SQ gain looks like +0.016 on Kumar and +0.015 on CoNSeP and is called a significant boost; after correction the SQ gains are only +0.002 and +0.004, while the +0.016/+0.015 gains belong to PQ. The direction of the loss comparison (all scores rise) survives relabelling, so this distorts rather than wholly reverses the loss claim.

**Evidence Anchors:**
- **Location:** Appendix A, Table 6 (loss ablation), Proposed Loss row (`table`, file `parsed/paper.md`)
> | Proposed Loss | 0.826 | 0.770 | 0.773 | 0.597 | 0.618 | 0.853 | 0.702 | 0.778 | 0.547 | 0.571 |
- **Location:** Appendix A, Table 6 (loss ablation), Standard Loss row (`table`, file `parsed/paper.md`)
> | Standard Loss | 0.823 | 0.750 | 0.771 | 0.581 | 0.608 | 0.846 | 0.685 | 0.774 | 0.532 | 0.557 |
- **Location:** Table 7 (post-processing ablation), Sobel/Sobel row (`table`, file `parsed/paper.md`)
> | Sobel | Sobel | 0.826 | 0.618 | 0.770 | 0.773 | 0.597 | 0.853 | 0.571 | 0.702 | 0.778 | 0.547 |
- **Location:** Table 3 (main segmentation benchmark), HoVer-Net row (`table`, file `parsed/paper.md`)
> | HoVer-Net | 0.826 | 0.618 | 0.770 | 0.773 | 0.597 | 0.853 | 0.571 | 0.702 | 0.778 | 0.547 | 0.869 | 0.705 | 0.854 | 0.814 | 0.697 |
- **Location:** Appendix A, Ablation Studies, Loss Terms paragraph (`appendix`, file `parsed/paper.md`)
> In particular, there is a significant boost in the SQ for both Kumar and CoNSeP, which suggests that our proposed loss function $L_b$ is necessary to precisely determine where nuclei should be split.
- **Location:** Evaluation Metrics, Panoptic Quality definition (PQ = DQ x SQ) (`text`, file `parsed/paper.md`)
> \underbrace{\frac{|TP|}{|TP|+\frac{1}{2}|FP|+\frac{1}{2}|FN|}}_{Detection Quality(DQ)}

**Math / Logic Trace:**

Paper defines PQ = DQ x SQ. Table 6 as printed: Kumar Standard 0.771*0.581=0.447951 vs PQ 0.608 (gap 0.160049); Kumar Proposed 0.773*0.597=0.461481 vs 0.618 (gap 0.156519); CoNSeP Standard 0.774*0.532=0.411768 vs 0.557 (gap 0.145232); CoNSeP Proposed 0.778*0.547=0.425566 vs 0.571 (gap 0.145434). Table 7 and Table 3 have gaps of at most about 0.003 for the same product, consistent with rounding/per-image averaging. Rotating Table 6 values back (true AJI = printed PQ, true DQ = printed AJI, true SQ = printed DQ, true PQ = printed SQ) gives gaps 0.002750, 0.001790, 0.001810 and 0.000844, and makes the Proposed rows identical to Table 3 HoVer-Net and Table 7 Sobel/Sobel. Corrected SQ gains are 0.771->0.773 (+0.002) and 0.774->0.778 (+0.004), not the printed +0.016/+0.015.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 6 (Appendix A loss ablation), the printed PQ score is 0.145 to 0.160 higher than the detection score multiplied by the segmentation score for every row, even though the paper defines PQ as that product. The five numbers in each Proposed Loss row are exactly the same five numbers as the correctly labelled HoVer-Net row in Table 3 and the Sobel/Sobel row in Table 7, but rotated among the AJI, DQ, SQ and PQ columns. Rotating them back makes PQ match DQ times SQ within 0.003, as in the other tables. As printed, the SQ gain looks like +0.016 on Kumar and +0.015 on CoNSeP and is called a significant boost; after correction the SQ gains are only +0.002 and +0.004, while the +0.016/+0.015 gains belong to PQ. The direction of the loss comparison (all scores rise) survives relabelling, so this distorts rather than wholly reverses the loss claim.
  - **Anchor (Appendix A, Table 6 (loss ablation), Proposed Loss row, `table`, `parsed/paper.md`):**
    > | Proposed Loss | 0.826 | 0.770 | 0.773 | 0.597 | 0.618 | 0.853 | 0.702 | 0.778 | 0.547 | 0.571 |
  - **Anchor (Appendix A, Table 6 (loss ablation), Standard Loss row, `table`, `parsed/paper.md`):**
    > | Standard Loss | 0.823 | 0.750 | 0.771 | 0.581 | 0.608 | 0.846 | 0.685 | 0.774 | 0.532 | 0.557 |
  - **Anchor (Table 7 (post-processing ablation), Sobel/Sobel row, `table`, `parsed/paper.md`):**
    > | Sobel | Sobel | 0.826 | 0.618 | 0.770 | 0.773 | 0.597 | 0.853 | 0.571 | 0.702 | 0.778 | 0.547 |
  - **Anchor (Table 3 (main segmentation benchmark), HoVer-Net row, `table`, `parsed/paper.md`):**
    > | HoVer-Net | 0.826 | 0.618 | 0.770 | 0.773 | 0.597 | 0.853 | 0.571 | 0.702 | 0.778 | 0.547 | 0.869 | 0.705 | 0.854 | 0.814 | 0.697 |
  - **Anchor (Appendix A, Ablation Studies, Loss Terms paragraph, `appendix`, `parsed/paper.md`):**
    > In particular, there is a significant boost in the SQ for both Kumar and CoNSeP, which suggests that our proposed loss function $L_b$ is necessary to precisely determine where nuclei should be split.
  - **Anchor (Evaluation Metrics, Panoptic Quality definition (PQ = DQ x SQ), `text`, `parsed/paper.md`):**
    > \underbrace{\frac{|TP|}{|TP|+\frac{1}{2}|FP|+\frac{1}{2}|FN|}}_{Detection Quality(DQ)}
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. As printed in Table 6, PQ exceeds DQ*SQ by 0.145-0.160 in all four rows, and printed PQ even exceeds printed SQ itself. The paper's per-image averaging cannot explain this: for each image PQ = DQ*SQ <= SQ because DQ <= 1, so mean PQ cannot exceed mean SQ. Rotating AJI/DQ/SQ/PQ back makes the Proposed rows numerically identical to the HoVer-Net row in Table 3 and the Sobel/Sobel row in Table 7 for both Kumar and CoNSeP, and restores PQ=DQ*SQ to within 0.003, the same gap seen in Table 7. The corrected SQ gains are only +0.002 (Kumar) and +0.004 (CoNSeP), not the printed +0.016/+0.015 described as a significant SQ boost. No footnote, appendix text, or alternative definition in the paper defends the printed labelling.
  - **Anchor (Appendix A, Table 6 (loss ablation), Proposed Loss row, `table`, `parsed/paper.md`):**
    > | Proposed Loss | 0.826 | 0.770 | 0.773 | 0.597 | 0.618 | 0.853 | 0.702 | 0.778 | 0.547 | 0.571 |
  - **Anchor (Appendix A, Table 6 (loss ablation), Standard Loss row, `table`, `parsed/paper.md`):**
    > | Standard Loss | 0.823 | 0.750 | 0.771 | 0.581 | 0.608 | 0.846 | 0.685 | 0.774 | 0.532 | 0.557 |
  - **Anchor (Table 7 (post-processing ablation), Sobel/Sobel row, `table`, `parsed/paper.md`):**
    > | Sobel | Sobel | 0.826 | 0.618 | 0.770 | 0.773 | 0.597 | 0.853 | 0.571 | 0.702 | 0.778 | 0.547 |
  - **Anchor (Table 3 (main segmentation benchmark), HoVer-Net row, `table`, `parsed/paper.md`):**
    > | HoVer-Net | 0.826 | 0.618 | 0.770 | 0.773 | 0.597 | 0.853 | 0.571 | 0.702 | 0.778 | 0.547 | 0.869 | 0.705 | 0.854 | 0.814 | 0.697 |
  - **Anchor (Appendix A, Ablation Studies, Loss Terms paragraph, `appendix`, `parsed/paper.md`):**
    > In particular, there is a significant boost in the SQ for both Kumar and CoNSeP, which suggests that our proposed loss function $L_b$ is necessary to precisely determine where nuclei should be split.
  - **Anchor (Evaluation Metrics, Panoptic Quality definition (PQ = DQ x SQ), `text`, `parsed/paper.md`):**
    > \underbrace{\frac{|TP|}{|TP|+\frac{1}{2}|FP|+\frac{1}{2}|FN|}}_{Detection Quality(DQ)}
  - **Anchor (Evaluation Metrics, per-image averaging statement, `text`, `parsed/paper.md`):**
    > Throughout this study, these metrics are calculated for each image and the average of all images are reported as final values for each dataset.

### [HIGH] Printed per-class classification formula contradicts the reported classification scores (`tkt_d0e69739ea42`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The methods section defines each per-type classification score so that its numerator adds correctly classified nuclei of that type and correctly classified nuclei of all other types, and its denominator adds all incorrectly classified nuclei. In plain terms, that numerator counts every correctly classified nucleus regardless of type, so a rare type would receive credit for getting common types right and its score could not fall to zero while other types are classified well. Yet the classification table reports 0.000 for DIST on miscellaneous nuclei on CoNSeP, alongside 0.617 for epithelial nuclei and a detection score of 0.712 for DIST. A conservative calculation from those reported numbers gives a minimum miscellaneous score of 0.4386 under the printed definition, not 0.000. The table must therefore have been produced with a different calculation from the one printed, or the printed definitions are wrong; readers cannot reproduce the per-class scores in Table 5 from the stated formula, and the miscellaneous-class comparison cannot be interpreted using that formula.

**Evidence Anchors:**
- **Location:** Nuclear Classification Evaluation section, definition of the per-type score (`text`)
> correctly classified instances of type $t$ (TP$_c$), correctly classified instances of types other than type $t$ (TN$_c$), incorrectly classified instances of type $t$ (FP$_c$) and incorrectly classified instances of types other than type $t$ (FN$_c$)
- **Location:** Nuclear Classification Evaluation section, weights in the per-type score (`text`)
> where we use $\alpha_0=\alpha_1=2$ and $\alpha_2=\alpha_3=1$ to give more emphasis to nuclear type classification.
- **Location:** Table 5, DIST row (CoNSeP detection, epithelial and miscellaneous scores) (`table`)
> | DIST \cite{naylor2018segmentation} | 0.372 | 0.712 | 0.617 | 0.534 | 0.505 | 0.000 | 0.616 | 0.464 | 0.514 | 0.275 | 0.000 |
- **Location:** Table 5 caption (`table`)
> F$_c^e$, F$_c^i$, F$_c^s$ and F$_c^m$ denote the F$_1$ classification score for the epithelial, inflammatory, spindle-shaped and miscellaneous classes respectively.

**Math / Logic Trace:**

Let Ac be all correctly classified correctly-detected nuclei and Bc all incorrectly classified correctly-detected nuclei, so Ac+Bc is the total number of correctly detected nuclei. Under the printed definitions, for any type t, TPc+TNc is the correctly classified nuclei of type t plus the correctly classified nuclei of other types, i.e. Ac, and FPc+FNc is the incorrectly classified nuclei of type t plus those of other types, i.e. Bc. With the printed weights (2,2,1,1) the per-type score is therefore 2*Ac / (2*Ac+2*Bc+FPd_t+FNd_t) = 2*Ac / (2*(Ac+Bc)+FPd_t+FNd_t); only the per-type detection-error terms can differ by type. For DIST on CoNSeP, Table 5 reports detection score 0.712, epithelial score 0.617 and miscellaneous score 0.000. Normalising correctly detected nuclei to 1, the detection score implies total FPd+FNd is at most 2/0.7115-2 = 0.8110 after allowing for rounding. The epithelial denominator is at least 2, so Ac is at least 0.6165. Per-type detection errors are subsets of the total detection errors, so the miscellaneous denominator is at most 2.8110 and the miscellaneous score under the printed definition is at least 2*0.6165/2.8110 = 0.4386, far above the largest value (0.0005) that rounds to the reported 0.000. The printed formula and definitions therefore cannot have produced the reported per-class scores.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The methods section defines each per-type classification score so that its numerator adds correctly classified nuclei of that type and correctly classified nuclei of all other types, and its denominator adds all incorrectly classified nuclei. In plain terms, that numerator counts every correctly classified nucleus regardless of type, so a rare type would receive credit for getting common types right and its score could not fall to zero while other types are classified well. Yet the classification table reports 0.000 for DIST on miscellaneous nuclei on CoNSeP, alongside 0.617 for epithelial nuclei and a detection score of 0.712 for DIST. A conservative calculation from those reported numbers gives a minimum miscellaneous score of 0.4386 under the printed definition, not 0.000. The table must therefore have been produced with a different calculation from the one printed, or the printed definitions are wrong; readers cannot reproduce the per-class scores in Table 5 from the stated formula, and the miscellaneous-class comparison cannot be interpreted using that formula.
  - **Anchor (Nuclear Classification Evaluation section, definition of the per-type score, `text`):**
    > correctly classified instances of type $t$ (TP$_c$), correctly classified instances of types other than type $t$ (TN$_c$), incorrectly classified instances of type $t$ (FP$_c$) and incorrectly classified instances of types other than type $t$ (FN$_c$)
  - **Anchor (Nuclear Classification Evaluation section, weights in the per-type score, `text`):**
    > where we use $\alpha_0=\alpha_1=2$ and $\alpha_2=\alpha_3=1$ to give more emphasis to nuclear type classification.
  - **Anchor (Table 5, DIST row (CoNSeP detection, epithelial and miscellaneous scores), `table`):**
    > | DIST \cite{naylor2018segmentation} | 0.372 | 0.712 | 0.617 | 0.534 | 0.505 | 0.000 | 0.616 | 0.464 | 0.514 | 0.275 | 0.000 |
  - **Anchor (Table 5 caption, `table`):**
    > F$_c^e$, F$_c^i$, F$_c^s$ and F$_c^m$ denote the F$_1$ classification score for the epithelial, inflammatory, spindle-shaped and miscellaneous classes respectively.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified; no defence found in the Discussion, Appendices, footnotes or replication files (none are present). Under the printed definitions TPc+TNc is all correctly classified correctly-detected nuclei (Ac) and FPc+FNc is all incorrectly classified correctly-detected nuclei (Bc) for every type t, so with weights 2,2,1,1 the per-type score is 2Ac/(2(Ac+Bc)+FPd_t+FNd_t), differing by type only in the per-type detection-error terms. For DIST on CoNSeP, detection score 0.712 caps total detection errors (normalising correctly detected nuclei to 1) at 2/0.7115-2=0.8110 after rounding; the epithelial score 0.617 forces Ac>=0.6165 since its denominator is at least 2; per-type detection errors are subsets of the total, so the miscellaneous score must be at least 2*0.6165/2.8110=0.4386, far above the 0.0005 maximum that rounds to the reported 0.000. The printed formula therefore cannot have produced the Table 5 per-class scores, and no alternative definition appears elsewhere in the paper.
  - **Anchor (Nuclear Classification Evaluation section, definition of the per-type score, `text`):**
    > correctly classified instances of type $t$ (TP$_c$), correctly classified instances of types other than type $t$ (TN$_c$), incorrectly classified instances of type $t$ (FP$_c$) and incorrectly classified instances of types other than type $t$ (FN$_c$)
  - **Anchor (Nuclear Classification Evaluation section, weights in the per-type score, `text`):**
    > where we use $\alpha_0=\alpha_1=2$ and $\alpha_2=\alpha_3=1$ to give more emphasis to nuclear type classification.
  - **Anchor (Table 5, DIST row (CoNSeP detection, epithelial and miscellaneous scores), `table`):**
    > | DIST \cite{naylor2018segmentation} | 0.372 | 0.712 | 0.617 | 0.534 | 0.505 | 0.000 | 0.616 | 0.464 | 0.514 | 0.275 | 0.000 |
  - **Anchor (Table 5 caption, `table`):**
    > F$_c^e$, F$_c^i$, F$_c^s$ and F$_c^m$ denote the F$_1$ classification score for the epithelial, inflammatory, spindle-shaped and miscellaneous classes respectively.
  - **Verification Command (`analysis`):** `python3 -c "Fd_low=0.712-0.0005; Fc_low=0.617-0.0005; tot=2/Fd_low-2; misc=2*Fc_low/(2+tot); print(f'{misc:.4f} > 0.0005: {misc>0.0005}')"` (exit `0` — Prints 0.4386 > 0.0005: True)

### [MEDIUM] Loss ablation changes two terms at once but credits one term alone (`tkt_fbe00e08b133`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Appendix A loss experiment compares only two setups: Standard (La plus Lc) versus Proposed (adds both Lb to the HoVer branch and Ld Dice loss to the NP branch). No setup adds Lb alone or Ld alone, so the design cannot separate the effect of Lb, the effect of Ld, or their interaction. Yet the text singles out Lb, saying the SQ boost suggests Lb is necessary to determine where nuclei should be split. That specific attribution is not identified by the experiment, quite apart from the Table 6 column rotation which shrinks the corrected SQ gain to +0.002/+0.004. The bundled Proposed-versus-Standard comparison can be read as a package, but the Lb-necessity conclusion cannot.

**Evidence Anchors:**
- **Location:** Appendix A, Ablation Studies, Loss Terms paragraph (Standard setup) (`appendix`, file `parsed/paper.md`)
> First, we used mean squared error (MSE) of the horizontal and vertical distances $L_a$ as the loss function of the HoVer branch and binary cross entropy (BCE) loss $L_c$ as the loss function for the NP branch.
- **Location:** Appendix A, Ablation Studies, Loss Terms paragraph (Proposed setup adds both terms) (`appendix`, file `parsed/paper.md`)
> Next, we introduced the MSE of the horizontal and vertical gradients $L_b$ to the HoVer branch and the dice loss $L_d$ to the NP branch.
- **Location:** Appendix A, Ablation Studies, Loss Terms paragraph (attribution to Lb alone) (`appendix`, file `parsed/paper.md`)
> In particular, there is a significant boost in the SQ for both Kumar and CoNSeP, which suggests that our proposed loss function $L_b$ is necessary to precisely determine where nuclei should be split.
- **Location:** Appendix A, Ablation Studies, Loss Terms paragraph (`appendix`, file `parsed/paper.md`)
> we observe an increase in all performance measures for our proposed multi-term loss strategy.

**Math / Logic Trace:**

Let the observed Proposed-minus-Standard difference be D. With only cells (Lb,Ld)=(0,0) and (1,1) run, D = effect(Lb) + effect(Ld) + interaction. One contrast cannot identify three quantities. The design matrix with columns [intercept, Lb, Ld, Lb x Ld] is [[1,0,0,0],[1,1,1,1]], rank 2 for 4 parameters, so Lb alone is not identifiable. Missing cells (1,0) and (0,1) would be required to credit Lb necessity.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Appendix A loss experiment compares only two setups: Standard (La plus Lc) versus Proposed (adds both Lb to the HoVer branch and Ld Dice loss to the NP branch). No setup adds Lb alone or Ld alone, so the design cannot separate the effect of Lb, the effect of Ld, or their interaction. Yet the text singles out Lb, saying the SQ boost suggests Lb is necessary to determine where nuclei should be split. That specific attribution is not identified by the experiment, quite apart from the Table 6 column rotation which shrinks the corrected SQ gain to +0.002/+0.004. The bundled Proposed-versus-Standard comparison can be read as a package, but the Lb-necessity conclusion cannot.
  - **Anchor (Appendix A, Ablation Studies, Loss Terms paragraph (Standard setup), `appendix`, `parsed/paper.md`):**
    > First, we used mean squared error (MSE) of the horizontal and vertical distances $L_a$ as the loss function of the HoVer branch and binary cross entropy (BCE) loss $L_c$ as the loss function for the NP branch.
  - **Anchor (Appendix A, Ablation Studies, Loss Terms paragraph (Proposed setup adds both terms), `appendix`, `parsed/paper.md`):**
    > Next, we introduced the MSE of the horizontal and vertical gradients $L_b$ to the HoVer branch and the dice loss $L_d$ to the NP branch.
  - **Anchor (Appendix A, Ablation Studies, Loss Terms paragraph (attribution to Lb alone), `appendix`, `parsed/paper.md`):**
    > In particular, there is a significant boost in the SQ for both Kumar and CoNSeP, which suggests that our proposed loss function $L_b$ is necessary to precisely determine where nuclei should be split.
  - **Anchor (Appendix A, Ablation Studies, Loss Terms paragraph, `appendix`, `parsed/paper.md`):**
    > we observe an increase in all performance measures for our proposed multi-term loss strategy.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. Appendix A runs only two cells: Standard (La + Lc) and Proposed (La + Lb on the HoVer branch plus Lc + Ld on the NP branch). There is no Lb-only or Ld-only cell anywhere in the appendix, so the observed Proposed-minus-Standard difference equals effect(Lb) + effect(Ld) + interaction and cannot identify Lb alone (design rank 2 for intercept, Lb, Ld, interaction). Ld cannot be assumed irrelevant to SQ: the NP output tau(q,h) forms the domain that watershed splits, so a better NP mask can change both matched-instance IoU (SQ) and which instances count as true positives. The bundled multi-term comparison is interpretable as a package, but the sentence singling out Lb as necessary to determine splitting is not identified by this experiment, quite apart from the Table 6 mislabelling that shrinks the corrected SQ gain to +0.002/+0.004.
  - **Anchor (Appendix A, Ablation Studies, Loss Terms paragraph (Standard setup), `appendix`, `parsed/paper.md`):**
    > First, we used mean squared error (MSE) of the horizontal and vertical distances $L_a$ as the loss function of the HoVer branch and binary cross entropy (BCE) loss $L_c$ as the loss function for the NP branch.
  - **Anchor (Appendix A, Ablation Studies, Loss Terms paragraph (Proposed setup adds both terms), `appendix`, `parsed/paper.md`):**
    > Next, we introduced the MSE of the horizontal and vertical gradients $L_b$ to the HoVer branch and the dice loss $L_d$ to the NP branch.
  - **Anchor (Appendix A, Ablation Studies, Loss Terms paragraph (attribution to Lb alone), `appendix`, `parsed/paper.md`):**
    > In particular, there is a significant boost in the SQ for both Kumar and CoNSeP, which suggests that our proposed loss function $L_b$ is necessary to precisely determine where nuclei should be split.
  - **Anchor (Appendix A, Ablation Studies, Loss Terms paragraph, `appendix`, `parsed/paper.md`):**
    > we observe an increase in all performance measures for our proposed multi-term loss strategy.
  - **Anchor (Methods, Post Processing (NP mask is the watershed domain), `text`, `parsed/paper.md`):**
    > Finally, $M$ is used as the marker during marker-controlled watershed to determine how to split $\tau(q, h)$, given the energy landscape $E$.

### [MEDIUM] Statement of best epithelial score does not hold on CRCHisto (`tkt_b9bada5f8e2c`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** After presenting results for both CoNSeP and CRCHisto, the text states that HoVer-Net achieves the best epithelial, inflammatory and spindle scores compared with the other methods. That is true on CoNSeP, where its epithelial score is 0.635, but it is not true on CRCHisto: Mask-RCNN scores 0.503 for epithelial nuclei on CRCHisto, above HoVer-Net at 0.486, a gap of 0.017. HoVer-Net remains best on the other reported CRCHisto columns (detection, inflammatory, spindle-shaped and miscellaneous), so this is a localized overstatement rather than a reversal of the overall ranking.

**Evidence Anchors:**
- **Location:** Comparative Analysis of Classification Methods section (`text`)
> Furthermore, compared to other methods, our approach achieves the best F$_1$ score for epithelial, inflammatory and spindle classes.
- **Location:** Table 5, Mask-RCNN row (CRCHisto epithelial score 0.503) (`table`)
> | Mask-RCNN \cite{mrcnn} | 0.450 | 0.692 | 0.595 | 0.590 | 0.520 | 0.098 | 0.639 | 0.503 | 0.537 | 0.294 | 0.077 |
- **Location:** Table 5, HoVer-Net row (CRCHisto epithelial score 0.486) (`table`)
> | HoVer-Net | 0.516 | 0.748 | 0.635 | 0.631 | 0.566 | 0.426 | 0.688 | 0.486 | 0.573 | 0.302 | 0.178 |
- **Location:** Table 5 caption (`table`)
> F$_c^e$, F$_c^i$, F$_c^s$ and F$_c^m$ denote the F$_1$ classification score for the epithelial, inflammatory, spindle-shaped and miscellaneous classes respectively.

**Math / Logic Trace:**

CRCHisto epithelial scores in Table 5 are SC-CNN 0.246, DIST 0.464, Micro-Net 0.422, Mask-RCNN 0.503 and HoVer-Net 0.486. The maximum is therefore Mask-RCNN at 0.503, which exceeds HoVer-Net by 0.503-0.486 = 0.017. The unqualified best-epithelial statement is false for CRCHisto, even though HoVer-Net is best for epithelial nuclei on CoNSeP (0.635).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** After presenting results for both CoNSeP and CRCHisto, the text states that HoVer-Net achieves the best epithelial, inflammatory and spindle scores compared with the other methods. That is true on CoNSeP, where its epithelial score is 0.635, but it is not true on CRCHisto: Mask-RCNN scores 0.503 for epithelial nuclei on CRCHisto, above HoVer-Net at 0.486, a gap of 0.017. HoVer-Net remains best on the other reported CRCHisto columns (detection, inflammatory, spindle-shaped and miscellaneous), so this is a localized overstatement rather than a reversal of the overall ranking.
  - **Anchor (Comparative Analysis of Classification Methods section, `text`):**
    > Furthermore, compared to other methods, our approach achieves the best F$_1$ score for epithelial, inflammatory and spindle classes.
  - **Anchor (Table 5, Mask-RCNN row (CRCHisto epithelial score 0.503), `table`):**
    > | Mask-RCNN \cite{mrcnn} | 0.450 | 0.692 | 0.595 | 0.590 | 0.520 | 0.098 | 0.639 | 0.503 | 0.537 | 0.294 | 0.077 |
  - **Anchor (Table 5, HoVer-Net row (CRCHisto epithelial score 0.486), `table`):**
    > | HoVer-Net | 0.516 | 0.748 | 0.635 | 0.631 | 0.566 | 0.426 | 0.688 | 0.486 | 0.573 | 0.302 | 0.178 |
  - **Anchor (Table 5 caption, `table`):**
    > F$_c^e$, F$_c^i$, F$_c^s$ and F$_c^m$ denote the F$_1$ classification score for the epithelial, inflammatory, spindle-shaped and miscellaneous classes respectively.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified against Table 5 and the surrounding paragraph; the sentence is unqualified and follows discussion of evaluation on both the CoNSeP test set and the entire CRCHisto dataset, with no CoNSeP-only restriction in that sentence or the preceding sentences (checked the full Comparative Results paragraph, Discussion and Appendix A - no qualifier appears). On CRCHisto epithelial nuclei Mask-RCNN scores 0.503 versus HoVer-Net 0.486, a gap of 0.017 whose three-decimal rounding intervals do not overlap. The statement is true on CoNSeP and HoVer-Net remains best on the other reported CRCHisto columns, so this is the localized minor overstatement described in the ticket, not a reversal of the overall ranking.
  - **Anchor (Comparative Analysis of Classification Methods section, `text`):**
    > Furthermore, compared to other methods, our approach achieves the best F$_1$ score for epithelial, inflammatory and spindle classes.
  - **Anchor (Table 5, Mask-RCNN row (CRCHisto epithelial score 0.503), `table`):**
    > | Mask-RCNN \cite{mrcnn} | 0.450 | 0.692 | 0.595 | 0.590 | 0.520 | 0.098 | 0.639 | 0.503 | 0.537 | 0.294 | 0.077 |
  - **Anchor (Table 5, HoVer-Net row (CRCHisto epithelial score 0.486), `table`):**
    > | HoVer-Net | 0.516 | 0.748 | 0.635 | 0.631 | 0.566 | 0.426 | 0.688 | 0.486 | 0.573 | 0.302 | 0.178 |
  - **Anchor (Table 5 caption, `table`):**
    > F$_c^e$, F$_c^i$, F$_c^s$ and F$_c^m$ denote the F$_1$ classification score for the epithelial, inflammatory, spindle-shaped and miscellaneous classes respectively.
  - **Verification Command (`analysis`):** `python3 -c "scores={'Mask-RCNN':0.503,'HoVer-Net':0.486}; print(max(scores,key=scores.get), round(scores['Mask-RCNN']-scores['HoVer-Net'],3))"` (exit `0` — Prints Mask-RCNN 0.017)

### [LOW] CoNSeP train/test split accounts for 40 of the stated 41 tiles (`tkt_92f283cd9a41`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `sample_size_drift`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper introduces CoNSeP as 41 tiles containing 24,319 nuclei, and Table 2 also lists 41 CoNSeP images. But the stated CoNSeP split used for the benchmark and ablation experiments is 26 training images plus 14 test images, which totals 40 tiles. One tile, holding on average about 593 nuclei at the dataset average, is left unaccounted for, with no validation or other held-out set mentioned. Readers therefore cannot reproduce the exact partition or tell whether the missing tile is a typo (27/14 or 26/15) or an unused tile. This is a localized accounting error; it does not by itself overturn the reported test scores on whichever 14 tiles were used.

**Evidence Anchors:**
- **Location:** Datasets section, CoNSeP description (`text`, file `parsed/paper.md`)
> consisting of 41 H&E stained image tiles, each of size 1,000$\times$1,000 pixels at 40$\times$ objective magnification.
- **Location:** Introduction, CoNSeP contribution bullet (`text`, file `parsed/paper.md`)
> of 24,319 exhaustively annotated nuclei within 41 colorectal adenocarcinoma image tiles.
- **Location:** Comparative Analysis of Segmentation Methods, Experimental Setting (CoNSeP split) (`text`, file `parsed/paper.md`)
> For CoNSeP, we devise a suitable train and test set that contains 26 and 14 images respectively.
- **Location:** Table 2 (dataset summary), Number of Images row (`table`, file `parsed/paper.md`)
> | Number of Images | 41 | 30 | 15 | 32 | 50 | 100 |

**Math / Logic Trace:**

26 train tiles + 14 test tiles = 40 tiles, but the dataset total is stated as 41 tiles in the Introduction, the Datasets text and Table 2. 41 - 40 = 1 tile unaccounted. At 24,319 nuclei over 41 tiles the average is 593.146 nuclei per tile, so the missing tile is not negligible in nucleus count even though its exact nucleus count is not given.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper introduces CoNSeP as 41 tiles containing 24,319 nuclei, and Table 2 also lists 41 CoNSeP images. But the stated CoNSeP split used for the benchmark and ablation experiments is 26 training images plus 14 test images, which totals 40 tiles. One tile, holding on average about 593 nuclei at the dataset average, is left unaccounted for, with no validation or other held-out set mentioned. Readers therefore cannot reproduce the exact partition or tell whether the missing tile is a typo (27/14 or 26/15) or an unused tile. This is a localized accounting error; it does not by itself overturn the reported test scores on whichever 14 tiles were used.
  - **Anchor (Datasets section, CoNSeP description, `text`, `parsed/paper.md`):**
    > consisting of 41 H&E stained image tiles, each of size 1,000$\times$1,000 pixels at 40$\times$ objective magnification.
  - **Anchor (Introduction, CoNSeP contribution bullet, `text`, `parsed/paper.md`):**
    > of 24,319 exhaustively annotated nuclei within 41 colorectal adenocarcinoma image tiles.
  - **Anchor (Comparative Analysis of Segmentation Methods, Experimental Setting (CoNSeP split), `text`, `parsed/paper.md`):**
    > For CoNSeP, we devise a suitable train and test set that contains 26 and 14 images respectively.
  - **Anchor (Table 2 (dataset summary), Number of Images row, `table`, `parsed/paper.md`):**
    > | Number of Images | 41 | 30 | 15 | 32 | 50 | 100 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. The Introduction, Datasets text, and Table 2 all state 41 CoNSeP tiles (24,319 nuclei), while the Experimental Setting states the CoNSeP train/test split used for the benchmark and ablations contains 26 and 14 images, totalling 40. A full-text search finds no validation set, reserved tile, or other disposition for the 41st tile; the Generalisation Study's use of both CoNSeP training and test sets still sums to the same 40 and is labelled All CoNSeP. This is a localized accounting error that prevents exact reproduction of the partition (typo versus unused tile cannot be distinguished in the paper), though it does not by itself overturn scores on the 14 test tiles actually used.
  - **Anchor (Datasets section, CoNSeP description, `text`, `parsed/paper.md`):**
    > consisting of 41 H&E stained image tiles, each of size 1,000$\times$1,000 pixels at 40$\times$ objective magnification.
  - **Anchor (Introduction, CoNSeP contribution bullet, `text`, `parsed/paper.md`):**
    > of 24,319 exhaustively annotated nuclei within 41 colorectal adenocarcinoma image tiles.
  - **Anchor (Comparative Analysis of Segmentation Methods, Experimental Setting (CoNSeP split), `text`, `parsed/paper.md`):**
    > For CoNSeP, we devise a suitable train and test set that contains 26 and 14 images respectively.
  - **Anchor (Table 2 (dataset summary), Number of Images row, `table`, `parsed/paper.md`):**
    > | Number of Images | 41 | 30 | 15 | 32 | 50 | 100 |

### [LOW] CoNSeP train and test counts add to one fewer image than the stated dataset total (`tkt_ed8d667cc701`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `sample_size_drift`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** CoNSeP is described as consisting of 41 image tiles and Table 2 lists 41 CoNSeP images, but the experimental setup states a training set of 26 images and a test set of 14 images, which together make only 40 images. One image is therefore unaccounted for in the reported split, with no explanation of an exclusion or a separate validation use. The stated dataset total and the stated split cannot both be correct as printed.

**Evidence Anchors:**
- **Location:** Datasets section, CoNSeP description (`text`)
> consisting of 41 H&E stained image tiles
- **Location:** Comparative Analysis of Segmentation Methods section, experimental setting (`text`)
> For CoNSeP, we devise a suitable train and test set that contains 26 and 14 images respectively.
- **Location:** Table 2, Number of Images row (CoNSeP is the first data column, 41) (`table`)
> | Number of Images | 41 | 30 | 15 | 32 | 50 | 100 |

**Math / Logic Trace:**

The reported split sums to 26 + 14 = 40 images. The reported CoNSeP total is 41 images. The difference is 41 - 40 = 1 unaccounted image (about 2.4% of 41).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** CoNSeP is described as consisting of 41 image tiles and Table 2 lists 41 CoNSeP images, but the experimental setup states a training set of 26 images and a test set of 14 images, which together make only 40 images. One image is therefore unaccounted for in the reported split, with no explanation of an exclusion or a separate validation use. The stated dataset total and the stated split cannot both be correct as printed.
  - **Anchor (Datasets section, CoNSeP description, `text`):**
    > consisting of 41 H&E stained image tiles
  - **Anchor (Comparative Analysis of Segmentation Methods section, experimental setting, `text`):**
    > For CoNSeP, we devise a suitable train and test set that contains 26 and 14 images respectively.
  - **Anchor (Table 2, Number of Images row (CoNSeP is the first data column, 41), `table`):**
    > | Number of Images | 41 | 30 | 15 | 32 | 50 | 100 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified the arithmetic and searched the full text including the Discussion, Appendices and footnotes: no validation set, exclusion or separate use explains a remaining CoNSeP image. The paper repeatedly gives the CoNSeP total as 41 images (Datasets text and Table 2) while the stated split is 26 training plus 14 test images, i.e. 40. The generalisation text saying both CoNSeP train and test sets form the test set, and the Table 4 'All CoNSeP' header, do not reconcile 40 with 41. At least one printed number must therefore be wrong; as printed, the dataset total and the split cannot both be correct. Minor impact, as ticketed.
  - **Anchor (Datasets section, CoNSeP description, `text`):**
    > consisting of 41 H&E stained image tiles
  - **Anchor (Comparative Analysis of Segmentation Methods section, experimental setting, `text`):**
    > For CoNSeP, we devise a suitable train and test set that contains 26 and 14 images respectively.
  - **Anchor (Table 2, Number of Images row (CoNSeP is the first data column, 41), `table`):**
    > | Number of Images | 41 | 30 | 15 | 32 | 50 | 100 |
  - **Verification Command (`analysis`):** `python3 -c "print(26+14, 41-(26+14))"` (exit `0` — Prints 40 1)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (2)

### [LOW] Evaluation Metrics text reverses Prediction A and B in Table 1 toy example (`tkt_096333c4700a`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the Evaluation Metrics section, the paper says Prediction B has the inferior scores in its toy example. Table 1 reports the opposite: Prediction B is higher than Prediction A on the first two measures (0.9007 vs 0.6477 and 0.6414 vs 0.4790) and also slightly higher on the third (0.6863 vs 0.6803). The sentences that follow describe Prediction A as the penalised case, so the opening sentence appears to swap A and B. This reverses the illustration for readers, but it does not change the main benchmark ranking in Table 3.

**Evidence Anchors:**
- **Location:** Evaluation Metrics, Nuclear Instance Segmentation Evaluation (`text`, file `parsed/paper.md`)
> the DICE2 and AJI scores for B are inferior.
- **Location:** Table 1, Prediction A row (`table`, file `parsed/paper.md`)
> | Prediction A | 0.6477 | 0.4790 | 0.6803 |
- **Location:** Table 1, Prediction B row (`table`, file `parsed/paper.md`)
> | Prediction B | 0.9007 | 0.6414 | 0.6863 |

**Math / Logic Trace:**

From Table 1: B minus A for DICE2 = 0.9007 - 0.6477 = 0.2530, which is greater than zero. B minus A for AJI = 0.6414 - 0.4790 = 0.1624, which is greater than zero. B minus A for PQ = 0.6863 - 0.6803 = 0.0060. Prediction B is therefore higher, not inferior, on DICE2 and AJI, contradicting the quoted sentence.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the Evaluation Metrics section, the paper says Prediction B has the inferior scores in its toy example. Table 1 reports the opposite: Prediction B is higher than Prediction A on the first two measures (0.9007 vs 0.6477 and 0.6414 vs 0.4790) and also slightly higher on the third (0.6863 vs 0.6803). The sentences that follow describe Prediction A as the penalised case, so the opening sentence appears to swap A and B. This reverses the illustration for readers, but it does not change the main benchmark ranking in Table 3.
  - **Anchor (Evaluation Metrics, Nuclear Instance Segmentation Evaluation, `text`, `parsed/paper.md`):**
    > the DICE2 and AJI scores for B are inferior.
  - **Anchor (Table 1, Prediction A row, `table`, `parsed/paper.md`):**
    > | Prediction A | 0.6477 | 0.4790 | 0.6803 |
  - **Anchor (Table 1, Prediction B row, `table`, `parsed/paper.md`):**
    > | Prediction B | 0.9007 | 0.6414 | 0.6863 |

### [LOW] CoNSeP train-test split accounts for 40 of 41 described images (`tkt_82df90f38bb1`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `sample_size_drift`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Comparative Analysis section says CoNSeP was split into 26 training images and 14 test images, which totals 40 images. The dataset description says CoNSeP consists of 41 image tiles, so one image is unaccounted for and no reason is given. This is a small reproducibility ambiguity about the exact training and test composition. It does not by itself overturn the main ranking, because the reported CoNSeP score in Table 3 is well ahead of the next method (0.547 vs 0.460).

**Evidence Anchors:**
- **Location:** Comparative Analysis of Segmentation Methods, Experimental Setting (`text`, file `parsed/paper.md`)
> For CoNSeP, we devise a suitable train and test set that contains 26 and 14 images respectively.
- **Location:** Datasets, CoNSeP description (`text`, file `parsed/paper.md`)
> consisting of 41 H&E stained image tiles

**Math / Logic Trace:**

Stated split: 26 train + 14 test = 40 images. Stated CoNSeP total: 41 images. Difference: 41 - 40 = 1 image unaccounted for.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Comparative Analysis section says CoNSeP was split into 26 training images and 14 test images, which totals 40 images. The dataset description says CoNSeP consists of 41 image tiles, so one image is unaccounted for and no reason is given. This is a small reproducibility ambiguity about the exact training and test composition. It does not by itself overturn the main ranking, because the reported CoNSeP score in Table 3 is well ahead of the next method (0.547 vs 0.460).
  - **Anchor (Comparative Analysis of Segmentation Methods, Experimental Setting, `text`, `parsed/paper.md`):**
    > For CoNSeP, we devise a suitable train and test set that contains 26 and 14 images respectively.
  - **Anchor (Datasets, CoNSeP description, `text`, `parsed/paper.md`):**
    > consisting of 41 H&E stained image tiles


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
