# Audit Report: SRDiff: Single Image Super-Resolution with Diffusion Probabilistic Models

## Executive Summary

- **Paper ID:** `arxiv_2104_14951_1215a45120`
- **Status:** `in_review`
- **Authors:** Haoying Li, Yifan Yang, Meng Chang, Huajun Feng, Zhihai Xu, Qi Li, Yueting Chen
- **Year:** 2021
- **Venue:** Neurocomputing
- **Discipline:** Physical Sciences
- **DOI:** `10.1016/j.neucom.2022.01.029`
- **arXiv ID:** `2104.14951`
- **Paper Type:** `methodological`
- **Identification Strategy:** No causal identification strategy; controlled machine-learning benchmark evaluation. SRDiff and baseline super-resolution methods are trained and evaluated on CelebA face SR (8x) and DIV2K general SR (4x), compared on PSNR, SSIM, LPIPS, LR-PSNR and pixel standard deviation sigma, plus an ablation over diffusion steps, channel width and residual prediction.
- **Generated At:** 2026-12-18 02:38:15 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 5 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 2 |
| Total Tickets | 7 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Experiments > Performance > Face SR; Table 1 (table_1)] (Tables: table_1): SRDiff outperforms previous methods on most metrics for 8x face super-resolution on CelebA and generates high-quality, diverse SR images with strong LR-consistency.
  > which reveals that SRDiff outperforms previous works in term of most of the evaluation metrics, and can generate high-quality and diverse SR images with strong LR-consistency.
- **`C2`** [Abstract; Experiments > Performance > General SR; Table 2 (table_2)] (Tables: table_2): SRDiff achieves better quantitative results than previous methods on most DIV2K 4x general SR metrics (PSNR, SSIM and LR-PSNR), with comparable LPIPS.
  > SRDiff achieves better quantitative results than the previous methods for most evaluation metrics (PSNR, SSIM and LR-PSNR) and comparable LPIPS, which reveals the effectiveness and great potential of our method.
- **`C3`** [Introduction; Experiments > Performance > Face SR; Experimental Settings (Training and Evaluation)] (Tables: table_1): SRDiff has only about one quarter the parameters of SRFlow and trains faster and stably: 12M vs 40M parameters and about 30 hours to converge vs 5 days for SRFlow.
  > SRDiff only has 1/4 parameters and is stable and fast to train (about 30 hours on 1 GPU until convergence) compared with SRFlow
- **`C4`** [Experiments > Ablation Study; Table 3 (table_3)] (Tables: table_3): Increasing diffusion steps T and channel size c improves SRDiff quality, and residual prediction greatly enhances image quality and speeds training; the default T=100, c=64 is chosen after trading off slower inference from larger settings.
  > Row 1 and 7 indicate that the residual prediction not only greatly enhances the image quality but also speeds up the training, which demonstrates the effectiveness of residual prediction.
- **`C5`** [Abstract; Introduction; Experiments > Extensions (Content Fusion and Latent Space Interpolation); Conclusion]: SRDiff can perform flexible image manipulation including latent space interpolation and content fusion.
  > SRDiff allows for flexible image manipulation including latent space interpolation and content fusion.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 5)

### [HIGH] Residual-prediction ablation confounds residual prediction with training length and learning-rate schedule (`tkt_2a5830796bfe`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The residual-prediction comparison in Table 3 changes two things at once: the default row uses residual prediction with 300k training steps, while the no-residual row uses 600k steps. Because the learning rate is halved every 100k steps, the two runs also follow different schedules over twice as many 100k intervals. The paper defines no convergence criterion and reports no training time for these rows, so the step counts alone cannot isolate an effect of residual prediction on training speed, nor the size of its effect on quality at equal training budget. The no-residual row is still worse despite double the steps, so this ticket does not dispute the direction of the quality gap; it disputes attributing both faster training and the measured quality advantage to residual prediction alone from this comparison.

**Evidence Anchors:**
- **Location:** Experiments, Ablation Study (`text`)
> To probe the influences of the total diffusion step $T$, noise predictor channel size $c$ and the effectiveness of residual prediction, we conduct some ablation studies as illustrated in Table \ref{tab:abalation_results}. From row 1, 2, 3 and 4, we can see that the image quality is enhanced as total diffusion steps increases. From row 1, 5 and 6, we can see that larger model width results in better performance. However, larger total diffusion steps and model width both lead to slower inference, and therefore, we choose $T=100$ and $c=64$ as the default setting after trading off. Row 1 and 7 indicate that the residual prediction not only greatly enhances the image quality but also speeds up the training, which demonstrates the effectiveness of residual prediction.
- **Location:** Table 3, T=100, c=64, residual on (`table`)
> | 100 | 64 | $\surd$ | 25.38 | 0.74 | 0.106 | 52.34 | 300k |
- **Location:** Table 3, T=100, c=64, residual off (`table`)
> | 100 | 64 | $\times$ | 24.88 | 0.70 | 0.111 | 51.90 | 600k |
- **Location:** Experiments, Experimental Settings, Training and Evaluation (`text`)
> with batch size $16$ and learning rate $2 \times 10^{-4}$, which is halved every $100$k steps.

**Math / Logic Trace:**

