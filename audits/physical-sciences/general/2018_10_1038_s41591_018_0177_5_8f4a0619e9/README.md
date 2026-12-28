# Audit Report: Classification and mutation prediction from non–small cell lung cancer histopathology images using deep learning

## Executive Summary

- **Paper ID:** `10_1038_s41591_018_0177_5_8f4a0619e9`
- **Status:** `completed`
- **Authors:** Nicolas Coudray, Paolo Ocampo, Theodore Sakellaropoulos, Navneet Narula, Matija Snuderl, David Fenyö, Andre Luis Moreira, Narges Razavian, Aristotelis Tsirigos
- **Year:** 2018
- **Venue:** Nature Medicine
- **Discipline:** Physical Sciences
- **DOI:** `10.1038/s41591-018-0177-5`
- **PMCID:** `PMC9847512`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Supervised deep convolutional neural network (Inception v3) trained and evaluated on a 70/15/15 slide-level split of TCGA non-small cell lung cancer histopathology whole-slide images (tiled into 512x512 patches), compared against a human pathologist and prior feature-based ML baselines using per-slide aggregated ROC AUC.
- **Generated At:** 2026-12-28 21:48:12 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 4 total (3 passed, 1 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 4 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 4 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Results (lines 127-132); Table 1] (Tables: table_1, table_3): A fully-trained Inception v3 CNN distinguishes normal lung tissue from primary tumor whole-slide images with 96.1% per-tile accuracy and per-slide AUCs of 0.993 (average probability aggregation) and 0.990 (percentage of positively classified tiles), outperforming Yu et al. (~0.85 AUC).
  > 96.1% per tile accuracy.
- **`C2`** [Results (lines 133-149); Table 1; Discussion (lines 240-245)] (Tables: table_1, table_2, table_4): For binary LUAD vs LUSC classification, transfer learning achieves 0.847 AUC, full training achieves 0.950 (average probability) and 0.947 (percentage of positively classified tiles), and filtering out tiles predicted as normal increases AUCs to 0.952 and 0.949, slightly outperforming a specialist pathologist (22/26 or 85% of specialist errors corrected).
  > those incorrectly classified by the specialist were properly classified
- **`C3`** [Abstract; Results (lines 173-177); Table 1 (parsed as table_2)] (Tables: table_2): Direct three-class classification (Normal vs LUAD vs LUSC) yields the highest overall performance, with class AUCs of 0.991 (Normal), 0.968 (LUAD), and 0.971 (LUSC), a micro-average AUC of 0.971, and a macro-average AUC of 0.978.
  > all the AUCs improved to at least 0.968
- **`C4`** [Abstract; Results (lines 205-211); Table 1 (parsed as table_2); Methods (lines 366-384)] (Tables: table_2): A multi-output Inception v3 network predicts mutations in six of the ten most commonly mutated LUAD genes (STK11, EGFR, SETBP1, TP53, FAT1, KRAS) from pathology slides with AUCs ranging from 0.733 to 0.856 on 62 held-out test slides (~44,000 tiles).
  > between 0.733 and 0.856
- **`C5`** [Results (lines 107-108); Methods (lines 307-335); Tables 2 and 3 (parsed as table_3 and table_4)] (Tables: table_3, table_4): The dataset comprises 1,634 TCGA whole-slide images (459 normal, 1,175 or 1,176 primary tumor: 567 LUAD and 608 LUSC) yielding 987,931 tiles split into training (70%), validation (15%), and testing (15%) sets at the slide level.
  > We used 1634 whole-slide images from the Genomic

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 4)

### [MEDIUM] Whole-slide image counts conflict across Results, Methods, Table 2, and Table 3 (`tkt_69bb805d54ba`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `sample_size_drift`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The reported number of whole-slide images is inconsistent across four locations: (1) Results states 1,634 total slides comprising 1,176 tumor and 459 normal, which actually sum to 1,635; (2) Methods states 459 normal and 1,175 tumor (567 LUAD + 608 LUSC = 1,175, total 1,634); (3) Table 2 sums to 459 normal and 1,186 primary tumor slides (total 1,645, 11 higher than claimed); and (4) Table 3 sums to 567 LUAD and 609 LUSC slides (total 1,176, 10 fewer than Table 2's 1,186 primary tumor slides). Meanwhile, tile counts in Tables 2 and 3 match identically in every split and sum to the stated 987,931 tiles.

