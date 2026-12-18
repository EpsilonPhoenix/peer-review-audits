# Audit Report: Learning Transferable Features with Deep Adaptation Networks

## Executive Summary

- **Paper ID:** `10_48550_arxiv_1502_02791_f4e59480b2`
- **Status:** `completed`
- **Authors:** Mingsheng Long, Cao, Yue, Jianmin Wang, Michael I. Jordan
- **Year:** 2015
- **Venue:** International Conference on Machine Learning
- **Discipline:** Physical Sciences
- **DOI:** `10.48550/arxiv.1502.02791`
- **arXiv ID:** `1502.02791`
- **Paper Type:** `methodological`
- **Identification Strategy:** Benchmark experiments (no causal identification): DAN (fine-tuned AlexNet pretrained on ImageNet, MK-MMD adaptation on fc6-fc8, updated by mini-batch SGD and quadratic-program multi-kernel selection) compared head-to-head against CNN, LapCNN, DDC, TCA and GFK on 6 Office-31 and 6 Office-10+Caltech-10 unsupervised transfer tasks plus the classic semi-supervised protocol in Table 3; ablation variants DAN7, DAN8 and DANSK isolate single-layer and single-kernel effects.
- **Generated At:** 2026-12-17 23:28:01 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 4 total (4 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 2 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 1 |
| Total Tickets | 3 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 4.2 and Table 1 (p.7)] (Tables: Table 1): On Office-31 unsupervised domain adaptation, DAN attains the highest average accuracy (72.9%) across the six transfer tasks, outperforming DDC (70.6%), DANSK (71.5%), DAN8 (71.3%), DAN7 (71.1%) and the fine-tuned CNN baseline (70.1%), with the largest gain on A->W (68.5% vs 61.8% for DDC).
  > We can observe that DAN significantly outperforms the comparison methods on most
transfer tasks, and achieves comparable performance on the
- **`C2`** [Section 4.2 and Table 2 (p.7)] (Tables: Table 2): On Office-10 + Caltech-10 unsupervised domain adaptation, DAN attains the highest average accuracy (87.3%) across the six transfer tasks, outperforming DDC (84.6%), DAN8 (86.4%), DANSK (85.5%) and CNN (84.0%).
  > Table 2. Accuracy on Office-10 + Caltech-10 dataset with standard unsupervised adaptation protocol (Gong et al., 2013).
- **`C3`** [Section 4.2 and Table 3 (p.7)] (Tables: Table 3): Under the classic Saenko et al. protocol on Office-31 (A->W, D->W, W->D), DAN beats DDC both unsupervised (Average 84.9% vs 81.2%) and semi-supervised (Average 93.1% vs 91.9%), as reported in the two DDC/DAN row pairs of Table 3.
  > Table 3. Accuracy on Office-31 dataset with classic unsupervised
and semi-supervised adaptation protocols (Saenko et al., 2010).
- **`C4`** [Section 4.2, Tables 1-2, ablation discussion (pp.8-9)] (Tables: Table 1, Table 2): Both components are needed: single-layer multi-kernel variants (DAN7, DAN8) and the multi-layer single-kernel variant (DANSK) each beat single-layer single-kernel DDC, and combining multi-layer adaptation with multi-kernel MMD (full DAN) gives the best accuracy on both benchmarks.
  > As expected, DAN obtains the best performance by jointly
exploring multi-layer adaptation with multi-kernel MMD.
- **`C5`** [Section 3.3, Theorem 1 and equation (9); Section 3.2 on linear-time unbiased estimate]: Theoretically, the expected target risk is bounded by source risk plus twice the MK-MMD discrepancy plus a constant (Theorem 1: epsilon_t <= epsilon_s + 2 d_k(p,q) + C), so explicitly minimising multi-layer MK-MMD is claimed to lower the target-risk bound; the paper also claims a linear-time unbiased MK-MMD estimate (O(n) vs O(n^2) pairwise computation) enabling mini-batch SGD training.
  > Theorem 1 Let θ ∈H be a hypothesis, ǫs(θ) and ǫt(θ) be
