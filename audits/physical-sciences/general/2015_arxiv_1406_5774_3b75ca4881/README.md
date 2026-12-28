# Audit Report: arXiv:1406.5774

## Executive Summary

- **Paper ID:** `arxiv_1406_5774_3b75ca4881`
- **Status:** `completed`
- **Authors:** Hossein Azizpour, Ali Sharif Razavian, Josephine Sullivan, Atsuto Maki, Stefan Carlsson
- **Year:** 2015
- **Venue:** IEEE Transactions on Pattern Analysis and Machine Intelligence
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/tpami.2015.2500224`
- **arXiv ID:** `1406.5774`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** Systematic empirical ablation across 17 visual recognition benchmarks evaluating ConvNet transferability factors (network width, depth, early stopping, source task, data density vs diversity, representation layer, spatial pooling, PCA dimensionality reduction, and fine-tuning).
- **Generated At:** 2026-12-28 22:19:23 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 2 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 2 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Introduction and Optimized Results; Table 6] (Tables: table_6): Optimizing ConvNet transferability factors outperforms all published non-ConvNet baselines on 16 of 17 visual recognition tasks (all except Oxford Buildings: 79.0 vs 81.7) and yields up to 47% relative error reduction over the Deep Standard AlexNet FC6 baseline.
  > in 16 out of 17 diverse standard computer vision databases the approach just described, based on a deep ConvNet representation trained with ImageNet and optimal settings of the transferability settings, outperforms all published non-ConvNet based methods
- **`C2`** [Experiments / Increasing training data (source task); Table 3 and Table 5] (Tables: table_3, table_5): Source-task ConvNet representations trained on Places outperform SUN397 across all 8 evaluated target tasks in Table 5 (e.g., MIT 69.3 vs 62.6, VOC07 68.5 vs 57.8, H3D 49.9 vs 45.0, Pet 49.9 vs 45.0).
  > The representation trained from SUN397 (62.6%) works significantly worse than that of the Places dataset (69.3%). The same trend is observed for other datasets
- **`C3`** [Experiments / Source Task; Table 3] (Tables: table_3): Combining ImageNet and Places features (Hybrid or Concat) improves performance on scene-centric tasks while pure ImageNet remains strongest for fine-grained recognition (Pet, CUB, Flower).
  > Source Task: Results on all tasks using representations optimized for different source tasks.
- **`C4`** [Experiments / Fine-tuning; Table 4] (Tables: table_4): Fine-tuning the ConvNet on the target task consistently improves accuracy, with larger proportional gains for tasks further from ImageNet (MIT 65.9->66.3, CUB 62.9->66.4, Flower 90.4->91.4).
  > The gains made by fine-tuning increase as we move further away from the original image-level object classification task.
- **`C5`** [Experiments / Increasing training data (target task); Table 7] (Tables: table_7): Adding out-of-domain fine-grained images (CUB + Pet) to VOC 2007 fine-tuning further boosts PASCAL VOC 2007 object detection mAP for bird (50.0->51.3), cat (60.7->63.0), and dog (56.1->57.2).
  > We show that although there exists a large number of samples for those classes in ImageNet (more than 100,000 dogs) adding around $\sim$3000 dogs from the Oxford Pet dataset helps the detection performance significantly.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [MEDIUM] Table 5 H3D column duplicates Pet values (45.0, 49.9), contradicting Table 3 Places H3D = 68.0 by 18.1 points (`tkt_c382cf22bbe2`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `code_table_mismatch`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Every other shared column between Table 3 (Source Task, Places row) and Table 5 (Additional data, Places row) matches identically (VOC07 68.5, MIT 69.3, UIUC 88.8, Pet 49.9, Flower 82.4, Oxf. 70.0, Scul. 44.2). However, for H3D, Table 3 reports Places = 68.0 while Table 5 reports Places = 49.9 — identical to Pet = 49.9. Likewise, in Table 5's SUN row, H3D = 45.0 is identical to Pet = 45.0. This strongly indicates a copy-paste error overwriting both H3D entries in Table 5 with the Pet column.

**Evidence Anchors:**
- **Location:** Table 3 (`table`, file `parsed/tables/table_3.json`)
> Places | 68.5 | 69.3 | 55.7 | 68.0 | 88.8 | 49.9 | 42.2 | 82.4 | 53.0 | 70.0 | 44.2 | 88.7
- **Location:** Table 5 (`table`, file `parsed/tables/table_5.json`)
> SUN | 57.8 | 62.6 | 45.0 | 86.3 | 45.0 | 75.9 | 64.5 | 39.2
- **Location:** Table 5 (`table`, file `parsed/tables/table_5.json`)
> Places | 68.5 | 69.3 | 49.9 | 88.8 | 49.9 | 82.4 | 70.0 | 44.2

**Math / Logic Trace:**

Comparing Places row across Tables 3 and 5: VOC07 (68.5==68.5), MIT (69.3==69.3), UIUC (88.8==88.8), Pet (49.9==49.9), Flower (82.4==82.4), Oxf. (70.0==70.0), Scul. (44.2==44.2), but H3D differs by -18.1 points (68.0 in Table 3 vs 49.9 in Table 5). In Table 5, both SUN (45.0) and Places (49.9) have H3D == Pet identically.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_t5_h3d_copy.py
```
- **Observed Summary:** Places H3D mismatch: Table 3=68.0 vs Table 5=49.9 (-18.1); Table 5 H3D==Pet for both SUN (45.0) and Places (49.9).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Every other shared column between Table 3 (Source Task, Places row) and Table 5 (Additional data, Places row) matches identically (VOC07 68.5, MIT 69.3, UIUC 88.8, Pet 49.9, Flower 82.4, Oxf. 70.0, Scul. 44.2). However, for H3D, Table 3 reports Places = 68.0 while Table 5 reports Places = 49.9 — identical to Pet = 49.9. Likewise, in Table 5's SUN row, H3D = 45.0 is identical to Pet = 45.0. This strongly indicates a copy-paste error overwriting both H3D entries in Table 5 with the Pet column.
  - **Anchor (Table 3, `table`, `parsed/tables/table_3.json`):**
    > Places | 68.5 | 69.3 | 55.7 | 68.0 | 88.8 | 49.9 | 42.2 | 82.4 | 53.0 | 70.0 | 44.2 | 88.7
  - **Anchor (Table 5, `table`, `parsed/tables/table_5.json`):**
    > SUN | 57.8 | 62.6 | 45.0 | 86.3 | 45.0 | 75.9 | 64.5 | 39.2
  - **Anchor (Table 5, `table`, `parsed/tables/table_5.json`):**
    > Places | 68.5 | 69.3 | 49.9 | 88.8 | 49.9 | 82.4 | 70.0 | 44.2
  - **Verification Command (`analysis`):** `python3 verify_t5_h3d_copy.py` (exit `0` — Places H3D mismatch: Table 3=68.0 vs Table 5=49.9 (-18.1); Table 5 H3D==Pet for both SUN (45.0) and Places (49.9).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 3 and Table 5: all 7 other shared columns for Places match identically, while H3D drops 18.1 points from 68.0 (Table 3) to 49.9 (Table 5) — matching Table 5's Pet column identically for both SUN (45.0) and Places (49.9). Unambiguous copy-paste error in Table 5 H3D; qualitative Places > SUN finding remains unaffected across all other tasks.
  - **Anchor (Table 3, `table`, `parsed/tables/table_3.json`):**
    > Places | 68.5 | 69.3 | 55.7 | 68.0 | 88.8 | 49.9 | 42.2 | 82.4 | 53.0 | 70.0 | 44.2 | 88.7
  - **Anchor (Table 5, `table`, `parsed/tables/table_5.json`):**
    > Places | 68.5 | 69.3 | 49.9 | 88.8 | 49.9 | 82.4 | 70.0 | 44.2
  - **Verification Command (`analysis`):** `python3 verify_t5_h3d_copy.py` (exit `0` — Confirmed: Table 3 Places H3D=68.0 vs Table 5=49.9; Table 5 H3D==Pet for both SUN and Places.)

### [LOW] Table 6 H3D relative error reduction rounds 3.05% up to 4%, plus minor caption discrepancies (`tkt_d6286f003096`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Recomputing all 17 relative error reduction values in Table 6 using (Deep Optimized - Deep Standard) / (100 - Deep Standard) matches 16 of 17 entries within standard integer rounding. The sole exception is H3D: (74.6 - 73.8) / (100 - 73.8) = 0.8 / 26.2 = 3.05%, which rounds to 3% rather than the reported 4%. In addition, Table 2's caption says '15 visual recognition tasks' while the paper evaluates 17, and Table 3's caption lists Places as '3.5M images' while Table 5's caption and the prose list '2.5M images'.

**Evidence Anchors:**
- **Location:** Table 6 (`table`, file `parsed/tables/table_6.json`)
> Err. Reduction | 32% | 18% | 13% | 13% | 10% | 4% | 45% | 12% | 8% | 17% | 18% | 22% | 28% | 47% | 22% | 20% | 31%
- **Location:** Table 6 (`table`, file `parsed/tables/table_6.json`)
> Deep Standard | 71.8 | 64.9 | 49.6 | 91.4 | 90.6 | 73.8 | 78.5 | 62.8 | 90.5 | 69.2 | 58.9 | 77.3 | 86.2 | 93.0 | 73.0 | 81.3 | 53.7
- **Location:** Table 6 (`table`, file `parsed/tables/table_6.json`)
> 80.7 | 71.3 | 56.0 | 92.5 | 91.5 | 74.6 | 88.1 | 67.1 | 91.3 | 74.3 | 66.4 | 82.3 | 90.0 | 96.3 | 79.0 | 85.1 | 67.9

**Math / Logic Trace:**

For H3D: (74.6 - 73.8) / (100 - 73.8) = 0.8 / 26.2 = 0.03053 (3.05%), which rounds to 3%, not 4%. All other 16 columns round correctly to the nearest integer percent.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_t6_err_reduction.py
```
- **Observed Summary:** H3D: (74.6-73.8)/(100-73.8)=3.05% (reported 4%); max error reduction 47% (UKB).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Recomputing all 17 relative error reduction values in Table 6 using (Deep Optimized - Deep Standard) / (100 - Deep Standard) matches 16 of 17 entries within standard integer rounding. The sole exception is H3D: (74.6 - 73.8) / (100 - 73.8) = 0.8 / 26.2 = 3.05%, which rounds to 3% rather than the reported 4%. In addition, Table 2's caption says '15 visual recognition tasks' while the paper evaluates 17, and Table 3's caption lists Places as '3.5M images' while Table 5's caption and the prose list '2.5M images'.
  - **Anchor (Table 6, `table`, `parsed/tables/table_6.json`):**
    > Err. Reduction | 32% | 18% | 13% | 13% | 10% | 4% | 45% | 12% | 8% | 17% | 18% | 22% | 28% | 47% | 22% | 20% | 31%
  - **Anchor (Table 6, `table`, `parsed/tables/table_6.json`):**
    > Deep Standard | 71.8 | 64.9 | 49.6 | 91.4 | 90.6 | 73.8 | 78.5 | 62.8 | 90.5 | 69.2 | 58.9 | 77.3 | 86.2 | 93.0 | 73.0 | 81.3 | 53.7
  - **Anchor (Table 6, `table`, `parsed/tables/table_6.json`):**
    > 80.7 | 71.3 | 56.0 | 92.5 | 91.5 | 74.6 | 88.1 | 67.1 | 91.3 | 74.3 | 66.4 | 82.3 | 90.0 | 96.3 | 79.0 | 85.1 | 67.9
  - **Verification Command (`analysis`):** `python3 verify_t6_err_reduction.py` (exit `0` — H3D: (74.6-73.8)/(100-73.8)=3.05% (reported 4%); max error reduction 47% (UKB).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified: (74.6 - 73.8) / (100 - 73.8) = 3.05% (rounds to 3%, not 4%). All other 16 columns in Table 6 match standard integer rounding. Minor rounding error with no substantive impact.
  - **Anchor (Table 6, `table`, `parsed/tables/table_6.json`):**
    > Err. Reduction | 32% | 18% | 13% | 13% | 10% | 4% | 45% | 12% | 8% | 17% | 18% | 22% | 28% | 47% | 22% | 20% | 31%
  - **Verification Command (`analysis`):** `python3 verify_t6_err_reduction.py` (exit `0` — Confirmed: H3D error reduction is 3.05% (reported 4%).)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
