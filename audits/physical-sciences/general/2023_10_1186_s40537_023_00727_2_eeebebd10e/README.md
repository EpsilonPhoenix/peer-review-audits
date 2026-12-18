# Audit Report: A survey on deep learning tools dealing with data scarcity: definitions, challenges, solutions, tips, and applications

## Executive Summary

- **Paper ID:** `10_1186_s40537_023_00727_2_eeebebd10e`
- **Status:** `in_review`
- **Authors:** Laith Alzubaidi, Jinshuai Bai, Aiman Al-Sabaawi, José Santamaría, Ahmed Shihab Albahri, Bashar Sami Nayyef Al-dabbagh, Mohammed Abdulraheem Fadhel, Mohamed Manoufali, Jinglan Zhang, Ali Hussein Al-Timemy, Ye Duan, Amjed A. Abdullah, Laith Farhan, Yi Lu, Ashish Gupta, Felix Albu, Amin M Abbosh, Yuantong Gu
- **Year:** 2023
- **Venue:** Journal Of Big Data
- **Discipline:** Physical Sciences
- **DOI:** `10.1186/s40537-023-00727-2`
- **Paper Type:** `review_survey`
- **Identification Strategy:** None - narrative literature survey with no causal identification strategy, no primary data collection, and no statistical estimation; synthesis is qualitative/citation-based
- **Generated At:** 2026-12-18 01:17:30 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 5 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 4 |
| Total Tickets | 9 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract]: Data scarcity is a major challenge for training deep learning models: DL demands large amounts of (usually manually labelled) data, and manual annotation is costly, time-consuming and error-prone, deterring DL use in many applications.
  > Data scarcity is a major challenge when training deep learning (DL) models. DL
demands a large amount of data to achieve exceptional performance. Unfortunately,
many applications have small or inadequate data to train DL frameworks. Usually,
manual labeling is needed to provide labeled data, which typically involves human
annotators with a vast background of knowledge. This annotation process is costly,
time-consuming, and error-prone.
- **`C2`** [Survey methodology (Introduction, following Introduction)]: Survey coverage: the authors reviewed more than 630 papers mainly from 2019-2022 (mainly 2021-2022), searched mainly in IEEE, Elsevier, Nature, ACM, Wiley and Springer plus arXiv, using listed Deep Learning/data-scarcity/transfer-learning/GAN and application-specific search queries, and categorised selected papers into five groups.
  > We have reviewed the significant research papers in the field, published during 2019–
2022, mainly from the years 2021 and 2022. Our comprehensive search was mainly conducted in the six reputed publishers including IEEE, Elsevier, Nature, ACM, Wiley, and
Springer. Some papers have been chosen from ArXiv. We have reviewed more than 630
papers on the topics of the review. There are 227 papers that were published in 2022–
2023, 205 papers were published in 2021, 39 papers were published in 2020, and 45
papers were published in 2019. These statistics show that this review focused on recent
publications on the topic.
- **`C3`** [Abstract; Conclusion] (Tables: Table 1): The survey taxonomises solutions to three challenges - small datasets, imbalanced datasets, and lack of generalisation - principally Transfer Learning (TL), Self-Supervised Learning (SSL), Generative Adversarial Networks (GANs), Model Architecture (MA), Physics-Informed Neural Networks (PINN), and Deep Synthetic Minority Oversampling Technique (DeepSMOTE), plus pre-training/testing tips and trustworthy-dataset requirements.
  > This work has carried
out a holistic survey of the State-of-the-art of those techniques aimed to overcome
the challenges from small and imbalanced datasets and the lack of generalization in
DL. Specifically, our contribution highlights the pros and cons of multiple approaches
recently proposed in the field, e.g. Transfer Learning, Self-Supervised Learning, Generative Adversarial Networks, Model Architecture, Physics-Informed Neural Networks, and Deep Synthetic Minority Oversampling, among many others.
- **`C4`** [Lack of training data: issues and solutions - Transfer learning - Research problem in transfer learning for medical imaging] (Tables: Table 1): Transfer learning from ImageNet (natural colour images, 1000-class models) does not necessarily help medical imaging (grey-scale MRI/CT/X-ray, typically 2-10 classes) because of feature/domain mismatch, so same-domain pre-training on large unlabelled task-specific images followed by fine-tuning on a small labelled set is presented as more effective; the paper cites evidence that lightweight from-scratch models perform nearly as well as standard ImageNet models on medical tasks.
  > One of the solutions to address the lack of training data is employing the pre-trained
models of ImageNet for the target task. For some applications, this type of TL from
ImageNet has significantly improved the results compared with training from scratch
[257, 258]. However, for some other applications such as medical imaging applications, this type of TL from ImageNet does not help to address the issue of lack of
training data. This is due to the mismatch in learned features between the natural
image, e.g., ImageNet (color images), and medical images (gray-scale images such as
MRI, CT, and X-ray) (see Fig. 8) [213, 259].
- **`C5`** [Lack of training data: issues and solutions - Generative adversarial networks (GANs) - GAN applications - Generation of high-quality images]: GANs are presented as an effective solution to generate more data to address both lack of data and imbalanced data, illustrated with cited image-generation results such as SAGAN and BigGAN on ImageNet.
  > we believe GAN is an effective solution to generate more data to address both lack of data and imbalanced data [359–361, 379,
380].

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 5)

### [MEDIUM] BigGAN 128x128 scores omit the truncation setting and deep variant behind them (`tkt_b0ef92705759`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In 'Generation of high-quality images', the survey names the truncation trick (which trades sample variety for fidelity) and then quotes 166.5 for Inception Score and 7.4 for FID at 128x128 as what the trained BigGAN model scored, better than SAGAN above. In the cited BigGAN paper's Table 2, that exact pair is the BigGAN-deep model at the truncation setting chosen so its Inception Score matches the real validation images. Without truncation, BigGAN-deep scores 124.5 and 5.7, and the non-deep BigGAN scores 98.8 and 8.7. Because truncation deliberately reduces sample variety to raise the score, presenting the pair as an unconditional trained-model score overstates the Inception Score gain over SAGAN (52.52) and hides the condition. The direction still holds without truncation (124.5 beats 52.52 and 5.7 beats 18.65), so this distorts the size and meaning of the gain rather than reversing it.

