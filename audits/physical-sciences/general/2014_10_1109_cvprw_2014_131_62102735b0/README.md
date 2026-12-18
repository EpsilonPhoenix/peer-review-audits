# Audit Report: CNN Features Off-the-Shelf: An Astounding Baseline for Recognition

## Executive Summary

- **Paper ID:** `10_1109_cvprw_2014_131_62102735b0`
- **Status:** `completed`
- **Authors:** Ali Sharif Razavian, Hossein Azizpour, Josephine Sullivan, Stefan Carlsson
- **Year:** 2014
- **Venue:** IEEE/CVF Conference on Computer Vision and Pattern Recognition Workshops (CVPRW)
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/cvprw.2014.131`
- **arXiv ID:** `1403.6382`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** Benchmark experiments on standard vision datasets comparing frozen OverFeat CNN features (first fully connected layer, 4096-d, L2-normalized, with a linear SVM for classification and L2 distance for retrieval) against published baselines; comparative accuracy/mAP evaluation across Pascal VOC 2007, MIT-67, CUB-200-2011, Oxford 102 Flowers, UIUC 64 Attributes, H3D, Oxford5k, Paris6k, Sculptures6k, Holidays and UKBench. No causal identification strategy (not RCT, IV, DiD or RDD).
- **Generated At:** 2026-12-18 00:08:44 UTC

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
| Withdrawn (`WITHDRAWN`) | 1 |
| Total Tickets | 6 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 3.2.2, Table 1] (Tables: table_1): Off-the-shelf OverFeat CNN features with a linear SVM improve Pascal VOC 2007 object image classification over prior methods that also used training data outside VOC: CNN-SVM reaches 73.9 mAP and augmented CNNaug-SVM reaches 77.2 mAP, versus 64.7 for GHM, 71.1 for AGS and 70.5 for NUS in Table 1.
  > method outperforms all the previous efforts by a significant
margin in mean average precision (mAP). Furthermore, it
has superior average precision on 10 out of 20 classes. It is
- **`C2`** [Section 3.2.3, Table 2] (Tables: table_2): On MIT-67 indoor scene classification, CNN-SVM achieves 58.4 mean accuracy and augmented CNNaug-SVM achieves 69.0, compared with the strongest non-CNN baseline MLrep at 64.0 and CNN(AlexConvNet)+multiscale pooling at 68.9 in Table 2; the paper frames this as significantly outperforming a majority, not all, of the baselines.
  > Using a CNN off-the-shelf representation with linear SVMs training significantly outperforms a majority of the baselines.
- **`C3`** [Section 3.4.2, Tables 3 and 4] (Tables: table_3, table_4): For fine-grained recognition without part or segmentation information, CNN features are competitive to strong: on CUB 200-2011 CNN-SVM reaches 53.3 and CNNaug-SVM 61.8 mean accuracy (above the part-using Poof at 56.8 but below DPD+CNN at 65.0), and on Oxford 102 Flowers CNN-SVM without segmentation reaches 74.7 and CNNaug-SVM without segmentation reaches 86.8 versus the best listed segmentation baseline at 80.7.
  > Table 4 shows the performance of CNN-SVM and other
baselines on the flowers dataset.
- **`C4`** [Section 3.5.2, Tables 5 and 6] (Tables: table_6_2, table_7): For attribute detection, a single CNN feature extracted from the person/object bounding box matches or beats part-based methods: on UIUC 64 CNN-SVM reports 91.7 within-category, 82.2 across-category and 89.0 mAUC and CNNaug-SVM reports 93.7, 84.9 and 91.5 (Table 5); on H3D 9 human attributes CNN-SVM reports 70.8 mAP and CNNaug-SVM 73.0 mAP versus DPD at 69.9 and Poselets at 65.2 (Table 6).
  > from the bounding box around the person. The CNN representation performs as well as DPD and significantly outperforms poselets.
- **`C5`** [Abstract and Section 4.3, Table 7] (Tables: table_8): For instance retrieval, processed CNN features are competitive with low-memory-footprint methods: CNNaug-ss (4-15k dim) reaches 68.0 on Oxford5k, 79.5 on Paris6k, 42.3 on Sculp6k, 84.3 on Holidays and 91.1 on UKBench in Table 7, which the paper describes as consistently outperforming low-memory-footprint methods except on the sculptures dataset, although the 64k ASMK+MA still reports 81.7 on Oxford5k.
  > we report consistent superior results compared to the highly
tuned state-of-the-art systems in all the visual classification
tasks on various datasets. For instance retrieval it consistently outperforms low memory footprint methods except for
sculptures dataset.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 5)

### [HIGH] Oxford5k contradicts the claim of beating low-memory methods everywhere except sculptures (`tkt_a1e6c4de7f8e`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The abstract states that for instance retrieval the method consistently outperforms low-memory-footprint methods except for the sculptures dataset, and the introduction repeats that it is superior on all retrieval benchmarks except sculptures. Table 7 shows a further exception on Oxford5k. The proposed CNNaug-ss result on Oxford5k is 68.0, while Fine vocab scores 74.2, ASMK*+MA scores 80.4 and ASMK+MA scores 81.7, all listed at 64k in the same table. The Table 7 caption presents ASMK+MA and Fine vocab as methods that reduce their memory footprint to 64k, and Section 4.3 says only low-memory-footprint results were reported, so these are part of the comparison the claim covers. The sculptures exception itself is correctly disclosed, because BoB scores 45.4 there against 42.3, and CNNaug-ss does top the reported entries on Paris6k, Holidays and UKBench. The universal wording is therefore wrong for Oxford5k even though the broader finding that the method is competitive remains supported on the other datasets.

**Evidence Anchors:**
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> For instance retrieval it consistently outperforms low memory footprint methods except for
- **Location:** Section 1, Introduction (`text`, file `parsed/paper.md`)
> performance compared to low memory footprint methods
- **Location:** Section 1, Introduction (`text`, file `parsed/paper.md`)
> on all retrieval benchmarks except for the sculptures dataset.
- **Location:** Section 4.3, Table 7 caption (`text`, file `parsed/paper.md`)
> [26] use in order of million codebooks but with various tricks including binarization they reduce the memory foot print to 64k.
- **Location:** Section 4.3, Table 7 (`table`, file `parsed/paper.md`)
> | Fine vocab[26] | 64k | 74.2[26] | 74.9[26] | - | 74.9[26] | - |
- **Location:** Section 4.3, Table 7 (`table`, file `parsed/paper.md`)
> | ASMK*+MA[42] | 64k | 80.4[42] | 77.0[42] | - | 81.0[42] | - |
- **Location:** Section 4.3, Table 7 (`table`, file `parsed/paper.md`)
> | ASMK+MA[42] | 64k | 81.7[42] | 78.2[42] | - | 82.2[42] | - |
- **Location:** Section 4.3, Table 7 (`table`, file `parsed/paper.md`)
> | CNNaug-ss | 4-15k | 68.0 | 79.5 | 42.3 | 84.3 | 91.1 |
- **Location:** Section 4.3, Table 7 (`table`, file `parsed/paper.md`)
> | BoB[3] | N/A | N/A | N/A | 45.4[3] | N/A | N/A |

**Math / Logic Trace:**

Step 1: The abstract claim covers low-memory-footprint methods with sculptures as the only stated exception. Step 2: The Table 7 caption identifies ASMK+MA and Fine vocab, listed at 64k, as methods that reduce their memory footprint to 64k, and Section 4.3 states that only low-memory-footprint results were reported, so the 64k rows belong to the claimed comparison set. Step 3: On Oxford5k, CNNaug-ss is 68.0 (Table 7 row). Fine vocab is 74.2, ASMK*+MA is 80.4 and ASMK+MA is 81.7. Differences: 74.2-68.0=6.2, 80.4-68.0=12.4, 81.7-68.0=13.7 points, all positive. Step 4: Therefore Oxford5k is a second exception beyond sculptures, whatever the ranking on Paris6k (79.5, top reported), Holidays (84.3, top reported) and UKBench (91.1, top reported), and the disclosed sculptures gap BoB 45.4 vs 42.3=3.1 points. The error distorts the stated scope of superiority without overturning the narrower conclusion that the method is competitive on most reported datasets, hence major rather than critical.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The abstract states that for instance retrieval the method consistently outperforms low-memory-footprint methods except for the sculptures dataset, and the introduction repeats that it is superior on all retrieval benchmarks except sculptures. Table 7 shows a further exception on Oxford5k. The proposed CNNaug-ss result on Oxford5k is 68.0, while Fine vocab scores 74.2, ASMK*+MA scores 80.4 and ASMK+MA scores 81.7, all listed at 64k in the same table. The Table 7 caption presents ASMK+MA and Fine vocab as methods that reduce their memory footprint to 64k, and Section 4.3 says only low-memory-footprint results were reported, so these are part of the comparison the claim covers. The sculptures exception itself is correctly disclosed, because BoB scores 45.4 there against 42.3, and CNNaug-ss does top the reported entries on Paris6k, Holidays and UKBench. The universal wording is therefore wrong for Oxford5k even though the broader finding that the method is competitive remains supported on the other datasets.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > For instance retrieval it consistently outperforms low memory footprint methods except for
  - **Anchor (Section 1, Introduction, `text`, `parsed/paper.md`):**
    > performance compared to low memory footprint methods
  - **Anchor (Section 1, Introduction, `text`, `parsed/paper.md`):**
    > on all retrieval benchmarks except for the sculptures dataset.
  - **Anchor (Section 4.3, Table 7 caption, `text`, `parsed/paper.md`):**
    > [26] use in order of million codebooks but with various tricks including binarization they reduce the memory foot print to 64k.
  - **Anchor (Section 4.3, Table 7, `table`, `parsed/paper.md`):**
    > | Fine vocab[26] | 64k | 74.2[26] | 74.9[26] | - | 74.9[26] | - |
  - **Anchor (Section 4.3, Table 7, `table`, `parsed/paper.md`):**
    > | ASMK*+MA[42] | 64k | 80.4[42] | 77.0[42] | - | 81.0[42] | - |
  - **Anchor (Section 4.3, Table 7, `table`, `parsed/paper.md`):**
    > | ASMK+MA[42] | 64k | 81.7[42] | 78.2[42] | - | 82.2[42] | - |
  - **Anchor (Section 4.3, Table 7, `table`, `parsed/paper.md`):**
    > | CNNaug-ss | 4-15k | 68.0 | 79.5 | 42.3 | 84.3 | 91.1 |
  - **Anchor (Section 4.3, Table 7, `table`, `parsed/paper.md`):**
    > | BoB[3] | N/A | N/A | N/A | 45.4[3] | N/A | N/A |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed after independently checking the abstract, introduction, Table 7 caption and rows, Section 4.3, the conclusion, and footnotes (there is no appendix or replication code in the workspace). The abstract claim allows only the sculptures dataset as an exception, and the introduction repeats that wording. The Table 7 caption explains that ASMK+MA and Fine vocab reduce their memory footprint to 64k, and Section 4.3 says only low-memory-footprint results were reported, so those 64k rows are part of the comparison set covered by the claim. On Oxford5k, CNNaug-ss scores 68.0, while Fine vocab scores 74.2 (6.2 points higher), ASMK*+MA scores 80.4 (12.4 points higher), and ASMK+MA scores 81.7 (13.7 points higher). No footnote, discussion passage, or conclusion passage qualifies the abstract or introduction claim or removes those rows from the comparison set. The sculptures exception is correctly disclosed (BoB 45.4 versus 42.3), and CNNaug-ss does top the reported rows on Paris6k, Holidays, and UKBench, so the narrower conclusion that the method is competitive remains supported. The universal scope stated in the abstract and introduction is nevertheless wrong for Oxford5k.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > For instance retrieval it consistently outperforms low memory footprint methods except for
  - **Anchor (Section 1, Introduction, `text`, `parsed/paper.md`):**
    > performance compared to low memory footprint methods
  - **Anchor (Section 1, Introduction, `text`, `parsed/paper.md`):**
    > on all retrieval benchmarks except for the sculptures dataset.
  - **Anchor (Section 4.3, Results, `text`, `parsed/paper.md`):**
    > It should be emphasized that we only reported the results on
  - **Anchor (Section 4.3, Results, `text`, `parsed/paper.md`):**
    > low memory footprint methods.
  - **Anchor (Section 4.3, Table 7 caption, `text`, `parsed/paper.md`):**
    > [26] use in order of million codebooks but with various tricks including binarization they reduce the memory foot print to 64k.
  - **Anchor (Section 4.3, Table 7, `table`, `parsed/paper.md`):**
    > | Fine vocab[26] | 64k | 74.2[26] | 74.9[26] | - | 74.9[26] | - |
  - **Anchor (Section 4.3, Table 7, `table`, `parsed/paper.md`):**
    > | ASMK*+MA[42] | 64k | 80.4[42] | 77.0[42] | - | 81.0[42] | - |
  - **Anchor (Section 4.3, Table 7, `table`, `parsed/paper.md`):**
    > | ASMK+MA[42] | 64k | 81.7[42] | 78.2[42] | - | 82.2[42] | - |
  - **Anchor (Section 4.3, Table 7, `table`, `parsed/paper.md`):**
    > | CNNaug-ss | 4-15k | 68.0 | 79.5 | 42.3 | 84.3 | 91.1 |
  - **Anchor (Section 4.3, Table 7, `table`, `parsed/paper.md`):**
    > | BoB[3] | N/A | N/A | N/A | 45.4[3] | N/A | N/A |

### [HIGH] Abstract claims superiority on all visual classification tasks despite losses in Tables 2-5 (`tkt_12b3c3f3c614`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The abstract states that the authors report consistent superior results compared with highly tuned state-of-the-art systems in all the visual classification tasks. Their own Section 3 tables do not support that universal wording. The plain CNN-SVM (no added training copies) scores 58.4 on MIT-67 in Table 2, below MLrep at 64.0, and 74.7 without segmentation on Oxford 102 Flowers in Table 4, below the segmentation-based Seg+Dense HOG result of 80.7. Even the stronger augmented CNNaug-SVM still loses on CUB-200-2011 in Table 3, scoring 61.8 against DPD+CNN at 65.0, and on the UIUC 64 across-category measure in Table 5, scoring 84.9 against Sparse Representation at 90.2. The body text is more careful in places (for MIT-67 it claims only a majority of baselines), but the abstract's 'all tasks' claim overstates what the tables show. The narrower finding that these features are strong on several tasks remains, so this distorts the scope of the conclusion rather than overturning every result.

**Evidence Anchors:**
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> we report consistent superior results compared to the highly
> tuned state-of-the-art systems in all the visual classification
> tasks on various datasets.
- **Location:** Section 3.4, Table 3 (CUB-200-2011 rows) (`table`, file `parsed/paper.md`)
> CNNaug-SVM
> 
> 61.8
> DPD+CNN(DeCaf)+LogReg[10]
> ✓
> 65.0
- **Location:** Section 3.5, Table 5 (UIUC 64, Sparse Representation row) (`table`, file `parsed/paper.md`)
> | Sparse Representation[44] | 89.6 | 90.2 | - |
- **Location:** Section 3.5, Table 5 (UIUC 64, CNNaug-SVM row) (`table`, file `parsed/paper.md`)
> | CNNaug-SVM | 93.7 | 84.9 | 91.5 |

**Math / Logic Trace:**

Step 1: The abstract claim is universal ('in all the visual classification tasks'), so a single Section 3 task where even the best reported CNN variant trails a listed rival falsifies it as written. Step 2: CUB-200-2011 (Table 3, same mean-accuracy metric for every row): CNNaug-SVM 61.8 minus DPD+CNN 65.0 = -3.2 points. Step 3: UIUC 64 across-category (Table 5): CNNaug-SVM 84.9 minus Sparse Representation 90.2 = -5.3 points. Step 4: The unaugmented CNN-SVM also trails listed rivals on MIT-67 (58.4 vs MLrep 64.0 in Table 2, difference -5.6) and on Flowers without segmentation (74.7 vs 80.7 in Table 4, difference -6.0), so the universal claim fails for the plain method as well. Step 5: No significance test is reported for these point-estimate gaps, but the claim fails on the printed numbers themselves, before any question of statistical significance arises.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The abstract states that the authors report consistent superior results compared with highly tuned state-of-the-art systems in all the visual classification tasks. Their own Section 3 tables do not support that universal wording. The plain CNN-SVM (no added training copies) scores 58.4 on MIT-67 in Table 2, below MLrep at 64.0, and 74.7 without segmentation on Oxford 102 Flowers in Table 4, below the segmentation-based Seg+Dense HOG result of 80.7. Even the stronger augmented CNNaug-SVM still loses on CUB-200-2011 in Table 3, scoring 61.8 against DPD+CNN at 65.0, and on the UIUC 64 across-category measure in Table 5, scoring 84.9 against Sparse Representation at 90.2. The body text is more careful in places (for MIT-67 it claims only a majority of baselines), but the abstract's 'all tasks' claim overstates what the tables show. The narrower finding that these features are strong on several tasks remains, so this distorts the scope of the conclusion rather than overturning every result.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > we report consistent superior results compared to the highly
    > tuned state-of-the-art systems in all the visual classification
    > tasks on various datasets.
  - **Anchor (Section 3.4, Table 3 (CUB-200-2011 rows), `table`, `parsed/paper.md`):**
    > CNNaug-SVM
    > 
    > 61.8
    > DPD+CNN(DeCaf)+LogReg[10]
    > ✓
    > 65.0
  - **Anchor (Section 3.5, Table 5 (UIUC 64, Sparse Representation row), `table`, `parsed/paper.md`):**
    > | Sparse Representation[44] | 89.6 | 90.2 | - |
  - **Anchor (Section 3.5, Table 5 (UIUC 64, CNNaug-SVM row), `table`, `parsed/paper.md`):**
    > | CNNaug-SVM | 93.7 | 84.9 | 91.5 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** The abstract makes a universal claim of consistent superior results in all visual classification tasks, and the paper's own tables falsify that wording even for the strongest reported variant. On CUB-200-2011 (Table 3, same mean-accuracy metric for all rows) CNNaug-SVM scores 61.8 against DPD+CNN at 65.0, a -3.2 point loss; that single counterexample is sufficient against an 'all tasks' claim. UIUC 64 across-category (Table 5) corroborates it: CNNaug-SVM 84.9 versus Sparse Representation 90.2 (-5.3). The plain CNN-SVM also trails MLrep on MIT-67 (58.4 vs 64.0) and the segmentation baseline on Flowers (74.7 vs 80.7). The body is more careful in places (MIT-67 is framed as outperforming a majority, and the conclusion calls the method a strong competitor), but nowhere in the text, captions, footnotes or conclusion is the abstract's universal wording retracted or qualified away, so the ticket stands. It overstates scope rather than overturning the narrower finding that the features are strong on several tasks, hence major as rated.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > we report consistent superior results compared to the highly
    > tuned state-of-the-art systems in all the visual classification
    > tasks on various datasets.
  - **Anchor (Section 3.4, Table 3 (CUB-200-2011 rows), `table`, `parsed/paper.md`):**
    > CNNaug-SVM
    > 
    > 61.8
    > DPD+CNN(DeCaf)+LogReg[10]
    > ✓
    > 65.0
  - **Anchor (Section 3.5, Table 5 (UIUC 64, Sparse Representation row), `table`, `parsed/paper.md`):**
    > | Sparse Representation[44] | 89.6 | 90.2 | - |
  - **Anchor (Section 3.5, Table 5 (UIUC 64, CNNaug-SVM row), `table`, `parsed/paper.md`):**
    > | CNNaug-SVM | 93.7 | 84.9 | 91.5 |
  - **Anchor (Section 3.2.3, Table 2 (MIT-67, MLrep row), `table`, `parsed/paper.md`):**
    > | MLrep[9] | 64.0 |

### [MEDIUM] Section 3.4.2 misdescribes part-information and segmentation use in Tables 3 and 4 (`tkt_2ec54d3e448d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.4.2 introduces Table 3 by saying the first two entries only use bounding-box annotations and the rest use part annotations. Table 3's own Part info column shows the opposite pattern in two places: the second entry, Pose pooling kernel, is marked as using part information (28.2), while the CNN-SVM (53.3) and CNNaug-SVM (61.8) rows further down are marked as not using part information. In the same section, the text says all flower methods except CNN-SVM use segmentation, but Table 4 lists Dense HOG+Coding+Pooling without segmentation at 76.7 (as well as CNNaug-SVM without segmentation at 86.8), and Table 4's caption correctly says segmentation is used 'unless stated otherwise'. The like-for-like point matters for Flowers: the no-segmentation Dense HOG result (76.7) actually beats the no-segmentation CNN-SVM (74.7) by 2.0 points, even though the augmented CNNaug-SVM result (86.8) beats every listed flower baseline. The tables themselves contain the correct flags, so the scores are unaffected; only the written description of who used extra annotations is wrong.

