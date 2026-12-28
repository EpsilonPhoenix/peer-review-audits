# Audit Report: arXiv:1712.07384

## Executive Summary

- **Paper ID:** `arxiv_1712_07384_c205820ee5`
- **Status:** `completed`
- **Authors:** Ram Prabhakar Kathirvel, Vinjanampati Naga Sai Rama Srikar, R. Venkatesh Babu
- **Year:** 2017
- **Venue:** IEEE/CVF International Conference on Computer Vision (ICCV)
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/iccv.2017.505`
- **arXiv ID:** `1712.07384`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** Controlled benchmark evaluation of an unsupervised CNN (DeepFuse) against 7 existing multi-exposure fusion algorithms and a supervised DF-Baseline across 23 image sequences using MEF-SSIM and runtime.
- **Generated At:** 2026-12-28 22:12:36 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 1 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 1 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Table 1] (Tables: table_1): Feature addition achieves the highest average MEF-SSIM score (0.9782) across the 23 test images compared to product, concatenation, max, and mean blending.
  > Results illustrate that adding the feature tensors yield better performance.
- **`C2`** [Section 'Comparison with State-of-the-art', Table 2] (Tables: table_2): DeepFuse (DF-UnSupervised) outperforms 7 existing MEF algorithms on most of the 23 test sequences in MEF-SSIM.
  > The quantitative comparison between proposed method and existing approaches in Table \ref{tab:mef_ssim} also shows that proposed method outperforms others in most of the test sequences.
- **`C3`** [Section 'DeepFuse - Baseline', Table 2] (Tables: table_2): The supervised DF-Baseline trained on the best of Mertens09 and Li13 does not exceed both of them in MEF-SSIM.
  > We see from Table \ref{tab:mef_ssim} that the baseline method does not exceed both of them.
- **`C4`** [Section 'Comparison with State-of-the-art', Table 3] (Tables: table_3): DeepFuse is roughly 3-4x faster than Mertens07 across tested image resolutions (using GPU for DeepFuse vs CPU for baselines).
  > From the execution times shown in Table \ref{tab:comp_time} we can observe that our method is roughly 3-4$\times$ faster than Mertens et al.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Section 'DeepFuse - Baseline' claims DF-Baseline does not exceed both Mertens09 and Li13, but Table 2 shows it exceeds both on 7/23 sequences (`tkt_22643c0bba44`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Section 'DeepFuse - Baseline', the text argues that supervised DF-Baseline is upper-bounded by its teacher algorithms and states: 'We see from Table 2 that the baseline method does not exceed both of them.' However, direct inspection of Table 2 shows DF-Baseline exceeds BOTH Mertens09 and Li13 on 7/23 sequences: Balloons (0.9717 vs 0.9601/0.9366, +0.0116), SwissSunset (0.9736 vs 0.9623/0.9137, +0.0113), TestChart1 (0.9802 vs 0.9769/0.942, +0.0033), Corridor (0.9740 vs 0.9616/0.9708, +0.0032), Cadik lamp (0.9683 vs 0.9658/0.9434, +0.0025), Candle (0.9704 vs 0.9681/0.9017, +0.0023), and Belgium house (0.9677 vs 0.9655/0.9673, +0.0004). On average across all 23 sequences, DF-Baseline (0.9632) does trail Mertens09 (0.9729) and DF-UnSupervised (0.9783), so the core finding is unaffected.

**Evidence Anchors:**
- **Location:** Section 'DeepFuse - Baseline' (`text`, file `parsed/paper.md`)
> We see from Table \ref{tab:mef_ssim} that the baseline method does not exceed both of them.
- **Location:** Table 2 (`table`, file `parsed/tables/table_2.json`)
> Balloons | 0.9601 | 0.897 | 0.9464 | 0.9366 | 0.9252 | 0.9608 | 0.9348 | 0.9717 | 0.9766

**Math / Logic Trace:**

Comparing DF-Baseline against max(Mertens09, Li13) row-by-row across all 23 sequences in Table 2 gives 7 strict exceedances (up to +0.0116 on Balloons and +0.0113 on SwissSunset), while the 23-sequence means are DF-Baseline=0.9632, Li13=0.9547, Mertens09=0.9729, and DF-UnSupervised=0.9783.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Section 'DeepFuse - Baseline', the text argues that supervised DF-Baseline is upper-bounded by its teacher algorithms and states: 'We see from Table 2 that the baseline method does not exceed both of them.' However, direct inspection of Table 2 shows DF-Baseline exceeds BOTH Mertens09 and Li13 on 7/23 sequences: Balloons (0.9717 vs 0.9601/0.9366, +0.0116), SwissSunset (0.9736 vs 0.9623/0.9137, +0.0113), TestChart1 (0.9802 vs 0.9769/0.942, +0.0033), Corridor (0.9740 vs 0.9616/0.9708, +0.0032), Cadik lamp (0.9683 vs 0.9658/0.9434, +0.0025), Candle (0.9704 vs 0.9681/0.9017, +0.0023), and Belgium house (0.9677 vs 0.9655/0.9673, +0.0004). On average across all 23 sequences, DF-Baseline (0.9632) does trail Mertens09 (0.9729) and DF-UnSupervised (0.9783), so the core finding is unaffected.
  - **Anchor (Section 'DeepFuse - Baseline', `text`, `parsed/paper.md`):**
    > We see from Table \ref{tab:mef_ssim} that the baseline method does not exceed both of them.
  - **Anchor (Table 2, `table`, `parsed/tables/table_2.json`):**
    > Balloons | 0.9601 | 0.897 | 0.9464 | 0.9366 | 0.9252 | 0.9608 | 0.9348 | 0.9717 | 0.9766
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified row-by-row against Table 2: DF-Baseline strictly exceeds both Mertens09 and Li13 on 7/23 sequences (Balloons +0.0116, SwissSunset +0.0113, TestChart1 +0.0033, Corridor +0.0032, Cadik lamp +0.0025, Candle +0.0023, Belgium house +0.0004), contradicting the literal sentence 'does not exceed both of them.' Appropriately graded as minor since the 23-sequence mean of DF-Baseline (0.9632) remains below Mertens09 (0.9729) and DF-UnSupervised (0.9783).


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