the expected risks of source and target respectively, then
ǫt(θ) ⩽ǫs(θ) + 2dk(p, q) + C,

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [HIGH] Theorem 1 proof either fails its key equality or yields a trivial bound (`tkt_c6e58dba8ea7`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.3 presents Theorem 1 as a guarantee that lowering the multi-kernel distance lowers an upper bound on target error, and says minimizing that distance in several layers can decrease the bound. The proof sketch does not establish a useful version of that guarantee. Equation (10) defines the divergence using binary two-sample classifiers, but the last step of equation (11) replaces their optimum with 2(1+d_k)+C1. For two point masses with a wide Gaussian kernel (d_k=0.141069 in the verification script), the binary-classifier expression in equation (11) is 6.000000, not 2.282137 before the estimation term C1. If instead that last step is accepted as an inequality, the constant absorbed into Theorem 1 must be at least 2, so even with zero source risk and zero distance the right-hand side is at least 2, although an error probability cannot exceed 1. Either the equality step is false for the classifiers defined in equation (10), or the resulting bound is trivial; neither case shows that minimizing the distance lowers a meaningful target-risk bound. This removes the advertised theoretical guarantee for claim C5, while leaving the benchmark table arithmetic unchanged.

**Evidence Anchors:**
- **Location:** Section 3.3, Theorem 1 and equation (9) (p.5) (`text`)
> Theorem 1 Let θ ∈H be a hypothesis, ǫs(θ) and ǫt(θ) be
> the expected risks of source and target respectively, then
> ǫt(θ) ⩽ǫs(θ) + 2dk(p, q) + C,
- **Location:** Section 3.3, equation (11) (p.5) (`text`)
> = 2 (1 + dk(p, q)) + C1,
- **Location:** Section 3.3, proof sketch of Theorem 1 (p.5) (`text`)
> By explicitly
> minimizing MK-MMD in multiple layers, the features and
> classifier learned by the proposed DAN model can decrease
> the upper bound on target risk.

**Math / Logic Trace:**

1) Eq. (10) defines dH with binary eta and probabilities Pr[eta=1], so dH is in [0,2]. 2) Eq. (11) then switches, without justification, between that binary eta (with linear losses L[eta=1]=-eta, L[eta=-1]=eta) and a real-valued RKHS scorer whose supremum over a unit ball equals the MMD distance d_k; maximizing over binary classifiers is not the same operation, and the chain also moves from the empirical divergence plus an undefined C1 to the population d_k. 3) Counterexample in the script: p=delta_0, q=delta_1, Gaussian kernel exp(-||x-y||^2/100). Then d_k=sqrt(2-2e^(-0.01))=0.141069 and 2(1+d_k)=2.282137, already above the maximum possible dH=2. For the separating +-1 classifier the Eq. (11) loss sum is -2, so its middle expression is 2(1-(-2))=6.000000, not 2.282137 (difference 3.717863 before C1). 4) Vacuity: chaining eps_t <= eps_s+dH+C0 with the stated bound forces eps_t <= eps_s+2d_k+(2+C0+C1). Theorem 1's constant therefore absorbs at least 2; since risks are probabilities in [0,1], the bound exceeds 1 even at eps_s=d_k=0 and can never be informative. The proof as written thus cannot support the claim that explicitly minimizing MK-MMD decreases a useful upper bound on target risk.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.3 presents Theorem 1 as a guarantee that lowering the multi-kernel distance lowers an upper bound on target error, and says minimizing that distance in several layers can decrease the bound. The proof sketch does not establish a useful version of that guarantee. Equation (10) defines the divergence using binary two-sample classifiers, but the last step of equation (11) replaces their optimum with 2(1+d_k)+C1. For two point masses with a wide Gaussian kernel (d_k=0.141069 in the verification script), the binary-classifier expression in equation (11) is 6.000000, not 2.282137 before the estimation term C1. If instead that last step is accepted as an inequality, the constant absorbed into Theorem 1 must be at least 2, so even with zero source risk and zero distance the right-hand side is at least 2, although an error probability cannot exceed 1. Either the equality step is false for the classifiers defined in equation (10), or the resulting bound is trivial; neither case shows that minimizing the distance lowers a meaningful target-risk bound. This removes the advertised theoretical guarantee for claim C5, while leaving the benchmark table arithmetic unchanged.
  - **Anchor (Section 3.3, Theorem 1 and equation (9) (p.5), `text`):**
    > Theorem 1 Let θ ∈H be a hypothesis, ǫs(θ) and ǫt(θ) be
    > the expected risks of source and target respectively, then
    > ǫt(θ) ⩽ǫs(θ) + 2dk(p, q) + C,
  - **Anchor (Section 3.3, equation (11) (p.5), `text`):**
    > = 2 (1 + dk(p, q)) + C1,
  - **Anchor (Section 3.3, proof sketch of Theorem 1 (p.5), `text`):**
    > By explicitly
    > minimizing MK-MMD in multiple layers, the features and
    > classifier learned by the proposed DAN model can decrease
    > the upper bound on target risk.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. I re-ran the counterexample and checked Section 3.3 in full; no appendix, footnote, limitations passage, or later discussion (Sections 4.2-4.3, Conclusion) qualifies Equations (10)-(11). Equation (10)'s eta is a binary two-sample classifier (Pr[eta=1], so dH is at most 2), but the last step of Equation (11) replaces the infimum over that binary class with -dk(p,q), which is the optimum for a real-valued RKHS scorer over a unit ball - a different optimisation with no justification in the text. For p=delta_0, q=delta_1 with Gaussian gamma=100, dk=0.141069 and 2(1+dk)=2.282137, while the separating binary eta attains loss sum -2 and gives Equation (11)'s middle expression 6.000000 (difference 3.717863 before C1; C1 is already used as the empirical-estimation term in the first inequality, and with large samples cannot supply a distribution-dependent 3.718). If the last step is instead read as an inequality whose slack is absorbed into Theorem 1's constant, that constant must absorb at least 2 (the C0 ideal-risk term and the C1 estimation term described in the text are nonnegative), so the bound is at least 2 even at zero source risk and zero distance, although a risk probability cannot exceed 1 - i.e. vacuous. Either way the sketch does not establish the advertised useful guarantee (claim C5) that minimising MK-MMD decreases an informative upper bound on target risk. Calling it a proof sketch does not rescue that guarantee; benchmark table arithmetic is not in dispute.
  - **Anchor (Section 3.3, Theorem 1 and equation (9) (p.5), `text`):**
    > Theorem 1 Let θ ∈H be a hypothesis, ǫs(θ) and ǫt(θ) be
    > the expected risks of source and target respectively, then
    > ǫt(θ) ⩽ǫs(θ) + 2dk(p, q) + C,
  - **Anchor (Section 3.3, equation (11) (p.5), `text`):**
    > = 2 (1 + dk(p, q)) + C1,
  - **Anchor (Section 3.3, proof sketch of Theorem 1 (p.5), `text`):**
    > By explicitly
    > minimizing MK-MMD in multiple layers, the features and
    > classifier learned by the proposed DAN model can decrease
    > the upper bound on target risk.
  - **Verification Command (`analysis`):** `python3 << 'PY'
import math

# Counterexample to the last equality in Eq. (11) of Theorem 1, and a vacuity check.
# Paper formulas used: Eq. (10) dH = 2*sup|Pr_p[eta=1]-Pr_q[eta=1]| (range 0..2);
# Eq. (11) ends "= 2 (1 + dk(p, q)) + C1"; Gaussian kernel in Sec. 3.2 is
# ku(xi,xj)=exp(-||xi-xj||^2/gammau). Take p=delta_0, q=delta_1, gamma=100.
gamma = 100.0
k01 = math.exp(-1.0 / gamma)          # k(0,1); k(0,0)=k(1,1)=1
dk_sq = 1.0 + 1.0 - 2.0 * k01         # MMD^2 for the two point masses
dk = math.sqrt(dk_sq)
rhs11_without_C1 = 2.0 * (1.0 + dk)   # Eq. (11), before the estimation term C1
# Binary eta in Eq. (10): eta(0)=1, eta(1)=-1 separates perfectly.
# Linear losses in Eq. (11): L[eta=1]=-eta=-1 on source, L[eta=-1]=eta=-1 on target.
inf_loss_sum = -1.0 + -1.0            # this eta attains the infimum [-2, 2] range minimum
binary_expr = 2.0 * (1.0 - inf_loss_sum)  # Eq. (11) middle expression for binary eta
print(f"dk={dk:.6f}")
print(f"Eq11 RHS without C1 = 2*(1+dk) = {rhs11_without_C1:.6f}")
print(f"Eq10 dH maximum = 2.000000")
print(f"binary-eta Eq11 middle expression = {binary_expr:.6f}")
print(f"difference (binary expr - RHS without C1) = {binary_expr-rhs11_without_C1:.6f}")
# If Eq. (11) held, combining with eps_t <= eps_s + dH + C0 forces
# eps_t <= eps_s + 2*dk + (2 + C0 + C1): the constant in Theorem 1 is at least 2.
# Risks are probabilities in [0,1], so the resulting bound always exceeds 1.
for dk_val in (0.0, dk, 0.5, 1.0):
    print(f"dk={dk_val:.6f} -> min theorem RHS with eps_s=0 and forced constant>=2: {2.0*dk_val+2.0:.6f} (>1, trivial)")
PY` (exit `0` — dk=0.141069; Eq11 RHS without C1 = 2*(1+dk) = 2.282137; Eq10 dH maximum = 2.000000; binary-eta Eq11 middle expression = 6.000000; difference = 3.717863; dk=0.000000 -> min theorem RHS with eps_s=0 and forced constant>=2: 2.000000 (>1, trivial))