**Evidence Anchors:**
- **Location:** Section 3.4.2, Results (text introducing Table 3) (`text`, file `parsed/paper.md`)
> The first two entries of the table represent the methods
> which only use bounding box annotations. The rest of baselines use part annotations for training and sometimes for
> evaluation as well.
- **Location:** Section 3.4, Table 3 (CUB-200-2011, Part info column) (`table`, file `parsed/paper.md`)
> Sift+Color+SVM[45]
> 
> 17.3
> Pose pooling kernel[49]
> ✓
> 28.2
> RF[47]
> ✓
> 19.2
> DPD[50]
> ✓
> 51.0
> Poof[5]
> ✓
> 56.8
> CNN-SVM
> 
> 53.3
> CNNaug-SVM
> 
> 61.8
> DPD+CNN(DeCaf)+LogReg[10]
> ✓
> 65.0
- **Location:** Section 3.4.2, Results (text introducing Table 4) (`text`, file `parsed/paper.md`)
> All methods, bar the CNN-
> SVM, use the segmentation of the flower from the background. It can be seen that CNN-SVM outperforms all basic
> representations and their multiple kernel combination even
> without using segmentation.
- **Location:** Section 3.4, Table 4 (Flowers, no-segmentation baseline row) (`table`, file `parsed/paper.md`)
> | Dense HOG+Coding+Pooling[2] w/o seg | 76.7 |
- **Location:** Section 3.4, Table 4 (Flowers, CNN-SVM row) (`table`, file `parsed/paper.md`)
> | CNN-SVM w/o seg | 74.7 |
- **Location:** Section 3.4, Table 4 caption (`table`, file `parsed/paper.md`)
> Table 4: Results on the Oxford 102 Flowers dataset. All the methods
> use segmentation to subtract the flowers from background unless stated
> otherwise.

