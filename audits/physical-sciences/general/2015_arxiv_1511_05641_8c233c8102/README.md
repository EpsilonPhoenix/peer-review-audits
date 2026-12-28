# Audit Report: arXiv:1511.05641

## Executive Summary

- **Paper ID:** `arxiv_1511_05641_8c233c8102`
- **Status:** `completed`
- **Authors:** Tianqi Chen, Ian Goodfellow, Jonathon Shlens
- **Year:** 2015
- **Venue:** arXiv
- **Discipline:** Physical Sciences
- **DOI:** `10.48550/arxiv.1511.05641`
- **arXiv ID:** `1511.05641`
- **Paper Type:** `methodological`
- **Identification Strategy:** Function-preserving neural network parameter transformations (Net2WiderNet, Net2DeeperNet) evaluated empirically on ImageNet with Inception-BN
- **Generated At:** 2026-12-28 22:10:36 UTC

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

- **`C1`** [Section 'Function-preserving initializations']: Net2Net defines function-preserving transformations between a teacher network f(x; theta) and a larger student network g(x; theta') such that f(x; theta) = g(x; theta') for all x.
  > Our strategy is to choose a new set of parameters $\vtheta'$ for a student
network $g(\vx ; \vtheta')$ such that
\[ \forall \vx, f(\vx; \vtheta) = g(\vx; \vtheta') .\]
- **`C2`** [Section 'Net2WiderNet', Algorithm 1]: Algorithm 1 (Net2WiderNet) generalizes widening across multiple layers by dividing copied weights by the replication factor c so that the student network preserves the teacher's function.
  > $\mU^{(i)}_{k,j} \leftarrow \frac{1}{c_j} \mW^{(i)}_{g^{(i-1)}(k), g^{(i)}(j)}$
- **`C3`** [Section 'Net2DeeperNet']: Net2DeeperNet inserts a new layer initialized to the identity matrix U = I, preserving the function whenever phi(I phi(v)) = phi(v) for all vectors v (e.g., ReLU).
  > This operation is only applicable when $\phi$ is chosen such that
$ \phi(\mI \phi( \vv )) = \phi( \vv) $
for all vectors $\vv$.
- **`C4`** [Section 'Experiments — Net2WiderNet' & Figure caption]: Reducing the number of channels in each Inception module by sqrt(0.3) reduces parameters in most layers to 30%, and Net2WiderNet converges roughly 2e6 minibatches faster than random initialization to the same final ImageNet validation accuracy.
  > In particular, {\tt Net2WiderNet} converges to roughly its final
validation set accuracy after roughly $3 \times 10^6$ minibatches.
The randomly initialized baseline converges to the same validation
set accuracy but requires roughly an additional $2 \times 10^6$
minibatches to do so.
- **`C5`** [Section 'Exploring Model Design Space with Net2Net']: Adding four vertical-horizontal convolutional layer pairs to every Inception module via Net2DeeperNet achieved a new state-of-the-art 78.5% ImageNet validation accuracy.
  > This last approach paid off, yielding a model that sets a new state of the
art of 78.5% on our ImageNet validation set.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [MEDIUM] Algorithm 1 (Net2WiderNet) divides by wrong replication factor index c_j instead of c_{g^(i-1)(k)} (`tkt_1628a39af2f8`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Section 'Net2WiderNet', Algorithm 1 updates the transformed weight matrix via U^(i)_{k,j} <- (1/c_j) * W^(i)_{g^(i-1)(k), g^(i)(j)}. However, the vector c counts how many times each teacher unit from the previous layer (i-1) is replicated, so the correct denominator given in the displayed equation immediately below is c_{g^(i-1)(k)} = |{x | g^(i-1)(x) = g^(i-1)(k)}|. Using c_j scales each column j of U^(i) by an unrelated unit's count (breaking exact function preservation) and triggers an out-of-bounds or division-by-zero error whenever output index j exceeds the previous layer's teacher width. Additionally, the counting loop iterates j up to q (the student width) without specifying whether q is layer i-1's width or omitting the loop over input index k. Because the displayed equation in the text states the correct index, this is a localized pseudocode error (minor impact) rather than a failure of the method or reported experiments.

**Evidence Anchors:**
- **Location:** Section 'Net2WiderNet', Algorithm 1 (`text`, file `parsed/paper.md`)
> $\mU^{(i)}_{k,j} \leftarrow \frac{1}{c_j} \mW^{(i)}_{g^{(i-1)}(k), g^{(i)}(j)}$
- **Location:** Section 'Net2WiderNet', displayed equation (`text`, file `parsed/paper.md`)
> \mU^{(i)}_{k,j} = \frac{1}{|\{x| g^{(i-1)}(x) = g^{(i-1)}(k)\}|} \mW^{(i)}_{g^{(i-1)}(k), g^{(i)}(j)}

**Math / Logic Trace:**

Consider a 2-layer ReLU teacher x(2) -> h1(2) -> y(2) with x=[1.2, 0.7], W1=[[0.5, -0.3], [0.8, 0.6]], W2=[[0.4, 0.9], [-0.2, 0.7]]. Teacher output is y=[0.452, 1.086]. Widen h1 from n1=2 to q1=4 via g1=[0, 1, 0, 0], so replication counts are c=[3, 1]. Applying the text equation U2[k,j] = (1/c[g1[k]]) * W2[g1[k], g2[j]] yields y=[0.452, 1.086] (max error 2.22e-16). Applying Algorithm 1 literally with U2[k,j] = (1/c[j]) * W2[g1[k], g2[j]] yields y=[0.46, 3.174] (max error 2.088), violating function preservation. Moreover, for any layer where output width exceeds previous-layer teacher width, c_j is uninitialized/0 or out of bounds.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_alg1.py
```
- **Observed Summary:** Text equation matches teacher output y=[0.452, 1.086] (max_err=2.22e-16); Algorithm 1 gives y=[0.46, 3.174] (max_err=2.088000).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Section 'Net2WiderNet', Algorithm 1 updates the transformed weight matrix via U^(i)_{k,j} <- (1/c_j) * W^(i)_{g^(i-1)(k), g^(i)(j)}. However, the vector c counts how many times each teacher unit from the previous layer (i-1) is replicated, so the correct denominator given in the displayed equation immediately below is c_{g^(i-1)(k)} = |{x | g^(i-1)(x) = g^(i-1)(k)}|. Using c_j scales each column j of U^(i) by an unrelated unit's count (breaking exact function preservation) and triggers an out-of-bounds or division-by-zero error whenever output index j exceeds the previous layer's teacher width. Additionally, the counting loop iterates j up to q (the student width) without specifying whether q is layer i-1's width or omitting the loop over input index k. Because the displayed equation in the text states the correct index, this is a localized pseudocode error (minor impact) rather than a failure of the method or reported experiments.
  - **Anchor (Section 'Net2WiderNet', Algorithm 1, `text`, `parsed/paper.md`):**
    > $\mU^{(i)}_{k,j} \leftarrow \frac{1}{c_j} \mW^{(i)}_{g^{(i-1)}(k), g^{(i)}(j)}$
  - **Anchor (Section 'Net2WiderNet', displayed equation, `text`, `parsed/paper.md`):**
    > \mU^{(i)}_{k,j} = \frac{1}{|\{x| g^{(i-1)}(x) = g^{(i-1)}(k)\}|} \mW^{(i)}_{g^{(i-1)}(k), g^{(i)}(j)}
  - **Verification Command (`analysis`):** `python3 verify_alg1.py` (exit `0` — Text equation matches teacher output y=[0.452, 1.086] (max_err=2.22e-16); Algorithm 1 gives y=[0.46, 3.174] (max_err=2.088000).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against the LaTeX source in Section 'Net2WiderNet' and by executing the standalone Python counterexample. Algorithm 1 indeed divides by c_j (the output column index) instead of c_{g^(i-1)(k)} (the replication count of the mapped input unit from layer i-1). Running verify_alg1.py confirms exact function preservation for the displayed text equation (max_err=2.22e-16) and a large discrepancy for Algorithm 1 (y=[0.46, 3.174] vs teacher y=[0.452, 1.086], max_err=2.088000). Because the displayed equation in the text gives the correct denominator, this is properly classified as a minor localized pseudocode error that does not invalidate the paper's core Net2WiderNet method or experimental conclusions.
  - **Anchor (Section 'Net2WiderNet', Algorithm 1, `text`, `parsed/paper.md`):**
    > $\mU^{(i)}_{k,j} \leftarrow \frac{1}{c_j} \mW^{(i)}_{g^{(i-1)}(k), g^{(i)}(j)}$
  - **Verification Command (`analysis`):** `python3 verify_alg1.py` (exit `0` — Confirmed: text equation max_err=2.22e-16; Algorithm 1 max_err=2.088000.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