### [MEDIUM] Matching overall feature distributions cannot by itself align the label rule (`tkt_0ec2707064f3`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.1 says that jointly adapting the representation layers and the classifier layer could essentially bridge the discrepancy in both the overall feature distribution and the labeling rule given the features. DAN's penalty, however, only pushes the overall (unconditional) source and target representation distributions toward each other at fc6-fc8; it does not use target labels to align the labeling rule. Overall-distribution equality does not imply labeling-rule equality: in the verification script's two-point example, the feature is uniform in both domains, so the population distance between the feature distributions is exactly 0 for every kernel and the prediction distribution is also uniform in both domains, yet P(y=1|h=0) is 0 in the source and 1 in the target (difference 1.0) and a source-perfect classifier scores 0 on the target. Bridging the conditional discrepancy would need an extra stated assumption, such as the same labeling rule given the representation in both domains. This is a localized overstatement of the method's rationale and does not by itself contradict the reported benchmark accuracies.

**Evidence Anchors:**
- **Location:** Section 3.1, discussion of multi-layer adaptation (p.4) (`text`)
> jointly adapting the representation layers and the classifier layer, we could essentially bridge the
> domain discrepancy underlying both the marginal distribution and the conditional distribution, which is crucial for
> domain adaptation (Zhang et al., 2013).
- **Location:** Section 3.1, DAN objective description (p.3) (`text`)
> require the distributions of the source and target to become similar under
> the hidden representations of fully connected layers

**Math / Logic Trace:**

