# Audit Report: SAMSum Corpus: A Human-annotated Dialogue Dataset for Abstractive Summarization

## Executive Summary

- **Paper ID:** `10_18653_v1_d19_5409_3437dd0ba6`
- **Status:** `completed`
- **Authors:** Bogdan Gliwa, Iwona Mochol, Maciej Biesek, Aleksander Wawer
- **Year:** 2019
- **Venue:** Workshop on New Frontiers in Summarization (NewSum)
- **Discipline:** Physical Sciences
- **DOI:** `10.18653/v1/d19-5409`
- **arXiv ID:** `1911.12237`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Dataset construction, automated ROUGE benchmarking against baselines, and human evaluation with Pearson correlation analysis
- **Generated At:** 2026-12-28 21:57:07 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 5 total (3 passed, 2 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 1 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 1 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 2 (SAMSum Corpus), Table 1] (Tables: table_1): The SAMSum Corpus contains 16,369 human-annotated chat dialogues split into 14,732 train, 818 validation, and 819 test dialogues.
  > 16369 conversations distributed uniformly into
- **`C2`** [Section 5 (Results), Table 4, Table 5] (Tables: table_4, table_5): In Table 5, the best dialogue summarization model (DynamicConv + GPT-2 embeddings, trained on news+dialogues with separator) achieves R-1=45.41, R-2=20.65, R-L=41.45, surpassing the best news model in Table 4 (Fast Abs RL: R-1=40.99, R-2=17.72, R-L=38.30).
  > According to ROUGE metrics, the best performing model is DynamicConv with GPT-2 embeddings, trained on joined news and dialogue data with an utterance separation token.
- **`C3`** [Section 6 (Linguistic verification of summaries), Table 6, Table 7] (Tables: table_6, table_7): In human evaluation, news summaries averaged +0.18 (median 0.5, Table 6: N=100) while dialogue summaries averaged -0.503 (median -0.5, Table 6: N=150), with Pearson correlations between human ratings and ROUGE of 0.44–0.48 (news) vs 0.30–0.32 (dialogues) in Table 7.
  > models for 150 news and 100 dialogues.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Section 6 swaps human-evaluation sample sizes (150 news, 100 dialogues) relative to Table 6 and Table 7 (100 news, 150 dialogues) (`tkt_756bb827b124`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `sample_size_drift`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Section 6 prose reports that summaries were manually evaluated for '150 news and 100 dialogues'. However, Table 6 lists NEWS = 100 examples (50 Fast Abs RL + 50 DynamicConv) and DIALOGUES = 150 examples (50 Fast Abs RL + 50 Fast Abs RL Enhanced + 50 DynamicConv + GPT-2 emb.). Recomputing exact two-sided Pearson correlation p-values for Table 7 confirms N=100 was used for NEWS (e.g., r=0.47 gives p=8.07e-7 vs reported 1e-6; N=150 would give 1.29e-9) and N=150 was used for DIALOGUES (e.g., r=0.30 gives p=1.92e-4 vs reported 1.84e-4; N=100 would give 2.43e-3).

**Evidence Anchors:**
- **Location:** Section 6 (Linguistic verification of summaries) (`text`, file `parsed/paper.md`)
> models for 150 news and 100 dialogues.

**Math / Logic Trace:**

Exact two-sided Pearson t-test p-values: t = r * sqrt((N-2)/(1-r^2)), df = N-2. For NEWS R-1 (r=0.47, reported p=1e-6): N=100 gives 8.07e-7 (match), N=150 gives 1.29e-9 (3 orders of magnitude off). For NEWS R-2 (r=0.44, reported p=6e-6): N=100 gives 4.64e-6, N=150 gives 1.76e-8. For NEWS R-L (r=0.48, reported p=1e-6): N=100 gives 4.34e-7, N=150 gives 5.12e-10. For DIALOGUES R-1 (r=0.32, reported p=7.7e-5): N=150 gives 6.56e-5, N=100 gives 1.17e-3. For DIALOGUES R-2 (r=0.30, reported p=1.84e-4): N=150 gives 1.92e-4, N=100 gives 2.43e-3. For DIALOGUES R-L (r=0.32, reported p=8.1e-5): N=150 gives 6.56e-5, N=100 gives 1.17e-3. All six tests prove the prose transposed 100 and 150.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_samsum.py
```
- **Observed Summary:** All six Pearson p-values in Table 7 match Table 6 (NEWS N=100, DIALOGUES N=150), refuting Section 6 prose ('150 news and 100 dialogues').

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Section 6 prose reports that summaries were manually evaluated for '150 news and 100 dialogues'. However, Table 6 lists NEWS = 100 examples (50 Fast Abs RL + 50 DynamicConv) and DIALOGUES = 150 examples (50 Fast Abs RL + 50 Fast Abs RL Enhanced + 50 DynamicConv + GPT-2 emb.). Recomputing exact two-sided Pearson correlation p-values for Table 7 confirms N=100 was used for NEWS (e.g., r=0.47 gives p=8.07e-7 vs reported 1e-6; N=150 would give 1.29e-9) and N=150 was used for DIALOGUES (e.g., r=0.30 gives p=1.92e-4 vs reported 1.84e-4; N=100 would give 2.43e-3).
  - **Anchor (Section 6 (Linguistic verification of summaries), `text`, `parsed/paper.md`):**
    > models for 150 news and 100 dialogues.
  - **Verification Command (`analysis`):** `python3 verify_samsum.py` (exit `0` — All six Pearson p-values in Table 7 match Table 6 (NEWS N=100, DIALOGUES N=150), refuting Section 6 prose ('150 news and 100 dialogues').)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 6 and Table 7: Table 6 reports NEWS = 100 (50+50) and DIALOGUES = 150 (50+50+50), and all six two-sided Pearson correlation p-values in Table 7 match NEWS N=100 (e.g., r=0.47 -> 8.07e-7 vs 1e-6; r=0.44 -> 4.64e-6 vs 6e-6) and DIALOGUES N=150 (e.g., r=0.30 -> 1.92e-4 vs 1.84e-4). Section 6 prose transposes the two sample sizes ('150 news and 100 dialogues'). Confirmed minor reporting error with no effect on the core dataset or empirical findings.
  - **Anchor (Section 6 (Linguistic verification of summaries), `text`, `parsed/paper.md`):**
    > models for 150 news and 100 dialogues.
  - **Verification Command (`analysis`):** `python3 verify_samsum.py` (exit `0` — All six Pearson p-values match NEWS N=100 and DIALOGUES N=150, refuting the transposed prose.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
