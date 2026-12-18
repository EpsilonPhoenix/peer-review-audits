# Audit Report: Selective Search for Object Recognition

## Executive Summary

- **Paper ID:** `10_1007_s11263_013_0620_5_88d4a13438`
- **Status:** `in_review`
- **Authors:** Jasper Uijlings, Koen E. A. van de Sande, Theo Gevers, Arnold W. M. Smeulders
- **Year:** 2013
- **Venue:** International Journal of Computer Vision
- **Discipline:** Physical Sciences
- **DOI:** `10.1007/s11263-013-0620-5`
- **Paper Type:** `methodological`
- **Identification Strategy:** Not applicable — no causal identification strategy. Algorithmic/methodological paper evaluated by benchmarking on Pascal VOC 2007 (TRAIN+VAL for diversification/greedy search, TEST for box/region quality and upper-bound recognition), Pascal VOC 2010 and 2012 detection, and ILSVRC2011, using recall, Mean Average Best Overlap (MABO), Average Precision / Mean Average Precision (AP/MAP), runtime, and number of proposed locations/regions.
- **Generated At:** 2026-12-17 23:25:36 UTC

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
| In Progress | 4 |
| Total Tickets | 8 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Section 5.2.1 Quality of Locations, Box-based Locations, Table 5 (Pascal VOC 2007 TEST)] (Tables: Table 5, table_5.json): The Quality selective-search configuration yields 99% recall (0.991) and 0.879 +/- 0.039 MABO at 10,097 class-independent box locations on Pascal VOC 2007 TEST, the headline box-quality result also stated in the abstract.
  > yielding 99% recall and a Mean Average Best Overlap of 0.879 at
- **`C2`** [Section 5.1.1 Flat versus Hierarchy, Table 2] (Tables: Table 2, table_3.json): Hierarchical grouping beats multiple flat partitionings at a similar number of locations: hierarchical k=50 gives MABO 0.676 at 395 windows vs flat 0.659 at 387, and hierarchical k=50,100 gives 0.719 at 625 vs flat 0.673 at 597 (RGB, Pascal VOC 2007 TRAIN+VAL diversification experiments).
  > our MABO score is consistently higher.
- **`C3`** [Section 5.1.2 Individual Diversification Strategies, Table 3; Section 5.1.3 Combinations of Diversification Strategies, Table 4] (Tables: Table 3, Table 4, table_2.json, table_4.json): Combining complementary diversification strategies (colour spaces, similarity measures, initial-region thresholds) selected by greedy search steadily raises box MABO (TRAIN+VAL): Single strategy 0.693 at 362 windows/1 strategy/0.71s, Fast 0.799 at 2,147 windows/8 strategies/3.79s, Quality 0.878 at 10,108 windows/80 strategies/17.15s. Within individual strategies, using all four similarities (C+T+S+F) performs best at MABO 0.676.
  > The Mean Average Best Over-lap (MABO) score keeps steadily rising as the number of windows
- **`C4`** [Section 5.2.2 Region-based Locations, Table 6 (segmentation part of Pascal VOC 2007 TEST)] (Tables: Table 6, table_6.json): For region-based locations on the Pascal VOC 2007 segmentation TEST set, Quality selective search reaches recall 0.904 and MABO 0.730 +/- 0.093 at 22,491 regions in 17s, far above Fast (0.829, 0.666 +/- 0.089, 3,574 regions, 3.8s); combining [4,9] with Quality further raises MABO to 0.758 +/- 0.096 at 25,355 regions.
  > has by far the highest score of 0.730 MABO.
- **`C5`** [Section 5.3/An upper bound of location quality, Figure 9 and accompanying text; Section Object Recognition, Table 7 (VOC 2010); Section Pascal VOC 2012, Table 9] (Tables: Table 7, Table 9, table_8.json): Downstream Bag-of-Words recognition is close to the location-quality upper bound at ~10,000 hypotheses: using all 10,097 Quality boxes gives 0.360 MAP (VOC 2007 TEST upper-bound experiment), while ground-truth-augmented hypotheses drop to 0.377 MAP at 10,079 boxes — only 0.017 MAP above the unaugmented set. Separately the paper reports the best VOC 2010 AP for 9 mostly non-rigid classes (up to 0.056 AP better) and VOC 2012 MAP 0.350, similar to VOC 2010 MAP 0.351.
  > only 0.017 MAP more than when not including the

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_c6037b9eded6` | `sample_drift` | `HIGH` | sec:diversification_strategies | max_N=240 | min_analysis_N=75 (-165, -68.8%) | Unexplained sample size drop from 240 (sec:diversification_strategies) to 75 (sec:diversification_strategies): drop of 165 observations (68.8%) with no nearby exclusion/attrition explanation. (`n = 240 (sec:diversification_strategies) -> n = 75 (sec:diversification_strategies)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 4)

### [HIGH] Near-optimality claim switches the upper-bound comparator (`tkt_3ed85690a326`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the Pascal VOC 2007 upper-bound experiment, the paper calls ground-truth boxes alone (0.592 mean average precision, MAP) an upper bound for its recognition system. It then bases the 'close to optimal' conclusion mainly on a different comparison: adding ground-truth boxes to the full selective-search set reaches 0.377 MAP, only 0.017 above selective search alone (0.360 MAP). That fixed-count comparison does not show the selective-search boxes are close to the best result the same recogniser achieves with perfect boxes: the gap to ground-truth alone is 0.232 MAP, and selective search reaches only 60.8% of that score. The near-optimality wording therefore needs the qualifier that it is close only to a ground-truth-augmented set that still contains roughly 10,000 candidate boxes.