**Evidence Anchors:**
- **Location:** Generative adversarial networks (GANs) section, GAN applications, Generation of high-quality images, BigGAN paragraph (`text`, file `parsed/paper.md`)
> to train GAN. Orthogonal regularisation was used for G to make a ‘truncation
- **Location:** Generative adversarial networks (GANs) section, GAN applications, Generation of high-quality images, BigGAN paragraph (`text`, file `parsed/paper.md`)
> trick’ that enables the control of trade-off between sample variety and fidelity by
- **Location:** Generative adversarial networks (GANs) section, GAN applications, Generation of high-quality images, BigGAN paragraph (`text`, file `parsed/paper.md`)
> class-conditional images. The model, upon being trained using ImageNet (resolution: 128 × 128), scored 166.5 and 7.4 for IS and FID, respectively; which was
- **Location:** Generative adversarial networks (GANs) section, GAN applications, Generation of high-quality images, BigGAN paragraph (`text`, file `parsed/paper.md`)
> better than the model described above.
- **Location:** Generative adversarial networks (GANs) section, GAN applications, Generation of high-quality images, SAGAN paragraph (`text`, file `parsed/paper.md`)
> hiked Inception Score (IS) to 52.52 from 36.8 for the ImageNet dataset.

**Math / Logic Trace:**

Survey-quoted pair: IS 166.5, FID 7.4; SAGAN quoted just above: IS 52.52, FID 18.65. Brock et al. Table 2 (128x128) gives no-truncation BigGAN-deep IS 124.5 / FID 5.7 and no-truncation plain BigGAN IS 98.8 / FID 8.7; the quoted 166.5 / 7.4 pair appears only for BigGAN-deep at the truncation setting where IS is matched to validation data (plain BigGAN at that setting is 166.3 / 9.6). Arithmetic in the script: quoted IS exceeds no-truncation IS by 42.0 points (33.7%) for BigGAN-deep and by 67.7 points (68.5%) for plain BigGAN, while quoted FID 7.4 is 1.7 worse than the no-truncation BigGAN-deep FID 5.7, exactly the variety-for-fidelity trade the survey mentions but does not attach to the numbers. Even so, 124.5 > 52.52 and 5.7 < 18.65, so 'better' survives unconditional scoring; hence major (distorted magnitude/condition), not critical.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In 'Generation of high-quality images', the survey names the truncation trick (which trades sample variety for fidelity) and then quotes 166.5 for Inception Score and 7.4 for FID at 128x128 as what the trained BigGAN model scored, better than SAGAN above. In the cited BigGAN paper's Table 2, that exact pair is the BigGAN-deep model at the truncation setting chosen so its Inception Score matches the real validation images. Without truncation, BigGAN-deep scores 124.5 and 5.7, and the non-deep BigGAN scores 98.8 and 8.7. Because truncation deliberately reduces sample variety to raise the score, presenting the pair as an unconditional trained-model score overstates the Inception Score gain over SAGAN (52.52) and hides the condition. The direction still holds without truncation (124.5 beats 52.52 and 5.7 beats 18.65), so this distorts the size and meaning of the gain rather than reversing it.
  - **Anchor (Generative adversarial networks (GANs) section, GAN applications, Generation of high-quality images, BigGAN paragraph, `text`, `parsed/paper.md`):**
    > to train GAN. Orthogonal regularisation was used for G to make a ‘truncation
  - **Anchor (Generative adversarial networks (GANs) section, GAN applications, Generation of high-quality images, BigGAN paragraph, `text`, `parsed/paper.md`):**
    > trick’ that enables the control of trade-off between sample variety and fidelity by
  - **Anchor (Generative adversarial networks (GANs) section, GAN applications, Generation of high-quality images, BigGAN paragraph, `text`, `parsed/paper.md`):**
    > class-conditional images. The model, upon being trained using ImageNet (resolution: 128 × 128), scored 166.5 and 7.4 for IS and FID, respectively; which was
  - **Anchor (Generative adversarial networks (GANs) section, GAN applications, Generation of high-quality images, BigGAN paragraph, `text`, `parsed/paper.md`):**
    > better than the model described above.
  - **Anchor (Generative adversarial networks (GANs) section, GAN applications, Generation of high-quality images, SAGAN paragraph, `text`, `parsed/paper.md`):**
    > hiked Inception Score (IS) to 52.52 from 36.8 for the ImageNet dataset.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently checked Brock et al. Table 2 (ImageNet 128x128): BigGAN-deep without truncation scores IS 124.5 / FID 5.7, and the surveyed pair IS 166.5 / FID 7.4 appears only for BigGAN-deep at the truncation setting where IS matches the real validation images; plain BigGAN is 98.8 / 8.7 without truncation and 166.3 / 9.6 at that setting. The survey names the truncation trade-off in general terms in the preceding sentence, but it never attaches that condition (or the deep variant) to the quoted pair, instead presenting it as what the trained model scored and as better than SAGAN (IS 52.52) above. That overstates the IS by 42.0 points versus no-truncation BigGAN-deep while FID 7.4 is worse than the no-truncation 5.7. The general mention of the trick nearby does not disclose the specific sampling condition behind these numbers, and no later Discussion/limitations text adds it. Direction versus SAGAN survives without truncation (124.5 > 52.52, 5.7 < 18.65), so this distorts magnitude and meaning rather than reversing the comparison; the reviewer's major-impact framing stands.
  - **Anchor (Generative adversarial networks (GANs) section, GAN applications, Generation of high-quality images, BigGAN paragraph, `text`, `parsed/paper.md`):**
    > to train GAN. Orthogonal regularisation was used for G to make a ‘truncation
  - **Anchor (Generative adversarial networks (GANs) section, GAN applications, Generation of high-quality images, BigGAN paragraph, `text`, `parsed/paper.md`):**
    > trick’ that enables the control of trade-off between sample variety and fidelity by
  - **Anchor (Generative adversarial networks (GANs) section, GAN applications, Generation of high-quality images, BigGAN paragraph, `text`, `parsed/paper.md`):**
    > class-conditional images. The model, upon being trained using ImageNet (resolution: 128 × 128), scored 166.5 and 7.4 for IS and FID, respectively; which was
  - **Anchor (Generative adversarial networks (GANs) section, GAN applications, Generation of high-quality images, BigGAN paragraph, `text`, `parsed/paper.md`):**
    > better than the model described above.
  - **Anchor (Generative adversarial networks (GANs) section, GAN applications, Generation of high-quality images, SAGAN paragraph, `text`, `parsed/paper.md`):**
    > hiked Inception Score (IS) to 52.52 from 36.8 for the ImageNet dataset.

