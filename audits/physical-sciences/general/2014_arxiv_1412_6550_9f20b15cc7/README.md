# Audit Report: FitNets: Hints for Thin Deep Nets

## Executive Summary

- **Paper ID:** `arxiv_1412_6550_9f20b15cc7`
- **Status:** `completed`
- **Authors:** Adriana Romero, Nicolas Ballas, Samira Ebrahimi Kahou, Antoine Chassang, Carlo Gatta, Yoshua Bengio
- **Year:** 2014
- **Venue:** arXiv
- **Discipline:** Physical Sciences
- **DOI:** `10.48550/arxiv.1412.6550`
- **arXiv ID:** `1412.6550`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** Controlled benchmark experiments and ablations comparing standard backpropagation, knowledge distillation (KD), and hint-based training (HT) at fixed architectures and computational budgets across MNIST, CIFAR-10, CIFAR-100, SVHN, and AFLW
- **Generated At:** 2026-12-18 00:04:03 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 5 total (5 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 6 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 6 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Results on Benchmark Datasets > CIFAR-10 and CIFAR-100; inline CIFAR-10 accuracy table; Table 1 (table_1)] (Tables: table_1): On CIFAR-10, the 19-layer FitNet 4 (~2.5M parameters) reaches 91.61% accuracy, outperforming its ~9M-parameter teacher at 90.18% while using notably fewer parameters.
  > Table \ref{tab:cifar10} summarizes the obtained results. Our student model
outperforms the teacher model, while requiring notably fewer parameters,
- **`C2`** [Analysis of empirical results > Assisting the training of deep networks (Figure: Comparison of Standard Back-Propagation, Knowledge Distillation and Hint-based Training on CIFAR-10)] (Tables: table_2): Hint-based training enables training deeper thin networks than standard backpropagation or KD alone: at a ~30M-multiplication budget on CIFAR-10, standard backprop could not train networks with more than 5 layers and KD trained up to 7 layers, whereas HT trained 13-layer networks.
  > its limits for 7-layer networks. HT tends to ease these optimization issues and is able to train 13-layer networks of 30M multiplications.
- **`C3`** [Analysis of empirical results > Assisting the training of deep networks (Figure: Comparison of Standard Back-Propagation, Knowledge Distillation and Hint-based Training on CIFAR-10)] (Tables: table_2): Given a fixed computational budget, deeper hint-trained networks outperform shallower ones on CIFAR-10: an 11-layer network beats a 5-layer network by an absolute improvement of 4.11% at 107M multiplications and 3.4% at 30M multiplications.
  > Finally, Figure \ref{fig:depthexp} highlights that deep models have better performances
than shallower ones given a fixed computational budget. Indeed, considering
networks that are trained with hints, an 11-layer network outperforms a 5-layer network by
an absolute improvement of $4.11%$ for 107M multiplications and of
$3.4%$ for 30M multiplications.
- **`C4`** [Results on Benchmark Datasets > CIFAR-100 (in CIFAR-10 and CIFAR-100), SVHN, and MNIST; inline CIFAR-100, SVHN, and MNIST error/accuracy tables]: Across other benchmarks, FitNets match or beat their teachers with far fewer parameters and hints improve over KD/standard training: CIFAR-100 64.96% vs teacher 63.54% (~2.5M vs ~9M params); SVHN 2.42% vs 2.38% error (~1.5M vs ~4.9M); MNIST same-architecture error falls from 1.9% (standard backprop) to 0.65% (KD) to 0.51% (HT), below the teacher's 0.55% (~30K vs ~361K params).
  > CIFAR-100: To validate our approach, we trained a teacher network of maxout convolutional layers as reported in \citet{Goodfellow13} and used the same FitNet architecture as in CIFAR-10. As in \citet{Lee14}, we augmented the data with random flipping during training. Table \ref{tab:cifar100} summarizes the obtained results. As in the previous case, our FitNet outperforms the teacher model,
- **`C5`** [Analysis of empirical results > Trade-off Between Model Performance and Efficiency; Table 1 (table_1) and Table 3 (table_3)] (Tables: table_1, table_3): On CIFAR-10 there is a favourable speed/accuracy trade-off: FitNet 2 (~862K params, ~108M multiplications) reaches 91.06% with 4.64x speed-up and 10.44 compression versus the teacher (~9M, ~725M, 90.18%), while the smallest FitNet 1 is 36x compressed and 13.36x faster at 89.01%.
  > FitNet 1, our smallest network, with $36\times$ less capacity than the teacher, is one order of magnitude faster than the teacher and only witnesses a minor performance decrease of $1.3%$. FitNet 2, slightly increasing the capacity, outperforms