**Evidence Anchors:**
- **Location:** Section 'An upper bound of location quality', selective-search-only result (`text`, file `parsed/paper.md`)
> a MABO of 0.855, and then ends at 0.360 MAP using all 10,097
- **Location:** Section 'An upper bound of location quality', ground-truth-only result (`text`, file `parsed/paper.md`)
> are used a MAP of 0.592 is achieved, which is an upper bound
- **Location:** Section 'An upper bound of location quality', ground-truth-augmented result (`text`, file `parsed/paper.md`)
> to 0.377 MAP, only 0.017 MAP more than when not including the
- **Location:** Figure 9 caption (`text`, file `parsed/paper.md`)
> combined with the ground truth, which is the upper limit of location quality (MABO = 1). At 10,000 locations, our object hypothesis set is close to optimal in terms of object recognition accuracy.

**Math / Logic Trace:**

Fixed-count gap quoted in the paper: 0.377 - 0.360 = 0.017 MAP. Gap to the paper's own ground-truth-only upper bound: 0.592 - 0.360 = 0.232 MAP. Gap from ground-truth-only to the ground-truth-augmented set: 0.592 - 0.377 = 0.215 MAP. Selective search as a share of ground-truth-only performance: 0.360 / 0.592 = 60.8%. Holding the hypothesis count at roughly 10,000 while adding perfect boxes measures the marginal value of perfect boxes inside a large candidate set, not distance to the best accuracy this recogniser achieves. The paper itself explains that the ground-truth-augmented score falls as more boxes are added because greater variability makes recognition harder, which confirms that the chosen comparator is burdened by hypothesis count.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the Pascal VOC 2007 upper-bound experiment, the paper calls ground-truth boxes alone (0.592 mean average precision, MAP) an upper bound for its recognition system. It then bases the 'close to optimal' conclusion mainly on a different comparison: adding ground-truth boxes to the full selective-search set reaches 0.377 MAP, only 0.017 above selective search alone (0.360 MAP). That fixed-count comparison does not show the selective-search boxes are close to the best result the same recogniser achieves with perfect boxes: the gap to ground-truth alone is 0.232 MAP, and selective search reaches only 60.8% of that score. The near-optimality wording therefore needs the qualifier that it is close only to a ground-truth-augmented set that still contains roughly 10,000 candidate boxes.
  - **Anchor (Section 'An upper bound of location quality', selective-search-only result, `text`, `parsed/paper.md`):**
    > a MABO of 0.855, and then ends at 0.360 MAP using all 10,097
  - **Anchor (Section 'An upper bound of location quality', ground-truth-only result, `text`, `parsed/paper.md`):**
    > are used a MAP of 0.592 is achieved, which is an upper bound
  - **Anchor (Section 'An upper bound of location quality', ground-truth-augmented result, `text`, `parsed/paper.md`):**
    > to 0.377 MAP, only 0.017 MAP more than when not including the
  - **Anchor (Figure 9 caption, `text`, `parsed/paper.md`):**
    > combined with the ground truth, which is the upper limit of location quality (MABO = 1). At 10,000 locations, our object hypothesis set is close to optimal in terms of object recognition accuracy.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified from the full upper-bound section, including the authors' own explanation. The paper calls ground-truth boxes alone, at 0.592 MAP, 'an upper bound of our object recognition system', yet bases 'close to optimal' on the ground-truth-augmented set at 0.377 MAP, only 0.017 above selective search alone at 0.360 MAP. The gap to the stated ground-truth-only upper bound is 0.592 - 0.360 = 0.232 MAP, and selective search reaches only 0.360 / 0.592 = 60.8% of it. The authors' explanation that the augmented score falls as more boxes are added because 'more boxes means a higher variability, which makes the object recognition problem harder' confirms that the augmented comparator is burdened by hypothesis count; it does not justify describing proximity to that degraded comparator as close to optimal, a wording repeated unqualified in the conclusion. No footnote, appendix, discussion passage, or different definition reconciles 'close to optimal' with the 0.232 MAP gap to the paper's own upper bound. The claim therefore needs the qualifier that it is close only to a ground-truth-augmented set still containing roughly 10,000 boxes.
  - **Anchor (Section 'An upper bound of location quality', selective-search-only result, `text`, `parsed/paper.md`):**
    > a MABO of 0.855, and then ends at 0.360 MAP using all 10,097
  - **Anchor (Section 'An upper bound of location quality', ground-truth-only result, `text`, `parsed/paper.md`):**
    > are used a MAP of 0.592 is achieved, which is an upper bound
  - **Anchor (Section 'An upper bound of location quality', ground-truth-augmented result, `text`, `parsed/paper.md`):**
    > to 0.377 MAP, only 0.017 MAP more than when not including the
  - **Anchor (Figure 9 caption, `text`, `parsed/paper.md`):**
    > combined with the ground truth, which is the upper limit of location quality (MABO = 1). At 10,000 locations, our object hypothesis set is close to optimal in terms of object recognition accuracy.

