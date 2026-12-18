# Audit Report: arXiv:1908.00709

## Executive Summary

- **Paper ID:** `arxiv_1908_00709_953623f2da`
- **Status:** `in_review`
- **Authors:** Xin James He, Kaiyong Zhao, Xiaowen Chu
- **Year:** 2020
- **Venue:** Knowledge-Based Systems
- **Discipline:** Physical Sciences
- **DOI:** `10.1016/j.knosys.2020.106622`
- **arXiv ID:** `1908.00709`
- **Paper Type:** `review_survey`
- **Identification Strategy:** None - narrative survey synthesis and descriptive comparison of published NAS results; no primary experiment, causal identification strategy, or original statistical estimation
- **Generated At:** 2026-12-18 01:13:38 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 6 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 4 |
| Total Tickets | 10 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract and Introduction] (Tables: table_1): This survey covers a broader range of AutoML methods than prior surveys, spanning data preparation, feature engineering, hyperparameter optimization, and neural architecture search (NAS), with detailed coverage of all four areas.
  > to the best of our knowledge, our survey covers a broader range of AutoML methods
- **`C2`** [NAS Discussion - NAS Performance Comparison (Tables 3 and 4)] (Tables: table_3, table_4): Early EA- and RL-based NAS methods achieved high accuracy at very large search cost, whereas later parameter-sharing and gradient-descent-based methods (e.g. ENAS, DARTS and successors) substantially reduce GPU-day cost while achieving comparable or state-of-the-art accuracy on CIFAR-10 and ImageNet.
  > We also observe that gradient descent-based architecture optimization methods can substantially reduce the computational resource consumption for searching, and achieve SOTA results.
- **`C3`** [Model Generation - Grid and Random Search, and NAS Discussion - NAS Performance Comparison] (Tables: table_3, table_4): Random search is a competitive NAS baseline: with early stopping or weight sharing it performs as well as, or outperforms, sophisticated RL/gradient methods such as ENAS and DARTS in the cited studies.
  > Specifically, RS with an early-stopping strategy performs as well as ENAS \cite{enas}, which is an RL-based leading NAS method.
- **`C4`** [Model Generation - Cell-based Search Space (Complexity)]: For typical values M=5, L=10 and B=3, the cell-based search space is far smaller than the entire-structured search space, making cell-based search more efficient.
  > then $N_{entire}=3.44\times10^{20}$ is much larger than $N_{cell}=5.06\times10^{16}$
- **`C5`** [NAS Discussion - NAS Performance Comparison and NAS-Bench Dataset] (Tables: table_3, table_4): The CIFAR-10 and ImageNet comparison tables are not a fully fair head-to-head comparison because the cited methods were obtained under different training hyperparameters and data augmentation settings; NAS-Bench tabular datasets were proposed to improve reproducibility.
  > Although Tables \ref{table:NAS_cifar_perf} and \ref{table:NAS_imagenet_perf} present a clear comparison between different NAS methods, the results of different methods are obtained under different settings, such as training-related hyperparameters (e.g., batch size and training epochs) and data augmentation (e.g., Cutout \cite{cutout}).

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 6)

### [HIGH] Table 3 credits the wrong sharpDARTS row and hides AutoAugment and Cutout behind its top accuracy (`tkt_d4933eca4564`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 3 lists 'sharpDARTS' at 98.07% accuracy, 3.6 million parameters and 0.8 GPU days, with no '+c/o' marker, and the text presents gradient-based methods achieving state-of-the-art results as a main takeaway. In the original paper, the 3.6M-parameter / 0.8-GPU-day row is a different method, SharpSepConvDARTS. Its 98.07% figure is 100 minus the best single run's 1.93% validation error; the reported mean is 1.98 +/- 0.07% error (98.02%). That best result also used AutoAugment (a searched image-augmentation policy) on top of Cutout, with a 2,000-epoch training schedule. Without AutoAugment the same 3.6M / 0.8-day method is 97.55%, and the method actually named sharpDARTS is 97.03% without AutoAugment (1.98M parameters, 1.8 GPU days). The survey therefore credits the wrong row, uses a best single run rather than the reported mean, and hides the extra training tricks behind the table's highest accuracy.

**Evidence Anchors:**
- **Location:** Table 3, sharpDARTS row (`table`, file `parsed/paper.md`)
> | sharpDARTS \cite{sharpdarts} | ArXiv19 | 3.6 | 98.07 | 0.8 | 1 2080Ti |  |
- **Location:** NAS Performance Comparison (`text`, file `parsed/paper.md`)
> We also observe that gradient descent-based architecture optimization methods can substantially reduce the computational resource consumption for searching, and achieve SOTA results.
- **Location:** Table 3 caption (`table`, file `parsed/paper.md`)
> ``c/o'' indicates the use of Cutout \cite{cutout}.

**Math / Logic Trace:**

Survey row (3.6M, 98.07%, 0.8 days) matches original SharpSepConvDARTS row (3.6M, 0.8 days), not original sharpDARTS row (1.98M, 1.8 days). 100-1.93=98.07 is the best single SharpSepConvDARTS run; mean is 100-1.98=98.02. Comparable no-AutoAugment SharpSepConvDARTS error 2.45 gives 97.55, so survey overstates by 98.07-97.55=0.52 points. Original caption states AutoAugment rows use 2,000 epochs, non-AutoAugment rows use 1,000 epochs to match past work, and all algorithms use Cutout except ProgressiveNAS; survey row has no '+c/o' marker and no AutoAugment note.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 3 lists 'sharpDARTS' at 98.07% accuracy, 3.6 million parameters and 0.8 GPU days, with no '+c/o' marker, and the text presents gradient-based methods achieving state-of-the-art results as a main takeaway. In the original paper, the 3.6M-parameter / 0.8-GPU-day row is a different method, SharpSepConvDARTS. Its 98.07% figure is 100 minus the best single run's 1.93% validation error; the reported mean is 1.98 +/- 0.07% error (98.02%). That best result also used AutoAugment (a searched image-augmentation policy) on top of Cutout, with a 2,000-epoch training schedule. Without AutoAugment the same 3.6M / 0.8-day method is 97.55%, and the method actually named sharpDARTS is 97.03% without AutoAugment (1.98M parameters, 1.8 GPU days). The survey therefore credits the wrong row, uses a best single run rather than the reported mean, and hides the extra training tricks behind the table's highest accuracy.
  - **Anchor (Table 3, sharpDARTS row, `table`, `parsed/paper.md`):**
    > | sharpDARTS \cite{sharpdarts} | ArXiv19 | 3.6 | 98.07 | 0.8 | 1 2080Ti |  |
  - **Anchor (NAS Performance Comparison, `text`, `parsed/paper.md`):**
    > We also observe that gradient descent-based architecture optimization methods can substantially reduce the computational resource consumption for searching, and achieve SOTA results.
  - **Anchor (Table 3 caption, `table`, `parsed/paper.md`):**
    > ``c/o'' indicates the use of Cutout \cite{cutout}.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against the original sharpDARTS paper. Its Table 2 assigns the survey's 3.6M-parameter, 0.8-GPU-day row to SharpSepConvDARTS, not sharpDARTS: SharpSepConvDARTS with AutoAugment has mean validation error 1.98 +/- 0.07 (best single run 1.93, giving the survey's 98.07), while actual sharpDARTS has 1.98M parameters, 1.8 GPU days, and errors 2.29 +/- 0.06 with AutoAugment and 2.97 without. The same 3.6M method without AutoAugment is 2.45% error (97.55%). The original caption states AutoAugment rows used 2,000 epochs versus 1,000 without, and that all algorithms used Cutout except ProgressiveNAS. The survey row omits both the +c/o marker and any AutoAugment note, uses a best single run under the wrong variant name, and then relies on gradient methods achieving SOTA results. The generic fairness caveat in the survey does not disclose this variant, best-run, or augmentation mismatch.
  - **Anchor (Table 3, sharpDARTS row, `table`, `parsed/paper.md`):**
    > | sharpDARTS \cite{sharpdarts} | ArXiv19 | 3.6 | 98.07 | 0.8 | 1 2080Ti |  |
  - **Anchor (NAS Performance Comparison, `text`, `parsed/paper.md`):**
    > We also observe that gradient descent-based architecture optimization methods can substantially reduce the computational resource consumption for searching, and achieve SOTA results.
  - **Anchor (Table 3 caption, `table`, `parsed/paper.md`):**
    > ``c/o'' indicates the use of Cutout \cite{cutout}.

