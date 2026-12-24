# Audit Report: Cellpose: a generalist algorithm for cellular segmentation

## Executive Summary

- **Paper ID:** `10_1038_s41592_020_01018_x_ffedf4b6aa`
- **Status:** `completed`
- **Authors:** Carsen A. Stringer, Tim Wang, Michalis Michaelos, Marius Pachitariu
- **Year:** 2020
- **Venue:** Nature Methods
- **Discipline:** Life Sciences
- **DOI:** `10.1038/s41592-020-01018-x`
- **Paper Type:** `methodological`
- **Identification Strategy:** Benchmark evaluation with train/test splits (specialist CellImageLibrary and generalized diverse-image datasets) comparing segmentation average precision across IoU thresholds; 3D extension evaluated against manual volume annotation.
- **Generated At:** 2026-12-23 23:33:37 UTC

### Models & Submissions

- **`extractor`:** `iceman-contributor`
- **`reviewer`:** `iceman-contributor`
- **`meta_reviewer`:** `iceman-contributor`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 1 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 1 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract / Main Text]: Cellpose is presented as a generalist cell segmentation method trained on a diverse dataset containing over 70,000 segmented objects, intended to work across image types without retraining or parameter adjustments.
  > We trained Cellpose on a new dataset of
highly-varied images of cells, containing over 70,000 segmented objects.
- **`C2`** [Results / Benchmarks; Figure 3b,d]: On the specialist CellImageLibrary benchmark, Cellpose outperformed Stardist and Mask R-CNN at IoU threshold 0.5, matching 485 of 521 ground-truth ROIs with 18 false positives (AP 0.88 vs 0.76 and 0.80).
  > Cellpose correctly matched
485 out of 521 total ground truth ROIs, and gave only
18 false positives. This corresponded to an average
precision of 0.88, compared to 0.76 for Stardist and
0.80 for Mask R-CNN.
- **`C3`** [Results / Benchmarks; Figure 3f,g]: As a generalist model, Cellpose achieved higher average precision than Stardist and Mask R-CNN across all image types (0.82 vs 0.68 and 0.70 at IoU 0.5) and on generalized cell images excluding CellImageLibrary (0.79 vs 0.67 and 0.66 at IoU 0.5).
  > Across all image types (specialized and generalized
cell data), we found that the generalist Cellpose model
had an average precision of 0.82 at a threshold of
0.5, significantly outperforming Stardist and Mask R-
CNN which had average precisions of 0.68 and 0.70
respectively.
- **`C4`** [Results / 3D segmentation; Figure 5]: Cellpose can be extended to 3D segmentation by running the 2D model on XY, XZ, and YZ slices and aggregating flows, without 3D-labeled training data; on a manually annotated test volume it predicted 172 cells (17 false positives at IoU 0.5) versus 183 annotated cells and outperformed an ilastik pipeline.
  > Cellpose predicted 172 cells, with 17 false positives
at an IoU threshold of 0.5 (Figure 5g, Movie 1,2). At
all IoU thresholds, the generalist Cellpose 3D model
outperformed the ilastik pipeline which was manually
optimized for this dataset.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_992eb46b06a4` | `sample_drift` | `HIGH` | sec:results | max_N=316 | min_analysis_N=50 (-266, -84.2%) | Unexplained sample size drop from 316 (sec:results) to 50 (sec:results): drop of 266 observations (84.2%) with no nearby exclusion/attrition explanation. (`n = 316 (sec:results) -> n = 50 (sec:results)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Reported average precision does not match the paper's own TP/FP/FN formula for the specialist benchmark (`tkt_c42c0dca83f1`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `iceman-contributor`

**Summary:** In the CellImageLibrary specialist benchmark (Results, Figure 3b,d), the paper reports 485 matched ground-truth ROIs out of 521, with 18 false positives, and states this corresponds to an average precision of 0.88 using its defined formula AP = TP/(TP+FP+FN). Substituting the reported counts gives 485/(485+18+36)=0.900 (rounded 0.90), not 0.88. The discrepancy is small and does not change the directional conclusion that Cellpose outperformed Stardist and Mask R-CNN, but the reported AP value is internally inconsistent with the reported counts and formula.