**Math / Logic Trace:**

Step 1 (CUB): Hardcode Table 3's Part info flags in table order: Sift+Color+SVM = no part information, Pose pooling kernel = part information, RF = part, DPD = part, Poof = part, CNN-SVM = no part, CNNaug-SVM = no part, DPD+CNN = part. Step 2: The text claim 'first two entries only use bounding box annotations' predicts flags [False, False] for the first two entries, but the table gives [False, True]; and 'the rest use part annotations' predicts no False flags after the first two, but CNN-SVM and CNNaug-SVM are False. Both halves of the sentence are therefore contradicted by the table it introduces. Step 3 (Flowers): The text claim 'all methods, bar CNN-SVM, use segmentation' predicts no other 'w/o seg' rows, but Table 4 lists Dense HOG+Coding+Pooling w/o seg (76.7) and CNNaug-SVM w/o seg (86.8); Table 4's own caption ('unless stated otherwise') agrees with the rows, not with the Section 3.4.2 sentence. Step 4 (like-for-like effect): 76.7 - 74.7 = +2.0 points for the no-segmentation Dense HOG baseline over the no-segmentation CNN-SVM, so the unaugmented CNN method is not the best no-segmentation method in its own table. Step 5: Because Table 3's flag column and Table 4's row labels remain readable and correct, the underlying scores stand; the error is confined to the prose description of the comparison, hence minor.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.4.2 introduces Table 3 by saying the first two entries only use bounding-box annotations and the rest use part annotations. Table 3's own Part info column shows the opposite pattern in two places: the second entry, Pose pooling kernel, is marked as using part information (28.2), while the CNN-SVM (53.3) and CNNaug-SVM (61.8) rows further down are marked as not using part information. In the same section, the text says all flower methods except CNN-SVM use segmentation, but Table 4 lists Dense HOG+Coding+Pooling without segmentation at 76.7 (as well as CNNaug-SVM without segmentation at 86.8), and Table 4's caption correctly says segmentation is used 'unless stated otherwise'. The like-for-like point matters for Flowers: the no-segmentation Dense HOG result (76.7) actually beats the no-segmentation CNN-SVM (74.7) by 2.0 points, even though the augmented CNNaug-SVM result (86.8) beats every listed flower baseline. The tables themselves contain the correct flags, so the scores are unaffected; only the written description of who used extra annotations is wrong.
  - **Anchor (Section 3.4.2, Results (text introducing Table 3), `text`, `parsed/paper.md`):**
    > The first two entries of the table represent the methods
    > which only use bounding box annotations. The rest of baselines use part annotations for training and sometimes for
    > evaluation as well.
  - **Anchor (Section 3.4, Table 3 (CUB-200-2011, Part info column), `table`, `parsed/paper.md`):**
    > Sift+Color+SVM[45]
    > 
    > 17.3
    > Pose pooling kernel[49]
    > ✓
    > 28.2
    > RF[47]
    > ✓
    > 19.2
    > DPD[50]
    > ✓
    > 51.0
    > Poof[5]
    > ✓
    > 56.8
    > CNN-SVM
    > 
    > 53.3
    > CNNaug-SVM
    > 
    > 61.8
    > DPD+CNN(DeCaf)+LogReg[10]
    > ✓
    > 65.0
  - **Anchor (Section 3.4.2, Results (text introducing Table 4), `text`, `parsed/paper.md`):**
    > All methods, bar the CNN-
    > SVM, use the segmentation of the flower from the background. It can be seen that CNN-SVM outperforms all basic
    > representations and their multiple kernel combination even
    > without using segmentation.
  - **Anchor (Section 3.4, Table 4 (Flowers, no-segmentation baseline row), `table`, `parsed/paper.md`):**
    > | Dense HOG+Coding+Pooling[2] w/o seg | 76.7 |
  - **Anchor (Section 3.4, Table 4 (Flowers, CNN-SVM row), `table`, `parsed/paper.md`):**
    > | CNN-SVM w/o seg | 74.7 |
  - **Anchor (Section 3.4, Table 4 caption, `table`, `parsed/paper.md`):**
    > Table 4: Results on the Oxford 102 Flowers dataset. All the methods
    > use segmentation to subtract the flowers from background unless stated
    > otherwise.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Both halves of the ticket verify against the tables the prose introduces. (1) CUB: Section 3.4.2 says the first two Table 3 entries only use bounding-box annotations, but the Part info column marks the second entry, Pose pooling kernel (28.2), with a tick for part information, while CNN-SVM (53.3) and CNNaug-SVM (61.8) further down are marked with the no-part symbol. Even a charitable reading of 'the rest of baselines' as excluding the authors' own rows cannot rescue the 'first two entries' clause. (2) Flowers: the text says all methods bar CNN-SVM use segmentation, but Table 4 lists Dense HOG+Coding+Pooling w/o seg at 76.7 (and CNNaug-SVM w/o seg at 86.8); Table 4's own caption ('unless stated otherwise') agrees with the rows, not with the sentence. The like-for-like consequence is real: the no-segmentation Dense HOG baseline beats no-segmentation CNN-SVM by 76.7 - 74.7 = +2.0 points. The tables' flags and scores themselves are readable and stand, so the flaw is confined to the prose description, hence minor as rated. No footnote, caption or later discussion corrects these sentences.
  - **Anchor (Section 3.4.2, Results (text introducing Table 3), `text`, `parsed/paper.md`):**
    > The first two entries of the table represent the methods
    > which only use bounding box annotations. The rest of baselines use part annotations for training and sometimes for
    > evaluation as well.
  - **Anchor (Section 3.4, Table 3 (CUB-200-2011, Part info column), `table`, `parsed/paper.md`):**
    > Sift+Color+SVM[45]
    > 
    > 17.3
    > Pose pooling kernel[49]
    > ✓
    > 28.2
    > RF[47]
    > ✓
    > 19.2
    > DPD[50]
    > ✓
    > 51.0
    > Poof[5]
    > ✓
    > 56.8
    > CNN-SVM
    > 
    > 53.3
    > CNNaug-SVM
    > 
    > 61.8
    > DPD+CNN(DeCaf)+LogReg[10]
    > ✓
    > 65.0
  - **Anchor (Section 3.4.2, Results (text introducing Table 4), `text`, `parsed/paper.md`):**
    > All methods, bar the CNN-
    > SVM, use the segmentation of the flower from the background. It can be seen that CNN-SVM outperforms all basic
    > representations and their multiple kernel combination even
    > without using segmentation.
  - **Anchor (Section 3.4, Table 4 (Flowers, no-segmentation baseline row), `table`, `parsed/paper.md`):**
    > | Dense HOG+Coding+Pooling[2] w/o seg | 76.7 |
  - **Anchor (Section 3.4, Table 4 (Flowers, CNN-SVM row), `table`, `parsed/paper.md`):**
    > | CNN-SVM w/o seg | 74.7 |
  - **Anchor (Section 3.4, Table 4 caption, `table`, `parsed/paper.md`):**
    > Table 4: Results on the Oxford 102 Flowers dataset. All the methods
    > use segmentation to subtract the flowers from background unless stated
    > otherwise.

