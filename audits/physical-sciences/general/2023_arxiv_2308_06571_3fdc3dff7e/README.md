# Audit Report: ModelScope Text-to-Video Technical Report

## Executive Summary

- **Paper ID:** `arxiv_2308_06571_3fdc3dff7e`
- **Status:** `in_review`
- **Authors:** Jiuniu Wang, Hangjie Yuan, Dayou Chen, Yingya Zhang, Xiang Wang, Shiwei Zhang
- **Year:** 2023
- **Venue:** arXiv
- **Discipline:** Physical Sciences
- **DOI:** `10.48550/arxiv.2308.06571`
- **arXiv ID:** `2308.06571`
- **Paper Type:** `methodological`
- **Identification Strategy:** No causal identification strategy; methodological model paper with zero-shot benchmark evaluation on MSR-VTT. ModelScopeT2V is initialized from Stable Diffusion 2.1, trained on LAION-5B (LAION2B-en subset) image-text pairs and WebVid video-text pairs, and evaluated zero-shot on MSR-VTT against published baselines using FID-vid and FVD on 2,048 randomly selected test clips and CLIPSIM on nearly 60k test captions, as summarized in Table 1.
- **Generated At:** 2026-12-18 02:12:57 UTC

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
| In Progress | 5 |
| Total Tickets | 11 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract] (Tables: table_1): ModelScopeT2V demonstrates superior performance over state-of-the-art methods across three evaluation metrics (FID-vid, FVD, and CLIPSIM) on MSR-VTT.
  > The model demonstrates superior performance over state-of-the-art methods across three evaluation metrics.
- **`C2`** [Abstract; Methodology / Training details]: ModelScopeT2V comprises 1.7 billion parameters in total (VQGAN, text encoder, and denoising UNet), with about 0.5 billion parameters dedicated to temporal capabilities; the body states temporal blocks are 552 million of 1,345 million UNet parameters, described as 39% of UNet parameters.
  > totally comprising 1.7 billion parameters, in which 0.5 billion parameters are dedicated to temporal capabilities.
- **`C3`** [Methodology / Spatio-temporal block; Experiments / Training details]: Employing both temporal convolution and temporal attention in the spatio-temporal block achieves superior temporal modeling over using either temporal component alone.
  > We take a step further by employing both the temporal convolution and the temporal attention, which facilitates the ModelScopeT2V to achieve superior temporal modeling.
- **`C4`** [Introduction; Methodology / Multi-frame training]: A multi-frame training strategy that jointly uses image-text and video-text paired datasets enhances semantic richness, avoids catastrophic forgetting of image-domain expertise from Stable Diffusion initialization, and improves video generation.
  > we propose a multi-frame training strategy that utilizes both the image-text and video-text paired datasets, thereby enhancing the model's semantic richness.
- **`C5`** [Experiments / Main results (Quantitative results); Table 1] (Tables: table_1): On MSR-VTT zero-shot evaluation, ModelScopeT2V achieves the best reported FID-vid (11.09) and FVD (550) among compared methods, and a competitive CLIPSIM score of 0.2930, only marginally below Make-A-Video at 0.3049.
  > Our model also obtains a competitive score of 0.2930 on CLIPSIM, suggesting that our generated videos are semantically similar to the text prompts.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 6)

### [HIGH] Qualitative comparison protocol is misdescribed (frame count, shape and resolution) (`tkt_b8927941f9e7`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The qualitative section says the comparison is fair because all three methods generate 16-frame videos, that frames with the same frame index are shown in the same column, and that Imagen Video has a 2:5 shape while the other two are 1:1. None of this matches the figures or the cited competitor papers. The Imagen Video panels are wide 1280 by 768 frames (a 5:3 shape), shown at the same width but only about 60 percent of the height of the square ModelScopeT2V panels, and each Imagen Video frame has 15 times as many pixels as a 256 by 256 ModelScopeT2V frame. The Make-A-Video panels are 512 by 512 frames shown at exactly the same square size as the 256 by 256 ModelScopeT2V panels, so they carry 4 times as many pixels. The cited Imagen Video paper reports its final videos as 128 frames at 24 frames per second, and the cited Make-A-Video paper describes interpolating its 16 base frames up to 76 frames for its experiments, so the downloaded webpage videos are not all 16-frame outputs and their columns cannot be literal same-index frames. The paper gives no frame rate or sampled-frame times for the rival videos, so duration fairness and motion comparisons across sparse six-frame strips cannot be verified as stated, and the later claim that Imagen Video looks more vivid because of its text encoder, model size and training data ignores the large sharpness and framing differences.

