# Audit Report: Learning without Forgetting

## Executive Summary

- **Paper ID:** `10_1109_tpami_2017_2773081_8ce9eb75f4`
- **Status:** `completed`
- **Authors:** Zhizhong Li, Derek Hoiem
- **Year:** 2017
- **Venue:** IEEE Transactions on Pattern Analysis and Machine Intelligence
- **DOI:** `10.1109/tpami.2017.2773081`
- **Paper Type:** `methodological`
- **Identification Strategy:** Controlled benchmark experiments comparing Learning without Forgetting (LwF) against baseline adaptation methods (feature extraction, fine-tuning, fine-tuning FC, Less Forgetting Learning, L2 soft-constrained weights) and an upper-bound oracle (joint training with old-task data) across multiple CNN architectures (AlexNet, 16-layer VGGnet) and old/new image classification task pairs (ImageNet/Places365 to VOC, CUB, Scenes, MNIST), including sequential multi-task addition, dataset subsampling, architectural/loss ablations, and an online object tracking case study (MD-Net on VOT 2015).
- **Generated At:** 2026-11-28 23:09:47 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-hydrogen-medium`
- **`reviewer`:** `gemini-4-neon-high`
- **`meta_reviewer`:** `gemini-4-neon-high`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 3 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 3 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 4.1 (Main experiments), Table 1(a)-(b)] (Tables: table_3): In the single new-task scenario with AlexNet, LwF outperforms fine-tuning, LFL, fine-tuning FC, and feature extraction on the new task in 5 of 7 task pairs (all except ImageNet→MNIST and Places365→CUB with fine-tuning), while preserving old-task performance substantially better than fine-tuning.
  > The gain over ﬁne-tuning was unexpected and indicates that preserving outputs on the old task is an effective regularizer.
- **`C2`** [Section 4.1 (Main experiments), Table 1(a), Table 1(c)] (Tables: table_3): With AlexNet, LwF performs similarly to joint training (which uses original-task data), slightly outperforming it on most new tasks while slightly underperforming on old tasks; on 16-layer VGGnet, LwF still outperforms fine-tuning on old tasks, but joint training consistently outperforms LwF on both old and new tasks.
  > Our method performs similarly to joint training with AlexNet. Our method tends to slightly outperform joint training on the new task but underperform on the old task
- **`C3`** [Section 4.1 (Main experiments), Table 1(a)] (Tables: table_3): When the new task is dissimilar to the original task (Places365→CUB and ImageNet→MNIST), old-task performance degrades more substantially and LwF does not outperform fine-tuning on the new task.
  > Our method does not outperform ﬁne-tuning for Places365→CUB and, as expected, ImageNet→MNIST on the new task, since the hand-written characters provide poor indirect supervision for the old task.
- **`C4`** [Section 4.1 (Multiple new task scenario), Figure 4]: When cumulatively adding multiple new tasks (Places365→VOC in 3 parts and ImageNet→Scenes in 3 parts), LwF degrades slower on older tasks than fine-tuning and outperforms baselines on most newly added tasks, though it underperforms joint training on the original task after more tasks are added.
  > Our ﬁndings are usually consistent with the single new task experiment: LwF outperforms ﬁne-tuning, feature extraction, LFL, and ﬁne-tuning FC for most newly added tasks. However, LwF performs similarly to joint training only on newly added tasks (except for Scenes part 1), and underperforms joint training on the old task after more tasks are added.
- **`C5`** [Section 4.2 (Design choices and alternatives), Table 2(a)-(b)] (Tables: table_4, table_5): Alternative design choices—including additional task-specific hidden layers, network expansion, and lowering the shared-parameter learning rate during fine-tuning—do not consistently outperform output-layer LwF, while the warm-up step is essential for fine-tuning's old-task performance but not crucial for LwF.
  > The warmup step is not crucial for LwF, but is essential for ﬁne-tuning’s old task performance.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [MEDIUM] Section 4.1 overstates LwF's new-task superiority over fine-tuning, contradicting Table 1(a)-(c) and Table 2(b) (`tkt_c75e3f156c5d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `gemini-4-neon-high`

