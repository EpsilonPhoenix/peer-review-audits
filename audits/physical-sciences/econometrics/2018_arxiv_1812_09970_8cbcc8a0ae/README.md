# Audit Report: Synthetic Difference in Differences

## Executive Summary

- **Paper ID:** `arxiv_1812_09970_8cbcc8a0ae`
- **Status:** `in_review`
- **Authors:** Dmitry Arkhangelsky, Susan Athey, David A. Hirshberg, Guido W. Imbens, Stefan Wager
- **Year:** 2018
- **Venue:** American Economic Review
- **Discipline:** Physical Sciences
- **DOI:** `10.1257/aer.20190159`
- **arXiv ID:** `1812.09970`
- **Paper Type:** `methodological`
- **Identification Strategy:** Synthetic difference-in-differences (SDID): a weighted two-way fixed-effects regression with penalized, data-adaptive unit and time weights that balance the latent-factor systematic component; identification rests on oracle-weight / double-robustness assumptions and large-panel asymptotics, not on random assignment, an instrument, or plain parallel trends alone. The placebo simulations use block assignment correlated with the systematic component (plus random-assignment benchmarks).
- **Generated At:** 2026-12-18 01:11:51 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 9 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 9 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Formal Results - Asymptotic Properties (main theorem) and Large-Sample Inference]: Under a latent unit-factor by time-factor outcome model and the stated regularity, sample-size, spectrum, and oracle-weight assumptions, SDID is consistent and asymptotically normal (asymptotic linearity) with variance coinciding with the oracle variance that would obtain if the systematic component and error covariance were known.
  > Our main formal result states that under these assumptions, our estimator is asymptotically normal.
- **`C2`** [An Application - The California Smoking Cessation Program; Table 1 (table_1)] (Tables: table_1, table_7, table_8): In the California Proposition 99 application (39 states, 1970-2000, 19 pre and 12 post periods, California the single treated state), SDID estimates -15.6 packs/year (SE 8.4), smaller in magnitude than synthetic control (-19.6, SE 9.9) and difference-in-differences (-27.3, SE 17.7), and with a smaller standard error than both.
  > of -19.6. The other methods, our proposed SDID, the DIFP and the MC estimator are all smaller than the DID estimator with the SDID and DIFP estimator substantially smaller than the SC estimator.
- **`C3`** [Placebo Studies - Current Population Survey Placebo Study, Simulation Results; Table 2 (table_2)] (Tables: table_2, table_5, table_6): In CPS-based placebo simulations (N=50, T=40, baseline at most 10 treated states and 10 treated periods, 1000 replications, non-random assignment calibrated to state minimum-wage laws), SDID achieves the lowest RMSE (0.028) versus SC 0.037, DID 0.049, MC 0.035 and DIFP 0.032, with bias 0.010, and likewise performs well when assignment, outcome, and block size are varied.
  > At a high level, we find that SDID has excellent performance relative to the benchmarks ---both in terms of bias
- **`C4`** [Placebo Studies - Penn World Table Placebo Study; Table 3 (table_3)] (Tables: table_3, table_6): In Penn World Table placebo simulations (log real GDP, N=111 countries, T=48, 10 treated countries and 10 treated periods, 1000 replications), SDID dominates the other estimators on RMSE under democracy-, education-, and random-based assignment (0.031, 0.030, 0.037 versus DID 0.197, 0.172, 0.129), while DID bias is large under non-random assignment (0.175 and 0.162).
  > again performs well in terms of both bias and root-mean squared error and across all simulation settings dominates the other estimators.
- **`C5`** [Large-Sample Inference; Table 4 (table_4)] (Tables: table_4): For inference at nominal 95% level in the simulation settings (400 replications), SDID confidence intervals using the clustered bootstrap achieve nearly nominal coverage (e.g. 0.96 baseline, 0.91-0.97 across CPS rows and 0.93-0.95 across Penn World Table rows), and jackknife and placebo variance estimators are also close to nominal, whereas DID coverage collapses in high-bias settings (e.g. 0.57 for Urate with bootstrap, 0.30-0.55 for Penn World Table democracy/education with bootstrap).
  > In the case of the SDID estimation, the bootstrap estimator performs particularly well, yielding nearly nominal $95%$ coverage,

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 9)

### [HIGH] Table 4 caption mislabels the bootstrap and placebo column blocks (`tkt_496a34ccb63f`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The caption for the coverage table states that the first column block is the placebo method and the last block is the clustered bootstrap, but the printed headings run Bootstrap, Jackknife, Placebo from left to right. The rows with a single treated unit settle which labelling is internally consistent: only the last block is filled there, and the caption itself says bootstrap and jackknife are not reported for a single treated unit, so the filled block must be placebo, as the headings say. A reader who follows the caption sentences swaps the bootstrap and placebo results throughout the table, for example reversing the DID coverage of 0.30 and 0.94 in the education-assignment setting.

**Evidence Anchors:**
- **Location:** Table 4 caption, first sentence on column order (`table`, file `parsed/paper.md`)
> The first three columns show coverage of confidence intervals obtained via the Placebo method.
- **Location:** Table 4 caption, sentence on the last column block (`table`, file `parsed/paper.md`)
> The last set of columns show coverage from the clustered bootstrap.
- **Location:** Table 4 printed column headings (`table`, file `parsed/paper.md`)
> |  | Bootstrap |  |  | Jackknife |  |  | Placebo |  |  |
- **Location:** Table 4 caption, note on unreported methods (`table`, file `parsed/paper.md`)
> We do not report jackknife and bootstrap coverage rates for $N_\ttt = 1$ because the estimators are not well-defined.
- **Location:** Table 4, single-treated-unit row (only the last block filled) (`table`, file `parsed/paper.md`)
> | $N_{tr} = 1$ | --- | --- | --- | --- | --- | --- | 0.97 | 0.95 | 0.96 |

**Math / Logic Trace:**

Caption order is [Placebo, Jackknife, Bootstrap]; heading order is [Bootstrap, Jackknife, Placebo]. Blocks 1 and 3 disagree. In the $N_{tr}=1$ rows blocks 1-2 are '---' and block 3 contains 0.97/0.95/0.96. The caption note says bootstrap is not reported in those rows, so block 3 cannot be bootstrap as the caption sentences claim; it is placebo, matching the headings. Hence the two caption sentences are swapped relative to the headings. Consequence: every bootstrap/placebo attribution from the caption is reversed, e.g. Education DID 0.30 (first block) is bootstrap by heading but would be read as placebo from the caption, and 0.94 (last block) is placebo by heading but would be read as bootstrap.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The caption for the coverage table states that the first column block is the placebo method and the last block is the clustered bootstrap, but the printed headings run Bootstrap, Jackknife, Placebo from left to right. The rows with a single treated unit settle which labelling is internally consistent: only the last block is filled there, and the caption itself says bootstrap and jackknife are not reported for a single treated unit, so the filled block must be placebo, as the headings say. A reader who follows the caption sentences swaps the bootstrap and placebo results throughout the table, for example reversing the DID coverage of 0.30 and 0.94 in the education-assignment setting.
  - **Anchor (Table 4 caption, first sentence on column order, `table`, `parsed/paper.md`):**
    > The first three columns show coverage of confidence intervals obtained via the Placebo method.
  - **Anchor (Table 4 caption, sentence on the last column block, `table`, `parsed/paper.md`):**
    > The last set of columns show coverage from the clustered bootstrap.
  - **Anchor (Table 4 printed column headings, `table`, `parsed/paper.md`):**
    > |  | Bootstrap |  |  | Jackknife |  |  | Placebo |  |  |
  - **Anchor (Table 4 caption, note on unreported methods, `table`, `parsed/paper.md`):**
    > We do not report jackknife and bootstrap coverage rates for $N_\ttt = 1$ because the estimators are not well-defined.
  - **Anchor (Table 4, single-treated-unit row (only the last block filled), `table`, `parsed/paper.md`):**
    > | $N_{tr} = 1$ | --- | --- | --- | --- | --- | --- | 0.97 | 0.95 | 0.96 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in the Table 4 caption and headings and in parsed/tables/table_4.json. The caption orders the blocks Placebo, Jackknife, Bootstrap, while the printed headings order them Bootstrap, Jackknife, Placebo. The single-treated-unit rows fill only the last block, and the caption itself says bootstrap (and jackknife) are not reported for N_tr=1, so the filled last block must be Placebo, matching the headings and contradicting the caption sentences. No footnote or appendix resolves the swap; a reader following the caption reverses bootstrap and placebo attributions throughout (e.g. Education DID 0.30 in the first block and 0.94 in the last).
  - **Anchor (Table 4 caption, first sentence on column order, `table`, `parsed/paper.md`):**
    > The first three columns show coverage of confidence intervals obtained via the Placebo method.
  - **Anchor (Table 4 caption, sentence on the last column block, `table`, `parsed/paper.md`):**
    > The last set of columns show coverage from the clustered bootstrap.
  - **Anchor (Table 4 printed column headings, `table`, `parsed/paper.md`):**
    > |  | Bootstrap |  |  | Jackknife |  |  | Placebo |  |  |
  - **Anchor (Table 4 caption, note on unreported methods for a single treated unit, `table`, `parsed/paper.md`):**
    > We do not report jackknife and bootstrap coverage rates for $N_\ttt = 1$ because the estimators are not well-defined.
  - **Anchor (Table 4, single-treated-unit row (only the last block filled), `table`, `parsed/paper.md`):**
    > | $N_{tr} = 1$ | --- | --- | --- | --- | --- | --- | 0.97 | 0.95 | 0.96 |