**Evidence Anchors:**
- **Location:** Results (line 108) (`text`)
> 1176 tumor tissues and 459 normal (Figure 1a).
- **Location:** Methods (line 307) (`text`)
> Dataset of 1,634 whole-slide images
- **Location:** Table 2 (p. 17) (`table`)
> Primary tumor 556,449 / 825 121,094 / 181 121,059 / 180
- **Location:** Table 3 (p. 18) (`table`)
> LUSC 300,474 / 422 65,373 / 96 65,849 / 91

**Math / Logic Trace:**

Results: 1,176 + 459 = 1,635 != 1,634. Methods: 459 + 1,175 = 1,634; 567 + 608 = 1,175; 2,167 - 533 = 1,634. Table 2 slides: Normal = 332+53+74 = 459; Primary tumor = 825+181+180 = 1,186; total = 1,645. Table 3 slides: LUAD = 403+85+79 = 567; LUSC = 422+96+91 = 609; total = 1,176. Table 2 vs Table 3 tumor slide discrepancy = 1,186 - 1,176 = 10 slides, yet tile sums match identically in train (255,975+300,474=556,449), validation (55,721+65,373=121,094), and test (55,210+65,849=121,059) splits (grand total 987,931).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The reported number of whole-slide images is inconsistent across four locations: (1) Results states 1,634 total slides comprising 1,176 tumor and 459 normal, which actually sum to 1,635; (2) Methods states 459 normal and 1,175 tumor (567 LUAD + 608 LUSC = 1,175, total 1,634); (3) Table 2 sums to 459 normal and 1,186 primary tumor slides (total 1,645, 11 higher than claimed); and (4) Table 3 sums to 567 LUAD and 609 LUSC slides (total 1,176, 10 fewer than Table 2's 1,186 primary tumor slides). Meanwhile, tile counts in Tables 2 and 3 match identically in every split and sum to the stated 987,931 tiles.
  - **Anchor (Results (line 108), `text`):**
    > 1176 tumor tissues and 459 normal (Figure 1a).
  - **Anchor (Methods (line 307), `text`):**
    > Dataset of 1,634 whole-slide images
  - **Anchor (Table 2 (p. 17), `table`):**
    > Primary tumor 556,449 / 825 121,094 / 181 121,059 / 180
  - **Anchor (Table 3 (p. 18), `table`):**
    > LUSC 300,474 / 422 65,373 / 96 65,849 / 91
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified all four conflicting slide counts: Results sums to 1,635 vs stated 1,634; Methods states 459 + 1,175 = 1,634 (567 + 608 = 1,175); Table 2 sums to 459 normal + 1,186 primary tumor = 1,645; Table 3 sums to 567 LUAD + 609 LUSC = 1,176. No footnote or Methods note explains the 10-slide discrepancy between Table 2 and Table 3 tumor counts while tile counts match identically across every split (total 987,931). Confirmed as a genuine sample-size reporting inconsistency.
  - **Anchor (Table 2 (p. 17), `table`):**
    > Primary tumor 556,449 / 825 121,094 / 181 121,059 / 180
  - **Anchor (Table 3 (p. 18), `table`):**
    > LUSC 300,474 / 422 65,373 / 96 65,849 / 91

### [MEDIUM] Mutation test-set selection on ≥1 mutation and slide-only (not patient-level) split disclosure (`tkt_14c9db0218dd`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Methods states that gene-mutation test evaluation aggregates predictions only over the 62 test slides where 'at least one of these mutations is present', which excludes all-wild-type slides from the held-out evaluation and introduces selection bias into the per-gene ROC AUC estimates (since a slide lacking all 10 mutations is negative for every gene). Additionally, Methods specifies only slide-level separation ('The tiles associated with a given slide were not separated') without confirming patient-level separation, which in TCGA (where multiple slides can originate from the same patient) risks train/test data leakage.

**Evidence Anchors:**
- **Location:** Methods (line 378) (`text`)
> aggregation on the 62 test-slides where at least one of these mutations
- **Location:** Methods (line 334) (`text`)
> The tiles associated with a given slide were not separated but associated as a whole to

**Math / Logic Trace:**

Conditioning the test cohort on having >=1 of the 10 target mutations systematically removes double/decuple wild-type slides (which serve as true-negative controls for every single binary mutation classifier) and alters the negative-class distribution compared to the unfiltered population. Separately, slide-level rather than patient-level splitting does not rule out shared patient identity across train, validation, and test sets in TCGA whole-slide repositories.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Methods states that gene-mutation test evaluation aggregates predictions only over the 62 test slides where 'at least one of these mutations is present', which excludes all-wild-type slides from the held-out evaluation and introduces selection bias into the per-gene ROC AUC estimates (since a slide lacking all 10 mutations is negative for every gene). Additionally, Methods specifies only slide-level separation ('The tiles associated with a given slide were not separated') without confirming patient-level separation, which in TCGA (where multiple slides can originate from the same patient) risks train/test data leakage.
  - **Anchor (Methods (line 378), `text`):**
    > aggregation on the 62 test-slides where at least one of these mutations
  - **Anchor (Methods (line 334), `text`):**
    > The tiles associated with a given slide were not separated but associated as a whole to
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in Methods: test evaluation for mutation prediction aggregates only over 'the 62 test-slides where at least one of these mutations is present' (excluding 17 of the 79 LUAD test slides from Table 3, or 21.5%, without distinguishing missing sequencing from all-wild-type slides). Separately, Methods states only slide-level grouping without documenting patient-level separation, which in TCGA risks multi-slide patient leakage between splits. Confirmed as a substantive methodological/reporting flaw.
  - **Anchor (Methods (line 378), `text`):**
    > aggregation on the 62 test-slides where at least one of these mutations
  - **Anchor (Methods (line 334), `text`):**
    > The tiles associated with a given slide were not separated but associated as a whole to

### [LOW] Reported 3-class macro-average AUC (0.978) cannot be obtained from the three class AUCs (`tkt_c64194483ada`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Table 1 (page 10), the direct 3-class classifier reports class AUCs of 0.991 (Normal), 0.968 (LUAD), and 0.971 (LUSC) alongside a macro-average AUC of 0.978. The unweighted mean of the three class AUCs is 0.976667 (rounds to 0.977). Even if each reported class AUC were rounded down by the maximum 0.0005, the macro-average could be at most 0.977167, which is strictly below 0.9775 and therefore cannot round to 0.978.

**Evidence Anchors:**
- **Location:** Table 1 (p. 10) (`table`)
> Normal 0.991 NA
- **Location:** Table 1 (p. 10) (`table`)
> LUAD 0.968 NA
- **Location:** Table 1 (p. 10) (`table`)
> LUSC 0.971 NA
- **Location:** Table 1 (p. 10) (`table`)
> Macro-average 0.978 NA

**Math / Logic Trace:**

Macro-average AUC = (0.991 + 0.968 + 0.971) / 3 = 2.930 / 3 = 0.976667 -> 0.977. Rounding interval for each reported class AUC is ±0.0005, so macro-average lies in [0.976167, 0.977167]. The rounding interval for a reported value of 0.978 is [0.9775, 0.9785]. These intervals are disjoint by 0.000333.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 1 (page 10), the direct 3-class classifier reports class AUCs of 0.991 (Normal), 0.968 (LUAD), and 0.971 (LUSC) alongside a macro-average AUC of 0.978. The unweighted mean of the three class AUCs is 0.976667 (rounds to 0.977). Even if each reported class AUC were rounded down by the maximum 0.0005, the macro-average could be at most 0.977167, which is strictly below 0.9775 and therefore cannot round to 0.978.
  - **Anchor (Table 1 (p. 10), `table`):**
    > Normal 0.991 NA
  - **Anchor (Table 1 (p. 10), `table`):**
    > LUAD 0.968 NA
  - **Anchor (Table 1 (p. 10), `table`):**
    > LUSC 0.971 NA
  - **Anchor (Table 1 (p. 10), `table`):**
    > Macro-average 0.978 NA
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified: (0.991 + 0.968 + 0.971) / 3 = 0.976667 (rounds to 0.977), and even under worst-case rounding of each class AUC down by 0.0005 the maximum possible macro-average is 0.977167, which cannot round to 0.978. Sample-size weighting by test-set slides (74 Normal, 79 LUAD, 91 LUSC) gives an even lower 0.9761. No footnote or Methods text explains an alternative weighting or formula. Confirmed as a genuine minor table-arithmetic discrepancy.
  - **Anchor (Table 1 (p. 10), `table`):**
    > Macro-average 0.978 NA

### [LOW] Text/table reporting contradictions: swapped AUC order, 0.74 mutation threshold, and inverted RGB filter (`tkt_4c90f028abfc`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Three localized reporting contradictions appear in the text: (1) Results states AUCs of '0.990 and 0.993 (Table 1) respectively' after naming average probability first and percentage of positively classified tiles second, whereas Table 1 lists 0.993 for average probability and 0.990 for percentage; (2) the Results subheading states 'Whole-slide images can predict 6 mutations with an AUC above 0.74', whereas Table 1 reports KRAS at 0.733 (average probability) and 0.716 (percentage), leaving only 5 mutations above 0.74; and (3) Methods describes background tile removal as tiles where 'all the values are below 220 in the RGB color space', which inverts the inequality for white/bright background (>220) and would remove stained tissue instead.

**Evidence Anchors:**
- **Location:** Results (line 131) (`text`)
> Under the Curve (AUC) of 0.990 and 0.993 (Table 1) respectively
- **Location:** Results (line 205) (`text`)
> Whole-slide images can predict 6 mutations with an AUC above 0.74
- **Location:** Methods (line 321) (`text`)
> where all the values are below 220 in the RGB color space

**Math / Logic Trace:**

1) Table 1 row (a): average probability = 0.993, percentage positive = 0.990 (reversed in Results line 131). 2) Six highlighted mutations: STK11 (0.856/0.842), EGFR (0.826/0.782), SETBP1 (0.775/0.752), TP53 (0.760/0.754), FAT1 (0.750/0.750), KRAS (0.733/0.716). Count > 0.74 is 5, not 6. 3) In 8-bit RGB, bright white slide background has values near 255 (>220), whereas dark stained tissue has values <220.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Three localized reporting contradictions appear in the text: (1) Results states AUCs of '0.990 and 0.993 (Table 1) respectively' after naming average probability first and percentage of positively classified tiles second, whereas Table 1 lists 0.993 for average probability and 0.990 for percentage; (2) the Results subheading states 'Whole-slide images can predict 6 mutations with an AUC above 0.74', whereas Table 1 reports KRAS at 0.733 (average probability) and 0.716 (percentage), leaving only 5 mutations above 0.74; and (3) Methods describes background tile removal as tiles where 'all the values are below 220 in the RGB color space', which inverts the inequality for white/bright background (>220) and would remove stained tissue instead.
  - **Anchor (Results (line 131), `text`):**
    > Under the Curve (AUC) of 0.990 and 0.993 (Table 1) respectively
  - **Anchor (Results (line 205), `text`):**
    > Whole-slide images can predict 6 mutations with an AUC above 0.74
  - **Anchor (Methods (line 321), `text`):**
    > where all the values are below 220 in the RGB color space
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** All three localized reporting contradictions are verbatim in the text and confirmed: (1) Results line 131 reverses 0.990 and 0.993 relative to the order stated in the preceding sentence and Table 1; (2) Results line 205 heading claims 6 mutations with AUC above 0.74 while KRAS is 0.733 (avg prob) and 0.716 (% tiles); (3) Methods line 321 states background pixels have RGB values 'below 220', inverting the inequality for bright white background (>220). Confirmed as minor reporting errors.
  - **Anchor (Results (line 131), `text`):**
    > Under the Curve (AUC) of 0.990 and 0.993 (Table 1) respectively
  - **Anchor (Results (line 205), `text`):**
    > Whole-slide images can predict 6 mutations with an AUC above 0.74
  - **Anchor (Methods (line 321), `text`):**
    > where all the values are below 220 in the RGB color space


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