### [HIGH] RandomNAS is said to outperform ENAS and DARTS, but the cited study and Table 3 show comparability at higher total cost (`tkt_fd068e5e24d8`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The text says random search with shared weights could outperform ENAS and DARTS. Table 3 itself lists RandomNAS at 97.15% versus DARTS (second order) with Cutout at 97.23% (DARTS ahead by 0.08 points, about 8 images in a 10,000-image test set) and ENAS+micro with Cutout at 97.11% (ahead by only 0.04 points, about 4 images). The original RandomNAS paper calls its average result, 2.85 +/- 0.08% error (97.15%), comparable to DARTS and SNAS, not better; DARTS's average error there is 2.76 +/- 0.09%. The survey also reports only the 2.7 GPU-day stage-1 cost and no Cutout marker, whereas the original Table 1 says all methods were trained with Cutout and gives RandomNAS a 9.7 GPU-day total (P100) versus 5.0 for DARTS. The early-stopping claim likewise uses the original's best seed (2.85% error) while its average is 3.03 +/- 0.13% error (96.97%), below ENAS's best 97.11%.

**Evidence Anchors:**
- **Location:** NAS Performance Comparison (`text`, file `parsed/paper.md`)
> The authors in \cite{nas_random} demonstrated that RS with weight-sharing could outperform a series of powerful methods, such as ENAS \cite{enas} and DARTS \cite{darts_liu18}.
- **Location:** Table 3, RandomNAS row (`table`, file `parsed/paper.md`)
> | RandomNAS \cite{nas_random} | UAI19 | 4.3 | 97.15 | 2.7 | - |  |
- **Location:** Table 3, DARTS (second order) row (`table`, file `parsed/paper.md`)
> | DARTS(second order)+c/o\cite{darts_liu18} | ICLR19 | 3.3 | 97.23 | 4 | 4 1080Ti |  |
- **Location:** Model Generation, Grid and Random Search (`text`, file `parsed/paper.md`)
> Specifically, RS with an early-stopping strategy performs as well as ENAS \cite{enas}, which is an RL-based leading NAS method.

**Math / Logic Trace:**

97.15-97.23=-0.08 points versus DARTS and 97.15-97.11=+0.04 versus ENAS in Table 3 itself; on 10,000 test images these are 8 and 4 images. Original averages: RandomNAS 100-2.85=97.15, DARTS 100-2.76=97.24, ENAS best 100-2.89=97.11, with reported spreads +/-0.08 to +/-0.14, so 'outperform DARTS' is unsupported. Cost: survey 2.7 is original stage-1; original total is 9.7, ratio 9.7/2.7=3.59x survey cost and 9.7/5.0=1.94x DARTS total in same original table. Original caption: all methods trained with cutout, so missing '+c/o' hides a shared training trick. ASHA average 100-3.03=96.97 versus ENAS best 97.11 shows early-stopping claim rests on best seed 2.85 error.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The text says random search with shared weights could outperform ENAS and DARTS. Table 3 itself lists RandomNAS at 97.15% versus DARTS (second order) with Cutout at 97.23% (DARTS ahead by 0.08 points, about 8 images in a 10,000-image test set) and ENAS+micro with Cutout at 97.11% (ahead by only 0.04 points, about 4 images). The original RandomNAS paper calls its average result, 2.85 +/- 0.08% error (97.15%), comparable to DARTS and SNAS, not better; DARTS's average error there is 2.76 +/- 0.09%. The survey also reports only the 2.7 GPU-day stage-1 cost and no Cutout marker, whereas the original Table 1 says all methods were trained with Cutout and gives RandomNAS a 9.7 GPU-day total (P100) versus 5.0 for DARTS. The early-stopping claim likewise uses the original's best seed (2.85% error) while its average is 3.03 +/- 0.13% error (96.97%), below ENAS's best 97.11%.
  - **Anchor (NAS Performance Comparison, `text`, `parsed/paper.md`):**
    > The authors in \cite{nas_random} demonstrated that RS with weight-sharing could outperform a series of powerful methods, such as ENAS \cite{enas} and DARTS \cite{darts_liu18}.
  - **Anchor (Table 3, RandomNAS row, `table`, `parsed/paper.md`):**
    > | RandomNAS \cite{nas_random} | UAI19 | 4.3 | 97.15 | 2.7 | - |  |
  - **Anchor (Table 3, DARTS (second order) row, `table`, `parsed/paper.md`):**
    > | DARTS(second order)+c/o\cite{darts_liu18} | ICLR19 | 3.3 | 97.23 | 4 | 4 1080Ti |  |
  - **Anchor (Model Generation, Grid and Random Search, `text`, `parsed/paper.md`):**
    > Specifically, RS with an early-stopping strategy performs as well as ENAS \cite{enas}, which is an RL-based leading NAS method.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** The survey's own Table 3 contradicts an outperform-DARTS reading: RandomNAS is 97.15 versus DARTS (second order)+c/o at 97.23, and only 0.04 points above ENAS+micro+c/o, roughly four images on a 10,000-image test set. In Li and Talwalkar's original study, random search with weight sharing averages 2.85 +/- 0.08% error and is described as comparable to SNAS and DARTS, whereas DARTS (second order) averages 2.76 +/- 0.09% error. The original table gives RandomNAS stage-1 cost 2.7 but total cost 9.7 GPU days, versus DARTS total 5.0, and its caption states all methods were trained with cutout; the survey reports only 2.7 and omits the +c/o marker. The early-stopping ASHA result likewise averages 3.03 +/- 0.13% error, with 2.85% being the best seed. 'Outperform ENAS and DARTS' and the understated cost are therefore unsupported.
  - **Anchor (NAS Performance Comparison, `text`, `parsed/paper.md`):**
    > The authors in \cite{nas_random} demonstrated that RS with weight-sharing could outperform a series of powerful methods, such as ENAS \cite{enas} and DARTS \cite{darts_liu18}.
  - **Anchor (Table 3, RandomNAS row, `table`, `parsed/paper.md`):**
    > | RandomNAS \cite{nas_random} | UAI19 | 4.3 | 97.15 | 2.7 | - |  |
  - **Anchor (Table 3, DARTS (second order) row, `table`, `parsed/paper.md`):**
    > | DARTS(second order)+c/o\cite{darts_liu18} | ICLR19 | 3.3 | 97.23 | 4 | 4 1080Ti |  |
  - **Anchor (Model Generation, Grid and Random Search, `text`, `parsed/paper.md`):**
    > Specifically, RS with an early-stopping strategy performs as well as ENAS \cite{enas}, which is an RL-based leading NAS method.