Row 1 (residual on) versus row 7 (residual off) at the same T=100 and c=64: PSNR 25.38 vs 24.88 (+0.50 dB on), SSIM 0.74 vs 0.70, LPIPS 0.106 vs 0.111, LR-PSNR 52.34 vs 51.90, but Steps 300k vs 600k. The step ratio is 2.0x. With the stated schedule (initial learning rate 2e-4, halved every 100k steps), the 300k run spans 2 halvings during training (learning rate down to 5.000e-05) while the 600k run spans 5 halvings (down to 6.250e-06), as printed by the verification script. Hence residual status, total optimisation steps and the learning-rate trajectory all differ simultaneously. Neither the Table 3 caption nor the ablation text defines Steps as the steps needed to reach a stated convergence threshold, and no wall-clock time or time-to-quality curve is reported for either row. The sentence crediting residual prediction with both greatly enhancing quality and speeding up training is therefore not identified by this two-row comparison; equal-budget runs plus a defined convergence criterion or time-to-threshold measurement would be needed.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The residual-prediction comparison in Table 3 changes two things at once: the default row uses residual prediction with 300k training steps, while the no-residual row uses 600k steps. Because the learning rate is halved every 100k steps, the two runs also follow different schedules over twice as many 100k intervals. The paper defines no convergence criterion and reports no training time for these rows, so the step counts alone cannot isolate an effect of residual prediction on training speed, nor the size of its effect on quality at equal training budget. The no-residual row is still worse despite double the steps, so this ticket does not dispute the direction of the quality gap; it disputes attributing both faster training and the measured quality advantage to residual prediction alone from this comparison.
  - **Anchor (Experiments, Ablation Study, `text`):**
    > To probe the influences of the total diffusion step $T$, noise predictor channel size $c$ and the effectiveness of residual prediction, we conduct some ablation studies as illustrated in Table \ref{tab:abalation_results}. From row 1, 2, 3 and 4, we can see that the image quality is enhanced as total diffusion steps increases. From row 1, 5 and 6, we can see that larger model width results in better performance. However, larger total diffusion steps and model width both lead to slower inference, and therefore, we choose $T=100$ and $c=64$ as the default setting after trading off. Row 1 and 7 indicate that the residual prediction not only greatly enhances the image quality but also speeds up the training, which demonstrates the effectiveness of residual prediction.
  - **Anchor (Table 3, T=100, c=64, residual on, `table`):**
    > | 100 | 64 | $\surd$ | 25.38 | 0.74 | 0.106 | 52.34 | 300k |
  - **Anchor (Table 3, T=100, c=64, residual off, `table`):**
    > | 100 | 64 | $\times$ | 24.88 | 0.70 | 0.111 | 51.90 | 600k |
  - **Anchor (Experiments, Experimental Settings, Training and Evaluation, `text`):**
    > with batch size $16$ and learning rate $2 \times 10^{-4}$, which is halved every $100$k steps.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified: Table 3 row 1 (T=100,c=64,residual on) reports 300k steps while row 7 (same T,c,residual off) reports 600k steps, a 2.0x difference, and the stated schedule (learning rate 2e-4 halved every 100k steps) therefore gives different LR trajectories (standalone check: 2 halvings/5.000e-05 vs 5 halvings/6.250e-06). Full-text, footnote, caption and settings check found no defined convergence criterion for the Steps column, no wall-clock or time-to-quality/time-to-threshold measurement for these rows, and no equal-budget run; the generic training UNTIL-converged line and the fixed 300k/400k budgets elsewhere do not operationalize a threshold for row 7, and no replication files exist. The defense that the off-row still loses despite double training supports the direction of the quality gap (which the ticket explicitly does not dispute: PSNR +0.50, SSIM +0.04, LPIPS -0.005, LR-PSNR +0.44 for residual-on) but does not isolate residual prediction's effect on training speed or its effect size at equal budget/schedule from different-quality endpoints. The identification flaw as scoped is therefore confirmed.
  - **Anchor (Experiments, Ablation Study, `text`):**
    > To probe the influences of the total diffusion step $T$, noise predictor channel size $c$ and the effectiveness of residual prediction, we conduct some ablation studies as illustrated in Table \ref{tab:abalation_results}. From row 1, 2, 3 and 4, we can see that the image quality is enhanced as total diffusion steps increases. From row 1, 5 and 6, we can see that larger model width results in better performance. However, larger total diffusion steps and model width both lead to slower inference, and therefore, we choose $T=100$ and $c=64$ as the default setting after trading off. Row 1 and 7 indicate that the residual prediction not only greatly enhances the image quality but also speeds up the training, which demonstrates the effectiveness of residual prediction.
  - **Anchor (Table 3, T=100, c=64, residual on, `table`):**
    > | 100 | 64 | $\surd$ | 25.38 | 0.74 | 0.106 | 52.34 | 300k |
  - **Anchor (Table 3, T=100, c=64, residual off, `table`):**
    > | 100 | 64 | $\times$ | 24.88 | 0.70 | 0.111 | 51.90 | 600k |
  - **Anchor (Experiments, Experimental Settings, Training and Evaluation, `text`):**
    > with batch size $16$ and learning rate $2 \times 10^{-4}$, which is halved every $100$k steps.

### [MEDIUM] Ablation trends for diffusion steps and width are overstated and non-monotonic on reported metrics (`tkt_15946cc0309d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Table 3 for CelebA face super-resolution, raising the total diffusion steps from 100 to 200 lowers LR-PSNR from 52.34 to 52.31 while SSIM and LPIPS stay unchanged, and widening the model from channel size 64 to 128 leaves SSIM and LPIPS unchanged with a PSNR gain of only 0.02 dB. Across the whole range from 100 to 1000 diffusion steps the PSNR gain is only 0.05 dB. The paper reports a single value per setting with no repeated runs, seed variation, or uncertainty, yet states without qualification that image quality is enhanced as diffusion steps increase and that a larger model width results in better performance. Those unqualified trend claims go beyond, and for LR-PSNR contradict, the reported numbers. This does not by itself overturn the default setting, but it means the stated reasons for expecting monotonic gains are not established.

**Evidence Anchors:**
- **Location:** Experiments, Ablation Study (`text`)
> To probe the influences of the total diffusion step $T$, noise predictor channel size $c$ and the effectiveness of residual prediction, we conduct some ablation studies as illustrated in Table \ref{tab:abalation_results}. From row 1, 2, 3 and 4, we can see that the image quality is enhanced as total diffusion steps increases. From row 1, 5 and 6, we can see that larger model width results in better performance. However, larger total diffusion steps and model width both lead to slower inference, and therefore, we choose $T=100$ and $c=64$ as the default setting after trading off. Row 1 and 7 indicate that the residual prediction not only greatly enhances the image quality but also speeds up the training, which demonstrates the effectiveness of residual prediction.
- **Location:** Table 3, T=100, c=64, residual on (`table`)
> | 100 | 64 | $\surd$ | 25.38 | 0.74 | 0.106 | 52.34 | 300k |
- **Location:** Table 3, T=200, c=64, residual on (`table`)
> | 200 | 64 | $\surd$ | 25.41 | 0.74 | 0.106 | 52.31 | 300k |
- **Location:** Table 3, T=1000, c=64, residual on (`table`)
> | 1000 | 64 | $\surd$ | 25.43 | 0.75 | 0.105 | 52.35 | 300k |
- **Location:** Table 3, T=100, c=128, residual on (`table`)
> | 100 | 128 | $\surd$ | 25.40 | 0.74 | 0.106 | 52.37 | 300k |

**Math / Logic Trace:**