### [MEDIUM] Fewer output classes cannot make the retained model heavier (`tkt_40d6a710be46`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The survey argues that ImageNet models are heavy for medical tasks because they were built for 1000 classes while medical tasks involve only 2 to 10 classes. That reasoning is backwards for the part of the model that depends on class count: a classifier head, the layer that produces class scores, needs fewer weights when there are fewer classes. The survey also explains that in feature extraction all fully connected layers are discarded and only a new classifier is trained, so the original 1000-class head is not kept. The size of the retained backbone does not follow from the number of output classes.

**Evidence Anchors:**
- **Location:** Transfer learning section, Research problem in transfer learning for medical imaging (`text`, file `parsed/paper.md`)
> These models of ImageNet were designed to classify 1000 classes. However, medical
- **Location:** Transfer learning section, Research problem in transfer learning for medical imaging (`text`, file `parsed/paper.md`)
> images are ranging between 2 and 10 classes. Therefore, it results in the use of deeply
- **Location:** Transfer learning section, Transfer learning approaches, Feature-extraction (`text`, file `parsed/paper.md`)
> Here, a well-trained CNN model is deployed to extract features for the target
- **Location:** Transfer learning section, Transfer learning approaches, Feature-extraction (`text`, file `parsed/paper.md`)
> domain from a massive dataset, such as ImageNet. All completely connected
- **Location:** Transfer learning section, Transfer learning approaches, Feature-extraction (`text`, file `parsed/paper.md`)
> layers in CNN models are discarded and all convolution layers are frozen. The
- **Location:** Transfer learning section, Transfer learning approaches, Fine-tuning (`text`, file `parsed/paper.md`)
> well-trained CNN are not frozen but their weights are updated during the training phase. Thus, the weight of convolution layers is initialized with CNN’s pre-trained weights when the classifier layers are initialized with random weights.

**Math / Logic Trace:**

The survey states that ImageNet models were designed for 1000 classes, medical images range between 2 and 10 classes, and therefore deeply heavy models result. A class-score head with d features and c classes has d*c + c parameters, which increases with c for any d>0: with 2048 features it has 2,049,000 parameters for 1000 classes, 20,490 for 10 classes and 4,098 for 2 classes, so fewer classes shrink the head by factors of 100 and 500. The survey's own feature-extraction description discards all completely connected layers and trains only a new classifier, and its fine-tuning description re-initialises classifier layers, so the 1000-class head is replaced rather than retained. Backbone heaviness (depth and width of convolutional layers) is not determined by the discarded/replaced head's class count. The standalone script computes these head sizes for two feature widths and checks the ordering.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The survey argues that ImageNet models are heavy for medical tasks because they were built for 1000 classes while medical tasks involve only 2 to 10 classes. That reasoning is backwards for the part of the model that depends on class count: a classifier head, the layer that produces class scores, needs fewer weights when there are fewer classes. The survey also explains that in feature extraction all fully connected layers are discarded and only a new classifier is trained, so the original 1000-class head is not kept. The size of the retained backbone does not follow from the number of output classes.
  - **Anchor (Transfer learning section, Research problem in transfer learning for medical imaging, `text`, `parsed/paper.md`):**
    > These models of ImageNet were designed to classify 1000 classes. However, medical
  - **Anchor (Transfer learning section, Research problem in transfer learning for medical imaging, `text`, `parsed/paper.md`):**
    > images are ranging between 2 and 10 classes. Therefore, it results in the use of deeply
  - **Anchor (Transfer learning section, Transfer learning approaches, Feature-extraction, `text`, `parsed/paper.md`):**
    > Here, a well-trained CNN model is deployed to extract features for the target
  - **Anchor (Transfer learning section, Transfer learning approaches, Feature-extraction, `text`, `parsed/paper.md`):**
    > domain from a massive dataset, such as ImageNet. All completely connected
  - **Anchor (Transfer learning section, Transfer learning approaches, Feature-extraction, `text`, `parsed/paper.md`):**
    > layers in CNN models are discarded and all convolution layers are frozen. The
  - **Anchor (Transfer learning section, Transfer learning approaches, Fine-tuning, `text`, `parsed/paper.md`):**
    > well-trained CNN are not frozen but their weights are updated during the training phase. Thus, the weight of convolution layers is initialized with CNN’s pre-trained weights when the classifier layers are initialized with random weights.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in the Transfer learning section and checked the Discussion for any qualification: none rescues the stated derivation. The survey moves from 1000 ImageNet classes versus 2-10 medical classes with 'Therefore' to 'deeply heavy models'. A class-score head has d*c+c parameters and grows with c (for 2048 features: 2,049,000 at 1000 classes, 20,490 at 10, 4,098 at 2), so fewer classes shrink that head. The survey's own feature-extraction account discards all completely connected layers, and its fine-tuning account re-initialises classifier layers, so the 1000-class head is not retained; backbone depth/width does not follow from the discarded head's class count. A charitable reading that standard backbones are heavy in practice does not supply the missing premise for the derivation as written.
  - **Anchor (Transfer learning section, Research problem in transfer learning for medical imaging, `text`, `parsed/paper.md`):**
    > These models of ImageNet were designed to classify 1000 classes. However, medical
  - **Anchor (Transfer learning section, Research problem in transfer learning for medical imaging, `text`, `parsed/paper.md`):**
    > images are ranging between 2 and 10 classes. Therefore, it results in the use of deeply
  - **Anchor (Transfer learning section, Transfer learning approaches, Feature-extraction, `text`, `parsed/paper.md`):**
    > Here, a well-trained CNN model is deployed to extract features for the target
  - **Anchor (Transfer learning section, Transfer learning approaches, Feature-extraction, `text`, `parsed/paper.md`):**
    > domain from a massive dataset, such as ImageNet. All completely connected
  - **Anchor (Transfer learning section, Transfer learning approaches, Feature-extraction, `text`, `parsed/paper.md`):**
    > layers in CNN models are discarded and all convolution layers are frozen. The
  - **Anchor (Transfer learning section, Transfer learning approaches, Fine-tuning, `text`, `parsed/paper.md`):**
    > well-trained CNN are not frozen but their weights are updated during the training phase. Thus, the weight of convolution layers is initialized with CNN’s pre-trained weights when the classifier layers are initialized with random weights.

