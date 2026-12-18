# Audit Report: Continual Test-Time Domain Adaptation

## Executive Summary

- **Paper ID:** `10_1109_cvpr52688_2022_00706_a9208fe0e9`
- **Status:** `in_review`
- **Authors:** Qin Wang, Olga Fink, Luc Van Gool, Dengxin Dai
- **Year:** 2022
- **Venue:** IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings - IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/cvpr52688.2022.00706`
- **arXiv ID:** `2203.13591`
- **Paper Type:** `methodological`
- **Identification Strategy:** No causal identification strategy (not RCT, DiD, IV, RDD or OLS); experimental benchmark comparison of online continual test-time adaptation methods on sequential corrupted classification tasks at severity level 5 and on Cityscapes-to-ACDC segmentation, with per-corruption and mean error/mIoU outcomes
- **Generated At:** 2026-12-18 02:07:42 UTC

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
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 2 |
| Total Tickets | 4 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 4.2, Table 2] (Tables: Table 2): On standard CIFAR10-to-CIFAR10C continual test-time adaptation (WideResNet-28, severity 5), CoTTA achieves 16.2% mean error, outperforming Source (43.5%), BN Stats Adapt (20.4%), Pseudo-label (19.8%), TENT-online* with domain resets (18.6%) and TENT-continual (20.7%).
  > method can continuously outperform all the above methods by using the weight-and-augmentation-averaged consistency. The error rate is significantly reduced to 16.2%. In
- **`C2`** [Section 4.2 ablation study, Table 2] (Tables: Table 2): Ablation on CIFAR10-to-CIFAR10C: weight-averaged pseudo-labels reduce mean error from 20.7% to 18.3%, augmentation-averaging further reduces it to 17.4%, and stochastic restoration further reduces it to 16.2%, with the bracketed number being the standard deviation over 5 seeds.
  > pseudo-labels from the teacher model, the error rate is re-duced from 20.7% to 18.3%. This indicates that the weightaveraged predictions are indeed more accurate than the direct predictions. By using multiple augmentations to further
- **`C3`** [Section 4.2 gradual setup, Table 3] (Tables: Table 3): On gradually changing CIFAR10-to-CIFAR10C (severity gradually varied, corruption type changed at lowest severity, mean over ten sequences), CoTTA achieves 10.4 +/- 0.2% average error versus Source 24.8%, BN Adapt 13.7% and TENT-continual 30.7%.
  > | CIFAR10C | 24.8 | 13.7 | 30.7 | 10.4 ± 0.2 |
- **`C4`** [Section 4.3, Table 4] (Tables: Table 4): On standard CIFAR100-to-CIFAR100C (ResNeXt-29, severity 5), CoTTA achieves 32.5% mean error, an absolute improvement of 2.9 percentage points over BN Stats Adapt (35.4%), while TENT-continual deteriorates to 60.9% mean error.
  > the later corruption types because of the error accumulation and forgetting. Our method yields an absolute improvement of 2.9% error rate over BN stats adapt, and achieves
- **`C5`** [Section 4.5, Table 5] (Tables: Table 5): On Cityscapes-to-ACDC continual semantic segmentation (Segformer-B5, four adverse conditions repeated 10 times), CoTTA achieves 58.6% mean IoU, an absolute improvement of 1.9 points over the source baseline (56.7%), whereas BN Stats Adapt (52.0%) and TENT-continual (52.3%) deteriorate over time.
  > baseline, and achieves 58.6% mIoU. It is worth mentioning that BN Stats Adapt and TENT do not perform well in

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [MEDIUM] Text says the BN baseline deteriorates over time, but Table 5 shows it stays flat (`tkt_f5ee190968c2`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 4.5 says BN Stats Adapt and TENT-continual do not perform well and that their performance deteriorates significantly over time. Table 5 shows a different pattern for BN Stats Adapt: its Fog/Night/Rain/Snow scores are 62.3/38.0/54.6/53.0 in rounds 1, 4, 7 and 10, a mean of 51.975 in every shown round. TENT-continual does fall, from a round mean of 56.65 to 47.825, but BN Stats Adapt is already below the Source mean in round 1 and does not get worse over the shown rounds. Grouping the two baselines together misstates the BN failure pattern. This does not change the reported CoTTA and Source scores, so it distorts the baseline explanation rather than overturning the headline segmentation result.

**Evidence Anchors:**
- **Location:** Section 4.5, paragraph discussing Table 5 (`text`, file `parsed/paper.md`)
> baseline, and achieves 58.6% mIoU. It is worth mentioning that BN Stats Adapt and TENT do not perform well in
- **Location:** Section 4.5, paragraph discussing Table 5 (continuation) (`text`, file `parsed/paper.md`)
> this task and the performance deteriorates significantly over
- **Location:** Table 5, BN Stats Adapt row, rounds 1, 4, 7 and 10 (Fog/Night/Rain/Snow) (`table`, file `parsed/tables/table_5.json`)
> 62.3 38.0 54.6 53.0
- **Location:** Table 5, TENT-continual row, round 1 (Fog/Night/Rain/Snow) (`table`, file `parsed/tables/table_5.json`)
> 69.0 40.2 60.1 57.3
- **Location:** Table 5, TENT-continual row, round 10 (Fog/Night/Rain/Snow) (`table`, file `parsed/tables/table_5.json`)
> 61.8 29.8 51.9 47.8

**Math / Logic Trace:**

BN Stats Adapt mean in each shown round is (62.3+38.0+54.6+53.0)/4 = 51.975, so round 10 minus round 1 is 0.0 for each condition and for the mean. TENT-continual round means are 56.65, 53.875, 50.8 and 47.825, a round 10 minus round 1 change of -8.825. The deterioration wording therefore matches TENT-continual in Table 5 but not BN Stats Adapt.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 4.5 says BN Stats Adapt and TENT-continual do not perform well and that their performance deteriorates significantly over time. Table 5 shows a different pattern for BN Stats Adapt: its Fog/Night/Rain/Snow scores are 62.3/38.0/54.6/53.0 in rounds 1, 4, 7 and 10, a mean of 51.975 in every shown round. TENT-continual does fall, from a round mean of 56.65 to 47.825, but BN Stats Adapt is already below the Source mean in round 1 and does not get worse over the shown rounds. Grouping the two baselines together misstates the BN failure pattern. This does not change the reported CoTTA and Source scores, so it distorts the baseline explanation rather than overturning the headline segmentation result.
  - **Anchor (Section 4.5, paragraph discussing Table 5, `text`, `parsed/paper.md`):**
    > baseline, and achieves 58.6% mIoU. It is worth mentioning that BN Stats Adapt and TENT do not perform well in
  - **Anchor (Section 4.5, paragraph discussing Table 5 (continuation), `text`, `parsed/paper.md`):**
    > this task and the performance deteriorates significantly over
  - **Anchor (Table 5, BN Stats Adapt row, rounds 1, 4, 7 and 10 (Fog/Night/Rain/Snow), `table`, `parsed/tables/table_5.json`):**
    > 62.3 38.0 54.6 53.0
  - **Anchor (Table 5, TENT-continual row, round 1 (Fog/Night/Rain/Snow), `table`, `parsed/tables/table_5.json`):**
    > 69.0 40.2 60.1 57.3
  - **Anchor (Table 5, TENT-continual row, round 10 (Fog/Night/Rain/Snow), `table`, `parsed/tables/table_5.json`):**
    > 61.8 29.8 51.9 47.8
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed from Table 5: BN Stats Adapt is 62.3/38.0/54.6/53.0 in every shown round (1, 4, 7, 10), a mean of 51.975 each time, so round 10 minus round 1 is 0.0 for every condition and for the mean. TENT-continual does fall, from a round mean of 56.65 to 47.825 (-8.825). Section 4.5 applies the 'deteriorates significantly over time' wording to BN Stats Adapt and TENT jointly, and the following BatchNorm-vs-LayerNorm explanation accounts for a poor level of performance, not a decline for BN Stats Adapt. No footnote, table note, discussion, or conclusion text in the workspace qualifies BN Stats Adapt as deteriorating. The core factual mismatch is therefore verified. Scope note: this corrects the baseline-pattern narrative only; it does not change the reported headline gap (CoTTA 58.6 vs Source 56.7).
  - **Anchor (Section 4.5, paragraph discussing Table 5, `text`, `parsed/paper.md`):**
    > baseline, and achieves 58.6% mIoU. It is worth mentioning that BN Stats Adapt and TENT do not perform well in
  - **Anchor (Section 4.5, paragraph discussing Table 5 (continuation), `text`, `parsed/paper.md`):**
    > this task and the performance deteriorates significantly over
  - **Anchor (Table 5, BN Stats Adapt row, rounds 1, 4, 7 and 10 (Fog/Night/Rain/Snow), `table`, `parsed/tables/table_5.json`):**
    > 62.3 38.0 54.6 53.0
  - **Anchor (Table 5, TENT-continual row, round 1 (Fog/Night/Rain/Snow), `table`, `parsed/tables/table_5.json`):**
    > 69.0 40.2 60.1 57.3
  - **Anchor (Table 5, TENT-continual row, round 10 (Fog/Night/Rain/Snow), `table`, `parsed/tables/table_5.json`):**
    > 61.8 29.8 51.9 47.8

### [MEDIUM] Later segmentation rounds reuse the same images first used for adaptation (`tkt_792a4511b40a`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 4.1 says 400 unlabeled images from each adverse condition are used for adaptation and the same four-condition sequence is repeated 10 times. Section 4.5 then says the improved performance is largely maintained after long-term continual adaptation. Because the same images are reused, 90% of exposures over 10 rounds are repeat exposures after the first pass, so flat scores in rounds 4, 7 and 10 do not by themselves show maintained performance on previously unseen images. This limitation does not create the headline gain: in round 1 CoTTA already leads Source by 1.825 points using the Table 5 cells (58.55 versus 56.725), close to the round 10 gap of 1.85 points. It therefore limits the long-term interpretation, not the reported mean itself.

**Evidence Anchors:**
- **Location:** Section 4.1, Cityscapes-to-ACDC setup (`text`, file `parsed/paper.md`)
> We use 400 unlabeled
- **Location:** Section 4.1, Cityscapes-to-ACDC setup (`text`, file `parsed/paper.md`)
> images from each adverse condition for the adaptation.
- **Location:** Section 4.1, Cityscapes-to-ACDC setup, repeated sequence (`text`, file `parsed/paper.md`)
> group (of the four conditions) 10 times (i.e. in total 40:
- **Location:** Section 4.5, final sentences (`text`, file `parsed/paper.md`)
> performance is also largely maintained after being continually adapted for a relatively long term.

**Math / Logic Trace:**

Unique images = 400 per condition x 4 conditions = 1600. Total exposures = 400 x 4 x 10 rounds = 16000. First exposures = 1600 and repeat exposures = 16000-1600 = 14400, so the repeat share is 14400/16000 = 90%. Round 1 CoTTA mean = (70.9+41.2+62.4+59.7)/4 = 58.55 and Source mean = (69.1+40.3+59.7+57.8)/4 = 56.725, a gap of 1.825 points. Round 10 CoTTA mean = (70.8+41.0+62.8+59.7)/4 = 58.575, a gap of 1.85 points over Source. Similar first-round and later gaps show reuse does not explain the headline gain, but the 90% repeat share means long-term maintenance is measured mainly on images already seen.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 4.1 says 400 unlabeled images from each adverse condition are used for adaptation and the same four-condition sequence is repeated 10 times. Section 4.5 then says the improved performance is largely maintained after long-term continual adaptation. Because the same images are reused, 90% of exposures over 10 rounds are repeat exposures after the first pass, so flat scores in rounds 4, 7 and 10 do not by themselves show maintained performance on previously unseen images. This limitation does not create the headline gain: in round 1 CoTTA already leads Source by 1.825 points using the Table 5 cells (58.55 versus 56.725), close to the round 10 gap of 1.85 points. It therefore limits the long-term interpretation, not the reported mean itself.
  - **Anchor (Section 4.1, Cityscapes-to-ACDC setup, `text`, `parsed/paper.md`):**
    > We use 400 unlabeled
  - **Anchor (Section 4.1, Cityscapes-to-ACDC setup, `text`, `parsed/paper.md`):**
    > images from each adverse condition for the adaptation.
  - **Anchor (Section 4.1, Cityscapes-to-ACDC setup, repeated sequence, `text`, `parsed/paper.md`):**
    > group (of the four conditions) 10 times (i.e. in total 40:
  - **Anchor (Section 4.5, final sentences, `text`, `parsed/paper.md`):**
    > performance is also largely maintained after being continually adapted for a relatively long term.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** The repeat arithmetic is correct (400 images x 4 conditions = 1600 unique images; 16000 exposures over 10 rounds; 90% are repeat exposures; and CoTTA's round-1 gap over Source is 1.825 points vs 1.85 in round 10), but the ticket converts a disclosed protocol into a flaw. Section 4.1 explicitly states the same four-condition sequence is repeated 10 times to mimic revisited similar environments, evaluate forgetting, and evaluate long-term adaptation, and Table 5's caption states the same ten-times design. The Section 4.5 sentence that performance is 'largely maintained' is made for that defined repeated-stream estimand, not as a claim about previously unseen images, and all compared methods face the same stream. At most, exact-image reuse limits extrapolation beyond the authors' stated protocol; it does not undermine the internally defined long-term/forgetting comparison the paper actually reports. The ticket is therefore overstated as a flaw.
  - **Anchor (Section 4.1, Cityscapes-to-ACDC setup, rationale for repetition, `text`, `parsed/paper.md`):**
    > To mimic the scenario in real life where similar environments might be revisited, and to evaluate the forgetting effect of our methods, we repeat the same sequence
  - **Anchor (Section 4.1, Cityscapes-to-ACDC setup, repeated sequence, `text`, `parsed/paper.md`):**
    > group (of the four conditions) 10 times (i.e. in total 40:
  - **Anchor (Section 4.1, Cityscapes-to-ACDC setup, purpose of repetition, `text`, `parsed/paper.md`):**
    > evaluation of the adaptation performance in the long term.
  - **Anchor (Table 5 caption, `table`, `parsed/paper.md`):**
    > the four test conditions continually for ten times to evaluate the long-term adaptation performance.
  - **Anchor (Section 4.5, final sentences, `text`, `parsed/paper.md`):**
    > performance is also largely maintained after being continually adapted for a relatively long term.
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `DEFENDED`
  - **Rationale:** DEFENDED as a narrow, minor limitation. I accept the meta-reviewer's points that revisiting conditions was deliberate and that every contender traversed the same stream; the new check even confirms the repeated-stream contrast is discriminating, with TENT-continual falling from 56.65 (round 1 mean) to 47.825 (round 10) while CoTTA moves only 58.55 to 58.575. What the challenge does not answer is the distinction inside its own quoted rationale: the authors say similar environments might be revisited, yet Table 5 carries a deterministic fingerprint of exact re-scoring — the frozen Source row repeats 69.1/40.3/59.7/57.8 and the BN Stats Adapt row repeats 62.3/38.0/54.6/53.0 at rounds 1, 4, 7 and 10, with zero differing cells among those 32 entries. Fresh frames drawn merely from similar weather would not leave a non-learning model's four condition scores untouched at one-decimal resolution in every displayed round. The authors then describe this exact-repeat trajectory as long-term adaptation performance and conclude the gain is largely maintained over a relatively long term, language nested in a general framing of long-term adaptation on continually changing environments. By round 10 each frame has already steered nine earlier updates, an exact-familiarity channel that novel frames lack. Flatness therefore evidences retention on revisited frames, not durability on unseen frames — precisely the extrapolation boundary the meta-review concedes. Keeping the minor ticket records that boundary; it neither disputes the 58.6 mean nor the ranking on the authors' repeated stream.
  - **Anchor (Section 4.1, Cityscapes-to-ACDC setup, rationale for repetition, `text`, `parsed/paper.md`):**
    > where similar environments might be revisited
  - **Anchor (Section 4.1, Cityscapes-to-ACDC setup, repeated sequence, `text`, `parsed/paper.md`):**
    > we repeat the same sequence
  - **Anchor (Table 5, Source row, rounds 1, 4, 7 and 10 (Fog/Night/Rain/Snow), `table`, `parsed/paper.md`):**
    > 69.1 40.3 59.7 57.8
  - **Anchor (Table 5, BN Stats Adapt row, rounds 1, 4, 7 and 10 (Fog/Night/Rain/Snow), `table`, `parsed/paper.md`):**
    > 62.3 38.0 54.6 53.0
  - **Anchor (Table 5, CoTTA (Proposed) row, rounds 1, 4, 7 and 10 (Fog/Night/Rain/Snow), `table`, `parsed/paper.md`):**
    > 70.9 41.2 62.4 59.7 | 70.9 41.0 62.7 59.7 | 70.9 41.0 62.8 59.7 | 70.8 41.0 62.8 59.7
  - **Anchor (Section 3.1, Problem Definition, `text`, `parsed/paper.md`):**
    > we consider the long-term adaptation on continually changing target environments.
  - **Anchor (Table 5 caption, `table`, `parsed/paper.md`):**
    > the four test conditions continually for ten times to evaluate the long-term adaptation performance.
  - **Anchor (Section 4.5, final sentences, `text`, `parsed/paper.md`):**
    > performance is also largely maintained after being continually adapted for a relatively long term.
  - **Verification Command (`analysis`):** `python3 -c '