Sorted by diffusion steps at c=64 with residual prediction on: 25->100 improves all four metrics; 100->200 changes PSNR +0.03, SSIM +0.00, LPIPS +0.000 and LR-PSNR -0.03 (LR-PSNR worsens, two metrics flat); 200->1000 changes PSNR +0.02, SSIM +0.01, LPIPS -0.001, LR-PSNR +0.04. Sorted by channel size at T=100: 64->128 changes PSNR +0.02, SSIM +0.00, LPIPS +0.000, LR-PSNR +0.03 (two of four metrics flat). Total gains are T=100 to T=1000 PSNR +0.05 dB and c=64 to c=128 PSNR +0.02 dB, i.e. about two to five units in the last reported digit (PSNR/SSIM are reported to two decimals, LPIPS to three). The ablation text reports no repeated training runs, no variation across seeds or stochastic samples, and no uncertainty, and does not state how many stochastic reverse-process samples per test image underlie each row. A single rounded value per setting therefore cannot establish the unqualified monotonic improvement sentences, and the T=100->200 LR-PSNR move is in the opposite direction to the sentence.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 3 for CelebA face super-resolution, raising the total diffusion steps from 100 to 200 lowers LR-PSNR from 52.34 to 52.31 while SSIM and LPIPS stay unchanged, and widening the model from channel size 64 to 128 leaves SSIM and LPIPS unchanged with a PSNR gain of only 0.02 dB. Across the whole range from 100 to 1000 diffusion steps the PSNR gain is only 0.05 dB. The paper reports a single value per setting with no repeated runs, seed variation, or uncertainty, yet states without qualification that image quality is enhanced as diffusion steps increase and that a larger model width results in better performance. Those unqualified trend claims go beyond, and for LR-PSNR contradict, the reported numbers. This does not by itself overturn the default setting, but it means the stated reasons for expecting monotonic gains are not established.
  - **Anchor (Experiments, Ablation Study, `text`):**
    > To probe the influences of the total diffusion step $T$, noise predictor channel size $c$ and the effectiveness of residual prediction, we conduct some ablation studies as illustrated in Table \ref{tab:abalation_results}. From row 1, 2, 3 and 4, we can see that the image quality is enhanced as total diffusion steps increases. From row 1, 5 and 6, we can see that larger model width results in better performance. However, larger total diffusion steps and model width both lead to slower inference, and therefore, we choose $T=100$ and $c=64$ as the default setting after trading off. Row 1 and 7 indicate that the residual prediction not only greatly enhances the image quality but also speeds up the training, which demonstrates the effectiveness of residual prediction.
  - **Anchor (Table 3, T=100, c=64, residual on, `table`):**
    > | 100 | 64 | $\surd$ | 25.38 | 0.74 | 0.106 | 52.34 | 300k |
  - **Anchor (Table 3, T=200, c=64, residual on, `table`):**
    > | 200 | 64 | $\surd$ | 25.41 | 0.74 | 0.106 | 52.31 | 300k |
  - **Anchor (Table 3, T=1000, c=64, residual on, `table`):**
    > | 1000 | 64 | $\surd$ | 25.43 | 0.75 | 0.105 | 52.35 | 300k |
  - **Anchor (Table 3, T=100, c=128, residual on, `table`):**
    > | 100 | 128 | $\surd$ | 25.40 | 0.74 | 0.106 | 52.37 | 300k |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 3 in parsed/paper.md and parsed/tables/table_3.json. Sorted by diffusion steps at c=64 with residual on, T=100->200 lowers LR-PSNR 52.34->52.31 while SSIM (0.74) and LPIPS (0.106) are unchanged at reported precision; sorted by width at T=100, c=64->128 leaves SSIM and LPIPS unchanged with PSNR only +0.02 dB (25.38->25.40); T=100->1000 PSNR gain is only +0.05 dB. The ablation text makes unqualified trend claims ('image quality is enhanced as total diffusion steps increases'; 'larger model width results in better performance') covering the reported metric suite. I checked the full paper including footnotes and found no Discussion/Limitations/appendix, no repeated runs, seed variation, uncertainty, or statement of how many stochastic samples per test image underlie Table 3 rows, and no replication files exist. The possible defense that PSNR is monotonic and endpoints improve does not rescue the unqualified stepwise claim for the full suite (LR-PSNR contradicts it at 100->200) and does not establish expected monotonic gains from single rounded values per setting. This confirms the ticket as scoped; as the ticket notes, it does not by itself overturn the default T=100,c=64 tradeoff choice.
  - **Anchor (Experiments, Ablation Study, `text`):**
    > To probe the influences of the total diffusion step $T$, noise predictor channel size $c$ and the effectiveness of residual prediction, we conduct some ablation studies as illustrated in Table \ref{tab:abalation_results}. From row 1, 2, 3 and 4, we can see that the image quality is enhanced as total diffusion steps increases. From row 1, 5 and 6, we can see that larger model width results in better performance. However, larger total diffusion steps and model width both lead to slower inference, and therefore, we choose $T=100$ and $c=64$ as the default setting after trading off. Row 1 and 7 indicate that the residual prediction not only greatly enhances the image quality but also speeds up the training, which demonstrates the effectiveness of residual prediction.
  - **Anchor (Table 3, T=100, c=64, residual on, `table`):**
    > | 100 | 64 | $\surd$ | 25.38 | 0.74 | 0.106 | 52.34 | 300k |
  - **Anchor (Table 3, T=200, c=64, residual on, `table`):**
    > | 200 | 64 | $\surd$ | 25.41 | 0.74 | 0.106 | 52.31 | 300k |
  - **Anchor (Table 3, T=1000, c=64, residual on, `table`):**
    > | 1000 | 64 | $\surd$ | 25.43 | 0.75 | 0.105 | 52.35 | 300k |
  - **Anchor (Table 3, T=100, c=128, residual on, `table`):**
    > | 100 | 128 | $\surd$ | 25.40 | 0.74 | 0.106 | 52.37 | 300k |

### [MEDIUM] Latent-interpolation algorithm contradicts the stated sampling distribution and the reverse-process update (`tkt_d070dcdbabd4`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The text describes latent interpolation as mixing two latents drawn from the diffusion distribution at an intermediate step and decoding the mixture with the reverse process. The algorithm box for the same extension instead draws both latents from a plain standard normal at that intermediate step, and in every reverse step calls the noise predictor on the fixed interpolated latent rather than on the current sample being denoised. Elsewhere in the paper the noise predictor is called on the current sample in the reverse update, in the inference algorithm, and in the content-fusion algorithm. As written, the latent-interpolation procedure therefore does not implement the reverse chain the paper defines, so a reader following the algorithm box cannot reproduce the described extension. The main super-resolution results are not affected by this specification error.

**Evidence Anchors:**
- **Location:** Experiments, Extensions, Latent Space Interpolation (`text`)
> Given an LR image, SRDiff can manipulate its prediction by latent space interpolation, which linearly interpolates the latents of two SR predictions and generate a new one. Let $x_{\bar{t}},x'_{\bar{t}}\sim q(x_{\bar{t}}|x_0)$ and we decode the latent $\bar{x}_{\bar{t}} = \lambda x_{\bar{t}} + (1-\lambda)x'_{\bar{t}}$ by the reverse process, which feeds $\bar{x}_{\bar{t}}$ into the noise predictor with the LR information encoded by LR encoder iteratively. Then, we add the output residual result to the $up(x_{L})$ to obtain the interpolated SR prediction. We set $\bar{t}=50$ and $\lambda \in \{0.0,0.4,0.8,1.0\}$. It could be observed in Figure \ref{fig:latent_interpolation} that with $\lambda$ approaching to 1.0, the woman's expression becomes closer to $x_t$, which is the top right image holding a big laugh. In the same way, the man's mouth turns wider and bigger from $\lambda=0.0$ to $\lambda=1.0$. The trend of the interpolated images shows the effectiveness of SRDiff in latent space interpolation. The detailed algorithm of latent space interpolation is shown in Algorithm \ref{alg:latent_space_interpolation}.
- **Location:** Latent Space Interpolation algorithm, sampling step (`text`)
> \STATE Sample $x_{\bar{t}},x_{\bar{t}}' \sim \mathcal{N}(0, I)$
- **Location:** Latent Space Interpolation algorithm, reverse update step (`text`)
> \STATE Compute $x_{t-1} = \frac{1}{\sqrt{\alpha_t}}\left(x_t-\frac{1-\alpha_t}{\sqrt{1-\bar\alpha_t}} \epsilon_\theta(\bar{x_t},x_e,t)\right) + \sigma_\theta(x_t, t) z$
- **Location:** Inference algorithm, reverse update (`text`)
> $x_{t-1} = \frac{1}{\sqrt{\alpha_t}}\left(x_t-\frac{1-\alpha_t}{\sqrt{1-\bar\alpha_t}} \epsilon_\theta(x_t,x_e,t)\right) + \sigma_\theta(x_t, t) z$
- **Location:** Content Fusion algorithm, reverse update (`text`)
> \STATE Compute $x_{t-1} = \frac{1}{\sqrt{\alpha_t}}\left(x_t-\frac{1-\alpha_t}{\sqrt{1-\bar\alpha_t}} \epsilon_\theta(x_t,x_e,t)\right) + \sigma_\theta(x_t, t) z$
- **Location:** Diffusion Model section, marginal distribution at step t (`text`)
> q(x_t|x_0) = \mathcal{N}(x_t; \sqrt{\bar\alpha_t}x_0, (1-\bar\alpha_t)I),

