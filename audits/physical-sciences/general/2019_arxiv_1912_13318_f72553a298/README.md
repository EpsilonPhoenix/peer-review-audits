# Audit Report: LayoutLM: Pre-training of Text and Layout for Document Image Understanding

## Executive Summary

- **Paper ID:** `arxiv_1912_13318_f72553a298`
- **Status:** `in_review`
- **Authors:** Yiheng Xu, Minghao Li, Lei Cui, Shaohan Huang, Furu Wei, Ming Zhou
- **Year:** 2019
- **Venue:** ACM SIGKDD Conference on Knowledge Discovery and Data Mining (KDD)
- **Discipline:** Physical Sciences
- **DOI:** `10.1145/3394486.3403172`
- **arXiv ID:** `1912.13318`
- **Paper Type:** `methodological`
- **Identification Strategy:** Experimental benchmark comparison with controlled ablations: self-supervised pre-training on IIT-CDIP (MVLM and MVLM+MDC, varying data scale, epochs, initialization, and modality) followed by fine-tuning on FUNSD, SROIE, and RVL-CDIP, compared against BERT/RoBERTa text-only models and image-only/multimodal baselines; no causal identification strategy (DiD/IV/RDD/RCT in the econometric sense)
- **Generated At:** 2026-12-18 02:32:38 UTC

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
| Deterministic Forensics Flags | 1 |
| Flags by Severity | medium: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Results > Form Understanding; Table 1] (Tables: table_1): LayoutLM achieves a new best result on FUNSD form understanding: text+layout+image LayoutLM_BASE (11M pre-training documents, 2 epochs) reaches F1 0.7927 (79.27%), up from the prior best RoBERTa_LARGE text-only F1 0.7072 (70.72%) cited in the abstract.
  > Finally, the LayoutLM model achieves the best performance of 0.7927 when using the text, layout, and image information at the same time.
- **`C2`** [Results > Form Understanding; Table 2 (and Table 1)] (Tables: table_2, table_1): On FUNSD, LayoutLM_BASE (Text+Layout, MVLM) improves monotonically with more pre-training epochs within each data-size setting, and improves with more pre-training data, reaching F1 0.7866 at 11M documents / 2 epochs in Table 2.
  > For different data settings, we can see that the overall accuracy is monotonically increased as more epochs are trained during the pre-training step.
- **`C3`** [Results > Form Understanding; Table 3] (Tables: table_3): Initializing LayoutLM from RoBERTa instead of BERT improves FUNSD F1 by 2.1 points for BASE (0.7514 vs 0.7299 at 1M/6 epochs) and by 1.3 points for LARGE (0.7926 vs 0.7789 at 11M/1 epoch), and both initializations beat training from scratch.
  > The results in Table \ref{tab:3} show that the LayoutLM$_{\rm BASE}$ model initialized with RoBERTa$_{\rm BASE}$ outperforms BERT$_{\rm BASE}$ by 2.1 points in F1. For the LARGE setting, the LayoutLM$_{\rm LARGE}$ model initialized with RoBERTa$_{\rm LARGE}$ further improve 1.3 points over the BERT$_{\rm LARGE}$ model.
- **`C4`** [Abstract; Results > Receipt Understanding; Table 4] (Tables: table_4): On SROIE receipt key-information extraction (evaluated after pre-processing training data with ground-truth OCR to eliminate incorrect-OCR effects), LayoutLM_LARGE (11M documents, 1 epoch) reaches F1 0.9524 (95.24%), above the SROIE competition leaderboard first-place result of 0.9402 (94.02%) cited in the abstract.
  > The results show that the $LayoutLM_{\rm LARGE}$ model trained with 11M document images achieve an F1 score of 0.9524, which is significantly better than the first place in the competition leaderboard.
- **`C5`** [Abstract; Results > Document Image Classification; Table 5] (Tables: table_5): On RVL-CDIP document image classification, LayoutLM_BASE with text+layout+image (11M, 2 epochs) reaches 94.42% accuracy, up from the best listed prior baseline (Multimodal Ensemble) at 93.07% cited in the abstract, and above LayoutLM without image features (91.78%) and text-only RoBERTa_LARGE (90.11%).
  > After integrating the image embeddings, the LayoutLM achieves the accuracy of 94.42%, which is significantly better than several SOTA baselines for document image classification.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_04ab9530aea3` | `table_math` | `MEDIUM` | table:table_5 | expected 100% | 1833.46% | Percentage column '\bf Accuracy' in table_5 sums to 1833.46% instead of 100% (tolerance ±0.10%). (`Column '\bf Accuracy' percentages (20 rows)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 4)

