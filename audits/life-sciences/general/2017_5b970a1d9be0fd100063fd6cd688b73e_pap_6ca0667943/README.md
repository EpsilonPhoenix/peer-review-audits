# Audit Report: 5b970a1d9be0fd100063fd6cd688b73e-Paper

## Executive Summary

- **Paper ID:** `5b970a1d9be0fd100063fd6cd688b73e_pap_6ca0667943`
- **Status:** `completed`
- **Authors:** Neil M. Gallagher, Kyle Ulrich, Austin Talbot, Kafui Dzirasa, Lawrence Carin, David Carlson
- **Year:** 2017
- **Venue:** neural information processing systems
- **Discipline:** Life Sciences
- **Paper Type:** `methodological`
- **Identification Strategy:** Methodological proposal (Cross-Spectral Factor Analysis, CSFA, and discriminative CSFA, dCSFA) evaluated on synthetic Gaussian-process LFP data (KL divergence) and a 26-mouse multi-site LFP dataset (14 WT, 12 CLOCKΔ19; 6 held-out test mice) for genotype (AUROC) and behavioral context (% accuracy) classification.
- **Generated At:** 2026-12-28 22:26:55 UTC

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

- **`C1`** [Abstract; Section 3.2; Table 1] (Tables: table_1): The paper claims CSFA provides 'similar performance' in classifying mouse genotype and behavioral context compared to commonly used approaches (FFT+PCA and Welch+PCA).
  > The proposed approach empirically allows similar performance in classifying mouse genotype and behavioral context when compared to commonly used approaches that lack the interpretability of CSFA.
- **`C2`** [Section 3.2; Table 1] (Tables: table_1): When constrained to 3 features, supervised dCSFA-3 outperforms unsupervised Welch+PCA-3 on both genotype (0.741 vs 0.528 AUROC) and behavioral context (70.7% vs 54.7% accuracy).
  > If we constrain our classifier to use only a few of the learned features, dCSFA features significantly outperform features from the best comparison method.