### [HIGH] Greedy search optimises the quality score alone, so its rising score mainly tracks having far more boxes (`tkt_578107178c9d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Section 5.1.3 the authors run a greedy search using the quality score (MABO) alone and state that this score represents the trade-off between quality and number of boxes. Table 4's three configurations are nested enlargements: Single (362 boxes, score 0.693) is contained in Fast (2,147 boxes, 0.799), which is contained in Quality (10,108 boxes, 0.878), because each step only adds colour spaces, similarity combinations and starting thresholds. Since the score for each object is its best overlap with any box in the set, enlarging the set cannot lower it, so a steadily rising score is expected even if the added strategies bring no advantage per box. The paper presents that rise as confirming its diversification idea, but provides no comparison at a fixed number of boxes or fixed runtime for the colour/similarity/threshold diversification (the equal-count comparison in Table 2 covers only flat versus hierarchical grouping). Table 3 itself shows why score-only ranking is misleading: HSV scores 0.693 with 463 boxes and Lab scores 0.690 with 328 boxes, so a score-only rule prefers HSV for a 0.003 gain at 41% more boxes, while rgI also scores 0.693 with only 362 boxes. The quoted justification - the first 328 HSV boxes score 0.690 versus 0.647 for the first 100 - actually shows the score rises with box count within one strategy, which is the confound, not a justification for ignoring count.

**Evidence Anchors:**
- **Location:** Section 5.1.3 Combinations of Diversification Strategies (`text`, file `parsed/paper.md`)
> MABO score only as optimization criterion. We have earlier observed that this score is representative for the trade-off between the
- **Location:** Section 5.1.2 Individual Diversification Strategies (`text`, file `parsed/paper.md`)
> that when comparing single strategies we can use only the MABO
- **Location:** Section 5.1.2 Individual Diversification Strategies (`text`, file `parsed/paper.md`)
> using the first 328 boxes of HSV colour space yields 0.690 MABO,
- **Location:** Section 5.1.3 Combinations of Diversification Strategies, discussion of Table 4 (`text`, file `parsed/paper.md`)
> We take all combinations of the individual diversification strategies selected, resulting in 1, 8, and 80 variants of our
- **Location:** Section 5.1.3 Combinations of Diversification Strategies, discussion of Table 4 (`text`, file `parsed/paper.md`)
> hierarchical grouping algorithm. The Mean Average Best Over-lap (MABO) score keeps steadily rising as the number of windows

**Math / Logic Trace:**

