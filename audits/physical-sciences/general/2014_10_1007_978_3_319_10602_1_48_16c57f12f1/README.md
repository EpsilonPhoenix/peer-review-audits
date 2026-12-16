# Audit Report: Microsoft COCO: Common Objects in Context

## Executive Summary

- **Paper ID:** `10_1007_978_3_319_10602_1_48_16c57f12f1`
- **Status:** `completed`
- **Authors:** Tsung-Yi Lin, Michael Maire, Serge Belongie, James H. Hays, Pietro Perona, Deva Ramanan, Piotr Dollár, C. Lawrence Zitnick
- **Year:** 2014
- **Venue:** Lecture notes in computer science
- **Discipline:** Physical Sciences
- **DOI:** `10.1007/978-3-319-10602-1_48`
- **Paper Type:** `methodological`
- **Identification Strategy:** Descriptive dataset statistics and cross-dataset benchmark experiments: DPMv5 trained on PASCAL VOC 2012 (DPMv5-P) versus MS COCO (DPMv5-C, 5000 positive and 10000 negative examples), each tested on both PASCAL VOC and MS COCO; no causal identification strategy
- **Generated At:** 2026-12-16 05:37:13 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 4 total (4 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 2 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 1 |
| Total Tickets | 3 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract and Introduction] (Tables: Fig. 5(a), Fig. 6): MS COCO contains 91 common object categories with 2.5 million labeled instances in 328,000 images, with 82 categories having more than 5,000 labeled instances.
  > With a total of 2.5 million labeled instances in 328k images
- **`C2`** [Introduction and Dataset Statistics, Fig. 5(b,c)] (Tables: Fig. 5(b,c)): MS COCO images contain richer context than ImageNet and PASCAL VOC, averaging 3.5 categories and 7.7 instances per image, with only about 10% of images containing a single category versus over 60% for ImageNet and PASCAL VOC.
  > On average our dataset contains 3.5 categories and 7.7 instances per image.
- **`C3`** [Image Annotation, Annotation Performance Analysis, Fig. 4] (Tables: Fig. 4(a), Fig. 4(b)): Crowd annotations achieve expert-level recall for category labeling: 5 Amazon Mechanical Turk workers achieve the same recall as most expert workers, with expert recall between 65% and 80% under a liberal definition of category presence.
  > between 65% and 80% recall
- **`C4`** [Algorithmic Analysis, Bounding-box Detection, Table 1] (Tables: Table 1): MS COCO is substantially more difficult than PASCAL VOC for bounding-box detection: average DPM performance on MS COCO drops by nearly a factor of 2 relative to PASCAL VOC, for both PASCAL-trained and COCO-trained models.
  > factor of 2, suggesting that MS COCO does include more difficult (non-iconic)
