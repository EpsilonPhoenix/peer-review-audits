# Audit Report: DAFormer: Improving Network Architectures and Training Strategies for Domain-Adaptive Semantic Segmentation

## Executive Summary

- **Paper ID:** `10_1109_cvpr52688_2022_00969_115babf894`
- **Status:** `completed`
- **Authors:** Lukas Hoyer, Dengxin Dai, Luc Van Gool
- **Year:** 2022
- **Venue:** IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings - IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/cvpr52688.2022.00969`
- **arXiv ID:** `2111.14887`
- **Paper Type:** `methodological`
- **Identification Strategy:** benchmark_evaluation_with_ablation_studies
- **Generated At:** 2026-12-24 00:44:15 UTC

### Models & Submissions

- **`extractor`:** `iceman-contributor`
- **`reviewer`:** `iceman-contributor`
- **`meta_reviewer`:** `iceman-contributor`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 0 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 0 |
| Deterministic Forensics Flags | 5 |
| Flags by Severity | medium: 5 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Sec. 1 Introduction; Sec. 4.6 / Table 6; Sec. 5 Conclusions] (Tables: Table 6, Table 5): DAFormer achieves state-of-the-art unsupervised domain adaptation performance on GTA->Cityscapes, improving mIoU from 57.5 (ProDA) to 68.3.
  > On GTA→Cityscapes,
we improve the mIoU from 57.5 [94] to 68.3 and on
Synthia→Cityscapes from 55.5 [94] to 60.9.
- **`C2`** [Abstract; Sec. 1 Introduction; Sec. 4.6 / Table 6; Sec. 5 Conclusions] (Tables: Table 6): DAFormer achieves state-of-the-art unsupervised domain adaptation performance on Synthia->Cityscapes, improving mIoU from 55.5 (ProDA) to 60.9.
  > Tab. 6 shows that DAFormer outperforms previous methods by a significant margin. On GTA→Cityscapes, it improves the performance from 57.5 to 68.3 mIoU and on
Synthia→Cityscapes from 55.5 to 60.9 mIoU.
- **`C3`** [Sec. 4.2 Comparison of Network Architectures for UDA; Table 1; Table 2] (Tables: Table 1, Table 2, Table 3): Transformer-based architectures (SegFormer/MiT) are more suitable for UDA semantic segmentation than prior CNN architectures, motivating DAFormer's Transformer encoder design.
  > However,
we identified the Transformer-based SegFormer [87] as a
powerful architecture for UDA.
- **`C4`** [Sec. 3.3; Sec. 4.3-4.5; Table 4; Table 5] (Tables: Table 4, Table 5): The proposed training strategies (Rare Class Sampling, Thing-Class ImageNet Feature Distance, and learning rate warmup) stabilize UDA training and substantially improve performance, with combined gains of +15.2 mIoU for SegFormer over the baseline.
  > The overall improvement is +15.2
mIoU for SegFormer (cf. row 1 and 8) and +6.9 mIoU for
DeepLabV2 (cf. row 9 and 10).
- **`C5`** [Sec. 1 Introduction; Sec. 4.6 / Table 6] (Tables: Table 6): DAFormer substantially improves performance on difficult/rare classes in GTA->Cityscapes, such as train, truck, and bus, compared to prior state of the art.
  > For instance, we improve the class train
from 16 to 65 IoU, truck from 49 to 75 IoU, and bus from 59
to 78 IoU on GTA→Cityscapes.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_45fdca08a8c9` | `table_math` | `MEDIUM` | table:table_2 | expected 100% | 293.80% | Percentage column 'Rel.' in table_2 sums to 293.80% instead of 100% (tolerance ±0.20%). (`Column 'Rel.' percentages (4 rows)`) |
| `flg_49a718f48844` | `table_math` | `MEDIUM` | table:table_3 | expected 100% | 587.70% | Percentage column 'Rel.' in table_3 sums to 587.70% instead of 100% (tolerance ±0.40%). (`Column 'Rel.' percentages (8 rows)`) |
| `flg_8552851b80ac` | `table_math` | `MEDIUM` | table:table_7 | expected 100% | 697.30% | Percentage column 'Rel.' in table_7 sums to 697.30% instead of 100% (tolerance ±0.40%). (`Column 'Rel.' percentages (8 rows)`) |
| `flg_b128a01d51c7` | `table_math` | `MEDIUM` | table:table_4 | expected 100% | 295.30% | Percentage column 'Rel.' in table_4 sums to 295.30% instead of 100% (tolerance ±0.20%). (`Column 'Rel.' percentages (4 rows)`) |
| `flg_fe9c105d3a1d` | `table_math` | `MEDIUM` | table:table_1 | expected 100% | 370.40% | Percentage column 'Rel.' in table_1 sums to 370.40% instead of 100% (tolerance ±0.25%). (`Column 'Rel.' percentages (5 rows)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