### [HIGH] Hierarchical-random row mixes the accuracy of a 7,000-sample search with the cost of a 200-sample search (`tkt_c4192360b95d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 3 pairs Hierarchical-random at 96.09% accuracy with only 8 GPU days on 200 GPUs, next to Hierarchical-EAS at 96.25% and 300 GPU days, implying random search is 37.5 times cheaper for only 0.16 points less accuracy. In the original Liu et al. study, random search over 200 designs gives 95.96% (4.04% error) and costs 200 GPU-hours, about 8.3 GPU days. Random search over 7,000 designs gives the survey's 96.09% (3.91% error) but costs about 7,000 GPU-hours, or 291.7 GPU days, essentially the same as evolution over 7,000 designs (96.25%, 300 GPU days). The survey row therefore takes its accuracy from the large random search and its cost from the small one.

**Evidence Anchors:**
- **Location:** Table 3, Hierarchical-random row (`table`, file `parsed/paper.md`)
> | Hierarchical-random \cite{liu_hierarchical_2018} | ICLR18 | 15.7 | 96.09 | 8 | 200 |  |
- **Location:** Table 3, Hierarchical-EAS row (`table`, file `parsed/paper.md`)
> | Hierarchical-EAS \cite{liu_hierarchical_2018} | ICLR18 | 15.7 | 96.25 | 300 | 200 |  |

**Math / Logic Trace:**

Original errors: 200-sample random 4.04 gives 95.96%; 7,000-sample random 3.91 gives 96.09% (survey accuracy); evolution 3.75 gives 96.25% (survey). Original text: one design fitness evaluation takes 1 GPU-hour on one P100. Costs: 200x1/24=8.33 GPU days (survey cost 8); 7000x1/24=291.67 GPU days; evolution 200 GPUs x 1.5 days =300. Survey ratio 300/8=37.5x mixes runs; comparable 7,000-design ratio is 300/291.67=1.03x.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 3 pairs Hierarchical-random at 96.09% accuracy with only 8 GPU days on 200 GPUs, next to Hierarchical-EAS at 96.25% and 300 GPU days, implying random search is 37.5 times cheaper for only 0.16 points less accuracy. In the original Liu et al. study, random search over 200 designs gives 95.96% (4.04% error) and costs 200 GPU-hours, about 8.3 GPU days. Random search over 7,000 designs gives the survey's 96.09% (3.91% error) but costs about 7,000 GPU-hours, or 291.7 GPU days, essentially the same as evolution over 7,000 designs (96.25%, 300 GPU days). The survey row therefore takes its accuracy from the large random search and its cost from the small one.
  - **Anchor (Table 3, Hierarchical-random row, `table`, `parsed/paper.md`):**
    > | Hierarchical-random \cite{liu_hierarchical_2018} | ICLR18 | 15.7 | 96.09 | 8 | 200 |  |
  - **Anchor (Table 3, Hierarchical-EAS row, `table`, `parsed/paper.md`):**
    > | Hierarchical-EAS \cite{liu_hierarchical_2018} | ICLR18 | 15.7 | 96.25 | 300 | 200 |  |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified against Liu et al.'s original Table 1 and text. Hierarchical random search over 200 samples has 4.04% CIFAR-10 error (95.96%), over 7,000 samples has 3.91% error (96.09%, the survey accuracy), and hierarchical evolution over 7,000 samples has 3.75% error (96.25%, the adjacent survey row). The original states one fitness evaluation takes one hour on a single P100, random search over 200 architectures on 200 GPUs takes one hour wall-clock (200 GPU-hours, about 8.3 GPU days, matching the survey's 8), while evolution over 7,000 steps on 200 GPUs takes 1.5 days wall-clock (300 GPU days). A 7,000-sample random search therefore costs about 291.7 GPU days, not 8. The survey row combines the 7,000-sample accuracy with the 200-sample cost, creating a spurious 37.5-fold cost advantage instead of the comparable roughly 1.03-fold ratio.
  - **Anchor (Table 3, Hierarchical-random row, `table`, `parsed/paper.md`):**
    > | Hierarchical-random \cite{liu_hierarchical_2018} | ICLR18 | 15.7 | 96.09 | 8 | 200 |  |
  - **Anchor (Table 3, Hierarchical-EAS row, `table`, `parsed/paper.md`):**
    > | Hierarchical-EAS \cite{liu_hierarchical_2018} | ICLR18 | 15.7 | 96.25 | 300 | 200 |  |

### [MEDIUM] RENASNet accuracy in Table 3 is six points below the cited paper's result (`tkt_98daf424bf1d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 3 lists RENASNet with Cutout at 91.12% accuracy, 3.5 million parameters, 1.5 GPU days and 4 GPUs, making it the lowest accuracy in the whole CIFAR-10 table. In the original RENAS paper (CVPR 2019), the same row - RENASNet (6,32) with cutout, 4 GPUs, 1.5 days, 3.5M parameters - reports a 2.88 +/- 0.02% error rate, which is 97.12% accuracy. Every other field matches the original, isolating the accuracy as a transcription/conversion error of exactly 6.00 points. This is a single hybrid-method row and does not overturn the survey's main cost-versus-accuracy trends, hence the minor tier, but it badly distorts that row.

**Evidence Anchors:**
- **Location:** Table 3, RENASNet row (`table`, file `parsed/paper.md`)
> | RENASNet+c/o\cite{reinf_evolv} | CVPR19 | 3.5 | 91.12 | 1.5 | 4 | EA+RL |

**Math / Logic Trace:**

Original error 2.88% converts to accuracy 100-2.88=97.12%. Survey prints 91.12%. Difference 97.12-91.12=6.00 points. Params (3.5M), GPU days (1.5), GPU count (4) and Cutout marker all match the original row, so the error is isolated to the converted accuracy figure.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 3 lists RENASNet with Cutout at 91.12% accuracy, 3.5 million parameters, 1.5 GPU days and 4 GPUs, making it the lowest accuracy in the whole CIFAR-10 table. In the original RENAS paper (CVPR 2019), the same row - RENASNet (6,32) with cutout, 4 GPUs, 1.5 days, 3.5M parameters - reports a 2.88 +/- 0.02% error rate, which is 97.12% accuracy. Every other field matches the original, isolating the accuracy as a transcription/conversion error of exactly 6.00 points. This is a single hybrid-method row and does not overturn the survey's main cost-versus-accuracy trends, hence the minor tier, but it badly distorts that row.
  - **Anchor (Table 3, RENASNet row, `table`, `parsed/paper.md`):**
    > | RENASNet+c/o\cite{reinf_evolv} | CVPR19 | 3.5 | 91.12 | 1.5 | 4 | EA+RL |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified against the original RENAS paper's Table 1: RENASNet (6,32) with cutout is listed with 4 GPUs, 1.5 days, 3.5M parameters, and 2.88 +/- 0.02% error, which converts to 97.12% accuracy. The survey row matches the original on parameters, GPU days, GPU count, and Cutout marker, but prints 91.12% accuracy, exactly 6.00 points lower. No definition, footnote, appendix, or caveat in the survey explains a different RENASNet variant or metric that would reconcile 91.12 with the cited row. This is an isolated transcription/conversion error in one row, consistent with the ticket's minor impact tier.
  - **Anchor (Table 3, RENASNet row, `table`, `parsed/paper.md`):**
    > | RENASNet+c/o\cite{reinf_evolv} | CVPR19 | 3.5 | 91.12 | 1.5 | 4 | EA+RL |