Let A be a subset of B be a subset of C be the box sets for Single, Fast and Quality. Table 4's component lists are supersets at each step (colours {HSV} subset of {HSV, Lab} subset of {HSV, Lab, rgI, H, I}; similarities {C+T+S+F} subset of {C+T+S+F, T+S+F} subset of {C+T+S+F, T+S+F, F, S}; thresholds {100} subset of {50, 100} subset of {50, 100, 150, 300}; cross-products 1, 8 and 80 match the reported strategy counts). For each ground-truth object, the best overlap over C is at least that over B, which is at least that over A, because a maximum over a larger set cannot be smaller; averaging over classes preserves the inequality, so nested enlargement alone guarantees a non-decreasing MABO regardless of complementarity. The counts grow 362 to 2,147 (5.931x, MABO +0.106) to 10,108 (4.708x further, MABO +0.079). Score-only ranking in Table 3: HSV minus Lab is +0.003 MABO for +135 boxes (+41.2%), and HSV minus rgI is +0.000 for +101 boxes. Within the same HSV hierarchy quoted in the text, going from 100 to 328 boxes raises MABO by +0.043. Hence the Table 4 rise cannot separate diversification value from box-count growth.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Section 5.1.3 the authors run a greedy search using the quality score (MABO) alone and state that this score represents the trade-off between quality and number of boxes. Table 4's three configurations are nested enlargements: Single (362 boxes, score 0.693) is contained in Fast (2,147 boxes, 0.799), which is contained in Quality (10,108 boxes, 0.878), because each step only adds colour spaces, similarity combinations and starting thresholds. Since the score for each object is its best overlap with any box in the set, enlarging the set cannot lower it, so a steadily rising score is expected even if the added strategies bring no advantage per box. The paper presents that rise as confirming its diversification idea, but provides no comparison at a fixed number of boxes or fixed runtime for the colour/similarity/threshold diversification (the equal-count comparison in Table 2 covers only flat versus hierarchical grouping). Table 3 itself shows why score-only ranking is misleading: HSV scores 0.693 with 463 boxes and Lab scores 0.690 with 328 boxes, so a score-only rule prefers HSV for a 0.003 gain at 41% more boxes, while rgI also scores 0.693 with only 362 boxes. The quoted justification - the first 328 HSV boxes score 0.690 versus 0.647 for the first 100 - actually shows the score rises with box count within one strategy, which is the confound, not a justification for ignoring count.
  - **Anchor (Section 5.1.3 Combinations of Diversification Strategies, `text`, `parsed/paper.md`):**
    > MABO score only as optimization criterion. We have earlier observed that this score is representative for the trade-off between the
  - **Anchor (Section 5.1.2 Individual Diversification Strategies, `text`, `parsed/paper.md`):**
    > that when comparing single strategies we can use only the MABO
  - **Anchor (Section 5.1.2 Individual Diversification Strategies, `text`, `parsed/paper.md`):**
    > using the first 328 boxes of HSV colour space yields 0.690 MABO,
  - **Anchor (Section 5.1.3 Combinations of Diversification Strategies, discussion of Table 4, `text`, `parsed/paper.md`):**
    > We take all combinations of the individual diversification strategies selected, resulting in 1, 8, and 80 variants of our
  - **Anchor (Section 5.1.3 Combinations of Diversification Strategies, discussion of Table 4, `text`, `parsed/paper.md`):**
    > hierarchical grouping algorithm. The Mean Average Best Over-lap (MABO) score keeps steadily rising as the number of windows
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Sections 5.1.2-5.1.3 and Tables 3-4 (parsed/tables/table_2.json and table_4.json), with no valid defence in the surrounding text, evaluation preamble, discussion or conclusion. The authors state they use the MABO score only as the greedy optimisation criterion and claim it represents the quality/quantity trade-off, yet Table 4's Single (0.693 at 362 windows), Fast (0.799 at 2,147) and Quality (0.878 at 10,108) are nested component enlargements (colours, similarities and thresholds are supersets at each step; 1, 8 and 80 cross-products). Because the score for each object is its best overlap over the set, a superset cannot score lower, so the steadily rising score is guaranteed by adding boxes and does not by itself separate diversification value from box-count growth. Reporting counts and runtimes as operating points does not cure this, and no fixed-box-count or fixed-runtime comparison is provided for colour/similarity/threshold diversification (Table 2's similar-count comparison covers only flat versus hierarchical grouping). The flaw is visible inside the paper's own Table 3: HSV scores 0.693 with 463 boxes versus Lab 0.690 with 328 boxes (+0.003 for +41% boxes) and rgI ties HSV at 0.693 with only 362 boxes, while the quoted justification that the first 328 HSV boxes score 0.690 versus 0.647 for the first 100 shows the score rising with count within one strategy rather than justifying a score-only rule. The later TEST results show the chosen Quality configuration generalises, but they do not supply the missing fixed-count diversification control in Section 5.1.
  - **Anchor (Section 5.1.3 Combinations of Diversification Strategies, `text`, `parsed/paper.md`):**
    > MABO score only as optimization criterion. We have earlier observed that this score is representative for the trade-off between the
  - **Anchor (Section 5.1.2 Individual Diversification Strategies, `text`, `parsed/paper.md`):**
    > using the first 328 boxes of HSV colour space yields 0.690 MABO,
  - **Anchor (Section 5.1.2 Individual Diversification Strategies, `text`, `parsed/paper.md`):**
    > that when comparing single strategies we can use only the MABO
  - **Anchor (Section 5.1.2 Individual Diversification Strategies, `text`, `parsed/paper.md`):**
    > scores to represent the trade-off between quality and quantity of
  - **Anchor (Section 5.1.3 Combinations of Diversification Strategies, discussion of Table 4, `text`, `parsed/paper.md`):**
    > We take all combinations of the individual diversification strategies selected, resulting in 1, 8, and 80 variants of our
  - **Anchor (Section 5.1.3 Combinations of Diversification Strategies, discussion of Table 4, `text`, `parsed/paper.md`):**
    > The Mean Average Best Over-lap (MABO) score keeps steadily rising as the number of windows

### [MEDIUM] Flat-versus-hierarchical claim rests on two unequal-count comparisons with no uncertainty reported (`tkt_3b3797b9f264`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 5.1.1 concludes the hierarchical strategy is consistently higher and more effective than flat partitionings at a similar number of locations (Table 2). The evidence is two comparisons, and in both the hierarchical side uses more boxes: 395 versus 387 windows for a 0.017 score advantage, and 625 versus 597 windows for a 0.046 advantage. Because a best-overlap score tends to rise when more boxes are added, unequal counts bias the comparison in the hierarchical direction, and no adjustment is made. Section 5.1 reports no per-class spread, standard error or significance test for Tables 2-4, even though several headline rankings turn on very small gaps: in Table 3 the best similarity combination (0.676) beats the runner-up by only 0.002, and two colour spaces tie at 0.693 despite differing by 101 boxes. The point estimates favour hierarchy, so this does not reverse the direction, but presenting two unequal-count comparisons without uncertainty as a consistent win overstates what Section 5.1 establishes.

**Evidence Anchors:**
- **Location:** Section 5.1.1 Flat versus Hierarchy, Table 2 caption (`text`, file `parsed/paper.md`)
> score is consistently higher at a similar number of locations.
- **Location:** Section 5.1.1 Flat versus Hierarchy (`text`, file `parsed/paper.md`)
> similar number of regions, our MABO score is consistently higher.
- **Location:** Section 5.1.1 Flat versus Hierarchy, conclusion (`text`, file `parsed/paper.md`)
> more effective than using multiple flat partitionings.
- **Location:** Section 5.1.2 Individual Diversification Strategies, discussion of Table 3 (`text`, file `parsed/paper.md`)
> measures generally outperform the single measures. In fact, using all four similarity measures perform best yielding a MABO of

**Math / Logic Trace:**