**Summary:** Section 4.1 claims that LwF consistently outperforms fine-tuning on the new task across all AlexNet task pairs except ImageNet→MNIST and Places365→CUB, and that similar observations hold on VGGnet except for joint training and old-task performance. However, Table 1(a), Table 1(b), Table 2(b), and Table 1(c) show that fine-tuning also outperforms LwF on the new task for Places365→VOC on both the validation set (+0.1; 70.3 vs. 70.2) and the test set (+0.1; 73.8 vs. 73.7), as well as on VGGnet ImageNet→CUB (+0.6; 73.1 vs. 72.5). Across all 10 single-new-task evaluations in Table 1(a)-(c), LwF beats fine-tuning on 5/10, fine-tuning beats LwF on 4/10, and they tie on 1/10.

**Evidence Anchors:**
- **Location:** Section 4.1 (Main experiments), page 6 (`text`, file `parsed/paper.md`)
> On the new task, our method consistently outperforms ﬁne-
> tuning, LFL, ﬁne-tuning FC, and feature extraction ex-
> cept for ImageNet→MNIST and Places365→CUB using
> ﬁne-tuning.
- **Location:** Section 4.1 (Main experiments), page 7 (`text`, file `parsed/paper.md`)
> Similar observations hold for both VGG and AlexNet struc-
> tures, except that joint training outperforms consistently for
> VGG, and LwF performs worse than before on the old task.
> (Table 1(c))
- **Location:** Table 1(a), page 7 (`table`, file `parsed/tables/table_3.json`)
> LwF (ours) | 56.2 | 76.1 54.7 | 57.7 | 55.9 | 64.5 | 50.6 70.2 | 47.9 | 34.8 | 50.9 | 75.2 | 49.8 | 99.3
- **Location:** Table 1(a) Places365→VOC column (parsed/tables/table_3.json / paper.md Table 1), page 7 (`table`, file `parsed/paper.md`)
> -2.2 0.1
> 0.2 -0.7
> 0.5 -1.3
> 1.1 -1.4
- **Location:** Table 1(b)-(c) (parsed/tables/table_3.json / paper.md Table 1), page 7 (`table`, file `parsed/paper.md`)
> Fine-tuning
> Feat. Extraction |  | -2.1
> 1.3 | 0.1
> -2.3 |  | Fine-tuning
> LFL | -9.9
> 0.3 | 0.6
> -2.8 | -4.1
> -0.0 | -0.3
> -2.1
- **Location:** Table 2(b) (parsed/tables/table_5.json / paper.md Table 2(b)), page 9 (`table`, file `parsed/paper.md`)
> LwF
> fine-tuning
> LFL | 54.7
> 50.9
> 52.8 | 57.7
> 57.0
> 55.1 | 55.9
> 53.9
> 55.5 | 64.5
> 63.8
> 63.6 | 50.6
> 48.4
> 50.8 | 70.2
> 70.3
> 69.5

**Math / Logic Trace:**

