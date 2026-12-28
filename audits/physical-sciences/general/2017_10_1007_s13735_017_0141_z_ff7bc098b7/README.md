# Audit Report: A review of semantic segmentation using deep neural networks

## Executive Summary

- **Paper ID:** `10_1007_s13735_017_0141_z_ff7bc098b7`
- **Status:** `completed`
- **Authors:** Yanming Guo, Yu Liu, Theodoros Georgiou, Michael S. Lew
- **Year:** 2017
- **Venue:** International Journal of Multimedia Information Retrieval
- **Discipline:** Physical Sciences
- **DOI:** `10.1007/s13735-017-0141-z`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Qualitative literature review and taxonomy (no original empirical identification strategy or experiments)
- **Generated At:** 2026-12-28 22:08:15 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 0 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 0 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 6 Conclusions]: Deep learning-based semantic segmentation methods have reported over 79% mean intersection-over-union (mIoU) on the PASCAL VOC-2012 test set (citing DeepLab [44]).
  > Recent work based largely on deep learning techniques which has resulted in groundbreaking improvements in the accuracy of the segmentations (e.g., currently reported over 79% (mIOU) on the PASCAL VOC-2012 test set [44]).
- **`C2`** [Section 4 Weakly supervised semantic segmentation]: Weakly supervised semantic segmentation using recursive training on bounding-box labels (Khoreva et al. [54]) reached approximately 95% of the quality of a fully supervised model trained with the same procedure.
  > By carefully designing the input labels from given bounding boxes, they reached ∼95% of the quality of the fully supervised model with the same training procedure.
- **`C3`** [Section 3 FCN-based semantic segmentation]: In FCN experiments [38], online learning (batch size 1) with higher momentum produced better semantic segmentation models in less wallclock training time than accumulating gradients over a batch size of 20 images.
  > Their experiments showed that online learning with higher momentum produced better FCN models in less wallclock training time.
- **`C4`** [Section 5.1 Strengths and benefits]: Automatic image segmentation reduces object detection search locations from all pixels (e.g., 10 million in a 10-megapixel image) to the number of segments (typically 10 to 100).
  > we now only have to try it for the number of segments in the image which is typically between 10 and 100 and certainly orders of magnitude less than the number of locations in an image.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