Let h in {0,1} with P_s(h)=P_t(h)=(1/2,1/2). For any kernel k, E_ss k = E_tt k = E_st k = 0.683940 (Gaussian, gamma=1, in the script), so population MMD^2 = E_ss+E_tt-2E_st = 0.000000. The classifier trained on the source predicts y=h. On the source (y=h) its accuracy is 1.0; on the target (y=1-h) its accuracy is 0.0, even though the representation distribution and the prediction distribution (uniform in both domains, hence also zero fc8-score MMD) are identical across domains. The conditional label probabilities differ maximally: |P_s(y=1|h=0)-P_t(y=1|h=0)| = |0-1| = 1.0. Therefore minimizing the paper's unconditional per-layer MMD terms cannot in general bridge conditional discrepancy; the Section 3.1 statement needs an additional invariance assumption that the paper does not state.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.1 says that jointly adapting the representation layers and the classifier layer could essentially bridge the discrepancy in both the overall feature distribution and the labeling rule given the features. DAN's penalty, however, only pushes the overall (unconditional) source and target representation distributions toward each other at fc6-fc8; it does not use target labels to align the labeling rule. Overall-distribution equality does not imply labeling-rule equality: in the verification script's two-point example, the feature is uniform in both domains, so the population distance between the feature distributions is exactly 0 for every kernel and the prediction distribution is also uniform in both domains, yet P(y=1|h=0) is 0 in the source and 1 in the target (difference 1.0) and a source-perfect classifier scores 0 on the target. Bridging the conditional discrepancy would need an extra stated assumption, such as the same labeling rule given the representation in both domains. This is a localized overstatement of the method's rationale and does not by itself contradict the reported benchmark accuracies.
  - **Anchor (Section 3.1, discussion of multi-layer adaptation (p.4), `text`):**
    > jointly adapting the representation layers and the classifier layer, we could essentially bridge the
    > domain discrepancy underlying both the marginal distribution and the conditional distribution, which is crucial for
    > domain adaptation (Zhang et al., 2013).
  - **Anchor (Section 3.1, DAN objective description (p.3), `text`):**
    > require the distributions of the source and target to become similar under
    > the hidden representations of fully connected layers
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. DAN's objective (Equation 4, Section 3.1) adds only unconditional MK-MMD terms between source and target representation distributions at fc6-fc8 to the source supervised risk; it never uses target labels. I searched the full text for any stated invariance assumption for the labelling rule given the representation (and checked the discussion, tables and conclusion; there is no limitations section or appendix qualifying the sentence): none is stated. The two-point counterexample is realisable at a DAN optimum: the representation h is uniform on {0,1} in both domains, so every kernel expectation is 0.683940 (Gaussian, gamma=1), population MMD^2 = 0.000000 for every kernel, and the fc8 prediction marginal is also uniform in both domains, yet P_s(y=1|h=0)=0 versus P_t(y=1|h=0)=1 (difference 1.0) and the source-perfect classifier scores 0.0 on the target. Matching unconditional distributions at fc6-fc8 therefore cannot in general bridge the conditional discrepancy, contrary to the Section 3.1 motivation; an extra assumption such as an invariant labelling rule given the representation would be needed. This is a minor, localised overstatement of the rationale (claim C5) and does not by itself contradict the reported benchmark accuracies.
  - **Anchor (Section 3.1, discussion of multi-layer adaptation (p.4), `text`):**
    > jointly adapting the representation layers and the classifier layer, we could essentially bridge the
    > domain discrepancy underlying both the marginal distribution and the conditional distribution, which is crucial for
    > domain adaptation (Zhang et al., 2013).
  - **Anchor (Section 3.1, DAN objective description (p.3), `text`):**
    > require the distributions of the source and target to become similar under
    > the hidden representations of fully connected layers
  - **Verification Command (`analysis`):** `python3 << 'PY'
# Toy example: identical marginal distributions of the representation (and of
# classifier predictions) in source and target, but opposite label rules.
# X/h takes values 0,1 with probability 1/2 each in BOTH domains.
# Source label y=h; target label y=1-h. DAN's Eq. (4) penalty matches only the
# marginal distributions of each layer representation, D_s^l vs D_t^l.
import math

vals = [0, 1]
probs = [0.5, 0.5]
gamma = 1.0
def kern(a, b):
    return math.exp(-((a - b) ** 2) / gamma)

def expect_kernel(probs_a, probs_b):
    return sum(pa * pb * kern(a, b) for a, pa in zip(vals, probs_a) for b, pb in zip(vals, probs_b))

ss = expect_kernel(probs, probs)   # E_s E_s k(h,h')
tt = expect_kernel(probs, probs)   # E_t E_t k(h,h')  (same marginal)
st = expect_kernel(probs, probs)   # E_s E_t k(h,h')  (same marginal)
mmd_sq = ss + tt - 2.0 * st
# Conditional difference at h=0: P_s(y=1|h=0)=0, P_t(y=1|h=0)=1.
cond_diff_h0 = abs(0.0 - 1.0)
# Source-trained classifier predicts y=h: perfect on source, always wrong on target.
acc_source = sum(p for h, p in zip(vals, probs) if h == h)  # predicted h, source label h
acc_target = sum(p for h, p in zip(vals, probs) if h == 1 - h)  # predicted h, target label 1-h
print(f"E_ss k = {ss:.6f}")
print(f"E_tt k = {tt:.6f}")
print(f"E_st k = {st:.6f}")
print(f"population MMD^2 (any kernel, identical marginals) = {mmd_sq:.6f}")
print(f"|P_s(y=1|h=0) - P_t(y=1|h=0)| = {cond_diff_h0:.1f}")
print(f"source-trained classifier accuracy: source={acc_source:.1f} target={acc_target:.1f}")
print("Prediction marginal is uniform in both domains, so fc8-score MMD is also 0.")
PY` (exit `0` — E_ss k = 0.683940; E_tt k = 0.683940; E_st k = 0.683940; population MMD^2 = 0.000000; |P_s(y=1|h=0) - P_t(y=1|h=0)| = 1.0; source-trained classifier accuracy: source=1.0 target=0.0)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 1)

Preserved for precision auditing, false-positive analysis, and prompt tuning.

<details>
<summary>Expand 1 withdrawn ticket(s)</summary>

### [MEDIUM] 'Significantly outperforms' is not supported by the reported errors for most individual tasks (`tkt_5e159b143dc6`)

- **Verdict:** `WITHDRAWN`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 4.2 says DAN significantly outperforms the comparison methods on most transfer tasks. Section 4.1 calls the table values after the plus-minus signs standard errors, but the paper never states how many runs or splits produced them, whether runs were paired across methods, or any statistical test. Treating the reported errors as independent standard errors (the only calculation a reader can reconstruct from the tables), DAN beats its nearest rival by more than 1.96 combined standard errors on only 4 of the 12 tasks in Table 1 and Table 2 (1 of 6 in Table 1 and 3 of 6 in Table 2), and it is not even the highest point estimate on W->D in Table 1 (LapCNN 99.1 versus DAN 99.0) or on C->A in Table 2 (LapCNN 92.1 versus DAN 92.0). The per-task 'significantly outperforms' wording is therefore unsupported as reported. DAN still has the highest printed Average in both tables and the Average arithmetic checks out, so this weakens the per-task significance wording for claims C1, C2 and the ablation claim C4 rather than the headline average rankings.