In Table 1(a) (AlexNet validation, differences reported as method minus LwF), Fine-tuning new-task deltas are: ImageNet→VOC -0.3, ImageNet→CUB -0.7, ImageNet→Scenes -0.8, Places365→VOC +0.1, Places365→CUB +1.0, Places365→Scenes -1.7, ImageNet→MNIST 0.0. Thus LwF beats Fine-tuning on 4/7 AlexNet validation pairs (not 5/7), because Fine-tuning beats LwF on Places365→VOC by +0.1 mAP (confirmed in Table 2(b): 70.3 vs. 70.2, and visually in Fig. 7(a)). In Table 1(b) (Places365→VOC test set), Fine-tuning again beats LwF by +0.1 mAP (73.8 vs. 73.7). In Table 1(c) (VGGnet), Fine-tuning beats LwF on ImageNet→CUB by +0.6% (73.1 vs. 72.5) and loses on ImageNet→Scenes by -0.3% (74.6 vs. 74.9), contradicting the VGG summary that omits this reversal relative to AlexNet ImageNet→CUB (-0.7).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
uv run python verify_table1_claims.py
```
- **Observed Summary:** Verified Table 1(a)-(c) and Table 2(b): LwF beats Fine-tuning on 4/7 AlexNet val pairs (non-wins: Places365->VOC +0.1, Places365->CUB +1.0, ImageNet->MNIST 0.0), loses on Places365->VOC test (+0.1), and loses on VGG ImageNet->CUB (+0.6); overall 5/10 wins, 4/10 losses, 1/10 tie.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-neon-high):** `NEW` → `PROPOSED`
  - **Rationale:** Section 4.1 claims that LwF consistently outperforms fine-tuning on the new task across all AlexNet task pairs except ImageNet→MNIST and Places365→CUB, and that similar observations hold on VGGnet except for joint training and old-task performance. However, Table 1(a), Table 1(b), Table 2(b), and Table 1(c) show that fine-tuning also outperforms LwF on the new task for Places365→VOC on both the validation set (+0.1; 70.3 vs. 70.2) and the test set (+0.1; 73.8 vs. 73.7), as well as on VGGnet ImageNet→CUB (+0.6; 73.1 vs. 72.5). Across all 10 single-new-task evaluations in Table 1(a)-(c), LwF beats fine-tuning on 5/10, fine-tuning beats LwF on 4/10, and they tie on 1/10.
  - **Anchor (Section 4.1 (Main experiments), page 6, `text`, `parsed/paper.md`):**
    > On the new task, our method consistently outperforms ﬁne-
    > tuning, LFL, ﬁne-tuning FC, and feature extraction ex-
    > cept for ImageNet→MNIST and Places365→CUB using
    > ﬁne-tuning.
  - **Anchor (Section 4.1 (Main experiments), page 7, `text`, `parsed/paper.md`):**
    > Similar observations hold for both VGG and AlexNet struc-
    > tures, except that joint training outperforms consistently for
    > VGG, and LwF performs worse than before on the old task.
    > (Table 1(c))
  - **Anchor (Table 1(a), page 7, `table`, `parsed/tables/table_3.json`):**
    > LwF (ours) | 56.2 | 76.1 54.7 | 57.7 | 55.9 | 64.5 | 50.6 70.2 | 47.9 | 34.8 | 50.9 | 75.2 | 49.8 | 99.3
  - **Anchor (Table 1(a) Places365→VOC column (parsed/tables/table_3.json / paper.md Table 1), page 7, `table`, `parsed/paper.md`):**
    > -2.2 0.1
    > 0.2 -0.7
    > 0.5 -1.3
    > 1.1 -1.4
  - **Anchor (Table 1(b)-(c) (parsed/tables/table_3.json / paper.md Table 1), page 7, `table`, `parsed/paper.md`):**
    > Fine-tuning
    > Feat. Extraction |  | -2.1
    > 1.3 | 0.1
    > -2.3 |  | Fine-tuning
    > LFL | -9.9
    > 0.3 | 0.6
    > -2.8 | -4.1
    > -0.0 | -0.3
    > -2.1
  - **Anchor (Table 2(b) (parsed/tables/table_5.json / paper.md Table 2(b)), page 9, `table`, `parsed/paper.md`):**
    > LwF
    > fine-tuning
    > LFL | 54.7
    > 50.9
    > 52.8 | 57.7
    > 57.0
    > 55.1 | 55.9
    > 53.9
    > 55.5 | 64.5
    > 63.8
    > 63.6 | 50.6
    > 48.4
    > 50.8 | 70.2
    > 70.3
    > 69.5
  - **Verification Command (`analysis`):** `uv run python verify_table1_claims.py` (exit `0` — Verified Table 1(a)-(c) and Table 2(b): LwF beats Fine-tuning on 4/7 AlexNet val pairs (non-wins: Places365->VOC +0.1, Places365->CUB +1.0, ImageNet->MNIST 0.0), loses on Places365->VOC test (+0.1), and loses on VGG ImageNet->CUB (+0.6); overall 5/10 wins, 4/10 losses, 1/10 tie.)
- **R2 — `meta_reviewer` (gemini-4-neon-high):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against the original PDF (pages 6-7, 9-10), parsed/paper.md, and parsed/tables/table_3.json and table_5.json. Section 4.1 explicitly enumerates the exceptions where LwF does not outperform fine-tuning on the new task—naming only ImageNet→MNIST (0.0 tie) and Places365→CUB (+1.0) for AlexNet, and stating that similar observations hold for VGGnet except for joint training and old-task performance. This factually contradicts Table 1(a)-(c) and Table 2(b): fine-tuning also outperforms LwF on Places365→VOC on both validation (+0.1; 70.3 vs. 70.2, corroborated in Table 2(b) and Figure 7(a) at default lambda_o = 1) and test (+0.1; 73.8 vs. 73.7), and outperforms LwF by +0.6% on VGGnet ImageNet→CUB (73.1 vs. 72.5, reversing AlexNet's -0.7%). Across all 10 single-new-task evaluations in Table 1(a)-(c), LwF beats fine-tuning on 5/10, loses on 4/10, and ties on 1/10. Stress-testing potential defenses: while Section 4 notes run-to-run variance and Figure 7(a) shows LwF can exceed fine-tuning on Places365→VOC if lambda_o is tuned below the default 1, neither resolves the explicit omission of Places365→VOC (where +0.1 > 0.0 for the explicitly cited MNIST tie, on both val and test) nor the +0.6% reversal on VGGnet ImageNet→CUB (which is comparable in magnitude to LwF's own claimed gains and not covered by Figure 7). Confirmed as a solid medium-severity empirical-vs-prose overstatement.
  - **Anchor (Section 4.1 (Main experiments), page 6, `text`, `parsed/paper.md`):**
    > On the new task, our method consistently outperforms ﬁne-
    > tuning, LFL, ﬁne-tuning FC, and feature extraction ex-
    > cept for ImageNet→MNIST and Places365→CUB using
    > ﬁne-tuning.
  - **Anchor (Section 4.1 (Main experiments), page 7, `text`, `parsed/paper.md`):**
    > Similar observations hold for both VGG and AlexNet struc-
    > tures, except that joint training outperforms consistently for
    > VGG, and LwF performs worse than before on the old task.
    > (Table 1(c))
  - **Anchor (Table 1(b)-(c), page 7, `table`, `parsed/paper.md`):**
    > Fine-tuning
    > Feat. Extraction |  | -2.1
    > 1.3 | 0.1
    > -2.3 |  | Fine-tuning
    > LFL | -9.9
    > 0.3 | 0.6
    > -2.8 | -4.1
    > -0.0 | -0.3
    > -2.1
  - **Anchor (Table 2(b), page 9, `table`, `parsed/paper.md`):**
    > LwF
    > fine-tuning
    > LFL | 54.7
    > 50.9
    > 52.8 | 57.7
    > 57.0
    > 55.1 | 55.9
    > 53.9
    > 55.5 | 64.5
    > 63.8
    > 63.6 | 50.6
    > 48.4
    > 50.8 | 70.2
    > 70.3
    > 69.5
  - **Verification Command (`analysis`):** `uv run python meta_audit.py` (exit `0` — Independently verified Table 1(a)-(c) and Table 2(b): LwF beats fine-tuning on 4/7 AlexNet val pairs (non-wins: Places365->VOC +0.1, Places365->CUB +1.0, ImageNet->MNIST 0.0), loses on Places365->VOC test (+0.1), and loses on VGGnet ImageNet->CUB (+0.6); overall 5/10 wins, 4/10 losses, 1/10 tie.)

### [LOW] Sign error in Equation (2): L_old = -H(y'_o, y_hat'_o) contradicts Equation (3) and inverts Figure 3 minimization (`tkt_43c015a48a32`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `gemini-4-neon-high`

**Summary:** Equation (2) defines the Knowledge Distillation loss as L_old(y_o, y_hat_o) = -H(y'_o, y_hat'_o), then equates it in Equation (3) to -sum_{i=1}^l y'_o^(i) log y_hat'_o^(i). Because standard cross-entropy is already defined as H(p, q) = -sum_i p_i log q_i >= 0, Equation (2) evaluates to +sum_i y'_o^(i) log y_hat'_o^(i) <= 0—the exact negation of Equation (3). Substituting Equation (2) literally into the argmin objective in Figure 3 maximizes cross-entropy instead of matching old-task outputs. Because Equation (3) states the intended positive expression, the paper's empirical results are unaffected, but Equation (2) contains a concrete sign error.

**Evidence Anchors:**
- **Location:** Section 3 (Learning without Forgetting), Equations (2)-(3), page 4 (`text`, file `parsed/paper.md`)
> Lold(yo, ˆyo) = −H(y′
> o, ˆy′
> o)
> (2)
> = −
> l
> X
> i=1
> y′(i)
> o
> log ˆy′(i)
> o
> (3)
- **Location:** Figure 3 (Procedure for Learning without Forgetting), page 5 (`text`, file `parsed/paper.md`)
> λoLold(Yo, ˆYo) + Lnew(Yn, ˆYn) + R(ˆθs, ˆθo, ˆθn)

**Math / Logic Trace:**

Let H(p, q) = -sum_{i=1}^l p_i log q_i >= 0 be the standard Shannon cross-entropy. Then Eq. (2) writes L_old = -H(y'_o, y_hat'_o) = +sum_{i=1}^l y'_o^(i) log y_hat'_o^(i) <= 0, whereas Eq. (3) writes -sum_{i=1}^l y'_o^(i) log y_hat'_o^(i) >= 0, so Eq. (2) + Eq. (3) = 0. For p = (0.7, 0.3) and q = (q, 1-q), the stationary point q* = 0.7 has d^2(Eq. 3)/dq^2 = +4.7619 > 0 (global minimum, matching y'_o) but d^2(Eq. 2)/dq^2 = -4.7619 < 0 (global maximum; minimizing Eq. 2 pushes q to the boundary and L_old -> -infinity). Eq. (2) should read L_old(y_o, y_hat_o) = H(y'_o, y_hat'_o).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
uv run python verify_eq2_sign.py
```
- **Observed Summary:** SymPy verified Eq. (2) = -H(p,q) = +sum p_i log q_i is the exact negation of Eq. (3) = -sum p_i log q_i; at q*=p=0.7, d^2(Eq.3)/dq^2 = +4.7619 (min) whereas d^2(Eq.2)/dq^2 = -4.7619 (max). Eq. (4) temperature scaling was also verified algebraically identical to softmax(z/T).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-neon-high):** `NEW` → `PROPOSED`
  - **Rationale:** Equation (2) defines the Knowledge Distillation loss as L_old(y_o, y_hat_o) = -H(y'_o, y_hat'_o), then equates it in Equation (3) to -sum_{i=1}^l y'_o^(i) log y_hat'_o^(i). Because standard cross-entropy is already defined as H(p, q) = -sum_i p_i log q_i >= 0, Equation (2) evaluates to +sum_i y'_o^(i) log y_hat'_o^(i) <= 0—the exact negation of Equation (3). Substituting Equation (2) literally into the argmin objective in Figure 3 maximizes cross-entropy instead of matching old-task outputs. Because Equation (3) states the intended positive expression, the paper's empirical results are unaffected, but Equation (2) contains a concrete sign error.
  - **Anchor (Section 3 (Learning without Forgetting), Equations (2)-(3), page 4, `text`, `parsed/paper.md`):**
    > Lold(yo, ˆyo) = −H(y′
    > o, ˆy′
    > o)
    > (2)
    > = −
    > l
    > X
    > i=1
    > y′(i)
    > o
    > log ˆy′(i)
    > o
    > (3)
  - **Anchor (Figure 3 (Procedure for Learning without Forgetting), page 5, `text`, `parsed/paper.md`):**
    > λoLold(Yo, ˆYo) + Lnew(Yn, ˆYn) + R(ˆθs, ˆθo, ˆθn)
  - **Verification Command (`analysis`):** `uv run python verify_eq2_sign.py` (exit `0` — SymPy verified Eq. (2) = -H(p,q) = +sum p_i log q_i is the exact negation of Eq. (3) = -sum p_i log q_i; at q*=p=0.7, d^2(Eq.3)/dq^2 = +4.7619 (min) whereas d^2(Eq.2)/dq^2 = -4.7619 (max). Eq. (4) temperature scaling was also verified algebraically identical to softmax(z/T).)
