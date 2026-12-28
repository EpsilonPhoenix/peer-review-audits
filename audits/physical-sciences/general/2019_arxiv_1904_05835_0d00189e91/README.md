# Audit Report: Variational Information Distillation for Knowledge Transfer

## Executive Summary

- **Paper ID:** `arxiv_1904_05835_0d00189e91`
- **Status:** `completed`
- **Authors:** Sungsoo Ahn, Shell Xu Hu, Andreas Damianou, Neil D. Lawrence, Zhenwen Dai
- **Year:** 2019
- **Venue:** IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings - IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/cvpr.2019.00938`
- **arXiv ID:** `1904.05835`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** Controlled deep learning benchmark experiments comparing Variational Information Distillation (VID) against baseline distillation and transfer-learning methods across CIFAR-10, CIFAR-100, MIT-67, CUB-200, SVHN->MNIST, and heterogeneous CNN->MLP distillation
- **Generated At:** 2026-12-28 21:57:23 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 4 total (3 passed, 1 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 2 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 2 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Table 1 and Appendix Table 7 (distil_std.tex)] (Tables: table_1, table_7): VID-I outperforms existing knowledge distillation baselines on CIFAR-10 (WRN-40-2 to WRN-16-1) across data regimes M=5000, 1000, 500, and 100 (main Table 1: Student 58.84, KD 64.24 at M=100).
  > We compare our method with existing knowledge transfer methods on both knowledge distillation and transfer learning tasks and show that our method consistently outperforms existing methods.
- **`C2`** [Appendix Table 7 (distil_std.tex)] (Tables: table_7): Appendix Table 7 reports mean and standard deviation over runs for CIFAR-10 knowledge distillation (Student 90.82/84.64/79.64/55.03; KD 91.66/85.52/81.48/55.03; VID-I 91.94/89.76/88.33/82.03).
  > Experimental results (test accuracy) of knowledge distillation on the CIFAR-10 dataset from teacher network (WRN-40-2) to student network (WRN-16-1) with varying number of data points per class (denoted by $M$).
- **`C3`** [Table 4 (conv_to_fc.tex) and Appendix Table 13 (cnn_to_fc_std.tex)] (Tables: table_4, table_13): For heterogeneous CNN-to-MLP distillation on CIFAR-10 (WRN-40-2 to MLP-4096/2048/1024), VID-I reaches 85.18/83.47/78.57% compared to Student 70.60/70.78/70.90%, KD 70.42/70.53/70.79%, and FitNet 76.02/74.08/72.91%.
  > We further demonstrate the strength of our method on knowledge transfer across heterogeneous network architectures by transferring knowledge from a convolutional neural network (CNN) to a multi-layer perceptron (MLP) on CIFAR-10.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [MEDIUM] Appendix Table 13 duplicates exact standard deviations across KD and FitNet rows (0.26, 0.18, 0.35) (`tkt_e43bacc15ba7`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Appendix Table 13 (cnn_to_fc_std.tex, included in appendix.tex), the FitNet row reports standard deviations of 0.26, 0.18, and 0.35 for MLP-4096, MLP-2048, and MLP-1024 — an exact 3-for-3 match with the KD row directly above it (0.26, 0.18, 0.35), while Student MLP-4096 also shares 0.26. The reported means themselves match Table 4 and VID-I remains substantially higher, so this appears to be a localized copy-paste error in reporting baseline SDs.

**Evidence Anchors:**
- **Location:** Appendix Table 13, KD row (cnn_to_fc_std.tex) (`table`, file `parsed/tables/table_13.json`)
> 70.42
- **Location:** Appendix Table 13, FitNet row (cnn_to_fc_std.tex) (`table`, file `parsed/tables/table_13.json`)
> 76.02

**Math / Logic Trace:**

KD SDs across (MLP-4096, MLP-2048, MLP-1024) = (0.26, 0.18, 0.35). FitNet SDs = (0.26, 0.18, 0.35). Exact 3/3 match between distinct methods across three architectures, consistent with a LaTeX copy-paste artifact.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Appendix Table 13 (cnn_to_fc_std.tex, included in appendix.tex), the FitNet row reports standard deviations of 0.26, 0.18, and 0.35 for MLP-4096, MLP-2048, and MLP-1024 — an exact 3-for-3 match with the KD row directly above it (0.26, 0.18, 0.35), while Student MLP-4096 also shares 0.26. The reported means themselves match Table 4 and VID-I remains substantially higher, so this appears to be a localized copy-paste error in reporting baseline SDs.
  - **Anchor (Appendix Table 13, KD row (cnn_to_fc_std.tex), `table`, `parsed/tables/table_13.json`):**
    > 70.42
  - **Anchor (Appendix Table 13, FitNet row (cnn_to_fc_std.tex), `table`, `parsed/tables/table_13.json`):**
    > 76.02
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in the raw LaTeX source (cnn_to_fc_std.tex, included via appendix.tex). FitNet standard deviations (0.26, 0.18, 0.35) are identical to the KD row directly above it across all three MLP architectures, confirming a localized copy-paste error. Reported means match Table 4 and VID-I substantially outperforms both baselines.
  - **Anchor (Appendix Table 13, FitNet row (cnn_to_fc_std.tex), `table`, `parsed/tables/table_13.json`):**
    > 76.02

### [MEDIUM] Main Table 1 vs Appendix Table 7 mismatch at CIFAR-10 M=100 (KD 64.24 vs 55.03, duplicating Student mean) (`tkt_68fe64b923a4`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Comparing main Table 1 with Appendix Table 7 (distil_std.tex, included in appendix.tex) reveals a large discrepancy for CIFAR-10 at M=100. Table 1 reports Student = 58.84 and KD = 64.24 (+5.40 pp). Table 7 reports Student = 55.03 (SD 6.59) and KD = 55.03 (SD 0.05) — duplicating the Student mean exactly and repeating SD 0.05 from adjacent Student cells (M=1000, M=500). VID-I still leads substantially at M=100 (82.03%), so the paper's main claim holds, but the Appendix KD baseline entry is visibly corrupted.

**Evidence Anchors:**
- **Location:** Table 1, KD row (M=100) (`table`, file `parsed/tables/table_1.json`)
> KD | 91.27 | 86.11 | 82.23 | 64.24
- **Location:** Appendix Table 7, KD row (distil_std.tex) (`table`, file `parsed/tables/table_7.json`)
> 91.66
- **Location:** Appendix Table 7, Student row (distil_std.tex) (`table`, file `parsed/tables/table_7.json`)
> 55.03

**Math / Logic Trace:**

Table 1 (M=100): Student=58.84, KD=64.24 (diff=+5.40 pp). Appendix Table 7 (M=100): Student=55.03 (SD 6.59), KD=55.03 (SD 0.05) (diff=0.00 pp). Table 7 KD drops 9.21 pp vs Table 1 and duplicates the exact Student mean (55.03) and adjacent SD (0.05).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Comparing main Table 1 with Appendix Table 7 (distil_std.tex, included in appendix.tex) reveals a large discrepancy for CIFAR-10 at M=100. Table 1 reports Student = 58.84 and KD = 64.24 (+5.40 pp). Table 7 reports Student = 55.03 (SD 6.59) and KD = 55.03 (SD 0.05) — duplicating the Student mean exactly and repeating SD 0.05 from adjacent Student cells (M=1000, M=500). VID-I still leads substantially at M=100 (82.03%), so the paper's main claim holds, but the Appendix KD baseline entry is visibly corrupted.
  - **Anchor (Table 1, KD row (M=100), `table`, `parsed/tables/table_1.json`):**
    > KD | 91.27 | 86.11 | 82.23 | 64.24
  - **Anchor (Appendix Table 7, KD row (distil_std.tex), `table`, `parsed/tables/table_7.json`):**
    > 91.66
  - **Anchor (Appendix Table 7, Student row (distil_std.tex), `table`, `parsed/tables/table_7.json`):**
    > 55.03
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against main Table 1 and raw LaTeX source (distil_std.tex, included via appendix.tex). At M=100 on CIFAR-10, Table 1 reports KD = 64.24 (+5.40 pp over Student 58.84), whereas Appendix Table 7 reports KD = 55.03 (SD 0.05), matching the Student mean (55.03, SD 6.59) exactly and repeating SD 0.05 from adjacent cells. VID-I still leads substantially at M=100 (82.03%).
  - **Anchor (Appendix Table 7, KD and Student rows (distil_std.tex), `table`, `parsed/tables/table_7.json`):**
    > 55.03


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