### [MEDIUM] Little benefit is overstated as no benefit for medical imaging (`tkt_248bbb463314`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The survey says transfer from ImageNet does not help medical imaging, and that it has been proven not to significantly affect performance, with lightweight models trained from scratch performing nearly as well. Nearly as well and little benefit are not the same as no benefit. One study the survey itself cites for significant improvement from ImageNet transfer is a medical endoscopy study of polyp images, whose abstract reports an 18.9 percent accuracy improvement over a non-transfer baseline described as statistically significant. The survey's own two-row illustration also shows the ImageNet-transfer model classifying the first example correctly. Two illustrated rows, with no overall accuracy numbers, also cannot by themselves prove a general lesson about which transfer source is trustworthy.

**Evidence Anchors:**
- **Location:** Transfer learning section, Research problem in transfer learning for medical imaging (`text`, file `parsed/paper.md`)
> models of ImageNet for the target task. For some applications, this type of TL from
- **Location:** Transfer learning section, Research problem in transfer learning for medical imaging (`text`, file `parsed/paper.md`)
> ImageNet has significantly improved the results compared with training from scratch
- **Location:** Transfer learning section, Research problem in transfer learning for medical imaging (`text`, file `parsed/paper.md`)
> [257, 258]. However, for some other applications such as medical imaging applications, this type of TL from ImageNet does not help to address the issue of lack of
- **Location:** References, entry 257 (polyp image classification using transfer learning in endoscopic images) (`text`, file `parsed/document.json`)
> 257. Kim YJ, Bae JP, Chung J-W, Park DK, Kim KG, Kim YJ. New polyp image classification technique using transfer learn‐ ing of network-in-network structure in endoscopic images.
- **Location:** Transfer learning section, Research problem in transfer learning for medical imaging (`text`, file `parsed/paper.md`)
> It has been proven that different domain of TL (such as ImageNet) does not significantly affect performance on medical imaging tasks, with lightweight models
- **Location:** Transfer learning section, Research problem in transfer learning for medical imaging (`text`, file `parsed/paper.md`)
> trained from scratch performing nearly as well as standard ImageNet models [260].
- **Location:** Transfer learning section, Figure 9 discussion of two shoulder-abnormality examples (`text`, file `parsed/paper.md`)
> the first row, both models correctly predicted the image based on their confidence
- **Location:** Transfer learning section, Figure 9 discussion of two shoulder-abnormality examples (`text`, file `parsed/paper.md`)
> The second row illustrates that the first model missed the classification, while the
- **Location:** Transfer learning section, Figure 9 discussion conclusion (`text`, file `parsed/paper.md`)
> second one correctly classified the sample. This example highlights the importance of

**Math / Logic Trace:**

Three different strengths of claim are conflated. (1) The survey sentence citing references 257 and 258 says ImageNet transfer significantly improved results versus training from scratch; reference 257, by its bibliography title, is transfer learning for polyp classification in endoscopic (medical) images, and its abstract reports fine-tuning after ImageNet pre-training with an 18.9 percent accuracy improvement over a non-transfer AlexNet baseline, described as statistically significant. A benefit above zero in a cited medical example contradicts a universal does-not-help claim. (2) The Raghu et al. result paraphrased in the survey is comparative near-equivalence (lightweight models nearly as well, little benefit on the tasks studied), which is weaker than proven no significant effect for medical imaging in general. (3) Figure 9 shows the ImageNet model correct in row 1 and incorrect in row 2 (1 of 2), and same-domain correct in both (2 of 2), with no aggregate accuracy, dataset size or confidence values reported; a two-row illustration cannot establish the general importance conclusion drawn from it. The standalone script hardcodes the 1/2 versus 2/2 outcomes and the +18.9 percent cited-example improvement and checks both are above zero.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The survey says transfer from ImageNet does not help medical imaging, and that it has been proven not to significantly affect performance, with lightweight models trained from scratch performing nearly as well. Nearly as well and little benefit are not the same as no benefit. One study the survey itself cites for significant improvement from ImageNet transfer is a medical endoscopy study of polyp images, whose abstract reports an 18.9 percent accuracy improvement over a non-transfer baseline described as statistically significant. The survey's own two-row illustration also shows the ImageNet-transfer model classifying the first example correctly. Two illustrated rows, with no overall accuracy numbers, also cannot by themselves prove a general lesson about which transfer source is trustworthy.
  - **Anchor (Transfer learning section, Research problem in transfer learning for medical imaging, `text`, `parsed/paper.md`):**
    > models of ImageNet for the target task. For some applications, this type of TL from
  - **Anchor (Transfer learning section, Research problem in transfer learning for medical imaging, `text`, `parsed/paper.md`):**
    > ImageNet has significantly improved the results compared with training from scratch
  - **Anchor (Transfer learning section, Research problem in transfer learning for medical imaging, `text`, `parsed/paper.md`):**
    > [257, 258]. However, for some other applications such as medical imaging applications, this type of TL from ImageNet does not help to address the issue of lack of
  - **Anchor (References, entry 257 (polyp image classification using transfer learning in endoscopic images), `text`, `parsed/document.json`):**
    > 257. Kim YJ, Bae JP, Chung J-W, Park DK, Kim KG, Kim YJ. New polyp image classification technique using transfer learn‐ ing of network-in-network structure in endoscopic images.
  - **Anchor (Transfer learning section, Research problem in transfer learning for medical imaging, `text`, `parsed/paper.md`):**
    > It has been proven that different domain of TL (such as ImageNet) does not significantly affect performance on medical imaging tasks, with lightweight models
  - **Anchor (Transfer learning section, Research problem in transfer learning for medical imaging, `text`, `parsed/paper.md`):**
    > trained from scratch performing nearly as well as standard ImageNet models [260].
  - **Anchor (Transfer learning section, Figure 9 discussion of two shoulder-abnormality examples, `text`, `parsed/paper.md`):**
    > the first row, both models correctly predicted the image based on their confidence
  - **Anchor (Transfer learning section, Figure 9 discussion of two shoulder-abnormality examples, `text`, `parsed/paper.md`):**
    > The second row illustrates that the first model missed the classification, while the
  - **Anchor (Transfer learning section, Figure 9 discussion conclusion, `text`, `parsed/paper.md`):**
    > second one correctly classified the sample. This example highlights the importance of
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Core overstatement verified and not defended elsewhere in the survey (Discussion offers only generic caution). The survey cites [257,258] for ImageNet transfer significantly improving results versus training from scratch, then states medical-imaging TL from ImageNet 'does not help' and 'has been proven' not to significantly affect performance. Reference 257 is, by its bibliography title, transfer learning for polyp classification in endoscopic images (medical imaging), and its abstract — checked independently — reports fine-tuning after ImageNet pre-training with an 18.9% accuracy improvement over the non-transfer AlexNet baseline. That contradicts a universal zero-benefit reading. The [260] paraphrase itself says lightweight models perform 'nearly as well', i.e. near-equivalence on studied tasks, not proven no benefit for medical imaging in general. Figure 9 also shows the ImageNet model correct in row 1 and wrong in row 2 (1/2) versus same-domain 2/2, with no aggregate accuracy, so the two-row illustration cannot by itself establish the general lesson drawn from it.
  - **Anchor (Transfer learning section, Research problem in transfer learning for medical imaging, `text`, `parsed/paper.md`):**
    > models of ImageNet for the target task. For some applications, this type of TL from
  - **Anchor (Transfer learning section, Research problem in transfer learning for medical imaging, `text`, `parsed/paper.md`):**
    > ImageNet has significantly improved the results compared with training from scratch
  - **Anchor (Transfer learning section, Research problem in transfer learning for medical imaging, `text`, `parsed/paper.md`):**
    > [257, 258]. However, for some other applications such as medical imaging applications, this type of TL from ImageNet does not help to address the issue of lack of
  - **Anchor (References, entry 257 (polyp image classification using transfer learning in endoscopic images), `text`, `parsed/document.json`):**
    > 257. Kim YJ, Bae JP, Chung J-W, Park DK, Kim KG, Kim YJ. New polyp image classification technique using transfer learn‐ ing of network-in-network structure in endoscopic images.
  - **Anchor (Transfer learning section, Research problem in transfer learning for medical imaging, `text`, `parsed/paper.md`):**
    > It has been proven that different domain of TL (such as ImageNet) does not significantly affect performance on medical imaging tasks, with lightweight models
  - **Anchor (Transfer learning section, Research problem in transfer learning for medical imaging, `text`, `parsed/paper.md`):**
    > trained from scratch performing nearly as well as standard ImageNet models [260].
  - **Anchor (Transfer learning section, Figure 9 discussion of two shoulder-abnormality examples, `text`, `parsed/paper.md`):**
    > the first row, both models correctly predicted the image based on their confidence
  - **Anchor (Transfer learning section, Figure 9 discussion of two shoulder-abnormality examples, `text`, `parsed/paper.md`):**
    > The second row illustrates that the first model missed the classification, while the
  - **Anchor (Transfer learning section, Figure 9 discussion conclusion, `text`, `parsed/paper.md`):**
    > second one correctly classified the sample. This example highlights the importance of