Table 2 recomputation: row 1 hierarchical minus flat = 0.676-0.659 = +0.017 MABO with 395-387 = +8 windows (+2.1%); row 2 = 0.719-0.673 = +0.046 MABO with 625-597 = +28 windows (+4.7%). Adding a second hierarchical variant gains 0.719-0.676 = +0.043 for +230 windows, versus +0.014 for +210 windows from finer flat thresholds, so the two rows are the only evidence offered. In Table 3 the best similarity combination beats the runner-up by 0.676-0.674 = +0.002, and HSV and rgI tie at 0.693 despite 463 versus 362 boxes. No standard deviation, standard error, per-class values or test accompany Tables 2-4 in Section 5.1 (all values are point estimates to three decimal places), so differences of 0.002-0.017 have no reported uncertainty against which to judge them, and the hierarchical side has strictly more boxes in both Table 2 rows.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 5.1.1 concludes the hierarchical strategy is consistently higher and more effective than flat partitionings at a similar number of locations (Table 2). The evidence is two comparisons, and in both the hierarchical side uses more boxes: 395 versus 387 windows for a 0.017 score advantage, and 625 versus 597 windows for a 0.046 advantage. Because a best-overlap score tends to rise when more boxes are added, unequal counts bias the comparison in the hierarchical direction, and no adjustment is made. Section 5.1 reports no per-class spread, standard error or significance test for Tables 2-4, even though several headline rankings turn on very small gaps: in Table 3 the best similarity combination (0.676) beats the runner-up by only 0.002, and two colour spaces tie at 0.693 despite differing by 101 boxes. The point estimates favour hierarchy, so this does not reverse the direction, but presenting two unequal-count comparisons without uncertainty as a consistent win overstates what Section 5.1 establishes.
  - **Anchor (Section 5.1.1 Flat versus Hierarchy, Table 2 caption, `text`, `parsed/paper.md`):**
    > score is consistently higher at a similar number of locations.
  - **Anchor (Section 5.1.1 Flat versus Hierarchy, `text`, `parsed/paper.md`):**
    > similar number of regions, our MABO score is consistently higher.
  - **Anchor (Section 5.1.1 Flat versus Hierarchy, conclusion, `text`, `parsed/paper.md`):**
    > more effective than using multiple flat partitionings.
  - **Anchor (Section 5.1.2 Individual Diversification Strategies, discussion of Table 3, `text`, `parsed/paper.md`):**
    > measures generally outperform the single measures. In fact, using all four similarity measures perform best yielding a MABO of
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Section 5.1.1 and Table 2 (parsed/tables/table_3.json) and Table 3 (parsed/tables/table_2.json). The hierarchical claim rests on only two comparisons and the hierarchical side uses more boxes in both: 395 versus 387 windows for +0.017 MABO, and 625 versus 597 windows for +0.046 MABO, so the unequal counts bias a best-overlap score in the hierarchical direction with no adjustment. Section 5.1 reports no per-class spread, standard error or significance test for Tables 2-4 (the tables have no footnotes with uncertainty, unlike the later Table 5 results), even though other rankings turn on tiny gaps such as the best similarity combination 0.676 beating the runner-up 0.674 by 0.002. As the ticket itself states, the point estimates favour hierarchy and this minor issue does not by itself reverse the direction; the verified flaw is that two unequal-count point comparisons without reported uncertainty are presented as a consistent win, which is stronger than Section 5.1 establishes. No defence in the footnotes, appendices, discussion or conclusion supplies the missing uncertainty calculation or an equal-count adjustment.
  - **Anchor (Section 5.1.1 Flat versus Hierarchy, Table 2 caption, `text`, `parsed/paper.md`):**
    > score is consistently higher at a similar number of locations.
  - **Anchor (Section 5.1.1 Flat versus Hierarchy, `text`, `parsed/paper.md`):**
    > similar number of regions, our MABO score is consistently higher.
  - **Anchor (Section 5.1.1 Flat versus Hierarchy, conclusion, `text`, `parsed/paper.md`):**
    > more effective than using multiple flat partitionings.
  - **Anchor (Section 5.1.2 Individual Diversification Strategies, discussion of Table 3, `text`, `parsed/paper.md`):**
    > measures generally outperform the single measures. In fact, using all four similarity measures perform best yielding a MABO of

### [LOW] Full Quality box set reported with inconsistent size and overlap score (`tkt_46e43c32e3d4`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 5 and the upper-bound experiment both describe the full Quality selective-search set on Pascal VOC 2007 TEST, yet Table 5 gives 10,097 boxes with a mean best-overlap score (MABO) of 0.879, while the Figure 9 text gives the same 10,097-box endpoint a MABO of 0.883. In the ground-truth-augmented curve the reported total falls to 10,079 boxes, 18 fewer than the selective-search-only set, even though that curve is described as the same locations combined with ground-truth boxes. No different subset, split or filtering rule is stated to reconcile these endpoint values, so the exact endpoint behind the 0.017 MAP gap cannot be reproduced from the paper alone. The differences are small, so this is a reporting-consistency problem rather than evidence that the main ranking of methods changes.