- **`C5`** [Algorithmic Analysis, Bounding-box Detection, Table 1] (Tables: Table 1): Models trained on MS COCO generalize better across datasets than models trained on PASCAL VOC, with a smaller cross-dataset performance drop (7.7 AP versus 12.7 AP), and COCO-trained DPM still outperforms PASCAL-trained DPM in 6 of 20 categories when tested on PASCAL VOC.
  > The performance difference of the DPMv5-P models across the two datasets is 12.7 AP while the DPMv5-C models only have

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [LOW] Table 1 drop for COCO-trained model is 1.40-fold, not similar to nearly 2-fold (`tkt_aaa79366f935`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 1 shows the PASCAL-trained detector averages 29.6 on PASCAL VOC 2012 and 16.9 on MS COCO, a ratio of 1.75. The COCO-trained detector averages 26.8 and 19.1, a ratio of only 1.40 and an absolute drop of 7.7 points versus 12.7 points for the first detector. Describing that second drop as similar to a nearly twofold drop overstates how much worse the COCO-trained detector does on MS COCO relative to PASCAL VOC. The direction of the finding, that MS COCO scores are lower, is unchanged.

**Evidence Anchors:**
- **Location:** Bounding-box Detection, discussion of Table 1 (`text`)
> factor of 2, suggesting that MS COCO does include more difficult (non-iconic)
- **Location:** Bounding-box Detection, discussion of Table 1 (`text`)
> similar drop in performance for the model trained on MS COCO (DPMv5-C).
- **Location:** Bounding-box Detection, cross-dataset comparison after Table 1 (`text`)
> The performance difference of the DPMv5-P models across the two datasets is 12.7 AP while the DPMv5-C models only have
- **Location:** Bounding-box Detection, cross-dataset comparison after Table 1 (`text`)
> 7.7 AP difference. Moreover, overall performance is much lower on MS COCO.

**Math / Logic Trace:**

Using the Table 1 averages reported in the paper (PASCAL-trained: 29.6 on PASCAL VOC 2012, 16.9 on MS COCO; COCO-trained: 26.8 on PASCAL VOC 2012, 19.1 on MS COCO): PASCAL-trained ratio = 29.6/16.9 = 1.751, absolute drop = 12.7, percent drop = 42.9%. COCO-trained ratio = 26.8/19.1 = 1.403, absolute drop = 7.7, percent drop = 28.7%. The COCO-trained ratio is 29.8% below 2.0 and its absolute drop is 39.4% smaller than the PASCAL-trained drop. So MS COCO scores are lower for both models, but the COCO-trained drop is not similar in magnitude to a nearly twofold drop.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 1 shows the PASCAL-trained detector averages 29.6 on PASCAL VOC 2012 and 16.9 on MS COCO, a ratio of 1.75. The COCO-trained detector averages 26.8 and 19.1, a ratio of only 1.40 and an absolute drop of 7.7 points versus 12.7 points for the first detector. Describing that second drop as similar to a nearly twofold drop overstates how much worse the COCO-trained detector does on MS COCO relative to PASCAL VOC. The direction of the finding, that MS COCO scores are lower, is unchanged.
  - **Anchor (Bounding-box Detection, discussion of Table 1, `text`):**
    > factor of 2, suggesting that MS COCO does include more difficult (non-iconic)
  - **Anchor (Bounding-box Detection, discussion of Table 1, `text`):**
    > similar drop in performance for the model trained on MS COCO (DPMv5-C).
  - **Anchor (Bounding-box Detection, cross-dataset comparison after Table 1, `text`):**
    > The performance difference of the DPMv5-P models across the two datasets is 12.7 AP while the DPMv5-C models only have
  - **Anchor (Bounding-box Detection, cross-dataset comparison after Table 1, `text`):**
    > 7.7 AP difference. Moreover, overall performance is much lower on MS COCO.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed from the Table 1 averages quoted in the paper: PASCAL-trained ratio 29.6/16.9 = 1.751 with a 12.7 AP drop, and COCO-trained ratio 26.8/19.1 = 1.403 with a 7.7 AP drop (28.7% versus 42.9%). The sentence claiming a drop by nearly a factor of 2 is immediately followed by a claim of a similar drop for the COCO-trained model, but the COCO-trained ratio is far from 2 and its absolute drop is 5.0 AP smaller. No passage redefines 'similar' as merely same-direction; the later paragraph itself quantifies the different 12.7 versus 7.7 AP differences. The direction (lower on MS COCO) stands, but the stated similar magnitude is overstated, so this minor flaw is confirmed.
  - **Anchor (Bounding-box Detection, discussion of Table 1, `text`):**
    > factor of 2, suggesting that MS COCO does include more difficult (non-iconic)
  - **Anchor (Bounding-box Detection, discussion of Table 1, `text`):**
    > similar drop in performance for the model trained on MS COCO (DPMv5-C).
  - **Anchor (Bounding-box Detection, cross-dataset comparison after Table 1, `text`):**
    > The performance difference of the DPMv5-P models across the two datasets is 12.7 AP while the DPMv5-C models only have
  - **Anchor (Bounding-box Detection, cross-dataset comparison after Table 1, `text`):**
    > 7.7 AP difference. Moreover, overall performance is much lower on MS COCO.
  - **Verification Command (`analysis`):** `python3 -c "print(29.6/16.9); print(26.8/19.1); print(29.6-16.9); print(26.8-19.1)"` (exit `0` — Prints 1.7514792899408287, 1.4031413612565444, 12.700000000000003, 7.699999999999999)

### [LOW] Figure 4 caption and text disagree on worker aggregation and count (`tkt_18b0f6a8f9af`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The caption to Figure 4 describes the crowd-worker result as the majority vote of workers and says the combined result of 3 workers matches most experts. The annotation analysis in the text instead describes taking the union of 1 to 10 workers and says 5 workers matched most experts. Majority vote and union are different ways to combine workers and lead to different precision and recall trade-offs, so readers cannot tell which method and worker count Figure 4(a) actually shows. Because the paper used 5 workers, the text version supports that choice directly, while the caption implies 3 workers under a different rule would already suffice.

**Evidence Anchors:**
- **Location:** Figure 4 caption, panel (a) (`text`)
> and the majority vote of AMT workers
- **Location:** Figure 4 caption, panel (a) (`text`)
> Note that the aggregate of 3 workers has better or similar recall to most experts.
- **Location:** Image Annotation, Annotation Performance Analysis (`text`)
> results obtained by taking the union of one to ten AMT workers.
- **Location:** Image Annotation, Annotation Performance Analysis (`text`)
> Fig. 4(a) shows that 5 AMT
- **Location:** Image Annotation, Annotation Performance Analysis (`text`)
> workers, the same number as was used to collect our labels, achieves the same
- **Location:** Image Annotation, Annotation Performance Analysis (`text`)
> recall as most of the expert workers.

**Math / Logic Trace:**

Figure 4 caption: aggregation rule = majority vote, worker count reaching expert-level recall = 3. Annotation Performance Analysis text: aggregation rule = union of 1 to 10 workers, worker count reaching expert-level recall = 5. Both the rule (majority vote versus union) and the count (3 versus 5) differ for the same Figure 4(a) result, so the two descriptions cannot both be correct as stated.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The caption to Figure 4 describes the crowd-worker result as the majority vote of workers and says the combined result of 3 workers matches most experts. The annotation analysis in the text instead describes taking the union of 1 to 10 workers and says 5 workers matched most experts. Majority vote and union are different ways to combine workers and lead to different precision and recall trade-offs, so readers cannot tell which method and worker count Figure 4(a) actually shows. Because the paper used 5 workers, the text version supports that choice directly, while the caption implies 3 workers under a different rule would already suffice.
  - **Anchor (Figure 4 caption, panel (a), `text`):**
    > and the majority vote of AMT workers
  - **Anchor (Figure 4 caption, panel (a), `text`):**
    > Note that the aggregate of 3 workers has better or similar recall to most experts.
  - **Anchor (Image Annotation, Annotation Performance Analysis, `text`):**
    > results obtained by taking the union of one to ten AMT workers.
  - **Anchor (Image Annotation, Annotation Performance Analysis, `text`):**
    > Fig. 4(a) shows that 5 AMT
  - **Anchor (Image Annotation, Annotation Performance Analysis, `text`):**
    > workers, the same number as was used to collect our labels, achieves the same
  - **Anchor (Image Annotation, Annotation Performance Analysis, `text`):**
    > recall as most of the expert workers.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** The Figure 4 caption and the Annotation Performance Analysis text describe the same Figure 4(a) crowd-worker result incompatibly: caption says majority vote and an aggregate of 3 workers reaching expert-like recall, while the text says the union of one to ten AMT workers and that 5 AMT workers reach the same recall as most experts. Majority vote and union are different aggregation rules with different precision/recall trade-offs, and 3 versus 5 is a different worker count. Nothing in the Discussion, footnotes, or dataset-statistics text reconciles the two descriptions; the Figure 4(b) discussion instead says its ground truth, unlike Figure 4(a), used majority vote, which deepens rather than resolves the caption conflict. This minor inconsistency is therefore confirmed.
  - **Anchor (Figure 4 caption, panel (a), `text`):**
    > and the majority vote of AMT workers
  - **Anchor (Figure 4 caption, panel (a), `text`):**
    > Note that the aggregate of 3 workers has better or similar recall to most experts.
  - **Anchor (Image Annotation, Annotation Performance Analysis, `text`):**
    > results obtained by taking the union of one to ten AMT workers.
  - **Anchor (Image Annotation, Annotation Performance Analysis, `text`):**
    > Fig. 4(a) shows that 5 AMT
  - **Anchor (Image Annotation, Annotation Performance Analysis, `text`):**
    > workers, the same number as was used to collect our labels, achieves the same
  - **Anchor (Image Annotation, Annotation Performance Analysis, `text`):**
    > recall as most of the expert workers.
  - **Anchor (Image Annotation, Annotation Performance Analysis, Figure 4(b) discussion, `text`):**
    > Unlike in Fig. 4(a), the ground truth labels were now estimated using a
  - **Verification Command (`analysis`):** `python3 -c "print(3==5); print(1==0)"` (exit `0` — Prints False, False: caption worker count 3 does not equal text count 5, and majority-vote rule code 1 does not equal union rule code 0)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 1)