- **R2 — `meta_reviewer` (gemini-4-neon-high):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against the rendered PDF (page 4) and SymPy symbolic differentiation. Equation (2) literally prints L_old(y_o, y_hat_o) = -H(y'_o, y_hat'_o) and immediately equates it in Equation (3) to -sum_{i=1}^l y'_o^(i) log y_hat'_o^(i). Nowhere in the paper, footnotes, or appendices is H(p, q) redefined with a non-standard sign; standard cross-entropy is universally H(p, q) = -sum_i p_i log q_i >= 0, making Equation (2) evaluate to +sum_i y'_o^(i) log y_hat'_o^(i) <= 0 (the exact negation of Equation (3), so Eq. (2) + Eq. (3) = 0). Minimizing Equation (2) literally inside Figure 3's argmin would maximize cross-entropy instead of matching old-task outputs. The Reviewer appropriately calibrated severity as low and acknowledged that empirical results are unaffected because Equation (3) states the intended non-negative expression.
  - **Anchor (Section 3 (Learning without Forgetting), Equations (2)-(3), page 4, `text`, `parsed/paper.md`):**
    > Lold(yo, ˆyo) = −H(y′
    > o, ˆy′
    > o)
    > (2)
    > = −
    > l
    > X
    > i=1
    > y′(i)
    > o
    > log ˆy′(i)
    > o
    > (3)
  - **Verification Command (`analysis`):** `uv run python meta_audit.py` (exit `0` — SymPy verified Eq2 + Eq3 = 0; at p1=q1=0.7, d^2(Eq2)/dq1^2 = -4.7619 (maximum) vs d^2(Eq3)/dq1^2 = +4.7619 (minimum).)