the teacher by $0.9%$, while still being faster by a strong $4.64$ factor.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 6)

### [HIGH] SVHN architecture contradictory: 13-layer model in Results vs FitNet 4 (19 layers) in appendix (`tkt_85c7dd7c3fc7`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `code_table_mismatch`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The SVHN section describes a 13-layer FitNet (11 convolutional layers plus fully-connected and softmax) with about 1.5M parameters, which is close to the 13-layer FitNet 3 in Table 1 (about 1.6M parameters, about 32.65% of the 4.9M-parameter SVHN teacher). The appendix twice says instead that the SVHN result uses the FitNet 4 architecture, which Table 1 defines as 19 layers and about 2.5M parameters (about 51.02% of the SVHN teacher). A reader therefore cannot tell which architecture or capacity produced the reported 2.42% SVHN error, or whether the stated 32% capacity figure refers to that model.

**Evidence Anchors:**
- **Location:** Results on Benchmark Datasets > SVHN (`text`)
> We trained a 13-layer FitNet composed of 11 maxout convolutional layers, a fully-connected layer and a softmax layer.
- **Location:** Supplementary Material > CIFAR-10/CIFAR-100 > FitNets (`appendix`)
> The results reported in Table \ref{tab:cifar10}, Table \ref{tab:cifar100} and Table \ref{tab:svhn} correspond to the FitNet 4 architecture.
- **Location:** Supplementary Material > SVHN (`appendix`)
> We used the FitNet 4 architecture outlined in Table \ref{tab:cifar100_fitnet}, initializing the network parameters randomly in U(-0.005,0.005) and training with the same hyper-parameters as in CIFAR-10.
- **Location:** Table 1 (`table`)
> | FitNet 3 | 13 | $\sim$1.6M | $\sim$392M | $91.10%$ | 1.37 | 5.62 |
- **Location:** Table 1 (`table`)
> | FitNet 4 | 19 | $\sim$2.5M | $\sim$382M | $\mathbf{91.61%}$ | 1.52 | 3.60 |

**Math / Logic Trace:**

