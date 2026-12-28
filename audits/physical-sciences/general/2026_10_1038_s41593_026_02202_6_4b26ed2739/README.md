# Audit Report: A generalizable foundation model for analysis of human brain MRI

## Executive Summary

- **Paper ID:** `10_1038_s41593_026_02202_6_4b26ed2739`
- **Status:** `completed`
- **Authors:** Divyanshu Tak, Biniam A. Garomsa, Anna Zapaishchykova, Tafadzwa Lawrence Chaunzwa, Juan Carlos Pardo, Zezhong Ye, John Zielke, Yashwanth Ravipati, Suraj Pai, Sridhar Vajapeyam, Maryamalsadat Mahootiha, Mitchell I. Parker, Luke Pike, Ceilidh Smith, Ariana M. Familiar, Kevin X. Liu, Sanjay P. Prabhu, Omar M. Arnaout, Pratiti Bandopadhayay, Ali Nabavizadeh, Sabine Mueller, Hugo J.W.L. Aerts, Raymond Y. Huang, Tina Young Poussaint, Benjamin Harris Kann
- **Year:** 2026
- **Venue:** Nature Neuroscience
- **Discipline:** Physical Sciences
- **DOI:** `10.1038/s41593-026-02202-6`
- **PMCID:** `PMC13061609`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** Self-supervised contrastive pretraining (SimCLR 3D ViT-B) on 32,015 unlabeled brain MRIs from a curated pool of 48,965 scans, followed by downstream evaluation across 7 clinical prediction tasks (sequence classification, brain age, IDH mutation, overall survival, MCI, time-to-stroke, tumor segmentation) against Scratch, MedicalNet, and BrainSegFounder under variable data fractions (10%-100%), few-shot (K=1, K=5), and linear probing.
- **Generated At:** 2026-12-28 21:57:09 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 3 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 3 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 'Methods' -> 'Dataset' (sec:sec14)]: The curated brain MRI pool totals 48,965 scans, consisting of 24,504 T1W, 5,389 T2W, 15,372 T2FLAIR, and 3,254 T1CE sequences (sum = 48,519, gap = 446).
  > We curated a dataset pool of 48,965 brain MRI scans, including 24,504 T1W, 5,389 T2W, 15,372 T2FLAIR and 3,254 T1CE sequences.
- **`C2`** [Section 'Overall survival prediction' (sec:sec6) & Figs. 2d, 4a-c captions]: For glioblastoma overall survival prediction on UPENN-GBM, 668 of 671 patients were split into 534 training and 134 test patients (while Fig. 2d and Fig. 4 captions list ntrain=545 and ntest=134).
  > Of 671 patients in total, 668 patients with complete survival information were included (Supplementary Table 16). We split the dataset randomly, with 534 (80%) patients for fine-tuning and 134 (20%) reserved as a test set.
- **`C3`** [Section 'Few-shot adaptation analysis' (sec:sec10)]: In few-shot time-to-stroke prediction, BrainIAC claims superior performance in both settings, reporting MAE 66.10 days (K=1) and 69.46 days (K=5) vs Scratch (83.97 / 65.63), BrainSegFounder (75.98 / 65.15), and MedicalNet (85.97 / 85.15).
  > BrainIAC demonstrated superior performance in both few-shot settings, achieving MAE of 66.10 days versus 83.97 (Scratch), 75.98 (BrainSegFounder) and 85.97 (MedicalNet) for K = 1 and 69.46 days versus 65.63 (Scratch), 65.15 (BrainSegFounder) and 85.15 (MedicalNet) for K = 5 (Fig. 3f and Supplementary Table 23).