**Evidence Anchors:**
- **Location:** Table 5, Quality row (Pascal VOC 2007 TEST) (`table`, file `parsed/paper.md`)
> Selective search “Quality”
- **Location:** Table 5, Quality row (Pascal VOC 2007 TEST) (`table`, file `parsed/paper.md`)
> 0.991 0.879±0.039 10,097
- **Location:** Figure 9 caption (`text`, file `parsed/paper.md`)
> 3000 locations, and 0.883 at 10,000 locations. The magenta curve
- **Location:** Section 'An upper bound of location quality', Figure 9 text (`text`, file `parsed/paper.md`)
> a MABO of 0.855, and then ends at 0.360 MAP using all 10,097
- **Location:** Section 'An upper bound of location quality', Figure 9 text (`text`, file `parsed/paper.md`)
> object locations with a MABO of 0.883.
- **Location:** Figure 9 caption, ground-truth-augmented curve (`text`, file `parsed/paper.md`)
> denotes the performance using the same top n locations but now
- **Location:** Section 'An upper bound of location quality', ground-truth-augmented endpoint (`text`, file `parsed/paper.md`)
> of our object recognition system. However, this score rapidly declines to 0.437 MAP using as few as 500 locations per image. Re-markably, when all 10,079 boxes are used the performance drops

**Math / Logic Trace:**

Same full Quality set on the same Pascal VOC 2007 TEST split is reported with MABO 0.879 in Table 5 and MABO 0.883 in the Figure 9 text: 0.883 - 0.879 = 0.004. The ground-truth-augmented total is reported as 10,079 boxes versus 10,097 selective-search boxes: 10,079 - 10,097 = -18. Figure 9 describes the augmented curve as the same top locations combined with ground truth, so adding boxes to the same set cannot by itself produce 18 fewer boxes; a removal rule, a different subset, or a mistyped number would be needed, and none is stated. Ordering or top-n truncation also cannot explain the Figure 9 text endpoint because that endpoint is explicitly 'all 10,097' boxes.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 5 and the upper-bound experiment both describe the full Quality selective-search set on Pascal VOC 2007 TEST, yet Table 5 gives 10,097 boxes with a mean best-overlap score (MABO) of 0.879, while the Figure 9 text gives the same 10,097-box endpoint a MABO of 0.883. In the ground-truth-augmented curve the reported total falls to 10,079 boxes, 18 fewer than the selective-search-only set, even though that curve is described as the same locations combined with ground-truth boxes. No different subset, split or filtering rule is stated to reconcile these endpoint values, so the exact endpoint behind the 0.017 MAP gap cannot be reproduced from the paper alone. The differences are small, so this is a reporting-consistency problem rather than evidence that the main ranking of methods changes.
  - **Anchor (Table 5, Quality row (Pascal VOC 2007 TEST), `table`, `parsed/paper.md`):**
    > Selective search “Quality”
  - **Anchor (Table 5, Quality row (Pascal VOC 2007 TEST), `table`, `parsed/paper.md`):**
    > 0.991 0.879±0.039 10,097
  - **Anchor (Figure 9 caption, `text`, `parsed/paper.md`):**
    > 3000 locations, and 0.883 at 10,000 locations. The magenta curve
  - **Anchor (Section 'An upper bound of location quality', Figure 9 text, `text`, `parsed/paper.md`):**
    > a MABO of 0.855, and then ends at 0.360 MAP using all 10,097
  - **Anchor (Section 'An upper bound of location quality', Figure 9 text, `text`, `parsed/paper.md`):**
    > object locations with a MABO of 0.883.
  - **Anchor (Figure 9 caption, ground-truth-augmented curve, `text`, `parsed/paper.md`):**
    > denotes the performance using the same top n locations but now
  - **Anchor (Section 'An upper bound of location quality', ground-truth-augmented endpoint, `text`, `parsed/paper.md`):**
    > of our object recognition system. However, this score rapidly declines to 0.437 MAP using as few as 500 locations per image. Re-markably, when all 10,079 boxes are used the performance drops
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. Table 5, captioned as Pascal VOC 2007 TEST, gives the full Quality set as 0.991 recall, MABO 0.879, at 10,097 windows, while the Figure 9 text gives the endpoint 'all 10,097' boxes a MABO of 0.883: a 0.004 difference for what is described as the same set on the same split. The augmented curve is described as 'the same top n locations but now combined with the ground truth', yet its endpoint is reported as 10,079 boxes, 18 fewer than the selective-search-only set, which adding ground-truth boxes cannot by itself produce. I checked the ranking and duplicate-filtering passage, footnotes, and surrounding text for a subset, split, or removal rule that reconciles these values and found none; ordering or top-n truncation also cannot explain an endpoint explicitly stated as 'all 10,097'. The differences are tiny relative to the gap to competing methods, so this remains a minor reporting-consistency flaw, exactly as ticketed, rather than a challenge to the method ranking.
  - **Anchor (Table 5, Quality row (Pascal VOC 2007 TEST), `table`, `parsed/paper.md`):**
    > Selective search “Quality”
  - **Anchor (Table 5, Quality row (Pascal VOC 2007 TEST), `table`, `parsed/paper.md`):**
    > 0.991 0.879±0.039 10,097
  - **Anchor (Figure 9 caption, `text`, `parsed/paper.md`):**
    > 3000 locations, and 0.883 at 10,000 locations. The magenta curve
  - **Anchor (Section 'An upper bound of location quality', Figure 9 text, `text`, `parsed/paper.md`):**
    > a MABO of 0.855, and then ends at 0.360 MAP using all 10,097
  - **Anchor (Section 'An upper bound of location quality', Figure 9 text, `text`, `parsed/paper.md`):**
    > object locations with a MABO of 0.883.
  - **Anchor (Figure 9 caption, ground-truth-augmented curve, `text`, `parsed/paper.md`):**
    > denotes the performance using the same top n locations but now
  - **Anchor (Section 'An upper bound of location quality', ground-truth-augmented endpoint, `text`, `parsed/paper.md`):**
    > of our object recognition system. However, this score rapidly declines to 0.437 MAP using as few as 500 locations per image. Re-markably, when all 10,079 boxes are used the performance drops


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (4)

