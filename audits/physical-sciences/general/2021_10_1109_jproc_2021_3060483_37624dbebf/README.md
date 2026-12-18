# Audit Report: Explaining Deep Neural Networks and Beyond: A Review of Methods and Applications

## Executive Summary

- **Paper ID:** `10_1109_jproc_2021_3060483_37624dbebf`
- **Status:** `in_review`
- **Authors:** Wojciech Samek, Grégoire Montavon, Sebastian Lapuschkin, Christopher J. Anders, Klaus‐Robert Müller
- **Year:** 2021
- **Venue:** Proceedings of the IEEE
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/jproc.2021.3060483`
- **arXiv ID:** `2003.07631`
- **Paper Type:** `review_survey`
- **Identification Strategy:** No causal identification strategy; narrative review with comparative simulation/benchmark experiments (pixel-flipping faithfulness, heatmap file-size interpretability, and runtime benchmarks) and worked-through case studies
- **Generated At:** 2026-12-18 01:02:57 UTC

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

- **`C1`** [Section IV-A, Fig. 6]: In pixel-flipping faithfulness tests on ImageNet VGG-16 and ResNet-50, Occlusion, Integrated Gradients and LRP all decay class evidence much faster than a random baseline, but Integrated Gradients decays fastest initially then stagnates (attributed to adversarial-like sensitivity), while LRP performs better on VGG-16 than on ResNet-50.
  > they perform much better than a random explanation baseline.
- **`C2`** [Section IV-B/C, Table 1 (table_1)] (Tables: table_1): On VGG-16/ResNet-50, LRP is by far the fastest explanation method (204.1/188.7 explanations per second vs Occlusion 2.4/4.0 and Integrated Gradients 5.8/8.7), while Occlusion produces the smallest heatmap files (698.4/693.6 bytes vs Integrated Gradients 5795.0/5978.0 and LRP 1828.3/2928.2) and is framed as the most human-interpretable.
  > additional loop of smoothing. LRP is the fastest method in
our benchmark by an order of magnitude. The LRP runtime is
only approximately three times higher than that of computing
- **`C3`** [Section V (METHODS), TABLE I (table_2)] (Tables: table_2): TABLE I claims equivalence/special-case relationships among the Shapley, Taylor and Deep Taylor Decomposition frameworks: for linear models Occlude-1, IG on Segment(0,x) and LRP-0 satisfy Shapley and Taylor (and parenthetically DTD); for deep rectifier networks IG and LRP-0 satisfy Taylor and LRP variants satisfy DTD, while Occlusion generally does not.
  > each layer of a DNN. We then show how Occlusion, Integrated
Gradients, or LRP intersect for certain choices of parameters
with these mathematical approaches.
- **`C4`** [Section VII-A, Table 3 (table_3) and Fig. 14] (Tables: table_3): Adding IMDB-WIKI pretraining (with age rebalancing) before Adience fine-tuning of VGG-16 raises Adience accuracy from 56.5% to 63.0% and 1-off accuracy from 90.0% to 96.0% (averaged over the official five-fold split), and LRP heatmaps no longer treat smiling as evidence against age group 60+, though a glasses-related shortcut is reported to replace it.
  > We observe that the additional and more domain-specific
IMDB-WIKI pretraining step has improved the generalization
performance of the VGG-16 model. Furthermore, we will
- **`C5`** [Section VII-B, Figs. 15-16]: For AudioMNIST male/female classification (30,000 recordings, 60 speakers; 24-speaker 4-fold cross-validation), switching the input from raw waveform to STFT spectrogram (and the CNN to AlexNet) raises test accuracy from 91.74% (+/- 8.60%) to 95.87%, and spectrogram relevance maps reveal lowest fundamental frequencies for male speakers and immediate harmonics for female speakers.
  > even increased slightly from 91.74% to 95.87%.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [HIGH] JPEG file size used as a stand-alone measure of human interpretability in Section IV-B (`tkt_e6635f04eac1`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section IV-B ranks the three explanation methods by how easy people find them to understand using only the saved size of each heatmap picture: occlusion (698.4 bytes on VGG-16 and 693.6 bytes on ResNet-50) is called the most interpretable because its files are smallest, ahead of LRP (1828.3 and 2928.2 bytes) and Integrated Gradients (5795.0 and 5978.0 bytes). Saved size mainly reflects how smooth and repetitive a picture is, not how well a person understands it. The paper itself describes occlusion heatmaps as coarse region blobs and Integrated Gradients heatmaps as fine pixel-by-pixel detail, so the size ordering follows automatically from that smoothness difference and adds no evidence about human understanding. A completely blank heatmap, which explains nothing, would compress to the smallest file of all, while random noise, which also explains nothing, would be among the largest. No test with human readers is reported in this subsection to support the ranking.

**Evidence Anchors:**
- **Location:** Section IV-B (Human Interpretability), paragraph defining the file-size measure (`text`, file `parsed/paper.md`)
> interpretability can be
> quantified in terms of the amount of information contained in
> the heatmap (e.g. as measured by the file size).
- **Location:** Section IV-B (Human Interpretability), same paragraph (`text`, file `parsed/paper.md`)
> with a small associated file size is more likely to be inter-pretable by a human.
- **Location:** Section IV-B (Human Interpretability), paragraph interpreting the file-size table (`text`, file `parsed/paper.md`)
> We observe that occlusion produces the lowest file size and
> is therefore the most ‘interpretable’.
- **Location:** Section IV opening paragraph (Fig. 5 setup), describing the three heatmap styles (`text`, file `parsed/paper.md`)
> Occlusion-based explanations
> are coarse and are indicating relevant regions rather than the
> relevant pixel features.
- **Location:** Section IV-B footnote 1 (JPEG saving settings for the file-size table) (`footnote`, file `parsed/paper.md`)
> 1JPEG compression using the Pillow image processing library for python
> with a quality setting of 75/100 (standard settings).

**Math / Logic Trace:**

1) The reported ordering is numerically correct: Occlusion 698.4/693.6 bytes < LRP 1828.3/2928.2 < Integrated Gradients 5795.0/5978.0 on VGG-16/ResNet-50 (IG/Occ = 8.30x and 8.62x), so the flaw is the inference, not the arithmetic. 2) Counterexample at equal picture size (224x224): a blank heatmap carrying zero information compresses to 71 bytes while unstructured random noise compresses to 50202 bytes and a smooth informative blob to 5894 bytes (zlib used in the script as a transparent stand-in for the redundancy-exploiting JPEG saving described in the paper footnote). Both extremes are useless as explanations yet sit at opposite ends of the size scale, so size alone cannot monotonically identify understandability. 3) The paper's own Fig. 5 descriptions make the ordering mechanical: occlusion = coarse regions (smooth, highly compressible), Integrated Gradients = fine pixel-wise detail (irregular, poorly compressible). File size therefore re-measures spatial smoothness/granularity, not any measured human comprehension, and Section IV-B reports no reader study. The interpretability ranking in claim C2 is unsupported; the runtime ranking is unaffected.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section IV-B ranks the three explanation methods by how easy people find them to understand using only the saved size of each heatmap picture: occlusion (698.4 bytes on VGG-16 and 693.6 bytes on ResNet-50) is called the most interpretable because its files are smallest, ahead of LRP (1828.3 and 2928.2 bytes) and Integrated Gradients (5795.0 and 5978.0 bytes). Saved size mainly reflects how smooth and repetitive a picture is, not how well a person understands it. The paper itself describes occlusion heatmaps as coarse region blobs and Integrated Gradients heatmaps as fine pixel-by-pixel detail, so the size ordering follows automatically from that smoothness difference and adds no evidence about human understanding. A completely blank heatmap, which explains nothing, would compress to the smallest file of all, while random noise, which also explains nothing, would be among the largest. No test with human readers is reported in this subsection to support the ranking.
  - **Anchor (Section IV-B (Human Interpretability), paragraph defining the file-size measure, `text`, `parsed/paper.md`):**
    > interpretability can be
    > quantified in terms of the amount of information contained in
    > the heatmap (e.g. as measured by the file size).
  - **Anchor (Section IV-B (Human Interpretability), same paragraph, `text`, `parsed/paper.md`):**
    > with a small associated file size is more likely to be inter-pretable by a human.
  - **Anchor (Section IV-B (Human Interpretability), paragraph interpreting the file-size table, `text`, `parsed/paper.md`):**
    > We observe that occlusion produces the lowest file size and
    > is therefore the most ‘interpretable’.
  - **Anchor (Section IV opening paragraph (Fig. 5 setup), describing the three heatmap styles, `text`, `parsed/paper.md`):**
    > Occlusion-based explanations
    > are coarse and are indicating relevant regions rather than the
    > relevant pixel features.
  - **Anchor (Section IV-B footnote 1 (JPEG saving settings for the file-size table), `footnote`, `parsed/paper.md`):**
    > 1JPEG compression using the Pillow image processing library for python
    > with a quality setting of 75/100 (standard settings).
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently confirmed after checking the full Section IV-B text, footnote 1 (JPEG via Pillow, quality 75), the opening discussion that interpretability is hard to define and varies by user, and the Section IX discussion: there is no reader study, no validation of the file-size proxy, and no caveat that JPEG size measures compressibility rather than comprehension. The authors' own explanation supplies the confound: occlusion shows only rough localization without feature details while IG puts information in every pixel, so the size ordering mechanically follows granularity/detail rather than measured understanding. I reproduced the reviewer's script exactly (IG/Occ = 8.30 on VGG-16 and 8.62 on ResNet-50; at equal 224x224 size a blank zero-information map compresses to 71 bytes versus 50202 bytes for random noise, with zlib as a transparent stand-in for redundancy-exploiting JPEG), so size cannot monotonically identify interpretability. The hedges ('more likely', scare quotes) do not retract the ranking sentence that occlusion is therefore the most interpretable, which is the flaw claimed; the runtime results in Table 1 are unaffected.
  - **Anchor (Section IV-B (Human Interpretability), paragraph defining the file-size measure, `text`, `parsed/paper.md`):**
    > interpretability can be
    > quantified in terms of the amount of information contained in
    > the heatmap (e.g. as measured by the file size).
  - **Anchor (Section IV-B (Human Interpretability), same paragraph, `text`, `parsed/paper.md`):**
    > with a small associated file size is more likely to be inter-pretable by a human.
  - **Anchor (Section IV-B (Human Interpretability), paragraph interpreting the file-size table, `text`, `parsed/paper.md`):**
    > We observe that occlusion produces the lowest file size and
    > is therefore the most ‘interpretable’.
  - **Anchor (Section IV opening paragraph (Fig. 5 setup), describing the three heatmap styles, `text`, `parsed/paper.md`):**
    > Occlusion-based explanations
    > are coarse and are indicating relevant regions rather than the
    > relevant pixel features.
  - **Anchor (Section IV-B footnote 1 (JPEG saving settings for the file-size table), `footnote`, `parsed/paper.md`):**
    > 1JPEG compression using the Pillow image processing library for python
    > with a quality setting of 75/100 (standard settings).
  - **Anchor (Section IV-B (Human Interpretability), paragraph interpreting the file-size table, `text`, `parsed/paper.md`):**
    > It indeed only presents
    > to the user rough localization information without going into
  - **Anchor (Section IV-B (Human Interpretability), paragraph interpreting the file-size table, `text`, `parsed/paper.md`):**
    > and this makes it clearly overwhelming to the human.

### [HIGH] Pixel-flipping comparison in Section IV-A mixes explanation granularity with inpainting geometry (`tkt_74c3aec8e765`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The faithfulness test in Figure 6 removes pixels one by one, in order of relevance, and fills each removed pixel back in with a simple inpainting method, then compares how fast the class score falls as the percentage of removed pixels grows. But the methods being compared produce different kinds of maps: occlusion marks coarse 32x32 regions (the paper says regions rather than pixel features), while Integrated Gradients and LRP mark individual pixels. At the same percentage removed, that means scattered single pixels for the pixel-wise methods versus solid contiguous holes for occlusion. Isolated pixels are easy to fill in from their neighbours, whereas the inside of a solid hole is far from any surviving pixel and fills in badly, leaving a visible artefact. So the curves also reflect how the filling method copes with each removal shape, not only how faithful each explanation is. This problem also carries into the later reading that Integrated Gradients quickly builds an adversarial example: the fast early fall and later flattening of its curve cannot be separated from this scattered-versus-block filling difference using the reported test alone.

**Evidence Anchors:**
- **Location:** Section IV opening paragraph (Fig. 5 setup), occlusion settings (`text`, file `parsed/paper.md`)
> occluding patches of size 32 × 32 pixels with
> stride 16.
- **Location:** Section IV opening paragraph (Fig. 5 setup), contrasting map styles (`text`, file `parsed/paper.md`)
> Occlusion-based explanations
> are coarse and are indicating relevant regions rather than the
> relevant pixel features.
- **Location:** Section IV opening paragraph (Fig. 5 setup), Integrated Gradients map style (`text`, file `parsed/paper.md`)
> Integrated Gradients produces very fine
> pixel-wise explanations containing both substantial amounts
- **Location:** Section IV-A, paragraph introducing the Figure 6 pixel-flipping experiment (`text`, file `parsed/paper.md`)
> are imputed using a simple inpainting algorithm, which avoids
> introducing visual artefacts in the image.
- **Location:** Section IV-A, paragraph interpreting Integrated Gradients in Figure 6 (`text`, file `parsed/paper.md`)
> after 10% flipping has lost most of its prediction score, but
> visually appears almost intact.

**Math / Logic Trace:**

1) Treatment is not held constant across methods: occlusion relevance lives on 32x32 patches (1024 contiguous pixels per patch, stride 16), Integrated Gradients/LRP relevance lives on single pixels, and Algorithm 3 flips pixels individually (argsort of relevance) with simple inpainting replacement. Equal '% of pixels perturbed' therefore means different spatial treatments: many isolated holes versus few solid blocks. 2) Standalone demonstration with the same removed-pixel count (256) on the same synthetic texture: neighbour-filled isolated pixels reconstruct with MSE 3.243, while iterative neighbour-averaging inpainting of one contiguous 16x16 hole reconstructs with MSE 1466.883, a ratio of 452.37. Interior pixels of a block are far from observed data; isolated pixels are surrounded by it. Hence the inpainted images fed to the network differ systematically by method geometry, and score-decay speed confounds faithfulness with fill-in distortion. This directly undermines cross-method curve comparisons and the adversarial-example reading of the Integrated Gradients curve in claim C1 (a within-method comparison such as LRP on VGG-16 versus ResNet-50 is less affected).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The faithfulness test in Figure 6 removes pixels one by one, in order of relevance, and fills each removed pixel back in with a simple inpainting method, then compares how fast the class score falls as the percentage of removed pixels grows. But the methods being compared produce different kinds of maps: occlusion marks coarse 32x32 regions (the paper says regions rather than pixel features), while Integrated Gradients and LRP mark individual pixels. At the same percentage removed, that means scattered single pixels for the pixel-wise methods versus solid contiguous holes for occlusion. Isolated pixels are easy to fill in from their neighbours, whereas the inside of a solid hole is far from any surviving pixel and fills in badly, leaving a visible artefact. So the curves also reflect how the filling method copes with each removal shape, not only how faithful each explanation is. This problem also carries into the later reading that Integrated Gradients quickly builds an adversarial example: the fast early fall and later flattening of its curve cannot be separated from this scattered-versus-block filling difference using the reported test alone.
  - **Anchor (Section IV opening paragraph (Fig. 5 setup), occlusion settings, `text`, `parsed/paper.md`):**
    > occluding patches of size 32 × 32 pixels with
    > stride 16.
  - **Anchor (Section IV opening paragraph (Fig. 5 setup), contrasting map styles, `text`, `parsed/paper.md`):**
    > Occlusion-based explanations
    > are coarse and are indicating relevant regions rather than the
    > relevant pixel features.
  - **Anchor (Section IV opening paragraph (Fig. 5 setup), Integrated Gradients map style, `text`, `parsed/paper.md`):**
    > Integrated Gradients produces very fine
    > pixel-wise explanations containing both substantial amounts
  - **Anchor (Section IV-A, paragraph introducing the Figure 6 pixel-flipping experiment, `text`, `parsed/paper.md`):**
    > are imputed using a simple inpainting algorithm, which avoids
    > introducing visual artefacts in the image.
  - **Anchor (Section IV-A, paragraph interpreting Integrated Gradients in Figure 6, `text`, `parsed/paper.md`):**
    > after 10% flipping has lost most of its prediction score, but
    > visually appears almost intact.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently confirmed the core confound after checking the Section IV opening (occlusion on 32x32 patches with stride 16 versus pixel-wise IG/LRP), Algorithm 3 (pixels removed one by one in argsort(-R) order), the Section IV-A inpainting sentence, Appendices A-B, and the Section IX discussion (which calls pixel-flipping only an indirect assessment and offers no geometry or inpainting control): no inpainting algorithm is named, no artefact validation is reported despite the claim that artefacts are avoided, and no control equates removal geometry across methods. I reproduced the reviewer's standalone script exactly: with the same 256 removed pixels on the same texture, neighbour-filled scattered pixels have MSE 3.243 while a contiguous 16x16 hole diffusion-inpainted has MSE 1466.883 (ratio 452.37), because hole-interior pixels are far from observed data. The inpainted images entering the network therefore differ systematically by method geometry, so Figure 6 score-decay comparisons confound faithfulness with fill-in distortion. Precision note: IG and LRP are both pixel-level, so their contrast differs in clustering degree rather than kind, but the Occlusion-versus-pixel-method comparisons and the general faithfulness attribution in claim C1 remain confounded, which is the ticket's core claim and stands.
  - **Anchor (Section IV opening paragraph (Fig. 5 setup), occlusion settings, `text`, `parsed/paper.md`):**
    > occluding patches of size 32 × 32 pixels with
    > stride 16.
  - **Anchor (Section IV opening paragraph (Fig. 5 setup), contrasting map styles, `text`, `parsed/paper.md`):**
    > Occlusion-based explanations
    > are coarse and are indicating relevant regions rather than the
    > relevant pixel features.
  - **Anchor (Section IV opening paragraph (Fig. 5 setup), Integrated Gradients map style, `text`, `parsed/paper.md`):**
    > Integrated Gradients produces very fine
    > pixel-wise explanations containing both substantial amounts
  - **Anchor (Section IV-A, paragraph introducing the Figure 6 pixel-flipping experiment, `text`, `parsed/paper.md`):**
    > are imputed using a simple inpainting algorithm, which avoids
    > introducing visual artefacts in the image.
  - **Anchor (Section IV-A, paragraph interpreting Integrated Gradients in Figure 6, `text`, `parsed/paper.md`):**
    > after 10% flipping has lost most of its prediction score, but
    > visually appears almost intact.
  - **Anchor (Section IV-A, paragraph introducing the Figure 6 pixel-flipping experiment, `text`, `parsed/paper.md`):**
    > At each step of pixel-flipping, removed pixels
    > are imputed using a simple inpainting algorithm, which avoids
    > introducing visual artefacts in the image.
  - **Anchor (Section IV-A, Algorithm 3 Pixel-Flipping, `text`, `parsed/paper.md`):**
    > for p in argsort(−R) do

### [LOW] Additive-model Shapley values omit the zero-input baseline term (`tkt_d8a32c6d02ae`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Section V-A the paper adopts the payoff v(S) = f(x_S), with features outside S set to zero, and then states that for an additive model f(x) = sum_i f_i(x_i) the Shapley values take the simple form phi_i = f_i(x_i). That closed form misses a baseline term: adding feature i to any coalition changes the payoff by f_i(x_i) - f_i(0), because feature i moves from the zero setting used outside the coalition to x_i, so the Shapley value is f_i(x_i) - f_i(0), not f_i(x_i), unless f_i(0) = 0 is assumed. The paper states no such assumption. The same missing baseline affects the efficiency statement printed just before: the Shapley values sum to f(x) - f(0), not to v(P) = f(x), whenever f(0) is non-zero. A hard-coded three-feature counterexample in the verification script gives Shapley values [2, -2, 12] where f_i(x_i) = [7, 5, 10], and a total of 12 where f(x) = 22 and f(0) = 10. This is a localized formula error: the Table I entry that occlusion of a single feature matches the Shapley value for additive models still holds, because occlusion also gives f_i(x_i) - f_i(0), so the error does not overturn the table's checkmarks.

**Evidence Anchors:**
- **Location:** Section V-A, Shapley values for additive models (`text`, file `parsed/paper.md`)
> (using Eq. (4)) take the simple form φi = fi(xi).
- **Location:** Section V-A, Eq. (4) payoff function v(S) = f(xS) (`text`, file `parsed/paper.md`)
> i.e. input features not in S are set to zero (see e.g. [5]), and
- **Location:** Section V-A, Shapley efficiency axiom (`text`, file `parsed/paper.md`)
> i φi = v(P)), symmetry,

**Math / Logic Trace:**

1) Eq. (4) payoff: v(S) = f(x_S) with x_j = 0 for j not in S. 2) Additive model: v(S) = sum_{j in S} f_j(x_j) + sum_{j not in S} f_j(0). 3) For i not in S, the marginal contribution is v(S union {i}) - v(S) = f_i(x_i) - f_i(0), independent of S. 4) The Shapley weights alpha_S = |S|!(|P|-1-|S|)!/|P|! sum to 1 over S subseteq P\{i}, so phi_i = f_i(x_i) - f_i(0). Equality with f_i(x_i) requires the unstated extra assumption f_i(0) = 0. 5) Summing gives sum_i phi_i = f(x) - sum_i f_i(0) = f(x) - f(0), whereas the printed efficiency identity sum_i phi_i = v(P) = f(x) requires f(0) = 0. Counterexample (verification script): f_i(t)=a_i t+b_i with x=[2,-1,3], a=[1,2,4], b=f_i(0)=[5,7,-2] gives phi=[2,-2,12], f_i(x_i)=[7,5,10], sum phi_i=12, f(x)=22, f(0)=10.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Section V-A the paper adopts the payoff v(S) = f(x_S), with features outside S set to zero, and then states that for an additive model f(x) = sum_i f_i(x_i) the Shapley values take the simple form phi_i = f_i(x_i). That closed form misses a baseline term: adding feature i to any coalition changes the payoff by f_i(x_i) - f_i(0), because feature i moves from the zero setting used outside the coalition to x_i, so the Shapley value is f_i(x_i) - f_i(0), not f_i(x_i), unless f_i(0) = 0 is assumed. The paper states no such assumption. The same missing baseline affects the efficiency statement printed just before: the Shapley values sum to f(x) - f(0), not to v(P) = f(x), whenever f(0) is non-zero. A hard-coded three-feature counterexample in the verification script gives Shapley values [2, -2, 12] where f_i(x_i) = [7, 5, 10], and a total of 12 where f(x) = 22 and f(0) = 10. This is a localized formula error: the Table I entry that occlusion of a single feature matches the Shapley value for additive models still holds, because occlusion also gives f_i(x_i) - f_i(0), so the error does not overturn the table's checkmarks.
  - **Anchor (Section V-A, Shapley values for additive models, `text`, `parsed/paper.md`):**
    > (using Eq. (4)) take the simple form φi = fi(xi).
  - **Anchor (Section V-A, Eq. (4) payoff function v(S) = f(xS), `text`, `parsed/paper.md`):**
    > i.e. input features not in S are set to zero (see e.g. [5]), and
  - **Anchor (Section V-A, Shapley efficiency axiom, `text`, `parsed/paper.md`):**
    > i φi = v(P)), symmetry,
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed independently. Section V-A defines the payoff by Eq. (4), v(S)=f(xS), with features outside S set to zero, and then states unconditionally that for an additive model f(x)=sum_i f_i(x_i) the Shapley values take the form phi_i=f_i(x_i). For any coalition S not containing i, joining S changes the payoff by f_i(x_i)-f_i(0), because feature i moves from the zero setting used outside the coalition to x_i; since the Shapley weights sum to 1, phi_i=f_i(x_i)-f_i(0), not f_i(x_i), unless f_i(0)=0 is assumed. I searched Section V, Section VI, the footnotes and appendices and found no such assumption for general additive models (the homogeneous-linear restriction in Proposition 1, where f_i(0)=0, is a separate, narrower case and does not cover the unconditional Section V-A sentence). The corrected form is also the invariant one under shifting constants between the f_i components. The same omission affects the printed efficiency identity: the values sum to f(x)-f(0), not to v(P)=f(x), when f(0) is non-zero. I reproduced the reviewer's hard-coded three-feature counterexample: with f_i(t)=a_i*t+b_i, x=[2,-1,3], a=[1,2,4], b=f_i(0)=[5,7,-2], the Shapley values are [2,-2,12] whereas f_i(x_i)=[7,5,10], and sum phi_i=12 whereas f(x)=22 and f(0)=10. Impact is minor and localized as the reviewer states: Occlude-1 for an additive model also gives f_i(x_i)-f_i(0), so the TABLE I checkmark relating Occlude-1 to Shapley values for nonlinear additive models still holds; the error is in the printed closed form and efficiency statement, not in that table entry.
  - **Anchor (Section V-A, Shapley values for additive models, `text`, `parsed/paper.md`):**
    > (using Eq. (4)) take the simple form φi = fi(xi).
  - **Anchor (Section V-A, Eq. (4) payoff function v(S) = f(xS), `text`, `parsed/paper.md`):**
    > i.e. input features not in S are set to zero (see e.g. [5]), and
  - **Anchor (Section V-A, Shapley efficiency axiom, `text`, `parsed/paper.md`):**
    > i φi = v(P)), symmetry,


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (4)

### [HIGH] AudioMNIST cross-validation split size contradicts the stated speaker and recording counts, and the reported mean accuracies cannot arise from splits of the stated size (`tkt_a86819e91c93`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `sample_size_drift`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section VII-B says each speaker contributed 50 recordings of each of the 10 digits, giving 500 recordings per speaker, and that each of the four speaker groups contains 3 male plus 3 female speakers. That makes 3,000 recordings per group, not the 1,000 stated in the text. The two reported mean accuracies also cannot be obtained from four equal groups of 1,000 test recordings each: with 4,000 test predictions in total the attainable means nearest the reported values round to 91.75% and 95.88%, not 91.74% and 95.87%. With groups of 3,000 both reported values are attainable, which points to the stated group size being wrong by a factor of three. Either way the test-set size behind the headline speech accuracies is misstated or undisclosed subsampling occurred, so the precision of those accuracies cannot be reconstructed from the paper.

**Evidence Anchors:**
- **Location:** Section VII-B, AudioMNIST data description (`text`)
> 50 repetitions per digit and speaker, in a 48kHz sampling
- **Location:** Section VII-B, AudioMNIST data description (`text`)
> annotations for spoken digit (0-9) and sex
- **Location:** Section VII-B, AudioMNIST cross-validation description (`text`)
> are grouped into four sets of 3 male speakers and 3 female
- **Location:** Section VII-B, AudioMNIST cross-validation description (`text`)
> Each of the four splits thus contains 1000 waveform
- **Location:** Section VII-B, waveform model result (`text`)
> 91.74% ± 8.60% across all splits.
- **Location:** Section VII-B, spectrogram model result (`text`)
> even increased slightly from 91.74% to 95.87%.

**Math / Logic Trace:**

Recordings per speaker = 10 digits (0-9) x 50 repetitions = 500. Speakers per group = 3 male + 3 female = 6. Derived recordings per group = 6 x 500 = 3,000, contradicting the stated 1,000 (ratio 3.0). Achievability check assuming four equal test groups: if each group had 1,000 test recordings (4,000 total), the mean accuracy must be k/4000 x 100 for integer k; no k rounds (half-up, 2 decimals) to 91.74% (nearest are 91.725% -> 91.73% and 91.75%) or to 95.87% (nearest 95.875% -> 95.88%). If each group had 3,000 (12,000 total), k=11009 gives 91.7417% -> 91.74% and k=11504 gives 95.8667% -> 95.87%, so the reported means fit the derived size, not the stated size. Therefore at least one reported quantity (split size or the sampling actually used) is wrong, and any undisclosed subsampling to 1,000 would itself contradict the attainable means.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section VII-B says each speaker contributed 50 recordings of each of the 10 digits, giving 500 recordings per speaker, and that each of the four speaker groups contains 3 male plus 3 female speakers. That makes 3,000 recordings per group, not the 1,000 stated in the text. The two reported mean accuracies also cannot be obtained from four equal groups of 1,000 test recordings each: with 4,000 test predictions in total the attainable means nearest the reported values round to 91.75% and 95.88%, not 91.74% and 95.87%. With groups of 3,000 both reported values are attainable, which points to the stated group size being wrong by a factor of three. Either way the test-set size behind the headline speech accuracies is misstated or undisclosed subsampling occurred, so the precision of those accuracies cannot be reconstructed from the paper.
  - **Anchor (Section VII-B, AudioMNIST data description, `text`):**
    > 50 repetitions per digit and speaker, in a 48kHz sampling
  - **Anchor (Section VII-B, AudioMNIST data description, `text`):**
    > annotations for spoken digit (0-9) and sex
  - **Anchor (Section VII-B, AudioMNIST cross-validation description, `text`):**
    > are grouped into four sets of 3 male speakers and 3 female
  - **Anchor (Section VII-B, AudioMNIST cross-validation description, `text`):**
    > Each of the four splits thus contains 1000 waveform
  - **Anchor (Section VII-B, waveform model result, `text`):**
    > 91.74% ± 8.60% across all splits.
  - **Anchor (Section VII-B, spectrogram model result, `text`):**
    > even increased slightly from 91.74% to 95.87%.

### [HIGH] Spectrogram-versus-waveform speech comparison changes the network architecture at the same time as the input representation, and the spectrogram result is reported without any spread (`tkt_251bec175ebb`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Section VII-B the waveform model is a one-dimensional convolutional network, while the spectrogram model is AlexNet applied to two-dimensional spectrogram images. The authors state both changes themselves, yet the concluding sentence credits the move from waveform to spectrogram with raising accuracy from 91.74% to 95.87%. Because the representation and the architecture changed together, the 4.13 percentage point gap cannot be attributed to the spectrogram representation alone. The evidence as reported also cannot establish an increase: the waveform result varies by plus/minus 8.60 percentage points across the four splits, larger than the whole gap, while the spectrogram result is given as a single number with no per-split values or spread, so no paired comparison across the same splits can be reconstructed.

**Evidence Anchors:**
- **Location:** Section VII-B, waveform CNN description (`text`)
> comprised of six 1d-convolution layers interleaved with maxpooling layers and topped of with three fully connected
- **Location:** Section VII-B, switch to spectrogram input (`text`)
> More precisely, we exchange the raw waveform representation of the data with a corresponding 228 × 230
- **Location:** Section VII-B, switch to spectrogram input (`text`)
> Consequently we also exchange
- **Location:** Section VII-B, switch to spectrogram input (`text`)
> the neural network architecture and use an AlexNet [99]
- **Location:** Section VII-B, waveform model result (`text`)
> 91.74% ± 8.60% across all splits.
- **Location:** Section VII-B, spectrogram model result (`text`)
> even increased slightly from 91.74% to 95.87%.

**Math / Logic Trace:**

Design: waveform arm = raw waveform + six-layer 1D CNN; spectrogram arm = STFT spectrogram + AlexNet 2D CNN. Two factors change at once, so the contrast estimates (representation + architecture) jointly, not the representation effect claimed in the concluding sentence. Uncertainty as reported: gap = 95.87 - 91.74 = 4.13 percentage points; waveform standard deviation across 4 splits = 8.60 points (gap/SD = 0.480); standard error of the waveform mean = 8.60/sqrt(4) = 4.30 points, already larger than the gap, and its 95% t interval (df=3) is [78.06, 105.42] before clipping to [0,100]. This interval is for the waveform mean alone and is not a paired test, which is exactly the point: the paper reports no spectrogram spread and no per-split spectrogram values, so a reader cannot compute the paired per-split differences that a valid comparison on the same speaker groups would require. The claim of an increase is therefore not established by the numbers as presented, independently of the architecture confound.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Section VII-B the waveform model is a one-dimensional convolutional network, while the spectrogram model is AlexNet applied to two-dimensional spectrogram images. The authors state both changes themselves, yet the concluding sentence credits the move from waveform to spectrogram with raising accuracy from 91.74% to 95.87%. Because the representation and the architecture changed together, the 4.13 percentage point gap cannot be attributed to the spectrogram representation alone. The evidence as reported also cannot establish an increase: the waveform result varies by plus/minus 8.60 percentage points across the four splits, larger than the whole gap, while the spectrogram result is given as a single number with no per-split values or spread, so no paired comparison across the same splits can be reconstructed.
  - **Anchor (Section VII-B, waveform CNN description, `text`):**
    > comprised of six 1d-convolution layers interleaved with maxpooling layers and topped of with three fully connected
  - **Anchor (Section VII-B, switch to spectrogram input, `text`):**
    > More precisely, we exchange the raw waveform representation of the data with a corresponding 228 × 230
  - **Anchor (Section VII-B, switch to spectrogram input, `text`):**
    > Consequently we also exchange
  - **Anchor (Section VII-B, switch to spectrogram input, `text`):**
    > the neural network architecture and use an AlexNet [99]
  - **Anchor (Section VII-B, waveform model result, `text`):**
    > 91.74% ± 8.60% across all splits.
  - **Anchor (Section VII-B, spectrogram model result, `text`):**
    > even increased slightly from 91.74% to 95.87%.

### [MEDIUM] General claim that the retrained face-age model can no longer be fooled by smiling rests on four heatmaps of two people, with no smiling-stratified accuracy reported (`tkt_7abcdbf6eda8`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The smile evidence in Section VII-A consists of Figure 14: one woman labelled 60+ and three images of the same man labelled 48-53 shown with different smile intensities, i.e. four images of two distinct people. From the bottom row of that figure the text moves to general statements that the new model no longer treats a smile as evidence against the 60+ class and can no longer be fooled by smiling. Table 3 reports only overall accuracy and 1-off accuracy for the two training pipelines; no accuracy broken down by smiling versus not smiling, and no test on older smiling people as a group, is reported. Four qualitative heatmaps of two identities cannot support a population-level statement about the model's behaviour whenever a person smiles, even though the overall accuracy improvement in Table 3 (56.5% to 63.0%, 1-off 90.0% to 96.0%) is a separate, aggregate result.

**Evidence Anchors:**
- **Location:** Section VII-A, description of the Figure 14 examples (`text`)
> dataset; a woman labelled (60+) and three images of the same
- **Location:** Section VII-A, description of the Figure 14 examples (`text`)
> male labelled (48-53) with smiles of varying intensities.
- **Location:** Section VII-A, retrained model heatmaps (`text`)
> no longer considers the smile as contradictory to the class.
- **Location:** Section VII-A, retrained model heatmaps (`text`)
> can no longer be fooled
- **Location:** Section VII-A, retrained model heatmaps (`text`)
> by just smiling into the camera.
- **Location:** Section VII-A, Table 3 discussion (`text`)
> IMDB-WIKI pretraining step has improved the generalization

**Math / Logic Trace:**

Shown evidence: 1 woman + 3 images of 1 man = 4 images, 2 distinct people. Reported aggregate metrics (Table 3): overall accuracy and 1-off accuracy only, for ImageNet-pretrained versus IMDB-WIKI-pretrained pipelines; smiling-stratified metrics reported = none. Logic: a universal behavioural claim ('can no longer be fooled by just smiling') is inferred from heatmaps for 2 identities, with the male identity repeated three times with varying smiles. There is no denominator of smiling older faces, no subgroup accuracy, and no counterfactual (same face with/without smile) evaluation across the dataset, so the prevalence or elimination of the smile shortcut in general is not measured. The authors themselves note a replacement glasses shortcut in the same examples, which further shows the four examples establish at most a change for those images, not removal of smile reliance model-wide. This does not overturn the Table 3 aggregate gain; it weakens the specific mechanistic claim attached to it.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The smile evidence in Section VII-A consists of Figure 14: one woman labelled 60+ and three images of the same man labelled 48-53 shown with different smile intensities, i.e. four images of two distinct people. From the bottom row of that figure the text moves to general statements that the new model no longer treats a smile as evidence against the 60+ class and can no longer be fooled by smiling. Table 3 reports only overall accuracy and 1-off accuracy for the two training pipelines; no accuracy broken down by smiling versus not smiling, and no test on older smiling people as a group, is reported. Four qualitative heatmaps of two identities cannot support a population-level statement about the model's behaviour whenever a person smiles, even though the overall accuracy improvement in Table 3 (56.5% to 63.0%, 1-off 90.0% to 96.0%) is a separate, aggregate result.
  - **Anchor (Section VII-A, description of the Figure 14 examples, `text`):**
    > dataset; a woman labelled (60+) and three images of the same
  - **Anchor (Section VII-A, description of the Figure 14 examples, `text`):**
    > male labelled (48-53) with smiles of varying intensities.
  - **Anchor (Section VII-A, retrained model heatmaps, `text`):**
    > no longer considers the smile as contradictory to the class.
  - **Anchor (Section VII-A, retrained model heatmaps, `text`):**
    > can no longer be fooled
  - **Anchor (Section VII-A, retrained model heatmaps, `text`):**
    > by just smiling into the camera.
  - **Anchor (Section VII-A, Table 3 discussion, `text`):**
    > IMDB-WIKI pretraining step has improved the generalization

### [LOW] Several in-text Figure 20 panel pointers in Section VIII-B refer to panels that the Figure 20 caption assigns to different studies (`tkt_946251e42aed`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the applications survey in Section VIII-B, the galaxy-morphology paragraph first cites Figure 20(c) and then, for the same learned filters, cites Figure 20(f). The caption assigns the galaxy filters to panel (c) and mortality-from-ECG to panel (f). The brain-computer-interface work is pointed to Figure 20(b) and Figure 20(d), but the caption and credits assign its EEG relevance maps to panel (e), while panel (b) is the radar example and panel (d) is the fMRI example. Conversely, the fMRI decoding work is described with a pointer to Figure 20(e), although the caption assigns the whole-brain fMRI decoding to panel (d). Readers following these pointers land on unrelated panels, although the later pointers to panels (f) through (i) match the caption.

**Evidence Anchors:**
- **Location:** Section VIII-B, galaxy morphology paragraph (`text`)
> Fig. 20 (c) shows a machine learning based
- **Location:** Section VIII-B, galaxy morphology paragraph (`text`)
> different classes (see Fig. 20 (f)).
- **Location:** Figure 20 caption, panel (c) (`text`)
> (c) Learned filter weights from the first convolutional layer of a deep neural network trained for galaxy
- **Location:** Figure 20 caption, panel (f) (`text`)
> (f) Prediction of mortality from ECG time series data.
- **Location:** Section VIII-B, brain-computer-interface paragraph (`text`)
> (see Fig. 20 (b)), namely focus on the contralateral sensorimotor cortex
- **Location:** Section VIII-B, brain-computer-interface paragraph (`text`)
> Fig. 20 (d)). This increased resolution (knowing which sources
- **Location:** Figure 20 caption, panel (d) (`text`)
> (d) A whole-brain fMRI volume is decoded using a DNN. The decoding decision is explained voxel-wise
- **Location:** Figure 20 caption, panel (e) (`text`)
> (e) Example of LRP relevance maps for a single EEG trial of
- **Location:** Section VIII-B, fMRI decoding paragraph (`text`)
> (e) which visualizes the exemplar voxels that are used by the

**Math / Logic Trace:**

Pointer-versus-caption mapping: galaxy filters are cited in text as both (c) and (f) within one paragraph; caption (c)=galaxy filters, caption (f)=ECG mortality, so the (f) pointer is wrong. Brain-computer-interface EEG relevance maps are cited in text as (b) and (d); caption (b)=MRMS radar prediction, caption (d)=fMRI decoding, caption (e)=single-trial EEG LRP maps (the credited source for that work), so both (b) and (d) pointers are wrong for that work. Voxel-visualisation text for the fMRI work cites (e); caption (d)=whole-brain fMRI voxel decoding, so that pointer is wrong. All conflicts are internal to Section VIII-B and its Figure 20 caption; no external lookup is needed, and no numerical result depends on these pointers.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the applications survey in Section VIII-B, the galaxy-morphology paragraph first cites Figure 20(c) and then, for the same learned filters, cites Figure 20(f). The caption assigns the galaxy filters to panel (c) and mortality-from-ECG to panel (f). The brain-computer-interface work is pointed to Figure 20(b) and Figure 20(d), but the caption and credits assign its EEG relevance maps to panel (e), while panel (b) is the radar example and panel (d) is the fMRI example. Conversely, the fMRI decoding work is described with a pointer to Figure 20(e), although the caption assigns the whole-brain fMRI decoding to panel (d). Readers following these pointers land on unrelated panels, although the later pointers to panels (f) through (i) match the caption.
  - **Anchor (Section VIII-B, galaxy morphology paragraph, `text`):**
    > Fig. 20 (c) shows a machine learning based
  - **Anchor (Section VIII-B, galaxy morphology paragraph, `text`):**
    > different classes (see Fig. 20 (f)).
  - **Anchor (Figure 20 caption, panel (c), `text`):**
    > (c) Learned filter weights from the first convolutional layer of a deep neural network trained for galaxy
  - **Anchor (Figure 20 caption, panel (f), `text`):**
    > (f) Prediction of mortality from ECG time series data.
  - **Anchor (Section VIII-B, brain-computer-interface paragraph, `text`):**
    > (see Fig. 20 (b)), namely focus on the contralateral sensorimotor cortex
  - **Anchor (Section VIII-B, brain-computer-interface paragraph, `text`):**
    > Fig. 20 (d)). This increased resolution (knowing which sources
  - **Anchor (Figure 20 caption, panel (d), `text`):**
    > (d) A whole-brain fMRI volume is decoded using a DNN. The decoding decision is explained voxel-wise
  - **Anchor (Figure 20 caption, panel (e), `text`):**
    > (e) Example of LRP relevance maps for a single EEG trial of
  - **Anchor (Section VIII-B, fMRI decoding paragraph, `text`):**
    > (e) which visualizes the exemplar voxels that are used by the


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