### [MEDIUM] GPU Days does not adjust for GPU type, so exact efficiency ratios in Table 3 mix algorithm and hardware progress (`tkt_2bf65ab119cf`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The survey defines GPU Days as number of GPUs multiplied by days spent searching, and says it uses this measure because GPU numbers and types vary across studies. Multiplying by the count does not adjust for type: Table 3 mixes K40, P100, 1080Ti, Titan, V100 and 2080Ti cards from different generations, and several rows give a GPU-days value but '-' instead of the card count/type. Comparing AmoebaNet-B's 3,150 K40-days with PC-DARTS's 0.1 1080Ti-days as a 31,500-fold gain therefore mixes search-algorithm progress with hardware progress. The survey's fairness caveat mentions training settings and Cutout, but not this hardware non-normalisation. The qualitative drop from thousands of GPU days to under one is too large to be explained by hardware alone, so this is minor rather than fatal, but exact ratios in Table 3 are not comparable as printed.

**Evidence Anchors:**
- **Location:** NAS Performance Comparison, GPU Days definition (`text`, file `parsed/paper.md`)
> As the number and types of GPUs used vary for different studies, we use GPU Days to approximate the efficiency
- **Location:** Table 3, AmoebaNet-B row (`table`, file `parsed/paper.md`)
> | AmoebaNet-B (N=6, F=128)+c/o \cite{amoebanet} | AAAI19 | 34.9 | 97.87 | 3,150 | 450 K40 |  |
- **Location:** Table 3, PC-DARTS row (`table`, file `parsed/paper.md`)
> | PC-DARTS+c/o \cite{xu2019pcdarts} | CVPR20 | 3.6 | 97.43 | 0.1 | 1 1080Ti |  |
- **Location:** Table 3, P-DARTS row (`table`, file `parsed/paper.md`)
> | P-DARTS+c/o\cite{pdarts} | ICCV19 | 3.4 | 97.50 | 0.3 | - |  |

**Math / Logic Trace:**

Definition GPU Days=N x D adjusts only for count N, not card type or speed. Hardcoded Table 3 rows contain 6 distinct card types (K40, P100, 1080Ti, Titan, V100, 2080Ti) in just 7 rows. Implied days D=GPUdays/N range from 7.0 (AmoebaNet-B) to 0.1 (PC-DARTS) across different hardware. Naive ratio 3150/0.1=31500 compares K40-days with 1080Ti-days with no type adjustment. Rows such as P-DARTS (0.3, '-') cannot even be hardware-identified from Table 3.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The survey defines GPU Days as number of GPUs multiplied by days spent searching, and says it uses this measure because GPU numbers and types vary across studies. Multiplying by the count does not adjust for type: Table 3 mixes K40, P100, 1080Ti, Titan, V100 and 2080Ti cards from different generations, and several rows give a GPU-days value but '-' instead of the card count/type. Comparing AmoebaNet-B's 3,150 K40-days with PC-DARTS's 0.1 1080Ti-days as a 31,500-fold gain therefore mixes search-algorithm progress with hardware progress. The survey's fairness caveat mentions training settings and Cutout, but not this hardware non-normalisation. The qualitative drop from thousands of GPU days to under one is too large to be explained by hardware alone, so this is minor rather than fatal, but exact ratios in Table 3 are not comparable as printed.
  - **Anchor (NAS Performance Comparison, GPU Days definition, `text`, `parsed/paper.md`):**
    > As the number and types of GPUs used vary for different studies, we use GPU Days to approximate the efficiency
  - **Anchor (Table 3, AmoebaNet-B row, `table`, `parsed/paper.md`):**
    > | AmoebaNet-B (N=6, F=128)+c/o \cite{amoebanet} | AAAI19 | 34.9 | 97.87 | 3,150 | 450 K40 |  |
  - **Anchor (Table 3, PC-DARTS row, `table`, `parsed/paper.md`):**
    > | PC-DARTS+c/o \cite{xu2019pcdarts} | CVPR20 | 3.6 | 97.43 | 0.1 | 1 1080Ti |  |
  - **Anchor (Table 3, P-DARTS row, `table`, `parsed/paper.md`):**
    > | P-DARTS+c/o\cite{pdarts} | ICCV19 | 3.4 | 97.50 | 0.3 | - |  |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Checked the full definition and fairness caveat. The survey introduces GPU Days after stating GPU numbers and types vary and says the comparison indices are considered 'to ensure a valid comparison', but its formula GPU Days = N x D adjusts only for GPU count, not card type or speed. Table 3 mixes K40, P100, 1080Ti, Titan, V100, Titan Xp and 2080Ti hardware, so a ratio such as AmoebaNet-B's 3,150 K40-days over PC-DARTS's 0.1 1080Ti-days (31,500x) mixes hardware generations with algorithm progress, and rows such as P-DARTS give GPU days with '-' for hardware. The survey's later caveat that settings such as hyperparameters and Cutout differ, making the comparison not quite fair, and its word 'approximate' acknowledge general imprecision but do not normalize GPU type or warn that exact GPU-day ratios are hardware-confounded. The qualitative thousands-to-sub-one-day drop remains, so the minor tier is appropriate.
  - **Anchor (NAS Performance Comparison, GPU Days definition, `text`, `parsed/paper.md`):**
    > As the number and types of GPUs used vary for different studies, we use GPU Days to approximate the efficiency
  - **Anchor (NAS Performance Comparison, GPU Days formula, `text`, `parsed/paper.md`):**
    > GPU Days=N \times D
  - **Anchor (Table 3, AmoebaNet-B row, `table`, `parsed/paper.md`):**
    > | AmoebaNet-B (N=6, F=128)+c/o \cite{amoebanet} | AAAI19 | 34.9 | 97.87 | 3,150 | 450 K40 |  |
  - **Anchor (Table 3, PC-DARTS row, `table`, `parsed/paper.md`):**
    > | PC-DARTS+c/o \cite{xu2019pcdarts} | CVPR20 | 3.6 | 97.43 | 0.1 | 1 1080Ti |  |
  - **Anchor (Table 3, P-DARTS row, `table`, `parsed/paper.md`):**
    > | P-DARTS+c/o\cite{pdarts} | ICCV19 | 3.4 | 97.50 | 0.3 | - |  |
  - **Anchor (NAS-Bench Dataset fairness caveat, `text`, `parsed/paper.md`):**
    > the results of different methods are obtained under different settings, such as training-related hyperparameters (e.g., batch size and training epochs) and data augmentation (e.g., Cutout \cite{cutout}).