### [HIGH] Image-branch gain confounds attribution of the Table 5 jump (91.78% to 94.42%) (`tkt_b269d1e7894a`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `meta_reviewer` / `muse-ember-1.1-max`

**Summary:** The headline 94.42% does not come from the jointly trained text-and-layout model alone. That model scores 91.78%, below the best prior result of 93.07%. The extra 2.64 points appear only after a separate pretrained picture model is bolted on during the final practice stage, yet the paper gives it credit as part of the same method and never runs a fair picture-only comparison using the same picture tool. So the size of the jump is real in the table, but what caused it is not identified.

**Evidence Anchors:**
- **Location:** Pre-training LayoutLM > Task #1: Masked Visual-Language Model (`text`, file `parsed/paper.md`)
> Inspired by the masked language model, we propose the Masked Visual-language Model (MVLM) to learn the language representation with the clues of 2-D position embeddings and text embeddings.
- **Location:** Model Pre-training (`text`, file `parsed/paper.md`)
> we also use the ResNet-101 model as the backbone network in the Faster R-CNN model, which is pre-trained on the Visual Genome dataset
- **Location:** Fine-tuning LayoutLM > Document Image Classification (`text`, file `parsed/paper.md`)
> we concatenate the output from the LayoutLM model and the whole image embedding, followed by a softmax layer for category prediction. We fine-tune the model for 30 epochs with a batch size of 40 and a learning rate of 2e-5.
- **Location:** Results > Document Image Classification (`text`, file `parsed/paper.md`)
> as well as involve image information in the pre-training step for the LayoutLM model.
- **Location:** Table 5 (`table`, file `parsed/paper.md`)
> |  | $LayoutLM_{\rm BASE}$ (11M, 2 epochs) | 91.78% | 113M |
- **Location:** Table 5 (`table`, file `parsed/paper.md`)
> |  | $LayoutLM_{\rm BASE}$ (11M, 2 epochs) | \bf 94.42% | 160M |
- **Location:** Results > Document Image Classification (`text`, file `parsed/paper.md`)
> Results show that, even without the image features, LayoutLM still outperforms the single model of the image-based approaches.
- **Location:** Table 5 (`table`, file `parsed/paper.md`)
> |  | Multimodal Single \citep{Dauphinee2019ModularMA} | 93.03% | - |

**Math / Logic Trace:**

Step 1 (no-image baseline): Table 5 gives LayoutLM_BASE Text+Layout MVLM (11M, 2 epochs)=91.78% (113M parameters) and the best no-image row overall, LayoutLM_LARGE (11M, 1 epoch)=91.90%. Step 2 (added branch): the Text+Layout+Image BASE rows are 94.31% (1M, 6 epochs) and 94.42% (11M, 2 epochs) at 160M parameters, i.e. +47M parameters (+41.6%) and +2.64 percentage points over the matched 91.78% row. Step 3 (what the branch is): the fine-tuning section says the classifier concatenates the LayoutLM output with the whole image embedding; the image backbone is a ResNet-101 Faster R-CNN pre-trained on Visual Genome; the MVLM pre-training task is described using text and 2-D position embeddings only; and the results text lists involving image information in the pre-training step as further/future work. So the picture features enter on top of an already-trained model, via a different external pre-training corpus. Step 4 (missing controls): there is no image-only row using the same ResNet-101/Faster R-CNN whole-image embedding, no text+image-without-layout row, and no frozen-versus-fine-tuned picture-branch ablation, so the 2.64-point gain cannot be separated into (a) generic pretrained vision features, (b) late concatenation, and (c) any joint text-layout-image learning. Step 5 (consequence): without the branch the matched model trails the best prior baseline (93.07%) by 1.29 points, and even the best no-image LARGE row (91.90%) trails Multimodal Single (93.03%) by 1.13 points, contrary to the narrative sentence claiming LayoutLM without image features outperforms the single image-based approaches. The entire 1.35-point margin over the prior best therefore depends on the confounded added branch. The standalone script hard-codes the Table 5 numbers above and prints the differences and parameter increase.