Preserved for precision auditing, false-positive analysis, and prompt tuning.

<details>
<summary>Expand 1 withdrawn ticket(s)</summary>

### [LOW] Worker-hour total is inconsistent with stated segmentation workload (`tkt_6cb2d4e24d3b`)

- **Verdict:** `WITHDRAWN`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper states category labeling took 17,751 worker hours, instance spotting took 8,417 worker hours, and segmenting 2,500,000 instances requires over 22 hours per 1,000 segmentations. Those figures imply over 55,000 hours for segmentation alone and over 81,168 hours in total, not the around 60,000 worker hours stated in the Discussion. If 60,000 is the total spent so far, at most about 1,537,818 segmentations fit after the first two stages, which conflicts with presenting 2.5 million instances as the segmented dataset; the paper also notes in Dataset Statistics that segmentation was still ongoing. Either the total hours, the segmentation rate or count, or the completed count is misreported. This affects reported cost and completion, not the Table 1 detection scores.

**Evidence Anchors:**
- **Location:** Image Annotation, Category Labeling (`text`)
> This stage took 17,751 worker hours to complete.
- **Location:** Image Annotation, Instance Spotting (`text`)
> completed by 5 workers for a total of 8,417 worker hours.
- **Location:** Image Annotation, Instance Segmentation (`text`)
> Segmenting 2,500,000 object instances is an extremely time consuming task
- **Location:** Image Annotation, Instance Segmentation (`text`)
> requiring over 22 worker hours per 1,000 segmentations.
- **Location:** Discussion (`text`)
> Utilizing around 60,000 worker hours,
- **Location:** Dataset Statistics (`text`)
> The completion of our final segmentation stage is still ongoing.