### [LOW] Cell search-space formula inconsistent with described block choices (`tkt_4e9dfa13ed7b`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper correctly evaluates its own formulas for M=5, L=10 and B=3, but the cell formula does not count the choices the paper itself describes for a cell. Each block has two nodes, chooses an input and an operation for each node, and chooses addition or concatenation to combine them, with more candidate inputs available for later blocks. Counting those choices gives 5.184x10^15 cell combinations when normal and reduction cells are chosen independently, not the quoted 5.0625x10^16. The quoted cell space is therefore about 9.8 times too large, although it is still much smaller than the entire-structured space at these values, so the qualitative comparison survives.

**Evidence Anchors:**
- **Location:** Model Generation, Cell-based Search Space subsection, description of cell structure (`text`, file `parsed/paper.md`)
> Each cell contains $B$ blocks (here $B=2$), and each block has two nodes.
- **Location:** Model Generation, Cell-based Search Space subsection, description of cell structure (`text`, file `parsed/paper.md`)
> Each node in a block can be assigned different operations and receive different inputs.
- **Location:** Model Generation, Cell-based Search Space subsection, description of cell structure (`text`, file `parsed/paper.md`)
> The output of two nodes in the block can be combined through addition or concatenation operation.
- **Location:** Model Generation, Cell-based Search Space subsection, block representation (`text`, file `parsed/paper.md`)
> each block can be represented by a five-element tuple, $(I_1,I_2,O_1,O_2,C)$
- **Location:** Model Generation, Cell-based Search Space subsection, candidate inputs for a block (`text`, file `parsed/paper.md`)
> which contains the output of the previous two cells and the output set of all previous blocks
- **Location:** Model Generation, Cell-based Search Space subsection, complexity equation for cell-based search space (`text`, file `parsed/paper.md`)
> N_{cell}=(M^B\times (B+2)!)^4
- **Location:** Model Generation, Cell-based Search Space subsection, numerical comparison at M=5, L=10, B=3 (`text`, file `parsed/paper.md`)
> then $N_{entire}=3.44\times10^{20}$ is much larger than $N_{cell}=5.06\times10^{16}$

**Math / Logic Trace:**

Plug-in check: with M=5, L=10, B=3, the paper formulas give N_entire = 5^10 * 2^45 = 343597383680000000000 (3.44x10^20) and N_cell = (5^3 * 5!)^4 = 50625000000000000 (5.06x10^16), so evaluating the stated formulas is arithmetically correct. Derivation check: the paper describes B blocks per cell and two nodes per block, with each block choosing inputs I1 and I2, operations O1 and O2, and a combine choice C (addition or concatenation). For blocks k=1,2,3 the candidate inputs are the 2 previous-cell outputs plus k-1 earlier blocks, i.e. 2, 3 and 4 choices for each input. Counting those choices gives per cell product_k (k+1)^2 * 5^2 * 2 = 200*450*800 = 72000000, and two independently chosen cell types give 72000000^2 = 5184000000000000 (5.184x10^15). The paper formula instead uses only B operation factors in its base rather than 2B node operations, includes no combine-choice factor, and replaces the growing input choices with a factorial term; it overstates the recount from the paper's own block description by a factor 9.765625. The entire-structured space remains far larger (ratio about 66280 to the recount, versus about 6787 to the quoted cell number), so the direction of the comparison at these values is unchanged.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper correctly evaluates its own formulas for M=5, L=10 and B=3, but the cell formula does not count the choices the paper itself describes for a cell. Each block has two nodes, chooses an input and an operation for each node, and chooses addition or concatenation to combine them, with more candidate inputs available for later blocks. Counting those choices gives 5.184x10^15 cell combinations when normal and reduction cells are chosen independently, not the quoted 5.0625x10^16. The quoted cell space is therefore about 9.8 times too large, although it is still much smaller than the entire-structured space at these values, so the qualitative comparison survives.
  - **Anchor (Model Generation, Cell-based Search Space subsection, description of cell structure, `text`, `parsed/paper.md`):**
    > Each cell contains $B$ blocks (here $B=2$), and each block has two nodes.
  - **Anchor (Model Generation, Cell-based Search Space subsection, description of cell structure, `text`, `parsed/paper.md`):**
    > Each node in a block can be assigned different operations and receive different inputs.
  - **Anchor (Model Generation, Cell-based Search Space subsection, description of cell structure, `text`, `parsed/paper.md`):**
    > The output of two nodes in the block can be combined through addition or concatenation operation.
  - **Anchor (Model Generation, Cell-based Search Space subsection, block representation, `text`, `parsed/paper.md`):**
    > each block can be represented by a five-element tuple, $(I_1,I_2,O_1,O_2,C)$
  - **Anchor (Model Generation, Cell-based Search Space subsection, candidate inputs for a block, `text`, `parsed/paper.md`):**
    > which contains the output of the previous two cells and the output set of all previous blocks
  - **Anchor (Model Generation, Cell-based Search Space subsection, complexity equation for cell-based search space, `text`, `parsed/paper.md`):**
    > N_{cell}=(M^B\times (B+2)!)^4
  - **Anchor (Model Generation, Cell-based Search Space subsection, numerical comparison at M=5, L=10, B=3, `text`, `parsed/paper.md`):**
    > then $N_{entire}=3.44\times10^{20}$ is much larger than $N_{cell}=5.06\times10^{16}$
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed after a full-context check of the Model Generation text, Discussion, Conclusions, footnotes, tables and the (empty) replication set; no passage defends or redefines the cell formula. The paper arithmetic for its own formulas is correct: at M=5, L=10, B=3, 5^10 * 2^45 = 3.436e20 and (5^3 * 5!)^4 = 5.0625e16. The derivation, however, does not count the five-element block tuple the paper itself describes. Block k has k+1 candidate inputs (2 previous-cell outputs plus k-1 previous blocks), an independent input and operation for each of its two nodes, and 2 ways to combine the node outputs. That gives per cell (2^2*5^2*2) * (3^2*5^2*2) * (4^2*5^2*2) = 72,000,000, and 72,000,000^2 = 5.184e15 for independently chosen normal and reduction cells, which is 9.765625 times smaller than the quoted 5.0625e16. Both counts share the same total operation factor 5^12; the mismatch is in the input/combine factor (paper 120^4 versus recount 4608^2). A stricter distinct-inputs reading would make the recount smaller still, so the mismatch is robust to that ambiguity. The entire-structured space remains far larger at these values (ratio 66280 to the recount versus 6787 to the quoted number), so the qualitative comparison survives and the minor impact tier is appropriate.
  - **Anchor (Model Generation, Cell-based Search Space subsection, description of cell structure, `text`, `parsed/paper.md`):**
    > Each cell contains $B$ blocks (here $B=2$), and each block has two nodes.
  - **Anchor (Model Generation, Cell-based Search Space subsection, description of cell structure, `text`, `parsed/paper.md`):**
    > Each node in a block can be assigned different operations and receive different inputs.
  - **Anchor (Model Generation, Cell-based Search Space subsection, description of cell structure, `text`, `parsed/paper.md`):**
    > The output of two nodes in the block can be combined through addition or concatenation operation.
  - **Anchor (Model Generation, Cell-based Search Space subsection, block representation, `text`, `parsed/paper.md`):**
    > each block can be represented by a five-element tuple, $(I_1,I_2,O_1,O_2,C)$
  - **Anchor (Model Generation, Cell-based Search Space subsection, candidate inputs for a block, `text`, `parsed/paper.md`):**
    > which contains the output of the previous two cells and the output set of all previous blocks
  - **Anchor (Model Generation, Cell-based Search Space subsection, complexity paragraph before the cell formula, `text`, `parsed/paper.md`):**
    > The number of possible cells is $(M^B\times (B+2)!)^2$.
  - **Anchor (Model Generation, Cell-based Search Space subsection, complexity paragraph before the cell formula, `text`, `parsed/paper.md`):**
    > However, as there are two types of cells (i.e., normal and reduction cells), the final size of the cell-based search space is calculated as
  - **Anchor (Model Generation, Cell-based Search Space subsection, complexity equation for cell-based search space, `text`, `parsed/paper.md`):**
    > N_{cell}=(M^B\times (B+2)!)^4
  - **Anchor (Model Generation, Cell-based Search Space subsection, numerical comparison at M=5, L=10, B=3, `text`, `parsed/paper.md`):**
    > then $N_{entire}=3.44\times10^{20}$ is much larger than $N_{cell}=5.06\times10^{16}$


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (4)