### [HIGH] Blanket 'close to nominal' SDID coverage claim contradicted by several Table 4 settings (`tkt_dce208162579`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The text states that SDID bootstrap intervals yield nearly nominal 95% coverage and that placebo and jackknife variance estimates also deliver results close to the nominal level. Table 4 (400 replications per cell) reports SDID jackknife coverage of 0.86 and placebo coverage of 0.88 for the unemployment-rate outcome, jackknife coverage of 0.89 for hours, and placebo coverage of 0.99 for the Penn World Table education setting. With 400 replications the Monte Carlo standard error at 95% is about 0.011, so these entries are many standard errors from nominal and remain significant after a Bonferroni adjustment across the 38 reported SDID cells, even when the replication count most favourable to the paper within rounding is used. The blanket sentence needs the same setting-specific qualification the paper gives for DID and SC in high-bias settings.

**Evidence Anchors:**
- **Location:** Large-Sample Inference, discussion of Table 4 (`text`, file `parsed/paper.md`)
> In the case of the SDID estimation, the bootstrap estimator performs particularly well, yielding nearly nominal $95%$ coverage,
- **Location:** Large-Sample Inference, discussion of Table 4 (`text`, file `parsed/paper.md`)
> while both placebo and jackknife variance estimates also deliver results that are close to the nominal $95%$ level.
- **Location:** Table 4 caption, replication count (`table`, file `parsed/paper.md`)
> All results are based on 400 simulation replications.
- **Location:** Table 4, Hours row (SDID jackknife 0.89) (`table`, file `parsed/paper.md`)
> | Hours | 0.92 | 0.96 | 0.94 | 0.89 | --- | 0.95 | 0.91 | 0.89 | 0.96 |
- **Location:** Table 4, Urate row (SDID jackknife 0.86, placebo 0.88) (`table`, file `parsed/paper.md`)
> | Urate | 0.91 | 0.90 | 0.57 | 0.86 | --- | 0.64 | 0.88 | 0.89 | 0.62 |

**Math / Logic Trace:**

At nominal 0.95 with n=400, the standard error is sqrt(0.95*0.05/400)=0.0109. Reported 0.86 (jackknife, Urate) is 8.3 standard errors below nominal; even taking the count closest to 0.95 compatible with two-decimal rounding (345/400=0.8625) the two-sided binomial p-value is 1.8e-11. Urate placebo 0.88 (favourable count 353/400) gives p=9.9e-8, Hours jackknife 0.89 (357/400) gives p=3.0e-6, and Education placebo 0.99 (favourable count 394/400) gives p=3.4e-4. All are below the Bonferroni threshold 0.05/38=0.00132 for the 38 SDID cells (12 fully reported rows x 3 methods + 2 placebo-only rows). The script reproduces these favourable-count tests.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The text states that SDID bootstrap intervals yield nearly nominal 95% coverage and that placebo and jackknife variance estimates also deliver results close to the nominal level. Table 4 (400 replications per cell) reports SDID jackknife coverage of 0.86 and placebo coverage of 0.88 for the unemployment-rate outcome, jackknife coverage of 0.89 for hours, and placebo coverage of 0.99 for the Penn World Table education setting. With 400 replications the Monte Carlo standard error at 95% is about 0.011, so these entries are many standard errors from nominal and remain significant after a Bonferroni adjustment across the 38 reported SDID cells, even when the replication count most favourable to the paper within rounding is used. The blanket sentence needs the same setting-specific qualification the paper gives for DID and SC in high-bias settings.
  - **Anchor (Large-Sample Inference, discussion of Table 4, `text`, `parsed/paper.md`):**
    > In the case of the SDID estimation, the bootstrap estimator performs particularly well, yielding nearly nominal $95%$ coverage,
  - **Anchor (Large-Sample Inference, discussion of Table 4, `text`, `parsed/paper.md`):**
    > while both placebo and jackknife variance estimates also deliver results that are close to the nominal $95%$ level.
  - **Anchor (Table 4 caption, replication count, `table`, `parsed/paper.md`):**
    > All results are based on 400 simulation replications.
  - **Anchor (Table 4, Hours row (SDID jackknife 0.89), `table`, `parsed/paper.md`):**
    > | Hours | 0.92 | 0.96 | 0.94 | 0.89 | --- | 0.95 | 0.91 | 0.89 | 0.96 |
  - **Anchor (Table 4, Urate row (SDID jackknife 0.86, placebo 0.88), `table`, `parsed/paper.md`):**
    > | Urate | 0.91 | 0.90 | 0.57 | 0.86 | --- | 0.64 | 0.88 | 0.89 | 0.62 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed the binomial tests from the reviewer's hardcoded Table 4 cells (400 replications, nominal 0.95). Even using the rounding-compatible count closest to nominal, SDID Urate jackknife 0.86 (p about 5e-11), Urate placebo 0.88 (p about 1e-7), Hours jackknife 0.89 (p about 3e-6) and Penn World Table Education placebo 0.99 (p about 1.2e-4) are all below the Bonferroni threshold 0.05/38=0.00132 for the 38 reported SDID cells. The text's blanket statements that bootstrap yields nearly nominal coverage and that placebo/jackknife are close to nominal, with only a Gaussian/homoskedastic caveat for the placebo estimator, contain no setting-specific qualification for these cells. The flaw is therefore confirmed as an overstatement, not a rounding artifact.
  - **Anchor (Large-Sample Inference, discussion of Table 4 (bootstrap claim), `text`, `parsed/paper.md`):**
    > In the case of the SDID estimation, the bootstrap estimator performs particularly well, yielding nearly nominal $95%$ coverage,
  - **Anchor (Large-Sample Inference, discussion of Table 4 (placebo/jackknife claim), `text`, `parsed/paper.md`):**
    > while both placebo and jackknife variance estimates also deliver results that are close to the nominal $95%$ level.
  - **Anchor (Table 4 caption, replication count, `table`, `parsed/paper.md`):**
    > All results are based on 400 simulation replications.
  - **Anchor (Table 4, Hours row (SDID jackknife 0.89, placebo 0.91), `table`, `parsed/paper.md`):**
    > | Hours | 0.92 | 0.96 | 0.94 | 0.89 | --- | 0.95 | 0.91 | 0.89 | 0.96 |
  - **Anchor (Table 4, Urate row (SDID jackknife 0.86, placebo 0.88), `table`, `parsed/paper.md`):**
    > | Urate | 0.91 | 0.90 | 0.57 | 0.86 | --- | 0.64 | 0.88 | 0.89 | 0.62 |
  - **Anchor (Table 4, Education row (SDID placebo 0.99 in the last block), `table`, `parsed/paper.md`):**
    > | Education | 0.95 | 0.95 | 0.30 | 0.95 | --- | 0.34 | 0.99 | 0.90 | 0.94 |