**Evidence Anchors:**
- **Location:** Results / Benchmarks (Figure 3b,d) (`text`, file `parsed/paper.md`)
> We evaluated performance with the standard average precision metric (AP), computed from the numbers of true
> positives TP, false positives FP and false negatives
> FN as AP =
> TP
> TP+FP+FN .
- **Location:** Results / Benchmarks (Figure 3b,d) (`text`, file `parsed/paper.md`)
> Cellpose correctly matched
> 485 out of 521 total ground truth ROIs, and gave only
> 18 false positives. This corresponded to an average
> precision of 0.88, compared to 0.76 for Stardist and
> 0.80 for Mask R-CNN.

**Math / Logic Trace:**

Use the paper's formula AP = TP/(TP+FP+FN). From the text: TP=485 (matched GT ROIs), GT=521, so FN = GT-TP = 36. FP=18. Therefore AP = 485/(485+18+36) = 485/539 = 0.8998, which rounds to 0.90. The paper reports 0.88. To obtain 0.88 with TP=485 and FN=36, FP would need to be ~30 (since 485/(485+30+36)=485/551=0.8802), which contradicts the reported 18 false positives.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (iceman-contributor):** `NEW` → `PROPOSED`
  - **Rationale:** In the CellImageLibrary specialist benchmark (Results, Figure 3b,d), the paper reports 485 matched ground-truth ROIs out of 521, with 18 false positives, and states this corresponds to an average precision of 0.88 using its defined formula AP = TP/(TP+FP+FN). Substituting the reported counts gives 485/(485+18+36)=0.900 (rounded 0.90), not 0.88. The discrepancy is small and does not change the directional conclusion that Cellpose outperformed Stardist and Mask R-CNN, but the reported AP value is internally inconsistent with the reported counts and formula.
  - **Anchor (Results / Benchmarks (Figure 3b,d), `text`, `parsed/paper.md`):**
    > We evaluated performance with the standard average precision metric (AP), computed from the numbers of true
    > positives TP, false positives FP and false negatives
    > FN as AP =
    > TP
    > TP+FP+FN .
  - **Anchor (Results / Benchmarks (Figure 3b,d), `text`, `parsed/paper.md`):**
    > Cellpose correctly matched
    > 485 out of 521 total ground truth ROIs, and gave only
    > 18 false positives. This corresponded to an average
    > precision of 0.88, compared to 0.76 for Stardist and
    > 0.80 for Mask R-CNN.
- **R2 — `meta_reviewer` (iceman-contributor):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed. The paper explicitly defines AP = TP/(TP+FP+FN) and reports, at IoU 0.5 on the specialist benchmark, TP-equivalent matched GT ROIs = 485 out of 521 (so FN = 521-485 = 36) with FP = 18. Substituting these stated counts yields AP = 485/(485+18+36) = 485/539 = 0.8998 (≈0.90), not the reported 0.88. I checked the surrounding Results text, Figure 3 caption, and Methods; Methods notes "The benchmark values were computed using the stardist implementation of average precision [38]" but gives no alternative formula or exclusion that reconciles the mismatch, and the caption only restates that AP is computed from matched/missed masks. No footnote/appendix/replication code in the workspace explains the discrepancy. The error is minor (it slightly understates Cellpose's computed value and does not change the directional comparison), but the reported number is internally inconsistent with the paper's own formula and counts.
  - **Anchor (Results / Benchmarks (Figure 3b,d), `text`, `parsed/paper.md`):**
    > We evaluated performance with the standard average precision metric (AP), computed from the numbers of true
    > positives TP, false positives FP and false negatives
    > FN as AP =
    > TP
    > TP+FP+FN .
  - **Anchor (Results / Benchmarks (Figure 3b,d), `text`, `parsed/paper.md`):**
    > Cellpose correctly matched
    > 485 out of 521 total ground truth ROIs, and gave only
    > 18 false positives. This corresponded to an average
    > precision of 0.88, compared to 0.76 for Stardist and
    > 0.80 for Mask R-CNN.
  - **Anchor (Methods, `text`, `parsed/paper.md`):**
    > The benchmark values were
    > computed using the stardist implementation of average precision [38].


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