- **`C3`** [Section 3.1]: On synthetic data, CSFA achieves lower average KL divergence (5466.8, sd 49.5) than a constant-covariance mean estimate (7560.2, sd 17.9), p < 2e-308 (Wilcoxon rank-sum test).
  > CSFA had an average divergence of 5466.8 (std. dev. of 49.5) compared to 7560.2 (std. dev. of 17.9) for the mean estimate.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [MEDIUM] Abstract claims 'similar performance' to common baselines, but CSFA trails Welch+PCA by 0.237 AUROC (p=0.0005) on genotype (`tkt_caed8cf36e82`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The Abstract states that CSFA 'empirically allows similar performance in classifying mouse genotype and behavioral context when compared to commonly used approaches'. While CSFA (0.685) beats FFT+PCA (0.632) on genotype, it substantially underperforms the stronger baseline Welch+PCA (0.922 [0.013]) on both tasks: by 0.237 AUROC on genotype (Welch+PCA 0.922 vs CSFA 0.685, z=3.47, p=0.0005; vs dCSFA 0.731, diff=0.191, z=2.92, p=0.0035) and by 4.7 percentage points on behavioral context (87.5% vs 82.8%, z=2.69, p=0.0072; vs dCSFA 83.1%, diff=4.4 pp, z=2.72, p=0.0065). Note that the 3-feature comparison (dCSFA-3 vs Welch+PCA-3) does strongly favor dCSFA-3 on behavioral context (70.7% vs 54.7%, z=8.24), though it is borderline on genotype (0.741 vs 0.528, z=1.96, p=0.050).

**Evidence Anchors:**
- **Location:** Abstract (`text`)
> The proposed approach empirically allows similar performance in classifying mouse genotype and behavioral context when compared to commonly used approaches that lack the interpretability of CSFA.
- **Location:** Table 1 (`text`)
> Welch + PCA 0.922 [0.013] 87.5 [1.5]
- **Location:** Table 1 (`text`)
> CSFA 0.685 [0.067] 82.8 [0.9]

**Math / Logic Trace:**

Independent z-tests using reported means and SEs from Table 1:
- Genotype AUROC (Welch+PCA vs CSFA): (0.922 - 0.685)/sqrt(0.013^2 + 0.067^2) = 0.237/0.06825 = 3.47, p=0.00052.
- Genotype AUROC (Welch+PCA vs dCSFA): 0.191/0.06531 = 2.92, p=0.00345.
- Behavior % (Welch+PCA vs CSFA): 4.7/sqrt(1.5^2 + 0.9^2) = 2.69, p=0.00721.
- Behavior % (Welch+PCA vs dCSFA): 4.4/sqrt(1.5^2 + 0.6^2) = 2.72, p=0.00646.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_p13_t1.py
```
- **Observed Summary:** Confirmed Welch+PCA significantly outperforms CSFA on both genotype (diff=0.237 AUROC, z=3.47, p=0.00052) and behavioral context (diff=4.7 pp, z=2.69, p=0.00721).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The Abstract states that CSFA 'empirically allows similar performance in classifying mouse genotype and behavioral context when compared to commonly used approaches'. While CSFA (0.685) beats FFT+PCA (0.632) on genotype, it substantially underperforms the stronger baseline Welch+PCA (0.922 [0.013]) on both tasks: by 0.237 AUROC on genotype (Welch+PCA 0.922 vs CSFA 0.685, z=3.47, p=0.0005; vs dCSFA 0.731, diff=0.191, z=2.92, p=0.0035) and by 4.7 percentage points on behavioral context (87.5% vs 82.8%, z=2.69, p=0.0072; vs dCSFA 83.1%, diff=4.4 pp, z=2.72, p=0.0065). Note that the 3-feature comparison (dCSFA-3 vs Welch+PCA-3) does strongly favor dCSFA-3 on behavioral context (70.7% vs 54.7%, z=8.24), though it is borderline on genotype (0.741 vs 0.528, z=1.96, p=0.050).
  - **Anchor (Abstract, `text`):**
    > The proposed approach empirically allows similar performance in classifying mouse genotype and behavioral context when compared to commonly used approaches that lack the interpretability of CSFA.
  - **Anchor (Table 1, `text`):**
    > Welch + PCA 0.922 [0.013] 87.5 [1.5]
  - **Anchor (Table 1, `text`):**
    > CSFA 0.685 [0.067] 82.8 [0.9]
  - **Verification Command (`analysis`):** `python3 verify_p13_t1.py` (exit `0` — Confirmed Welch+PCA significantly outperforms CSFA on both genotype (diff=0.237 AUROC, z=3.47, p=0.00052) and behavioral context (diff=4.7 pp, z=2.69, p=0.00721).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 1 and Abstract: while CSFA (0.685) beats FFT+PCA (0.632) on genotype and dCSFA-3 strongly outperforms Welch+PCA-3 under the 3-feature constraint (70.7% vs 54.7% behavior accuracy), both CSFA (0.685, z=3.47, p=0.0005) and dCSFA (0.731, z=2.92, p=0.0035) trail Welch+PCA (0.922) substantially on genotype AUROC, and trail by 4.4-4.7 pp on behavioral context. Confirmed as a genuine minor overstatement in the Abstract.
  - **Anchor (Abstract, `text`):**
    > The proposed approach empirically allows similar performance in classifying mouse genotype and behavioral context when compared to commonly used approaches that lack the interpretability of CSFA.
  - **Anchor (Table 1, `text`):**
    > Welch + PCA 0.922 [0.013] 87.5 [1.5]
  - **Verification Command (`analysis`):** `python3 verify_p13_t1.py` (exit `0` — Confirmed Welch+PCA beats CSFA by 0.237 AUROC (p=0.00052) and 4.7 pp (p=0.00721).)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