### [MEDIUM] CNNaug-SVM bundles training expansion, power transform and solver switch with no isolating comparison (`tkt_5aad84378c75`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper compares a plain method, CNN-SVM (a 4096-dimensional feature vector with a linear SVM), against CNNaug-SVM, and frames the improvement as the effect of augmentation: the abstract says the representations are further modified using simple augmentation techniques such as jittering, and Figure 1 labels the stronger system 'CNN off-the-shelf + augmentation'. But Sections 3.1 and 3.6 show CNNaug-SVM changes at least two substantive things at once relative to CNN-SVM: the training set is expanded to 16 representations per sample (original image, five crops, two rotations and their mirrors), and every feature dimension is raised to the power of 2 by a signed component-wise power transform, which is a nonlinear change of representation rather than extra training images. The implementation also switches from libsvm with precomputed linear kernels for CNN-SVM to the liblinear primal solver for CNNaug-SVM, and Section 3.6 describes summing responses over multiple test-time representations without reporting a separate comparison for that choice. No table or experiment switches these changes one at a time, so the gains over CNN-SVM (for example +3.3 mAP on VOC 2007, +10.6 accuracy points on MIT-67 and +12.1 on Flowers) cannot be credited to augmentation or jittering alone. The bundled pipeline's scores may well be accurate; it is the attribution of the gain that the reported comparisons cannot identify.