### [HIGH] Four Table 4 accuracies are exactly 10 points too low; DenseNet-201 size is nearly four times too large (`tkt_e9c26059591d`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 4 understates ResNet-152 top-1 accuracy (70.62% instead of 80.62%), PyramidNet top-1 (70.8% instead of 80.8%), SENet-154 top-1 (71.32% instead of 81.32%), and DARTS top-5 (81.3% instead of 91.3%) by exactly 10.00 points each time, while the matching companion accuracy in each row is correct. The same row set also lists DenseNet-201 as 76.35 million parameters, although the original DenseNet paper states DenseNet-201 has 20 million parameters. These are not rounding differences: each correct value is simply 100 minus the error rate reported in the original paper, and in three rows the survey's own top-5 figure confirms which original protocol was used. Readers comparing manually designed baselines with searched models, or DARTS with neighbouring methods, are misled by 10-point gaps that do not exist.

**Evidence Anchors:**
- **Location:** Table 4 (ImageNet performance comparison), ResNet-152 row (`table`)
> | ResNet-152 \cite{resnet} | CVPR16 | 230 | 70.62/95.51 | - | - |  |
- **Location:** Table 4 (ImageNet performance comparison), PyramidNet row (`table`)
> | PyramidNet \cite{pyramidnet} | CVPR17 | 116.4 | 70.8/95.3 | - | - |  |
- **Location:** Table 4 (ImageNet performance comparison), SENet-154 row (`table`)
> | SENet-154 \cite{senet} | CVPR17 | - | 71.32/95.53 | - | - |  |
- **Location:** Table 4 (ImageNet performance comparison), DenseNet-201 row (`table`)
> | DenseNet-201 \cite{densenet} | CVPR17 | 76.35 | 78.54/94.46 | - | - |  |
- **Location:** Table 4 (ImageNet performance comparison), DARTS row (`table`)
> | DARTS (searched on CIFAR-10)\cite{darts_liu18} | ICLR19 | 4.7 | 73.3/81.3 | 4 | - |  |

**Math / Logic Trace:**

Convert each original paper's single-model/single-crop error rates to accuracies (accuracy = 100 - error). ResNet-152: errors 19.38/4.49 give 80.62/95.51; the survey prints 70.62/95.51, i.e. top-1 is exactly 10.00 low and top-5 is exact. PyramidNet-200 with 116.4M parameters (the variant matching the survey's parameter count) at the 320x320 crop: errors 19.2/4.7 give 80.8/95.3; the survey prints 70.8/95.3, again top-1 exactly 10.00 low. SENet-154: errors 18.68/4.47 give 81.32/95.53; the survey prints 71.32/95.53, top-1 exactly 10.00 low. DARTS transferred to ImageNet: errors 26.7/8.7 give 73.3/91.3; the survey prints 73.3/81.3, top-5 exactly 10.00 low. The exact -10.00 pattern with the companion figure correct in every row rules out a different evaluation protocol. Separately, 76.35/20 = 3.82, so the DenseNet-201 parameter count is overstated by a factor of about 3.8. Internal corroboration: within Table 4 the top-5 minus top-1 gaps for these rows are 24.89, 24.50, 24.21 and 8.00 points, versus a median gap of about 17.1 points across all rows reporting both figures.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 4 understates ResNet-152 top-1 accuracy (70.62% instead of 80.62%), PyramidNet top-1 (70.8% instead of 80.8%), SENet-154 top-1 (71.32% instead of 81.32%), and DARTS top-5 (81.3% instead of 91.3%) by exactly 10.00 points each time, while the matching companion accuracy in each row is correct. The same row set also lists DenseNet-201 as 76.35 million parameters, although the original DenseNet paper states DenseNet-201 has 20 million parameters. These are not rounding differences: each correct value is simply 100 minus the error rate reported in the original paper, and in three rows the survey's own top-5 figure confirms which original protocol was used. Readers comparing manually designed baselines with searched models, or DARTS with neighbouring methods, are misled by 10-point gaps that do not exist.
  - **Anchor (Table 4 (ImageNet performance comparison), ResNet-152 row, `table`):**
    > | ResNet-152 \cite{resnet} | CVPR16 | 230 | 70.62/95.51 | - | - |  |
  - **Anchor (Table 4 (ImageNet performance comparison), PyramidNet row, `table`):**
    > | PyramidNet \cite{pyramidnet} | CVPR17 | 116.4 | 70.8/95.3 | - | - |  |
  - **Anchor (Table 4 (ImageNet performance comparison), SENet-154 row, `table`):**
    > | SENet-154 \cite{senet} | CVPR17 | - | 71.32/95.53 | - | - |  |
  - **Anchor (Table 4 (ImageNet performance comparison), DenseNet-201 row, `table`):**
    > | DenseNet-201 \cite{densenet} | CVPR17 | 76.35 | 78.54/94.46 | - | - |  |
  - **Anchor (Table 4 (ImageNet performance comparison), DARTS row, `table`):**
    > | DARTS (searched on CIFAR-10)\cite{darts_liu18} | ICLR19 | 4.7 | 73.3/81.3 | 4 | - |  |

### [HIGH] GPU Days treats days on very different graphics cards as equal, and most Table 4 rows do not even report the hardware (`tkt_0456f2ac2988`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** To compare efficiency across studies, the survey defines GPU Days as the number of graphics cards multiplied by the number of days, while acknowledging that card types vary. That arithmetic cannot normalise performance: one day on a 450-card K40 cluster entry, a P100, a 1080Ti, a Titan X or a V100 are counted as equivalent, even though these cards differ greatly in speed. Worse, 33 of the 46 Table 4 rows (72%) do not report the number of cards at all, and 12 rows omit GPU Days and 12 omit parameter counts, so for most rows a reader cannot even begin a like-for-like efficiency comparison. The survey's later fairness caveat mentions training hyperparameters and data augmentation, but not this hardware problem, yet the text still draws efficiency conclusions from the raw GPU Days ordering.