**Math / Logic Trace:**

Three internal mismatches: (1) The extension text states the two latents are drawn from q(x_{\bar{t}}|x_0) and interpolated; the paper defines q(x_t|x_0) as normal with mean sqrt{\bar{\alpha}_t} x_0 and variance (1-\bar{\alpha}_t) I. The algorithm box instead samples both latents from N(0, I) at \bar{t}=50, dropping that mean and variance; the paper assigns N(0, I) to the final latent x_T, not to an intermediate step. (2) The algorithm loop computes x_{t-1} using epsilon_theta(\bar{x_t}, x_e, t) at every iteration, where \bar{x_t} is the fixed interpolated value formed before the loop, whereas the reverse mean, the inference algorithm and the content-fusion algorithm all use epsilon_theta(x_t, x_e, t) on the current sample x_t. As written the noise prediction never receives the evolving sample, breaking the stated Markov reverse update. (3) For the algorithm's own independent standard-normal sources, Var(lambda X + (1-lambda) Y) = (lambda^2 + (1-lambda)^2) I, which the script evaluates as 1.00 at lambda=0 and 1, but 0.52 at lambda=0.4 and 0.68 at lambda=0.8, so the interior interpolated latents used in the paper are under-dispersed relative to the source latents they are meant to interpolate between. This ticket asserts only that the written specification is internally inconsistent; it makes no claim about unpublished code.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The text describes latent interpolation as mixing two latents drawn from the diffusion distribution at an intermediate step and decoding the mixture with the reverse process. The algorithm box for the same extension instead draws both latents from a plain standard normal at that intermediate step, and in every reverse step calls the noise predictor on the fixed interpolated latent rather than on the current sample being denoised. Elsewhere in the paper the noise predictor is called on the current sample in the reverse update, in the inference algorithm, and in the content-fusion algorithm. As written, the latent-interpolation procedure therefore does not implement the reverse chain the paper defines, so a reader following the algorithm box cannot reproduce the described extension. The main super-resolution results are not affected by this specification error.
  - **Anchor (Experiments, Extensions, Latent Space Interpolation, `text`):**
    > Given an LR image, SRDiff can manipulate its prediction by latent space interpolation, which linearly interpolates the latents of two SR predictions and generate a new one. Let $x_{\bar{t}},x'_{\bar{t}}\sim q(x_{\bar{t}}|x_0)$ and we decode the latent $\bar{x}_{\bar{t}} = \lambda x_{\bar{t}} + (1-\lambda)x'_{\bar{t}}$ by the reverse process, which feeds $\bar{x}_{\bar{t}}$ into the noise predictor with the LR information encoded by LR encoder iteratively. Then, we add the output residual result to the $up(x_{L})$ to obtain the interpolated SR prediction. We set $\bar{t}=50$ and $\lambda \in \{0.0,0.4,0.8,1.0\}$. It could be observed in Figure \ref{fig:latent_interpolation} that with $\lambda$ approaching to 1.0, the woman's expression becomes closer to $x_t$, which is the top right image holding a big laugh. In the same way, the man's mouth turns wider and bigger from $\lambda=0.0$ to $\lambda=1.0$. The trend of the interpolated images shows the effectiveness of SRDiff in latent space interpolation. The detailed algorithm of latent space interpolation is shown in Algorithm \ref{alg:latent_space_interpolation}.
  - **Anchor (Latent Space Interpolation algorithm, sampling step, `text`):**
    > \STATE Sample $x_{\bar{t}},x_{\bar{t}}' \sim \mathcal{N}(0, I)$
  - **Anchor (Latent Space Interpolation algorithm, reverse update step, `text`):**
    > \STATE Compute $x_{t-1} = \frac{1}{\sqrt{\alpha_t}}\left(x_t-\frac{1-\alpha_t}{\sqrt{1-\bar\alpha_t}} \epsilon_\theta(\bar{x_t},x_e,t)\right) + \sigma_\theta(x_t, t) z$
  - **Anchor (Inference algorithm, reverse update, `text`):**
    > $x_{t-1} = \frac{1}{\sqrt{\alpha_t}}\left(x_t-\frac{1-\alpha_t}{\sqrt{1-\bar\alpha_t}} \epsilon_\theta(x_t,x_e,t)\right) + \sigma_\theta(x_t, t) z$
  - **Anchor (Content Fusion algorithm, reverse update, `text`):**
    > \STATE Compute $x_{t-1} = \frac{1}{\sqrt{\alpha_t}}\left(x_t-\frac{1-\alpha_t}{\sqrt{1-\bar\alpha_t}} \epsilon_\theta(x_t,x_e,t)\right) + \sigma_\theta(x_t, t) z$
  - **Anchor (Diffusion Model section, marginal distribution at step t, `text`):**
    > q(x_t|x_0) = \mathcal{N}(x_t; \sqrt{\bar\alpha_t}x_0, (1-\bar\alpha_t)I),
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified the three verbatim mismatches in the Extensions. (1) Text samples latents from q(x_bar|x0) and decodes their mixture by the reverse process, and the paper defines q(x_t|x0)=N(sqrt(alpha_bar_t)x0,(1-alpha_bar_t)I) while reserving N(0,I) for the terminal latent x_T; the Latent Space Interpolation algorithm instead samples both intermediate (t_bar=50) latents from N(0,I). (2) That algorithm computes each reverse step with epsilon_theta(bar{x_t},x_e,t) on the fixed pre-loop interpolated value, whereas the parameterization, Inference algorithm and Content Fusion algorithm all call epsilon_theta(x_t,x_e,t) on the current sample. (3) For the algorithm's independent N(0,I) sources Var(lambda X+(1-lambda)Y)=(lambda^2+(1-lambda)^2)I, i.e. 0.52 at lambda=0.4 and 0.68 at lambda=0.8 vs 1.00 at endpoints, matching the ticket script. I checked footnotes and the rest of the paper (no appendix/limitations/replication) and found no erratum or notation explanation reconciling these. The ticket is correctly scoped to the written specification (a reader following Algorithm box cannot reproduce the described reverse chain) and makes no claim about unpublished code or main SR results, so it is confirmed at minor impact.
  - **Anchor (Experiments, Extensions, Latent Space Interpolation, `text`):**
    > Given an LR image, SRDiff can manipulate its prediction by latent space interpolation, which linearly interpolates the latents of two SR predictions and generate a new one. Let $x_{\bar{t}},x'_{\bar{t}}\sim q(x_{\bar{t}}|x_0)$ and we decode the latent $\bar{x}_{\bar{t}} = \lambda x_{\bar{t}} + (1-\lambda)x'_{\bar{t}}$ by the reverse process, which feeds $\bar{x}_{\bar{t}}$ into the noise predictor with the LR information encoded by LR encoder iteratively. Then, we add the output residual result to the $up(x_{L})$ to obtain the interpolated SR prediction. We set $\bar{t}=50$ and $\lambda \in \{0.0,0.4,0.8,1.0\}$. It could be observed in Figure \ref{fig:latent_interpolation} that with $\lambda$ approaching to 1.0, the woman's expression becomes closer to $x_t$, which is the top right image holding a big laugh. In the same way, the man's mouth turns wider and bigger from $\lambda=0.0$ to $\lambda=1.0$. The trend of the interpolated images shows the effectiveness of SRDiff in latent space interpolation. The detailed algorithm of latent space interpolation is shown in Algorithm \ref{alg:latent_space_interpolation}.
  - **Anchor (Latent Space Interpolation algorithm, sampling step, `text`):**
    > \STATE Sample $x_{\bar{t}},x_{\bar{t}}' \sim \mathcal{N}(0, I)$
  - **Anchor (Latent Space Interpolation algorithm, reverse update step, `text`):**
    > \STATE Compute $x_{t-1} = \frac{1}{\sqrt{\alpha_t}}\left(x_t-\frac{1-\alpha_t}{\sqrt{1-\bar\alpha_t}} \epsilon_\theta(\bar{x_t},x_e,t)\right) + \sigma_\theta(x_t, t) z$
  - **Anchor (Inference algorithm, reverse update, `text`):**
    > $x_{t-1} = \frac{1}{\sqrt{\alpha_t}}\left(x_t-\frac{1-\alpha_t}{\sqrt{1-\bar\alpha_t}} \epsilon_\theta(x_t,x_e,t)\right) + \sigma_\theta(x_t, t) z$
  - **Anchor (Content Fusion algorithm, reverse update, `text`):**
    > \STATE Compute $x_{t-1} = \frac{1}{\sqrt{\alpha_t}}\left(x_t-\frac{1-\alpha_t}{\sqrt{1-\bar\alpha_t}} \epsilon_\theta(x_t,x_e,t)\right) + \sigma_\theta(x_t, t) z$
  - **Anchor (Diffusion Model section, marginal distribution at step t, `text`):**
    > q(x_t|x_0) = \mathcal{N}(x_t; \sqrt{\bar\alpha_t}x_0, (1-\bar\alpha_t)I),