### [LOW] Section 4.2 claims network expansion outperforms feature extraction on the new task, contradicted on Places365→VOC (-1.7 mAP) (`tkt_6b2b4ed4125e`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `gemini-4-neon-high`

**Summary:** Section 4.2 states without qualification that 'Network expansion by itself performs better than feature extraction, but not as well as LwF on the new task.' Cross-checking Table 2(a) against Table 1(a) shows that while network expansion beats feature extraction on ImageNet→CUB (+1.5%) and ImageNet→Scenes (+1.3%), it underperforms feature extraction by 1.7 mAP points on Places365→VOC (67.1 vs. 70.2 - 1.4 = 68.8 mAP), with identical old-task accuracy (51.7%).

**Evidence Anchors:**
- **Location:** Section 4.2 (Design choices and alternatives), page 9 (`text`, file `parsed/paper.md`)
> Network expansion by itself performs better than feature
> extraction, but not as well as LwF on the new task.
- **Location:** Table 2(a) (parsed/tables/table_4.json / paper.md Table 2(a)), page 9 (`table`, file `parsed/paper.md`)
> network expansion
> network expansion + LwF | 57.0
> 54.4 | 54.0
> 57.0 | 57.0
> 55.7 | 62.5
> 63.9 | 51.7
> 50.7 | 67.1
> 70.4
- **Location:** Table 1(a), page 7 (`table`, file `parsed/tables/table_3.json`)
> LwF (ours) | 56.2 | 76.1 54.7 | 57.7 | 55.9 | 64.5 | 50.6 70.2 | 47.9 | 34.8 | 50.9 | 75.2 | 49.8 | 99.3
- **Location:** Table 1(a) Places365→VOC column (parsed/tables/table_3.json / paper.md Table 1), page 7 (`table`, file `parsed/paper.md`)
> -2.2 0.1
> 0.2 -0.7
> 0.5 -1.3
> 1.1 -1.4