**Evidence Anchors:**
- **Location:** NAS Performance Comparison section, definition of the efficiency index (`text`)
> As the number and types of GPUs used vary for different studies, we use GPU Days to approximate the efficiency
- **Location:** NAS Performance Comparison section, GPU Days equation (`text`)
> GPU Days=N \times D
- **Location:** NAS Performance Comparison section, GPU Days equation (`text`)
> where $N$ represents the number of GPUs
- **Location:** Table 4 caption (ImageNet performance comparison) (`table`)
> The dash (-) indicates that the corresponding information is not provided in the original paper.
- **Location:** NAS-Bench Dataset subsection, fairness caveat (`text`)
> the results of different methods are obtained under different settings, such as training-related hyperparameters (e.g., batch size and training epochs) and data augmentation (e.g., Cutout \cite{cutout})
- **Location:** Table 4 (ImageNet performance comparison), AmoebaNet-C large row (`table`)
> | AmoebaNet-C(N=6,F=228)\cite{amoebanet} | AAAI19 | 155.3 | 83.1/96.3 | 3,150 | 450 K40 |  |
- **Location:** Table 4 (ImageNet performance comparison), PC-DARTS row (`table`)
> | PC-DARTS \cite{xu2019pcdarts} | CVPR20 | 5.3 | 75.8/92.7 | 3.8 | 8 V100 |  |

**Math / Logic Trace:**

GPU Days = N x D contains no hardware-capability term, so the metric implicitly assumes one K40-day, one P100-day, one 1080Ti-day, one Titan X-day and one V100-day deliver equal computation; Table 4 itself lists all five named types (plus many unspecified entries). Counting the printed Table 4 entries: 33 of 46 rows show a dash for the number of graphics cards (71.7%), 12 show a dash for GPU Days, and 12 show a dash for parameter count. Hence even the inputs needed to detect the hardware problem are absent for most rows, and orderings such as SGAS 0.25 GPU Days on one 1080Ti versus PC-DARTS 3.8 GPU Days on eight V100 cards versus GDAS 0.17 GPU Days on one unspecified card are not like-for-like efficiency comparisons. The fairness caveat in the NAS-Bench subsection covers hyperparameters and augmentation only, so it does not cure this defect in the efficiency conclusion drawn earlier in the same section.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** To compare efficiency across studies, the survey defines GPU Days as the number of graphics cards multiplied by the number of days, while acknowledging that card types vary. That arithmetic cannot normalise performance: one day on a 450-card K40 cluster entry, a P100, a 1080Ti, a Titan X or a V100 are counted as equivalent, even though these cards differ greatly in speed. Worse, 33 of the 46 Table 4 rows (72%) do not report the number of cards at all, and 12 rows omit GPU Days and 12 omit parameter counts, so for most rows a reader cannot even begin a like-for-like efficiency comparison. The survey's later fairness caveat mentions training hyperparameters and data augmentation, but not this hardware problem, yet the text still draws efficiency conclusions from the raw GPU Days ordering.
  - **Anchor (NAS Performance Comparison section, definition of the efficiency index, `text`):**
    > As the number and types of GPUs used vary for different studies, we use GPU Days to approximate the efficiency
  - **Anchor (NAS Performance Comparison section, GPU Days equation, `text`):**
    > GPU Days=N \times D
  - **Anchor (NAS Performance Comparison section, GPU Days equation, `text`):**
    > where $N$ represents the number of GPUs
  - **Anchor (Table 4 caption (ImageNet performance comparison), `table`):**
    > The dash (-) indicates that the corresponding information is not provided in the original paper.
  - **Anchor (NAS-Bench Dataset subsection, fairness caveat, `text`):**
    > the results of different methods are obtained under different settings, such as training-related hyperparameters (e.g., batch size and training epochs) and data augmentation (e.g., Cutout \cite{cutout})
  - **Anchor (Table 4 (ImageNet performance comparison), AmoebaNet-C large row, `table`):**
    > | AmoebaNet-C(N=6,F=228)\cite{amoebanet} | AAAI19 | 155.3 | 83.1/96.3 | 3,150 | 450 K40 |  |
  - **Anchor (Table 4 (ImageNet performance comparison), PC-DARTS row, `table`):**
    > | PC-DARTS \cite{xu2019pcdarts} | CVPR20 | 5.3 | 75.8/92.7 | 3.8 | 8 V100 |  |

### [MEDIUM] Same-method GPU Days disagree by 24x and 38x between Tables 3 and 4, contradicting the stated reason for sharing them (`tkt_eb0e5d64bb03`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The text justifies using one search cost for both datasets by stating that most methods search on CIFAR-10 and transfer the architecture to ImageNet, so the search time for both datasets is the same. Yet Path-level EAS is listed at 200 GPU Days in the CIFAR-10 table and 8.3 GPU Days in the ImageNet table, and PC-DARTS at 0.1 GPU Days on one 1080Ti in one table versus 3.8 GPU Days on eight V100 cards in the other. At least one entry in each pair must be wrong (for Path-level EAS the factor is 24.1, essentially the hours-per-day conversion, suggesting an hours-versus-days unit mix-up). Because Table 4's efficiency ranking is built from these numbers, readers cannot tell which costs are trustworthy.

**Evidence Anchors:**
- **Location:** NAS Performance Comparison section, paragraph introducing Tables 3 and 4 (`text`)
> as most NAS methods first search for the neural architecture based on a small dataset (CIFAR-10), and then transfer the architecture to a larger dataset (ImageNet), the search time for both datasets is the same.
- **Location:** Table 3 (CIFAR-10 performance comparison), Path-level EAS row (`table`)
> | Path-level EAS \cite{path_level_nm} | ICML18 | 5.7 | 97.01 | 200 | - |  |
- **Location:** Table 4 (ImageNet performance comparison), Path-level EAS row (`table`)
> | Path-level EAS\cite{path_level_nm} | ICML18 | - | 74.6/91.9 | 8.3 | - |  |
- **Location:** Table 3 (CIFAR-10 performance comparison), PC-DARTS row (`table`)
> | PC-DARTS+c/o \cite{xu2019pcdarts} | CVPR20 | 3.6 | 97.43 | 0.1 | 1 1080Ti |  |
- **Location:** Table 4 (ImageNet performance comparison), PC-DARTS row (`table`)
> | PC-DARTS \cite{xu2019pcdarts} | CVPR20 | 5.3 | 75.8/92.7 | 3.8 | 8 V100 |  |

**Math / Logic Trace:**