### [MEDIUM] Per-class and class-independent box counts are divided as if they were on one scale (`tkt_a51f15ffe6f4`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 5 lists Felzenszwalb et al. [12] at 100,352 boxes per class and Selective Search Quality at 10,097 class-independent boxes, the same boxes for all classes. The text then says [12] uses at least a factor of 10 more object locations. Dividing the two tabled numbers gives 9.9388, not at least 10. Counting the class-specific sets across all 20 Pascal classes instead gives 2,007,040 boxes, a factor of 198.78. The paper does label the [12] count per class, but it never states which accounting basis its factor uses, so the stated factor matches neither consistent basis. The recall and MABO values themselves are unaffected; the distorted quantity is the efficiency comparison built on the counts.

**Evidence Anchors:**
- **Location:** Section 5.2.1, Table 5 (`text`)
> 0.933 0.829±0.052 100,352 per class
- **Location:** Section 5.2.1, Table 5 (`text`)
> 0.991 0.879±0.039 10,097
- **Location:** Section 5.2.1 and Section 4 text on per-class counts (`text`)
> at least a factor of 10 more object locations.
- **Location:** Section 5.2.1 and Section 4 text on per-class counts (`text`)
> boxes is per class while for our method the same boxes are used for
- **Location:** Section 5.2.1 and Section 4 text on per-class counts (`text`)
> For the 20 Pascal classes this makes

**Math / Logic Trace:**

Direct division of the tabled numbers: 100352 / 10097 = 9.9388, below 10. Twenty-class total for [12]: 20 * 100352 = 2007040; 2007040 / 10097 = 198.78. The verification script hardcodes 100352, 10097 and 20 and prints both ratios.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 5 lists Felzenszwalb et al. [12] at 100,352 boxes per class and Selective Search Quality at 10,097 class-independent boxes, the same boxes for all classes. The text then says [12] uses at least a factor of 10 more object locations. Dividing the two tabled numbers gives 9.9388, not at least 10. Counting the class-specific sets across all 20 Pascal classes instead gives 2,007,040 boxes, a factor of 198.78. The paper does label the [12] count per class, but it never states which accounting basis its factor uses, so the stated factor matches neither consistent basis. The recall and MABO values themselves are unaffected; the distorted quantity is the efficiency comparison built on the counts.
  - **Anchor (Section 5.2.1, Table 5, `text`):**
    > 0.933 0.829±0.052 100,352 per class
  - **Anchor (Section 5.2.1, Table 5, `text`):**
    > 0.991 0.879±0.039 10,097
  - **Anchor (Section 5.2.1 and Section 4 text on per-class counts, `text`):**
    > at least a factor of 10 more object locations.
  - **Anchor (Section 5.2.1 and Section 4 text on per-class counts, `text`):**
    > boxes is per class while for our method the same boxes are used for
  - **Anchor (Section 5.2.1 and Section 4 text on per-class counts, `text`):**
    > For the 20 Pascal classes this makes

### [MEDIUM] Recall averaging is not defined for the single recall values in Tables 5 and 6 (`tkt_1f18f1b9aa5b`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Evaluation section defines Average Best Overlap per class and Mean Average Best Overlap as the mean over all classes, and defines recall only through the overlap greater than 0.5 criterion. It never states whether the single recall values in Tables 5 and 6, for example Quality 0.991 for boxes and 0.904 for regions, are pooled over all objects or averaged over classes, nor which box set is used for per-class rivals. Pooled and class-averaged recall differ whenever class frequencies and per-class recalls differ, so the tabled recall cannot be recomputed from the stated definitions. This is a definition gap, not evidence that 0.991 or 0.904 is numerically wrong.

**Evidence Anchors:**
- **Location:** Evaluation section, definitions of MABO and recall (`text`)
> Mean Average Best Overlap is now defined as the mean ABO over
- **Location:** Evaluation section, definitions of MABO and recall (`text`)
> 8 is larger than 0.5. However, in many of our experiments we obtain a recall between 95% and 100% for most classes, making this
- **Location:** Section 5.2.1, Table 5 (`text`)
> 0.991 0.879±0.039 10,097

**Math / Logic Trace:**

MABO is explicitly a class mean, but no corresponding averaging rule is given for recall. The two candidate rules are not interchangeable: with class sizes 900 and 100 and per-class recalls 0.99 and 0.80 (illustrative values in the script, not paper data), pooled recall is 0.971 while the mean of class recalls is 0.895, a difference of 0.076. Tables 5 and 6 give no per-class recalls or object counts with which to resolve which rule produced 0.991 and 0.904.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Evaluation section defines Average Best Overlap per class and Mean Average Best Overlap as the mean over all classes, and defines recall only through the overlap greater than 0.5 criterion. It never states whether the single recall values in Tables 5 and 6, for example Quality 0.991 for boxes and 0.904 for regions, are pooled over all objects or averaged over classes, nor which box set is used for per-class rivals. Pooled and class-averaged recall differ whenever class frequencies and per-class recalls differ, so the tabled recall cannot be recomputed from the stated definitions. This is a definition gap, not evidence that 0.991 or 0.904 is numerically wrong.
  - **Anchor (Evaluation section, definitions of MABO and recall, `text`):**
    > Mean Average Best Overlap is now defined as the mean ABO over
  - **Anchor (Evaluation section, definitions of MABO and recall, `text`):**
    > 8 is larger than 0.5. However, in many of our experiments we obtain a recall between 95% and 100% for most classes, making this
  - **Anchor (Section 5.2.1, Table 5, `text`):**
    > 0.991 0.879±0.039 10,097

