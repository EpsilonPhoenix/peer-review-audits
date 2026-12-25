# Audit Report: arXiv:2105.02358

## Executive Summary

- **Paper ID:** `arxiv_2105_02358_e6f4518f93`
- **Status:** `completed`
- **Authors:** Meng-Hao Guo, Zheng-Ning Liu, Tai‐Jiang Mu, Shi‐Min Hu
- **Year:** 2022
- **Venue:** IEEE Transactions on Pattern Analysis and Machine Intelligence
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/tpami.2022.3211006`
- **arXiv ID:** `2105.02358`
- **Paper Type:** `methodological`
- **Identification Strategy:** Comparative benchmark evaluation with ablation studies (no causal identification; performance measured via standard ML metrics across datasets).
- **Generated At:** 2026-12-24 00:53:08 UTC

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
| Flags by Severity | medium: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 3.1 (Self-Attention and External Attention) and Section 4.9 (Computational requirements); Table 12] (Tables: table_12): External attention reduces attention complexity to linear in input size and is substantially more efficient than self-attention, requiring fewer parameters and multiply-accumulate operations.
  > External attention requires only half of the parameters needed by self-attention and is 32 times faster.
- **`C2`** [Section 1 (Introduction) and Section 4.3 (Image classification); Table 2] (Tables: table_2): The proposed all-MLP architecture with multi-head external attention (EAMLP) achieves competitive ImageNet-1K classification performance, with EAMLP-19 reaching 79.4% top-1 accuracy.
  > it achieves a top1 accuracy of 79.4% on the ImageNet-1K dataset.
- **`C3`** [Section 4.5 (Semantic segmentation); Tables 5-7] (Tables: table_5, table_6, table_7): Adding external attention improves semantic segmentation performance, with EANet achieving competitive or state-of-the-art mIoU on PASCAL VOC, ADE20K, and Cityscapes benchmarks.
  > Results in Table \ref{Tab.ADE} show that our method outperforms others on the ADE20K val set.
- **`C4`** [Section 4.4 (Object detection and instance segmentation); Tables 3-4] (Tables: table_3, table_4): Incorporating a single external attention module into common detection/instance-segmentation frameworks yields consistent ~1 percentage-point gains in COCO box AP and mask AP.
  > Results in Tabs. \ref{Tab.coco_detection} and \ref{Tab.coco_segmentation} show that external attention brings about 1% improvement in accuracy for both object detection and instance segmentation tasks.
- **`C5`** [Section 4.7 (Point cloud classification) and Section 4.8 (Point cloud segmentation); Tables 10-11] (Tables: table_10, table_11): Replacing self-attention with external attention yields strong point-cloud results, with EAT achieving 93.4% overall accuracy on ModelNet40 classification and 86.5% part-average IoU on ShapeNet part segmentation.
  > EAT achieved the best results on this dataset, as indicated in Table \ref{Tab.ShapeNet}.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_001a1b124b6e` | `table_math` | `MEDIUM` | table:table_11 | expected 100% | 1749.30% | Percentage column 'Accuracy' in table_11 sums to 1749.30% instead of 100% (tolerance ±0.95%). (`Column 'Accuracy' percentages (19 rows)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Efficiency headline overstates parameter and speed advantage vs. Table 12 (`tkt_b0131735439e`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `iceman-contributor`

**Summary:** Section 4.9 states that external attention needs only half the parameters of self-attention and is 32 times faster. Table 12 (Computational requirements) reports 0.55M parameters for external attention versus 1.00M for self-attention (55%, not 50%), and 9.2G versus 292G multiply-accumulate operations (about 31.7x fewer MACs). The text describes the MACs ratio as "32 times faster" even though the table reports MACs rather than measured runtime, and rounds the parameter comparison to "half" despite the reported 10% gap from exactly half. This slightly inflates the stated efficiency margin but does not change the paper's main efficiency conclusion.

**Evidence Anchors:**
- **Location:** Section 4.9 (Computational requirements), paragraph 1 (`text`, file `parsed/paper.md`)
> External attention requires only half of the parameters needed by self-attention and is 32 times faster. Compared to the best variant, external attention is still about twice as fast.
- **Location:** Table 12 (Computational requirements compared to self-attention and its variants) (`table`, file `parsed/tables/table_12.json`)
> Params | 1.00M | 4.82M | 1.01M | 2.03M | 3.00M | 0.75M | 0.50M | 0.55M
- **Location:** Table 12 (Computational requirements compared to self-attention and its variants) (`table`, file `parsed/tables/table_12.json`)
> MACs | 292G | 79.5G | 25.7G | 17.6G | 35.1G | 79.5G | 17.6G | 9.2G

**Math / Logic Trace:**

From Table 12 (Computational requirements): self-attention (SA) parameters = 1.00M, external attention (EA) parameters = 0.55M, so EA/SA = 0.55 (55% of SA), not 0.50 (half). The parameter reduction is 45%, not 50%. For compute, SA MACs = 292G and EA MACs = 9.2G, so the MACs ratio is 292/9.2 = 31.739..., i.e. ~31.7x fewer MACs; the paper reports this as "32 times faster" though the metric shown is MACs (multiply-accumulate operations), not measured runtime. For the 'best variant' comparison, the lowest non-EA MACs in Table 12 are 17.6G (APC and Ham), giving 17.6/9.2 = 1.913x, which is approximately twice.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 -c "sa_p, ea_p = 1.00, 0.55; sa_m, ea_m, ham_m = 292.0, 9.2, 17.6; print(f'EA/SA params={ea_p/sa_p:.4f} (half would be 0.5000)'); print(f'SA/EA MACs={sa_m/ea_m:.4f}x'); print(f'Ham/EA MACs={ham_m/ea_m:.4f}x')"
```
- **Observed Summary:** EA/SA params=0.5500 (half would be 0.5000); SA/EA MACs=31.7391x; Ham/EA MACs=1.9130x

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (iceman-contributor):** `NEW` → `PROPOSED`
  - **Rationale:** Section 4.9 states that external attention needs only half the parameters of self-attention and is 32 times faster. Table 12 (Computational requirements) reports 0.55M parameters for external attention versus 1.00M for self-attention (55%, not 50%), and 9.2G versus 292G multiply-accumulate operations (about 31.7x fewer MACs). The text describes the MACs ratio as "32 times faster" even though the table reports MACs rather than measured runtime, and rounds the parameter comparison to "half" despite the reported 10% gap from exactly half. This slightly inflates the stated efficiency margin but does not change the paper's main efficiency conclusion.
  - **Anchor (Section 4.9 (Computational requirements), paragraph 1, `text`, `parsed/paper.md`):**
    > External attention requires only half of the parameters needed by self-attention and is 32 times faster. Compared to the best variant, external attention is still about twice as fast.
  - **Anchor (Table 12 (Computational requirements compared to self-attention and its variants), `table`, `parsed/tables/table_12.json`):**
    > Params | 1.00M | 4.82M | 1.01M | 2.03M | 3.00M | 0.75M | 0.50M | 0.55M
  - **Anchor (Table 12 (Computational requirements compared to self-attention and its variants), `table`, `parsed/tables/table_12.json`):**
    > MACs | 292G | 79.5G | 25.7G | 17.6G | 35.1G | 79.5G | 17.6G | 9.2G
  - **Verification Command (`analysis`):** `python3 -c "sa_p, ea_p = 1.00, 0.55; sa_m, ea_m, ham_m = 292.0, 9.2, 17.6; print(f'EA/SA params={ea_p/sa_p:.4f} (half would be 0.5000)'); print(f'SA/EA MACs={sa_m/ea_m:.4f}x'); print(f'Ham/EA MACs={ham_m/ea_m:.4f}x')"` (exit `0` — EA/SA params=0.5500 (half would be 0.5000); SA/EA MACs=31.7391x; Ham/EA MACs=1.9130x)
- **R2 — `meta_reviewer` (iceman-contributor):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Section 4.9 and Table 12. The paper states EA needs "half of the parameters needed by self-attention" and is "32 times faster," but Table 12 reports SA=1.00M vs EA=0.55M (EA/SA=0.55, a 45% reduction, not 50%) and SA=292G MACs vs EA=9.2G MACs (292/9.2=31.74x fewer MACs, not 32x). The text also labels the MACs ratio as "faster" even though the table/section metric is multiply-accumulate operations (inference operations), not measured runtime. The "about twice as fast" vs best variant is approximately supported (Ham/APC 17.6G / 9.2G = 1.91x). The overstatement is real but minor and does not affect the main efficiency conclusion.
  - **Anchor (Section 4.9 (Computational requirements), paragraph 1, `text`, `parsed/paper.md`):**
    > External attention requires only half of the parameters needed by self-attention and is 32 times faster. Compared to the best variant, external attention is still about twice as fast.
  - **Anchor (Table 12 (Computational requirements compared to self-attention and its variants), `table`, `parsed/tables/table_12.json`):**
    > Params | 1.00M | 4.82M | 1.01M | 2.03M | 3.00M | 0.75M | 0.50M | 0.55M
  - **Anchor (Table 12 (Computational requirements compared to self-attention and its variants), `table`, `parsed/tables/table_12.json`):**
    > MACs | 292G | 79.5G | 25.7G | 17.6G | 35.1G | 79.5G | 17.6G | 9.2G
  - **Verification Command (`analysis`):** `python3 -c "sa_p, ea_p = 1.00, 0.55; sa_m, ea_m, ham_m = 292.0, 9.2, 17.6; print(f'EA/SA params={ea_p/sa_p:.4f} (half would be 0.5000)'); print(f'SA/EA MACs={sa_m/ea_m:.4f}x'); print(f'Ham/EA MACs={ham_m/ea_m:.4f}x')"` (exit `0` — EA/SA params=0.5500 (half would be 0.5000); SA/EA MACs=31.7391x; Ham/EA MACs=1.9130x)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