**Deliberation Transcript (R1–R4):**
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED_BY_META`
  - **Rationale:** The headline 94.42% does not come from the jointly trained text-and-layout model alone. That model scores 91.78%, below the best prior result of 93.07%. The extra 2.64 points appear only after a separate pretrained picture model is bolted on during the final practice stage, yet the paper gives it credit as part of the same method and never runs a fair picture-only comparison using the same picture tool. So the size of the jump is real in the table, but what caused it is not identified.
  - **Anchor (Pre-training LayoutLM > Task #1: Masked Visual-Language Model, `text`, `parsed/paper.md`):**
    > Inspired by the masked language model, we propose the Masked Visual-language Model (MVLM) to learn the language representation with the clues of 2-D position embeddings and text embeddings.
  - **Anchor (Model Pre-training, `text`, `parsed/paper.md`):**
    > we also use the ResNet-101 model as the backbone network in the Faster R-CNN model, which is pre-trained on the Visual Genome dataset
  - **Anchor (Fine-tuning LayoutLM > Document Image Classification, `text`, `parsed/paper.md`):**
    > we concatenate the output from the LayoutLM model and the whole image embedding, followed by a softmax layer for category prediction. We fine-tune the model for 30 epochs with a batch size of 40 and a learning rate of 2e-5.
  - **Anchor (Results > Document Image Classification, `text`, `parsed/paper.md`):**
    > as well as involve image information in the pre-training step for the LayoutLM model.
  - **Anchor (Table 5, `table`, `parsed/paper.md`):**
    > |  | $LayoutLM_{\rm BASE}$ (11M, 2 epochs) | 91.78% | 113M |
  - **Anchor (Table 5, `table`, `parsed/paper.md`):**
    > |  | $LayoutLM_{\rm BASE}$ (11M, 2 epochs) | \bf 94.42% | 160M |
  - **Anchor (Results > Document Image Classification, `text`, `parsed/paper.md`):**
    > Results show that, even without the image features, LayoutLM still outperforms the single model of the image-based approaches.
  - **Anchor (Table 5, `table`, `parsed/paper.md`):**
    > |  | Multimodal Single \citep{Dauphinee2019ModularMA} | 93.03% | - |
- **R3 — `reviewer` (muse-ember-1.1-max):** `PROPOSED_BY_META` → `CONSENSUS_FLAW`
  - **Rationale:** I agree with this ticket as an attribution problem, not as an arithmetic problem. Checking Table 5 myself: the matched text-and-layout BASE model scores 91.78% with 113M parameters, and the 94.42% headline appears only after adding image features, at 160M parameters. That is a 2.64-point jump and 47M extra parameters. The paper describes the extra part as a whole-image embedding joined to the LayoutLM output during classification fine-tuning, using a ResNet-101 Faster R-CNN already trained on Visual Genome, while the Masked Visual-language Model pretraining task is described using text and 2-D position embeddings and putting image information into pretraining is listed as future work. Table 5 does list picture-only baselines, but they use other vision backbones; there is no row isolating this same whole-image ResNet-101/Faster R-CNN embedding on its own, without layout, or frozen versus fine-tuned. So the 2.64 points cannot be separated into generic pretrained picture features, the late joining step, and any joint text-layout-image learning. Without the added branch, the matched model trails the best prior baseline of 93.07% by 1.29 points, so the entire headline margin depends on this un-isolated branch. The 94.42% score itself is not disputed; what is not identified is why it rose and how much credit belongs to the text-and-layout pretraining.
  - **Anchor (Pre-training LayoutLM > Task #1: Masked Visual-Language Model, `text`, `parsed/paper.md`):**
    > Inspired by the masked language model, we propose the Masked Visual-language Model (MVLM) to learn the language representation with the clues of 2-D position embeddings and text embeddings.
  - **Anchor (Model Pre-training, `text`, `parsed/paper.md`):**
    > we also use the ResNet-101 model as the backbone network in the Faster R-CNN model, which is pre-trained on the Visual Genome dataset
  - **Anchor (Fine-tuning LayoutLM > Document Image Classification, `text`, `parsed/paper.md`):**
    > we concatenate the output from the LayoutLM model and the whole image embedding, followed by a softmax layer for category prediction. We fine-tune the model for 30 epochs with a batch size of 40 and a learning rate of 2e-5.
  - **Anchor (Results > Document Image Classification, `text`, `parsed/paper.md`):**
    > as well as involve image information in the pre-training step for the LayoutLM model.
  - **Anchor (Conclusion and Future Work, `text`, `parsed/paper.md`):**
    > In addition, we will also train LayoutLM using the LARGE architecture with text and layout, as well as involving image embeddings in the pre-training step.
  - **Anchor (Table 5, `table`, `parsed/paper.md`):**
    > |  | $LayoutLM_{\rm BASE}$ (11M, 2 epochs) | 91.78% | 113M |
  - **Anchor (Table 5, `table`, `parsed/paper.md`):**
    > |  | $LayoutLM_{\rm BASE}$ (11M, 2 epochs) | \bf 94.42% | 160M |
  - **Anchor (Table 5, `table`, `parsed/paper.md`):**
    > |  | $LayoutLM_{\rm LARGE}$ (11M, 1 epoch) | 91.90% | 343M |
  - **Anchor (Results > Document Image Classification, `text`, `parsed/paper.md`):**
    > Results show that, even without the image features, LayoutLM still outperforms the single model of the image-based approaches.
  - **Anchor (Table 5, `table`, `parsed/paper.md`):**
    > |  | Multimodal Single \citep{Dauphinee2019ModularMA} | 93.03% | - |
  - **Verification Command (`analysis`):** `/home/epsilon/Desktop/auto-peer-review/.venv/bin/python -c "text_layout=91.78; text_layout_image=94.42; best_prior=93.07; best_no_image_large=91.90; multimodal_single=93.03; params_no_image=113; params_image=160; print(f'image_branch_gain_pp={text_layout_image-text_layout:.2f}'); print(f'margin_over_best_prior_pp={text_layout_image-best_prior:.2f}'); print(f'no_image_shortfall_vs_best_prior_pp={best_prior-text_layout:.2f}'); print(f'best_no_image_vs_multimodal_single_pp={best_no_image_large-multimodal_single:.2f}'); print(f'added_parameters_M={params_image-params_no_image}'); print(f'parameter_increase_pct={(params_image-params_no_image)/params_no_image*100:.1f}')"` (exit `0` — image_branch_gain_pp=2.64; margin_over_best_prior_pp=1.35; no_image_shortfall_vs_best_prior_pp=1.29; best_no_image_vs_multimodal_single_pp=-1.13; added_parameters_M=47; parameter_increase_pct=41.6)

### [HIGH] No exclusion of RVL-CDIP documents from the IIT-CDIP pretraining pool is stated (`tkt_54f43e8c5a98`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `meta_reviewer` / `muse-ember-1.1-max`

**Summary:** The model was practiced on a huge collection called IIT-CDIP. The final test, RVL-CDIP, is a labelled subset drawn from that same IIT-CDIP collection (400,000 pages, including 40,000 test pages), with the same page types. The paper never says the test pages were removed from the practice pool before training. That means the model may have already studied the exact test pages, without their labels, for two passes through the data. The headline comparison therefore gives this model extra practice on the test source that the earlier baselines did not get, and the paper does not disclose or rule this out.

**Evidence Anchors:**
- **Location:** Pre-training Dataset (`text`, file `parsed/paper.md`)
> Our model is pre-trained on the IIT-CDIP Test Collection 1.0, which contains more than 6 million documents, with more than 11 million scanned document images.
- **Location:** Introduction (`text`, file `parsed/paper.md`)
> The scanned documents are in a variety of categories, including letter, memo, email, filefolder, form, handwritten, invoice, advertisement, budget, news articles, presentation, scientific publication, questionnaire, resume, scientific report, specification, and many others
- **Location:** Fine-tuning Dataset > The RVL-CDIP Dataset (`text`, file `parsed/paper.md`)
> The RVL-CDIP dataset consists of 400,000 grayscale images in 16 classes, with 25,000 images per class. There are 320,000 training images, 40,000 validation images, and 40,000 test images. The images are resized, so their largest dimension does not exceed 1,000 pixels. The 16 classes include \{letter, form, email, handwritten, advertisement, scientific report, scientific publication, specification, file folder, news article, budget, invoice, presentation, questionnaire, resume, memo\}. The evaluation metric is the overall classification accuracy.
- **Location:** Pre-training LayoutLM > Task #2: Multi-label Document Classification (`text`, file `parsed/paper.md`)
> As the IIT-CDIP Test Collection includes multiple tags for each document image, we also use a Multi-label Document Classification (MDC) loss during the pre-training phase.
- **Location:** Results > Document Image Classification (`text`, file `parsed/paper.md`)
> After integrating the image embeddings, the LayoutLM achieves the accuracy of 94.42%, which is significantly better than several SOTA baselines for document image classification.

**Math / Logic Trace:**

Step 1 (practice pool): the paper states the model is pre-trained on the IIT-CDIP Test Collection 1.0 with more than 11 million scanned document images, and the headline row uses the 11M setting for 2 epochs (Table 5). Step 2 (test source): the paper states RVL-CDIP has 400,000 images (320,000 train / 40,000 validation / 40,000 test) in the same 16 categories it lists for the IIT-CDIP documents (letter, form, email, handwritten, advertisement, scientific report, scientific publication, specification, file folder, news article, budget, invoice, presentation, questionnaire, resume, memo, with minor naming variants). Externally, the RVL-CDIP source paper (Harley et al., ICDAR 2015) describes RVL-CDIP as a new labelled subset of the IIT-CDIP collection containing 400,000 document images across 16 categories, so the RVL-CDIP test pages are drawn from the same collection used for pre-training. Step 3 (missing safeguard): a full-text search of the paper finds no statement that RVL-CDIP train/validation/test documents, near-duplicates, or document IDs were excluded from the 500K/1M/2M/11M pre-training samples, and no decontamination procedure is described in the dataset, pre-processing, or pre-training sections. Step 4 (arithmetic of exposure): RVL-CDIP is 400,000 of the ~11,000,000-image pool (3.64%); if the subset is inside the pool as described, all 40,000 test images were available to the masked-language-model pre-training (two epochs for the headline checkpoint), even though the headline MVLM model did not use their labels (the optional MDC variant additionally uses document tags to supervise pre-training). Step 5 (consequence): seeing the test inputs (same source, same templates, same OCR text/layout) during self-supervised pre-training is transductive exposure that the listed baselines (image/multimodal models trained on the RVL-CDIP training split) did not receive; the size of any inflation cannot be recovered from the paper, so C5 needs an explicit exclusion statement or a decontaminated re-run. The standalone script hard-codes the pool and split sizes quoted above and prints the share and conditional overlap count.

**Deliberation Transcript (R1–R4):**
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED_BY_META`
  - **Rationale:** The model was practiced on a huge collection called IIT-CDIP. The final test, RVL-CDIP, is a labelled subset drawn from that same IIT-CDIP collection (400,000 pages, including 40,000 test pages), with the same page types. The paper never says the test pages were removed from the practice pool before training. That means the model may have already studied the exact test pages, without their labels, for two passes through the data. The headline comparison therefore gives this model extra practice on the test source that the earlier baselines did not get, and the paper does not disclose or rule this out.
  - **Anchor (Pre-training Dataset, `text`, `parsed/paper.md`):**
    > Our model is pre-trained on the IIT-CDIP Test Collection 1.0, which contains more than 6 million documents, with more than 11 million scanned document images.
  - **Anchor (Introduction, `text`, `parsed/paper.md`):**
    > The scanned documents are in a variety of categories, including letter, memo, email, filefolder, form, handwritten, invoice, advertisement, budget, news articles, presentation, scientific publication, questionnaire, resume, scientific report, specification, and many others
  - **Anchor (Fine-tuning Dataset > The RVL-CDIP Dataset, `text`, `parsed/paper.md`):**
    > The RVL-CDIP dataset consists of 400,000 grayscale images in 16 classes, with 25,000 images per class. There are 320,000 training images, 40,000 validation images, and 40,000 test images. The images are resized, so their largest dimension does not exceed 1,000 pixels. The 16 classes include \{letter, form, email, handwritten, advertisement, scientific report, scientific publication, specification, file folder, news article, budget, invoice, presentation, questionnaire, resume, memo\}. The evaluation metric is the overall classification accuracy.
  - **Anchor (Pre-training LayoutLM > Task #2: Multi-label Document Classification, `text`, `parsed/paper.md`):**
    > As the IIT-CDIP Test Collection includes multiple tags for each document image, we also use a Multi-label Document Classification (MDC) loss during the pre-training phase.
  - **Anchor (Results > Document Image Classification, `text`, `parsed/paper.md`):**
    > After integrating the image embeddings, the LayoutLM achieves the accuracy of 94.42%, which is significantly better than several SOTA baselines for document image classification.
- **R3 — `reviewer` (muse-ember-1.1-max):** `PROPOSED_BY_META` → `CONSENSUS_FLAW`
  - **Rationale:** I agree with this ticket as an undisclosed-overlap problem, with an important limit: the paper does not prove label leakage or any particular amount of score inflation. I searched the paper text and found no statement removing RVL-CDIP documents, near-duplicates, or document identities from the IIT-CDIP pretraining pool, and the dataset, pre-processing, and pretraining sections describe processing that pool without such an exclusion. The paper puts pretraining on more than 11 million IIT-CDIP scanned images, defines RVL-CDIP as 400,000 images split into 320,000 training, 40,000 validation, and 40,000 test images, and lists essentially the same 16 document types for IIT-CDIP. The RVL-CDIP source describes RVL-CDIP as a labelled subset of the IIT-CDIP collection; arithmetically 400,000 is 3.64% of about 11,000,000 images and the test split alone is 40,000 images. So, unless an unstated exclusion was applied, the headline 11M, 2-epoch model had unsupervised exposure to the exact test inputs during pretraining, an advantage the comparison baselines are not shown to have received, and the optional tag-supervised variant would additionally have had document tags available. Claim C5 therefore needs an explicit exclusion or decontamination statement, or a clean rerun; the size of any effect cannot be recovered from the paper.
  - **Anchor (Pre-training Dataset, `text`, `parsed/paper.md`):**
    > Our model is pre-trained on the IIT-CDIP Test Collection 1.0, which contains more than 6 million documents, with more than 11 million scanned document images.
  - **Anchor (Introduction, `text`, `parsed/paper.md`):**
    > The scanned documents are in a variety of categories, including letter, memo, email, filefolder, form, handwritten, invoice, advertisement, budget, news articles, presentation, scientific publication, questionnaire, resume, scientific report, specification, and many others
  - **Anchor (Fine-tuning Dataset > The RVL-CDIP Dataset, `text`, `parsed/paper.md`):**
    > The RVL-CDIP dataset consists of 400,000 grayscale images in 16 classes, with 25,000 images per class. There are 320,000 training images, 40,000 validation images, and 40,000 test images. The images are resized, so their largest dimension does not exceed 1,000 pixels. The 16 classes include \{letter, form, email, handwritten, advertisement, scientific report, scientific publication, specification, file folder, news article, budget, invoice, presentation, questionnaire, resume, memo\}. The evaluation metric is the overall classification accuracy.
  - **Anchor (Document Pre-processing, `text`, `parsed/paper.md`):**
    > However, the pre-training dataset (IIT-CDIP Test Collection) only contains pure texts while missing their corresponding bounding boxes.
  - **Anchor (Pre-training LayoutLM > Task #2: Multi-label Document Classification, `text`, `parsed/paper.md`):**
    > As the IIT-CDIP Test Collection includes multiple tags for each document image, we also use a Multi-label Document Classification (MDC) loss during the pre-training phase.
  - **Anchor (Results > Document Image Classification, `text`, `parsed/paper.md`):**
    > After integrating the image embeddings, the LayoutLM achieves the accuracy of 94.42%, which is significantly better than several SOTA baselines for document image classification.
  - **Verification Command (`analysis`):** `/home/epsilon/Desktop/auto-peer-review/.venv/bin/python -c "pretrain_images=11000000; rvl_train=320000; rvl_val=40000; rvl_test=40000; rvl_total=rvl_train+rvl_val+rvl_test; print(f'rvl_share_of_pretrain_pool_pct={rvl_total/pretrain_images*100:.2f}'); print(f'rvl_test_images={rvl_test}'); print(f'rvl_train_val_test_total={rvl_total}'); print(f'conditional_test_overlap_if_rvl_subset_in_pool={rvl_test} of {rvl_test} test images')"` (exit `0` — rvl_share_of_pretrain_pool_pct=3.64; rvl_test_images=40000; rvl_train_val_test_total=400000; conditional_test_overlap_if_rvl_subset_in_pool=40000 of 40000 test images)

### [HIGH] Leaderboard comparison after perfect-transcription preprocessing is not shown to be like-for-like (`tkt_652a6ea71e45`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The authors say they used ground-truth (perfect) transcription to remove text-recognition errors, then present 95.24% against the competition winner's 94.02% in the abstract and call it better than first place. The paper never states that the winning competition entry received those same perfect transcripts, and it only mentions preparing the training data this way, leaving the test input unclear. The internal comparison with the text-only models run in the same way may still be informative, but the headline claim to have beaten the leaderboard winner on receipt understanding is not established on a like-for-like basis.

**Evidence Anchors:**
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> receipt understanding (from 94.02 to 95.24)
- **Location:** Results > Receipt Understanding (`text`, file `parsed/paper.md`)
> we would like to eliminate the effect of incorrect OCR results
- **Location:** Results > Receipt Understanding (`text`, file `parsed/paper.md`)
> we pre-process the training data by using the ground truth OCR
- **Location:** Results > Receipt Understanding (`text`, file `parsed/paper.md`)
> which is significantly better than the first place in the competition leaderboard
- **Location:** Table 4 (`table`, file `parsed/paper.md`)
> $LayoutLM_{\rm LARGE}$ (11M, 1 epoch) | \bf 0.9524 | \bf 0.9524 | \bf 0.9524 | 343M
- **Location:** Table 4 (`table`, file `parsed/paper.md`)
> | Baseline | Ranking $1^{st}$ in SROIE | 0.9402 | 0.9402 | 0.9402 | - |

**Math / Logic Trace:**

Logic trace: (1) The receipt results paragraph states the aim was to eliminate the effect of incorrect OCR results and that the training data were pre-processed using ground-truth OCR. (2) The abstract nevertheless presents the receipt result as going from 94.02 to 95.24, and the results paragraph calls 0.9524 significantly better than the first place in the competition leaderboard. (3) Nowhere in these passages does the paper state that the leaderboard entry was produced from the same ground-truth transcripts, nor does it clearly state whether ground-truth OCR was also used for the test receipts. Arithmetic at stake, from Table 4 and 347 test receipts with 4 fields each (1388 fields): 0.9524-0.9402=0.0122, i.e. 1322 versus 1305 correct fields, a gap of only 17 fields, so a change in input-transcription condition could plausibly overturn the exterior comparison. Conclusion: the claim to beat the leaderboard winner is not established like-for-like; this does not by itself invalidate the separate internal comparison between LayoutLM and the text-only models evaluated under the authors' own preprocessing.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The authors say they used ground-truth (perfect) transcription to remove text-recognition errors, then present 95.24% against the competition winner's 94.02% in the abstract and call it better than first place. The paper never states that the winning competition entry received those same perfect transcripts, and it only mentions preparing the training data this way, leaving the test input unclear. The internal comparison with the text-only models run in the same way may still be informative, but the headline claim to have beaten the leaderboard winner on receipt understanding is not established on a like-for-like basis.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > receipt understanding (from 94.02 to 95.24)
  - **Anchor (Results > Receipt Understanding, `text`, `parsed/paper.md`):**
    > we would like to eliminate the effect of incorrect OCR results
  - **Anchor (Results > Receipt Understanding, `text`, `parsed/paper.md`):**
    > we pre-process the training data by using the ground truth OCR
  - **Anchor (Results > Receipt Understanding, `text`, `parsed/paper.md`):**
    > which is significantly better than the first place in the competition leaderboard
  - **Anchor (Table 4, `table`, `parsed/paper.md`):**
    > $LayoutLM_{\rm LARGE}$ (11M, 1 epoch) | \bf 0.9524 | \bf 0.9524 | \bf 0.9524 | 343M
  - **Anchor (Table 4, `table`, `parsed/paper.md`):**
    > | Baseline | Ranking $1^{st}$ in SROIE | 0.9402 | 0.9402 | 0.9402 | - |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independent full-text check confirms this. The paper has no Discussion, Limitations, or appendix section (footnotes give only URLs/dataset links), and the receipt paragraph says the aim was to eliminate the effect of incorrect OCR results and that the training data were pre-processed using ground-truth OCR, after which the abstract and results present 95.24 against the leaderboard's 94.02 as an improvement and significantly better than first place. Nowhere does the paper state that the leaderboard entry was produced from the same ground-truth transcripts, nor clearly whether ground-truth OCR was used for the test receipts. The gap at stake is small: 347 receipts x 4 fields = 1388 fields, with 0.9524 corresponding to 1322 correct fields and 0.9402 to 1305, a gap of only 17 fields, so a difference in input-transcription condition could overturn the external comparison. The ticket only claims like-for-like comparability is not established (the internal comparisons under the authors' own preprocessing are explicitly not impugned), and no valid defence was found in the text, tables, footnotes, or conclusion.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > receipt understanding (from 94.02 to 95.24)
  - **Anchor (Results > Receipt Understanding, `text`, `parsed/paper.md`):**
    > we would like to eliminate the effect of incorrect OCR results
  - **Anchor (Results > Receipt Understanding, `text`, `parsed/paper.md`):**
    > we pre-process the training data by using the ground truth OCR
  - **Anchor (Results > Receipt Understanding, `text`, `parsed/paper.md`):**
    > which is significantly better than the first place in the competition leaderboard
  - **Anchor (Table 4, `table`, `parsed/paper.md`):**
    > $LayoutLM_{\rm LARGE}$ (11M, 1 epoch) | \bf 0.9524 | \bf 0.9524 | \bf 0.9524 | 343M
  - **Anchor (Table 4, `table`, `parsed/paper.md`):**
    > | Baseline | Ranking $1^{st}$ in SROIE | 0.9402 | 0.9402 | 0.9402 | - |

### [MEDIUM] A 1.22-point receipt lead is called significantly better with no statistical test reported (`tkt_74c7b5fa3460`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The best receipt score exceeds the leaderboard score by only 1.22 percentage points, about 17 of 1,388 test fields (347 receipts times 4 fields). The paper reports a single score for each model, with no repeated runs, spread, paired per-field results, or statistical test, yet describes the lead as significantly better. A simple unpaired calculation from the reported scores gives a 95% interval that includes no difference. That calculation does not prove a paired test would fail, but it shows the word significantly is unsupported by anything reported in the paper.

**Evidence Anchors:**
- **Location:** Results > Receipt Understanding (`text`, file `parsed/paper.md`)
> achieve an F1 score of 0.9524
- **Location:** Results > Receipt Understanding (`text`, file `parsed/paper.md`)
> which is significantly better than the first place in the competition leaderboard
- **Location:** Fine-tuning Dataset > The SROIE Dataset (`text`, file `parsed/paper.md`)
> The dataset contains 626 receipts for training and 347 receipts for testing.
- **Location:** Fine-tuning Dataset > The SROIE Dataset (`text`, file `parsed/paper.md`)
> Each receipt is labeled with four types of entities which are \{company, date, address, total\}.
- **Location:** Table 4 (`table`, file `parsed/paper.md`)
> | Baseline | Ranking $1^{st}$ in SROIE | 0.9402 | 0.9402 | 0.9402 | - |

**Math / Logic Trace:**

Numbers hardcoded in the verification script from Table 4 and the dataset description: p1=0.9524, p2=0.9402, n=347*4=1388 fields per comparison (the largest field count implied by the paper; any missing fields would widen uncertainty further). Difference=0.0122. Unpaired standard error = sqrt(p1(1-p1)/n + p2(1-p2)/n)=0.008554, giving z=1.4263, two-sided p=0.1538, and a 95% interval of -0.0046 to 0.0290, which includes zero. The paper reports no paired per-field outcomes, discordant-field counts, repeated fine-tuning runs, or run-to-run spread from which a valid significance claim could be reproduced. Caveat: a paired test on the same fields could in principle differ from this unpaired calculation, so the flaw is that significance is asserted with no supporting test or variability evidence in the paper, not a proof that every possible paired test would be non-significant.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The best receipt score exceeds the leaderboard score by only 1.22 percentage points, about 17 of 1,388 test fields (347 receipts times 4 fields). The paper reports a single score for each model, with no repeated runs, spread, paired per-field results, or statistical test, yet describes the lead as significantly better. A simple unpaired calculation from the reported scores gives a 95% interval that includes no difference. That calculation does not prove a paired test would fail, but it shows the word significantly is unsupported by anything reported in the paper.
  - **Anchor (Results > Receipt Understanding, `text`, `parsed/paper.md`):**
    > achieve an F1 score of 0.9524
  - **Anchor (Results > Receipt Understanding, `text`, `parsed/paper.md`):**
    > which is significantly better than the first place in the competition leaderboard
  - **Anchor (Fine-tuning Dataset > The SROIE Dataset, `text`, `parsed/paper.md`):**
    > The dataset contains 626 receipts for training and 347 receipts for testing.
  - **Anchor (Fine-tuning Dataset > The SROIE Dataset, `text`, `parsed/paper.md`):**
    > Each receipt is labeled with four types of entities which are \{company, date, address, total\}.
  - **Anchor (Table 4, `table`, `parsed/paper.md`):**
    > | Baseline | Ranking $1^{st}$ in SROIE | 0.9402 | 0.9402 | 0.9402 | - |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independent recomputation from the hardcoded Table 4 and dataset numbers (p1=0.9524, p2=0.9402, n=347x4=1388 fields) confirms the ticket's arithmetic: difference=0.0122, unpaired standard error=0.008554, z=1.4263, two-sided p=0.1538, 95% interval -0.0046 to 0.0290, which includes no difference. A full-text check found only single point scores per model, with no repeated runs, run-to-run spread, paired per-field discordant counts, confidence intervals, or statistical test anywhere in the paper to support the word significantly. The ticket's caveat is correct and preserved: a paired test on the same fields could in principle differ from this unpaired calculation, so the supported flaw is that significance is asserted with no supporting test or variability evidence in the paper, not a proof that every possible paired test would be non-significant. Minor impact, as ticketed.
  - **Anchor (Results > Receipt Understanding, `text`, `parsed/paper.md`):**
    > achieve an F1 score of 0.9524
  - **Anchor (Results > Receipt Understanding, `text`, `parsed/paper.md`):**
    > which is significantly better than the first place in the competition leaderboard
  - **Anchor (Fine-tuning Dataset > The SROIE Dataset, `text`, `parsed/paper.md`):**
    > The dataset contains 626 receipts for training and 347 receipts for testing.
  - **Anchor (Fine-tuning Dataset > The SROIE Dataset, `text`, `parsed/paper.md`):**
    > Each receipt is labeled with four types of entities which are \{company, date, address, total\}.
  - **Anchor (Table 4, `table`, `parsed/paper.md`):**
    > | Baseline | Ranking $1^{st}$ in SROIE | 0.9402 | 0.9402 | 0.9402 | - |


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