### [LOW] Single Strategy box scores differ between Table 5 and the accompanying text (`tkt_f28335b37d3b`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Section 5.2.1, Table 5 lists Single Strategy on Pascal VOC 2007 TEST as recall 0.840, MABO 0.690 at 289 boxes. The paragraph comparing Single Strategy with Arbelaez et al. [3] in the same section instead gives recall 0.875 and MABO 0.698 at 286 boxes. Both versions cannot describe the same Table 5 run. The gap is small and either version still beats [3] on those three numbers, so this does not overturn the headline Fast/Quality results, but the correct Single Strategy values cannot be determined from the paper.

**Evidence Anchors:**
- **Location:** Section 5.2.1, Table 5 (`text`)
> 0.840 0.690±0.171 289
- **Location:** Section 5.2.1, comparison with Arbelaez et al. [3] (`text`)
> while we achieve 0.875 recall
- **Location:** Section 5.2.1, comparison with Arbelaez et al. [3] (`text`)
> and 0.698 MABO using 286 boxes.

**Math / Logic Trace:**

Text minus Table 5: recall 0.875 - 0.840 = 0.035; MABO 0.698 - 0.690 = 0.008; boxes 286 - 289 = -3. The verification script hardcodes the Table 5 and text values quoted above and prints these differences.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Section 5.2.1, Table 5 lists Single Strategy on Pascal VOC 2007 TEST as recall 0.840, MABO 0.690 at 289 boxes. The paragraph comparing Single Strategy with Arbelaez et al. [3] in the same section instead gives recall 0.875 and MABO 0.698 at 286 boxes. Both versions cannot describe the same Table 5 run. The gap is small and either version still beats [3] on those three numbers, so this does not overturn the headline Fast/Quality results, but the correct Single Strategy values cannot be determined from the paper.
  - **Anchor (Section 5.2.1, Table 5, `text`):**
    > 0.840 0.690±0.171 289
  - **Anchor (Section 5.2.1, comparison with Arbelaez et al. [3], `text`):**
    > while we achieve 0.875 recall
  - **Anchor (Section 5.2.1, comparison with Arbelaez et al. [3], `text`):**
    > and 0.698 MABO using 286 boxes.

### [LOW] Conclusion speed range 13-59 omits the 114-fold Fast comparison reported in Section 5.2 (`tkt_0da6dc22058c`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 6 times are [4] 432 seconds, [9] 226 seconds, Fast 3.8 seconds and Quality 17 seconds. These give Fast ratios of 113.68 against [4] and 59.47 against [9], and Quality ratios of 25.41 against [4] and 13.29 against [9]; Section 5.2 itself reports 114 and 59 for Fast and 25 and 13 for Quality. The Conclusion nevertheless summarises the speed advantage as 13-59 times faster, which covers only the smaller ratio against [9] for each method and omits the 113.68 Fast-versus-[4] end of the full range. Selective Search is still much faster on either end, so this misstates the range rather than the direction of the result.

**Evidence Anchors:**
- **Location:** Section 5.2.2, runtime comparisons (`text`)
> use fewer regions these algorithms are respectively 114 and 59
- **Location:** Section 5.2.2, runtime comparisons (`text`)
> search generates 22,491 regions and is respectively 25 and 13 times
- **Location:** Conclusions, runtime summary (`text`)
> Yet our algorithm is 13-59 times faster.

**Math / Logic Trace:**

From Table 6 times: 432/3.8=113.68, 226/3.8=59.47, 432/17=25.41, 226/17=13.29. The full range across the two rivals and two Selective Search versions is therefore 13.29 to 113.68, not 13 to 59. The verification script hardcodes the four Table 6 times and prints all four ratios and the full range.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 6 times are [4] 432 seconds, [9] 226 seconds, Fast 3.8 seconds and Quality 17 seconds. These give Fast ratios of 113.68 against [4] and 59.47 against [9], and Quality ratios of 25.41 against [4] and 13.29 against [9]; Section 5.2 itself reports 114 and 59 for Fast and 25 and 13 for Quality. The Conclusion nevertheless summarises the speed advantage as 13-59 times faster, which covers only the smaller ratio against [9] for each method and omits the 113.68 Fast-versus-[4] end of the full range. Selective Search is still much faster on either end, so this misstates the range rather than the direction of the result.
  - **Anchor (Section 5.2.2, runtime comparisons, `text`):**
    > use fewer regions these algorithms are respectively 114 and 59
  - **Anchor (Section 5.2.2, runtime comparisons, `text`):**
    > search generates 22,491 regions and is respectively 25 and 13 times
  - **Anchor (Conclusions, runtime summary, `text`):**
    > Yet our algorithm is 13-59 times faster.


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