### [MEDIUM] Tiny SRFlow margins are reported with no variability or sampling protocol (`tkt_78cb4272e192`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** SRDiff and SRFlow both produce results by random sampling, yet Table 1 gives single values with no repeat runs, random seeds, error ranges, or statement of how many sampled images per input were used to compute the diversity score. The reported edges over SRFlow are as small as 0.06 dB in PSNR and 0.002 in LPIPS on Bicubic data (0.04 dB and 0.003 on Prog. data). From what is reported, a reader cannot tell whether those particular rankings would survive a different random sample or training run. This does not prove the rankings are wrong; it means that part of the claim is unverifiable as written.

**Evidence Anchors:**
- **Location:** SRDiff > Inference (description of the sampling algorithm) (`text`, file `parsed/paper.md`)
> We sample a latent variable $x_T$ from the standard Gaussian distribution (Line 3)
- **Location:** Experimental Settings > Training and Evaluation (metric definitions) (`text`, file `parsed/paper.md`)
> we also evaluate our SRDiff on LPIPS \cite{zhang2018unreasonable}, LR-PSNR \cite{lugmayr2020srflow} and the pixel standard deviation $\sigma$.
- **Location:** Table 1, Bicubic block (`table`, file `parsed/paper.md`)
> |  | SRFlow | 25.32 | 0.72 | 0.108 | 50.73 | 5.21 |
- **Location:** Table 1, Bicubic block (`table`, file `parsed/paper.md`)
> |  | SRDiff | 25.38 | 0.74 | 0.106 | 52.34 | 6.13 |
- **Location:** Table 1, Prog. block (`table`, file `parsed/paper.md`)
> |  | SRFlow | 25.28 | 0.72 | 0.109 | 51.15 | 5.32 |
- **Location:** Table 1, Prog. block (`table`, file `parsed/paper.md`)
> |  | SRDiff | 25.32 | 0.73 | 0.106 | 51.41 | 6.19 |

**Math / Logic Trace:**

Margins recomputed from Table 1: Bicubic SRDiff-SRFlow = PSNR +0.06, SSIM +0.02, LPIPS -0.002, LR-PSNR +1.61, sigma +0.92; Prog. = PSNR +0.04, SSIM +0.01, LPIPS -0.003, LR-PSNR +0.26, sigma +0.87. Inference is stochastic (a latent is sampled from a standard Gaussian before the reverse iterations), so each reported aggregate depends on the sampling draw and on the training run. The Experimental Settings metric definitions and the Performance text report only these single aggregate values: no number of sampled outputs per input behind sigma, no seeds, no repeat training/sampling runs, and no standard errors or confidence intervals are given anywhere in those sections (checked by searching the text for seed/sample-count/error-range reporting). With PSNR margins of 0.06/0.04 dB (0.24%/0.16% of the SRFlow values) and LPIPS margins of 0.002/0.003, the paper provides no basis to judge whether the PSNR/SSIM/LPIPS rankings over SRFlow exceed sampling or training-run variability. The larger LR-PSNR and sigma margins are not challenged here.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** SRDiff and SRFlow both produce results by random sampling, yet Table 1 gives single values with no repeat runs, random seeds, error ranges, or statement of how many sampled images per input were used to compute the diversity score. The reported edges over SRFlow are as small as 0.06 dB in PSNR and 0.002 in LPIPS on Bicubic data (0.04 dB and 0.003 on Prog. data). From what is reported, a reader cannot tell whether those particular rankings would survive a different random sample or training run. This does not prove the rankings are wrong; it means that part of the claim is unverifiable as written.
  - **Anchor (SRDiff > Inference (description of the sampling algorithm), `text`, `parsed/paper.md`):**
    > We sample a latent variable $x_T$ from the standard Gaussian distribution (Line 3)
  - **Anchor (Experimental Settings > Training and Evaluation (metric definitions), `text`, `parsed/paper.md`):**
    > we also evaluate our SRDiff on LPIPS \cite{zhang2018unreasonable}, LR-PSNR \cite{lugmayr2020srflow} and the pixel standard deviation $\sigma$.
  - **Anchor (Table 1, Bicubic block, `table`, `parsed/paper.md`):**
    > |  | SRFlow | 25.32 | 0.72 | 0.108 | 50.73 | 5.21 |
  - **Anchor (Table 1, Bicubic block, `table`, `parsed/paper.md`):**
    > |  | SRDiff | 25.38 | 0.74 | 0.106 | 52.34 | 6.13 |
  - **Anchor (Table 1, Prog. block, `table`, `parsed/paper.md`):**
    > |  | SRFlow | 25.28 | 0.72 | 0.109 | 51.15 | 5.32 |
  - **Anchor (Table 1, Prog. block, `table`, `parsed/paper.md`):**
    > |  | SRDiff | 25.32 | 0.73 | 0.106 | 51.41 | 6.19 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified, with the 5000-image test set considered as a partial mitigation. Recomputed SRDiff-minus-SRFlow margins are PSNR +0.06 and LPIPS -0.002 in the Bicubic block and PSNR +0.04 and LPIPS -0.003 in the Prog. block, and inference is stochastic (a latent is sampled from a standard Gaussian, with further sampling at each reverse step). A search of Experimental Settings, Performance, the footnotes and the Conclusion (there is no Discussion, Limitations or Appendix addressing this) found no random seeds, repeat training or sampling runs, error ranges or confidence intervals, and no statement of how many sampled images per input were used to compute sigma. Evaluating on 5000 test images reduces inference Monte Carlo noise for aggregate scores but the paper reports no per-image variability to bound it, and it does not address training-run variability or the sigma sample count, on which the sigma estimate itself depends. The ticket is appropriately narrow: it claims only that the tiny PSNR/SSIM/LPIPS edges over SRFlow are unverifiable as written, not that the rankings are wrong, and it exempts the larger LR-PSNR and sigma margins. That narrow claim stands.
  - **Anchor (SRDiff > Inference (description of the sampling algorithm), `text`, `parsed/paper.md`):**
    > We sample a latent variable $x_T$ from the standard Gaussian distribution (Line 3)
  - **Anchor (Experimental Settings > Datasets (CelebA evaluation size), `text`, `parsed/paper.md`):**
    > evaluate on 5000 images from the test split following SRFlow
  - **Anchor (Experimental Settings > Training and Evaluation (metric definitions), `text`, `parsed/paper.md`):**
    > we also evaluate our SRDiff on LPIPS \cite{zhang2018unreasonable}, LR-PSNR \cite{lugmayr2020srflow} and the pixel standard deviation $\sigma$.
  - **Anchor (Table 1, Bicubic block, `table`, `parsed/paper.md`):**
    > |  | SRFlow | 25.32 | 0.72 | 0.108 | 50.73 | 5.21 |
  - **Anchor (Table 1, Bicubic block, `table`, `parsed/paper.md`):**
    > |  | SRDiff | 25.38 | 0.74 | 0.106 | 52.34 | 6.13 |
  - **Anchor (Table 1, Prog. block, `table`, `parsed/paper.md`):**
    > |  | SRFlow | 25.28 | 0.72 | 0.109 | 51.15 | 5.32 |
  - **Anchor (Table 1, Prog. block, `table`, `parsed/paper.md`):**
    > |  | SRDiff | 25.32 | 0.73 | 0.106 | 51.41 | 6.19 |