### [LOW] LAPGAN reconstruction formula adds the detail layer at the wrong step (`tkt_feadbdfe7d85`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the LAPGAN variant description (journal p. 27), Eq. (3) defines each detail layer as the fine image minus the upscaled coarse image, so rebuilding the fine image should add the detail after upscaling. Eq. (4) instead puts the fine-sized detail inside the upsampling function, written u(I_{k+1} + h_k). That sum mixes a coarse image with a fine-sized detail, so it cannot be formed, and upsampling the detail would also change its size. The first equality in Eq. (5) repeats the same grouping. This is a localised formula error in the variant explanation; it does not change the survey's cited image-generation scores or its broad conclusion about GANs.

**Evidence Anchors:**
- **Location:** Generative adversarial networks (GANs) section, Laplacian pyramid of adversarial network (LAPGAN), Eq. (3), journal p. 27 (`text`, file `parsed/paper.md`)
> hk = Lk(I) = Gk(I) −u(Gk+1(I)) = Ik −u(Ik+1)
- **Location:** Generative adversarial networks (GANs) section, Laplacian pyramid of adversarial network (LAPGAN), Eq. (4), journal p. 27 (`text`, file `parsed/paper.md`)
> Ik = u(Ik+1 + hk)
- **Location:** Generative adversarial networks (GANs) section, Laplacian pyramid of adversarial network (LAPGAN), Eq. (5), journal p. 27 (`text`, file `parsed/paper.md`)
> Ik−1) + ̄hk) = u( ̄

**Math / Logic Trace:**

Eq. (3) gives h_k = I_k - u(I_{k+1}), where both terms on the right are fine-sized, so h_k is fine-sized. Rearranging gives I_k = u(I_{k+1}) + h_k. Printed Eq. (4) instead gives I_k = u(I_{k+1} + h_k): the inner sum adds a coarse-sized I_{k+1} to a fine-sized h_k, which is undefined, and for any linear upsampler it would equal u(I_{k+1}) + u(h_k), not u(I_{k+1}) + h_k. The standalone script uses a coarse vector of length 2 and a fine detail of length 4, recovers the detail from the correct reconstruction via Eq. (3), and shows the printed Eq. (4) fails on shape mismatch. The grouping was also checked against the rendered journal page, so it is not a text-extraction artefact.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the LAPGAN variant description (journal p. 27), Eq. (3) defines each detail layer as the fine image minus the upscaled coarse image, so rebuilding the fine image should add the detail after upscaling. Eq. (4) instead puts the fine-sized detail inside the upsampling function, written u(I_{k+1} + h_k). That sum mixes a coarse image with a fine-sized detail, so it cannot be formed, and upsampling the detail would also change its size. The first equality in Eq. (5) repeats the same grouping. This is a localised formula error in the variant explanation; it does not change the survey's cited image-generation scores or its broad conclusion about GANs.
  - **Anchor (Generative adversarial networks (GANs) section, Laplacian pyramid of adversarial network (LAPGAN), Eq. (3), journal p. 27, `text`, `parsed/paper.md`):**
    > hk = Lk(I) = Gk(I) −u(Gk+1(I)) = Ik −u(Ik+1)
  - **Anchor (Generative adversarial networks (GANs) section, Laplacian pyramid of adversarial network (LAPGAN), Eq. (4), journal p. 27, `text`, `parsed/paper.md`):**
    > Ik = u(Ik+1 + hk)
  - **Anchor (Generative adversarial networks (GANs) section, Laplacian pyramid of adversarial network (LAPGAN), Eq. (5), journal p. 27, `text`, `parsed/paper.md`):**
    > Ik−1) + ̄hk) = u( ̄
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified from Eq. (3) itself: hk = Ik - u(Ik+1), so hk is fine-sized and rearrangement requires Ik = u(Ik+1) + hk. Printed Eq. (4), Ik = u(Ik+1 + hk), instead adds a coarse-sized Ik+1 to a fine-sized hk inside the upsampler, which is dimensionally impossible and would also enlarge hk. The PDF text layer on journal p. 27 shows the same grouping, so this is not a Markdown extraction artefact; Eq. (5)'s second equality (= u(coarse) + Gk(...)) confirms the intended outside placement. No correction appears in the Discussion, footnotes, appendices, or limitations text. Localised minor formula error, correctly scoped by the reviewer.
  - **Anchor (Generative adversarial networks (GANs) section, Laplacian pyramid of adversarial network (LAPGAN), Eq. (3), journal p. 27, `text`, `parsed/paper.md`):**
    > hk = Lk(I) = Gk(I) −u(Gk+1(I)) = Ik −u(Ik+1)
  - **Anchor (Generative adversarial networks (GANs) section, Laplacian pyramid of adversarial network (LAPGAN), Eq. (4), journal p. 27, `text`, `parsed/paper.md`):**
    > Ik = u(Ik+1 + hk)
  - **Anchor (Generative adversarial networks (GANs) section, Laplacian pyramid of adversarial network (LAPGAN), Eq. (5), journal p. 27, `text`, `parsed/paper.md`):**
    > Ik−1) + ̄hk) = u( ̄
  - **Anchor (Generative adversarial networks (GANs) section, Laplacian pyramid of adversarial network (LAPGAN), Eq. (5) second equality, journal p. 27, `text`, `parsed/paper.md`):**
    > Ik−1) + Gk(zk, u( ̄

### [LOW] Table 1 misclassifies two listed studies by field and method (`tkt_fb3cd7778f2b`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 1 lists examples of transfer learning by field. In the medical imaging row, reference 287 is a wearable diabetes study that predicts blood glucose values over time, not a medical imaging study and not a transfer-learning method. In the plant diseases row, and again in the list of studies said to have improved the same-domain approach, reference 262 proposes a feed-forward network with metaheuristic feature selection for mango leaves; transfer-learning networks appear there only as comparison baselines. Listing these studies under the given fields and method overstates what they show, even though the table's reference numbers themselves contain no duplicates or gaps.

**Evidence Anchors:**
- **Location:** Table 1 caption, Some examples of TL from the literature (`table`, file `parsed/paper.md`)
> Table 1 Some examples of TL from the literature
- **Location:** Table 1, Medical imaging row (`table`, file `parsed/paper.md`)
> Medical imaging
- **Location:** Table 1, Medical imaging row (`table`, file `parsed/paper.md`)
> [22, 23, 123, 124,
- **Location:** Table 1, Medical imaging row (`table`, file `parsed/paper.md`)
> 213, 256, 286–290]
- **Location:** References, entry 287 (IoT and cloud computing in health-care, wearable device for monitoring of diabetes) (`text`, file `parsed/document.json`)
> 287. Nasser AR, Hasan AM, Humaidi AJ, Alkhayyat A, Alzubaidi L, Fadhel MA, Santamaría J, Duan Y. IoT and cloud computing in health-care: a new wearable device and cloud-based deep learning algorithm for monitoring of diabetes.
- **Location:** Table 1, Plant diseases row (`table`, file `parsed/paper.md`)
> Plant diseases
- **Location:** Table 1, Plant diseases row (`table`, file `parsed/paper.md`)
> [262, 298–303]
- **Location:** Transfer learning section, list of articles said to have improved the same-domain solutions (`text`, file `parsed/paper.md`)
> articles have improved the effectiveness of these solutions for medical images and
- **Location:** Transfer learning section, list of articles said to have improved the same-domain solutions (`text`, file `parsed/paper.md`)
> other domains [22, 123, 164, 261–265].
- **Location:** References, entry 262 (early disease classification of mango leaves using feed-forward neural network and hybrid metaheuristic feature selection) (`text`, file `parsed/document.json`)
> 262. Pham TN, Van Tran L, Dao SVT. Early disease classification of mango leaves using feed-forward neural network and hybrid metaheuristic feature selection.

**Math / Logic Trace:**

Table 1 medical imaging row expands to 11 references including 286-290, hence including 287. The bibliography title for 287 describes a wearable device and cloud-based algorithm for monitoring diabetes; its abstract confirms continuous glucose monitoring with a cascaded RNN-RBM model predicting glucose levels 30 minutes ahead, with no medical images and no transfer-learning method. The plant diseases row expands to 7 references including 262, and the same-domain sentence lists 261-265, hence also 262. The bibliography title for 262 describes a feed-forward neural network with hybrid metaheuristic feature selection; its abstract confirms that this non-transfer network is the proposed method (89.41 percent) and that AlexNet, VGG16 and ResNet-50 enhanced with transfer learning are comparison baselines (78.64, 79.92 and 84.88 percent). The standalone script expands all Table 1 ranges (70 entries, all unique, no gaps in 279-338) and locates 287 in the 11-entry medical row and 262 in the 7-entry plant row, showing the error is study classification, not range arithmetic.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 1 lists examples of transfer learning by field. In the medical imaging row, reference 287 is a wearable diabetes study that predicts blood glucose values over time, not a medical imaging study and not a transfer-learning method. In the plant diseases row, and again in the list of studies said to have improved the same-domain approach, reference 262 proposes a feed-forward network with metaheuristic feature selection for mango leaves; transfer-learning networks appear there only as comparison baselines. Listing these studies under the given fields and method overstates what they show, even though the table's reference numbers themselves contain no duplicates or gaps.
  - **Anchor (Table 1 caption, Some examples of TL from the literature, `table`, `parsed/paper.md`):**
    > Table 1 Some examples of TL from the literature
  - **Anchor (Table 1, Medical imaging row, `table`, `parsed/paper.md`):**
    > Medical imaging
  - **Anchor (Table 1, Medical imaging row, `table`, `parsed/paper.md`):**
    > [22, 23, 123, 124,
  - **Anchor (Table 1, Medical imaging row, `table`, `parsed/paper.md`):**
    > 213, 256, 286–290]
  - **Anchor (References, entry 287 (IoT and cloud computing in health-care, wearable device for monitoring of diabetes), `text`, `parsed/document.json`):**
    > 287. Nasser AR, Hasan AM, Humaidi AJ, Alkhayyat A, Alzubaidi L, Fadhel MA, Santamaría J, Duan Y. IoT and cloud computing in health-care: a new wearable device and cloud-based deep learning algorithm for monitoring of diabetes.
  - **Anchor (Table 1, Plant diseases row, `table`, `parsed/paper.md`):**
    > Plant diseases
  - **Anchor (Table 1, Plant diseases row, `table`, `parsed/paper.md`):**
    > [262, 298–303]
  - **Anchor (Transfer learning section, list of articles said to have improved the same-domain solutions, `text`, `parsed/paper.md`):**
    > articles have improved the effectiveness of these solutions for medical images and
  - **Anchor (Transfer learning section, list of articles said to have improved the same-domain solutions, `text`, `parsed/paper.md`):**
    > other domains [22, 123, 164, 261–265].
  - **Anchor (References, entry 262 (early disease classification of mango leaves using feed-forward neural network and hybrid metaheuristic feature selection), `text`, `parsed/document.json`):**
    > 262. Pham TN, Van Tran L, Dao SVT. Early disease classification of mango leaves using feed-forward neural network and hybrid metaheuristic feature selection.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified against Table 1 (no footnotes in the extracted table and no caveat in the Discussion) and the cited papers' abstracts. The Medical imaging row expands 286-290, hence includes 287, whose title is a wearable/cloud diabetes-monitoring study; its abstract describes continuous glucose prediction 30 minutes ahead with a cascaded RNN-RBM model — no medical images and no transfer-learning method. The Plant diseases row includes 262, and the same-domain sentence lists 261-265, hence also 262; its title/abstract describe the proposed method as a feed-forward network with hybrid metaheuristic feature selection (89.41%), with AlexNet/VGG16/ResNet-50 enhanced with transfer learning used only as comparison baselines (78.64%, 79.92%, 84.88%). The ticket correctly scopes this as study classification, not range arithmetic (Table 1 ranges themselves have no duplicates/gaps).
  - **Anchor (Table 1 caption, Some examples of TL from the literature, `table`, `parsed/paper.md`):**
    > Table 1 Some examples of TL from the literature
  - **Anchor (Table 1, Medical imaging row, `table`, `parsed/paper.md`):**
    > Medical imaging
  - **Anchor (Table 1, Medical imaging row, `table`, `parsed/paper.md`):**
    > [22, 23, 123, 124,
  - **Anchor (Table 1, Medical imaging row, `table`, `parsed/paper.md`):**
    > 213, 256, 286–290]
  - **Anchor (References, entry 287 (IoT and cloud computing in health-care, wearable device for monitoring of diabetes), `text`, `parsed/document.json`):**
    > 287. Nasser AR, Hasan AM, Humaidi AJ, Alkhayyat A, Alzubaidi L, Fadhel MA, Santamaría J, Duan Y. IoT and cloud computing in health-care: a new wearable device and cloud-based deep learning algorithm for monitoring of diabetes.
  - **Anchor (Table 1, Plant diseases row, `table`, `parsed/paper.md`):**
    > Plant diseases
  - **Anchor (Table 1, Plant diseases row, `table`, `parsed/paper.md`):**
    > [262, 298–303]
  - **Anchor (Transfer learning section, list of articles said to have improved the same-domain solutions, `text`, `parsed/paper.md`):**
    > articles have improved the effectiveness of these solutions for medical images and
  - **Anchor (Transfer learning section, list of articles said to have improved the same-domain solutions, `text`, `parsed/paper.md`):**
    > other domains [22, 123, 164, 261–265].
  - **Anchor (References, entry 262 (early disease classification of mango leaves using feed-forward neural network and hybrid metaheuristic feature selection), `text`, `parsed/document.json`):**
    > 262. Pham TN, Van Tran L, Dao SVT. Early disease classification of mango leaves using feed-forward neural network and hybrid metaheuristic feature selection.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (4)

### [HIGH] Yearly counts do not add up to the stated total (`tkt_3a2bc0ae37ae`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the Survey methodology section the paper says it reviewed more than 630 papers, then gives yearly counts of 227 papers for 2022-2023, 205 for 2021, 39 for 2020 and 45 for 2019. Those four counts sum to 516, at least 115 fewer than the smallest total that is more than 630. Either the stated total, one or more yearly counts, or a whole group of papers from other years is missing or wrong, so the claimed size and coverage of the review cannot be trusted as written.

**Evidence Anchors:**
- **Location:** Survey methodology (`text`)
> We have reviewed more than 630
- **Location:** Survey methodology (`text`)
> papers on the topics of the review. There are 227 papers that were published in 2022–
- **Location:** Survey methodology (`text`)
> 2023, 205 papers were published in 2021, 39 papers were published in 2020, and 45
- **Location:** Survey methodology (`text`)
> papers were published in 2019.

**Math / Logic Trace:**

227 + 205 + 39 + 45 = 516. 'More than 630' means at least 631 papers. 631 - 516 = 115, so at least 115 papers are unexplained by the yearly breakdown that is presented as the breakdown of the reviewed papers. If the missing papers were from years outside 2019-2023, that would also contradict the stated 2019-2022 window in the same paragraph.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the Survey methodology section the paper says it reviewed more than 630 papers, then gives yearly counts of 227 papers for 2022-2023, 205 for 2021, 39 for 2020 and 45 for 2019. Those four counts sum to 516, at least 115 fewer than the smallest total that is more than 630. Either the stated total, one or more yearly counts, or a whole group of papers from other years is missing or wrong, so the claimed size and coverage of the review cannot be trusted as written.
  - **Anchor (Survey methodology, `text`):**
    > We have reviewed more than 630
  - **Anchor (Survey methodology, `text`):**
    > papers on the topics of the review. There are 227 papers that were published in 2022–
  - **Anchor (Survey methodology, `text`):**
    > 2023, 205 papers were published in 2021, 39 papers were published in 2020, and 45
  - **Anchor (Survey methodology, `text`):**
    > papers were published in 2019.

### [MEDIUM] Stated publication window excludes 2023 but the counts include 2023 (`tkt_9b3f9e07804f`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `sample_size_drift`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The same paragraph first says the reviewed papers were published during 2019-2022, mainly from 2021 and 2022. The next sentences then count 227 papers published in 2022-2023. The year 2023 is outside the stated window, and putting 2022 and 2023 in one combined bucket makes it impossible to tell how many papers fall outside the window or to check the claim that the review mainly covers 2021 and 2022. The window or the bucket needs correction and splitting.

**Evidence Anchors:**
- **Location:** Survey methodology (`text`)
> We have reviewed the significant research papers in the field, published during 2019–
- **Location:** Survey methodology (`text`)
> 2022, mainly from the years 2021 and 2022. Our comprehensive search was mainly conducted in the six reputed publishers including IEEE, Elsevier, Nature, ACM, Wiley, and
- **Location:** Survey methodology (`text`)
> papers on the topics of the review. There are 227 papers that were published in 2022–
- **Location:** Survey methodology (`text`)
> 2023, 205 papers were published in 2021, 39 papers were published in 2020, and 45

**Math / Logic Trace:**

Stated window = {2019, 2020, 2021, 2022}. Breakdown years = {2019, 2020, 2021, 2022, 2023} because the first bucket is labelled 2022-2023. 2023 is in the breakdown but not in the stated window. The combined bucket of 227 papers does not state how many are from 2022 and how many from 2023, so neither the outside-window share nor the mainly-2021-and-2022 claim can be verified from the text.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The same paragraph first says the reviewed papers were published during 2019-2022, mainly from 2021 and 2022. The next sentences then count 227 papers published in 2022-2023. The year 2023 is outside the stated window, and putting 2022 and 2023 in one combined bucket makes it impossible to tell how many papers fall outside the window or to check the claim that the review mainly covers 2021 and 2022. The window or the bucket needs correction and splitting.
  - **Anchor (Survey methodology, `text`):**
    > We have reviewed the significant research papers in the field, published during 2019–
  - **Anchor (Survey methodology, `text`):**
    > 2022, mainly from the years 2021 and 2022. Our comprehensive search was mainly conducted in the six reputed publishers including IEEE, Elsevier, Nature, ACM, Wiley, and
  - **Anchor (Survey methodology, `text`):**
    > papers on the topics of the review. There are 227 papers that were published in 2022–
  - **Anchor (Survey methodology, `text`):**
    > 2023, 205 papers were published in 2021, 39 papers were published in 2020, and 45

### [MEDIUM] One search phrase joins its terms in a way that changes its meaning (`tkt_f4ea55b619cf`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** One listed search combines Deep Learning with detection, classification, segmentation and Localization without grouping the last four words together. Under the usual search rules, where AND is applied before OR, the search as written means Deep Learning with detection, OR classification alone, OR segmentation alone, OR Localization alone. That would fetch any paper mentioning classification even if it never mentions Deep Learning. Every other Deep Learning search in the list keeps Deep Learning paired with a single topic, so this one search cannot be re-run exactly as written to reproduce the intended set.

**Evidence Anchors:**
- **Location:** Survey methodology (`text`)
> Learning”) AND (“learning techniques”), (“Deep Learning” AND “detection” OR “classification” OR “segmentation” OR “Localization”), (“Deep Learning” AND “lack of

**Math / Logic Trace:**

As written: (Deep Learning AND detection) OR classification OR segmentation OR Localization. Grouped reading apparently intended by the surrounding list: Deep Learning AND (detection OR classification OR segmentation OR Localization). Example Deep Learning=False, classification=True, all others False: as written = True, grouped = False. Enumerating all 32 truth assignments, the two readings differ in 14 cases, all with Deep Learning absent and at least one of classification, segmentation or Localization present.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** One listed search combines Deep Learning with detection, classification, segmentation and Localization without grouping the last four words together. Under the usual search rules, where AND is applied before OR, the search as written means Deep Learning with detection, OR classification alone, OR segmentation alone, OR Localization alone. That would fetch any paper mentioning classification even if it never mentions Deep Learning. Every other Deep Learning search in the list keeps Deep Learning paired with a single topic, so this one search cannot be re-run exactly as written to reproduce the intended set.
  - **Anchor (Survey methodology, `text`):**
    > Learning”) AND (“learning techniques”), (“Deep Learning” AND “detection” OR “classification” OR “segmentation” OR “Localization”), (“Deep Learning” AND “lack of

### [LOW] Same search phrase is listed twice (`tkt_fe855e9819ea`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The list of searches in the Survey methodology section includes the Civil Structural Health Monitoring search with Deep Learning twice, once before the Meteorology search and again right after it. Counting the entries as listed gives 33 entries but only 32 different searches. Repeating a search would not change the results if it were run again, so this is a small error, but it shows the reported search list was not cleaned up before publication.

**Evidence Anchors:**
- **Location:** Survey methodology (`text`)
> (“Deep Learning” AND “Civil Structural Health Monitoring”), (“Deep Learning” AND
- **Location:** Survey methodology (`text`)
> “Meteorology”), (“Deep Learning” AND “Civil Structural Health Monitoring”),(“Deep

**Math / Logic Trace:**

Transcribing the 33 listed entries and counting identical entries gives: listed = 33, distinct = 32, and the only duplicate is the Deep Learning and Civil Structural Health Monitoring query, which occurs 2 times. The two quoted fragments show the same phrase appearing on consecutive lines of the search list, separated only by the Meteorology search.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The list of searches in the Survey methodology section includes the Civil Structural Health Monitoring search with Deep Learning twice, once before the Meteorology search and again right after it. Counting the entries as listed gives 33 entries but only 32 different searches. Repeating a search would not change the results if it were run again, so this is a small error, but it shows the reported search list was not cleaned up before publication.
  - **Anchor (Survey methodology, `text`):**
    > (“Deep Learning” AND “Civil Structural Health Monitoring”), (“Deep Learning” AND
  - **Anchor (Survey methodology, `text`):**
    > “Meteorology”), (“Deep Learning” AND “Civil Structural Health Monitoring”),(“Deep


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
