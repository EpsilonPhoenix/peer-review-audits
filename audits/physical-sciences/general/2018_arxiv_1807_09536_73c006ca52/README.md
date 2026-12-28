# Audit Report: End-to-End Incremental Learning

## Executive Summary

- **Paper ID:** `arxiv_1807_09536_73c006ca52`
- **Status:** `completed`
- **Authors:** Francisco M. Castro, Manuel J. Marín-Jiménez, Nicolás Guil, Cordelia Schmid, Karteek Alahari
- **Year:** 2018
- **Venue:** Lecture notes in computer science
- **Discipline:** Physical Sciences
- **DOI:** `10.1007/978-3-030-01258-8_15`
- **arXiv ID:** `1807.09536`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** Controlled benchmark evaluation of end-to-end incremental CNN training (cross-distilled loss + representative memory + balanced fine-tuning) against iCaRL, Hybrid1, LwF.MC, and GEM on CIFAR-100 (5 random class orders) and ImageNet ILSVRC-2012 (1 run)
- **Generated At:** 2026-12-28 21:49:07 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 2 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 2 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Evaluation on CIFAR-100, Fixed memory size; Table 1(a)] (Tables: table_1): On CIFAR-100 with fixed memory K=2000, Our-CNN outperforms iCaRL, Hybrid1, and LwF.MC for 2, 5, 10, and 20 classes per incremental step (63.8, 63.4, 63.6, 63.7 vs iCaRL 54.1, 57.8, 60.5, 62.0), with paired t-test p-values < 0.01 (0.00005, 0.0005, 0.003, 0.0077), and is 1.0% lower than iCaRL at 50 classes/step (60.8 vs 61.8, p=0.9886).
  > The corresponding $p$-values are $0.00005$, $0.0005$, $0.003$, $0.0077$, $0.9886$ for $2$, $5$, $10$, $20$, and $50$ classes respectively, which shows that the improvement of our method over iCaRL is statistically significant ($p < 0.01$) in all cases, except for $50$ classes where both methods show similar performance.
- **`C2`** [Evaluation on CIFAR-100, Fixed number of samples; Table 2(a)] (Tables: table_2): With a fixed number of exemplars per old class (50, 75, or 100) on CIFAR-100, Our-CNN outperforms iCaRL and Hybrid1 across all tested step sizes (5, 10, 20 classes/step), reaching 68.6% at 5 classes/100 exemplars vs iCaRL 62.2%.
  > Comparing the results between Our-CNN and the methods developed in \cite{rebuffi2017cvpr}, we see that in all scenarios our approach performs better.
- **`C3`** [Evaluation on CIFAR-100, Ablation studies]: In the CIFAR-100 sample selection ablation (10 classes/step), herding achieves 63.6%, random selection 63.1%, and histogram selection 59.1%.
  > From the results (herding: $63.6%$, random: $63.1%$, and histogram: $59.1%$), herding and random selection strategies show the best performance.
- **`C4`** [Evaluation on ImageNet, Fixed memory size]: On ImageNet ILSVRC-2012 (1 execution, K=20000), the proposed method improves previous average incremental top-5 accuracy by more than 5% for both 10-class (100 classes total) and 100-class (1000 classes total) steps.
  > From the results, we observe that in both cases we establish a new \SOTA, improving the previous average results by more than $5%$.