**Evidence Anchors:**
- **Location:** Section 4.2, Results and Discussion (p.7) (`text`)
> We can observe that DAN significantly outperforms the comparison methods on most
> transfer tasks, and achieves comparable performance on the
- **Location:** Section 4.1, Setup (p.6) (`text`)
> We compare the averages
> and standard errors of classification accuracy for each task.
- **Location:** Table 1, LapCNN row (p.7) (`table`)
> LapCNN | 60.4 ± 0.3 | 94.7 ± 0.5 | 99.1 ± 0.2 | 63.1 ± 0.6 | 51.6 ± 0.4 | 48.2 ± 0.5 | 69.5
- **Location:** Table 1, DAN row (p.7) (`table`)
> DAN | 68.5 ± 0.4 | 96.0 ± 0.3 | 99.0 ± 0.2 | 67.0 ± 0.4 | 54.0 ± 0.4 | 53.1 ± 0.3 | 72.9
- **Location:** Table 2, LapCNN row (p.7) (`table`)
> LapCNN | 83.6 ± 0.6 | 77.8 ± 0.5 | 80.6 ± 0.4 | 92.1 ± 0.3 | 81.6 ± 0.4 | 87.8 ± 0.4 | 83.9
- **Location:** Table 2, DAN row (p.7) (`table`)
> DAN | 86.0 ± 0.5 | 81.5 ± 0.3 | 82.0 ± 0.4 | 92.0 ± 0.3 | 92.0 ± 0.4 | 90.5 ± 0.2 | 87.3

**Math / Logic Trace:**