### [HIGH] Implemented regularization does not meet the main theorem's growth condition (`tkt_7b80a18c7c7f`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The main asymptotic-normality theorem assumes the regularization parameter grows so fast that (treated units x post periods)^{1/2} times log(control units) is little-o of zeta squared. The implemented estimator instead sets zeta equal to (treated units x post periods)^{1/4} times sigma-hat, the estimated scale of a typical one-period change. Substituting the implemented choice, the theorem's required ratio becomes sigma-hat squared divided by log(control units). Once the noise scale is normalized, sigma-hat is of constant order under the theorem's bounded-eigenvalue error assumption, so this ratio tends to zero rather than diverging: the implemented formula omits the required log factor. This does not show the implemented estimator performs badly (it may be justified by a sharper spectral argument alluded to in the proof appendix), but the theorem as stated covers a different, larger penalty sequence than the one used in Algorithm 1 and in the empirical work.

**Evidence Anchors:**
- **Location:** Asymptotic Properties, main theorem hypothesis on the regularization parameter (first factor) (`text`, file `parsed/paper.md`)
> $(N_{\ttt}T_{\post})^{1/2}
- **Location:** Asymptotic Properties, main theorem hypothesis on the regularization parameter (growth condition) (`text`, file `parsed/paper.md`)
> \log(N_\ccc) = o(\zeta^2)$.
- **Location:** Implementing SDID, implemented choice of the regularization parameter (`text`, file `parsed/paper.md`)
> &\zeta= (N_\ttt T_\post)^{1/4} \ \hat \sigma
- **Location:** Algorithm 1 (SDID implementation steps) (`text`, file `parsed/paper.md`)
> Compute regularization parameter $\zeta$ using \eqref{eq:zeta_calif}\;
- **Location:** Implementing SDID, interpretation of sigma-hat as a one-period change scale (`text`, file `parsed/paper.md`)
> to match the size of a typical one-period outcome change

**Math / Logic Trace:**