**Evidence Anchors:**
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> The representations are further modified
> using simple augmentation techniques e.g. jittering.
- **Location:** Section 3.1, Method (`text`, file `parsed/paper.md`)
> We further augment the training set by adding
> cropped and rotated samples and doing componentwise power transform and report separate results (CN-
> Naug+SVM).
- **Location:** Section 3.6, Implementation Details (`text`, file `parsed/paper.md`)
> We have used precomputed linear kernels with libsvm for
> the CNN-SVM experiments and liblinear for the CNNaug-
> SVM with the primal solver (#samples ≫#dim). Data augmentation is done by making 16 representations for each
> sample (original image, 5 crops, 2 rotation and their mirrors).
- **Location:** Section 3.6, Implementation Details (`text`, file `parsed/paper.md`)
> CNNaug-SVM we use signed component-wise power transform by raising each dimension to the power of 2.

**Math / Logic Trace:**

Step 1: Define the plain condition from Section 3.1: L2-normalized 4096-dimensional feature + linear SVM (CNN-SVM). Step 2: Section 3.1 defines the CNNaug condition as training-set augmentation (cropped and rotated samples) PLUS component-wise power transform in the same bullet, and Section 3.6 specifies 16 representations per training sample and, in the same paragraph, raising each dimension to the power of 2 for CNNaug-SVM. A linear SVM on squared coordinates is a different decision rule from a linear SVM on the original coordinates, so this is a representation change, not merely more data. Step 3: Section 3.6 also switches the solver implementation between the two conditions (libsvm precomputed kernels for CNN-SVM; liblinear primal for CNNaug-SVM). The paper gives a practical reason (the augmented condition has many more samples than dimensions), so the switch is disclosed, but no equivalence check or ablation is reported. Step 4: The reported tables contain only the two bundled conditions. With two or more simultaneous changes and no one-change-at-a-time row, the data are consistent with the gain coming from training expansion, from the power transform, from their interaction, or from implementation details; the +3.3 (VOC), +10.6 (MIT-67), +8.5 (CUB), +12.1 (Flowers) and +2.2 (H3D) bundled gains therefore cannot be attributed to augmentation/jittering as the abstract and Figure 1 framing suggests. Step 5: This weakens the mechanistic attribution, not the existence of the bundled pipeline's higher scores, hence major rather than critical.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper compares a plain method, CNN-SVM (a 4096-dimensional feature vector with a linear SVM), against CNNaug-SVM, and frames the improvement as the effect of augmentation: the abstract says the representations are further modified using simple augmentation techniques such as jittering, and Figure 1 labels the stronger system 'CNN off-the-shelf + augmentation'. But Sections 3.1 and 3.6 show CNNaug-SVM changes at least two substantive things at once relative to CNN-SVM: the training set is expanded to 16 representations per sample (original image, five crops, two rotations and their mirrors), and every feature dimension is raised to the power of 2 by a signed component-wise power transform, which is a nonlinear change of representation rather than extra training images. The implementation also switches from libsvm with precomputed linear kernels for CNN-SVM to the liblinear primal solver for CNNaug-SVM, and Section 3.6 describes summing responses over multiple test-time representations without reporting a separate comparison for that choice. No table or experiment switches these changes one at a time, so the gains over CNN-SVM (for example +3.3 mAP on VOC 2007, +10.6 accuracy points on MIT-67 and +12.1 on Flowers) cannot be credited to augmentation or jittering alone. The bundled pipeline's scores may well be accurate; it is the attribution of the gain that the reported comparisons cannot identify.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > The representations are further modified
    > using simple augmentation techniques e.g. jittering.
  - **Anchor (Section 3.1, Method, `text`, `parsed/paper.md`):**
    > We further augment the training set by adding
    > cropped and rotated samples and doing componentwise power transform and report separate results (CN-
    > Naug+SVM).
  - **Anchor (Section 3.6, Implementation Details, `text`, `parsed/paper.md`):**
    > We have used precomputed linear kernels with libsvm for
    > the CNN-SVM experiments and liblinear for the CNNaug-
    > SVM with the primal solver (#samples ≫#dim). Data augmentation is done by making 16 representations for each
    > sample (original image, 5 crops, 2 rotation and their mirrors).
  - **Anchor (Section 3.6, Implementation Details, `text`, `parsed/paper.md`):**
    > CNNaug-SVM we use signed component-wise power transform by raising each dimension to the power of 2.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** The bundling is confirmed by the paper's own method and implementation text, and disclosure does not cure the identification problem the ticket raises. Section 3.1 defines the stronger condition as training-set augmentation (cropped and rotated samples) PLUS a component-wise power transform in the same step, and Section 3.6 specifies 16 representations per training sample, raising each dimension to the power of 2 for CNNaug-SVM, and a solver switch from libsvm precomputed linear kernels (CNN-SVM) to the liblinear primal solver (CNNaug-SVM), with test-time summing over multiple representations described without a separate comparison. A squared-coordinate linear SVM is a different decision rule from a linear SVM on the original coordinates, so the power transform is a substantive representation change, not merely more training images. I searched the full text (methods, results, captions, footnotes, implementation details): no table or experiment switches only the training expansion or only the power transform, so the bundled gains (+3.3 VOC mAP, +10.6 MIT-67, +8.5 CUB, +12.1 Flowers, +2.2 H3D) cannot be credited to augmentation/jittering alone as the abstract and Figure 1 framing ('CNN off-the-shelf + augmentation') suggests. The practical reason given for the solver switch is noted, but no equivalence check is reported. This weakens mechanistic attribution, not the existence of the bundled pipeline's higher scores, hence major as rated.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > The representations are further modified
    > using simple augmentation techniques e.g. jittering.
  - **Anchor (Figure 1, Introduction, `text`, `parsed/paper.md`):**
    > CNN off-the-shelf + augmentation
  - **Anchor (Section 3.1, Method, `text`, `parsed/paper.md`):**
    > We further augment the training set by adding
    > cropped and rotated samples and doing componentwise power transform and report separate results (CN-
    > Naug+SVM).
  - **Anchor (Section 3.6, Implementation Details, `text`, `parsed/paper.md`):**
    > We have used precomputed linear kernels with libsvm for
    > the CNN-SVM experiments and liblinear for the CNNaug-
    > SVM with the primal solver (#samples ≫#dim). Data augmentation is done by making 16 representations for each
    > sample (original image, 5 crops, 2 rotation and their mirrors).
  - **Anchor (Section 3.6, Implementation Details, `text`, `parsed/paper.md`):**
    > CNNaug-SVM we use signed component-wise power transform by raising each dimension to the power of 2.

### [LOW] Table 1 NUS mAP does not match its 20 per-class AP values (`tkt_3542c5d01d97`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Table 1 (Pascal VOC 2007, Section 3.2.2) the NUS row lists 20 per-class AP scores and a reported mAP of 70.5. Averaging the 20 printed per-class scores gives 70.03, which rounds to 70.0, not 70.5. The other four rows in the same table (GHM, AGS, CNN-SVM and CNNaug-SVM) all match their reported mAP after rounding to one decimal place, which isolates the problem to the NUS row. This is a localized arithmetic or transcription inconsistency in a baseline row: correcting it would not change the ranking, because both CNN-SVM (73.9) and CNNaug-SVM (77.2) remain above either 70.5 or the corrected 70.0.

**Evidence Anchors:**
- **Location:** Section 3.2.2, Table 1 (NUS row) (`table`, file `parsed/paper.md`)
> | NUS[39] | 82.5 | 79.6 | 64.8 | 73.4 | 54.2 | 75.0 | 77.5 | 79.2 | 46.2 | 62.7 | 41.4 | 74.6 | 85.0 | 76.8 | 91.1 | 53.9 | 61.0 | 67.5 | 83.6 | 70.6 | 70.5 |

**Math / Logic Trace:**

Step 1: Table 1's mAP column is the mean of the 20 per-class AP columns, as shown by the other rows. Step 2: Sum of the 20 printed NUS AP values = 1400.6; 1400.6 / 20 = 70.03, rounding to 70.0 at one decimal place. Step 3: The printed NUS mAP is 70.5, a difference of 70.03 - 70.5 = -0.47. Step 4: Rounding check: if each printed AP is rounded to the nearest 0.1, the mean of the printed values can differ from the mean of the underlying values by at most 0.05, so a 0.47 gap cannot be explained by rounding. Step 5: The same recomputation matches GHM (64.7), AGS (71.1), CNN-SVM (73.9) and CNNaug-SVM (77.2) after rounding, confirming the inconsistency is specific to the NUS row. The paper does not reveal whether a per-class value or the mAP itself was transcribed incorrectly, and the VOC ranking conclusion is unchanged either way, hence minor.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 1 (Pascal VOC 2007, Section 3.2.2) the NUS row lists 20 per-class AP scores and a reported mAP of 70.5. Averaging the 20 printed per-class scores gives 70.03, which rounds to 70.0, not 70.5. The other four rows in the same table (GHM, AGS, CNN-SVM and CNNaug-SVM) all match their reported mAP after rounding to one decimal place, which isolates the problem to the NUS row. This is a localized arithmetic or transcription inconsistency in a baseline row: correcting it would not change the ranking, because both CNN-SVM (73.9) and CNNaug-SVM (77.2) remain above either 70.5 or the corrected 70.0.
  - **Anchor (Section 3.2.2, Table 1 (NUS row), `table`, `parsed/paper.md`):**
    > | NUS[39] | 82.5 | 79.6 | 64.8 | 73.4 | 54.2 | 75.0 | 77.5 | 79.2 | 46.2 | 62.7 | 41.4 | 74.6 | 85.0 | 76.8 | 91.1 | 53.9 | 61.0 | 67.5 | 83.6 | 70.6 | 70.5 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed Table 1 from the 20 printed per-class AP values in the NUS row: sum = 1400.6, mean = 70.03, which rounds to 70.0 at one decimal place, not the printed 70.5 (difference -0.47). The same recomputation matches the other four rows after rounding (GHM 64.675 -> 64.7, AGS 71.12 -> 71.1, CNN-SVM 73.87 -> 73.9, CNNaug-SVM 77.19 -> 77.2), and rounding of the printed APs to 0.1 can move a 20-class mean by at most 0.05, so the gap cannot be explained by rounding. I checked the Table 1 caption, Section 3.2.2 text, footnotes and implementation details: nothing states a different weighting or denominator for NUS, so there is no valid defence. The error is confined to this baseline row: both CNN-SVM (73.9) and CNNaug-SVM (77.2) remain above either 70.5 or the corrected 70.0, so the ranking conclusion is unchanged and the impact is minor, as the ticket states.
  - **Anchor (Section 3.2.2, Table 1 (NUS row), `table`, `parsed/paper.md`):**
    > | NUS[39] | 82.5 | 79.6 | 64.8 | 73.4 | 54.2 | 75.0 | 77.5 | 79.2 | 46.2 | 62.7 | 41.4 | 74.6 | 85.0 | 76.8 | 91.1 | 53.9 | 61.0 | 67.5 | 83.6 | 70.6 | 70.5 |


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 1)

Preserved for precision auditing, false-positive analysis, and prompt tuning.

<details>
<summary>Expand 1 withdrawn ticket(s)</summary>

### [LOW] Table 7 includes sizes above 64k despite the 'only low memory footprint' framing (`tkt_f9d340a79bb2`)

- **Verdict:** `WITHDRAWN`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 4.3 emphasizes that only results on low-memory-footprint methods were reported, and the Table 7 caption gives 64k as the reduced footprint size achieved by ASMK+MA and Fine vocab. Table 7 itself, however, lists BoW at 200k and the authors' spatial-search variant CNN-ss at up to 120k, both well above that 64k size. This is a localized inconsistency in how the comparison set is described. It does not change the headline ranking, because the proposed CNNaug-ss row is at most 15k, BoW scores below CNNaug-ss on every dataset where both are reported, and CNN-ss also scores below CNNaug-ss throughout. The issue therefore weakens the precision of the low-memory framing rather than the retrieval scores themselves.

**Evidence Anchors:**
- **Location:** Section 4.3, Results (`text`, file `parsed/paper.md`)
> It should be emphasized that we only reported the results on
- **Location:** Section 4.3, Results (`text`, file `parsed/paper.md`)
> low memory footprint methods.
- **Location:** Section 4.3, Table 7 caption (`text`, file `parsed/paper.md`)
> [26] use in order of million codebooks but with various tricks including binarization they reduce the memory foot print to 64k.
- **Location:** Section 4.3, Table 7 (`table`, file `parsed/paper.md`)
> | BoW | 200k | 36.4[20] | 46.0[35] | 8.1[3] | 54.0[4] | 70.3[20] |
- **Location:** Section 4.3, Table 7 (`table`, file `parsed/paper.md`)
> | CNN-ss | 32-120k | 55.6 | 69.7 | 31.1 | 76.9 | 86.9 |
- **Location:** Section 4.3, Table 7 (`table`, file `parsed/paper.md`)
> | CNNaug-ss | 4-15k | 68.0 | 79.5 | 42.3 | 84.3 | 91.1 |

**Math / Logic Trace:**

Step 1: Section 4.3 states only low-memory-footprint results were reported. Step 2: The Table 7 caption presents 64k as the reduced footprint size for ASMK+MA and Fine vocab. Step 3: Table 7 lists BoW at 200k and CNN-ss at 32-120k. Step 4: 200000/64000=3.125 and 120000/64000=1.875, so both entries exceed the 64k reduced-footprint size highlighted in the caption, while CNNaug-ss at 15000/64000=0.234 of that size does not. Step 5: Because BoW and CNN-ss score below CNNaug-ss wherever both are reported, correcting the description would not change the Oxford5k ranking in the first ticket; the effect is confined to the accuracy of the low-memory description, hence minor.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 4.3 emphasizes that only results on low-memory-footprint methods were reported, and the Table 7 caption gives 64k as the reduced footprint size achieved by ASMK+MA and Fine vocab. Table 7 itself, however, lists BoW at 200k and the authors' spatial-search variant CNN-ss at up to 120k, both well above that 64k size. This is a localized inconsistency in how the comparison set is described. It does not change the headline ranking, because the proposed CNNaug-ss row is at most 15k, BoW scores below CNNaug-ss on every dataset where both are reported, and CNN-ss also scores below CNNaug-ss throughout. The issue therefore weakens the precision of the low-memory framing rather than the retrieval scores themselves.
  - **Anchor (Section 4.3, Results, `text`, `parsed/paper.md`):**
    > It should be emphasized that we only reported the results on
  - **Anchor (Section 4.3, Results, `text`, `parsed/paper.md`):**
    > low memory footprint methods.
  - **Anchor (Section 4.3, Table 7 caption, `text`, `parsed/paper.md`):**
    > [26] use in order of million codebooks but with various tricks including binarization they reduce the memory foot print to 64k.
  - **Anchor (Section 4.3, Table 7, `table`, `parsed/paper.md`):**
    > | BoW | 200k | 36.4[20] | 46.0[35] | 8.1[3] | 54.0[4] | 70.3[20] |
  - **Anchor (Section 4.3, Table 7, `table`, `parsed/paper.md`):**
    > | CNN-ss | 32-120k | 55.6 | 69.7 | 31.1 | 76.9 | 86.9 |
  - **Anchor (Section 4.3, Table 7, `table`, `parsed/paper.md`):**
    > | CNNaug-ss | 4-15k | 68.0 | 79.5 | 42.3 | 84.3 | 91.1 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** Challenged as overstated under the strict consensus standard. The ticket treats 64k as a universal maximum size for a low-memory method, but the paper never defines such a cap. The caption sentence is specifically about ASMK+MA and Fine vocab using tricks including binarization to reduce million-codebook representations to 64k; it does not state that every low-memory method must be at most 64k. Section 4 instead states the selection criterion as reporting results on representations with a relevant order of dimensions. A full-text check of Section 4, Table 7, the conclusion, and footnotes found no 64k threshold definition. The Dim column also mixes binarized dimensions for some methods with ordinary feature dimensions for others, so the ticket equates unlike units as if they were a single stated memory budget. In addition, CNN-ss is the authors' own spatial-search variant, shown as a range beginning at 32k, rather than an external baseline selected by the Section 4.3 sentence. BoW at 200k and CNN-ss at up to 120k are larger than 64k, but they are of the same order of magnitude (10^5) as 64k under the paper's stated relevant-order criterion. The authors' wording is loose, yet the ticket's ratios prove only that those entries exceed the reduced size reported for two specific methods, not that they violate a stated low-memory definition. The ticket itself notes that the rankings are unchanged. The claimed inconsistency is therefore not independently verified as a flaw.
  - **Anchor (Section 4, Visual Instance Retrieval, `text`, `parsed/paper.md`):**
    > we only report results on representations with
  - **Anchor (Section 4, Visual Instance Retrieval, `text`, `parsed/paper.md`):**
    > relevant order of dimensions and exclude post-processing
  - **Anchor (Section 4.3, Table 7 caption, `text`, `parsed/paper.md`):**
    > [26] use in order of million codebooks but with various tricks including binarization they reduce the memory foot print to 64k.
  - **Anchor (Section 4.3, Results, `text`, `parsed/paper.md`):**
    > It should be emphasized that we only reported the results on
  - **Anchor (Section 4.3, Table 7 caption, `text`, `parsed/paper.md`):**
    > All the methods except the CNN have their representation trained on datasets similar to those they report the results on.
  - **Anchor (Section 4.3, Results, `text`, `parsed/paper.md`):**
    > Spatial search is only used for the
  - **Anchor (Section 4.3, Table 7, `table`, `parsed/paper.md`):**
    > | BoW | 200k | 36.4[20] | 46.0[35] | 8.1[3] | 54.0[4] | 70.3[20] |
  - **Anchor (Section 4.3, Table 7, `table`, `parsed/paper.md`):**
    > | CNN-ss | 32-120k | 55.6 | 69.7 | 31.1 | 76.9 | 86.9 |
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `WITHDRAWN`
  - **Rationale:** WITHDRAWN because the Meta-Reviewer's cited anchors genuinely invalidate the Round 1 framing. My original ticket treated the 64k figure in the Table 7 caption as a universal maximum for a low-memory method, but Section 4 states the actual selection criterion differently: 'we only report results on representations with' a 'relevant order of dimensions and exclude post-processing'. The caption's 64k sentence is scoped to two named methods, introduced by 'ASMK+MA [42] and fine-vocab', which 'use in order of million codebooks but with various tricks including binarization they reduce the memory foot print to 64k' — it describes those methods' reduced size after binarization, not a stated cap for every entry. A check of the paper finds no sentence defining low memory footprint as at most 64k, and the Dim column therefore does not state a single common memory budget across binarized and non-binarized representations. The new magnitude check also shows BoW at 200k is 3.125 times 64k and CNN-ss at its 120k maximum is 1.875 times 64k (CNN-ss is shown as a 32-120k range for the authors' own spatial-search variant), so those ratios prove only that they exceed the reduced size reported for ASMK+MA/Fine vocab, not that they violate a stated threshold. The original ratios and table entries are arithmetically correct, but they do not verify the claimed inconsistency under the paper's own criterion; loose wording remains, yet the ticket as stated is overstated and is withdrawn.
  - **Anchor (Section 4, Visual Instance Retrieval, `text`, `parsed/paper.md`):**
    > we only report results on representations with
  - **Anchor (Section 4, Visual Instance Retrieval, `text`, `parsed/paper.md`):**
    > relevant order of dimensions and exclude post-processing
  - **Anchor (Section 4.3, Table 7 caption, `text`, `parsed/paper.md`):**
    > ASMK+MA [42] and fine-vocab
  - **Anchor (Section 4.3, Table 7 caption, `text`, `parsed/paper.md`):**
    > [26] use in order of million codebooks but with various tricks including binarization they reduce the memory foot print to 64k.
  - **Anchor (Section 4.3, Table 7, `table`, `parsed/paper.md`):**
    > | BoW | 200k | 36.4[20] | 46.0[35] | 8.1[3] | 54.0[4] | 70.3[20] |
  - **Anchor (Section 4.3, Table 7, `table`, `parsed/paper.md`):**
    > | CNN-ss | 32-120k | 55.6 | 69.7 | 31.1 | 76.9 | 86.9 |
  - **Verification Command (`analysis`):** `/home/epsilon/Desktop/auto-peer-review/.venv/bin/python -c 'import math; vals=[64000,200000,120000,15000]; print([(v, round(math.log10(v),3), round(v/64000,3)) for v in vals])'` (exit `0` — Standalone hardcoded check (64k caption size, 200k BoW, 120k CNN-ss maximum, 15k CNNaug-ss maximum from Table 7) printed [(64000, 4.806, 1.0), (200000, 5.301, 3.125), (120000, 5.079, 1.875), (15000, 4.176, 0.234)]: BoW and CNN-ss maximum are only 3.125x and 1.875x the 64k caption figure (both within a factor of ten), with no file reads.)

</details>