- **`C4`** [Section 'Brain age prediction' (sec:sec4)]: In brain age prediction (6,249 T1W scans: 3,882 train/val, 1,295 internal test, 1,072 external test), BrainIAC outperforms baselines on external 20% data (MAE 6.55 vs 7.61, 10.07, 7.30).
  > To evaluate BrainIAC as a foundation for improved brain age prediction, we aggregated a dataset of 6,249 T1-weighted scans, allocating 3,882 for training or validation and 1,295 as an in-distribution, internal test set and an out-of-distribution test set of 1,072 scans (Supplementary Tables 7 and 8 and Supplementary Methods A.2.2).

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_0e1045c9cf1b` | `sample_drift` | `HIGH` | sec:sec8 | max_N=3000 | min_analysis_N=18 (-2982, -99.4%) | Unexplained sample size drop from 3000 (sec:sec3) to 18 (sec:sec8): drop of 2982 observations (99.4%) with no nearby exclusion/attrition explanation. (`n = 3,000 (sec:sec3) -> n = 18 (sec:sec8)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [MEDIUM] Claim of 'superior performance in both few-shot settings' for time-to-stroke prediction is contradicted by K=5 MAE (69.46 vs 65.15 and 65.63 days) (`tkt_2aca69a2199b`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Section 'Few-shot adaptation analysis', the paper states that for time-to-stroke prediction, 'BrainIAC demonstrated superior performance in both few-shot settings.' For mean absolute error (MAE), lower values indicate better performance (as confirmed in Fig. 2 caption). At K=1, BrainIAC achieves the lowest MAE (66.10 days). However, at K=5, BrainIAC's reported MAE of 69.46 days is worse than both BrainSegFounder (65.15 days, +4.31 days higher error) and Scratch (65.63 days, +3.83 days higher error), beating only MedicalNet (85.15 days). This directly contradicts the text claim for K=5.

**Evidence Anchors:**
- **Location:** Section 'Few-shot adaptation analysis' (sec:sec10) (`text`, file `parsed/paper.md`)
> BrainIAC demonstrated superior performance in both few-shot settings, achieving MAE of 66.10 days versus 83.97 (Scratch), 75.98 (BrainSegFounder) and 85.97 (MedicalNet) for K = 1 and 69.46 days versus 65.63 (Scratch), 65.15 (BrainSegFounder) and 85.15 (MedicalNet) for K = 5 (Fig. 3f and Supplementary Table 23).

**Math / Logic Trace:**

MAE metric: lower is better. At K=5: BrainSegFounder = 65.15 days (best), Scratch = 65.63 days (2nd), BrainIAC = 69.46 days (3rd), MedicalNet = 85.15 days (4th). BrainIAC - BrainSegFounder = +4.31 days; BrainIAC - Scratch = +3.83 days. Therefore BrainIAC ranks 3rd of 4 models at K=5, contradicting 'superior performance in both few-shot settings.'

**Reproducible Verification Command:**
- **Working Subdir:** `.` (expected exit code: `0`)
```bash
python3 analysis/verify_brainiac.py
```
- **Observed Summary:** Best model at K=5: BrainSegFounder (65.15 days). BrainIAC (69.46) is +4.31 days worse than BrainSegFounder and +3.83 days worse than Scratch.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Section 'Few-shot adaptation analysis', the paper states that for time-to-stroke prediction, 'BrainIAC demonstrated superior performance in both few-shot settings.' For mean absolute error (MAE), lower values indicate better performance (as confirmed in Fig. 2 caption). At K=1, BrainIAC achieves the lowest MAE (66.10 days). However, at K=5, BrainIAC's reported MAE of 69.46 days is worse than both BrainSegFounder (65.15 days, +4.31 days higher error) and Scratch (65.63 days, +3.83 days higher error), beating only MedicalNet (85.15 days). This directly contradicts the text claim for K=5.
  - **Anchor (Section 'Few-shot adaptation analysis' (sec:sec10), `text`, `parsed/paper.md`):**
    > BrainIAC demonstrated superior performance in both few-shot settings, achieving MAE of 66.10 days versus 83.97 (Scratch), 75.98 (BrainSegFounder) and 85.97 (MedicalNet) for K = 1 and 69.46 days versus 65.63 (Scratch), 65.15 (BrainSegFounder) and 85.15 (MedicalNet) for K = 5 (Fig. 3f and Supplementary Table 23).
  - **Verification Command (`.`):** `python3 analysis/verify_brainiac.py` (exit `0` — Best model at K=5: BrainSegFounder (65.15 days). BrainIAC (69.46) is +4.31 days worse than BrainSegFounder and +3.83 days worse than Scratch.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. For MAE (lower is better), K=5 time-to-stroke shows BrainIAC = 69.46 days, worse than BrainSegFounder (65.15, +4.31 days) and Scratch (65.63, +3.83 days). Only MedicalNet (85.15) is worse. This directly contradicts the text claim of 'superior performance in both few-shot settings.' Confirmed as CONSENSUS_FLAW (major).
  - **Anchor (Section 'Few-shot adaptation analysis' (sec:sec10), `text`, `parsed/paper.md`):**
    > BrainIAC demonstrated superior performance in both few-shot settings, achieving MAE of 66.10 days versus 83.97 (Scratch), 75.98 (BrainSegFounder) and 85.97 (MedicalNet) for K = 1 and 69.46 days versus 65.63 (Scratch), 65.15 (BrainSegFounder) and 85.15 (MedicalNet) for K = 5 (Fig. 3f and Supplementary Table 23).
  - **Verification Command (`.`):** `python3 analysis/verify_brainiac.py` (exit `0` — Confirmed: BrainIAC K=5 MAE (69.46) is 3rd of 4 models, worse than BrainSegFounder (65.15) and Scratch (65.63).)

### [LOW] Curated MRI sequence counts sum to 48,519, leaving 446 scans unaccounted for relative to the stated total of 48,965 (`tkt_2bf52a2dbe79`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `sample_size_drift`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Methods -> Dataset, the paper states that 48,965 brain MRI scans were curated across four structural sequences (24,504 T1W, 5,389 T2W, 15,372 T2FLAIR, and 3,254 T1CE). These four counts sum to 48,519, leaving 446 scans (0.91%) unaccounted for with no 'other' sequence category listed.

**Evidence Anchors:**
- **Location:** Section 'Methods' -> 'Dataset' (sec:sec14) (`text`, file `parsed/paper.md`)
> We curated a dataset pool of 48,965 brain MRI scans, including 24,504 T1W, 5,389 T2W, 15,372 T2FLAIR and 3,254 T1CE sequences.

**Math / Logic Trace:**

24,504 + 5,389 + 15,372 + 3,254 = 48,519. Stated total = 48,965. Discrepancy = 48,965 - 48,519 = 446 scans (0.91%).

**Reproducible Verification Command:**
- **Working Subdir:** `.` (expected exit code: `0`)
```bash
python3 analysis/verify_brainiac.py
```
- **Observed Summary:** MRI pool stated: 48965 | sum of 4 sequences: 48519 | missing: 446.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Methods -> Dataset, the paper states that 48,965 brain MRI scans were curated across four structural sequences (24,504 T1W, 5,389 T2W, 15,372 T2FLAIR, and 3,254 T1CE). These four counts sum to 48,519, leaving 446 scans (0.91%) unaccounted for with no 'other' sequence category listed.
  - **Anchor (Section 'Methods' -> 'Dataset' (sec:sec14), `text`, `parsed/paper.md`):**
    > We curated a dataset pool of 48,965 brain MRI scans, including 24,504 T1W, 5,389 T2W, 15,372 T2FLAIR and 3,254 T1CE sequences.
  - **Verification Command (`.`):** `python3 analysis/verify_brainiac.py` (exit `0` — MRI pool stated: 48965 | sum of 4 sequences: 48519 | missing: 446.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified: 24,504 + 5,389 + 15,372 + 3,254 = 48,519, leaving 446 scans unaccounted for relative to the stated total of 48,965 in Methods -> Dataset. Confirmed as CONSENSUS_FLAW (minor).
  - **Anchor (Section 'Methods' -> 'Dataset' (sec:sec14), `text`, `parsed/paper.md`):**
    > We curated a dataset pool of 48,965 brain MRI scans, including 24,504 T1W, 5,389 T2W, 15,372 T2FLAIR and 3,254 T1CE sequences.

### [LOW] UPENN-GBM survival train/test split mismatch: 534+134=668 in Results vs 545+134=679 in Figures 2d and 4 captions (`tkt_76b4a3065007`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `sample_size_drift`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Section 'Overall survival prediction', the text states that of 671 UPENN-GBM patients, 668 had complete survival data and were split 534 (80%) training / 134 (20%) test. However, the captions of Fig. 2d and Fig. 4a-c state ntrain (100%) = 545 and ntest = 134 (internal), summing to 679 — 11 more than the 668 included patients and 8 more than the 671 total patients in UPENN-GBM.

**Evidence Anchors:**
- **Location:** Section 'Overall survival prediction' (sec:sec6) (`text`, file `parsed/paper.md`)
> Of 671 patients in total, 668 patients with complete survival information were included (Supplementary Table 16). We split the dataset randomly, with 534 (80%) patients for fine-tuning and 134 (20%) reserved as a test set.

**Math / Logic Trace:**

Text split: 534 + 134 = 668 (matches 668 of 671 included). Fig. 2d/4 captions: 545 + 134 = 679, exceeding 668 included by 11 and 671 total by 8.

**Reproducible Verification Command:**
- **Working Subdir:** `.` (expected exit code: `0`)
```bash
python3 analysis/verify_brainiac.py
```
- **Observed Summary:** UPENN-GBM total: 671, included: 668 | text split: 534+134=668 | Fig. 2d/4 captions: 545+134=679 (+8 above total).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Section 'Overall survival prediction', the text states that of 671 UPENN-GBM patients, 668 had complete survival data and were split 534 (80%) training / 134 (20%) test. However, the captions of Fig. 2d and Fig. 4a-c state ntrain (100%) = 545 and ntest = 134 (internal), summing to 679 — 11 more than the 668 included patients and 8 more than the 671 total patients in UPENN-GBM.
  - **Anchor (Section 'Overall survival prediction' (sec:sec6), `text`, `parsed/paper.md`):**
    > Of 671 patients in total, 668 patients with complete survival information were included (Supplementary Table 16). We split the dataset randomly, with 534 (80%) patients for fine-tuning and 134 (20%) reserved as a test set.
  - **Verification Command (`.`):** `python3 analysis/verify_brainiac.py` (exit `0` — UPENN-GBM total: 671, included: 668 | text split: 534+134=668 | Fig. 2d/4 captions: 545+134=679 (+8 above total).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified: text states 668 of 671 UPENN-GBM patients split 534+134=668, while Fig. 2d and Fig. 4a-c captions report ntrain=545 and ntest=134 (sum=679, exceeding the 671 total cohort). Confirmed as CONSENSUS_FLAW (minor).
  - **Anchor (Section 'Overall survival prediction' (sec:sec6), `text`, `parsed/paper.md`):**
    > Of 671 patients in total, 668 patients with complete survival information were included (Supplementary Table 16). We split the dataset randomly, with 534 (80%) patients for fine-tuning and 134 (20%) reserved as a test set.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