**Evidence Anchors:**
- **Location:** Experiments / Qualitative results (`text`)
> This comparison is fair in terms of video duration, as all three methods (\ie, Make-A-Video, Imagen Video, and ModelScopeT2V) generate 16-frame videos aligned with given texts.
- **Location:** Experiments / Qualitative results (`text`)
> One difference is that Imagen Video generates videos with a aspect ratio of $2:5$, while the other two generate videos with a aspect ratio of $1:1$.
- **Location:** Experiments / Qualitative results (`text`)
> To facilitate comparison with Make-A-Video and Imagen Video, generated video frames with the same frame index are presented in the same column with ModelScopeT2V.
- **Location:** Experiments / Qualitative results (`text`)
> Six frames are uniformly sampled from each video for comparison.
- **Location:** Experiments / Qualitative results (`text`)
> The videos generated by Make-A-Video \cite{singer2022make-a-video}\footnote{https://makeavideo.studio} and Imagen Video \cite{ho2022imagenvideo}\footnote{https://imagen.research.google/video} were downloaded from their official webpages.
- **Location:** Experiments / Qualitative results (`text`)
> It's worth noting that the superior performance of Imagen Video can be attributed to the employment of the T5 text encoder, a base model with a larger number of parameters, and a larger-scale training dataset, which is not utilized in ModelScopeT2V.

**Math / Logic Trace:**

Aspect: claimed width/height for Imagen Video is 2/5 = 0.40, but the panels are 1280x768, so width/height = 1280/768 = 1.6667 = 5:3, a 4.17-fold discrepancy from the stated 2:5. Displayed size in the Imagen Video comparison figure is 99.2 x 59.5 points for Imagen Video versus 99.2 x 99.2 points for ModelScopeT2V at the same column width, so the Imagen Video tiles have only 59.5/99.2 = 0.60 of the height and area. Per-frame pixels: Imagen Video 1280*768 = 983040 versus ModelScopeT2V 256*256 = 65536 (15.0x); Make-A-Video 512*512 = 262144 versus 65536 (4.0x), displayed at the identical square size. Frame counts: ModelScopeT2V uses 16 frames at 3 fps in its own evaluation description (uniform six samples would be indices 0,3,6,9,12,15, spaced 1.0 s apart), whereas Imagen Video's cited paper reports 128 final frames at 24 fps (uniform six samples would be indices 0, 25.4, 50.8, 76.2, 101.6, 127) and Make-A-Video's cited paper reports interpolating 16 base frames to 76 frames. Hence 'all generate 16-frame videos' and 'same frame index' are false for the downloaded final videos as written, and no frame rates or sampled indices are given to verify the fairness claim. The vividness attribution also omits the 15x pixel-count and different field-of-view confounds.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The qualitative section says the comparison is fair because all three methods generate 16-frame videos, that frames with the same frame index are shown in the same column, and that Imagen Video has a 2:5 shape while the other two are 1:1. None of this matches the figures or the cited competitor papers. The Imagen Video panels are wide 1280 by 768 frames (a 5:3 shape), shown at the same width but only about 60 percent of the height of the square ModelScopeT2V panels, and each Imagen Video frame has 15 times as many pixels as a 256 by 256 ModelScopeT2V frame. The Make-A-Video panels are 512 by 512 frames shown at exactly the same square size as the 256 by 256 ModelScopeT2V panels, so they carry 4 times as many pixels. The cited Imagen Video paper reports its final videos as 128 frames at 24 frames per second, and the cited Make-A-Video paper describes interpolating its 16 base frames up to 76 frames for its experiments, so the downloaded webpage videos are not all 16-frame outputs and their columns cannot be literal same-index frames. The paper gives no frame rate or sampled-frame times for the rival videos, so duration fairness and motion comparisons across sparse six-frame strips cannot be verified as stated, and the later claim that Imagen Video looks more vivid because of its text encoder, model size and training data ignores the large sharpness and framing differences.
  - **Anchor (Experiments / Qualitative results, `text`):**
    > This comparison is fair in terms of video duration, as all three methods (\ie, Make-A-Video, Imagen Video, and ModelScopeT2V) generate 16-frame videos aligned with given texts.
  - **Anchor (Experiments / Qualitative results, `text`):**
    > One difference is that Imagen Video generates videos with a aspect ratio of $2:5$, while the other two generate videos with a aspect ratio of $1:1$.
  - **Anchor (Experiments / Qualitative results, `text`):**
    > To facilitate comparison with Make-A-Video and Imagen Video, generated video frames with the same frame index are presented in the same column with ModelScopeT2V.
  - **Anchor (Experiments / Qualitative results, `text`):**
    > Six frames are uniformly sampled from each video for comparison.
  - **Anchor (Experiments / Qualitative results, `text`):**
    > The videos generated by Make-A-Video \cite{singer2022make-a-video}\footnote{https://makeavideo.studio} and Imagen Video \cite{ho2022imagenvideo}\footnote{https://imagen.research.google/video} were downloaded from their official webpages.
  - **Anchor (Experiments / Qualitative results, `text`):**
    > It's worth noting that the superior performance of Imagen Video can be attributed to the employment of the T5 text encoder, a base model with a larger number of parameters, and a larger-scale training dataset, which is not utilized in ModelScopeT2V.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. I inspected the embedded images and displayed sizes in the two figure PDFs: ModelScopeT2V panels are 256x256, Make-A-Video panels are 512x512 shown at the same 99.2pt square size (4x the pixels), and Imagen Video panels are 1280x768 shown at 99.2x59.5pt (15x the pixels of 256x256, 0.60 of the height/area). 1280/768 = 1.667 (5:3), which matches neither orientation of the stated 2:5 ratio. The cited rival papers report final outputs of 128 frames at 24 fps for Imagen Video and, for Make-A-Video, interpolation of 16 base frames with skip 5 to 76 frames, while this paper states the rival videos were downloaded from official webpages and six frames were uniformly sampled from each. The claims that all three generate 16-frame videos and that same-index frames are shown in the same column are therefore false for the downloaded final videos, and no rival frame rates or sample times are given. No footnote, discussion, or rendered-text defense addresses this; the commented-out base-module line in the LaTeX source describes a sub-module, not the downloaded final videos.
  - **Anchor (Experiments / Qualitative results, `text`):**
    > This comparison is fair in terms of video duration, as all three methods (\ie, Make-A-Video, Imagen Video, and ModelScopeT2V) generate 16-frame videos aligned with given texts.
  - **Anchor (Experiments / Qualitative results, `text`):**
    > One difference is that Imagen Video generates videos with a aspect ratio of $2:5$, while the other two generate videos with a aspect ratio of $1:1$.
  - **Anchor (Experiments / Qualitative results, `text`):**
    > To facilitate comparison with Make-A-Video and Imagen Video, generated video frames with the same frame index are presented in the same column with ModelScopeT2V.
  - **Anchor (Experiments / Qualitative results, `text`):**
    > Six frames are uniformly sampled from each video for comparison.
  - **Anchor (Experiments / Qualitative results, `text`):**
    > The videos generated by Make-A-Video \cite{singer2022make-a-video}\footnote{https://makeavideo.studio} and Imagen Video \cite{ho2022imagenvideo}\footnote{https://imagen.research.google/video} were downloaded from their official webpages.

### [HIGH] General motion and realism advantages over Make-A-Video are asserted from three showcase clips without selection disclosure or measurement (`tkt_a824a7ccbea0`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Make-A-Video comparison figure shows only three prompts, and the rival clips were downloaded from the rival's official webpage, i.e. showcase examples chosen by the competitor. The paper does not say how many ModelScopeT2V generations were tried for the same prompts, what settings or seeds were used, or how its examples were selected, so the selection process is asymmetric and undisclosed. From these three examples the text nevertheless claims a superior degree of realism for its robot and dog, attributes that advantage to joint training with image-text pairs, blames the rival's use of image CLIP embeddings for less dynamic motion in the third example, and concludes in general that ModelScopeT2V demonstrates a wider range of motion. The displayed frames do not carry those general or causal conclusions: in the robot example the ModelScopeT2V robot stays centred and largely standing while the background signs change abruptly from frame to frame, whereas the rival robots show varied dancing poses; in the dog example the ModelScopeT2V dog turns away and in the later frames only its cape and rear are readable, whereas the rival dog remains visible flying towards the camera in every frame; and in the third example the text itself admits the rival depiction is more closely aligned with the storm prompt. Six sparse frames per clip, with no motion or realism measurement, no blind comparison and no ablation, cannot support a general motion advantage or either causal attribution.

**Evidence Anchors:**
- **Location:** Experiments / Qualitative results, Make-A-Video comparison figure caption (`text`)
> We present three examples, each displaying the provided prompt, the video generated by Make-A-Video and the video generated by ModelScopeT2V.
- **Location:** Experiments / Qualitative results (`text`)
> The videos generated by Make-A-Video \cite{singer2022make-a-video}\footnote{https://makeavideo.studio} and Imagen Video \cite{ho2022imagenvideo}\footnote{https://imagen.research.google/video} were downloaded from their official webpages.
- **Location:** Experiments / Qualitative results (`text`)
> However, the ``robot'' in the first example and the ``dog'' in the second example generated by ModelScopeT2V exhibit a superior degree of realism.
- **Location:** Experiments / Qualitative results (`text`)
> We attribute this advantage to our model's joint training with image-text pairs, which enhances its comprehension of the correspondence between textual and visual data.
- **Location:** Experiments / Qualitative results (`text`)
> In the third example, while the ``industrial site'' generated by Make-A-Video is more closely aligned with the prompt, depicting the overall scene of a ``storm'', ModelScopeT2V produces a distinctive interpretation showcasing two ``abandoned'' factories and a gray sky, captured from various camera angles.
- **Location:** Experiments / Qualitative results (`text`)
> This difference stems from Make-A-Video's use of image CLIP embedding to generate videos, which can result in less dynamic motion information.
- **Location:** Experiments / Qualitative results (`text`)
> In general, ModelScopeT2V demonstrates a wider range of motion in its generated videos, distinguishing it from Make-A-Video.

**Math / Logic Trace:**

Logic trace, example by example from the six displayed frames in each row: (1) Robot dancing in Times Square - Make-A-Video rows show different dancing arm/leg poses across frames; ModelScopeT2V rows keep one robot centred facing the camera with small pose change while the surrounding billboards change abruptly, so large frame-to-frame background change is not evidence of wider subject motion and no realism score is defined or measured. (2) Dog in a superhero outfit flying - Make-A-Video dog stays readable and front-facing in all six frames; ModelScopeT2V dog faces the camera in the first three frames, then turns away so that frames 4-6 mainly show cape, body side and rear, i.e. the subject leaves readable view rather than demonstrating superior realism. (3) Abandoned industrial site during a storm - the text concedes the rival aligns more closely with the prompt, which contradicts a blanket superiority reading based on the same three examples. Selection logic: n=3 prompts per competitor, rival clips admittedly downloaded from official webpages (competitor-selected showcases), ModelScopeT2V generation count/seeds/selection rule undisclosed, temporally sparse sampling (about one second between ModelScopeT2V samples at its stated 3 fps), and no ablation toggling joint image-text training or CLIP embedding. General and causal claims therefore exceed the evidence; at most the figure shows three individual outcomes.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Make-A-Video comparison figure shows only three prompts, and the rival clips were downloaded from the rival's official webpage, i.e. showcase examples chosen by the competitor. The paper does not say how many ModelScopeT2V generations were tried for the same prompts, what settings or seeds were used, or how its examples were selected, so the selection process is asymmetric and undisclosed. From these three examples the text nevertheless claims a superior degree of realism for its robot and dog, attributes that advantage to joint training with image-text pairs, blames the rival's use of image CLIP embeddings for less dynamic motion in the third example, and concludes in general that ModelScopeT2V demonstrates a wider range of motion. The displayed frames do not carry those general or causal conclusions: in the robot example the ModelScopeT2V robot stays centred and largely standing while the background signs change abruptly from frame to frame, whereas the rival robots show varied dancing poses; in the dog example the ModelScopeT2V dog turns away and in the later frames only its cape and rear are readable, whereas the rival dog remains visible flying towards the camera in every frame; and in the third example the text itself admits the rival depiction is more closely aligned with the storm prompt. Six sparse frames per clip, with no motion or realism measurement, no blind comparison and no ablation, cannot support a general motion advantage or either causal attribution.
  - **Anchor (Experiments / Qualitative results, Make-A-Video comparison figure caption, `text`):**
    > We present three examples, each displaying the provided prompt, the video generated by Make-A-Video and the video generated by ModelScopeT2V.
  - **Anchor (Experiments / Qualitative results, `text`):**
    > The videos generated by Make-A-Video \cite{singer2022make-a-video}\footnote{https://makeavideo.studio} and Imagen Video \cite{ho2022imagenvideo}\footnote{https://imagen.research.google/video} were downloaded from their official webpages.
  - **Anchor (Experiments / Qualitative results, `text`):**
    > However, the ``robot'' in the first example and the ``dog'' in the second example generated by ModelScopeT2V exhibit a superior degree of realism.
  - **Anchor (Experiments / Qualitative results, `text`):**
    > We attribute this advantage to our model's joint training with image-text pairs, which enhances its comprehension of the correspondence between textual and visual data.
  - **Anchor (Experiments / Qualitative results, `text`):**
    > In the third example, while the ``industrial site'' generated by Make-A-Video is more closely aligned with the prompt, depicting the overall scene of a ``storm'', ModelScopeT2V produces a distinctive interpretation showcasing two ``abandoned'' factories and a gray sky, captured from various camera angles.
  - **Anchor (Experiments / Qualitative results, `text`):**
    > This difference stems from Make-A-Video's use of image CLIP embedding to generate videos, which can result in less dynamic motion information.
  - **Anchor (Experiments / Qualitative results, `text`):**
    > In general, ModelScopeT2V demonstrates a wider range of motion in its generated videos, distinguishing it from Make-A-Video.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified from the text and the displayed frames. The figure caption states there are only three examples, the rival clips were downloaded from official webpages, and the text gives no ModelScopeT2V generation count, seeds, settings, or selection rule; a full-text search finds no ablation, motion/realism measurement, or blind comparison. Yet the text claims superior realism for its robot and dog, attributes that to joint image-text training, attributes the third example's difference to Make-A-Video's image CLIP embedding, and generalizes to a wider range of motion in general. My inspection of the frames corroborates the ticket's reading: the ModelScopeT2V robot stays centered and largely standing facing the camera while background signs change abruptly, whereas the Make-A-Video robots show varied dancing poses; the ModelScopeT2V superhero dog faces the camera then turns away so frames 4-6 mainly show cape and rear, whereas the Make-A-Video dog remains readable and front-facing in all six frames; and the text concedes Make-A-Video aligns more closely with the storm prompt in the third example. Three asymmetrically selected examples with six sparse frames cannot support the general or causal conclusions.
  - **Anchor (Experiments / Qualitative results, Make-A-Video comparison figure caption, `text`):**
    > We present three examples, each displaying the provided prompt, the video generated by Make-A-Video and the video generated by ModelScopeT2V.
  - **Anchor (Experiments / Qualitative results, `text`):**
    > However, the ``robot'' in the first example and the ``dog'' in the second example generated by ModelScopeT2V exhibit a superior degree of realism.
  - **Anchor (Experiments / Qualitative results, `text`):**
    > We attribute this advantage to our model's joint training with image-text pairs, which enhances its comprehension of the correspondence between textual and visual data.
  - **Anchor (Experiments / Qualitative results, `text`):**
    > This difference stems from Make-A-Video's use of image CLIP embedding to generate videos, which can result in less dynamic motion information.
  - **Anchor (Experiments / Qualitative results, `text`):**
    > In general, ModelScopeT2V demonstrates a wider range of motion in its generated videos, distinguishing it from Make-A-Video.

### [HIGH] Stock-photo watermark is visible across ModelScopeT2V frames in both comparison figures but is never mentioned (`tkt_a4277690fbd1`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Across the ModelScopeT2V row of the superhero-dog example in the Make-A-Video comparison figure, semi-transparent 'shutterstock' lettering is visible through the middle of the frames, clearest in the later frames. The same stock-photo lettering is also visible across several ModelScopeT2V frames in the goldendoodle example in the Imagen Video comparison figure. The text nevertheless describes the Make-A-Video comparison as videos of high quality, calls the dog more realistic, and says ModelScopeT2V robustly represents the Imagen Video prompt, without mentioning this artifact anywhere. The watermark is part of the generated frames themselves, unlike the small corner labels on the competitor rows, and an undisclosed stock watermark in the showcased outputs directly undermines the realism and quality reading of those rows.

**Evidence Anchors:**
- **Location:** Experiments / Qualitative results, Make-A-Video comparison figure caption (`text`)
> Qualitative results comparison with Make-A-Video.
- **Location:** Experiments / Qualitative results, Imagen Video comparison figure caption (`text`)
> Qualitative results comparison with Imagen Video.
- **Location:** Experiments / Qualitative results (`text`)
> We can observe that both methods generate videos of high quality, which is consistent with the quantitative results.
- **Location:** Experiments / Qualitative results (`text`)
> However, the ``robot'' in the first example and the ``dog'' in the second example generated by ModelScopeT2V exhibit a superior degree of realism.
- **Location:** Experiments / Qualitative results (`text`)
> On the other hand, ModelScopeT2V demonstrates its potential in robustly representing the content described in the prompt.

**Math / Logic Trace:**

Visual trace: in the Make-A-Video comparison figure, second example (dog wearing a superhero outfit with red cape flying through the sky), ModelScopeT2V row, all six sampled frames carry faint repeated 'shutterstock' lettering across the horizontal middle, readable as fragments in early frames and nearly complete in frames 4-6 even as the dog turns away. In the Imagen Video comparison figure, first example (goldendoodle playing in a park by a lake), the same lettering is visible across the ModelScopeT2V frames, clearest in the last two frames. Competitor rows instead carry only a small corner label (a Meta AI mark for Make-A-Video and an 'Imagen Video' label for Imagen Video), so the mid-frame stock lettering in the ModelScopeT2V rows is generated content, not a figure label. The accompanying text makes unqualified high-quality, superior-realism and robust-representation claims for these same rows and never discloses the artifact.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Across the ModelScopeT2V row of the superhero-dog example in the Make-A-Video comparison figure, semi-transparent 'shutterstock' lettering is visible through the middle of the frames, clearest in the later frames. The same stock-photo lettering is also visible across several ModelScopeT2V frames in the goldendoodle example in the Imagen Video comparison figure. The text nevertheless describes the Make-A-Video comparison as videos of high quality, calls the dog more realistic, and says ModelScopeT2V robustly represents the Imagen Video prompt, without mentioning this artifact anywhere. The watermark is part of the generated frames themselves, unlike the small corner labels on the competitor rows, and an undisclosed stock watermark in the showcased outputs directly undermines the realism and quality reading of those rows.
  - **Anchor (Experiments / Qualitative results, Make-A-Video comparison figure caption, `text`):**
    > Qualitative results comparison with Make-A-Video.
  - **Anchor (Experiments / Qualitative results, Imagen Video comparison figure caption, `text`):**
    > Qualitative results comparison with Imagen Video.
  - **Anchor (Experiments / Qualitative results, `text`):**
    > We can observe that both methods generate videos of high quality, which is consistent with the quantitative results.
  - **Anchor (Experiments / Qualitative results, `text`):**
    > However, the ``robot'' in the first example and the ``dog'' in the second example generated by ModelScopeT2V exhibit a superior degree of realism.
  - **Anchor (Experiments / Qualitative results, `text`):**
    > On the other hand, ModelScopeT2V demonstrates its potential in robustly representing the content described in the prompt.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified on enlarged crops of the figure PDFs. In the Make-A-Video comparison, the ModelScopeT2V superhero-dog row carries semi-transparent 'shutterstock' lettering across the horizontal middle of all six frames, nearly complete in frames 4-6. In the Imagen Video comparison, the same stock-photo lettering is visible across the ModelScopeT2V goldendoodle frames, clearest in the later frames. Competitor rows carry only small corner labels (a Meta AI mark and an Imagen Video label), so the mid-frame lettering in the ModelScopeT2V rows is generated content, not a figure label. A full-text search finds no mention of shutterstock or watermark anywhere in the paper, while the accompanying text calls both methods high quality, calls the dog more realistic, and says ModelScopeT2V robustly represents the Imagen Video prompt. The undisclosed artifact directly undermines the quality/realism reading of those rows; no defense appears in the text, captions, discussion, or footnotes.
  - **Anchor (Experiments / Qualitative results, `text`):**
    > We can observe that both methods generate videos of high quality, which is consistent with the quantitative results.
  - **Anchor (Experiments / Qualitative results, `text`):**
    > However, the ``robot'' in the first example and the ``dog'' in the second example generated by ModelScopeT2V exhibit a superior degree of realism.
  - **Anchor (Experiments / Qualitative results, `text`):**
    > On the other hand, ModelScopeT2V demonstrates its potential in robustly representing the content described in the prompt.
  - **Anchor (Experiments / Qualitative results, Make-A-Video comparison figure caption, `text`):**
    > Qualitative results comparison with Make-A-Video.
  - **Anchor (Experiments / Qualitative results, Imagen Video comparison figure caption, `text`):**
    > Qualitative results comparison with Imagen Video.

### [HIGH] Abstract claims superiority on all three metrics, but Table 1 shows a higher CLIPSIM score for Make-A-Video (`tkt_ec327090cc36`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The abstract says the model is superior to state-of-the-art methods across three evaluation metrics. Table 1 does not support that wording for every metric: for CLIPSIM, where a higher score is better, Make-A-Video scores 0.3049 while ModelScopeT2V scores 0.2930. The main-results text itself describes the CLIPSIM result more cautiously as competitive and only marginally lower than Make-A-Video. The abstract therefore overstates the CLIPSIM result and should be limited to the metrics on which the model actually ranks first among reported values.

**Evidence Anchors:**
- **Location:** Abstract (`text`)
> The model demonstrates superior performance over state-of-the-art methods across three evaluation metrics.
- **Location:** Table 1 (`table`)
> | Make-A-Video \cite{singer2022make-a-video} | 13.17 | - | 0.3049 |
- **Location:** Table 1 (`table`)
> | ModelScopeT2V (ours) | 11.09 | 550 | 0.2930 |
- **Location:** Experiments / Main results (Quantitative results) (`text`)
> The CLIPSIM score of our model is only marginally lower than that of Make-A-Video \cite{singer2022make-a-video}, while they utilize additional data from HD-VILA-100M \cite{xue2022HD-VILA-100M} for training.

**Math / Logic Trace:**

Table 1 marks CLIPSIM as higher-is-better. Make-A-Video CLIPSIM (0.3049) minus ModelScopeT2V CLIPSIM (0.2930) equals 0.0119, or 3.90% relative to Make-A-Video. Because 0.3049 > 0.2930, ModelScopeT2V is not superior to Make-A-Video on CLIPSIM, so 'superior performance ... across three evaluation metrics' is false as written, even though the body text correctly calls the CLIPSIM score only marginally lower.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The abstract says the model is superior to state-of-the-art methods across three evaluation metrics. Table 1 does not support that wording for every metric: for CLIPSIM, where a higher score is better, Make-A-Video scores 0.3049 while ModelScopeT2V scores 0.2930. The main-results text itself describes the CLIPSIM result more cautiously as competitive and only marginally lower than Make-A-Video. The abstract therefore overstates the CLIPSIM result and should be limited to the metrics on which the model actually ranks first among reported values.
  - **Anchor (Abstract, `text`):**
    > The model demonstrates superior performance over state-of-the-art methods across three evaluation metrics.
  - **Anchor (Table 1, `table`):**
    > | Make-A-Video \cite{singer2022make-a-video} | 13.17 | - | 0.3049 |
  - **Anchor (Table 1, `table`):**
    > | ModelScopeT2V (ours) | 11.09 | 550 | 0.2930 |
  - **Anchor (Experiments / Main results (Quantitative results), `text`):**
    > The CLIPSIM score of our model is only marginally lower than that of Make-A-Video \cite{singer2022make-a-video}, while they utilize additional data from HD-VILA-100M \cite{xue2022HD-VILA-100M} for training.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against the full text. Table 1 marks CLIPSIM as higher-is-better, and Make-A-Video scores 0.3049 versus ModelScopeT2V 0.2930, a gap of 0.0119 (3.90% relative to Make-A-Video), so ModelScopeT2V is not superior on CLIPSIM. No defense elsewhere cures the abstract: the body itself calls the CLIPSIM result only marginally lower than Make-A-Video, the Introduction and Conclusion use the hedged wording similar or superior, and the explanation that Make-A-Video used additional HD-VILA-100M data explains the gap but does not reverse the ranking. No Limitations section, footnote, appendix, table note, or replication file in the workspace qualifies the abstract sentence. The ticket is accurate as written.
  - **Anchor (Abstract, `text`):**
    > The model demonstrates superior performance over state-of-the-art methods across three evaluation metrics.
  - **Anchor (Table 1, `table`):**
    > | Models | FID-vid ($\downarrow$) | FVD ($\downarrow$) | CLIPSIM ($\uparrow$) |
  - **Anchor (Table 1, `table`):**
    > | Make-A-Video \cite{singer2022make-a-video} | 13.17 | - | 0.3049 |
  - **Anchor (Table 1, `table`):**
    > | ModelScopeT2V (ours) | 11.09 | 550 | 0.2930 |
  - **Anchor (Experiments / Main results (Quantitative results), `text`):**
    > The CLIPSIM score of our model is only marginally lower than that of Make-A-Video \cite{singer2022make-a-video}, while they utilize additional data from HD-VILA-100M \cite{xue2022HD-VILA-100M} for training.
  - **Anchor (Experiments / Main results (Quantitative results), `text`):**
    > Our model also obtains a competitive score of 0.2930 on CLIPSIM, suggesting that our generated videos are semantically similar to the text prompts.

### [MEDIUM] Imagen Video discussion overstates prompt-following in ModelScopeT2V rows and singles out one rival frame (`tkt_f5a62819eba5`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Imagen Video discussion acknowledges that Imagen Video produces more vivid and contextually relevant content, but it highlights a single distorted dog-tongue frame in Imagen Video as evidence of its limitations and concludes that ModelScopeT2V effectively depicts the prompt and robustly represents its content. The displayed ModelScopeT2V rows are weaker than that conclusion: in the goldendoodle example the dog walks out of the square picture (only its rear is visible in the fifth sampled frame and it reappears at the side in the sixth) rather than clearly playing in the park; in the giraffe example the ModelScopeT2V giraffe is inside the microwave instead of underneath it (the rival giraffe is also imperfect, with its head inside the microwave); and in the bicycle example the ModelScopeT2V bicycle is blurred with duplicated wheels above the boat, while the rival bicycle sits clearly on the boat in every frame. Highlighting one bad rival frame while describing these rows as effective and robust overstates what the three displayed examples show.

**Evidence Anchors:**
- **Location:** Experiments / Qualitative results (`text`)
> While Imagen Video generate more vivid and contextually relevant video content, ModelScopeT2V effectively depicts the content of the prompt, albeit with some roughness in the details.
- **Location:** Experiments / Qualitative results (`text`)
> For instance, in the first example of Figure \ref{fig:compare_with_imagen}, it's noteworthy that Imagen Video generates a video whose second frame illustrates a significantly distorted dog's tongue, exposing the model's limitations in accurately rendering the real world.
- **Location:** Experiments / Qualitative results (`text`)
> On the other hand, ModelScopeT2V demonstrates its potential in robustly representing the content described in the prompt.

**Math / Logic Trace:**

Visual trace per prompt: (1) Goldendoodle playing in a park by a lake - Imagen Video keeps the whole dog in frame in all six samples and the second frame does show a distorted tongue, as stated; ModelScopeT2V frames instead show the dog growing larger, cropped at the left edge in frame 4, only its rear visible at the edge in frame 5, and reappearing at the side in frame 6, with no clear play action. (2) Giraffe underneath a microwave - neither row places a giraffe underneath a microwave: Imagen Video shows a giraffe head inside the microwave door, ModelScopeT2V shows a whole giraffe body inside the microwave cavity, so ModelScopeT2V does not depict the stated spatial relation either. (3) Bicycle on top of a boat - Imagen Video shows one sharp bicycle standing on the boat throughout; ModelScopeT2V shows blurred, duplicated bicycle wheels hovering over an orange boat. The text's emphasis on one rival tongue frame, paired with 'effectively depicts' and 'robustly representing' for these rows, is therefore not supported by the full set of displayed frames.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Imagen Video discussion acknowledges that Imagen Video produces more vivid and contextually relevant content, but it highlights a single distorted dog-tongue frame in Imagen Video as evidence of its limitations and concludes that ModelScopeT2V effectively depicts the prompt and robustly represents its content. The displayed ModelScopeT2V rows are weaker than that conclusion: in the goldendoodle example the dog walks out of the square picture (only its rear is visible in the fifth sampled frame and it reappears at the side in the sixth) rather than clearly playing in the park; in the giraffe example the ModelScopeT2V giraffe is inside the microwave instead of underneath it (the rival giraffe is also imperfect, with its head inside the microwave); and in the bicycle example the ModelScopeT2V bicycle is blurred with duplicated wheels above the boat, while the rival bicycle sits clearly on the boat in every frame. Highlighting one bad rival frame while describing these rows as effective and robust overstates what the three displayed examples show.
  - **Anchor (Experiments / Qualitative results, `text`):**
    > While Imagen Video generate more vivid and contextually relevant video content, ModelScopeT2V effectively depicts the content of the prompt, albeit with some roughness in the details.
  - **Anchor (Experiments / Qualitative results, `text`):**
    > For instance, in the first example of Figure \ref{fig:compare_with_imagen}, it's noteworthy that Imagen Video generates a video whose second frame illustrates a significantly distorted dog's tongue, exposing the model's limitations in accurately rendering the real world.
  - **Anchor (Experiments / Qualitative results, `text`):**
    > On the other hand, ModelScopeT2V demonstrates its potential in robustly representing the content described in the prompt.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified by inspecting all three Imagen Video examples. The authors' hedges ('albeit with some roughness in the details' and 'potential') do not cure the overstatement, because the failures are in the main subject, action, and spatial relation rather than detail roughness: in the goldendoodle example the ModelScopeT2V dog is cropped at the edge in frame 4, only its rear is visible at the edge in frame 5, and it reappears cropped at the side in frame 6, with no clear playing action; in the giraffe example the ModelScopeT2V giraffe's whole body is inside the microwave cavity rather than underneath the microwave; and in the bicycle example the ModelScopeT2V row shows blurred duplicated bicycles above an orange boat, while Imagen Video shows one sharp bicycle on the boat in every frame. Against this, the text singles out one distorted Imagen Video dog-tongue frame (visible in frame 2, as stated) as exposing the rival's limitations and concludes ModelScopeT2V effectively depicts the prompt and robustly represents its content. The ticket is correctly tiered minor, but the narrative overstates what the displayed rows show.
  - **Anchor (Experiments / Qualitative results, `text`):**
    > While Imagen Video generate more vivid and contextually relevant video content, ModelScopeT2V effectively depicts the content of the prompt, albeit with some roughness in the details.
  - **Anchor (Experiments / Qualitative results, `text`):**
    > For instance, in the first example of Figure \ref{fig:compare_with_imagen}, it's noteworthy that Imagen Video generates a video whose second frame illustrates a significantly distorted dog's tongue, exposing the model's limitations in accurately rendering the real world.
  - **Anchor (Experiments / Qualitative results, `text`):**
    > On the other hand, ModelScopeT2V demonstrates its potential in robustly representing the content described in the prompt.

### [MEDIUM] Best FVD claim rests on only two reported baselines, with most rival values missing in Table 1 (`tkt_964eaf4340f0`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 1 reports a dash instead of a value for many rival results, and the gaps are largest for FVD. Only two of the six rival models have an FVD value: CogVideo (English) at 1294 and MagicVideo at 1290. Make-A-Video, the closest rival on the other reported measures, has no FVD value, and three other rivals also have none. ModelScopeT2V's FVD of 550 is therefore the lowest among the values actually reported, but the paper does not show it beats the full set of named state-of-the-art rivals on FVD. The 'best performance' wording needs that qualification, because 7 of the 18 rival cells in Table 1 are blank.

**Evidence Anchors:**
- **Location:** Table 1 (`table`)
> | Models | FID-vid ($\downarrow$) | FVD ($\downarrow$) | CLIPSIM ($\uparrow$) |
- **Location:** Table 1 (`table`)
> | CogVideo (English) \cite{hong2022cogvideo} | 23.59 | 1294 | 0.2631 |
- **Location:** Table 1 (`table`)
> | MagicVideo \cite{zhou2022magicvideo} | - | 1290 | - |
- **Location:** Table 1 (`table`)
> | Make-A-Video \cite{singer2022make-a-video} | 13.17 | - | 0.3049 |
- **Location:** Table 1 (`table`)
> | Video LDM \cite{blattmann2023align} | - | - | 0.2929 |
- **Location:** Experiments / Main results (Quantitative results) (`text`)
> As shown in Table \ref{tab:results}, ModelScopeT2V achieves the best performance on both FID-vid (\ie, 11.09) and FVD (\ie, 550), indicating that our generated videos are visually similar to the ground truth videos.

**Math / Logic Trace:**

Counting the six rival rows in Table 1: FID-vid is reported for 4 of 6 rivals (2 missing), FVD for only 2 of 6 (4 missing), and CLIPSIM for 5 of 6 (1 missing). Overall 11 of 18 rival cells are reported and 7 of 18 (38.89%) are missing. The only rivals with FVD values are CogVideo (English) and MagicVideo; Make-A-Video has '-' for FVD. Hence 'best performance on ... FVD' is established only against those two reported values, not against Make-A-Video or the other named rivals.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 1 reports a dash instead of a value for many rival results, and the gaps are largest for FVD. Only two of the six rival models have an FVD value: CogVideo (English) at 1294 and MagicVideo at 1290. Make-A-Video, the closest rival on the other reported measures, has no FVD value, and three other rivals also have none. ModelScopeT2V's FVD of 550 is therefore the lowest among the values actually reported, but the paper does not show it beats the full set of named state-of-the-art rivals on FVD. The 'best performance' wording needs that qualification, because 7 of the 18 rival cells in Table 1 are blank.
  - **Anchor (Table 1, `table`):**
    > | Models | FID-vid ($\downarrow$) | FVD ($\downarrow$) | CLIPSIM ($\uparrow$) |
  - **Anchor (Table 1, `table`):**
    > | CogVideo (English) \cite{hong2022cogvideo} | 23.59 | 1294 | 0.2631 |
  - **Anchor (Table 1, `table`):**
    > | MagicVideo \cite{zhou2022magicvideo} | - | 1290 | - |
  - **Anchor (Table 1, `table`):**
    > | Make-A-Video \cite{singer2022make-a-video} | 13.17 | - | 0.3049 |
  - **Anchor (Table 1, `table`):**
    > | Video LDM \cite{blattmann2023align} | - | - | 0.2929 |
  - **Anchor (Experiments / Main results (Quantitative results), `text`):**
    > As shown in Table \ref{tab:results}, ModelScopeT2V achieves the best performance on both FID-vid (\ie, 11.09) and FVD (\ie, 550), indicating that our generated videos are visually similar to the ground truth videos.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recounted Table 1. Among the six rival rows, FVD is reported for only two (CogVideo English 1294 and MagicVideo 1290) and missing for four, including Make-A-Video, the closest rival on the other reported measures; overall 7 of 18 rival cells are blank (FID-vid 4 of 6 reported, FVD 2 of 6, CLIPSIM 5 of 6). The main-results sentence claims best performance on FID-vid and FVD without any qualifier such as among reported values, and no footnote, appendix, Limitations discussion, or other text supplies that qualifier or explains the dashes. The dashes are visible in the table, but they do not make the unqualified best-performance and abstract superiority wording accurate for the full named rival set. ModelScopeT2V FVD 550 is the lowest reported value, not a demonstrated win over the rivals with no FVD value. The ticket is accurate as written.
  - **Anchor (Table 1, `table`):**
    > | Models | FID-vid ($\downarrow$) | FVD ($\downarrow$) | CLIPSIM ($\uparrow$) |
  - **Anchor (Table 1, `table`):**
    > | CogVideo (Chinese) \cite{hong2022cogvideo} | 24.78 | - | 0.2614 |
  - **Anchor (Table 1, `table`):**
    > | CogVideo (English) \cite{hong2022cogvideo} | 23.59 | 1294 | 0.2631 |
  - **Anchor (Table 1, `table`):**
    > | MagicVideo \cite{zhou2022magicvideo} | - | 1290 | - |
  - **Anchor (Table 1, `table`):**
    > | Video LDM \cite{blattmann2023align} | - | - | 0.2929 |
  - **Anchor (Table 1, `table`):**
    > | Make-A-Video \cite{singer2022make-a-video} | 13.17 | - | 0.3049 |
  - **Anchor (Experiments / Main results (Quantitative results), `text`):**
    > As shown in Table \ref{tab:results}, ModelScopeT2V achieves the best performance on both FID-vid (\ie, 11.09) and FVD (\ie, 550), indicating that our generated videos are visually similar to the ground truth videos.
  - **Anchor (Abstract, `text`):**
    > The model demonstrates superior performance over state-of-the-art methods across three evaluation metrics.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (5)

### [HIGH] Superiority of using both temporal tools is claimed without a controlled comparison (`tkt_422b247e4653`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper says using both movement convolution and movement attention gives superior movement modelling, and that more convolution layers improve movement ability. However, the paper reports no side-by-side test of convolution-only, attention-only, and both together, and no comparison of different numbers of convolution layers. The only results table compares the complete model with other complete systems, which differ in many ways at once, so it cannot show which part caused any difference. The design may be sensible, but the stated advantage over either tool alone is not demonstrated in the paper.

**Evidence Anchors:**
- **Location:** Experiments / Training details (`text`, file `parsed/paper.md`)
> We empirically observe that employing either temporal convolution or temporal attention can augment ModelScopeT2V's ability to capture temporal dependency.
- **Location:** Experiments / Training details (`text`, file `parsed/paper.md`)
> We take a step further by employing both the temporal convolution and the temporal attention, which facilitates the ModelScopeT2V to achieve superior temporal modeling.
- **Location:** Experiments / Training details (`text`, file `parsed/paper.md`)
> We observe that use more layers of temporal convolution would lead to better temporal ability.

**Math / Logic Trace:**

Causal/design attribution requires varying one factor while holding the rest fixed. The required conditions are: (a) temporal convolution only, (b) temporal attention only, (c) both, ideally with matched training and the same evaluation videos and scores. A full-text search finds no ablation section and no such condition rows or scores; the sole results table, Table 1, compares whole systems from different groups. The sentences are framed as empirical observations, but no numbers for those observations are presented, so 'superior over either alone' and 'more layers lead to better ability' are unsupported within the paper.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper says using both movement convolution and movement attention gives superior movement modelling, and that more convolution layers improve movement ability. However, the paper reports no side-by-side test of convolution-only, attention-only, and both together, and no comparison of different numbers of convolution layers. The only results table compares the complete model with other complete systems, which differ in many ways at once, so it cannot show which part caused any difference. The design may be sensible, but the stated advantage over either tool alone is not demonstrated in the paper.
  - **Anchor (Experiments / Training details, `text`, `parsed/paper.md`):**
    > We empirically observe that employing either temporal convolution or temporal attention can augment ModelScopeT2V's ability to capture temporal dependency.
  - **Anchor (Experiments / Training details, `text`, `parsed/paper.md`):**
    > We take a step further by employing both the temporal convolution and the temporal attention, which facilitates the ModelScopeT2V to achieve superior temporal modeling.
  - **Anchor (Experiments / Training details, `text`, `parsed/paper.md`):**
    > We observe that use more layers of temporal convolution would lead to better temporal ability.

### [HIGH] Photo-plus-video training benefits are claimed without a controlled comparison (`tkt_6645dba3479b`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper says training on both photos and videos makes the model richer in meaning and stops it forgetting what it learned from the earlier photo model. Yet it never compares photo-plus-video training with video-only training under otherwise identical settings, and it reports no before-and-after measure of forgetting or meaning richness. A later comment credits joint photo training for two pictured examples, but two hand-picked examples cannot isolate that cause. The main benchmark also compares whole different systems, so it cannot credit this training mix specifically.

**Evidence Anchors:**
- **Location:** Introduction (`text`, file `parsed/paper.md`)
> Secondly, regarding the pre-training technique, we propose a multi-frame training strategy that utilizes both the image-text and video-text paired datasets, thereby enhancing the model's semantic richness.
- **Location:** Methodology / Multi-frame training (`text`, file `parsed/paper.md`)
> training solely on video-text paired datasets can hinder semantic diversity and lead to catastrophic forgetting of image-domain expertise during training
- **Location:** Experiments / Qualitative results (`text`, file `parsed/paper.md`)
> We attribute this advantage to our model's joint training with image-text pairs, which enhances its comprehension of the correspondence between textual and visual data.

**Math / Logic Trace:**

To support the claimed benefits, the paper would need a video-only control versus the joint photo-plus-video run, with the same starting model, training amount and evaluation prompts, plus a defined outcome for semantic richness and a before/after image-domain test for forgetting. No such control, outcome definition attributable to the mix, or numerical comparison appears anywhere in the paper; Table 1 compares different complete systems. The qualitative attribution rests on selected examples rather than a controlled contrast, so the causal claims about richness and avoiding forgetting are not identified by the evidence presented.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper says training on both photos and videos makes the model richer in meaning and stops it forgetting what it learned from the earlier photo model. Yet it never compares photo-plus-video training with video-only training under otherwise identical settings, and it reports no before-and-after measure of forgetting or meaning richness. A later comment credits joint photo training for two pictured examples, but two hand-picked examples cannot isolate that cause. The main benchmark also compares whole different systems, so it cannot credit this training mix specifically.
  - **Anchor (Introduction, `text`, `parsed/paper.md`):**
    > Secondly, regarding the pre-training technique, we propose a multi-frame training strategy that utilizes both the image-text and video-text paired datasets, thereby enhancing the model's semantic richness.
  - **Anchor (Methodology / Multi-frame training, `text`, `parsed/paper.md`):**
    > training solely on video-text paired datasets can hinder semantic diversity and lead to catastrophic forgetting of image-domain expertise during training
  - **Anchor (Experiments / Qualitative results, `text`, `parsed/paper.md`):**
    > We attribute this advantage to our model's joint training with image-text pairs, which enhances its comprehension of the correspondence between textual and visual data.

### [MEDIUM] Four temporal convolution layers see 9 frames, not 81 (`tkt_3834a261420d`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper says four temporal convolution layers with kernel size 3 give a local view of 81 frames in each block, enough for a 16-frame video. Stacking kernel-size-3 layers adds 2 new frames per layer, not multiplies by 3 each time, so four layers see 1 + 4 x 2 = 9 frames. The value 81 is 3 to the power of 4, which is not the stacking rule. A single block therefore does not, by this local rule alone, cover all 16 frames, although other blocks and the movement attention mechanism can still provide wider context.

**Evidence Anchors:**
- **Location:** Experiments / Training details (`text`, file `parsed/paper.md`)
> Since the kernel size of 1D CNN in temporal convolution is 3, $N_2=4$ temporal convolution layers could lead the local receptive field as 81 in each spatio-temporal block, which is enough for 16 output frames per video.
- **Location:** Experiments / Training details (`text`, file `parsed/paper.md`)
> In detail, we use $N_2 = 4$ temporal convolution blocks and $N_4 = 2$ temporal attention block for each spatio-temporal block.

**Math / Logic Trace:**

No dilation is described for these temporal convolutions. For stacked 1-D convolutions with kernel size k=3, receptive field after L layers is 1 + L*(k-1). With L=4: after layer 1 = 3, layer 2 = 5, layer 3 = 7, layer 4 = 9. The paper's 81 equals 3^4, i.e. multiplying rather than adding (k-1) per layer. Correct value 9 is less than the 16 frames the sentence claims it covers in each block.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper says four temporal convolution layers with kernel size 3 give a local view of 81 frames in each block, enough for a 16-frame video. Stacking kernel-size-3 layers adds 2 new frames per layer, not multiplies by 3 each time, so four layers see 1 + 4 x 2 = 9 frames. The value 81 is 3 to the power of 4, which is not the stacking rule. A single block therefore does not, by this local rule alone, cover all 16 frames, although other blocks and the movement attention mechanism can still provide wider context.
  - **Anchor (Experiments / Training details, `text`, `parsed/paper.md`):**
    > Since the kernel size of 1D CNN in temporal convolution is 3, $N_2=4$ temporal convolution layers could lead the local receptive field as 81 in each spatio-temporal block, which is enough for 16 output frames per video.
  - **Anchor (Experiments / Training details, `text`, `parsed/paper.md`):**
    > In detail, we use $N_2 = 4$ temporal convolution blocks and $N_4 = 2$ temporal attention block for each spatio-temporal block.

### [MEDIUM] Named text encoder does not match the stated 768 size (`tkt_ab29074ede7e`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** One section says the model uses the CLIP ViT-H/14 text encoder, and another says its text size is 768 and consistent with OpenCLIP. The ViT-H/14 text encoder used by Stable Diffusion 2.1, which the paper says supplied the starting weights, has width 1024, not 768; 768 is the width of the smaller ViT-L/14 text encoder. Someone trying to rebuild the model from the paper would therefore pick mismatched parts, unless an unstated resizing step is assumed. This does not by itself overturn the reported scores.

**Evidence Anchors:**
- **Location:** Methodology / Text conditioning mechanism (`text`, file `parsed/paper.md`)
> we utilize the text encoder from pre-trained CLIP ViT-H/14
- **Location:** Experiments / Training details (`text`, file `parsed/paper.md`)
> embedding dim $N_c=768$, which are consistent with the pre-trained OpenCLIP

**Math / Logic Trace:**

Paper-stated size Nc = 768. The named encoder, OpenCLIP/CLIP ViT-H/14 as used in Stable Diffusion 2.1 (the stated source of the starting weights), has text width 1024. 1024 != 768; the difference is 256. The 768 width corresponds to ViT-L/14, a different named encoder. No projection or resizing step from 768 to the ViT-H/14 width is described, so the two statements cannot both describe the same unmodified encoder.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** One section says the model uses the CLIP ViT-H/14 text encoder, and another says its text size is 768 and consistent with OpenCLIP. The ViT-H/14 text encoder used by Stable Diffusion 2.1, which the paper says supplied the starting weights, has width 1024, not 768; 768 is the width of the smaller ViT-L/14 text encoder. Someone trying to rebuild the model from the paper would therefore pick mismatched parts, unless an unstated resizing step is assumed. This does not by itself overturn the reported scores.
  - **Anchor (Methodology / Text conditioning mechanism, `text`, `parsed/paper.md`):**
    > we utilize the text encoder from pre-trained CLIP ViT-H/14
  - **Anchor (Experiments / Training details, `text`, `parsed/paper.md`):**
    > embedding dim $N_c=768$, which are consistent with the pre-trained OpenCLIP

### [LOW] Temporal parameter share is 41%, not the stated 39% (`tkt_a48a17b3ab07`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Training details section says the movement-related blocks are 552 million of the 1,345 million network weights, and calls that 39%. Dividing 552 by 1,345 gives 41.0%, so the percentage in the paper is wrong by about two percentage points. This is a localized arithmetic error: it does not change the reported total size or the benchmark scores, but the stated share should be corrected.

**Evidence Anchors:**
- **Location:** Experiments / Training details (`text`, file `parsed/paper.md`)
> These temporal blocks account for 552 million parameters out of the total 1,345 million parameters in our UNet, indicating that 39% parameters of the UNet parameters are dedicated to capturing temporal information.
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> totally comprising 1.7 billion parameters, in which 0.5 billion parameters are dedicated to temporal capabilities.

**Math / Logic Trace:**

Hardcoded paper numbers: temporal = 552 million, UNet total = 1345 million, stated share = 39%. Computed share = 552 / 1345 * 100 = 41.0409%. Difference = 2.0409 percentage points. Conversely 39% of 1345 million is 524.55 million, not 552 million. Rounding 41.0409% to the nearest whole percent gives 41%, not 39%. The abstract also rounds the same temporal count to 0.5 billion, whereas 552 million is 0.552 billion, a secondary looseness next to the exact internal contradiction in the Training details sentence.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Training details section says the movement-related blocks are 552 million of the 1,345 million network weights, and calls that 39%. Dividing 552 by 1,345 gives 41.0%, so the percentage in the paper is wrong by about two percentage points. This is a localized arithmetic error: it does not change the reported total size or the benchmark scores, but the stated share should be corrected.
  - **Anchor (Experiments / Training details, `text`, `parsed/paper.md`):**
    > These temporal blocks account for 552 million parameters out of the total 1,345 million parameters in our UNet, indicating that 39% parameters of the UNet parameters are dedicated to capturing temporal information.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > totally comprising 1.7 billion parameters, in which 0.5 billion parameters are dedicated to temporal capabilities.


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
