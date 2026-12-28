# Audit Report: From Recognition to Cognition: Visual Commonsense Reasoning

## Executive Summary

- **Paper ID:** `arxiv_1811_10830_499a47141b`
- **Status:** `completed`
- **Authors:** Rowan Zellers, Yonatan Bisk, Ali Farhadi, Yejin Choi
- **Year:** 2018
- **Venue:** IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings - IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/cvpr.2019.00688`
- **arXiv ID:** `1811.10830`
- **Paper Type:** `methodological`
- **Identification Strategy:** Dataset construction via crowdsourcing and maximum-weight bipartite matching (Adversarial Matching), evaluated through held-out movie-split benchmarks comparing text-only baselines, VQA baselines (with GloVe and BERT), the proposed R2C model, ablations, and human performance.
- **Generated At:** 2026-12-28 21:53:04 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 4 total (3 passed, 1 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 1 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 1 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Section Task Overview; Table 3 (table_3)] (Tables: table_3): The VCR dataset consists of 290k multiple-choice QA problems derived from 110k movie scenes (212,923 train, 26,534 val, 25,263 test questions plus one held-out blind fold), with each correct answer recycled three times as a negative to give 25% chance accuracy.
  > Next, we introduce a new dataset, \datasetname, consisting of 290k multiple choice QA problems derived from 110k movie scenes.
- **`C2`** [Abstract; Section Introduction; Table 1 (table_1)] (Tables: table_1): R2C outperforms all text-only and VQA baselines on VCR, achieving 65.1% (Q->A), 67.3% (QA->R), and 44.0% (Q->AR) on the test set (63.8%, 67.2%, 43.1% on val), compared to ~45% for VQA baselines and 91.0%/93.0%/85.0% for humans.
  > Experimental results show that while humans find \datasetname easy (over 90% accuracy), state-of-the-art vision models struggle ($\sim$45%).
- **`C3`** [Table 2 (table_2)] (Tables: table_2): Validation ablations of R2C show that removing query contextualization lowers Q->AR from 43.1% to 21.5%, removing vision lowers it to 33.8%, replacing BERT with GloVe lowers it to 18.3%, and removing the reasoning LSTM lowers it to 42.2%.
  > Removing the visual features during grounding, or using GloVe embeddings rather than BERT, lowers performance significantly, by 10% and 25% respectively.
- **`C4`** [Appendix Section VQA baselines with BERT; Table 6 (table_6)] (Tables: table_6): Augmenting VQA baselines with BERT embeddings improves them on VCR, yet R2C still outperforms the strongest BERT-augmented baseline (MLB+BERT, 40.6% Q->AR) by 2.5 percentage points (43.1% Q->AR).
  > From the results, we find that while BERT also helps the baselines, our model \modelname benefits even more, with a 2.5% overall boost in the holistic $Q \rightarrow AR$ setting.
- **`C5`** [Table 5 (table_5)] (Tables: table_5): Adversarial Matching minimizes answer-only bias: a response-only BERT model scores just 27.6% (Q->A) and 26.3% (QA->R) on VCR val (vs. 25.0% chance), compared to 33.8%-45.8% (vs. 20.0% chance) on TVQA, MovieQA, PororoQA, and TGIFQA.
  > These results suggest that many multiple choice QA datasets suffer from annotation artifacts, while \evaluationname helps produce a dataset with minimial biases; moreover, providing extra text-only information (like subtitles) greatly boosts performance.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Cross-table discrepancy for MUTAN (GloVe) validation Q->AR accuracy: 14.6 in Table 1 vs. 14.1 in Table 6 (`tkt_239815125bd2`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Comparing the validation-set results for the four GloVe-based VQA baselines across Table 1 (main results) and Table 6 (Appendix GloVe vs. BERT comparison), RevisitedVQA (39.4/34.0/13.5), BottomUpTopDown (42.8/25.1/10.7), and MLB (45.5/36.1/17.0) agree identically. However, MUTAN reports identical Q->A (44.4) and QA->R (32.0) in both tables, yet reports Q->AR = 14.6 in Table 1 versus Q->AR = 14.1 in Table 6 (a 0.5 pp discrepancy; note MUTAN's Test Q->AR in Table 1 is also 14.6, suggesting a possible transcription error). This localized error does not affect any headline claims or R2C comparisons.

**Evidence Anchors:**
- **Location:** Table 1, MUTAN row (Val vs Test) (`table`, file `parsed/paper.md`)
> |  | MUTAN \cite{Ben-younes_2017_ICCV} | 44.4 | 45.5 | 32.0 | 32.2 | 14.6 | 14.6 |
- **Location:** Table 6 (Appendix), MUTAN row (GloVe vs BERT) (`table`, file `parsed/paper.md`)
> MUTAN | 44.4 | 61.0 | 32.0 | 64.4 | 14.1 | 39.3

**Math / Logic Trace:**

For the same MUTAN (GloVe) model on the VCR validation split: Table 1 reports (Q->A, QA->R, Q->AR) = (44.4, 32.0, 14.6), while Table 6 reports (44.4, 32.0, 14.1). Difference: 14.6 - 14.1 = 0.5 pp. Under independence, Q->A * QA->R = 0.444 * 0.320 = 14.21%, closer to 14.1%, while Table 1's Test Q->AR is also 14.6, consistent with a transcription error between Table 1 Val and Test (or Table 6).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 -c "t1=(44.4,32.0,14.6); t6=(44.4,32.0,14.1); print('T1:',t1,'T6:',t6,'diff:',round(t1[2]-t6[2],2),'indep_prod:',round(44.4*32.0/100,2))"
```
- **Observed Summary:** Outputs 0.5 pp mismatch between Table 1 Val (14.6) and Table 6 GloVe Val (14.1) for MUTAN.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Comparing the validation-set results for the four GloVe-based VQA baselines across Table 1 (main results) and Table 6 (Appendix GloVe vs. BERT comparison), RevisitedVQA (39.4/34.0/13.5), BottomUpTopDown (42.8/25.1/10.7), and MLB (45.5/36.1/17.0) agree identically. However, MUTAN reports identical Q->A (44.4) and QA->R (32.0) in both tables, yet reports Q->AR = 14.6 in Table 1 versus Q->AR = 14.1 in Table 6 (a 0.5 pp discrepancy; note MUTAN's Test Q->AR in Table 1 is also 14.6, suggesting a possible transcription error). This localized error does not affect any headline claims or R2C comparisons.
  - **Anchor (Table 1, MUTAN row (Val vs Test), `table`, `parsed/paper.md`):**
    > |  | MUTAN \cite{Ben-younes_2017_ICCV} | 44.4 | 45.5 | 32.0 | 32.2 | 14.6 | 14.6 |
  - **Anchor (Table 6 (Appendix), MUTAN row (GloVe vs BERT), `table`, `parsed/paper.md`):**
    > MUTAN | 44.4 | 61.0 | 32.0 | 64.4 | 14.1 | 39.3
  - **Verification Command (`analysis`):** `python3 -c "t1=(44.4,32.0,14.6); t6=(44.4,32.0,14.1); print('T1:',t1,'T6:',t6,'diff:',round(t1[2]-t6[2],2),'indep_prod:',round(44.4*32.0/100,2))"` (exit `0` — Outputs 0.5 pp mismatch between Table 1 Val (14.6) and Table 6 GloVe Val (14.1) for MUTAN.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 1 and Table 6. For MUTAN (GloVe) on the VCR validation split, both tables report Q->A = 44.4 and QA->R = 32.0, yet Table 1 reports Q->AR = 14.6 while Table 6 reports Q->AR = 14.1 (0.5 pp mismatch; Table 1 Test is also 14.6). All three other VQA baselines match identically between Table 1 Val and Table 6 GloVe. Correctly classified as a minor localized discrepancy with no effect on any headline claim or R2C comparison.
  - **Anchor (Table 6 (Appendix), MUTAN row (GloVe vs BERT), `table`, `parsed/paper.md`):**
    > MUTAN | 44.4 | 61.0 | 32.0 | 64.4 | 14.1 | 39.3
  - **Verification Command (`analysis`):** `python3 -c "print(round(14.6-14.1,2), round(44.4*32.0/100,2))"` (exit `0` — Outputs '0.5 14.21', confirming the 0.5 pp cross-table mismatch between Table 1 Val and Table 6 GloVe.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
