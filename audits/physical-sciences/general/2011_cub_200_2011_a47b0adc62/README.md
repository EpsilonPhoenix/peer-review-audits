# Audit Report: CUB_200_2011

## Executive Summary

- **Paper ID:** `cub_200_2011_a47b0adc62`
- **Status:** `completed`
- **Authors:** Catherine Wah, Steve Branson, Peter Welinder, Pietro Perona, Serge Belongie
- **Year:** 2011
- **Venue:** CaltechAUTHORS (California Institute of Technology)
- **Discipline:** Physical Sciences
- **Paper Type:** `methodological`
- **Identification Strategy:** None (descriptive dataset construction and benchmark evaluation; no causal identification strategy such as DiD, IV, RCT, or RDD)
- **Generated At:** 2026-12-18 00:51:28 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 2 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 1 |
| Total Tickets | 3 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Section 2. Dataset Specification and Collection, Bird Species paragraph; Figure 6(a) dataset statistics]: CUB-200-2011 contains 11,788 images of 200 bird species, roughly doubling the number of images per category relative to the earlier CUB-200, with most classes having about 60 images.
  > The dataset contains 11,788 images
of 200 bird species.
- **`C2`** [Section 2. Dataset Specification and Collection (Bounding Boxes, Attributes, and Part Locations); Figures 2-5]: Every image is annotated with a bounding box, part locations for 15 parts (ground truth taken as the median over 5 Mechanical Turk users per image), and attribute labels from 28 attribute groupings comprising 312 binary attributes.
  > Each image is annotated with bounding box, part location,
and attribute labels.
- **`C3`** [Section 4. Benchmarks and Baseline Experiments, Benchmark 1 Localized Species Categorization; Figure 7(d)]: Localized species categorization baseline: using ground-truth part locations with RGB color histograms and histograms of vector-quantized SIFT descriptors classified by a linear SVM achieves 17.3% classification accuracy over 200 bird classes.
  > classification accuracy of 17.3% (see Fig 7(d)).