### [LOW] Headline parameter and training-time savings do not match the paper's own numbers (`tkt_15f98fbd5127`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Using the paper's own numbers, 12 million is 30% of SRFlow's 40 million, not one quarter (10 million). The paper also describes CelebA training as about 30 hours in the Introduction and Performance sections but states 34 hours for CelebA (300,000 steps) in Experimental Settings. Against the stated five days (120 hours) for SRFlow, the 34-hour figure implies a 3.5-fold saving rather than the 4-fold saving implied by 30 hours. The qualitative point - smaller and faster - survives, but the headline multipliers are overstated.

**Evidence Anchors:**
- **Location:** Introduction (summary of contributions) (`text`, file `parsed/paper.md`)
> SRDiff only has 1/4 parameters and is stable and fast to train (about 30 hours on 1 GPU until convergence) compared with SRFlow
- **Location:** Experiments > Performance > Face SR (`text`, file `parsed/paper.md`)
> SRDiff uses fewer model parameters (12M) than SRFlow (40M)
- **Location:** Experiments > Performance > Face SR (`text`, file `parsed/paper.md`)
> only takes about 30 hours until converge as described in Section \ref{sec:exp_setting}, while SRFlow needs 5 days
- **Location:** Experimental Settings > Training and Evaluation (`text`, file `parsed/paper.md`)
> The entire SRDiff takes about 34/45 hours (300k/400k steps) to train on 1 GeForce RTX 2080Ti with 11GB memory for CelebA/DIV2K respectively.

**Math / Logic Trace:**