SVHN main text layer count: 11 convolutional + 1 fully-connected + 1 softmax = 13 layers. Appendix identification: the SVHN table result corresponds to FitNet 4, and the SVHN appendix says the FitNet 4 architecture was used. Table 1 defines FitNet 4 as 19 layers with about 2.5M parameters, while the 13-layer model in Table 1 is FitNet 3 with about 1.6M parameters. Capacity against the SVHN teacher (about 4.9M): 1.6/4.9 = 32.65% (close to the text's 32% claim), 1.5/4.9 = 30.61% for the SVHN table's own FitNet size, but 2.5/4.9 = 51.02% for FitNet 4. The 13-layer description, the about-1.5M table entry and the 32% claim point to a FitNet-3-sized model; the appendix points to FitNet 4. Both cannot describe the same run, since SVHN and CIFAR-10 both use 32x32 colour inputs with 10 classes, so the same FitNet 4 architecture would not shrink from about 2.5M to about 1.5M parameters.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The SVHN section describes a 13-layer FitNet (11 convolutional layers plus fully-connected and softmax) with about 1.5M parameters, which is close to the 13-layer FitNet 3 in Table 1 (about 1.6M parameters, about 32.65% of the 4.9M-parameter SVHN teacher). The appendix twice says instead that the SVHN result uses the FitNet 4 architecture, which Table 1 defines as 19 layers and about 2.5M parameters (about 51.02% of the SVHN teacher). A reader therefore cannot tell which architecture or capacity produced the reported 2.42% SVHN error, or whether the stated 32% capacity figure refers to that model.
  - **Anchor (Results on Benchmark Datasets > SVHN, `text`):**
    > We trained a 13-layer FitNet composed of 11 maxout convolutional layers, a fully-connected layer and a softmax layer.
  - **Anchor (Supplementary Material > CIFAR-10/CIFAR-100 > FitNets, `appendix`):**
    > The results reported in Table \ref{tab:cifar10}, Table \ref{tab:cifar100} and Table \ref{tab:svhn} correspond to the FitNet 4 architecture.
  - **Anchor (Supplementary Material > SVHN, `appendix`):**
    > We used the FitNet 4 architecture outlined in Table \ref{tab:cifar100_fitnet}, initializing the network parameters randomly in U(-0.005,0.005) and training with the same hyper-parameters as in CIFAR-10.
  - **Anchor (Table 1, `table`):**
    > | FitNet 3 | 13 | $\sim$1.6M | $\sim$392M | $91.10%$ | 1.37 | 5.62 |
  - **Anchor (Table 1, `table`):**
    > | FitNet 4 | 19 | $\sim$2.5M | $\sim$382M | $\mathbf{91.61%}$ | 1.52 | 3.60 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in the main SVHN text, the appendix, and Table 1, with no resolving explanation anywhere in the paper. The main text describes 11 convolutional layers plus a fully-connected layer and a softmax layer, which is 13 layers and matches the 13-layer FitNet 3 row. The appendix twice identifies the SVHN result as FitNet 4, which Table 1 defines as 19 layers with about 2.5M parameters. The SVHN table size of about 1.5M and the claimed 32% of the 4.9M teacher also align with a FitNet-3-sized model (1.6/4.9 = 32.65%), not FitNet 4 (2.5/4.9 = 51.02%). Both datasets use 32x32 colour inputs with 10 classes, and no footnote or appendix passage explains an adapted FitNet 4 that would shrink to 13 layers or about 1.5M parameters, so a reader cannot tell which architecture produced the reported 2.42% SVHN error.
  - **Anchor (Results on Benchmark Datasets > SVHN, `text`):**
    > We trained a 13-layer FitNet composed of 11 maxout convolutional layers, a fully-connected layer and a softmax layer.
  - **Anchor (Supplementary Material > CIFAR-10/CIFAR-100 > FitNets, `appendix`):**
    > The results reported in Table \ref{tab:cifar10}, Table \ref{tab:cifar100} and Table \ref{tab:svhn} correspond to the FitNet 4 architecture.
  - **Anchor (Supplementary Material > SVHN, `appendix`):**
    > We used the FitNet 4 architecture outlined in Table \ref{tab:cifar100_fitnet}, initializing the network parameters randomly in U(-0.005,0.005) and training with the same hyper-parameters as in CIFAR-10.
  - **Anchor (Table 1, `table`):**
    > | FitNet 3 | 13 | $\sim$1.6M | $\sim$392M | $91.10%$ | 1.37 | 5.62 |
  - **Anchor (Table 1, `table`):**
    > | FitNet 4 | 19 | $\sim$2.5M | $\sim$382M | $\mathbf{91.61%}$ | 1.52 | 3.60 |

### [HIGH] FitNet 3 computation in Table 1 does not match its listed architecture (`tkt_b77eb3c7c932`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Recomputing multiplications from the appendix FitNet architectures (32x32 input, zero-padded 3x3 convolutions, two filters per listed maxout unit, pooling 32 to 16 to 8 to 1) reproduces Table 1 for FitNet 1 (30.15M computed vs about 30M listed), FitNet 2 (107.78M vs about 108M) and FitNet 4 (381.75M vs about 382M), but gives only 323.95M for FitNet 3 versus about 392M listed, a 68.05M gap. The fully-connected and softmax layers add less than 0.14M multiplications, so they cannot explain the gap. The same counting, with a 1000-filter fully-connected layer that reproduces FitNet 1 at 249,576 parameters versus about 250K and FitNet 2 at 861,928 versus about 862K, predicts 1,503,304 parameters for FitNet 3 rather than about 1.6M. Table 1 also reverses the ordering: the architectures give FitNet 3 below FitNet 4, while Table 1 lists FitNet 3 above FitNet 4. This distorts the middle point of the speed and size trade-off, although the FitNet 1, 2 and 4 rows that support the main conclusion check out.

**Evidence Anchors:**
- **Location:** Trade-off Between Model Performance and Efficiency, Table 1, FitNet 3 row (`table`)
> | FitNet 3 | 13 | $\sim$1.6M | $\sim$392M | $91.10%$ | 1.37 | 5.62 |
- **Location:** Trade-off Between Model Performance and Efficiency, Table 1, FitNet 4 row (`table`)
> | FitNet 4 | 19 | $\sim$2.5M | $\sim$382M | $\mathbf{91.61%}$ | 1.52 | 3.60 |
- **Location:** Appendix, FitNets description of convolution and maxout layers (`appendix`)
> kernel size $3 \times 3$, followed by a maxout non-linearity with two linear
- **Location:** Appendix, performance-efficiency FitNet architecture table header (`table`)
> | FitNet 1 | FitNet 2 | FitNet 3 | FitNet 4 |

**Math / Logic Trace:**

For each network, multiplications = sum over layers of (input units x 2 x output units x 9 x height x width), with input units = 3 for the image and the previous layer's units thereafter, and heights 32, 16, 8 in the three blocks. This gives convolution totals 30.08M, 107.64M, 323.81M and 381.62M for FitNets 1-4; adding fully-connected (last units x 1000) plus softmax (500 x 10) gives 30.15M, 107.78M, 323.95M and 381.75M. Table 1 lists about 30M, 108M, 392M and 382M, so only FitNet 3 disagrees (392 - 323.95 = 68.05M, about 21 percent above the computed total). Parameter totals with the same fully-connected counting are 249,576, 861,928, 1,503,304 and 2,544,712 versus about 250K, 862K, 1.6M and 2.5M listed.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Recomputing multiplications from the appendix FitNet architectures (32x32 input, zero-padded 3x3 convolutions, two filters per listed maxout unit, pooling 32 to 16 to 8 to 1) reproduces Table 1 for FitNet 1 (30.15M computed vs about 30M listed), FitNet 2 (107.78M vs about 108M) and FitNet 4 (381.75M vs about 382M), but gives only 323.95M for FitNet 3 versus about 392M listed, a 68.05M gap. The fully-connected and softmax layers add less than 0.14M multiplications, so they cannot explain the gap. The same counting, with a 1000-filter fully-connected layer that reproduces FitNet 1 at 249,576 parameters versus about 250K and FitNet 2 at 861,928 versus about 862K, predicts 1,503,304 parameters for FitNet 3 rather than about 1.6M. Table 1 also reverses the ordering: the architectures give FitNet 3 below FitNet 4, while Table 1 lists FitNet 3 above FitNet 4. This distorts the middle point of the speed and size trade-off, although the FitNet 1, 2 and 4 rows that support the main conclusion check out.
  - **Anchor (Trade-off Between Model Performance and Efficiency, Table 1, FitNet 3 row, `table`):**
    > | FitNet 3 | 13 | $\sim$1.6M | $\sim$392M | $91.10%$ | 1.37 | 5.62 |
  - **Anchor (Trade-off Between Model Performance and Efficiency, Table 1, FitNet 4 row, `table`):**
    > | FitNet 4 | 19 | $\sim$2.5M | $\sim$382M | $\mathbf{91.61%}$ | 1.52 | 3.60 |
  - **Anchor (Appendix, FitNets description of convolution and maxout layers, `appendix`):**
    > kernel size $3 \times 3$, followed by a maxout non-linearity with two linear
  - **Anchor (Appendix, performance-efficiency FitNet architecture table header, `table`):**
    > | FitNet 1 | FitNet 2 | FitNet 3 | FitNet 4 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed multiplications from the appendix architectures (zero-padded 3x3 convolutions, listed channels as maxout units with two filters each, spatial sizes 32/16/8 across the three blocks, plus a 1000-filter fully-connected layer and 500x10 softmax). This counting reproduces Table 1 almost exactly for FitNet 1 (30.15M computed vs ~30M listed), FitNet 2 (107.78M vs ~108M) and FitNet 4 (381.75M vs ~382M), and reproduces parameter counts for FitNet 1 (249,576 vs ~250K) and FitNet 2 (861,928 vs ~862K), confirming the counting convention. The alternative reading of listed channels as filters directly gives roughly half these totals and fails for every network. For FitNet 3 the same counting gives 323.95M versus ~392M listed, a 68.05M (~21%) gap, and 1,503,304 parameters versus ~1.6M listed. The fully-connected/softmax layers add under 0.14M multiplications and the hint regressor is evidently not counted for the other three networks (which match without it), so neither explains the gap; no footnote or appendix defends it. Table 1 also reverses the ordering versus FitNet 4. The flaw is confirmed as major for the middle point of the trade-off, while the FitNet 1, 2 and 4 rows supporting the main conclusion check out.
  - **Anchor (Trade-off Between Model Performance and Efficiency, Table 1, FitNet 3 row, `table`):**
    > | FitNet 3 | 13 | $\sim$1.6M | $\sim$392M | $91.10%$ | 1.37 | 5.62 |
  - **Anchor (Trade-off Between Model Performance and Efficiency, Table 1, FitNet 4 row, `table`):**
    > | FitNet 4 | 19 | $\sim$2.5M | $\sim$382M | $\mathbf{91.61%}$ | 1.52 | 3.60 |
  - **Anchor (Appendix, FitNets description of convolution and maxout layers, `appendix`):**
    > kernel size $3 \times 3$, followed by a maxout non-linearity with two linear
  - **Anchor (Appendix, performance-efficiency FitNet architecture table header, `table`):**
    > | FitNet 1 | FitNet 2 | FitNet 3 | FitNet 4 |

### [HIGH] Claimed 13-layer training exceeds the stated depth experiment (`tkt_91eb2f2f0aee`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The depth experiment is described as training networks with 3, 5, 7 and 9 convolutional layers followed by a fully-connected layer and a softmax layer, i.e. 5, 7, 9 and 11 layers in total, and its architecture table is headed 5, 7, 9 and 11 layers. The same section nevertheless states that hint-based training is able to train 13-layer networks of 30M multiplications. A 13-layer network in this counting would need 11 convolutional layers, which appears neither in the stated design nor in the architecture table; the 13-layer FitNet elsewhere in the paper uses hundreds of millions of multiplications, not 30M. The depth actually demonstrated at the 30M budget is therefore overstated by two layers, although training up to 11 layers still exceeds the stated limits for standard backpropagation (5 layers) and knowledge distillation (7 layers).

**Evidence Anchors:**
- **Location:** Assisting the training of deep networks, description of the depth experiment design (`text`)
> For each computational budget, we train networks composed of 3, 5, 7 and 9
- **Location:** Assisting the training of deep networks, description of the depth experiment design (`text`)
> convolutional layers, followed by a fully-connected layer and a softmax layer.
- **Location:** Assisting the training of deep networks, discussion of hint-based training limits (`text`)
> HT tends to ease these optimization issues and is able to train 13-layer networks of 30M multiplications.
- **Location:** Appendix, depth-experiment architecture table header (`table`)
> | 5 Layer | 7 Layer | 9 Layer | 11 Layer |

**Math / Logic Trace:**

Stated design: convolutional layers [3, 5, 7, 9] plus 2 further layers (fully-connected and softmax) gives total layers [5, 7, 9, 11], maximum 11. The claim is 13 layers at the 30M budget, exceeding the design maximum by 13 - 11 = 2 layers. No 13-layer (11-convolution) architecture is listed for this experiment.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The depth experiment is described as training networks with 3, 5, 7 and 9 convolutional layers followed by a fully-connected layer and a softmax layer, i.e. 5, 7, 9 and 11 layers in total, and its architecture table is headed 5, 7, 9 and 11 layers. The same section nevertheless states that hint-based training is able to train 13-layer networks of 30M multiplications. A 13-layer network in this counting would need 11 convolutional layers, which appears neither in the stated design nor in the architecture table; the 13-layer FitNet elsewhere in the paper uses hundreds of millions of multiplications, not 30M. The depth actually demonstrated at the 30M budget is therefore overstated by two layers, although training up to 11 layers still exceeds the stated limits for standard backpropagation (5 layers) and knowledge distillation (7 layers).
  - **Anchor (Assisting the training of deep networks, description of the depth experiment design, `text`):**
    > For each computational budget, we train networks composed of 3, 5, 7 and 9
  - **Anchor (Assisting the training of deep networks, description of the depth experiment design, `text`):**
    > convolutional layers, followed by a fully-connected layer and a softmax layer.
  - **Anchor (Assisting the training of deep networks, discussion of hint-based training limits, `text`):**
    > HT tends to ease these optimization issues and is able to train 13-layer networks of 30M multiplications.
  - **Anchor (Appendix, depth-experiment architecture table header, `table`):**
    > | 5 Layer | 7 Layer | 9 Layer | 11 Layer |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** The stated depth-experiment design is 3, 5, 7 and 9 convolutional layers followed by a fully-connected and a softmax layer, i.e. 5, 7, 9 and 11 layers total, and the architecture table is headed 5, 7, 9 and 11 layers. The same section later treats the 11-layer network as the deepest hint-trained network in the fixed-budget gain claim, yet also states that hint-based training is able to train 13-layer networks of 30M multiplications. A 13-layer network in this counting would need 11 convolutional layers, which appears in neither the stated design nor the architecture table, and no footnote or appendix describes such a 30M architecture; the other 13-layer FitNet in the paper uses hundreds of millions of multiplications. The demonstrated 30M depth is therefore overstated by two layers, although 11 layers still exceeds the stated standard-backpropagation (5) and KD (7) limits, so the qualitative ordering survives.
  - **Anchor (Assisting the training of deep networks, description of the depth experiment design, `text`):**
    > For each computational budget, we train networks composed of 3, 5, 7 and 9
  - **Anchor (Assisting the training of deep networks, description of the depth experiment design, `text`):**
    > convolutional layers, followed by a fully-connected layer and a softmax layer.
  - **Anchor (Assisting the training of deep networks, discussion of hint-based training limits, `text`):**
    > HT tends to ease these optimization issues and is able to train 13-layer networks of 30M multiplications.
  - **Anchor (Appendix, depth-experiment architecture table header, `table`):**
    > | 5 Layer | 7 Layer | 9 Layer | 11 Layer |

### [MEDIUM] AFLW FitNets: 8 widths listed for 7 claimed layers and a learning rate that rises while called decay (`tkt_23944282fff2`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `code_table_mismatch`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** For the AFLW face-detection experiment the paper says each FitNet has 7 convolutional layers, but the appendix then lists 8 layer widths for FitNet 1 (16-32-32-32-32-32-32-32) and 8 widths for FitNet 2 (32-64-64-64-64-64-64-64). The same appendix says the learning rate was initialized to 0.001 and decayed until reaching 0.01, which is a tenfold increase, not a decay. Because of these conflicting specifications, a reader cannot reconstruct the exact AFLW architectures or training schedule that produced the reported errors.

**Evidence Anchors:**
- **Location:** Results on Benchmark Datasets > AFLW (`text`)
> Both FitNets have 7 ReLU convolutional layers and a sigmoid output layer.
- **Location:** Supplementary Material > AFLW (`appendix`)
> We designed two FitNets of 7 ReLU convolutional layers. Fitnet 1's layers have 16-32-32-32-32-32-32-32 units, respectively, followed by a sigmoid layer. Fitnet 2's layers have 32-64-64-64-64-64-64-64 units, respectively, followed by a sigmoid layer.
- **Location:** Supplementary Material > AFLW (`appendix`)
> initialized the learning rate to 0.001 and decayed it for the first 100 epochs until reaching 0.01

**Math / Logic Trace:**

Width counts: '16-32-32-32-32-32-32-32' contains 8 numbers and '32-64-64-64-64-64-64-64' contains 8 numbers, although both models are described as having 7 convolutional layers 'respectively' followed by a separate sigmoid layer, so the extra number cannot be the output layer. Learning rate: final/initial = 0.01/0.001 = 10.0, so the described endpoint is ten times the starting value, contradicting the word 'decayed'. Either the layer count, one width, or the learning-rate values are misstated, and the paper does not say which, so the AFLW runs are not reproducible from the text.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** For the AFLW face-detection experiment the paper says each FitNet has 7 convolutional layers, but the appendix then lists 8 layer widths for FitNet 1 (16-32-32-32-32-32-32-32) and 8 widths for FitNet 2 (32-64-64-64-64-64-64-64). The same appendix says the learning rate was initialized to 0.001 and decayed until reaching 0.01, which is a tenfold increase, not a decay. Because of these conflicting specifications, a reader cannot reconstruct the exact AFLW architectures or training schedule that produced the reported errors.
  - **Anchor (Results on Benchmark Datasets > AFLW, `text`):**
    > Both FitNets have 7 ReLU convolutional layers and a sigmoid output layer.
  - **Anchor (Supplementary Material > AFLW, `appendix`):**
    > We designed two FitNets of 7 ReLU convolutional layers. Fitnet 1's layers have 16-32-32-32-32-32-32-32 units, respectively, followed by a sigmoid layer. Fitnet 2's layers have 32-64-64-64-64-64-64-64 units, respectively, followed by a sigmoid layer.
  - **Anchor (Supplementary Material > AFLW, `appendix`):**
    > initialized the learning rate to 0.001 and decayed it for the first 100 epochs until reaching 0.01
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in the main AFLW text and the AFLW appendix, with no later correction in the paper. Both FitNets are said to have 7 convolutional layers followed by a separate sigmoid layer, yet the appendix lists 8 widths for each model (16-32-32-32-32-32-32-32 and 32-64-64-64-64-64-64-64), so the extra width cannot be the output layer that is separately mentioned. The same appendix says the learning rate was initialized to 0.001 and decayed until reaching 0.01, but 0.01/0.001 = 10, a tenfold increase rather than a decay. Because the paper does not say which of the conflicting layer counts, widths, or learning-rate values is wrong, the exact AFLW architectures and training schedule cannot be reconstructed from the text as written.
  - **Anchor (Results on Benchmark Datasets > AFLW, `text`):**
    > Both FitNets have 7 ReLU convolutional layers and a sigmoid output layer.
  - **Anchor (Supplementary Material > AFLW, `appendix`):**
    > We designed two FitNets of 7 ReLU convolutional layers. Fitnet 1's layers have 16-32-32-32-32-32-32-32 units, respectively, followed by a sigmoid layer. Fitnet 2's layers have 32-64-64-64-64-64-64-64 units, respectively, followed by a sigmoid layer.
  - **Anchor (Supplementary Material > AFLW, `appendix`):**
    > initialized the learning rate to 0.001 and decayed it for the first 100 epochs until reaching 0.01

### [MEDIUM] AFLW errors are best-validation values with no untouched test set described (`tkt_4a4646fce19d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The AFLW experiment uses 90% of the extracted patches for training and describes no separate test set: the remaining 10% is the validation set, the teacher's 4.21% error is reported on that validation set, and the appendix says the best validation value was picked after 500 epochs. Reporting the best validation error found during training, on the same slice used to pick it, gives optimistic errors rather than an estimate from untouched data, so the AFLW teacher-versus-student comparisons do not measure performance on unseen patches.

**Evidence Anchors:**
- **Location:** Results on Benchmark Datasets > AFLW (`text`)
> We used $90%$ of the extracted patches to train the network.
- **Location:** Results on Benchmark Datasets > AFLW (`text`)
> The teacher network achieved $4.21%$ misclassification error on the validation set.
- **Location:** Supplementary Material > AFLW (`appendix`)
> We picked the best validation value after a 500 epochs.

**Math / Logic Trace:**

Split accounting from the stated counts: 25,000 positive + 25,000 negative = 50,000 patches; 90% training leaves 10% (about 5,000 patches), and 90% + 10% = 100%, leaving 0% for an untouched test set. The only non-training slice named is the validation set. The appendix says the best validation value was picked in a 500-epoch run, and the teacher error is explicitly reported on the validation set, with no test-set split introduced for the FitNet AFLW errors. Selecting the best epoch on a set and then reporting performance on that same set biases the reported error downward; an untouched test slice would be needed for an unbiased AFLW comparison.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The AFLW experiment uses 90% of the extracted patches for training and describes no separate test set: the remaining 10% is the validation set, the teacher's 4.21% error is reported on that validation set, and the appendix says the best validation value was picked after 500 epochs. Reporting the best validation error found during training, on the same slice used to pick it, gives optimistic errors rather than an estimate from untouched data, so the AFLW teacher-versus-student comparisons do not measure performance on unseen patches.
  - **Anchor (Results on Benchmark Datasets > AFLW, `text`):**
    > We used $90%$ of the extracted patches to train the network.
  - **Anchor (Results on Benchmark Datasets > AFLW, `text`):**
    > The teacher network achieved $4.21%$ misclassification error on the validation set.
  - **Anchor (Supplementary Material > AFLW, `appendix`):**
    > We picked the best validation value after a 500 epochs.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in the main AFLW text and appendix after checking the full AFLW sections for any separate test split: none is described. Ninety percent of patches are used for training, the teacher error is explicitly reported on the validation set, and the appendix says the best validation value was picked after 500 epochs, with the same stopping criterion used for the second stage. The remaining 10% is therefore the validation slice used to select the reported result, leaving no untouched test slice for the AFLW errors. Validation patches were not used for gradient updates, but choosing the best epoch on the same slice that is then reported makes the errors optimistic rather than an unbiased estimate on untouched data, so the AFLW comparisons do not measure performance on unseen patches.
  - **Anchor (Results on Benchmark Datasets > AFLW, `text`):**
    > We used $90%$ of the extracted patches to train the network.
  - **Anchor (Results on Benchmark Datasets > AFLW, `text`):**
    > The teacher network achieved $4.21%$ misclassification error on the validation set.
  - **Anchor (Supplementary Material > AFLW, `appendix`):**
    > We picked the best validation value after a 500 epochs.
  - **Anchor (Supplementary Material > AFLW, `appendix`):**
    > We used $90%$ of the data for training.
  - **Anchor (Supplementary Material > AFLW, `appendix`):**
    > We used the same mini-batch size, learning rate and stopping criterion to train the second stage.

### [MEDIUM] Depth comparison budgets are not actually equal across depths (`tkt_a81bbf07ee9d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper frames the depth study as comparing deeper and shallower networks at a fixed computational budget, described as approximately 30M and 107M multiplications. Recomputing the listed architectures gives, at the nominal 30M budget, 27.20M multiplications for the 5-layer network, 29.27M for 7 layers, 29.86M for 9 layers and 30.15M for 11 layers; at the nominal 107M budget the totals are 101.58M, 104.53M, 106.30M and 107.78M. The 11-layer network therefore uses 10.8 percent more multiplications than the 5-layer network at the smaller budget and 6.1 percent more at the larger budget. The reported fixed-budget gains of deeper over shallower hint-trained networks are thus partly confounded by extra computation given to the deeper models, so attributing the whole gain to depth alone overstates how tightly the budgets were matched. The budgets are described as approximate and the accuracy gains are large, so this is a minor distortion rather than a reversal of the depth finding.

**Evidence Anchors:**
- **Location:** Analysis of empirical results, introduction to the depth comparison (`text`)
> We compare networks of increasing depth given a fixed computational
- **Location:** Assisting the training of deep networks, budget description (`text`)
> consider two computational budgets of approximately 30M and 107M
- **Location:** Assisting the training of deep networks, fixed-budget depth claim (`text`)
> than shallower ones given a fixed computational budget. Indeed, considering

**Math / Logic Trace:**

Using the same multiplication counting that reproduces Table 1 for FitNets 1, 2 and 4, the depth-experiment architectures total 27.20M, 29.27M, 29.86M and 30.15M at the nominal 30M budget and 101.58M, 104.53M, 106.30M and 107.78M at the nominal 107M budget. Ratios for the deepest versus shallowest: 30.15/27.20 - 1 = 10.8 percent more at 30M nominal, and 107.78/101.58 - 1 = 6.1 percent more at 107M nominal.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper frames the depth study as comparing deeper and shallower networks at a fixed computational budget, described as approximately 30M and 107M multiplications. Recomputing the listed architectures gives, at the nominal 30M budget, 27.20M multiplications for the 5-layer network, 29.27M for 7 layers, 29.86M for 9 layers and 30.15M for 11 layers; at the nominal 107M budget the totals are 101.58M, 104.53M, 106.30M and 107.78M. The 11-layer network therefore uses 10.8 percent more multiplications than the 5-layer network at the smaller budget and 6.1 percent more at the larger budget. The reported fixed-budget gains of deeper over shallower hint-trained networks are thus partly confounded by extra computation given to the deeper models, so attributing the whole gain to depth alone overstates how tightly the budgets were matched. The budgets are described as approximate and the accuracy gains are large, so this is a minor distortion rather than a reversal of the depth finding.
  - **Anchor (Analysis of empirical results, introduction to the depth comparison, `text`):**
    > We compare networks of increasing depth given a fixed computational
  - **Anchor (Assisting the training of deep networks, budget description, `text`):**
    > consider two computational budgets of approximately 30M and 107M
  - **Anchor (Assisting the training of deep networks, fixed-budget depth claim, `text`):**
    > than shallower ones given a fixed computational budget. Indeed, considering
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed the depth-experiment architectures using the same counting validated against Table 1 for FitNets 1, 2 and 4. At the nominal 30M budget the totals are 27.20M (5-layer), 29.27M (7-layer), 29.86M (9-layer) and 30.15M (11-layer); at the nominal 107M budget they are 101.58M, 104.53M, 106.30M and 107.78M. The deepest network therefore uses 10.8% more multiplications than the shallowest at the smaller budget and 6.1% more at the larger budget, monotonically with depth, so the fixed-budget depth gains are partly confounded by unequal computation. The paper defines the budget as forward-propagation multiplications, matching this counting, and describes the budgets only as approximate without stating a tolerance, so this is correctly rated minor: it overstates how tightly budgets were matched but does not reverse the large reported depth gains.
  - **Anchor (Analysis of empirical results, introduction to the depth comparison, `text`):**
    > We compare networks of increasing depth given a fixed computational
  - **Anchor (Assisting the training of deep networks, budget description, `text`):**
    > consider two computational budgets of approximately 30M and 107M
  - **Anchor (Assisting the training of deep networks, fixed-budget depth claim, `text`):**
    > than shallower ones given a fixed computational budget. Indeed, considering


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