Path-level EAS: 200 / 8.3 = 24.10, and 8.3 x 24 = 199.2, i.e. the two entries differ by almost exactly the hours-in-a-day factor, consistent with 200 GPU-hours having been entered as GPU Days in one table. PC-DARTS: 3.8 / 0.1 = 38.0, with different hardware (1 x 1080Ti versus 8 x V100) and no explanation. Both pairs contradict the survey's own premise that the search time is the same for the CIFAR-10 and ImageNet tables, so under the survey's definitions at least one value in each pair is incorrect. Most other shared methods (for example DARTS, GDAS, P-DARTS, AmoebaNet) do carry identical GPU Days across the two tables, which confirms that sharing was the intended convention and these two are anomalies.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The text justifies using one search cost for both datasets by stating that most methods search on CIFAR-10 and transfer the architecture to ImageNet, so the search time for both datasets is the same. Yet Path-level EAS is listed at 200 GPU Days in the CIFAR-10 table and 8.3 GPU Days in the ImageNet table, and PC-DARTS at 0.1 GPU Days on one 1080Ti in one table versus 3.8 GPU Days on eight V100 cards in the other. At least one entry in each pair must be wrong (for Path-level EAS the factor is 24.1, essentially the hours-per-day conversion, suggesting an hours-versus-days unit mix-up). Because Table 4's efficiency ranking is built from these numbers, readers cannot tell which costs are trustworthy.
  - **Anchor (NAS Performance Comparison section, paragraph introducing Tables 3 and 4, `text`):**
    > as most NAS methods first search for the neural architecture based on a small dataset (CIFAR-10), and then transfer the architecture to a larger dataset (ImageNet), the search time for both datasets is the same.
  - **Anchor (Table 3 (CIFAR-10 performance comparison), Path-level EAS row, `table`):**
    > | Path-level EAS \cite{path_level_nm} | ICML18 | 5.7 | 97.01 | 200 | - |  |
  - **Anchor (Table 4 (ImageNet performance comparison), Path-level EAS row, `table`):**
    > | Path-level EAS\cite{path_level_nm} | ICML18 | - | 74.6/91.9 | 8.3 | - |  |
  - **Anchor (Table 3 (CIFAR-10 performance comparison), PC-DARTS row, `table`):**
    > | PC-DARTS+c/o \cite{xu2019pcdarts} | CVPR20 | 3.6 | 97.43 | 0.1 | 1 1080Ti |  |
  - **Anchor (Table 4 (ImageNet performance comparison), PC-DARTS row, `table`):**
    > | PC-DARTS \cite{xu2019pcdarts} | CVPR20 | 5.3 | 75.8/92.7 | 3.8 | 8 V100 |  |

### [MEDIUM] Table 4's largest accuracy gains come from scaling the final model 17-24x at identical search cost, which the text never separates from the search method (`tkt_535e46dda538`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Three studies appear in Table 4 as a small and a large variant of the same searched cell. In each case both variants carry exactly the same GPU Days, yet the large variant has 17 to 24 times as many parameters and scores 7.4 to 8.7 points higher top-1 accuracy (NASNet-A, PNAS-5 and AmoebaNet-C). This shows that GPU Days in the table is the cost of searching for a reusable cell, not the cost of producing the final model, and that the accuracy differences between rows are dominated by how large the final model was scaled up. The text's conclusion that newer gradient-based methods achieve state-of-the-art results at a fraction of the cost is drawn without conditioning on final model size, so part of what looks like a methods ranking is really a model-size ranking.

**Evidence Anchors:**
- **Location:** Table 4 (ImageNet performance comparison), NASNet-A small row (`table`)
> | NASNet-A(4@1056) | ICLR17 | 5.3 | 74.0/91.6 | 2,000 | 500 P100 |  |
- **Location:** Table 4 (ImageNet performance comparison), NASNet-A large row (`table`)
> | NASNet-A(6@4032) | ICLR17 | 88.9 | 82.7/96.2 | 2,000 | 500 P100 |  |
- **Location:** Table 4 (ImageNet performance comparison), PNAS-5 small row (`table`)
> | PNAS-5(N=3,F=54)\cite{pnas_liu18} | ECCV18 | 5.1 | 74.2/91.9 | 225 | - |  |
- **Location:** Table 4 (ImageNet performance comparison), PNAS-5 large row (`table`)
> | PNAS-5(N=4,F=216)\cite{pnas_liu18} | ECCV18 | 86.1 | 82.9/96.2 | 225 | - |  |
- **Location:** Table 4 (ImageNet performance comparison), AmoebaNet-C small row (`table`)
> | AmoebaNet-C(N=4,F=50)\cite{amoebanet} | AAAI19 | 6.4 | 75.7/92.4 | 3,150 | 450 K40 |  |
- **Location:** Table 4 (ImageNet performance comparison), AmoebaNet-C large row (`table`)
> | AmoebaNet-C(N=6,F=228)\cite{amoebanet} | AAAI19 | 155.3 | 83.1/96.3 | 3,150 | 450 K40 |  |
- **Location:** NAS Performance Comparison section, paragraph introducing Tables 3 and 4 (`text`)
> We also observe that gradient descent-based architecture optimization methods can substantially reduce the computational resource consumption for searching, and achieve SOTA results.

**Math / Logic Trace:**

Within-study scaled pairs from Table 4: NASNet-A grows from 5.3M to 88.9M parameters (x16.77) and 74.0% to 82.7% top-1 (+8.7 points) at the same listed 2,000 GPU Days; PNAS-5 grows 5.1M to 86.1M (x16.88), 74.2% to 82.9% (+8.7 points) at the same 225 GPU Days; AmoebaNet-C grows 6.4M to 155.3M (x24.27), 75.7% to 83.1% (+7.4 points) at the same 3,150 GPU Days. Identical search cost with 17-24x size and 7-9 points of accuracy proves that (a) GPU Days measures the shared cell search, not production of the final scaled model, and (b) final-model scale alone moves accuracy by more than the entire spread among the small (~5M parameter) methods in the table, whose top-1 values cluster roughly between 72% and 78%. Any accuracy-versus-cost reading that does not condition on parameter count therefore confounds search-algorithm quality with final model size.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Three studies appear in Table 4 as a small and a large variant of the same searched cell. In each case both variants carry exactly the same GPU Days, yet the large variant has 17 to 24 times as many parameters and scores 7.4 to 8.7 points higher top-1 accuracy (NASNet-A, PNAS-5 and AmoebaNet-C). This shows that GPU Days in the table is the cost of searching for a reusable cell, not the cost of producing the final model, and that the accuracy differences between rows are dominated by how large the final model was scaled up. The text's conclusion that newer gradient-based methods achieve state-of-the-art results at a fraction of the cost is drawn without conditioning on final model size, so part of what looks like a methods ranking is really a model-size ranking.
  - **Anchor (Table 4 (ImageNet performance comparison), NASNet-A small row, `table`):**
    > | NASNet-A(4@1056) | ICLR17 | 5.3 | 74.0/91.6 | 2,000 | 500 P100 |  |
  - **Anchor (Table 4 (ImageNet performance comparison), NASNet-A large row, `table`):**
    > | NASNet-A(6@4032) | ICLR17 | 88.9 | 82.7/96.2 | 2,000 | 500 P100 |  |
  - **Anchor (Table 4 (ImageNet performance comparison), PNAS-5 small row, `table`):**
    > | PNAS-5(N=3,F=54)\cite{pnas_liu18} | ECCV18 | 5.1 | 74.2/91.9 | 225 | - |  |
  - **Anchor (Table 4 (ImageNet performance comparison), PNAS-5 large row, `table`):**
    > | PNAS-5(N=4,F=216)\cite{pnas_liu18} | ECCV18 | 86.1 | 82.9/96.2 | 225 | - |  |
  - **Anchor (Table 4 (ImageNet performance comparison), AmoebaNet-C small row, `table`):**
    > | AmoebaNet-C(N=4,F=50)\cite{amoebanet} | AAAI19 | 6.4 | 75.7/92.4 | 3,150 | 450 K40 |  |
  - **Anchor (Table 4 (ImageNet performance comparison), AmoebaNet-C large row, `table`):**
    > | AmoebaNet-C(N=6,F=228)\cite{amoebanet} | AAAI19 | 155.3 | 83.1/96.3 | 3,150 | 450 K40 |  |
  - **Anchor (NAS Performance Comparison section, paragraph introducing Tables 3 and 4, `text`):**
    > We also observe that gradient descent-based architecture optimization methods can substantially reduce the computational resource consumption for searching, and achieve SOTA results.


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