source_rounds = [[69.1, 40.3, 59.7, 57.8], [69.1, 40.3, 59.7, 57.8], [69.1, 40.3, 59.7, 57.8], [69.1, 40.3, 59.7, 57.8]]
bn_rounds = [[62.3, 38.0, 54.6, 53.0], [62.3, 38.0, 54.6, 53.0], [62.3, 38.0, 54.6, 53.0], [62.3, 38.0, 54.6, 53.0]]
cotta_rounds = [[70.9, 41.2, 62.4, 59.7], [70.9, 41.0, 62.7, 59.7], [70.9, 41.0, 62.8, 59.7], [70.8, 41.0, 62.8, 59.7]]
tent_rounds = [[69.0, 40.2, 60.1, 57.3], [66.5, 36.3, 58.7, 54.0], [64.2, 32.8, 55.3, 50.9], [61.8, 29.8, 51.9, 47.8]]
mean = lambda r: sum(r) / 4
diff = lambda rounds: sum(1 for row in rounds for i in range(4) if row[i] != rounds[0][i])
print("Source identical across rounds 1/4/7/10:", all(r == source_rounds[0] for r in source_rounds))
print("BN Stats Adapt identical across rounds 1/4/7/10:", all(r == bn_rounds[0] for r in bn_rounds))
print("Differing fixed-model cells (Source+BN, 32 cells):", diff(source_rounds) + diff(bn_rounds))
print("CoTTA mean round 1:", round(mean(cotta_rounds[0]), 3))
print("CoTTA mean round 10:", round(mean(cotta_rounds[-1]), 3))
print("CoTTA round 10 minus round 1:", round(mean(cotta_rounds[-1]) - mean(cotta_rounds[0]), 3))
print("TENT-continual mean round 1:", round(mean(tent_rounds[0]), 3))
print("TENT-continual mean round 10:", round(mean(tent_rounds[-1]), 3))
print("TENT-continual round 10 minus round 1:", round(mean(tent_rounds[-1]) - mean(tent_rounds[0]), 3))
'` (exit `0` — Source identical across rounds 1/4/7/10: True; BN Stats Adapt identical across rounds 1/4/7/10: True; differing fixed-model cells (Source+BN, 32 cells): 0; CoTTA mean round 1: 58.55, round 10: 58.575, change 0.025; TENT-continual mean round 1: 56.65, round 10: 47.825, change -8.825)
- **R4 — `meta_reviewer` (muse-ember-1.1-max):** `DEFENDED` → `CONSENSUS_FLAW`
  - **Rationale:** Upheld only as the narrow, minor limitation defended in round 3. The underlying facts are undisputed and were effectively conceded on both sides: 400 images per condition are used, the same sequence is repeated 10 times, and 90% of the 16000 exposures (1600 unique images) are repeats. Table 5's fixed Source and BN Stats Adapt rows are identical in rounds 1, 4, 7 and 10 (0 differing cells among those 32 entries), confirming exact re-scoring of the same stream rather than merely fresh frames from similar environments. The paper nevertheless frames this exact-repeat trajectory as long-term adaptation performance and concludes that performance is largely maintained after continual adaptation for a relatively long term. A flat CoTTA trajectory on frames already seen nine times by round 10 therefore shows retention on revisited frames, not durability on previously unseen frames - precisely the extrapolation boundary the round-2 challenge conceded. Scope is limited: revisiting was deliberate, every method faced the same stream, and CoTTA's round-1 gap over Source is already 1.825 points (58.55 versus 56.725), so this flaw does not overturn the reported 58.6 mean or the ranking on the repeated stream; it limits only the general long-term interpretation.
  - **Anchor (Section 4.1, Cityscapes-to-ACDC setup, `text`, `parsed/paper.md`):**
    > We use 400 unlabeled
  - **Anchor (Section 4.1, Cityscapes-to-ACDC setup, `text`, `parsed/paper.md`):**
    > images from each adverse condition for the adaptation.
  - **Anchor (Section 4.1, rationale for repeating the sequence, `text`, `parsed/paper.md`):**
    > where similar environments might be revisited
  - **Anchor (Section 4.1, Cityscapes-to-ACDC setup, repeated sequence, `text`, `parsed/paper.md`):**
    > we repeat the same sequence
  - **Anchor (Section 4.1, Cityscapes-to-ACDC setup, repeated sequence, `text`, `parsed/paper.md`):**
    > group (of the four conditions) 10 times (i.e. in total 40:
  - **Anchor (Table 5 caption, `table`, `parsed/paper.md`):**
    > the four test conditions continually for ten times to evaluate the long-term adaptation performance.
  - **Anchor (Section 4.5, final sentences, `text`, `parsed/paper.md`):**
    > performance is also largely maintained after being continually adapted for a relatively long term.
  - **Verification Command (`analysis`):** `python3 -c '
images_per_condition = 400
conditions = 4
rounds = 10
unique_images = images_per_condition * conditions
total_exposures = unique_images * rounds
repeat_share = (total_exposures - unique_images) / total_exposures
source_rounds = [[69.1, 40.3, 59.7, 57.8], [69.1, 40.3, 59.7, 57.8], [69.1, 40.3, 59.7, 57.8], [69.1, 40.3, 59.7, 57.8]]
bn_rounds = [[62.3, 38.0, 54.6, 53.0], [62.3, 38.0, 54.6, 53.0], [62.3, 38.0, 54.6, 53.0], [62.3, 38.0, 54.6, 53.0]]
cotta_rounds = [[70.9, 41.2, 62.4, 59.7], [70.9, 41.0, 62.7, 59.7], [70.9, 41.0, 62.8, 59.7], [70.8, 41.0, 62.8, 59.7]]
mean = lambda r: sum(r) / 4
diff = lambda rows: sum(1 for row in rows for i in range(4) if row[i] != rows[0][i])
print("unique images:", unique_images)
print("total exposures:", total_exposures)
print("repeat share:", round(repeat_share, 3))
print("Differing fixed-model cells (Source+BN, 32 cells):", diff(source_rounds) + diff(bn_rounds))
print("Source mean:", round(mean(source_rounds[0]), 3))
print("CoTTA mean round 1:", round(mean(cotta_rounds[0]), 3))
print("CoTTA mean round 10:", round(mean(cotta_rounds[-1]), 3))
print("CoTTA round 1 minus Source:", round(mean(cotta_rounds[0]) - mean(source_rounds[0]), 3))
print("CoTTA round 10 minus round 1:", round(mean(cotta_rounds[-1]) - mean(cotta_rounds[0]), 3))
'` (exit `0` — unique images: 1600; total exposures: 16000; repeat share: 0.9; Differing fixed-model cells (Source+BN, 32 cells): 0; Source mean: 56.725; CoTTA mean round 1: 58.55; CoTTA mean round 10: 58.575; CoTTA round 1 minus Source: 1.825; CoTTA round 10 minus round 1: 0.025)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (2)

### [HIGH] First ablation step bundles several changes, so its gain cannot be credited to weight-averaged predictions alone (`tkt_312d3fdafd04`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 2 is presented as a step-by-step ablation: TENT-continual at 20.7% error, then CoTTA with weight-averaged pseudo-labels at 18.3%, then further steps to 17.4% and 16.2%. The text treats the first 2.4-point drop as proof that weight-averaged predictions are more accurate than direct predictions. But the two rows being compared differ in more than that one ingredient: TENT-continual updates only batch-normalization scale and shift weights by entropy minimization and predicts with its own updated model, whereas the CoTTA row updates all trainable parameters toward teacher pseudo-labels and makes its final prediction from the weight-averaged teacher. No row in Table 2 holds the training setup fixed and switches only the teacher averaging on or off, so the first drop cannot be assigned to weight averaging alone. The later steps are cleaner because each adds one checkmarked ingredient, and the full model's 16.2% mean still recomputes correctly, so this weakens the evidence for the first ingredient's contribution rather than overturning the headline mean result.

**Evidence Anchors:**
- **Location:** Section 4.2, Ablation study discussion of Table 2 (`text`, file `parsed/paper.md`)
> pseudo-labels from the teacher model, the error rate is re-duced from 20.7% to 18.3%. This indicates that the weightaveraged predictions are indeed more accurate than the direct predictions.
- **Location:** Section 4.1, CIFAR10-to-CIFAR10C setup (`text`, file `parsed/paper.md`)
> only update the BN scale and shift weights, we update all
- **Location:** Section 4.1, CIFAR10-to-CIFAR10C setup (`text`, file `parsed/paper.md`)
> trainable parameters in the experiments. We use a restoration probability of p = 0.01 for all our experiments.
- **Location:** Section 3.2, Weight-Averaged Pseudo-Labels (`text`, file `parsed/paper.md`)
> of TENT [61] (i.e. entropy minimization). While this works
- **Location:** Section 3.2, Weight-Averaged Pseudo-Labels (`text`, file `parsed/paper.md`)
> where α is a smoothing factor. Our final prediction for the

**Math / Logic Trace:**

Let A = TENT-continual row (20.7%): entropy loss, BN scale/shift parameters only, student-model prediction. Let B = first CoTTA row (18.3%): teacher soft pseudo-label cross-entropy (Eq. 1/5), all trainable parameters (Section 4.1), teacher-model final prediction (Section 3.2, after Eq. 2). B - A = -2.4 points bundles at least three simultaneous changes: (1) BN-only vs all-parameter training, (2) entropy/self prediction vs teacher pseudo-label target, (3) student vs teacher final prediction. The isolating comparison would be B versus B-with-direct-predictions (same all-parameter teacher-loss setup, averaging switched off), or A versus A-with-teacher-averaging; neither row appears in Table 2. Hence the sentence attributing the drop to weight-averaged predictions being more accurate is not identified by the presented rows. By contrast B to next row (17.4%) toggles only augmentation-averaging and 17.4% to full (16.2%) toggles only stochastic restoration, so those two steps are interpretable. Full-model arithmetic is sound: the 15 full-CoTTA errors sum to 242.3, mean 242.3/15 = 16.1533, rounding to the printed 16.2.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 2 is presented as a step-by-step ablation: TENT-continual at 20.7% error, then CoTTA with weight-averaged pseudo-labels at 18.3%, then further steps to 17.4% and 16.2%. The text treats the first 2.4-point drop as proof that weight-averaged predictions are more accurate than direct predictions. But the two rows being compared differ in more than that one ingredient: TENT-continual updates only batch-normalization scale and shift weights by entropy minimization and predicts with its own updated model, whereas the CoTTA row updates all trainable parameters toward teacher pseudo-labels and makes its final prediction from the weight-averaged teacher. No row in Table 2 holds the training setup fixed and switches only the teacher averaging on or off, so the first drop cannot be assigned to weight averaging alone. The later steps are cleaner because each adds one checkmarked ingredient, and the full model's 16.2% mean still recomputes correctly, so this weakens the evidence for the first ingredient's contribution rather than overturning the headline mean result.
  - **Anchor (Section 4.2, Ablation study discussion of Table 2, `text`, `parsed/paper.md`):**
    > pseudo-labels from the teacher model, the error rate is re-duced from 20.7% to 18.3%. This indicates that the weightaveraged predictions are indeed more accurate than the direct predictions.
  - **Anchor (Section 4.1, CIFAR10-to-CIFAR10C setup, `text`, `parsed/paper.md`):**
    > only update the BN scale and shift weights, we update all
  - **Anchor (Section 4.1, CIFAR10-to-CIFAR10C setup, `text`, `parsed/paper.md`):**
    > trainable parameters in the experiments. We use a restoration probability of p = 0.01 for all our experiments.
  - **Anchor (Section 3.2, Weight-Averaged Pseudo-Labels, `text`, `parsed/paper.md`):**
    > of TENT [61] (i.e. entropy minimization). While this works
  - **Anchor (Section 3.2, Weight-Averaged Pseudo-Labels, `text`, `parsed/paper.md`):**
    > where α is a smoothing factor. Our final prediction for the

### [LOW] Spread values in Tables 3, 4 and 6 are missing or left undefined, so comparison stability cannot be judged (`tkt_50a760efcd82`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The mean errors themselves check out, but the spread values attached to them are inconsistent across the classification tables. Table 3 reports CoTTA at 10.4 plus or minus 0.2 while its caption and text only say the result is a mean over ten sequences; they never say whether 0.2 describes variation across those sequences or across repeated runs, and the competing methods get no spread at all. Table 4 reports no spread for any method, even though the CIFAR100 setup uses the same settings as the CIFAR10 experiments where a spread over repeated runs was reported for CoTTA. Table 6 reports CoTTA at 63.0 plus or minus 1.8 with a bracketed 0.1, and the text defines only the plus-or-minus part as variation across ten sequences; the bracketed value is never defined in that section, and TENT at 66.5 gets no sequence spread either. This is a localized reporting problem: the printed mean gaps are 3.3 points in Table 3, 2.9 points in Table 4 and 3.5 points in Table 6, but without comparable spreads (or the per-sequence results for both methods) a reader cannot judge how stable those gaps are, most importantly the 3.5-point ImageNet gap next to CoTTA's own 1.8 sequence spread. The ordering of the printed means is not overturned.

**Evidence Anchors:**
- **Location:** Table 3, gradually changing CIFAR10-to-CIFAR10C results (`table`, file `parsed/paper.md`)
> | CIFAR10C | 24.8 | 13.7 | 30.7 | 10.4 ± 0.2 |
- **Location:** Table 3 caption (`table`, file `parsed/paper.md`)
> Results are the mean over ten diverse corruption type sequences.
- **Location:** Table 4, CIFAR100-to-CIFAR100C results, CoTTA row (`table`, file `parsed/paper.md`)
> | CoTTA (Proposed) | 40.1 37.7 39.7 26.9 38.0 27.9 26.4 32.8 31.8 40.3 24.7 26.9 32.5 28.3 33.5 | 32.5 |
- **Location:** Section 4.1, CIFAR100-to-CIFAR100C setup (`text`, file `parsed/paper.md`)
> are used as in the CIFAR10 experiments.
- **Location:** Table 6, ImageNet-to-ImageNet-C results (`table`, file `parsed/paper.md`)
> | ImageNet-C | 82.4 | 72.1 | 71.4 | 66.5 | 63.0 ± 1.8 (0.1) |
- **Location:** Section 4.4, Experiments on ImageNet-to-ImageNet-C (`text`, file `parsed/paper.md`)
> continually outperform TENT and other competing methods. The number after ± is the standard deviation over 10
- **Location:** Section 4.2, Ablation study discussion of Table 2 (`text`, file `parsed/paper.md`)
> number in bracket is the standard deviation over 5 seeds.

**Math / Logic Trace:**

Table 3: gap = 13.7 - 10.4 = 3.3 points for BN Adapt vs CoTTA, with a single CoTTA spread of 0.2 whose source (10 sequences vs 5 seeds, both present in the design) is never stated in Section 4.2 or the Table 3 caption; TENT-continual (30.7) has no spread despite being stateful across sequences. Table 4: gap = 35.4 - 32.5 = 2.9 points with no spread reported for CoTTA or any baseline, although Section 4.1 states the same hyperparameters as the CIFAR10 experiments, for which Table 2 reports a bracketed spread over 5 seeds for the stochastic CoTTA procedure; the denominator needed to judge the 2.9-point gap is absent. Table 6: gap = 66.5 - 63.0 = 3.5 points; CoTTA sequence spread = 1.8 (ratio 3.5/1.8 = 1.94), but TENT's sequence spread is not reported, it is not stated whether the same ten sequences were paired across methods, and the bracketed (0.1) is not defined in Section 4.4 (the bracket definition appears only in Section 4.2 for Table 2). Without the baseline spreads or per-sequence paired differences, the spread of the difference itself cannot be computed from the printed information. Mean arithmetic is unaffected: all Table 2 and Table 4 row means recompute to the printed values after rounding.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The mean errors themselves check out, but the spread values attached to them are inconsistent across the classification tables. Table 3 reports CoTTA at 10.4 plus or minus 0.2 while its caption and text only say the result is a mean over ten sequences; they never say whether 0.2 describes variation across those sequences or across repeated runs, and the competing methods get no spread at all. Table 4 reports no spread for any method, even though the CIFAR100 setup uses the same settings as the CIFAR10 experiments where a spread over repeated runs was reported for CoTTA. Table 6 reports CoTTA at 63.0 plus or minus 1.8 with a bracketed 0.1, and the text defines only the plus-or-minus part as variation across ten sequences; the bracketed value is never defined in that section, and TENT at 66.5 gets no sequence spread either. This is a localized reporting problem: the printed mean gaps are 3.3 points in Table 3, 2.9 points in Table 4 and 3.5 points in Table 6, but without comparable spreads (or the per-sequence results for both methods) a reader cannot judge how stable those gaps are, most importantly the 3.5-point ImageNet gap next to CoTTA's own 1.8 sequence spread. The ordering of the printed means is not overturned.
  - **Anchor (Table 3, gradually changing CIFAR10-to-CIFAR10C results, `table`, `parsed/paper.md`):**
    > | CIFAR10C | 24.8 | 13.7 | 30.7 | 10.4 ± 0.2 |
  - **Anchor (Table 3 caption, `table`, `parsed/paper.md`):**
    > Results are the mean over ten diverse corruption type sequences.
  - **Anchor (Table 4, CIFAR100-to-CIFAR100C results, CoTTA row, `table`, `parsed/paper.md`):**
    > | CoTTA (Proposed) | 40.1 37.7 39.7 26.9 38.0 27.9 26.4 32.8 31.8 40.3 24.7 26.9 32.5 28.3 33.5 | 32.5 |
  - **Anchor (Section 4.1, CIFAR100-to-CIFAR100C setup, `text`, `parsed/paper.md`):**
    > are used as in the CIFAR10 experiments.
  - **Anchor (Table 6, ImageNet-to-ImageNet-C results, `table`, `parsed/paper.md`):**
    > | ImageNet-C | 82.4 | 72.1 | 71.4 | 66.5 | 63.0 ± 1.8 (0.1) |
  - **Anchor (Section 4.4, Experiments on ImageNet-to-ImageNet-C, `text`, `parsed/paper.md`):**
    > continually outperform TENT and other competing methods. The number after ± is the standard deviation over 10
  - **Anchor (Section 4.2, Ablation study discussion of Table 2, `text`, `parsed/paper.md`):**
    > number in bracket is the standard deviation over 5 seeds.


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
