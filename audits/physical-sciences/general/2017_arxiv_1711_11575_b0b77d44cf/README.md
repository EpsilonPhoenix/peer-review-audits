# Audit Report: Relation Networks for Object Detection

## Executive Summary

- **Paper ID:** `arxiv_1711_11575_b0b77d44cf`
- **Status:** `completed`
- **Authors:** Han Hu, Jiayuan Gu, Zheng Zhang, Jifeng Dai, Yichen Wei
- **Year:** 2017
- **Venue:** IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings - IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/cvpr.2018.00378`
- **arXiv ID:** `1711.11575`
- **Paper Type:** `methodological`
- **Identification Strategy:** Controlled ablation and benchmark evaluation on COCO (80k train + 35k val training split; 5k minival and test-dev evaluation)
- **Generated At:** 2026-12-28 21:48:05 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 4 total (4 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 1 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 1 |
| Total Tickets | 2 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 4.1 (Relation for Instance Recognition), Table 1] (Tables: table_1, table_2): Adding the proposed object relation module (RM) to the 2fc instance recognition head improves Faster R-CNN ResNet-50 mAP on COCO minival from 29.6 to 31.9 (+2.3 mAP) with default parameters (Nr=16, r1=1, r2=1), and up to 32.8 mAP (+3.2) with {r1,r2}={4,4}.
  > Using more relations steadily improves the accuracy. The improvement saturates at $N_r=16$, where +2.3 mAP gain is achieved.
- **`C2`** [Section 4.1 (Relation for Instance Recognition), Table 2] (Tables: table_2): The mAP improvement from the object relation module cannot be explained by increased parameter count or depth alone: matched-complexity wider 2fc (1432-d), deeper 3fc, residual blocks, and global context baselines achieve 29.0–29.9 mAP vs 31.9 mAP for 2fc+RM {1,1}.
  > The comparison indicates that the relation module is effective and the effect is beyond increasing network capacity.
- **`C3`** [Section 3 (Eq. 7-8), Section 4.1 (Complexity), Section 4.2, Table 5] (Tables: table_2, table_5): Each instance-recognition relation module (df=1024, dk=64, dg=64, Nr=16) adds about 3M parameters and 1.2B FLOPs (<2% overhead for Faster R-CNN/DCN, ~8% for FPN), while the duplicate removal network (df=128, dk=64, dg=64, Nr=16, N=100) has 0.33M parameters and ~0.3B FLOPs.
  > When $N_r=16$, a module has about 3 million parameters and 1.2 billion FLOPs, as from Eq. (\ref{eq.space_complexity}) and (\ref{eq.compute_complexity}).
- **`C4`** [Section 4.2 (Relation for Duplicate Removal), Section 4.3, Table 3, Table 4] (Tables: table_3, table_4): The learned duplicate removal network surpasses NMS and SoftNMS on COCO minival (30.5 mAP with multi-threshold eta in [0.5, 0.9] vs 29.6 best NMS and 30.2 best SoftNMS), and end-to-end training further improves accuracy to 31.0 mAP (+0.5).
  > Our final mAP accuracy is better than NMS and SoftNMS, establishing the new state-of-the-art.
- **`C5`** [Section 4.3 (End-to-End Object Detection), Table 5] (Tables: table_5): With stronger ResNet-101 backbones and OHEM, adding RM and end-to-end duplicate removal consistently improves Faster R-CNN, FPN, and DCN on COCO minival and test-dev (e.g., Faster R-CNN test-dev 32.7 -> 35.2 -> 35.4; FPN 37.2 -> 38.3 -> 38.9; DCN 38.1 -> 38.8 -> 39.0).
  > Using faster RCNN with ResNet-101, by replacing the 2fc head with 2fc+RM head in Table \ref{table.exp_feature_enhance_module_structure} (default parameters), our approach improves by 2.5 mAP on COCO minival. Further using duplicate removal network with end2end training, the accuracy improves further by 0.5 mAP.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Duplicate removal network FLOPs (0.3B) and parameters (0.33M) do not match Eq. (7)–(8) at stated N=100 (`tkt_c6895895956c`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Section 4.2 states the duplicate removal relation module uses d_f=128, d_k=64, d_g=64, N_r=16, and N=100 and reports 0.33M parameters and about 0.3B FLOPs. Evaluating Eq. (8) at N=100 yields only 0.0498B FLOPs (0.0646B adding W_f, W_fR, and W_s), whereas N=300 gives 0.2808B (0.3253B with projections)—consistent with Table 5's +0.3B delta for Faster R-CNN and DCN, though FPN adds only +0.4B despite using N=1000 proposals (which would give 2.47B under Eq. 8). Similarly, Eq. (7) gives 0.280M parameters for the RM alone (0.428M with W_f, W_fR, and W_s) versus the reported 0.33M.

**Evidence Anchors:**
- **Location:** Section 4.2 (Relation for Duplicate Removal) (`text`, file `parsed/paper.md`)
> In our approach, the relation module parameters are set as $d_f=128, d_k=64, d_g=64, N_r=16, N=100$. Using larger values no longer increases accuracy. The duplicate removal network has 0.33 million parameters and about 0.3 billion FLOPs.
- **Location:** Section 3 (Object Relation Module), Eq. (8) (`text`, file `parsed/paper.md`)
> O(Comp.)=N d_f (2N_rd_k+d_f)+N^2N_r(d_g+d_k+d_f/N_r+1).
- **Location:** Section 3 (Object Relation Module), Eq. (7) (`text`, file `parsed/paper.md`)
> O(Space)=N_r(2d_f d_k+d_g)+d_f^2.

**Math / Logic Trace:**

1. Verify Eq. (8) matches the paper's FLOP convention on the instance recognition RM (Section 4.1): d_f=1024, d_k=64, d_g=64, N_r=16, N=300 gives 1,221,638,400 = 1.222B (reported ~1.2B; Table 2 delta/2 = 1.2B); N=1000 gives 6.234B (Table 5 FPN delta/2 = 6.0B). 2. Evaluate Eq. (8) on the duplicate removal RM (Section 4.2: d_f=128, d_k=64, d_g=64, N_r=16, N=100): 49,772,800 = 0.0498B (+100*(1024*128 + 128*128 + 128*5) = 0.0646B). The reported ~0.3B is 6.03x higher than the RM formula and 4.65x higher with projections. 3. At N=300, Eq. (8) gives 0.2808B (0.3253B with projections), matching Table 5's +0.3B delta on Faster R-CNN (124.9-124.6) and DCN (127.7-127.4), suggesting N=300 may have been used in FLOPs accounting; for FPN (N=1000), Eq. (8) yields 2.4705B vs Table 5's +0.4B (158.2-157.8). 4. Evaluate Eq. (7) for params: 16*(2*128*64+64)+128^2 = 279,552 (0.280M), vs 0.428M including W_f, W_fR, W_s, vs reported 0.33M.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_complexity.py
```
- **Observed Summary:** Eq. (8) yields 0.0498B FLOPs at N=100 (0.0646B with projections) vs reported ~0.3B (4.65x–6.03x discrepancy), while N=300 gives 0.2808B (0.3253B with projections).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Section 4.2 states the duplicate removal relation module uses d_f=128, d_k=64, d_g=64, N_r=16, and N=100 and reports 0.33M parameters and about 0.3B FLOPs. Evaluating Eq. (8) at N=100 yields only 0.0498B FLOPs (0.0646B adding W_f, W_fR, and W_s), whereas N=300 gives 0.2808B (0.3253B with projections)—consistent with Table 5's +0.3B delta for Faster R-CNN and DCN, though FPN adds only +0.4B despite using N=1000 proposals (which would give 2.47B under Eq. 8). Similarly, Eq. (7) gives 0.280M parameters for the RM alone (0.428M with W_f, W_fR, and W_s) versus the reported 0.33M.
  - **Anchor (Section 4.2 (Relation for Duplicate Removal), `text`, `parsed/paper.md`):**
    > In our approach, the relation module parameters are set as $d_f=128, d_k=64, d_g=64, N_r=16, N=100$. Using larger values no longer increases accuracy. The duplicate removal network has 0.33 million parameters and about 0.3 billion FLOPs.
  - **Anchor (Section 3 (Object Relation Module), Eq. (8), `text`, `parsed/paper.md`):**
    > O(Comp.)=N d_f (2N_rd_k+d_f)+N^2N_r(d_g+d_k+d_f/N_r+1).
  - **Anchor (Section 3 (Object Relation Module), Eq. (7), `text`, `parsed/paper.md`):**
    > O(Space)=N_r(2d_f d_k+d_g)+d_f^2.
  - **Verification Command (`analysis`):** `python3 verify_complexity.py` (exit `0` — Eq. (8) yields 0.0498B FLOPs at N=100 (0.0646B with projections) vs reported ~0.3B (4.65x–6.03x discrepancy), while N=300 gives 0.2808B (0.3253B with projections).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Eq. (7), Eq. (8), Section 4.1, Section 4.2, Table 2, Table 5, and Appendix A1. Eq. (8) matches the paper's stated FLOP convention on the instance recognition RM (N=300: 1.222B vs reported ~1.2B; Table 2 delta/2 = 1.2B; FPN N=1000: 6.234B vs Table 5 delta/2 = 6.0B). On the duplicate removal network (df=128, dk=64, dg=64, Nr=16, N=100), Eq. (8) gives only 0.0498B FLOPs (0.0646B with projections), 4.65x–6.03x below the reported ~0.3B. Appendix A1 does not resolve the discrepancy (N=300 would yield 0.281B/0.325B, matching Faster R-CNN/DCN +0.3B in Table 5, while FPN N=1000 would yield 2.47B vs +0.4B). Confirmed as a genuine minor reporting inconsistency that does not affect the paper's accuracy claims.
  - **Anchor (Section 4.2 (Relation for Duplicate Removal), `text`, `parsed/paper.md`):**
    > In our approach, the relation module parameters are set as $d_f=128, d_k=64, d_g=64, N_r=16, N=100$. Using larger values no longer increases accuracy. The duplicate removal network has 0.33 million parameters and about 0.3 billion FLOPs.
  - **Verification Command (`analysis`):** `python3 verify_complexity.py` (exit `0` — Confirmed 4.65x–6.03x mismatch between Eq. (8) at N=100 (0.0498B–0.0646B) and reported ~0.3B FLOPs.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 1)

Preserved for precision auditing, false-positive analysis, and prompt tuning.

<details>
<summary>Expand 1 withdrawn ticket(s)</summary>

### [LOW] Relative geometry embedding in Eq. (5) contains an unregularized log(0) singularity (`tkt_5bc838f3443d`)

- **Verdict:** `WITHDRAWN`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Section 3 defines the pairwise relative geometry feature using log(|x_m - x_n|/w_m) and log(|y_m - y_n|/h_m) before passing it into a sinusoidal embedding. Because Eq. (2)–(3) sum over all m including m=n (and distinct proposals can also share x_m=x_n or y_m=y_n), the logarithm receives 0 and produces -inf/domain error unless clamped with an epsilon (which the paper omits to specify).

**Evidence Anchors:**
- **Location:** Section 3 (Object Relation Module), Eq. (5) (`text`, file `parsed/paper.md`)
> To make it invariant to translation and scale transformations, a 4-dimensional relative geometry feature is used, as $\left(\log(\frac{|x_m-x_n|}{w_m}), \log (\frac{|y_m-y_n|}{h_m}), \log(\frac{w_n}{w_m}), \log(\frac{h_n}{h_m})\right)^T$

**Math / Logic Trace:**

When m = n (self-relation in the sum over all m in Eq. 2–3), |x_m - x_n|/w_m = 0 and |y_m - y_n|/h_m = 0. Evaluating log(0) is undefined (-inf in floating point, ValueError in Python math.log), and sinusoidal embedding sin(-inf)/cos(-inf) yields NaN/domain error. In practice an epsilon floor (e.g., max(|x_m - x_n|/w_m, eps)) is required, though not documented in the text.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_geom_log0.py
```
- **Observed Summary:** Demonstrates math domain error for log(0) and sin(-inf) at m==n in Eq. (5).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3 defines the pairwise relative geometry feature using log(|x_m - x_n|/w_m) and log(|y_m - y_n|/h_m) before passing it into a sinusoidal embedding. Because Eq. (2)–(3) sum over all m including m=n (and distinct proposals can also share x_m=x_n or y_m=y_n), the logarithm receives 0 and produces -inf/domain error unless clamped with an epsilon (which the paper omits to specify).
  - **Anchor (Section 3 (Object Relation Module), Eq. (5), `text`, `parsed/paper.md`):**
    > To make it invariant to translation and scale transformations, a 4-dimensional relative geometry feature is used, as $\left(\log(\frac{|x_m-x_n|}{w_m}), \log (\frac{|y_m-y_n|}{h_m}), \log(\frac{w_n}{w_m}), \log(\frac{h_n}{h_m})\right)^T$
  - **Verification Command (`analysis`):** `python3 verify_geom_log0.py` (exit `0` — Demonstrates math domain error for log(0) and sin(-inf) at m==n in Eq. (5).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** While Eq. (5) literally omits an epsilon clamp inside log(|x_m-x_n|/w_m) and log(|y_m-y_n|/h_m), classifying this as a math_derivation_error overstates a routine deep-learning implementation convention (e.g., clamping to eps before log, as standard in bounding-box regression targets cited in the paper's own footnote). No mathematical derivation, gradient, or empirical result in the paper depends on evaluating log(0) literally, and the authors explicitly note code availability for exact implementation details.
  - **Anchor (Section 3 (Object Relation Module), Footnote 1, `footnote`, `parsed/paper.md`):**
    > It is a modified version of the widely used bounding box regression target \cite{girshick2014rich}. The first two elements are transformed using $\log(\cdot)$ to count more on close-by objects.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > Code is available at \url{https://github.com/msracver/Relation-Networks-for-Object-Detection}.
- **R3 — `reviewer` (gemini-4-helium-medium):** `CHALLENGED` → `WITHDRAWN`
  - **Rationale:** Accepting the Meta-Reviewer's challenge: while Eq. (5) literally omits an epsilon clamp inside log(|x_m-x_n|/w_m) and log(|y_m-y_n|/h_m), classifying it as a math_derivation_error overstates a routine implementation detail for which the authors reference the standard bounding-box regression target convention and release official code. No empirical result or downstream derivation is affected.
  - **Anchor (Section 3 (Object Relation Module), Footnote 1, `footnote`, `parsed/paper.md`):**
    > It is a modified version of the widely used bounding box regression target \cite{girshick2014rich}. The first two elements are transformed using $\log(\cdot)$ to count more on close-by objects.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > Code is available at \url{https://github.com/msracver/Relation-Networks-for-Object-Detection}.

</details>