- **`C4`** [Section 4. Benchmarks and Baseline Experiments, Benchmark 2 Part Localization; Figure 8]: Part localization baseline: using HOG-based part detectors and a mixture of tree-structured pictorial structures on full uncropped images achieves an average error of 2.47 standard deviations, versus about 1 standard deviation for an average Mechanical Turk user, with per-part error bounded at 5 standard deviations.
  > mixture of tree-structured pictorial structures, we obtained an average error of 2.47 standard deviations (by
contrast, an average MTurk user should be off by 1
- **`C5`** [Section 4. Benchmarks and Baseline Experiments, Benchmark 3 Species Categorization/Detection; Figure 7(b)]: Full-image species categorization/detection baseline: detecting the most likely part configuration with a universal bird detector and then applying the localized species classifier achieves 10.3% classification accuracy over 200 bird classes on uncropped images.
  > classifier (as for benchmark 1), we obtained a classification accuracy of 10.3% (see Fig 7(b)).

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [HIGH] Section 4 baselines lack a train/test protocol and key settings needed for replication (`tkt_359ad8d1c5fc`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 4 names the broad ingredients for the three starting scores, but it never says which pictures were used for practice and which were used for final scoring, how many final scoring pictures there were, whether the two sets were kept separate, how the 5-picture and 52-picture practice sets were chosen, or the exact settings used for measuring colour and shape around each part, training the scoring rules, or finding the parts. It also does not say exactly how the spread of clicks in the two picture directions was combined into the single spread number used for the part-finding score. Another team therefore cannot rerun the three baselines or tell how precise the reported scores are from the paper alone.

**Evidence Anchors:**
- **Location:** Section 4, Benchmark 1 Localized Species Categorization (`text`)
> classification accuracy of 17.3% (see Fig 7(d)).
- **Location:** Section 4, Benchmark 1 Localized Species Categorization (`text`)
> color histograms and histograms of vector-quantized
- **Location:** Section 4, Benchmark 2 Part Localization, error normalization (`text`)
> basis by the standard deviation over part click locations for multiple MTurk users.
- **Location:** Section 4, Benchmark 2 Part Localization (`text`)
> mixture of tree-structured pictorial structures, we obtained an average error of 2.47 standard deviations (by
- **Location:** Section 4, Benchmark 3 Species Categorization/Detection (`text`)
> classifier (as for benchmark 1), we obtained a classification accuracy of 10.3% (see Fig 7(b)).

**Math / Logic Trace:**

Logic trace: (1) The three Section 4 method sentences name only broad method families (RGB/vector-quantized SIFT histograms with a linear SVM; HOG part detectors with a mixture of tree-structured pictorial structures; a universal detector followed by the localized classifier) and give no train/test split, test-set size, disjointness statement, or subset-selection rule for the 5 vs 52 training images per class shown in Figure 7. (2) No patch radius around parts, colour-binning, SIFT dictionary size/spacing, SVM regularization/class weighting, HOG or pictorial-structure training settings, mixture count, or optimization details are given anywhere in Section 4. (3) Benchmark 2 says distance is 'normalized on a per-part basis by the standard deviation over part click locations', but a click location is two-dimensional while a single standard deviation is used, and the text never states whether the spread is per-coordinate, pooled, or radial; Section 2 also defines ground truth as the median of the same 5 users per image, so the 'average MTurk user should be off by 1 standard deviation' comparator depends on which aggregation and self-inclusion rule is intended. The standalone script transcribes the Section 4 text and searches it for protocol terms: all 12 searched protocol phrases (test set/images, held-out, cross-validation, patch size, codebook size, regularization, hyperparameter, randomly selected, seed, disjoint) are absent, while the method names and three headline numbers are present. This is a verifiability flaw, not an arithmetic error: the numbers themselves match Figure 7 at 52 training images/class (see second ticket).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 4 names the broad ingredients for the three starting scores, but it never says which pictures were used for practice and which were used for final scoring, how many final scoring pictures there were, whether the two sets were kept separate, how the 5-picture and 52-picture practice sets were chosen, or the exact settings used for measuring colour and shape around each part, training the scoring rules, or finding the parts. It also does not say exactly how the spread of clicks in the two picture directions was combined into the single spread number used for the part-finding score. Another team therefore cannot rerun the three baselines or tell how precise the reported scores are from the paper alone.
  - **Anchor (Section 4, Benchmark 1 Localized Species Categorization, `text`):**
    > classification accuracy of 17.3% (see Fig 7(d)).
  - **Anchor (Section 4, Benchmark 1 Localized Species Categorization, `text`):**
    > color histograms and histograms of vector-quantized
  - **Anchor (Section 4, Benchmark 2 Part Localization, error normalization, `text`):**
    > basis by the standard deviation over part click locations for multiple MTurk users.
  - **Anchor (Section 4, Benchmark 2 Part Localization, `text`):**
    > mixture of tree-structured pictorial structures, we obtained an average error of 2.47 standard deviations (by
  - **Anchor (Section 4, Benchmark 3 Species Categorization/Detection, `text`):**
    > classifier (as for benchmark 1), we obtained a classification accuracy of 10.3% (see Fig 7(b)).
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed after checking the whole paper, including Section 4, the figure captions and panel titles, and the document's footnotes, appendices and replication list (no footnotes, appendices or replication files are present). Section 4 gives only broad method names and the three scores. It never states a train/test split, the test set size, whether the sets were kept separate, how the 5 and 52 training images per class in Figure 7 were chosen, or the settings for the part patches, colour and shape histograms, SIFT dictionary, SVM training, or part detectors. Figure 7 adds training counts and accuracies, but still no test protocol or settings. The part-localization sentence also leaves unclear how the spread of two-dimensional clicks was combined into the single standard-deviation number. Another team therefore cannot rerun the three baselines or judge how precise the scores are from the paper alone. The numbers themselves match Figure 7 at 52 training images per class, so this is a verifiability flaw, not a rounding error.
  - **Anchor (Section 4, Benchmark 1 Localized Species Categorization, `text`):**
    > classification accuracy of 17.3% (see Fig 7(d)).
  - **Anchor (Section 4, Benchmark 1 Localized Species Categorization, `text`):**
    > color histograms and histograms of vector-quantized
  - **Anchor (Section 4, Benchmark 2 Part Localization, error normalization, `text`):**
    > basis by the standard deviation over part click locations for multiple MTurk users.
  - **Anchor (Section 4, Benchmark 2 Part Localization, `text`):**
    > mixture of tree-structured pictorial structures, we obtained an average error of 2.47 standard deviations (by
  - **Anchor (Section 4, Benchmark 3 Species Categorization/Detection, `text`):**
    > classifier (as for benchmark 1), we obtained a classification accuracy of 10.3% (see Fig 7(b)).

### [LOW] Figure 6(d) labeling-time chart omits four of the 15 parts and adds two group labels (`tkt_85b61edc54a0`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 2 states that 15 parts were annotated in each image, and Figure 2(a) shows those 15 leaf parts under the Head and Body groupings. However, panel (d) of Figure 6, the chart of average part labeling time, has a legend with only 13 entries. Eleven entries are among the claimed 15 parts, but back, forehead, left leg, and right leg are missing, while body and head appear instead even though Figure 2(a) presents them as groupings that contain sub-parts rather than as two of the 15 leaf parts. The chart therefore does not show labeling time for each of the 15 parts as its caption describes, although the text and Figure 2(a) themselves consistently report 15 parts.

**Evidence Anchors:**
- **Location:** Section 2, Dataset Specification and Collection, Part Locations paragraph (`text`, file `parsed/paper.md`)
> A total of 15 parts (see Fig 2(a)) were
- **Location:** Section 2, Dataset Specification and Collection, Bird Species paragraph (pointer to Figure 6) (`text`, file `parsed/paper.md`)
> for more detailed dataset statistics.

**Math / Logic Trace:**

Set-count trace: (1) The claimed leaf parts are the 15 labels in Figure 2(a): 8 at body level (back, breast, belly, tail, left wing, right wing, left leg, right leg) plus 7 at head level (beak, crown, forehead, left eye, right eye, nape, throat); in that diagram Head and Body are the internal nodes joining the sub-parts. This matches the Section 2 statement of 15 parts. (2) Transcribing the Figure 6(d) legend in order gives 13 entries: body, head, tail, beak, right eye, left eye, right wing, left wing, belly, crown, nape, throat, breast. (3) Intersection with the claimed 15 is 11 parts. Missing are back, forehead, left leg, and right leg (4 parts); the two extra legend entries are the group labels body and head. Hence 15 claimed parts minus 13 legend entries = 2 fewer entries, composed of 4 omitted leaf parts partly masked by 2 group labels. (4) Impact is localized to Figure 6(d): the Section 2 text, Figure 2(a), and the Figure 3 caption all agree on 15 parts and 5 workers per image, so this chart error does not by itself overturn the 11,788-image / 200-species counts or the 15-part annotation design.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 2 states that 15 parts were annotated in each image, and Figure 2(a) shows those 15 leaf parts under the Head and Body groupings. However, panel (d) of Figure 6, the chart of average part labeling time, has a legend with only 13 entries. Eleven entries are among the claimed 15 parts, but back, forehead, left leg, and right leg are missing, while body and head appear instead even though Figure 2(a) presents them as groupings that contain sub-parts rather than as two of the 15 leaf parts. The chart therefore does not show labeling time for each of the 15 parts as its caption describes, although the text and Figure 2(a) themselves consistently report 15 parts.
  - **Anchor (Section 2, Dataset Specification and Collection, Part Locations paragraph, `text`, `parsed/paper.md`):**
    > A total of 15 parts (see Fig 2(a)) were
  - **Anchor (Section 2, Dataset Specification and Collection, Bird Species paragraph (pointer to Figure 6), `text`, `parsed/paper.md`):**
    > for more detailed dataset statistics.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed independently. Section 2 states that 15 parts were annotated, and Figure 2(a) (parsed/figures/fig_p4_2.png) shows 15 leaf labels -- back, breast, belly, tail, left wing, right wing, left leg, right leg, beak, crown, forehead, left eye, right eye, nape, throat -- beneath the Head and Body grouping hubs. The Figure 6(d) Average Part Labeling Time legend (parsed/figures/fig_p6_10.png) instead lists only 13 entries: body, head, tail, beak, right eye, left eye, right wing, left wing, belly, crown, nape, throat, breast. Only 11 of the claimed 15 leaf parts appear; back, forehead, left leg and right leg are missing, while the grouping labels body and head appear in their place. I checked the full 8-page PDF text and captions before confirming: the Figure 2 caption calls panel (a) the 15 part location labels, the Figure 3 caption says 15 different parts with 5 workers per image, and the Figure 6 caption describes panel (d) as the time to label each part. The only footnotes are two source URLs, and there is no appendix, discussion or limitations text explaining the omission or presenting body/head as location parts, so no valid defense exists in the paper. The flaw is real but localized to Figure 6(d) and minor in impact: the Section 2 text, Figure 2(a) and Figure 3 caption consistently support the 15-part design, and the error does not by itself overturn the 11,788-image / 200-species counts.
  - **Anchor (Section 2, Dataset Specification and Collection, Part Locations paragraph, `text`, `parsed/paper.md`):**
    > A total of 15 parts (see Fig 2(a)) were
  - **Anchor (Section 2, Dataset Specification and Collection, Bird Species paragraph (pointer to Figure 6), `text`, `parsed/paper.md`):**
    > for more detailed dataset statistics.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 1)

Preserved for precision auditing, false-positive analysis, and prompt tuning.

<details>
<summary>Expand 1 withdrawn ticket(s)</summary>

### [LOW] Benchmark accuracies in the text omit the 52-images-per-class condition shown in Figure 7 (`tkt_9ea51b5093d1`)

- **Verdict:** `WITHDRAWN`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The main text gives 17.3% when the true part positions are known and 10.3% when they must be found, but it does not say in the text that both scores come from the largest practice set, with 52 pictures per species for learning. Figure 7 shows the same methods with only 5 learning pictures per species score 10.05% and 6.94%. The headline numbers match Figure 7, so this is a missing-condition problem in the text rather than wrong rounding.

**Evidence Anchors:**
- **Location:** Section 4, Benchmark 1 Localized Species Categorization (`text`)
> classification accuracy of 17.3% (see Fig 7(d)).
- **Location:** Section 4, Benchmark 3 Species Categorization/Detection (`text`)
> classifier (as for benchmark 1), we obtained a classification accuracy of 10.3% (see Fig 7(b)).
- **Location:** Figure 7 caption (`text`)
> The 2 images on the left show results with 5 training images per class, and the images on the right show results with 52 training images per class.
- **Location:** Figure 7 caption (`text`)
> (b) Predicted Locations, 52 Images/Class (d) Ground Truth Locations, 52 Images/Class

**Math / Logic Trace:**

Figure 7 panel titles give: ground-truth locations 17.31% at max(52) training images/class and 10.05% at 5/class; predicted locations 10.26% at max(52)/class and 6.94% at 5/class. Correct one-decimal rounding gives 17.31% -> 17.3% and 10.26% -> 10.3%, exactly the values quoted in Section 4 for Fig 7(d) and Fig 7(b), so there is no rounding error. However, the quoted text values correspond only to the 52/class panels: the same methods at 5/class are lower by 17.31-10.05=7.26 percentage points (ground truth) and 10.26-6.94=3.32 percentage points (predicted), as printed by the standalone script. Because the text never names the 52/class training size behind its two headline accuracies, a text-only reader overgeneralizes them as unconditional baseline performance. Chance accuracy for 200 classes is 100/200=0.50%, so both settings are well above chance; the flaw is the omitted condition, classified minor because Figure 7 discloses it.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The main text gives 17.3% when the true part positions are known and 10.3% when they must be found, but it does not say in the text that both scores come from the largest practice set, with 52 pictures per species for learning. Figure 7 shows the same methods with only 5 learning pictures per species score 10.05% and 6.94%. The headline numbers match Figure 7, so this is a missing-condition problem in the text rather than wrong rounding.
  - **Anchor (Section 4, Benchmark 1 Localized Species Categorization, `text`):**
    > classification accuracy of 17.3% (see Fig 7(d)).
  - **Anchor (Section 4, Benchmark 3 Species Categorization/Detection, `text`):**
    > classifier (as for benchmark 1), we obtained a classification accuracy of 10.3% (see Fig 7(b)).
  - **Anchor (Figure 7 caption, `text`):**
    > The 2 images on the left show results with 5 training images per class, and the images on the right show results with 52 training images per class.
  - **Anchor (Figure 7 caption, `text`):**
    > (b) Predicted Locations, 52 Images/Class (d) Ground Truth Locations, 52 Images/Class
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** Challenged as overstated and already addressed in the paper as a whole. The two sentences do not cite Figure 7 in general; they pinpoint Fig 7(d) for the 17.3% ground-truth score and Fig 7(b) for the 10.3% predicted-location score. The Figure 7 caption labels panels (b) and (d) as the 52-images-per-class panels and explains that the left panels use 5 training images per class and the right panels use 52. The panel titles inspected in the figure images agree: 17.31% for ground-truth locations at max 52 training images per class and 10.26% for predicted locations at max 52, which round correctly to 17.3% and 10.3%, while the 5-per-class panels are 10.05% and 6.94%. So the 52-per-class condition is disclosed at the exact reference given in each sentence, not silently omitted from the paper. At most the prose could repeat what the pinpointed figure already states; that does not make the headline claim of a silent omission correct.
  - **Anchor (Section 4, Benchmark 1 Localized Species Categorization, `text`):**
    > classification accuracy of 17.3% (see Fig 7(d)).
  - **Anchor (Section 4, Benchmark 3 Species Categorization/Detection, `text`):**
    > classifier (as for benchmark 1), we obtained a classification accuracy of 10.3% (see Fig 7(b)).
  - **Anchor (Figure 7 caption, `text`):**
    > The 2 images on the left show results with 5 training images per class, and the images on the right show results with 52 training images per class.
  - **Anchor (Figure 7 caption, `text`):**
    > (b) Predicted Locations, 52 Images/Class (d) Ground Truth Locations, 52 Images/Class
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `WITHDRAWN`
  - **Rationale:** Withdrawn because the meta-reviewer's pinpoint evidence genuinely invalidates the original ticket's 'silently omitted' framing. The 17.3% sentence points specifically to Fig 7(d), and the Figure 7 caption labels panel (d) as the ground-truth-locations, 52-images-per-class panel. The 10.3% sentence points specifically to Fig 7(b), and the caption labels panel (b) as the predicted-locations, 52-images-per-class panel. The caption also explains that the left panels use 5 training images per class and the right panels use 52. The 52-per-class condition is therefore disclosed at the exact figure reference given in each sentence, not hidden from the paper as a whole. At most the prose could repeat what the pointed-to figure already states, which does not support the ticket title or headline as written. The standalone check below, using the panel accuracies transcribed from Figure 7 (17.31% and 10.26% at 52 per class; 10.05% and 6.94% at 5 per class), confirms the text values round correctly from the 52-per-class panels, so there is no separate rounding flaw to defend.
  - **Anchor (Section 4, Benchmark 1 Localized Species Categorization, `text`):**
    > classification accuracy of 17.3% (see Fig 7(d)).
  - **Anchor (Section 4, Benchmark 3 Species Categorization/Detection, `text`):**
    > classifier (as for benchmark 1), we obtained a classification accuracy of 10.3% (see Fig 7(b)).
  - **Anchor (Figure 7 caption, `text`):**
    > The 2 images on the left show results with 5 training images per class, and the images on the right show results with 52 training images per class.
  - **Anchor (Figure 7 caption, `text`):**
    > (b) Predicted Locations, 52 Images/Class (d) Ground Truth Locations, 52 Images/Class
  - **Verification Command (`analysis`):** `python3 -c 'gt52=17.31; gt5=10.05; pred52=10.26; pred5=6.94; print(f"GT52 {gt52:.1f} vs text 17.3; Pred52 {pred52:.1f} vs text 10.3; GT5 {gt5:.2f}; Pred5 {pred5:.2f}")'` (exit `0` — GT52 17.3 vs text 17.3; Pred52 10.3 vs text 10.3; GT5 10.05; Pred5 6.94)

</details>