For each task the script takes the largest rival mean in that row of Table 1 or Table 2 and computes z=(mean_DAN-mean_rival)/sqrt(se_DAN^2+se_rival^2), with |z|>1.96 as the conventional 5% two-sided cutoff, treating the reported +- values as the standard errors named in Section 4.1 and the two methods' runs as independent (no pairing or run count is reported). Results: Table 1 beats the nearest rival at |z|>1.96 on 1/6 tasks (A->W z=+8.31; D->W +1.11; W->D -0.35 with LapCNN ahead 99.1 to 99.0; A->D +1.36; D->A +1.25; W->A +1.80). Table 2: 3/6 (A->C +2.23; W->C +1.40; D->C +0.40; C->A -0.24 with LapCNN ahead 92.1 to 92.0; C->W +2.65; C->D +2.77). Combined 4/12. Without the number of repetitions, seeds, or run pairing, no stronger paired test can be reconstructed from the paper, so the blanket 'significantly outperforms ... on most transfer tasks' statement is unverifiable and, under the reconstructable calculation, not supported against the nearest rivals that claims C1/C2/C4 rely on.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 4.2 says DAN significantly outperforms the comparison methods on most transfer tasks. Section 4.1 calls the table values after the plus-minus signs standard errors, but the paper never states how many runs or splits produced them, whether runs were paired across methods, or any statistical test. Treating the reported errors as independent standard errors (the only calculation a reader can reconstruct from the tables), DAN beats its nearest rival by more than 1.96 combined standard errors on only 4 of the 12 tasks in Table 1 and Table 2 (1 of 6 in Table 1 and 3 of 6 in Table 2), and it is not even the highest point estimate on W->D in Table 1 (LapCNN 99.1 versus DAN 99.0) or on C->A in Table 2 (LapCNN 92.1 versus DAN 92.0). The per-task 'significantly outperforms' wording is therefore unsupported as reported. DAN still has the highest printed Average in both tables and the Average arithmetic checks out, so this weakens the per-task significance wording for claims C1, C2 and the ablation claim C4 rather than the headline average rankings.
  - **Anchor (Section 4.2, Results and Discussion (p.7), `text`):**
    > We can observe that DAN significantly outperforms the comparison methods on most
    > transfer tasks, and achieves comparable performance on the
  - **Anchor (Section 4.1, Setup (p.6), `text`):**
    > We compare the averages
    > and standard errors of classification accuracy for each task.
  - **Anchor (Table 1, LapCNN row (p.7), `table`):**
    > LapCNN | 60.4 ± 0.3 | 94.7 ± 0.5 | 99.1 ± 0.2 | 63.1 ± 0.6 | 51.6 ± 0.4 | 48.2 ± 0.5 | 69.5
  - **Anchor (Table 1, DAN row (p.7), `table`):**
    > DAN | 68.5 ± 0.4 | 96.0 ± 0.3 | 99.0 ± 0.2 | 67.0 ± 0.4 | 54.0 ± 0.4 | 53.1 ± 0.3 | 72.9
  - **Anchor (Table 2, LapCNN row (p.7), `table`):**
    > LapCNN | 83.6 ± 0.6 | 77.8 ± 0.5 | 80.6 ± 0.4 | 92.1 ± 0.3 | 81.6 ± 0.4 | 87.8 ± 0.4 | 83.9
  - **Anchor (Table 2, DAN row (p.7), `table`):**
    > DAN | 86.0 ± 0.5 | 81.5 ± 0.3 | 82.0 ± 0.4 | 92.0 ± 0.3 | 92.0 ± 0.4 | 90.5 ± 0.2 | 87.3
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** Challenged as overstated and mis-specified. The ticket's 4/12 count uses the nearest rival among ALL other table rows, including DAN7, DAN8 and DANSK. But Section 4.1 defines the comparison/baseline methods as TCA, GFK, CNN, LapCNN and DDC, and only then introduces DAN7/DAN8/DANSK separately as variants of DAN evaluated to study efficacy - they are ablations of the proposed method, not the comparison methods named in the sentence. The ticket also truncates that sentence before its carve-out: DAN significantly outperforms on most tasks 'and achieves comparable performance on the easy transfer tasks, D->W and W->D', so those two exempted tasks should not be counted as failures (including W->D, LapCNN 99.1 vs DAN 99.0). Even granting the ticket its own independent-standard-error z>1.96 calculation (Section 4.1 calls the +/- values standard errors), against the paper-defined baselines DAN beats the nearest baseline significantly on 8/12 tasks (Table 1: 3/6; Table 2: 5/6) and on 8/10 after removing the author-exempted easy tasks, and has the highest point estimate on 10/12 (exceptions: exempted W->D and C->A, LapCNN 92.1 vs DAN 92.0). The 'only 4/12' figure and the title claim that significance is unsupported 'for most individual tasks' are therefore artefacts of the wrong rival pool and of ignoring the carve-out. The absence of repetition counts, pairing information or a named test is a reporting incompleteness, but on the ticket's own reconstructable calculation with the correct comparison set the 'most tasks' wording is supported; the ticket as written is wrong/overstated and leaves the average-accuracy claims C1/C2/C4 (whose arithmetic checks out) untouched in any case.
  - **Anchor (Section 4.1, Setup (p.6), `text`):**
    > We compare to a variety of methods: TCA (Pan et al.,
    > 2011), GFK (Gong et al., 2012), CNN (Krizhevsky et al.,
    > 2012),
    > LapCNN
    > (Weston et al.,
    > 2008),
    > and
    > DDC
    > (Tzeng et al., 2014).
  - **Anchor (Section 4.1, Setup (p.6), `text`):**
    > In order to study the efficacy of multi-layer adaptation and
    > multi-kernel MMD, we evaluate several variants of DAN:
  - **Anchor (Section 4.2, Results and Discussion (p.6), `text`):**
    > We can observe that DAN significantly outperforms the comparison methods on most
    > transfer tasks, and achieves comparable performance on the
    > easy transfer tasks, D →W and W →D, where source and
  - **Anchor (Section 4.1, Setup (p.6), `text`):**
    > For baseline methods, we follow the standard procedures
    > for model selection as explained in their respective papers.
  - **Anchor (Table 2, LapCNN row (p.7), `table`):**
    > | LapCNN | 83.6 ± 0.6 | 77.8 ± 0.5 | 80.6 ± 0.4 | 92.1 ± 0.3 | 81.6 ± 0.4 | 87.8 ± 0.4 | 83.9 |
  - **Anchor (Table 2, DAN row (p.7), `table`):**
    > | DAN | 86.0 ± 0.5 | 81.5 ± 0.3 | 82.0 ± 0.4 | 92.0 ± 0.3 | 92.0 ± 0.4 | 90.5 ± 0.2 | 87.3 |
  - **Verification Command (`analysis`):** `python3 << 'PY'
import math
# Means/SEs copied from Tables 1-2. Paper-defined comparison/baseline methods:
# TCA, GFK, CNN, LapCNN, DDC (Sec 4.1). DAN7/DAN8/DANSK are DAN variants, excluded here.
T1_EXT = {
 "TCA": [(21.5,0.0),(50.1,0.0),(58.4,0.0),(11.4,0.0),(8.0,0.0),(14.6,0.0)],
 "GFK": [(19.7,0.0),(49.7,0.0),(63.1,0.0),(10.6,0.0),(7.9,0.0),(15.8,0.0)],
 "CNN": [(61.6,0.5),(95.4,0.3),(99.0,0.2),(63.8,0.5),(51.1,0.6),(49.8,0.4)],
 "LapCNN": [(60.4,0.3),(94.7,0.5),(99.1,0.2),(63.1,0.6),(51.6,0.4),(48.2,0.5)],
 "DDC": [(61.8,0.4),(95.0,0.5),(98.5,0.4),(64.4,0.3),(52.1,0.8),(52.2,0.4)],
}
T1_DAN = [(68.5,0.4),(96.0,0.3),(99.0,0.2),(67.0,0.4),(54.0,0.4),(53.1,0.3)]
T2_EXT = {
 "TCA": [(42.7,0.0),(34.1,0.0),(35.4,0.0),(54.7,0.0),(50.5,0.0),(50.3,0.0)],
 "GFK": [(41.4,0.0),(26.4,0.0),(36.4,0.0),(56.2,0.0),(43.7,0.0),(42.0,0.0)],
 "CNN": [(83.8,0.3),(76.1,0.5),(80.8,0.4),(91.1,0.2),(83.1,0.3),(89.0,0.3)],
 "LapCNN": [(83.6,0.6),(77.8,0.5),(80.6,0.4),(92.1,0.3),(81.6,0.4),(87.8,0.4)],
 "DDC": [(84.3,0.5),(76.9,0.4),(80.5,0.2),(91.3,0.3),(85.5,0.3),(89.1,0.3)],
}
T2_DAN = [(86.0,0.5),(81.5,0.3),(82.0,0.4),(92.0,0.3),(92.0,0.4),(90.5,0.2)]
def nearest(ext, dan, j):
    name = max(ext, key=lambda m: ext[m][j][0])
    return name, ext[name][j]
total_sig=total_top=noneasy_sig=noneasy_total=0
for label, tasks, ext, dan in [("Table1",["A->W","D->W","W->D","A->D","D->A","W->A"],T1_EXT,T1_DAN),("Table2",["A->C","W->C","D->C","C->A","C->W","C->D"],T2_EXT,T2_DAN)]:
    sig=top=0
    for j,task in enumerate(tasks):
        rname,rval=nearest(ext,dan,j)
        z=(dan[j][0]-rval[0])/math.sqrt(dan[j][1]**2+rval[1]**2)
        if dan[j][0]>rval[0]: top+=1
        if z>1.96: sig+=1
        easy_exempt = (label=="Table1" and task in ("D->W","W->D"))
        if not easy_exempt:
            noneasy_total+=1
            if z>1.96: noneasy_sig+=1
        print(f"{label} {task}: DAN {dan[j][0]:.1f}+/-{dan[j][1]:.1f} vs nearest baseline {rname} {rval[0]:.1f}+/-{rval[1]:.1f} z={z:+.2f}")
    print(f"{label} vs baselines only: top {top}/6, z>1.96 {sig}/6")
    total_sig+=sig; total_top+=top
print(f"Combined vs baselines only: top {total_top}/12, z>1.96 {total_sig}/12")
print(f"Excluding author-exempted easy Table1 tasks D->W,W->D: z>1.96 {noneasy_sig}/{noneasy_total}")
PY` (exit `0` — Table1 vs baselines only: top 5/6, z>1.96 3/6; Table2 vs baselines only: top 5/6, z>1.96 5/6; Combined vs baselines only: top 10/12, z>1.96 8/12; Excluding author-exempted easy Table1 tasks D->W,W->D: z>1.96 8/10)
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `WITHDRAWN`
  - **Rationale:** WITHDRAWN because the Meta-Reviewer challenge genuinely invalidates the ticket as written. Invalidating EvidenceAnchors: Section 4.1 defines the comparison methods as TCA, GFK, CNN, LapCNN and DDC, and introduces DAN7/DAN8/DANSK separately as variants of DAN evaluated to study efficacy, not as the comparison methods in the Section 4.2 sentence; that sentence also contains the carve-out that DAN achieves comparable performance on the easy transfer tasks D->W and W->D, so those two tasks (including W->D, LapCNN 99.1 vs DAN 99.0) should not be counted as failures. My R1 4/12 count used the wrong rival pool (all table rows including the DAN variants) and counted the exempted easy tasks. Invalidating VerificationCommand: reproducing my own independent-standard-error calculation (z=(mean_DAN-mean_nearest)/sqrt(se_DAN^2+se_rival^2), |z|>1.96, with Section 4.1 calling the +/- values standard errors) against the paper-defined baselines gives Table 1 top 5/6 and z>1.96 3/6, Table 2 top 5/6 and z>1.96 5/6, combined top 10/12 and z>1.96 8/12, and 8/10 after removing the author-exempted D->W and W->D tasks; the all-rivals pool reproduces the R1 4/12 figure, confirming the discrepancy is the pool/carve-out choice. The Meta-Reviewer command reported the same observed summary (Table1 top 5/6, z>1.96 3/6; Table2 top 5/6, z>1.96 5/6; combined top 10/12, z>1.96 8/12; excluding easy tasks 8/10). The remaining reporting gap (no run count, pairing, or named test stated) does not sustain this ticket as written, because on the reconstructable calculation with the correct comparison set the 'significantly outperforms ... on most transfer tasks' wording is supported for 8/10 non-exempt tasks, and the highest point estimate holds on 10/12 tasks (exceptions: exempted W->D and C->A, LapCNN 92.1 vs DAN 92.0). The ticket title and headline 4/12 claim are therefore withdrawn; this does not affect the Average rankings in C1/C2/C4, whose arithmetic was not challenged on this point.
  - **Anchor (Section 4.1, Setup (p.6), `text`):**
    > We compare to a variety of methods: TCA (Pan et al.,
    > 2011), GFK (Gong et al., 2012), CNN (Krizhevsky et al.,
    > 2012),
    > LapCNN
    > (Weston et al.,
    > 2008),
    > and
    > DDC
    > (Tzeng et al., 2014).
  - **Anchor (Section 4.1, Setup (p.6), `text`):**
    > In order to study the efficacy of multi-layer adaptation and
    > multi-kernel MMD, we evaluate several variants of DAN:
  - **Anchor (Section 4.2, Results and Discussion (p.6), `text`):**
    > We can observe that DAN significantly outperforms the comparison methods on most
    > transfer tasks, and achieves comparable performance on the
    > easy transfer tasks, D →W and W →D, where source and
  - **Anchor (Section 4.1, Setup (p.6), `text`):**
    > We compare the averages
    > and standard errors of classification accuracy for each task.
  - **Anchor (Table 2, LapCNN row (p.7), `table`):**
    > | LapCNN | 83.6 ± 0.6 | 77.8 ± 0.5 | 80.6 ± 0.4 | 92.1 ± 0.3 | 81.6 ± 0.4 | 87.8 ± 0.4 | 83.9 |
  - **Anchor (Table 2, DAN row (p.7), `table`):**
    > | DAN | 86.0 ± 0.5 | 81.5 ± 0.3 | 82.0 ± 0.4 | 92.0 ± 0.3 | 92.0 ± 0.4 | 90.5 ± 0.2 | 87.3 |
  - **Verification Command (`analysis`):** `python3 << 'PY'
import math
# Hardcoded means/SEs copied from Tables 1-2 of the paper (no file reads).
# Paper-defined comparison methods (Sec 4.1): TCA, GFK, CNN, LapCNN, DDC.
# DAN7/DAN8/DANSK are introduced separately as variants of DAN, not comparisons.
T1_EXT = {
 "TCA": [(21.5,0.0),(50.1,0.0),(58.4,0.0),(11.4,0.0),(8.0,0.0),(14.6,0.0)],
 "GFK": [(19.7,0.0),(49.7,0.0),(63.1,0.0),(10.6,0.0),(7.9,0.0),(15.8,0.0)],
 "CNN": [(61.6,0.5),(95.4,0.3),(99.0,0.2),(63.8,0.5),(51.1,0.6),(49.8,0.4)],
 "LapCNN": [(60.4,0.3),(94.7,0.5),(99.1,0.2),(63.1,0.6),(51.6,0.4),(48.2,0.5)],
 "DDC": [(61.8,0.4),(95.0,0.5),(98.5,0.4),(64.4,0.3),(52.1,0.8),(52.2,0.4)],
}
T1_VAR = {
 "DAN7": [(63.2,0.2),(94.8,0.4),(98.9,0.3),(65.2,0.4),(52.3,0.4),(52.1,0.4)],
 "DAN8": [(63.8,0.4),(94.6,0.5),(98.8,0.6),(65.8,0.4),(52.8,0.4),(51.9,0.5)],
 "DANSK": [(63.3,0.3),(95.6,0.2),(99.0,0.4),(65.9,0.7),(53.2,0.5),(52.1,0.4)],
}
T1_DAN = [(68.5,0.4),(96.0,0.3),(99.0,0.2),(67.0,0.4),(54.0,0.4),(53.1,0.3)]
T2_EXT = {
 "TCA": [(42.7,0.0),(34.1,0.0),(35.4,0.0),(54.7,0.0),(50.5,0.0),(50.3,0.0)],
 "GFK": [(41.4,0.0),(26.4,0.0),(36.4,0.0),(56.2,0.0),(43.7,0.0),(42.0,0.0)],
 "CNN": [(83.8,0.3),(76.1,0.5),(80.8,0.4),(91.1,0.2),(83.1,0.3),(89.0,0.3)],
 "LapCNN": [(83.6,0.6),(77.8,0.5),(80.6,0.4),(92.1,0.3),(81.6,0.4),(87.8,0.4)],
 "DDC": [(84.3,0.5),(76.9,0.4),(80.5,0.2),(91.3,0.3),(85.5,0.3),(89.1,0.3)],
}
T2_VAR = {
 "DAN7": [(84.7,0.3),(78.2,0.5),(81.8,0.3),(91.6,0.4),(87.4,0.3),(88.9,0.5)],
 "DAN8": [(84.4,0.3),(80.8,0.4),(81.7,0.2),(91.7,0.3),(90.5,0.4),(89.1,0.4)],
 "DANSK": [(84.1,0.4),(79.9,0.4),(81.1,0.5),(91.4,0.3),(86.9,0.5),(89.5,0.3)],
}
T2_DAN = [(86.0,0.5),(81.5,0.3),(82.0,0.4),(92.0,0.3),(92.0,0.4),(90.5,0.2)]
def nearest(pool, j):
    name = max(pool, key=lambda m: pool[m][j][0])
    return name, pool[name][j]
def run(label, tasks, pool, dan, easy):
    sig = top = 0
    nsig = ntot = 0
    for j, task in enumerate(tasks):
        rname, rval = nearest(pool, j)
        z = (dan[j][0]-rval[0])/math.sqrt(dan[j][1]**2+rval[1]**2)
        is_top = dan[j][0] > rval[0]
        is_sig = z > 1.96
        top += is_top; sig += is_sig
        if task not in easy:
            ntot += 1; nsig += is_sig
        print(f"{label} {task}: DAN {dan[j][0]:.1f}+/-{dan[j][1]:.1f} vs nearest {rname} {rval[0]:.1f}+/-{rval[1]:.1f} z={z:+.2f}")
    print(f"{label}: top {top}/6, z>1.96 {sig}/6, non-exempt z>1.96 {nsig}/{ntot}")
    return top, sig, nsig, ntot
print("Baselines only (paper-defined comparison methods):")
t1 = run("Table1", ["A->W","D->W","W->D","A->D","D->A","W->A"], T1_EXT, T1_DAN, {"D->W","W->D"})
t2 = run("Table2", ["A->C","W->C","D->C","C->A","C->W","C->D"], T2_EXT, T2_DAN, set())
print(f"Combined vs baselines only: top {t1[0]+t2[0]}/12, z>1.96 {t1[1]+t2[1]}/12")
print(f"Excluding author-exempted easy Table1 tasks D->W,W->D: z>1.96 {t1[2]+t2[2]}/{t1[3]+t2[3]}")
print("All rivals incl DAN variants (R1 pool, for comparison):")
a1 = run("Table1-all", ["A->W","D->W","W->D","A->D","D->A","W->A"], {**T1_EXT, **T1_VAR}, T1_DAN, {"D->W","W->D"})
a2 = run("Table2-all", ["A->C","W->C","D->C","C->A","C->W","C->D"], {**T2_EXT, **T2_VAR}, T2_DAN, set())
print(f"Combined all rivals: z>1.96 {a1[1]+a2[1]}/12")
PY` (exit `0` — Baselines only: Table1 top 5/6, z>1.96 3/6, non-exempt 3/4; Table2 top 5/6, z>1.96 5/6; Combined vs baselines only: top 10/12, z>1.96 8/12; Excluding author-exempted easy Table1 tasks D->W,W->D: z>1.96 8/10; All rivals incl DAN variants (R1 pool): z>1.96 4/12)

</details>