**Math / Logic Trace:**

From Table 1(a), Feature Extraction absolute performance is LwF + delta: ImageNet→CUB = (54.7+2.3, 57.7-5.2) = (57.0, 52.5); ImageNet→Scenes = (55.9+1.2, 64.5-3.3) = (57.1, 61.2); Places365→VOC = (50.6+1.1, 70.2-1.4) = (51.7, 68.8) (also consistent with Figure 7(a)). Comparing against Table 2(a) network expansion: ImageNet→CUB = (57.0, 54.0), diff_new = +1.5; ImageNet→Scenes = (57.0, 62.5), diff_new = +1.3; Places365→VOC = (51.7, 67.1), diff_new = 67.1 - 68.8 = -1.7 mAP. Thus network expansion performs worse than feature extraction on 1 of the 3 evaluated task pairs by 1.7 mAP points.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
uv run python verify_net_expansion.py
```
- **Observed Summary:** Cross-checked Table 1(a) Feat. Extraction vs Table 2(a) network expansion: ImageNet->CUB +1.5, ImageNet->Scenes +1.3, Places365->VOC -1.7 mAP (67.1 vs 68.8), contradicting Section 4.2.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-neon-high):** `NEW` → `PROPOSED`
  - **Rationale:** Section 4.2 states without qualification that 'Network expansion by itself performs better than feature extraction, but not as well as LwF on the new task.' Cross-checking Table 2(a) against Table 1(a) shows that while network expansion beats feature extraction on ImageNet→CUB (+1.5%) and ImageNet→Scenes (+1.3%), it underperforms feature extraction by 1.7 mAP points on Places365→VOC (67.1 vs. 70.2 - 1.4 = 68.8 mAP), with identical old-task accuracy (51.7%).
  - **Anchor (Section 4.2 (Design choices and alternatives), page 9, `text`, `parsed/paper.md`):**
    > Network expansion by itself performs better than feature
    > extraction, but not as well as LwF on the new task.
  - **Anchor (Table 2(a) (parsed/tables/table_4.json / paper.md Table 2(a)), page 9, `table`, `parsed/paper.md`):**
    > network expansion
    > network expansion + LwF | 57.0
    > 54.4 | 54.0
    > 57.0 | 57.0
    > 55.7 | 62.5
    > 63.9 | 51.7
    > 50.7 | 67.1
    > 70.4
  - **Anchor (Table 1(a), page 7, `table`, `parsed/tables/table_3.json`):**
    > LwF (ours) | 56.2 | 76.1 54.7 | 57.7 | 55.9 | 64.5 | 50.6 70.2 | 47.9 | 34.8 | 50.9 | 75.2 | 49.8 | 99.3
  - **Anchor (Table 1(a) Places365→VOC column (parsed/tables/table_3.json / paper.md Table 1), page 7, `table`, `parsed/paper.md`):**
    > -2.2 0.1
    > 0.2 -0.7
    > 0.5 -1.3
    > 1.1 -1.4
  - **Verification Command (`analysis`):** `uv run python verify_net_expansion.py` (exit `0` — Cross-checked Table 1(a) Feat. Extraction vs Table 2(a) network expansion: ImageNet->CUB +1.5, ImageNet->Scenes +1.3, Places365->VOC -1.7 mAP (67.1 vs 68.8), contradicting Section 4.2.)
- **R2 — `meta_reviewer` (gemini-4-neon-high):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against the rendered PDF (pages 7, 9, 10), parsed/tables/table_3.json, and parsed/tables/table_4.json. Section 4.2 states without qualification that 'Network expansion by itself performs better than feature extraction, but not as well as LwF on the new task.' Because Table 2(a) omits a feature-extraction row, comparing Table 2(a) against Table 1(a) (where Feature Extraction is the only feature extraction baseline in the paper, also visually confirmed in Figure 7(a) at ~51.7 old / ~68.8 new for Places365→VOC) shows that network expansion beats feature extraction on ImageNet→CUB (54.0 vs. 52.5, +1.5) and ImageNet→Scenes (62.5 vs. 61.2, +1.3), but underperforms feature extraction by 1.7 mAP points on Places365→VOC (67.1 vs. 70.2 - 1.4 = 68.8 mAP) at identical old-task accuracy (51.7%). No footnote, appendix note, or alternative definition resolves this contradiction. Confirmed as a valid low-severity prose-vs-table discrepancy.
  - **Anchor (Section 4.2 (Design choices and alternatives), page 9, `text`, `parsed/paper.md`):**
    > Network expansion by itself performs better than feature
    > extraction, but not as well as LwF on the new task.
  - **Anchor (Table 2(a), page 9, `table`, `parsed/paper.md`):**
    > network expansion
    > network expansion + LwF | 57.0
    > 54.4 | 54.0
    > 57.0 | 57.0
    > 55.7 | 62.5
    > 63.9 | 51.7
    > 50.7 | 67.1
    > 70.4
  - **Verification Command (`analysis`):** `uv run python meta_audit.py` (exit `0` — Verified Table 2(a) network expansion vs Table 1(a) Feat. Extraction: ImageNet->CUB +1.5 (54.0 vs 52.5), ImageNet->Scenes +1.3 (62.5 vs 61.2), Places365->VOC -1.7 mAP (67.1 vs 68.8).)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