- **`C5`** [Appendix A/B, A priori known task; Table 3] (Tables: table_3): Under the a priori known task setup on CIFAR-100, the proposed method outperforms GEM at all memory sizes (77.9 vs 48.0 at K=200; 86.1 vs 62.6 at K=1280; 88.4 vs 64.6 at K=2560; 90.7 vs 67.8 at K=5120).
  > As seen in the table, our approach performs better in all cases, specially when the memory size is small.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [HIGH] Undisclosed one-sided paired t-tests misinterpret significant iCaRL win at 50 classes (p=0.9886) as 'similar performance' (`tkt_2f5fd8a9459d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `statcheck_decision_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In the CIFAR-100 fixed memory experiment (n=5 runs, Table 1(a)), Our-CNN scores 60.8 ± 0.3 vs iCaRL 61.8 ± 0.4 at 50 classes/step (difference -1.0 pp), yet the authors report p = 0.9886 and conclude 'both methods show similar performance'. Across all mathematically possible paired correlations r in [-1, 1], SD_diff <= 0.3 + 0.4 = 0.7, forcing |t| >= 3.194 and a two-sided p <= 0.0331. The value p = 0.9886 can only arise from an undisclosed one-sided test (H1: Our-CNN > iCaRL), implying t = -3.598, a two-sided p = 0.0228 favoring iCaRL, and also pushing 20 classes/step above the claimed p < 0.01 threshold (two-sided p = 2 * 0.0077 = 0.0154).

**Evidence Anchors:**
- **Location:** Evaluation on CIFAR-100, Fixed memory size (`text`, file `parsed/paper.md`)
> To highlight the statistical significance of our method's performance compared to iCaRL, we performed a paired $t$-test on the results obtained for CIFAR-100. The corresponding $p$-values are $0.00005$, $0.0005$, $0.003$, $0.0077$, $0.9886$ for $2$, $5$, $10$, $20$, and $50$ classes respectively, which shows that the improvement of our method over iCaRL is statistically significant ($p < 0.01$) in all cases, except for $50$ classes where both methods show similar performance.

**Math / Logic Trace:**

For paired samples of size n=5 (df=4) with means m1, m2 and SDs s1, s2, the SD of differences satisfies |s1 - s2| <= SD_diff <= s1 + s2. At 50 classes/step (Table 1(a)): m1=60.8, s1=0.3, m2=61.8, s2=0.4, so diff=-1.0 and SD_diff <= 0.7. Thus |t| >= 1.0 / (0.7 / sqrt(5)) = 3.194, giving two-sided p <= 0.0331. Solving stats.t.sf(t, 4) = 0.9886 yields t = -3.598 (SD_diff = 0.621, within [0.1, 0.7]), so the two-sided p is 2*(1-0.9886) = 0.0228 favoring iCaRL. Similarly, doubling the undisclosed one-sided p at 20 classes/step (0.0077) yields two-sided p = 0.0154 > 0.01.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In the CIFAR-100 fixed memory experiment (n=5 runs, Table 1(a)), Our-CNN scores 60.8 ± 0.3 vs iCaRL 61.8 ± 0.4 at 50 classes/step (difference -1.0 pp), yet the authors report p = 0.9886 and conclude 'both methods show similar performance'. Across all mathematically possible paired correlations r in [-1, 1], SD_diff <= 0.3 + 0.4 = 0.7, forcing |t| >= 3.194 and a two-sided p <= 0.0331. The value p = 0.9886 can only arise from an undisclosed one-sided test (H1: Our-CNN > iCaRL), implying t = -3.598, a two-sided p = 0.0228 favoring iCaRL, and also pushing 20 classes/step above the claimed p < 0.01 threshold (two-sided p = 2 * 0.0077 = 0.0154).
  - **Anchor (Evaluation on CIFAR-100, Fixed memory size, `text`, `parsed/paper.md`):**
    > To highlight the statistical significance of our method's performance compared to iCaRL, we performed a paired $t$-test on the results obtained for CIFAR-100. The corresponding $p$-values are $0.00005$, $0.0005$, $0.003$, $0.0077$, $0.9886$ for $2$, $5$, $10$, $20$, and $50$ classes respectively, which shows that the improvement of our method over iCaRL is statistically significant ($p < 0.01$) in all cases, except for $50$ classes where both methods show similar performance.
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified using the correlation bounds |s1 - s2| <= SD_diff <= s1 + s2 for paired n=5 (df=4). At 50 classes/step (60.8±0.3 vs 61.8±0.4), the two-sided p-value cannot exceed 0.0331 under any pairing. Reporting p=0.9886 therefore necessarily reflects an undisclosed one-sided test (H1: Our-CNN > iCaRL), giving two-sided p=0.0228 in favor of iCaRL rather than 'similar performance', and doubling p=0.0077 at 20 classes/step gives two-sided p=0.0154 > 0.01. No footnote or appendix clarifies one-sided testing.

### [LOW] Distillation probability formula omits renormalization after exponentiating by 1/T (`tkt_e35849ded972`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Section 3.2 (Deep network, Cross-distilled loss function), the paper defines pdist_i and qdist_i as 'obtained by raising p_i and q_i to the exponent 1/T, as described in Hinton et al. (2014)'. Raising a probability vector to 1/T (with T=2) without dividing by the partition function sum_j p_j^(1/T) violates the probability simplex (sum != 1), unlike Hinton et al.'s temperature-scaled softmax exp(z_j/T) / sum_k exp(z_k/T).

**Evidence Anchors:**
- **Location:** Our Model, Deep network (Cross-distilled loss function) (`text`, file `parsed/paper.md`)
> They are obtained by raising $p_i$ and $q_i$ to the exponent $1/T$, as described in \cite{hinton2014nips}, where $T$ is the distillation parameter.

**Math / Logic Trace:**

Softmax with temperature T divides logits by T: softmax(z/T)_j = p_j^(1/T) / sum_k p_k^(1/T). Omitting the renormalization constant Z = sum_k p_k^(1/T) yields vectors summing to Z > 1 for T > 1 (e.g., Z = 1.8539 for p = [0.91, 0.01, ..., 0.01] and T=2), which is not a valid probability distribution.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Section 3.2 (Deep network, Cross-distilled loss function), the paper defines pdist_i and qdist_i as 'obtained by raising p_i and q_i to the exponent 1/T, as described in Hinton et al. (2014)'. Raising a probability vector to 1/T (with T=2) without dividing by the partition function sum_j p_j^(1/T) violates the probability simplex (sum != 1), unlike Hinton et al.'s temperature-scaled softmax exp(z_j/T) / sum_k exp(z_k/T).
  - **Anchor (Our Model, Deep network (Cross-distilled loss function), `text`, `parsed/paper.md`):**
    > They are obtained by raising $p_i$ and $q_i$ to the exponent $1/T$, as described in \cite{hinton2014nips}, where $T$ is the distillation parameter.
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified verbatim in Section 3.2. Raising softmax probabilities p_i, q_i to 1/T without explicitly renormalizing produces unnormalized vectors summing to Z > 1 for T > 1, which differs from Hinton et al. (2014)'s temperature-scaled softmax exp(z_j/T)/sum_k exp(z_k/T). Remains a minor notational/mathematical error that likely reflects shorthand rather than the actual MatConvNet implementation.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