12/40 = 0.300 (30.0%), not 1/4 = 0.250; one quarter of 40M is 10M, so 12M is 20% above a true quarter. Training time: the Introduction/Performance text says about 30 hours, but Experimental Settings says 34 hours for CelebA. SRFlow is stated as 5 days = 120 hours. 120/30 = 4.00x versus 120/34 = 3.53x. The 34h figure exceeds the quoted 30h by 4h (13.3%). Hence both quantified multipliers in the claim (one-quarter size, ~30h) are inconsistent with the paper's own detailed numbers, although SRDiff remains smaller and faster on the corrected figures.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Using the paper's own numbers, 12 million is 30% of SRFlow's 40 million, not one quarter (10 million). The paper also describes CelebA training as about 30 hours in the Introduction and Performance sections but states 34 hours for CelebA (300,000 steps) in Experimental Settings. Against the stated five days (120 hours) for SRFlow, the 34-hour figure implies a 3.5-fold saving rather than the 4-fold saving implied by 30 hours. The qualitative point - smaller and faster - survives, but the headline multipliers are overstated.
  - **Anchor (Introduction (summary of contributions), `text`, `parsed/paper.md`):**
    > SRDiff only has 1/4 parameters and is stable and fast to train (about 30 hours on 1 GPU until convergence) compared with SRFlow
  - **Anchor (Experiments > Performance > Face SR, `text`, `parsed/paper.md`):**
    > SRDiff uses fewer model parameters (12M) than SRFlow (40M)
  - **Anchor (Experiments > Performance > Face SR, `text`, `parsed/paper.md`):**
    > only takes about 30 hours until converge as described in Section \ref{sec:exp_setting}, while SRFlow needs 5 days
  - **Anchor (Experimental Settings > Training and Evaluation, `text`, `parsed/paper.md`):**
    > The entire SRDiff takes about 34/45 hours (300k/400k steps) to train on 1 GeForce RTX 2080Ti with 11GB memory for CelebA/DIV2K respectively.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified from the paper's own numbers: 12/40 = 0.300 (30%), not 1/4 = 0.250; one quarter of 40M would be 10M, so 12M is 20% above a true quarter. The Performance text says SRDiff takes about 30 hours 'as described in' the Experimental Settings section, but that section states about 34 hours for CelebA (300k steps), so against SRFlow's stated 5 days (120 hours) the implied speedup is 120/30 = 4.00x on the quoted figure versus 120/34 = 3.53x on the detailed figure. A full-text and footnote check found no alternative parameter-counting basis that reconciles '1/4' with 12M vs 40M; the word 'about' softens the 30 vs 34 hour gap but does not remove the cross-reference mismatch, and '1/4' is unqualified. Impact is minor as the ticket states, because the qualitative point (smaller and faster: about 30% of SRFlow's size and about 3.5x faster on the corrected figures) survives.
  - **Anchor (Introduction (summary of contributions), `text`, `parsed/paper.md`):**
    > SRDiff only has 1/4 parameters and is stable and fast to train (about 30 hours on 1 GPU until convergence) compared with SRFlow
  - **Anchor (Experiments > Performance > Face SR, `text`, `parsed/paper.md`):**
    > SRDiff uses fewer model parameters (12M) than SRFlow (40M)
  - **Anchor (Experiments > Performance > Face SR, `text`, `parsed/paper.md`):**
    > only takes about 30 hours until converge as described in Section \ref{sec:exp_setting}, while SRFlow needs 5 days
  - **Anchor (Experimental Settings > Training and Evaluation, `text`, `parsed/paper.md`):**
    > The entire SRDiff takes about 34/45 hours (300k/400k steps) to train on 1 GeForce RTX 2080Ti with 11GB memory for CelebA/DIV2K respectively.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (2)

### [HIGH] 'Most metrics' advantage hides a large fidelity deficit to RRDB (`tkt_7c573e777e3a`)

- **Verdict:** `CHALLENGED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Table 1's Bicubic block, RRDB scores 26.89 for PSNR and 0.78 for SSIM, ahead of SRDiff's 25.38 and 0.74 (gaps of 1.51 and 0.04). SRDiff is ahead on most scores only when the five-score count includes the diversity score, where RRDB, ESRGAN and Bicubic all score 0.00 because they each return a single output. Without that score SRDiff leads on two of the remaining four scores (LPIPS and LR-PSNR). Its PSNR edge over SRFlow in the same block is only 0.06, far smaller than its deficit to RRDB, so the broad wording that SRDiff outperforms previous works on most metrics gives a misleading picture of overall fidelity.

**Evidence Anchors:**
- **Location:** Experiments > Performance > Face SR (discussion of Table 1) (`text`, file `parsed/paper.md`)
> which reveals that SRDiff outperforms previous works in term of most of the evaluation metrics, and can generate high-quality and diverse SR images with strong LR-consistency.
- **Location:** Table 1, Bicubic block (`table`, file `parsed/paper.md`)
> |  | RRDB | 26.89 | 0.78 | 0.220 | 48.01 | 0.00 |
- **Location:** Table 1, Bicubic block (`table`, file `parsed/paper.md`)
> |  | SRDiff | 25.38 | 0.74 | 0.106 | 52.34 | 6.13 |
- **Location:** Table 1, Bicubic block (`table`, file `parsed/paper.md`)
> |  | SRFlow | 25.32 | 0.72 | 0.108 | 50.73 | 5.21 |
- **Location:** Experimental Settings > Training and Evaluation (metric definitions) (`text`, file `parsed/paper.md`)
> The pixel standard deviation $\sigma$ indicates diversity in the SR output.

**Math / Logic Trace:**

From Table 1 (Bicubic block): best PSNR is RRDB 26.89 and best SSIM is RRDB 0.78, while SRDiff is best on LPIPS (0.106, lower better), LR-PSNR (52.34) and sigma (6.13) - i.e. 3 of 5 listed scores. One of those three wins is sigma, the diversity (pixel standard deviation across sampled outputs) score: RRDB, ESRGAN and Bicubic all show 0.00 because each returns a single deterministic output, so any stochastic sampler beats them on sigma by construction. Excluding sigma, SRDiff leads on 2 of the remaining 4 fidelity/consistency/perceptual scores. The RRDB-SRDiff gaps are +1.51 PSNR and +0.04 SSIM, whereas the SRDiff-SRFlow PSNR gap is only +0.06. The literal 'most metrics' count therefore depends on counting a score structurally fixed at zero for single-output baselines, and it obscures the large fidelity deficit to RRDB.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 1's Bicubic block, RRDB scores 26.89 for PSNR and 0.78 for SSIM, ahead of SRDiff's 25.38 and 0.74 (gaps of 1.51 and 0.04). SRDiff is ahead on most scores only when the five-score count includes the diversity score, where RRDB, ESRGAN and Bicubic all score 0.00 because they each return a single output. Without that score SRDiff leads on two of the remaining four scores (LPIPS and LR-PSNR). Its PSNR edge over SRFlow in the same block is only 0.06, far smaller than its deficit to RRDB, so the broad wording that SRDiff outperforms previous works on most metrics gives a misleading picture of overall fidelity.
  - **Anchor (Experiments > Performance > Face SR (discussion of Table 1), `text`, `parsed/paper.md`):**
    > which reveals that SRDiff outperforms previous works in term of most of the evaluation metrics, and can generate high-quality and diverse SR images with strong LR-consistency.
  - **Anchor (Table 1, Bicubic block, `table`, `parsed/paper.md`):**
    > |  | RRDB | 26.89 | 0.78 | 0.220 | 48.01 | 0.00 |
  - **Anchor (Table 1, Bicubic block, `table`, `parsed/paper.md`):**
    > |  | SRDiff | 25.38 | 0.74 | 0.106 | 52.34 | 6.13 |
  - **Anchor (Table 1, Bicubic block, `table`, `parsed/paper.md`):**
    > |  | SRFlow | 25.32 | 0.72 | 0.108 | 50.73 | 5.21 |
  - **Anchor (Experimental Settings > Training and Evaluation (metric definitions), `text`, `parsed/paper.md`):**
    > The pixel standard deviation $\sigma$ indicates diversity in the SR output.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** The Table 1 arithmetic is correct (in the Bicubic block RRDB leads SRDiff by 1.51 on PSNR and 0.04 on SSIM), but it does not make the literal 'most metrics' claim false or hidden. Sigma is one of the five pre-declared Table 1 metrics (the header gives it an upward direction) and the paper defines it as the diversity indicator, central to its anti-mode-collapse aim, not a post-hoc filler. SRDiff is best on 3 of 5 Bicubic scores and wins at least 3 of 5 pairwise against every Bicubic competitor (5/5 vs Bicubic, ESRGAN and SRFlow; 3/5 vs RRDB, where its LPIPS win 0.106 vs 0.220 and LR-PSNR win 52.34 vs 48.01 are large), and 5/5 vs SRFlow in the Prog. block. The authors also explicitly label RRDB a PSNR-oriented L1-only method and the Introduction explains that PSNR-oriented losses achieve excellent PSNR but over-smooth, so the RRDB fidelity lead is disclosed and framed as a known trade-off in the table and text rather than hidden. Excluding sigma and treating PSNR/SSIM as the sole 'main' scores is a subjective reweighting, so as a major flaw this ticket is overstated.
  - **Anchor (Experiments > Performance > Face SR (discussion of Table 1), `text`, `parsed/paper.md`):**
    > which reveals that SRDiff outperforms previous works in term of most of the evaluation metrics, and can generate high-quality and diverse SR images with strong LR-consistency.
  - **Anchor (Experimental Settings > Training and Evaluation (metric definitions), `text`, `parsed/paper.md`):**
    > The pixel standard deviation $\sigma$ indicates diversity in the SR output.
  - **Anchor (Table 1 header, `table`, `parsed/paper.md`):**
    > Methods | $\uparrow$PSNR | $\uparrow$SSIM | $\downarrow$LPIPS | $\uparrow$LR-PSNR | $\uparrow\sigma$
  - **Anchor (Experiments > Performance > Face SR, `text`, `parsed/paper.md`):**
    > RRDB is trained by only $L_1$ loss and can be regarded as a PSNR-oriented method.
  - **Anchor (Introduction (PSNR-oriented methods trade-off), `text`, `parsed/paper.md`):**
    > these losses tend to drive the SR result to an average of several possible SR predictions, causing over-smoothing images with high-frequency information loss.
  - **Anchor (Table 1, Bicubic block, `table`, `parsed/paper.md`):**
    > |  | RRDB | 26.89 | 0.78 | 0.220 | 48.01 | 0.00 |
  - **Anchor (Table 1, Bicubic block, `table`, `parsed/paper.md`):**
    > |  | SRFlow | 25.32 | 0.72 | 0.108 | 50.73 | 5.21 |
  - **Anchor (Table 1, Bicubic block, `table`, `parsed/paper.md`):**
    > |  | SRDiff | 25.38 | 0.74 | 0.106 | 52.34 | 6.13 |
  - **Anchor (Table 1, Prog. block, `table`, `parsed/paper.md`):**
    > |  | SRFlow | 25.28 | 0.72 | 0.109 | 51.15 | 5.32 |
  - **Anchor (Table 1, Prog. block, `table`, `parsed/paper.md`):**
    > |  | SRDiff | 25.32 | 0.73 | 0.106 | 51.41 | 6.19 |

### [HIGH] Claimed wins on DIV2K general super-resolution are contradicted by Table 2 for PSNR and SSIM (`tkt_72d7c8545ba0`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The General SR text says SRDiff achieves better quantitative results than the previous methods for most evaluation metrics (PSNR, SSIM and LR-PSNR) with comparable LPIPS. Table 2 does not support that wording. Higher PSNR and SSIM mean closer to the high-resolution reference, and on both measures SRDiff (PSNR 27.41, SSIM 0.79) trails RRDB (29.44, 0.84) by 2.03 dB and 0.05 and EDSR (28.98, 0.83) by 1.57 dB and 0.04, ranking third of seven methods on each. SRDiff is indeed first overall on LR-PSNR (55.21, narrowly above EDSR at 54.89) and on diversity sigma (6.09), and it does lead SRFlow, ESRGAN and RankSRGAN on PSNR/SSIM, but that is a lead over the generative/probabilistic baselines only, not over the previous methods in the table as a whole. The LPIPS part is also overstated: lower is better, and SRDiff's 0.136 is worse than SRFlow (0.120), ESRGAN (0.124) and RankSRGAN (0.128), i.e. worse than every other generative method shown and 13.3% higher (worse) than the best LPIPS value. As written, only one of the three named metrics (LR-PSNR) is actually best overall.

**Evidence Anchors:**
- **Location:** Experiments > Performance > General SR (`text`, file `parsed/paper.md`)
> SRDiff achieves better quantitative results than the previous methods for most evaluation metrics (PSNR, SSIM and LR-PSNR) and comparable LPIPS, which reveals the effectiveness and great potential of our method.
- **Location:** Table 2: Results for 4x SR of general images on DIV2K (`table`, file `parsed/paper.md`)
> | RRDB | 29.44 | 0.84 | 0.253 | 49.20 | 0.00 |
- **Location:** Table 2: Results for 4x SR of general images on DIV2K (`table`, file `parsed/paper.md`)
> | EDSR | 28.98 | 0.83 | 0.270 | 54.89 | 0.00 |
- **Location:** Table 2: Results for 4x SR of general images on DIV2K (`table`, file `parsed/paper.md`)
> | SRDiff | 27.41 | 0.79 | 0.136 | 55.21 | 6.09 |
- **Location:** Table 2: Results for 4x SR of general images on DIV2K (`table`, file `parsed/paper.md`)
> | SRFlow | 27.09 | 0.76 | 0.120 | 49.96 | 5.14 |

**Math / Logic Trace:**

Table 2, direction arrows in header: PSNR up, SSIM up, LPIPS down, LR-PSNR up, sigma up. PSNR ranking: RRDB 29.44 > EDSR 28.98 > SRDiff 27.41 > SRFlow 27.09 > Bicubic 26.70 > RankSRGAN 26.55 > ESRGAN 26.22, so SRDiff is 3rd, not better than the previous methods; gaps to RRDB/EDSR are 29.44-27.41=2.03 dB and 28.98-27.41=1.57 dB. SSIM ranking: RRDB 0.84 > EDSR 0.83 > SRDiff 0.79, gaps 0.05 and 0.04, again 3rd. LR-PSNR ranking: SRDiff 55.21 > EDSR 54.89, so SRDiff is 1st on this one named metric. Hence among the three named metrics (PSNR, SSIM, LR-PSNR) SRDiff is best overall on only 1 of 3, contradicting 'better ... for most evaluation metrics (PSNR, SSIM and LR-PSNR)'. LPIPS (lower better): SRFlow 0.120 < ESRGAN 0.124 < RankSRGAN 0.128 < SRDiff 0.136, so SRDiff ranks 4th of 7 and is worse than all generative baselines; (0.136-0.120)/0.120=13.3% worse than the best value, making the unqualified 'comparable LPIPS' misleading. The defensible narrower claim is: best PSNR/SSIM among the stochastic/generative rows (SRFlow, ESRGAN, RankSRGAN) and best LR-PSNR/sigma overall.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The General SR text says SRDiff achieves better quantitative results than the previous methods for most evaluation metrics (PSNR, SSIM and LR-PSNR) with comparable LPIPS. Table 2 does not support that wording. Higher PSNR and SSIM mean closer to the high-resolution reference, and on both measures SRDiff (PSNR 27.41, SSIM 0.79) trails RRDB (29.44, 0.84) by 2.03 dB and 0.05 and EDSR (28.98, 0.83) by 1.57 dB and 0.04, ranking third of seven methods on each. SRDiff is indeed first overall on LR-PSNR (55.21, narrowly above EDSR at 54.89) and on diversity sigma (6.09), and it does lead SRFlow, ESRGAN and RankSRGAN on PSNR/SSIM, but that is a lead over the generative/probabilistic baselines only, not over the previous methods in the table as a whole. The LPIPS part is also overstated: lower is better, and SRDiff's 0.136 is worse than SRFlow (0.120), ESRGAN (0.124) and RankSRGAN (0.128), i.e. worse than every other generative method shown and 13.3% higher (worse) than the best LPIPS value. As written, only one of the three named metrics (LR-PSNR) is actually best overall.
  - **Anchor (Experiments > Performance > General SR, `text`, `parsed/paper.md`):**
    > SRDiff achieves better quantitative results than the previous methods for most evaluation metrics (PSNR, SSIM and LR-PSNR) and comparable LPIPS, which reveals the effectiveness and great potential of our method.
  - **Anchor (Table 2: Results for 4x SR of general images on DIV2K, `table`, `parsed/paper.md`):**
    > | RRDB | 29.44 | 0.84 | 0.253 | 49.20 | 0.00 |
  - **Anchor (Table 2: Results for 4x SR of general images on DIV2K, `table`, `parsed/paper.md`):**
    > | EDSR | 28.98 | 0.83 | 0.270 | 54.89 | 0.00 |
  - **Anchor (Table 2: Results for 4x SR of general images on DIV2K, `table`, `parsed/paper.md`):**
    > | SRDiff | 27.41 | 0.79 | 0.136 | 55.21 | 6.09 |
  - **Anchor (Table 2: Results for 4x SR of general images on DIV2K, `table`, `parsed/paper.md`):**
    > | SRFlow | 27.09 | 0.76 | 0.120 | 49.96 | 5.14 |


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