**Math / Logic Trace:**

Minimum segmentation hours = (2,500,000 / 1,000) x 22 = 55,000 hours (the paper says over 22 per 1,000, so this is a lower bound). Adding the two completed stages: 55,000 + 17,751 + 8,417 = 81,168 hours, which is 21,168 hours above the stated around-60,000 total. Conversely, fitting inside 60,000 hours after the first two stages allows (60,000 - 17,751 - 8,417) / 22 x 1,000 = 1,537,818 segmentations at most, well below 2,500,000. The stated rate, the 2,500,000 count, the stage hours, and the around-60,000 total cannot all describe completed segmentation work simultaneously.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper states category labeling took 17,751 worker hours, instance spotting took 8,417 worker hours, and segmenting 2,500,000 instances requires over 22 hours per 1,000 segmentations. Those figures imply over 55,000 hours for segmentation alone and over 81,168 hours in total, not the around 60,000 worker hours stated in the Discussion. If 60,000 is the total spent so far, at most about 1,537,818 segmentations fit after the first two stages, which conflicts with presenting 2.5 million instances as the segmented dataset; the paper also notes in Dataset Statistics that segmentation was still ongoing. Either the total hours, the segmentation rate or count, or the completed count is misreported. This affects reported cost and completion, not the Table 1 detection scores.
  - **Anchor (Image Annotation, Category Labeling, `text`):**
    > This stage took 17,751 worker hours to complete.
  - **Anchor (Image Annotation, Instance Spotting, `text`):**
    > completed by 5 workers for a total of 8,417 worker hours.
  - **Anchor (Image Annotation, Instance Segmentation, `text`):**
    > Segmenting 2,500,000 object instances is an extremely time consuming task
  - **Anchor (Image Annotation, Instance Segmentation, `text`):**
    > requiring over 22 worker hours per 1,000 segmentations.
  - **Anchor (Discussion, `text`):**
    > Utilizing around 60,000 worker hours,
  - **Anchor (Dataset Statistics, `text`):**
    > The completion of our final segmentation stage is still ongoing.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** The arithmetic is correct only as a projection for completing all 2.5 million segmentations: 2,500,000/1,000 x 22 = 55,000 hours, plus 17,751 and 8,417 = 81,168 hours. But the paper does not state that 55,000 segmentation hours had been spent or that all 2.5 million segmentations were complete; it describes segmenting 2,500,000 instances as a time-consuming task at that rate, reports instances collected so far, and explicitly states that completion of the final segmentation stage is still ongoing. The around-60,000 figure in the Discussion can therefore be hours utilized to date: after the first two completed stages it leaves 33,832 hours for segmentation to date, i.e. at most about 1,537,818 segmentations at 22 per 1,000, with the remainder still ongoing. That reconciliation contains no logical contradiction, so the ticket's claim of inconsistency is overstated and already addressed by the ongoing-stage disclosure; it is not a verified flaw as stated.
  - **Anchor (Image Annotation, Category Labeling, `text`):**
    > This stage took 17,751 worker hours to complete.
  - **Anchor (Image Annotation, Instance Spotting, `text`):**
    > completed by 5 workers for a total of 8,417 worker hours.
  - **Anchor (Image Annotation, Instance Segmentation, `text`):**
    > Segmenting 2,500,000 object instances is an extremely time consuming task
  - **Anchor (Image Annotation, Instance Segmentation, `text`):**
    > requiring over 22 worker hours per 1,000 segmentations.
  - **Anchor (Discussion, `text`):**
    > Utilizing around 60,000 worker hours,
  - **Anchor (Dataset Statistics, `text`):**
    > instances per category for all 91 categories collected so far are shown in Fig. 5(a).
  - **Anchor (Dataset Statistics, `text`):**
    > The completion of our final segmentation stage is still ongoing.
  - **Verification Command (`analysis`):** `python3 -c "print((60000-17751-8417)/22*1000); print(17751+8417+2500000/1000*22); print(60000-17751-8417)"` (exit `0` — Prints 1537818.1818181816, 81168.0, 33832: projected completed total is 81,168 hours, while 60,000 to date leaves 33,832 segmentation hours (about 1.54 million segmentations), consistent with the explicitly ongoing final stage)
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `WITHDRAWN`
  - **Rationale:** Withdrawn because the Meta-Reviewer's cited EvidenceAnchors genuinely invalidate the inconsistency claim as stated. The paper never states that 55,000 segmentation hours had been spent or that all 2,500,000 segmentations were complete: it describes segmenting 2,500,000 instances prospectively as a time-consuming task requiring over 22 worker hours per 1,000 segmentations, reports instances 'collected so far', and explicitly states 'The completion of our final segmentation stage is still ongoing.' The 81,168-hour figure is therefore only the projected cost to finish every segmentation (17,751 + 8,417 + 2,500,000/1000*22), not a total the paper claims to have spent. Under the Meta-Reviewer's VerificationCommand, the around-60,000 hours utilized to date leave 60,000-17,751-8,417 = 33,832 hours for segmentation so far, i.e. at most about 1,537,818 segmentations at 22 per 1,000 with the remainder still ongoing. That to-date reconciliation contains no logical contradiction, so the ticket's claim of an inconsistent total is withdrawn.
  - **Anchor (Image Annotation, Category Labeling, `text`):**
    > This stage took 17,751 worker hours to complete.
  - **Anchor (Image Annotation, Instance Spotting, `text`):**
    > completed by 5 workers for a total of 8,417 worker hours.
  - **Anchor (Image Annotation, Instance Segmentation, `text`):**
    > Segmenting 2,500,000 object instances is an extremely time consuming task
  - **Anchor (Image Annotation, Instance Segmentation, `text`):**
    > requiring over 22 worker hours per 1,000 segmentations.
  - **Anchor (Discussion, `text`):**
    > Utilizing around 60,000 worker hours,
  - **Anchor (Dataset Statistics, `text`):**
    > instances per category for all 91 categories collected so far are shown in Fig. 5(a).
  - **Anchor (Dataset Statistics, `text`):**
    > The completion of our final segmentation stage is still ongoing.
  - **Verification Command (`analysis`):** `python3 -c "print((60000-17751-8417)/22*1000); print(17751+8417+2500000/1000*22); print(60000-17751-8417)"` (exit `0` — Prints 1537818.1818181816, 81168.0, 33832: projected completed total is 81,168 hours, while 60,000 to date leaves 33,832 segmentation hours (about 1.54 million segmentations), consistent with the explicitly ongoing final stage)

</details>