Theorem: (N_tr*T_post)^{1/2} log(N_c) = o(zeta^2), i.e. zeta^2 / [(N_tr*T_post)^{1/2} log(N_c)] -> infinity. Implementation: zeta = (N_tr*T_post)^{1/4} sigma_hat, so zeta^2 = (N_tr*T_post)^{1/2} sigma_hat^2 and the ratio collapses to sigma_hat^2 / log(N_c). After normalizing the error scale (the theorem's eigenvalues are bounded and bounded away from zero, and sigma-hat estimates the one-period change scale, Var of a one-period error difference lies between twice the smallest and twice the largest eigenvalue), sigma_hat^2 is O_p(1), hence the ratio -> 0, the opposite direction from the hypothesis. The script evaluates sigma_hat^2/log(N_c) with the iid-error limit sigma_hat^2=2 at growing log(N_c).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The main asymptotic-normality theorem assumes the regularization parameter grows so fast that (treated units x post periods)^{1/2} times log(control units) is little-o of zeta squared. The implemented estimator instead sets zeta equal to (treated units x post periods)^{1/4} times sigma-hat, the estimated scale of a typical one-period change. Substituting the implemented choice, the theorem's required ratio becomes sigma-hat squared divided by log(control units). Once the noise scale is normalized, sigma-hat is of constant order under the theorem's bounded-eigenvalue error assumption, so this ratio tends to zero rather than diverging: the implemented formula omits the required log factor. This does not show the implemented estimator performs badly (it may be justified by a sharper spectral argument alluded to in the proof appendix), but the theorem as stated covers a different, larger penalty sequence than the one used in Algorithm 1 and in the empirical work.
  - **Anchor (Asymptotic Properties, main theorem hypothesis on the regularization parameter (first factor), `text`, `parsed/paper.md`):**
    > $(N_{\ttt}T_{\post})^{1/2}
  - **Anchor (Asymptotic Properties, main theorem hypothesis on the regularization parameter (growth condition), `text`, `parsed/paper.md`):**
    > \log(N_\ccc) = o(\zeta^2)$.
  - **Anchor (Implementing SDID, implemented choice of the regularization parameter, `text`, `parsed/paper.md`):**
    > &\zeta= (N_\ttt T_\post)^{1/4} \ \hat \sigma
  - **Anchor (Algorithm 1 (SDID implementation steps), `text`, `parsed/paper.md`):**
    > Compute regularization parameter $\zeta$ using \eqref{eq:zeta_calif}\;
  - **Anchor (Implementing SDID, interpretation of sigma-hat as a one-period change scale, `text`, `parsed/paper.md`):**
    > to match the size of a typical one-period outcome change
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified the algebra against the main theorem, the implemented choice in Algorithm 1, and the appendix restatements. The theorem needs (N_tr*T_post)^{1/2} log(N_c) to be o(zeta^2), i.e. zeta^2/[(N_tr*T_post)^{1/2} log(N_c)] to diverge. Substituting the implemented zeta=(N_tr*T_post)^{1/4} sigma-hat collapses that ratio to sigma-hat^2/log(N_c). With the error scale normalised as in the proof (eigenvalues bounded and bounded away from zero; the corollary proof takes sigma=1 after absorbing bounded powers of Sigma), sigma-hat^2 is O_p(1), so the ratio tends to 0 (e.g. 2/log(40)=0.54 and falling) rather than diverging. I checked the appendix defense: it says refinements from a nontrivial spectral gap will not be explored, notes only that this might justify weak regularization in gap models, and then restates the lower bound zeta >> m1^{1/2} log^{1/2}. That caveat is not part of the main theorem's assumptions and does not make the implemented formula satisfy the stated theorem. The scoped claim stands: as stated, the theorem covers a larger penalty sequence than Algorithm 1 implements.
  - **Anchor (Asymptotic Properties, main theorem hypothesis on zeta (first factor), `text`, `parsed/paper.md`):**
    > $(N_{\ttt}T_{\post})^{1/2}
  - **Anchor (Asymptotic Properties, main theorem growth condition on zeta, `text`, `parsed/paper.md`):**
    > \log(N_\ccc) = o(\zeta^2)$.
  - **Anchor (Implementing SDID, implemented choice of zeta, `text`, `parsed/paper.md`):**
    > &\zeta= (N_\ttt T_\post)^{1/4} \ \hat \sigma
  - **Anchor (Algorithm 1, step computing zeta from the implemented formula, `text`, `parsed/paper.md`):**
    > Compute regularization parameter $\zeta$ using \eqref{eq:zeta_calif}\;
  - **Anchor (Implementing SDID, interpretation of sigma-hat, `text`, `parsed/paper.md`):**
    > to match the size of a typical one-period outcome change
  - **Anchor (Appendix proof of corollary, spectral-gap refinement not explored, `appendix`, `parsed/paper.md`):**
    > To avoid complicating the statement of our result, we will not explore refinements made possible by a nontrivially large gap in the spectrum of $L_{::}^c$,
  - **Anchor (Appendix proof of corollary, restated lower bound on zeta, `appendix`, `parsed/paper.md`):**
    > We conclude by observing that the lower bound on $\zeta$ above simplifies to $\zeta \gg m_1^{1/2} \ell^{1/2}$ under our stated assumptions.

### [MEDIUM] Oracle time-weight characterization uses Sigma-squared instead of Sigma and drops the control-unit count (`tkt_2976cbc56387`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The time-weight loss sums squared deviations over all control units, so its expectation contains a noise term equal to the number of control units times lambda' Sigma lambda for the signed pre/post weight vector. The simplified characterization printed for the oracle time weights instead adds the squared norm of tilde-Sigma times lambda, which equals lambda' Sigma squared lambda, with no control-unit factor. In a one-pre/one-post-period example with Sigma=[[2,0.5],[0.5,1]] and 40 control units, the printed form is minimized at a pre-weight of 0.353 whereas the correct expected loss is minimized at the stated shrinkage target psi=0.25, and the printed noise value at zero is 1.25 versus the correct total of 40. The appendix's condensed-form oracle weights use the correct control-count times Sigma^{1/2} form, so the error is localized to the main-text characterization rather than the proof setup.

**Evidence Anchors:**
- **Location:** Implementing SDID, definition of the time-weight loss (sum over control units) (`text`, file `parsed/paper.md`)
> \ell_{time}(\lambda_0, \lambda) = \sum_{i=1}^{N_\ccc}
- **Location:** Oracle and Adaptive Synthetic Control Weights, printed oracle time-weight characterization (`text`, file `parsed/paper.md`)
> + \Norm{\tilde\Sigma \lambda}_2^2,
- **Location:** Oracle and Adaptive Synthetic Control Weights, definition of the tilde-Sigma matrix (`text`, file `parsed/paper.md`)
> \tilde\Sigma=\begin{pmatrix}\ \Sigma_{\pre,\pre} & -\Sigma_{\pre,\post}
- **Location:** Formal Results appendix, condensed-form oracle time weights (correct form used in the proof) (`text`, file `parsed/paper.md`)
> &\slambda_0, \slambda = \argmin_{\lambda_0, \lambda \in \R \times \Lambda} \norm{\lambda_0 + L_{::}\lambda - L_{:T}}^2 + N_0 \norm{\Sigma_{::}^{1/2}(\lambda - \psi)}^2.

**Math / Logic Trace:**

For one control unit the noise part of the time loss is eps_i,pre lambda_pre - eps_i,post lambda_post = eps_i . [lambda_pre; -lambda_post], with expectation lambda*' Sigma lambda*; summing over N_c independent control units gives N_c lambda*' Sigma lambda*. The printed term is ||tildeSigma lambda||^2 with tildeSigma = D Sigma D (D=diag(I,-I)), which equals lambda*' Sigma^2 lambda* and has no N_c factor. Numerically (Sigma=[[2,0.5],[0.5,1]], lambda_post=1, N_c=40): printed term at pre-weight 0 is 1.25, correct expected total is 40; printed minimizer 0.353 vs correct psi = Sigma_pre,pre^{-1} Sigma_pre,post lambda_post = 0.25. The script reproduces both values.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The time-weight loss sums squared deviations over all control units, so its expectation contains a noise term equal to the number of control units times lambda' Sigma lambda for the signed pre/post weight vector. The simplified characterization printed for the oracle time weights instead adds the squared norm of tilde-Sigma times lambda, which equals lambda' Sigma squared lambda, with no control-unit factor. In a one-pre/one-post-period example with Sigma=[[2,0.5],[0.5,1]] and 40 control units, the printed form is minimized at a pre-weight of 0.353 whereas the correct expected loss is minimized at the stated shrinkage target psi=0.25, and the printed noise value at zero is 1.25 versus the correct total of 40. The appendix's condensed-form oracle weights use the correct control-count times Sigma^{1/2} form, so the error is localized to the main-text characterization rather than the proof setup.
  - **Anchor (Implementing SDID, definition of the time-weight loss (sum over control units), `text`, `parsed/paper.md`):**
    > \ell_{time}(\lambda_0, \lambda) = \sum_{i=1}^{N_\ccc}
  - **Anchor (Oracle and Adaptive Synthetic Control Weights, printed oracle time-weight characterization, `text`, `parsed/paper.md`):**
    > + \Norm{\tilde\Sigma \lambda}_2^2,
  - **Anchor (Oracle and Adaptive Synthetic Control Weights, definition of the tilde-Sigma matrix, `text`, `parsed/paper.md`):**
    > \tilde\Sigma=\begin{pmatrix}\ \Sigma_{\pre,\pre} & -\Sigma_{\pre,\post}
  - **Anchor (Formal Results appendix, condensed-form oracle time weights (correct form used in the proof), `text`, `parsed/paper.md`):**
    > &\slambda_0, \slambda = \argmin_{\lambda_0, \lambda \in \R \times \Lambda} \norm{\lambda_0 + L_{::}\lambda - L_{:T}}^2 + N_0 \norm{\Sigma_{::}^{1/2}(\lambda - \psi)}^2.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed the one-pre/one-post example. The time-weight loss sums over all N_c control units, so its expected noise term is N_c times lambda-star' Sigma lambda-star for the signed vector [lambda_pre;-lambda_post]. The main-text printed term ||tildeSigma lambda||^2 equals lambda-star' Sigma^2 lambda-star with no N_c factor because tildeSigma=D Sigma D. With Sigma=[[2,0.5],[0.5,1]] and N_c=40: printed term at pre-weight 0 is 1.25 versus correct expected total 40; printed minimiser 0.353 versus correct shrinkage target psi=0.25. The appendix condensed-form oracle time weights use the correct N_0*||Sigma^{1/2}(lambda-psi)||^2 form, confirming this is a localised main-text mischaracterisation and not a defence of the printed formula.
  - **Anchor (Implementing SDID, definition of the time-weight loss (sum over control units), `text`, `parsed/paper.md`):**
    > \ell_{time}(\lambda_0, \lambda) = \sum_{i=1}^{N_\ccc}
  - **Anchor (Oracle and Adaptive Synthetic Control Weights, printed oracle time-weight characterisation, `text`, `parsed/paper.md`):**
    > + \Norm{\tilde\Sigma \lambda}_2^2,
  - **Anchor (Oracle and Adaptive Synthetic Control Weights, definition of tildeSigma, `text`, `parsed/paper.md`):**
    > \tilde\Sigma=\begin{pmatrix}\ \Sigma_{\pre,\pre} & -\Sigma_{\pre,\post}
  - **Anchor (Formal Results appendix, condensed-form oracle time weights (correct form used in the proof), `appendix`, `parsed/paper.md`):**
    > &\slambda_0, \slambda = \argmin_{\lambda_0, \lambda \in \R \times \Lambda} \norm{\lambda_0 + L_{::}\lambda - L_{:T}}^2 + N_0 \norm{\Sigma_{::}^{1/2}(\lambda - \psi)}^2.

### [MEDIUM] Broad claim of excellent bias and RMSE across outcomes contradicted by Hours and U-rate rows (`tkt_b34e08196b2e`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The text says the new method (SDID) has excellent performance on both bias and root-mean-squared error and that this holds when the outcome is changed from log wages to hours and the unemployment rate. Its own Table 2 does not show that for those two outcomes. For Hours, matrix completion has the lowest error (0.185 versus SDID 0.190) and SDID has the largest bias in absolute value of the five methods (0.111, versus 0.049 for synthetic control). For the unemployment rate, synthetic control has the lowest error (0.184 versus SDID 0.191) and two other methods have smaller bias than SDID. Even in the baseline wage row, SDID does not have the smallest bias (0.010 versus 0.007 for the fixed-effects synthetic control variant). The baseline and Penn World Table rankings are not overturned by this, but the claim that excellent bias and error performance carries over across the outcome choices is overstated.

**Evidence Anchors:**
- **Location:** Placebo Studies, Simulation Results (`text`, file `parsed/paper.md`)
> we find that SDID has excellent performance relative to the benchmarks ---both in terms of bias
- **Location:** Placebo Studies, Simulation Results (`text`, file `parsed/paper.md`)
> the outcome (from average of log wages to average hours and unemployment rate)
- **Location:** Table 2, Baseline row (`table`, file `parsed/paper.md`)
> | Baseline | 0.992 | 0.100 | 0.098 | (.01,-.06) | \bf 0.028 | 0.037 | 0.049 | 0.035 | 0.032 | 0.010 | 0.020 | 0.021 | 0.015 | 0.007 |
- **Location:** Table 2, Hours row (`table`, file `parsed/paper.md`)
> | Hours | 0.789 | 0.402 | 0.575 | (.06, .00) | 0.190 | 0.203 | 0.206 | \bf 0.185 | 0.197 | 0.111 | -0.049 | 0.085 | 0.100 | 0.099 |
- **Location:** Table 2, U-rate row (`table`, file `parsed/paper.md`)
> | U-rate | 0.752 | 0.441 | 0.593 | (-.02, -.01) | 0.191 | \bf 0.184 | 0.353 | 0.247 | 0.187 | 0.100 | 0.080 | 0.304 | 0.187 | 0.078 |

**Math / Logic Trace:**

Verification script hardcodes the Table 2 Baseline, Hours and U-rate RMSE/bias rows (order SDID, SC, DID, MC, DIFP) and computes the argmin of RMSE and of |bias| in each row. Baseline: lowest RMSE is SDID 0.028 but smallest |bias| is DIFP 0.007, not SDID 0.010. Hours: lowest RMSE is MC 0.185 (SDID 0.190) and SDID bias 0.111 ranks 5th of 5 by |bias| (SC -0.049 is smallest). U-rate: lowest RMSE is SC 0.184 (SDID 0.191) and smallest |bias| is DIFP 0.078 (SDID 0.100, rank 3 of 5). Hence the sentence claiming excellent performance in both bias and RMSE across designs varying the outcome is contradicted for the two alternative-outcome rows of Table 2.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The text says the new method (SDID) has excellent performance on both bias and root-mean-squared error and that this holds when the outcome is changed from log wages to hours and the unemployment rate. Its own Table 2 does not show that for those two outcomes. For Hours, matrix completion has the lowest error (0.185 versus SDID 0.190) and SDID has the largest bias in absolute value of the five methods (0.111, versus 0.049 for synthetic control). For the unemployment rate, synthetic control has the lowest error (0.184 versus SDID 0.191) and two other methods have smaller bias than SDID. Even in the baseline wage row, SDID does not have the smallest bias (0.010 versus 0.007 for the fixed-effects synthetic control variant). The baseline and Penn World Table rankings are not overturned by this, but the claim that excellent bias and error performance carries over across the outcome choices is overstated.
  - **Anchor (Placebo Studies, Simulation Results, `text`, `parsed/paper.md`):**
    > we find that SDID has excellent performance relative to the benchmarks ---both in terms of bias
  - **Anchor (Placebo Studies, Simulation Results, `text`, `parsed/paper.md`):**
    > the outcome (from average of log wages to average hours and unemployment rate)
  - **Anchor (Table 2, Baseline row, `table`, `parsed/paper.md`):**
    > | Baseline | 0.992 | 0.100 | 0.098 | (.01,-.06) | \bf 0.028 | 0.037 | 0.049 | 0.035 | 0.032 | 0.010 | 0.020 | 0.021 | 0.015 | 0.007 |
  - **Anchor (Table 2, Hours row, `table`, `parsed/paper.md`):**
    > | Hours | 0.789 | 0.402 | 0.575 | (.06, .00) | 0.190 | 0.203 | 0.206 | \bf 0.185 | 0.197 | 0.111 | -0.049 | 0.085 | 0.100 | 0.099 |
  - **Anchor (Table 2, U-rate row, `table`, `parsed/paper.md`):**
    > | U-rate | 0.752 | 0.441 | 0.593 | (-.02, -.01) | 0.191 | \bf 0.184 | 0.353 | 0.247 | 0.187 | 0.100 | 0.080 | 0.304 | 0.187 | 0.078 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified narrowly. The Simulation Results text says SDID has excellent performance in both bias and root-mean-squared error, and that this holds when the outcome is varied from log wages to hours and the unemployment rate. Table 2 contradicts the across-outcome version of that claim: for Hours, matrix completion has the lowest RMSE (0.185 vs SDID 0.190) and SDID's bias of 0.111 is the largest in absolute value of the five methods (SC is 0.049); for U-rate, SC has the lowest RMSE (0.184 vs SDID 0.191) and SDID's bias of 0.100 exceeds SC (0.080) and DIFP (0.078). Even in Baseline, SDID's bias (0.010) is not the smallest (DIFP 0.007), although its RMSE is best there. The Hours/U-rate RMSE gaps are small, so SDID is near-best on RMSE and the baseline/Penn World Table rankings are not overturned; the flaw is the unqualified claim of excellent bias and RMSE performance across outcomes. The following paragraphs acknowledge exceptions for dropped-component designs but do not qualify these two outcome rows.
  - **Anchor (Placebo Studies, Simulation Results, `text`, `parsed/paper.md`):**
    > we find that SDID has excellent performance relative to the benchmarks ---both in terms of bias
  - **Anchor (Placebo Studies, Simulation Results, `text`, `parsed/paper.md`):**
    > the outcome (from average of log wages to average hours and unemployment rate)
  - **Anchor (Table 2, Baseline row, `table`, `parsed/paper.md`):**
    > | Baseline | 0.992 | 0.100 | 0.098 | (.01,-.06) | \bf 0.028 | 0.037 | 0.049 | 0.035 | 0.032 | 0.010 | 0.020 | 0.021 | 0.015 | 0.007 |
  - **Anchor (Table 2, Hours row, `table`, `parsed/paper.md`):**
    > | Hours | 0.789 | 0.402 | 0.575 | (.06, .00) | 0.190 | 0.203 | 0.206 | \bf 0.185 | 0.197 | 0.111 | -0.049 | 0.085 | 0.100 | 0.099 |
  - **Anchor (Table 2, U-rate row, `table`, `parsed/paper.md`):**
    > | U-rate | 0.752 | 0.441 | 0.593 | (-.02, -.01) | 0.191 | \bf 0.184 | 0.353 | 0.247 | 0.187 | 0.100 | 0.080 | 0.304 | 0.187 | 0.078 |

### [LOW] Jackknife Algorithm 3 uses the left-out unit's treatment status, leaving tau unidentified as printed (`tkt_9c365c2088f8`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Algorithm 3 defines each leave-one-out estimate by minimizing a sum over the remaining units j and periods t, but the treatment term is written with the left-out unit's index i instead of the summed unit j. For a fixed left-out unit that term depends only on the period: it is the post-period indicator when the left-out unit is treated (exactly spanned by the post-period time effects, so tau is not separately identified) and identically zero when the left-out unit is a control (so tau drops out of the objective entirely). The main regression pairs each unit's outcome with its own treatment status, so the intended regressor is W_jt, and the jackknife proof's leave-one-out formulas use the corresponding unit-specific quantities; as a printed algorithm, however, the steps do not compute the claimed estimates.

**Evidence Anchors:**
- **Location:** Large-Sample Inference, Algorithm 3 (jackknife variance estimation), leave-one-out objective (`text`, file `parsed/paper.md`)
> $\hat \tau^{(-i)}:\argmin_{\tau, \{\alpha_j,\beta_t\}_{j \ne i, t}}\sum_{j\ne i,t}\left(\mathbf{Y}_{jt} - \alpha_j - \beta_t - \tau \mathbf{W}_{it}\right)^2\hat\omega_j\hat \lambda_t$
- **Location:** Implementing SDID, main SDID regression (each unit paired with its own treatment status) (`text`, file `parsed/paper.md`)
> \argmin_{\tau,\mu,\alpha,\beta} \cb{ \sumit \Bigl( Y_{it}-\mu-\alpha_i-\beta_t-W_{it}\tau\Bigr)^2\homega_i^\sdid\hlambda_t^\sdid};

**Math / Logic Trace:**

In the printed objective the sum runs over j != i and t while tau multiplies W_it. Fixing the left-out i, W_it is a function of t only. Design check with 3 remaining units (2 control, 1 treated) and 4 periods (post = last 2): columns are unit effects, period effects, and the tau column. With the printed regressor the tau column lies in the span of the period-effect columns for a treated left-out unit and is the zero column for a control left-out unit, so adding it does not increase rank; with the intended W_jt (treated-unit x post interaction) rank increases by one. The argmin over tau is therefore not uniquely defined as printed in either case. The script builds both designs and prints the ranks.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Algorithm 3 defines each leave-one-out estimate by minimizing a sum over the remaining units j and periods t, but the treatment term is written with the left-out unit's index i instead of the summed unit j. For a fixed left-out unit that term depends only on the period: it is the post-period indicator when the left-out unit is treated (exactly spanned by the post-period time effects, so tau is not separately identified) and identically zero when the left-out unit is a control (so tau drops out of the objective entirely). The main regression pairs each unit's outcome with its own treatment status, so the intended regressor is W_jt, and the jackknife proof's leave-one-out formulas use the corresponding unit-specific quantities; as a printed algorithm, however, the steps do not compute the claimed estimates.
  - **Anchor (Large-Sample Inference, Algorithm 3 (jackknife variance estimation), leave-one-out objective, `text`, `parsed/paper.md`):**
    > $\hat \tau^{(-i)}:\argmin_{\tau, \{\alpha_j,\beta_t\}_{j \ne i, t}}\sum_{j\ne i,t}\left(\mathbf{Y}_{jt} - \alpha_j - \beta_t - \tau \mathbf{W}_{it}\right)^2\hat\omega_j\hat \lambda_t$
  - **Anchor (Implementing SDID, main SDID regression (each unit paired with its own treatment status), `text`, `parsed/paper.md`):**
    > \argmin_{\tau,\mu,\alpha,\beta} \cb{ \sumit \Bigl( Y_{it}-\mu-\alpha_i-\beta_t-W_{it}\tau\Bigr)^2\homega_i^\sdid\hlambda_t^\sdid};
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently rebuilt the small design matrices. Algorithm 3 sums over remaining units j while multiplying tau by W_it for the fixed left-out unit i. For a treated left-out unit that column is the post indicator, spanned by the post-period time effects; for a control left-out unit it is identically zero. In a 3-unit/4-period design the printed tau column adds no rank (rank stays 6) in either case, whereas the intended W_jt interaction raises rank to 7. The main SDID regression and the jackknife proof's leave-one-out Delta_i formulas use the intended unit-specific regressor, which confirms the printed algorithm is erroneous as written (a minor, localised flaw) rather than defining the claimed leave-one-out estimates.
  - **Anchor (Large-Sample Inference, Algorithm 3 (jackknife), leave-one-out objective as printed, `text`, `parsed/paper.md`):**
    > $\hat \tau^{(-i)}:\argmin_{\tau, \{\alpha_j,\beta_t\}_{j \ne i, t}}\sum_{j\ne i,t}\left(\mathbf{Y}_{jt} - \alpha_j - \beta_t - \tau \mathbf{W}_{it}\right)^2\hat\omega_j\hat \lambda_t$
  - **Anchor (Algorithm 1 / main SDID regression (each unit paired with its own treatment status), `text`, `parsed/paper.md`):**
    > \argmin_{\tau,\mu,\alpha,\beta} \cb{ \sumit \Bigl( Y_{it}-\mu-\alpha_i-\beta_t-W_{it}\tau\Bigr)^2\homega_i^\sdid\hlambda_t^\sdid};
  - **Anchor (Appendix proof of jackknife theorem, unit-specific leave-one-out formula (intended quantity), `appendix`, `parsed/paper.md`):**
    > \hmu_{\ttt} - \frac{\sum_{k \le N_{\ccc}, k \neq i} \homega_k \Delta_k}{1-\homega_i}

### [LOW] Stated CPS and Penn World Table year ranges contain one more year than the stated panel lengths (`tkt_c81c18c530cd`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The CPS simulation is described as using years 1979 to 2019, which is 41 calendar years counted inclusively, but the panel is stated to have T=40 periods. The Penn World Table simulation is described as 48 consecutive years starting in 1959 and ending in 2007, which is 49 years counted inclusively. Inclusive counting is how the California application is counted elsewhere in the paper (1970 to 2000 is 31 years = 19 pre-treatment + 12 post-treatment), so one year in each simulation is apparently dropped, added, or mis-stated without explanation. The tables themselves use the stated T values consistently in their calculations, so this reporting inconsistency does not by itself overturn the rankings, but a reader cannot tell which endpoint year was actually used.

**Evidence Anchors:**
- **Location:** Current Population Survey Placebo Study, The Data Generating Process (`text`, file `parsed/paper.md`)
> for the years 1979 to 2019
- **Location:** Table 2 caption (`text`, file `parsed/paper.md`)
> The full dataset has $N=50$, $T=40$, and outcomes are normalized to have mean zero and unit variance.
- **Location:** Penn World Table Placebo Study (`text`, file `parsed/paper.md`)
> for $T = 48$ consecutive years, starting from 1959;
- **Location:** Penn World Table Placebo Study (`text`, file `parsed/paper.md`)
> we end the dataset in 2007 because we do not want the treatment period to coincide with the Great Recession.

**Math / Logic Trace:**

Inclusive year count = last - first + 1. CPS: 2019 - 1979 + 1 = 41, versus stated T=40 (excess 1); a 40-year panel starting in 1979 would end in 1979+40-1 = 2018. Penn World Table: 2007 - 1959 + 1 = 49, versus stated T=48 (excess 1); a 48-year panel starting in 1959 would end in 1959+48-1 = 2006. The verification script prints these three counts, including the California check 2000-1970+1 = 31 = 19+12, confirming inclusive counting is the paper's convention elsewhere.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The CPS simulation is described as using years 1979 to 2019, which is 41 calendar years counted inclusively, but the panel is stated to have T=40 periods. The Penn World Table simulation is described as 48 consecutive years starting in 1959 and ending in 2007, which is 49 years counted inclusively. Inclusive counting is how the California application is counted elsewhere in the paper (1970 to 2000 is 31 years = 19 pre-treatment + 12 post-treatment), so one year in each simulation is apparently dropped, added, or mis-stated without explanation. The tables themselves use the stated T values consistently in their calculations, so this reporting inconsistency does not by itself overturn the rankings, but a reader cannot tell which endpoint year was actually used.
  - **Anchor (Current Population Survey Placebo Study, The Data Generating Process, `text`, `parsed/paper.md`):**
    > for the years 1979 to 2019
  - **Anchor (Table 2 caption, `text`, `parsed/paper.md`):**
    > The full dataset has $N=50$, $T=40$, and outcomes are normalized to have mean zero and unit variance.
  - **Anchor (Penn World Table Placebo Study, `text`, `parsed/paper.md`):**
    > for $T = 48$ consecutive years, starting from 1959;
  - **Anchor (Penn World Table Placebo Study, `text`, `parsed/paper.md`):**
    > we end the dataset in 2007 because we do not want the treatment period to coincide with the Great Recession.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified. Inclusive calendar counting gives 2019-1979+1=41 years for the CPS range stated as '1979 to 2019', against the Table 2 caption's T=40. For the Penn World Table, T=48 consecutive years starting in 1959 and ending in 2007 is 2007-1959+1=49 years, one more than 48. I searched the full text, footnotes, appendix and tables for an explanation (a dropped or added endpoint year); none is given (no 2018 CPS endpoint or 2006 Penn World Table endpoint is stated). Inclusive counting is the paper's convention elsewhere: California 1970 through 2000 with 19 pre-treatment and 12 post-treatment periods totals 31 years. This is a minor reporting inconsistency in which endpoint year was actually used; the tables consistently use the stated T values, so rankings are not by themselves overturned.
  - **Anchor (Current Population Survey Placebo Study, The Data Generating Process, `text`, `parsed/paper.md`):**
    > for the years 1979 to 2019
  - **Anchor (Table 2 caption, `text`, `parsed/paper.md`):**
    > The full dataset has $N=50$, $T=40$, and outcomes are normalized to have mean zero and unit variance.
  - **Anchor (Penn World Table Placebo Study, `text`, `parsed/paper.md`):**
    > for $T = 48$ consecutive years, starting from 1959;
  - **Anchor (Penn World Table Placebo Study, `text`, `parsed/paper.md`):**
    > we end the dataset in 2007 because we do not want the treatment period to coincide with the Great Recession.
  - **Anchor (An Application, California smoking cessation program, `text`, `parsed/paper.md`):**
    > We consider observations for 39 states (including California) from 1970 through 2000.
  - **Anchor (An Application, California smoking cessation program, `text`, `parsed/paper.md`):**
    > $T_\pre=19$ pre-treatment periods, $T_\post=T-T_\pre=12$ post-treatment periods

### [LOW] Cap on treated units transforms the calibrated assignment probabilities; Penn World Table assignment indicators are never defined (`tkt_93c32834f89d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The main text describes treatment assignment as independent Bernoulli draws with probabilities from a logistic model calibrated to state laws, but a footnote then caps the number of treated units at 10 by randomly subsampling from those drawn. Counting Table 5, the laws are present in 7 of 50 states (minimum wage), 24 of 50 (unrestricted open carry) and 18 of 50 (abortion), so a cap of 10 (20 percent) sits well below the gun-law and abortion-law frequencies the assignment is meant to reflect. For those two laws the cap binds in the large majority of draws, the treated count is essentially fixed at 10, and the effective inclusion probabilities are the subsampled ones, not the logistic probabilities in the main equation; no treated-count or effective-probability summaries are reported. Separately, the Penn World Table assignment is said to be based on democracy and education indicators, but neither indicator is defined anywhere (no source, year, or threshold), and the appendix section on placebo-study details lists only the three CPS law indicators. Because every method in a given row faces the same assignment draws, this does not by itself overturn the within-row rankings, but the calibrated-assignment description and comparisons across assignment laws are not as stated or reproducible.

**Evidence Anchors:**
- **Location:** Current Population Survey Placebo Study, The Data Generating Process, assignment equation (`text`, file `parsed/paper.md`)
> D_i \,\big|\, \be_{i}, \alpha_i, \mathbf{M}_i \sim Bernoulli\p{\pi_i}, \ \ \ \
- **Location:** Current Population Survey Placebo Study, assignment footnote (`text`, file `parsed/paper.md`)
> we restrict the maximal number of treated units (either to $10$ or $1$)
- **Location:** Current Population Survey Placebo Study, assignment footnote (`text`, file `parsed/paper.md`)
> we choose the maximal allowed number of treated units from those selected in the first step uniformly at random.
- **Location:** Table 5, State Regulations, header row (`table`, file `parsed/paper.md`)
> | State | Minimum Wage | Unrestricted Open Carry | Abortion |
- **Location:** Penn World Table Placebo Study (`text`, file `parsed/paper.md`)
> based on predicting Penn World Table indicators of democracy and education respectively.
- **Location:** Placebo Study Details (appendix) (`text`, file `parsed/paper.md`)
> For the placebo studies we use three indicators $D_i$ to estimate the assignment model via

**Math / Logic Trace:**

Table 5 counts hardcoded in the script: Minimum Wage 7/50, Unrestricted Open Carry 24/50, Abortion 18/50; cap rate 10/50 = 0.20. Under the usual intercept-included logistic calibration the fitted probabilities sum to the indicator count k, so the pre-cap expected treated count is k. For open carry k=24 the maximum possible variance of the treated count given mean 24 is 50*0.48*0.52 = 12.48, and Cantelli's inequality bounds P(K<=10) <= 12.48/(12.48+14^2) = 0.0599, so the cap binds with probability at least 0.94 regardless of how heterogeneous the fitted probabilities are; the homogeneous-pi illustration gives 0.99996. For abortion k=18 the same bound gives P(K>10) >= 0.8475 (homogeneous illustration 0.9889). Minimum wage (k=7) is below the cap in expectation. The script prints these counts and bounds. The Penn World Table part follows by inspection: the appendix anchor states three indicators are used for the placebo studies and the following sentences define only minimum-wage, open-carry and abortion indicators, while the Penn World Table text invokes democracy and education indicators that are never defined.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The main text describes treatment assignment as independent Bernoulli draws with probabilities from a logistic model calibrated to state laws, but a footnote then caps the number of treated units at 10 by randomly subsampling from those drawn. Counting Table 5, the laws are present in 7 of 50 states (minimum wage), 24 of 50 (unrestricted open carry) and 18 of 50 (abortion), so a cap of 10 (20 percent) sits well below the gun-law and abortion-law frequencies the assignment is meant to reflect. For those two laws the cap binds in the large majority of draws, the treated count is essentially fixed at 10, and the effective inclusion probabilities are the subsampled ones, not the logistic probabilities in the main equation; no treated-count or effective-probability summaries are reported. Separately, the Penn World Table assignment is said to be based on democracy and education indicators, but neither indicator is defined anywhere (no source, year, or threshold), and the appendix section on placebo-study details lists only the three CPS law indicators. Because every method in a given row faces the same assignment draws, this does not by itself overturn the within-row rankings, but the calibrated-assignment description and comparisons across assignment laws are not as stated or reproducible.
  - **Anchor (Current Population Survey Placebo Study, The Data Generating Process, assignment equation, `text`, `parsed/paper.md`):**
    > D_i \,\big|\, \be_{i}, \alpha_i, \mathbf{M}_i \sim Bernoulli\p{\pi_i}, \ \ \ \
  - **Anchor (Current Population Survey Placebo Study, assignment footnote, `text`, `parsed/paper.md`):**
    > we restrict the maximal number of treated units (either to $10$ or $1$)
  - **Anchor (Current Population Survey Placebo Study, assignment footnote, `text`, `parsed/paper.md`):**
    > we choose the maximal allowed number of treated units from those selected in the first step uniformly at random.
  - **Anchor (Table 5, State Regulations, header row, `table`, `parsed/paper.md`):**
    > | State | Minimum Wage | Unrestricted Open Carry | Abortion |
  - **Anchor (Penn World Table Placebo Study, `text`, `parsed/paper.md`):**
    > based on predicting Penn World Table indicators of democracy and education respectively.
  - **Anchor (Placebo Study Details (appendix), `text`, `parsed/paper.md`):**
    > For the placebo studies we use three indicators $D_i$ to estimate the assignment model via
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified narrowly, crediting the authors' footnote disclosure. The main assignment equation presents independent Bernoulli(pi) draws, but the footnote then caps treated units at 10 (or 1) by uniformly subsampling from those first selected when the cap binds; whenever the cap binds, the actual marginal inclusion probabilities are the capped/subsampled ones, not pi, and the paper reports neither the effective probabilities nor the treated-count distribution. Table 5 prevalences (7/50 minimum wage, 24/50 unrestricted open carry, 18/50 abortion) against a cap of 10/50 make this central for the open-carry and abortion rows, so cross-law comparisons are not comparisons of the stated logistic probabilities alone. I do not rely on the reviewer's intercept-based probability bound, which the displayed no-intercept formula does not by itself establish; the transformation follows from the stated subsampling construction. Separately, the Penn World Table democracy and education assignment indicators are never defined (no source, year, or threshold) anywhere in the text or appendix, while the Placebo Study Details appendix defines only the three U.S. state-law indicators. Minor: within a row all methods face the same assignment draws, so within-row rankings are not by themselves overturned.
  - **Anchor (Current Population Survey Placebo Study, The Data Generating Process, assignment equation, `text`, `parsed/paper.md`):**
    > D_i \,\big|\, \be_{i}, \alpha_i, \mathbf{M}_i \sim Bernoulli\p{\pi_i}, \ \ \ \
  - **Anchor (Current Population Survey Placebo Study, assignment footnote, `text`, `parsed/paper.md`):**
    > we restrict the maximal number of treated units (either to $10$ or $1$)
  - **Anchor (Current Population Survey Placebo Study, assignment footnote, `text`, `parsed/paper.md`):**
    > we choose the maximal allowed number of treated units from those selected in the first step uniformly at random.
  - **Anchor (Table 5, State Regulations, header row, `table`, `parsed/paper.md`):**
    > | State | Minimum Wage | Unrestricted Open Carry | Abortion |
  - **Anchor (Penn World Table Placebo Study, `text`, `parsed/paper.md`):**
    > based on predicting Penn World Table indicators of democracy and education respectively.
  - **Anchor (Placebo Study Details (appendix), `text`, `parsed/paper.md`):**
    > For the placebo studies we use three indicators $D_i$ to estimate the assignment model via
  - **Anchor (Table 3 caption, `text`, `parsed/paper.md`):**
    > In the first two rows we consider treatment assignment distributions based on democracy status and education metrics,

### [LOW] Regularization table caption misstates its designs; duplicate 'Random' rows and undefined Resample rows (`tkt_5af7990e4314`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 6 is captioned as covering the simulation designs of the CPS and Penn World Table results tables, but two of its rows (Resample with N=200 and N=400) appear in neither of those tables; they appear only in the later coverage table, whose caption says rows were artificially added and the treated share set to 10 percent, without saying how the added rows were generated. Table 6 also contains two rows both labelled simply 'Random' that refer to different experiments (the CPS wage design, synthetic-control error 0.025, and the Penn World Table GDP design, 0.046), distinguished only by their position in the table. The unregularized values in Table 6 do match Tables 2 and 3 row-for-row for the designs that correspond, so the numbers are not in doubt, but a reader following the caption cannot map every row to its experiment or reproduce the Resample designs from the text.

**Evidence Anchors:**
- **Location:** Table 6 caption (`text`, file `parsed/paper.md`)
> ### table_6: Comparison of SC and DIFP estimators without regularization and with the regularization parameter used to compute SDID unit weights. Simulation designs correspond to those of Table \ref{table1} and \ref{table2}. All results are based on 1000 simulations.
- **Location:** Table 6, Resample N=200 row (`table`, file `parsed/paper.md`)
> | Resample, $N = 200$ | 0.017 | 0.016 | 0.018 | 0.018 |
- **Location:** Table 6, Resample N=400 row (`table`, file `parsed/paper.md`)
> | Resample, $N = 400$ | 0.014 | 0.011 | 0.015 | 0.012 |
- **Location:** Table 6, first Random row (`table`, file `parsed/paper.md`)
> | Random | 0.025 | 0.031 | 0.027 | 0.035 |
- **Location:** Table 6, second Random row (`table`, file `parsed/paper.md`)
> | Random | 0.046 | 0.047 | 0.045 | 0.046 |

**Math / Logic Trace:**

Verification script hardcodes Table 6 row labels in printed order and the Table 2/3 label set (with 'No Correlation' treated as Table 2's 'No Corr'). Set difference gives exactly ['Resample N=200', 'Resample N=400'], i.e. two Table 6 designs absent from Tables 2 and 3, contradicting the caption sentence anchored above. The script also counts two 'Random' rows in Table 6 and prints their differing values (SC 0.025/DIFP 0.027 for the CPS design versus SC 0.046/DIFP 0.045 for the Penn World Table design, matching Tables 2 and 3 respectively), showing the label alone does not identify the experiment.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 6 is captioned as covering the simulation designs of the CPS and Penn World Table results tables, but two of its rows (Resample with N=200 and N=400) appear in neither of those tables; they appear only in the later coverage table, whose caption says rows were artificially added and the treated share set to 10 percent, without saying how the added rows were generated. Table 6 also contains two rows both labelled simply 'Random' that refer to different experiments (the CPS wage design, synthetic-control error 0.025, and the Penn World Table GDP design, 0.046), distinguished only by their position in the table. The unregularized values in Table 6 do match Tables 2 and 3 row-for-row for the designs that correspond, so the numbers are not in doubt, but a reader following the caption cannot map every row to its experiment or reproduce the Resample designs from the text.
  - **Anchor (Table 6 caption, `text`, `parsed/paper.md`):**
    > ### table_6: Comparison of SC and DIFP estimators without regularization and with the regularization parameter used to compute SDID unit weights. Simulation designs correspond to those of Table \ref{table1} and \ref{table2}. All results are based on 1000 simulations.
  - **Anchor (Table 6, Resample N=200 row, `table`, `parsed/paper.md`):**
    > | Resample, $N = 200$ | 0.017 | 0.016 | 0.018 | 0.018 |
  - **Anchor (Table 6, Resample N=400 row, `table`, `parsed/paper.md`):**
    > | Resample, $N = 400$ | 0.014 | 0.011 | 0.015 | 0.012 |
  - **Anchor (Table 6, first Random row, `table`, `parsed/paper.md`):**
    > | Random | 0.025 | 0.031 | 0.027 | 0.035 |
  - **Anchor (Table 6, second Random row, `table`, `parsed/paper.md`):**
    > | Random | 0.046 | 0.047 | 0.045 | 0.046 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified narrowly. Table 6's caption says its simulation designs correspond to those of the CPS and Penn World Table results tables, yet its Resample N=200 and N=400 rows appear in neither of those tables; they appear only in the later coverage table. That coverage caption partially describes the Resample rows (panel artificially enlarged by adding rows, treated share set to 10 percent), but it does not explain how the added rows were generated, and Table 6's own caption does not point there. Table 6 also uses the identical row label 'Random' for two different experiments (CPS wage design, SC RMSE 0.025, and Penn World Table GDP design, SC RMSE 0.046), distinguished only by position in the table. The unregularized values do match Tables 2 and 3 row-for-row for corresponding designs, so this is a minor caption/labelling and reproducibility flaw, not evidence against the numbers.
  - **Anchor (Table 6 caption, `text`, `parsed/paper.md`):**
    > ### table_6: Comparison of SC and DIFP estimators without regularization and with the regularization parameter used to compute SDID unit weights. Simulation designs correspond to those of Table \ref{table1} and \ref{table2}. All results are based on 1000 simulations.
  - **Anchor (Table 6, Resample N=200 row, `table`, `parsed/paper.md`):**
    > | Resample, $N = 200$ | 0.017 | 0.016 | 0.018 | 0.018 |
  - **Anchor (Table 6, Resample N=400 row, `table`, `parsed/paper.md`):**
    > | Resample, $N = 400$ | 0.014 | 0.011 | 0.015 | 0.012 |
  - **Anchor (Table 6, first Random row, `table`, `parsed/paper.md`):**
    > | Random | 0.025 | 0.031 | 0.027 | 0.035 |
  - **Anchor (Table 6, second Random row, `table`, `parsed/paper.md`):**
    > | Random | 0.046 | 0.047 | 0.045 | 0.046 |
  - **Anchor (Table 4 caption, `text`, `parsed/paper.md`):**
    > we artificially make the panel larger by adding rows


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
