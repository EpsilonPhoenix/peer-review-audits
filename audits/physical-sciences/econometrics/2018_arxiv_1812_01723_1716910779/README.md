# Audit Report: Doubly Robust Difference-in-Differences Estimators

## Executive Summary

- **Paper ID:** `arxiv_1812_01723_1716910779`
- **Status:** `in_review`
- **Authors:** Pedro H. C. Sant'Anna, Jun B. Zhao
- **Year:** 2018
- **Venue:** Journal of Econometrics
- **Discipline:** Physical Sciences
- **DOI:** `10.1016/j.jeconom.2020.06.003`
- **arXiv ID:** `1812.01723`
- **Paper Type:** `methodological`
- **Identification Strategy:** Conditional parallel-trends difference-in-differences for the ATT, using doubly robust propensity-score / outcome-regression estimation; panel-data and repeated-cross-section (stationary D,X) variants
- **Generated At:** 2026-12-18 03:26:24 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 3 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 2 |
| Total Tickets | 5 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 'Difference-in-differences', subsection 'Doubly robust difference-in-differences estimands', Theorem th:dr; also Abstract and 'Concluding remarks'] (Tables: table_1, table_2): Under the sampling, conditional parallel-trends and overlap assumptions, the proposed DR DID estimands for the ATT (panel tau^{dr,p} and repeated-cross-section tau1^{dr,rc} and tau2^{dr,rc}) equal the true ATT if either the propensity-score model or the comparison-group outcome-evolution model is correctly specified, but not necessarily both.
  > Theorem \ref{th:dr} states that provided that at least one of the working
nuisance models is correctly specified, we can recover the ATT with either
panel or repeated cross-section data. Thus, our proposed DR DID estimands
are \textquotedblleft less demanding\textquotedblright\ in terms of the
researchers' ability to correctly specify models for the nuisance functions
than either the OR or the IPW approach.
- **`C2`** [Section 'Difference-in-differences', subsection 'Semiparametric efficiency bound', Proposition th:efficiency and Corollary cor:var.bound; corroborated in Tables 1 and 2] (Tables: table_1, table_2): The semiparametric efficiency bound for the ATT is smaller with panel data than with repeated cross-section data; the efficiency loss from repeated cross-sections is nonnegative, convex in lambda=P(T=1), and larger when pre- and post-treatment sample sizes are more imbalanced. When all working models are correctly specified, the panel DR estimator and the repeated-cross-section tau2 DR estimator are locally efficient, whereas the repeated-cross-section tau1 estimator is not.
  > In other words, under the DID framework it is possible to form more
efficient estimators for the ATT when panel data are available than when
only repeated cross-section data are available. In addition, from Corollary
- **`C3`** [Section 'Estimation and inference', subsections 'Improved DR DID estimators when panel data are available' and 'Improved DR DID estimators when repeated cross-section data are available', Theorems prop:att.br.panel and prop:att.br.rc] (Tables: table_1, table_2): With a logistic propensity-score model and linear outcome-regression models, estimating the nuisance parameters by inverse-probability tilting for the propensity score and (weighted) least squares for the outcome regressions yields improved DR DID estimators that are doubly robust not only for consistency but also for inference: there is no first-step estimation effect, so the asymptotic variance does not depend on which working model is correctly specified, and the estimators are locally efficient when both models are correct (for repeated cross-sections, this efficiency holds for the tau2 version, not tau1).
  > method used to estimate the nuisance parameters, we show that one can sometimes construct doubly robust DID
estimators for the ATT that are also doubly robust for inference. Simulation studies and an
- **`C4`** [Section 'Monte Carlo simulation study', 'Simulation 1: panel data are available' (Table 1) and 'Simulation 2: repeated cross-section data are available' (Table 2, lambda=0.5)] (Tables: table_1, table_2): In Monte Carlo designs DGP1-DGP4 (true ATT=0, n=1000, 10,000 replications, Kang-2007-style transformed covariates, logistic propensity-score and linear outcome-regression working models), the DR DID estimators have little or no bias when either the propensity-score or outcome-regression model is correct and have smaller bias/RMSE than OR and standardized IPW when both are misspecified, while TWFE is severely biased with near-zero coverage, OR/IPW fail when their own model is wrong, Hajek-standardized IPW is far more stable than Horvitz-Thompson IPW, and in repeated cross-sections tau2 strongly outperforms tau1 on efficiency.
  > We consider sample size $n$ equal to $1000$. For each design, we conduct $
10,000$ Monte Carlo simulations. We compare the various DID estimators for
the ATT in terms of average bias, median bias, root mean square error
(RMSE), empirical 95% coverage probability, the average length of a 95%
confidence interval, and the average of their plug-in estimator for the
- **`C5`** [Section 'Empirical illustration: the effect of job training on earnings', Table tab:st-bias (parsed as table_3)] (Tables: table_3): In the NSW job-training illustration (randomized-out pseudo-treated group vs CPS comparison group, true evaluation bias/ATT=0, 1978 real earnings outcome with 1975 pre-treatment earnings, three samples Lalonde/DW/early-RA and linear/DW/augmented-DW specifications), the proposed DR DID estimators share Abadie IPW's relatively favourable bias properties but with smaller standard errors, the improved DR estimator tends to have smaller standard errors especially under DW and augmented-DW specifications, whereas TWFE is stable but has large positive evaluation bias and OR is severely downward biased in the Lalonde sample.
  > Finally, note that our proposed DR DID estimators share the favorable bias
properties of Abadie's IPW estimator, but at the same time, have smaller
standard errors than IPW estimators. When we compare $\widehat{\tau }^{dr,p}$

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [MEDIUM] Table 3 does not support an across-the-board bias-and-precision advantage over IPW (`tkt_bcdf702a53f3`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The text states without qualification that the proposed doubly robust (DR) estimators share the favourable bias properties of Abadie's IPW estimator while having smaller standard errors than IPW estimators. Table 3 tells a mixed story once the standardized (Hajek) IPW estimator introduced in the same section is included: the generic DR estimator has a larger standard error than standardized IPW in 6 of the 9 sample-by-specification cells (in every DW and augmented-DW cell), a larger absolute evaluation bias in 5 of 9 cells, and is better on both criteria in only 2 of 9 cells. In the DW sample in particular, the DR point bias is larger in absolute value than plain IPW in all three specifications (for example 514 versus 97 under the augmented-DW specification, and 408 versus -34 under the DW specification). The claimed advantage over IPW is therefore specification- and version-dependent, not the general pattern the text presents; this weakens the empirical selling point in the NSW illustration, although it does not affect the paper's theoretical doubly robust consistency results.

**Evidence Anchors:**
- **Location:** Empirical illustration section, discussion of Table 3 (tab:st-bias), final paragraph (`text`, file `parsed/paper.md`)
> Finally, note that our proposed DR DID estimators share the favorable bias
- **Location:** Empirical illustration section, discussion of Table 3 (tab:st-bias), final paragraph (`text`, file `parsed/paper.md`)
> standard errors than IPW estimators. When we compare $\widehat{\tau }^{dr,p}$
- **Location:** Empirical illustration section, list of estimators compared (`text`, file `parsed/paper.md`)
> the \cite{Hajek1971} type IPW estimator $\widehat{\tau }_{std}^{ipw,p}$ as
- **Location:** Table 3 (tab:st-bias), Lin. row (`table`, file `parsed/paper.md`)
> | Lin. | -871 | -901 | -1301 | -1108 | -1022 | 868 |  | 253 | 253 | -230 | 188 | 155 | 2092 |  | -434 | -441 | -831 | -516 | -515 | 1136 |
- **Location:** Table 3 (tab:st-bias), DW row (`table`, file `parsed/paper.md`)
> | DW | -626 | -591 | -830 | -732 | -564 | 868 |  | 408 | 520 | 402 | -34 | 481 | 2092 |  | -246 | -176 | -264 | -495 | -223 | 1136 |
- **Location:** Table 3 (tab:st-bias), ADW row (`table`, file `parsed/paper.md`)
> | ADW | -597 | -599 | -1041 | -685 | -558 | 868 |  | 514 | 524 | 27 | 97 | 502 | 2092 |  | -148 | -144 | -498 | -337 | -165 | 1136 |

**Math / Logic Trace:**

True evaluation bias is 0, so in each of the 9 cells (3 samples x 3 specifications) the tabled estimate is the realized evaluation bias and its parenthetical number is the standard error. (1) Versus standardized IPW, which the text itself introduces as an IPW estimator: generic DR standard errors are 396 vs 398, 451 vs 452, 605 vs 607 (smaller, Lin. row) but 496 vs 487, 691 vs 672, 724 vs 718 (DW row) and 491 vs 485, 663 vs 653, 701 vs 700 (ADW row) - larger in 6/9 cells, i.e. in all DW/ADW cells. Absolute DR biases exceed standardized IPW in 5/9 cells (253>155, 626>564, 246>223, 597>558, 514>502). Both criteria favour DR in only 2/9 cells; neither favours DR in 4/9. (2) In the DW sample, absolute DR bias exceeds plain IPW in all 3 specifications (253>188, 408>34, 514>97), contradicting an unqualified claim to share IPW's favourable bias there. The script recomputes exactly these counts from the hardcoded Table 3 numbers.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The text states without qualification that the proposed doubly robust (DR) estimators share the favourable bias properties of Abadie's IPW estimator while having smaller standard errors than IPW estimators. Table 3 tells a mixed story once the standardized (Hajek) IPW estimator introduced in the same section is included: the generic DR estimator has a larger standard error than standardized IPW in 6 of the 9 sample-by-specification cells (in every DW and augmented-DW cell), a larger absolute evaluation bias in 5 of 9 cells, and is better on both criteria in only 2 of 9 cells. In the DW sample in particular, the DR point bias is larger in absolute value than plain IPW in all three specifications (for example 514 versus 97 under the augmented-DW specification, and 408 versus -34 under the DW specification). The claimed advantage over IPW is therefore specification- and version-dependent, not the general pattern the text presents; this weakens the empirical selling point in the NSW illustration, although it does not affect the paper's theoretical doubly robust consistency results.
  - **Anchor (Empirical illustration section, discussion of Table 3 (tab:st-bias), final paragraph, `text`, `parsed/paper.md`):**
    > Finally, note that our proposed DR DID estimators share the favorable bias
  - **Anchor (Empirical illustration section, discussion of Table 3 (tab:st-bias), final paragraph, `text`, `parsed/paper.md`):**
    > standard errors than IPW estimators. When we compare $\widehat{\tau }^{dr,p}$
  - **Anchor (Empirical illustration section, list of estimators compared, `text`, `parsed/paper.md`):**
    > the \cite{Hajek1971} type IPW estimator $\widehat{\tau }_{std}^{ipw,p}$ as
  - **Anchor (Table 3 (tab:st-bias), Lin. row, `table`, `parsed/paper.md`):**
    > | Lin. | -871 | -901 | -1301 | -1108 | -1022 | 868 |  | 253 | 253 | -230 | 188 | 155 | 2092 |  | -434 | -441 | -831 | -516 | -515 | 1136 |
  - **Anchor (Table 3 (tab:st-bias), DW row, `table`, `parsed/paper.md`):**
    > | DW | -626 | -591 | -830 | -732 | -564 | 868 |  | 408 | 520 | 402 | -34 | 481 | 2092 |  | -246 | -176 | -264 | -495 | -223 | 1136 |
  - **Anchor (Table 3 (tab:st-bias), ADW row, `table`, `parsed/paper.md`):**
    > | ADW | -597 | -599 | -1041 | -685 | -558 | 868 |  | 514 | 524 | 27 | 97 | 502 | 2092 |  | -148 | -144 | -498 | -337 | -165 | 1136 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** I independently reproduced the counts from Table 3 (true evaluation bias is 0, so the absolute point estimates measure realized bias). Generic DR standard errors exceed the standardized Hajek IPW standard errors in all six DW-specification and augmented-DW cells (496>487, 691>672, 724>718, 491>485, 663>653, 701>700) and are smaller only in the three linear cells; absolute DR bias exceeds standardized IPW in five of nine cells, and DR is better on both criteria in only two cells. The standardized estimator is explicitly introduced in the same section as a Hajek type IPW estimator, so the unqualified plural IPW estimators claim cannot be rescued by restricting it to Abadie's unstandardized estimator, even though DR standard errors are smaller than that unstandardized estimator in all nine cells. The bias part also fails against the unstandardized estimator in the DW sample in all three specifications (253>188, 408>34, 514>97 in absolute value). The standard-error gaps versus the standardized estimator are numerically small, but the pattern is systematic across both richer specifications, which is exactly the specification-dependence the reviewer identifies, and the DW-sample bias gaps versus unstandardized IPW are larger. I checked the empirical-section footnote on the alternative evaluation-bias construction and the concluding remarks; neither qualifies the Table 3 comparison, and neighboring sentences use hedges such as tend to that this sentence lacks. The flaw is therefore confined to the empirical-illustration summary claim in this scope and does not undermine the theoretical double-robustness results.
  - **Anchor (Empirical illustration section, discussion of Table 3 (tab:st-bias), final paragraph, `text`, `parsed/paper.md`):**
    > Finally, note that our proposed DR DID estimators share the favorable bias
  - **Anchor (Empirical illustration section, discussion of Table 3 (tab:st-bias), final paragraph, `text`, `parsed/paper.md`):**
    > standard errors than IPW estimators. When we compare $\widehat{\tau }^{dr,p}$
  - **Anchor (Empirical illustration section, list of estimators compared, `text`, `parsed/paper.md`):**
    > the \cite{Hajek1971} type IPW estimator $\widehat{\tau }_{std}^{ipw,p}$ as
  - **Anchor (Table 3 (tab:st-bias), Lin. row, point estimates, `table`, `parsed/paper.md`):**
    > | Lin. | -871 | -901 | -1301 | -1108 | -1022 | 868 |  | 253 | 253 | -230 | 188 | 155 | 2092 |  | -434 | -441 | -831 | -516 | -515 | 1136 |
  - **Anchor (Table 3 (tab:st-bias), Lin. row, standard errors, `table`, `parsed/paper.md`):**
    > | \noalign{\vskip -1mm} | (396) | (394) | (350) | (409) | (398) | (353) |  | (451) | (452) | (408) | (459) | (452) | (459) |  | (605) | (607) | (583) | (611) | (607) | (730) |
  - **Anchor (Table 3 (tab:st-bias), DW row, point estimates, `table`, `parsed/paper.md`):**
    > | DW | -626 | -591 | -830 | -732 | -564 | 868 |  | 408 | 520 | 402 | -34 | 481 | 2092 |  | -246 | -176 | -264 | -495 | -223 | 1136 |
  - **Anchor (Table 3 (tab:st-bias), DW row, standard errors, `table`, `parsed/paper.md`):**
    > | \noalign{\vskip -1mm} | (496) | (467) | (360) | (534) | (487) | (359) |  | (691) | (588) | (426) | (845) | (672) | (471) |  | (724) | (683) | (596) | (781) | (718) | (751) |
  - **Anchor (Table 3 (tab:st-bias), ADW row, point estimates, `table`, `parsed/paper.md`):**
    > | ADW | -597 | -599 | -1041 | -685 | -558 | 868 |  | 514 | 524 | 27 | 97 | 502 | 2092 |  | -148 | -144 | -498 | -337 | -165 | 1136 |
  - **Anchor (Table 3 (tab:st-bias), ADW row, standard errors, `table`, `parsed/paper.md`):**
    > | \noalign{\vskip -1mm} | (491) | (470) | (358) | (523) | (485) | (352) |  | (663) | (582) | (428) | (793) | (653) | (458) |  | (701) | (677) | (591) | (740) | (700) | (728) |

### [MEDIUM] Improved tau2 plug-in variances in Table 2 fall below the efficiency bound and below the Monte Carlo variances, with significantly low coverage (`tkt_dbe9bcc30a07`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the repeated cross-section simulations (Table 2, lambda=0.5, n=1000, 10,000 replications), the improved tau2 estimator is presented as attaining the semiparametric efficiency bound when both working models are correct (DGP1, bound 44.4) and as doubly robust for inference when only the outcome-regression model is correct (DGP2, bound 46.4). Its own reported numbers contradict that at n=1000: in DGP1 the average plug-in asymptotic variance is 42.1, below the 44.4 bound it should equal, and about 10% below the Monte Carlo variance implied by its reported RMSE (0.216 implies variance x n of about 46.6); coverage is 0.937 instead of the nominal 0.95, which with 10,000 replications is roughly 6 Monte Carlo standard errors below nominal, so it is not simulation noise. The same pattern appears in DGP2 (plug-in variance 41.3 versus bound 46.4 and RMSE-implied variance of about 45.4; coverage 0.940), while the improved tau1 intervals in the same designs cover at 0.951 and 0.949 as expected. The plug-in variance therefore understates the improved tau2 estimator's finite-sample uncertainty in exactly the designs where doubly robust inference is claimed, even though the tau2-versus-tau1 efficiency ranking itself is unaffected.

**Evidence Anchors:**
- **Location:** Simulation 2, Table 2 (Monte Carlo results with repeated cross-section data), improved tau2 row, DGP1 and DGP2 columns: bias, RMSE, asymptotic variance, coverage (`table`, file `parsed/paper.md`)
> | $\widehat{\tau}^{dr,rc}_{2,imp}$ | 0.005 | 0.002 | 0.216 | 42.1 | 0.937 | 0.803 |  | 0.000 | 0.001 | 0.213 | 41.3 | 0.940 | 0.796 |
- **Location:** Simulation 2, Table 2, generic tau2 row, DGP1 and DGP2 columns (`table`, file `parsed/paper.md`)
> | $\widehat{\tau}^{dr,rc}_{2}$ | 0.004 | 0.003 | 0.216 | 44.4 | 0.944 | 0.824 |  | 0.000 | 0.001 | 0.211 | 42.3 | 0.945 | 0.805 |
- **Location:** Simulation 2, Table 2, improved tau1 row, DGP1 and DGP2 columns (contrast case with on-nominal coverage) (`table`, file `parsed/paper.md`)
> | $\widehat{\tau}^{dr,rc}_{1,imp}$ | 0.014 | -0.008 | 3.041 | 9220.1 | 0.951 | 11.892 |  | -0.009 | -0.022 | 3.282 | 10686.2 | 0.949 | 12.799 |
- **Location:** Simulation 2, Table 2, efficiency-bound row for DGP1 and DGP3 (`table`, file `parsed/paper.md`)
> Semiparametric Efficiency Bound: 44.4
- **Location:** Simulation 2, Table 2, efficiency-bound row for DGP2 and DGP4 (`table`, file `parsed/paper.md`)
> Semiparametric Efficiency Bound: 46.4
- **Location:** Simulation 2, efficiency discussion following Table 2 (`text`, file `parsed/paper.md`)
> are indeed close to the semiparametric efficiency bound,
- **Location:** Monte Carlo simulation study, common design paragraph (sample size and number of replications) (`text`, file `parsed/paper.md`)
> 10,000$ Monte Carlo simulations

**Math / Logic Trace:**

For each Table 2 cell let empVarN=(RMSE^2-bias^2)x1000 be the Monte Carlo variance scaled by n=1000, and compare it with the reported average plug-in asymptotic variance (Asy.V), defined in the text as the average of the plug-in estimator for the asymptotic variance. DGP1 improved tau2: empVarN=(0.216^2-0.005^2)x1000=46.631, but Asy.V=42.1, ratio 0.9028, and 42.1/44.4=0.9482 of the bound that the locally efficient improved tau2 should attain when both models are correct. DGP2 improved tau2: empVarN=(0.213^2-0)x1000=45.369, Asy.V=41.3, ratio 0.9103, and 41.3/46.4=0.8901 of the bound. Generic tau2 in DGP1 shows the same direction (44.4/46.640=0.9520). With R=10,000 replications the Monte Carlo standard error of a coverage probability near 0.95 is sqrt(0.95x0.05/10000)=0.002179, so coverage 0.937 gives z=(0.937-0.95)/0.002179=-5.96 and coverage 0.940 gives z=-4.59, far beyond simulation noise (and beyond a Bonferroni correction across the 32 Table 2 cells). A normal approximation using the plug-in standard error sqrt(Asy.V/1000) against the empirical standard deviation predicts coverage 0.9374 (DGP1) and 0.9385 (DGP2), matching the reported 0.937 and 0.940, which identifies plug-in variance understatement (standard-error ratio sqrt(0.9028)=0.950 in DGP1) as the mechanism. By contrast improved tau1 has Asy.V/empVarN of 0.9970 and 0.9921 with coverage z-values +0.46 and -0.46, so the shortfall is specific to the tau2 family.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the repeated cross-section simulations (Table 2, lambda=0.5, n=1000, 10,000 replications), the improved tau2 estimator is presented as attaining the semiparametric efficiency bound when both working models are correct (DGP1, bound 44.4) and as doubly robust for inference when only the outcome-regression model is correct (DGP2, bound 46.4). Its own reported numbers contradict that at n=1000: in DGP1 the average plug-in asymptotic variance is 42.1, below the 44.4 bound it should equal, and about 10% below the Monte Carlo variance implied by its reported RMSE (0.216 implies variance x n of about 46.6); coverage is 0.937 instead of the nominal 0.95, which with 10,000 replications is roughly 6 Monte Carlo standard errors below nominal, so it is not simulation noise. The same pattern appears in DGP2 (plug-in variance 41.3 versus bound 46.4 and RMSE-implied variance of about 45.4; coverage 0.940), while the improved tau1 intervals in the same designs cover at 0.951 and 0.949 as expected. The plug-in variance therefore understates the improved tau2 estimator's finite-sample uncertainty in exactly the designs where doubly robust inference is claimed, even though the tau2-versus-tau1 efficiency ranking itself is unaffected.
  - **Anchor (Simulation 2, Table 2 (Monte Carlo results with repeated cross-section data), improved tau2 row, DGP1 and DGP2 columns: bias, RMSE, asymptotic variance, coverage, `table`, `parsed/paper.md`):**
    > | $\widehat{\tau}^{dr,rc}_{2,imp}$ | 0.005 | 0.002 | 0.216 | 42.1 | 0.937 | 0.803 |  | 0.000 | 0.001 | 0.213 | 41.3 | 0.940 | 0.796 |
  - **Anchor (Simulation 2, Table 2, generic tau2 row, DGP1 and DGP2 columns, `table`, `parsed/paper.md`):**
    > | $\widehat{\tau}^{dr,rc}_{2}$ | 0.004 | 0.003 | 0.216 | 44.4 | 0.944 | 0.824 |  | 0.000 | 0.001 | 0.211 | 42.3 | 0.945 | 0.805 |
  - **Anchor (Simulation 2, Table 2, improved tau1 row, DGP1 and DGP2 columns (contrast case with on-nominal coverage), `table`, `parsed/paper.md`):**
    > | $\widehat{\tau}^{dr,rc}_{1,imp}$ | 0.014 | -0.008 | 3.041 | 9220.1 | 0.951 | 11.892 |  | -0.009 | -0.022 | 3.282 | 10686.2 | 0.949 | 12.799 |
  - **Anchor (Simulation 2, Table 2, efficiency-bound row for DGP1 and DGP3, `table`, `parsed/paper.md`):**
    > Semiparametric Efficiency Bound: 44.4
  - **Anchor (Simulation 2, Table 2, efficiency-bound row for DGP2 and DGP4, `table`, `parsed/paper.md`):**
    > Semiparametric Efficiency Bound: 46.4
  - **Anchor (Simulation 2, efficiency discussion following Table 2, `text`, `parsed/paper.md`):**
    > are indeed close to the semiparametric efficiency bound,
  - **Anchor (Monte Carlo simulation study, common design paragraph (sample size and number of replications), `text`, `parsed/paper.md`):**
    > 10,000$ Monte Carlo simulations
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed independently from Table 2 at n=1000 with 10,000 replications. For improved tau2 the Monte Carlo variance scaled by n, (RMSE^2-bias^2)x1000, is 46.631 in DGP1 ((0.216^2-0.005^2)x1000) and 45.369 in DGP2 (0.213^2x1000), while the reported average plug-in asymptotic variances are 42.1 and 41.3 (ratios 0.9028 and 0.9103; rounding of RMSE and Asy.V. can move the DGP1 ratio only to about 0.898-0.908, so rounding cannot explain it). Coverage is 0.937 and 0.940 against nominal 0.95: with Monte Carlo SE sqrt(0.95x0.05/10000)=0.002179 these are z=-5.96 and z=-4.59, and a normal calculation using sqrt(Asy.V./1000) as the standard error against the empirical SD predicts coverage 0.9374 and 0.9385, identifying plug-in variance understatement as the mechanism. In DGP1 the plug-in variance is also below the 44.4 efficiency bound (42.1/44.4=0.9482) that the locally efficient improved estimator should attain asymptotically. By contrast improved tau1 in the same designs has Asy.V./empirical ratios 0.9970 and 0.9921 with coverage 0.951 and 0.949. I found no valid defense in the discussion, footnotes, appendix or concluding remarks: intervals are defined in the paper as empirical 95% coverage from normal approximations with sample-analogue asymptotic variances, the simulations are presented as finite-sample evidence, and the shortfall is never acknowledged. This confirms the finite-sample flaw as the ticket frames it; it does not by itself overturn the asymptotic limit theorem, and the tau2-versus-tau1 efficiency ranking is unaffected.
  - **Anchor (Simulation 2, Table 2 (Monte Carlo results with repeated cross-section data), improved tau2 row, DGP1 and DGP2 columns: bias, RMSE, asymptotic variance, coverage, `table`, `parsed/paper.md`):**
    > | $\widehat{\tau}^{dr,rc}_{2,imp}$ | 0.005 | 0.002 | 0.216 | 42.1 | 0.937 | 0.803 |  | 0.000 | 0.001 | 0.213 | 41.3 | 0.940 | 0.796 |
  - **Anchor (Simulation 2, Table 2, generic tau2 row, DGP1 and DGP2 columns, `table`, `parsed/paper.md`):**
    > | $\widehat{\tau}^{dr,rc}_{2}$ | 0.004 | 0.003 | 0.216 | 44.4 | 0.944 | 0.824 |  | 0.000 | 0.001 | 0.211 | 42.3 | 0.945 | 0.805 |
  - **Anchor (Simulation 2, Table 2, improved tau1 row, DGP1 and DGP2 columns (contrast case with on-nominal coverage), `table`, `parsed/paper.md`):**
    > | $\widehat{\tau}^{dr,rc}_{1,imp}$ | 0.014 | -0.008 | 3.041 | 9220.1 | 0.951 | 11.892 |  | -0.009 | -0.022 | 3.282 | 10686.2 | 0.949 | 12.799 |
  - **Anchor (Simulation 2, Table 2, efficiency-bound row for DGP1 and DGP3, `table`, `parsed/paper.md`):**
    > Semiparametric Efficiency Bound: 44.4
  - **Anchor (Simulation 2, Table 2, efficiency-bound row for DGP2 and DGP4, `table`, `parsed/paper.md`):**
    > Semiparametric Efficiency Bound: 46.4
  - **Anchor (Simulation 2, efficiency discussion following Table 2, `text`, `parsed/paper.md`):**
    > are indeed close to the semiparametric efficiency bound,
  - **Anchor (Monte Carlo simulation study, common design paragraph (sample size and number of replications), `text`, `parsed/paper.md`):**
    > 10,000$ Monte Carlo simulations
  - **Verification Command (`analysis`):** `python3 -c "import math; emp1=(0.216**2-0.005**2)*1000; emp2=0.213**2*1000; mcse=math.sqrt(0.95*0.05/10000); print('DGP1 empVarN',round(emp1,3),'ratio',round(42.1/emp1,4),'z',round((0.937-0.95)/mcse,2)); print('DGP2 empVarN',round(emp2,3),'ratio',round(41.3/emp2,4),'z',round((0.940-0.95)/mcse,2))"` (exit `0` — DGP1 empVarN 46.631 ratio 0.9028 z -5.96; DGP2 empVarN 45.369 ratio 0.9103 z -4.59)

### [LOW] Only the balanced lambda=0.5 repeated cross-section design is tabulated; the imbalanced-design results behind the efficiency-loss claim are withheld as available upon request (`tkt_6f7555d355a1`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Simulation 2 reports Monte Carlo results only for the balanced design lambda=0.5, where half the sample is expected in each period. A footnote states that the lambda=0.25 and lambda=0.75 designs reached analogous conclusions and are available upon request, but no numbers for those designs appear anywhere in the paper. This matters because a central selling point of the repeated cross-section analysis is that the efficiency loss relative to panel data grows when the pre- and post-treatment samples are imbalanced: the balanced lambda=0.5 table cannot show how much larger variances become, or whether the tau1-versus-tau2 gap and coverage survive, under imbalance. Readers are asked to take the imbalanced-case behaviour on trust. The theoretical convexity result still stands, so this is a reporting gap rather than a contradiction, but the published empirical evidence covers only the symmetric case.

**Evidence Anchors:**
- **Location:** Simulation 2, opening paragraph (only the lambda=0.5 design is presented in Table 2) (`text`, file `parsed/paper.md`)
> presents the simulation results with $\lambda =0.5$
- **Location:** Simulation 2, footnote on the lambda=0.25 and lambda=0.75 designs (`footnote`, file `parsed/paper.md`)
> Simulation results with $\lambda =0.25$ and $\lambda =0.75$ reached
- **Location:** Simulation 2, footnote stating the imbalanced-design results are available upon request (`footnote`, file `parsed/paper.md`)
> analogous conclusions to those discussed below and are available upon
- **Location:** Semiparametric efficiency bound subsection, corollary discussion of efficiency loss under imbalance (`text`, file `parsed/paper.md`)
> post-treatment sample sizes are more imbalanced.

**Math / Logic Trace:**

Textual trace: (1) the Simulation 2 text presents Table 2 results only at lambda=0.5 and the Table 2 caption likewise fixes lambda=0.5; (2) the only mention of lambda=0.25/0.75 is the footnote asserting analogous conclusions with results available upon request, and a search of the paper finds no table, figure, or appendix numbers for those designs; (3) the efficiency-bound discussion claims the panel-versus-repeated-cross-section efficiency loss is convex in lambda and bigger when pre- and post-treatment sample sizes are more imbalanced, a comparative-static claim whose magnitude (and the associated tau1/tau2 variance ratio and coverage) therefore has no published empirical counterpart. The claim rests on the corollary's algebra, which is not itself contradicted, so the flaw is localized to missing evidence.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Simulation 2 reports Monte Carlo results only for the balanced design lambda=0.5, where half the sample is expected in each period. A footnote states that the lambda=0.25 and lambda=0.75 designs reached analogous conclusions and are available upon request, but no numbers for those designs appear anywhere in the paper. This matters because a central selling point of the repeated cross-section analysis is that the efficiency loss relative to panel data grows when the pre- and post-treatment samples are imbalanced: the balanced lambda=0.5 table cannot show how much larger variances become, or whether the tau1-versus-tau2 gap and coverage survive, under imbalance. Readers are asked to take the imbalanced-case behaviour on trust. The theoretical convexity result still stands, so this is a reporting gap rather than a contradiction, but the published empirical evidence covers only the symmetric case.
  - **Anchor (Simulation 2, opening paragraph (only the lambda=0.5 design is presented in Table 2), `text`, `parsed/paper.md`):**
    > presents the simulation results with $\lambda =0.5$
  - **Anchor (Simulation 2, footnote on the lambda=0.25 and lambda=0.75 designs, `footnote`, `parsed/paper.md`):**
    > Simulation results with $\lambda =0.25$ and $\lambda =0.75$ reached
  - **Anchor (Simulation 2, footnote stating the imbalanced-design results are available upon request, `footnote`, `parsed/paper.md`):**
    > analogous conclusions to those discussed below and are available upon
  - **Anchor (Semiparametric efficiency bound subsection, corollary discussion of efficiency loss under imbalance, `text`, `parsed/paper.md`):**
    > post-treatment sample sizes are more imbalanced.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed as a minor reporting gap, exactly as the ticket frames it. Simulation 2 text and the Table 2 caption present only the lambda=0.5 design, and the sole mention of lambda=0.25 and lambda=0.75 is the footnote stating analogous conclusions with results available upon request. A full-text search of parsed/paper.md, including the appendix sections present in the workspace, finds no table, figure or numbers for lambda=0.25/0.75 designs (the only lambda =0.25 and lambda =0.75 strings are in that footnote). The efficiency-loss comparative static invoked in the text - convex in lambda and bigger when pre- and post-treatment sample sizes are more imbalanced - therefore has no published finite-sample counterpart showing how large variances become, or whether the tau1-versus-tau2 gap and coverage survive, under imbalance. The footnote disclosure acknowledges the withholding but supplies no evidence, and no discussion, appendix or concluding remark supplies the omitted numbers. The theoretical corollary itself is not contradicted, which is why this remains minor rather than a contradiction of the efficiency-bound claim.
  - **Anchor (Simulation 2, opening paragraph (only the lambda=0.5 design is presented in Table 2), `text`, `parsed/paper.md`):**
    > presents the simulation results with $\lambda =0.5$
  - **Anchor (Simulation 2, footnote on the lambda=0.25 and lambda=0.75 designs, `footnote`, `parsed/paper.md`):**
    > Simulation results with $\lambda =0.25$ and $\lambda =0.75$ reached
  - **Anchor (Simulation 2, footnote stating the imbalanced-design results are available upon request, `footnote`, `parsed/paper.md`):**
    > analogous conclusions to those discussed below and are available upon
  - **Anchor (Semiparametric efficiency bound subsection, corollary discussion of efficiency loss under imbalance, `text`, `parsed/paper.md`):**
    > post-treatment sample sizes are more imbalanced.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (2)

### [MEDIUM] Table 1 TWFE biases do not match the stated simulation designs in DGP1 and DGP2, and TWFE variances are overstated in DGP3 and DGP4 (`tkt_c3b66d6483b3`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `code_table_mismatch`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the panel simulation study the two-way fixed effects estimator is reported as having average bias -20.952 in design 1 and -19.286 in design 2, with root mean square errors of 21.123 and 19.468. Those numbers cannot arise from the designs as described. In a balanced two-period panel this estimator is exactly the difference between treated and comparison units in their average change over time, and under the stated designs (where the true effect is zero and the change is driven by the stated outcome function) its long-run bias is -12.18 in design 1 and -9.89 in design 2, roughly half the reported magnitudes. The gaps are hundreds of Monte Carlo standard errors over 10,000 replications, while the same calculation reproduces the reported design 4 bias almost exactly (-16.36 versus -16.39), which validates the calculation. In designs 3 and 4 the reported average variance for this estimator is also about two and a half times its actual sampling variance (ratios 2.48 and 2.63 against the exact large-sample variance), so its intervals there are far wider than its actual variability warrants. The qualitative message that this estimator is badly biased survives (a bias of -12.18 is still nearly five standard errors from zero), but the Table 1 magnitudes for this headline comparison method are materially wrong in three of the four designs.

**Evidence Anchors:**
- **Location:** Table 1, two-way fixed effects row, DGP1 and DGP2 columns (`table`, file `parsed/paper.md`)
> $\widehat{\tau}^{fe}$ | -20.952 | -20.965 | 21.123 | 6392.2 | 0.000 | 9.906 |
- **Location:** Table 1, two-way fixed effects row, DGP3 and DGP4 columns (`table`, file `parsed/paper.md`)
> $\widehat{\tau}^{fe}$ | -13.170 | -13.194 | 13.364 | 12687.9 | 0.004 | 13.960 |
- **Location:** Simulation 1, definition of DGP1 (`text`, file `parsed/paper.md`)
> DGP1. \ Y_{0}\left( 0\right) & =f_{reg}\left( Z\right) +v\left( Z,D\right)
- **Location:** Simulation 1, paragraph after the four designs (`text`, file `parsed/paper.md`)
> In the aforementioned DGPs, the true ATT is zero, and $v$ plays
- **Location:** Simulation 1, discussion of Table 1 (`text`, file `parsed/paper.md`)
> First, note that the TWFE estimator $\widehat{\tau }^{fe}$ is severely

**Math / Logic Trace:**

For a balanced two-period panel, pooled OLS of the outcome on a constant, period and treatment main effects, their interaction and time-invariant covariates gives a coefficient on the interaction that is algebraically identical to the difference in group means of the within-unit change (verified numerically; with unit fixed effects in place of the main effects it is the same estimand). The within-unit change is Y1-Y0 = f_reg(Wreg) + eps1 - eps0: the time-invariant term v(W,D) is the same in both periods and cancels, the errors have mean zero, and the stated true ATT in every design is 0. Hence the probability limit of the TWFE estimator is E[f_reg(Wreg)|D=1] - E[f_reg(Wreg)|D=0], with DGP1/DGP2 using f_reg(Z) and DGP3/DGP4 using f_reg(X), and treatment generated by the stated logistic index in Z (DGP1/DGP3) or in X (DGP2/DGP4). Exact 4-dimensional Gauss-Hermite integration over X~N(0,I4), standardizing the transformed covariates by their population moments, gives -12.177 (DGP1), -9.886 (DGP2), -12.787 (DGP3) and -16.362 (DGP4), versus Table 1 average biases -20.952, -19.286, -13.170 and -16.385. Using each row's own RMSE and bias, the Monte Carlo standard error of a reported average bias over 10,000 replications is sqrt(RMSE^2-bias^2)/100 = 0.027 (DGP1), 0.027 (DGP2), 0.023 (DGP3) and 0.022 (DGP4), so the DGP1 and DGP2 gaps (-8.775 and -9.400) are about 330 and 350 Monte Carlo standard errors, the DGP3 gap (-0.383) is about 17, and the DGP4 gap (-0.023) is about 1, i.e. the calculation is validated where the designs do not involve the transformed covariates in the outcome or treatment generation. The same integration gives the exact large-sample variance (times n) of the difference in mean changes as Var(change|D=1)/P(D=1)+Var(change|D=0)/P(D=0): 6222, 6236, 5117 and 4996 for DGP1-DGP4. Table 1's reported average plug-in variances are 6392.2 and 6640.3 in DGP1/DGP2 (ratios 1.03 and 1.07 to the truth, consistent internally, since Table 1 Asy.V divided by its own empirical Var*n implied by RMSE and bias is 0.89 and 0.94) but 12687.9 and 13160.7 in DGP3/DGP4, ratios 2.48 and 2.63 to the truth and 2.47 and 2.61 to Table 1's own empirical Var*n (5147.6 and 5037.2). A direct 1,000-2,000 replication Monte Carlo from the stated designs confirms the probability limits (TWFE biases -12.19, -9.90, -12.73 and -16.34) and gives empirical Var*n of about 6262, 6318, 5432 and 5325, so finite-sample-at-n=1000 effects do not explain the gaps. Either the numbers were produced by code that does not implement the designs and estimator as described, or the description does not match the code; as printed, Table 1's TWFE row is not reproducible from the paper's own design.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the panel simulation study the two-way fixed effects estimator is reported as having average bias -20.952 in design 1 and -19.286 in design 2, with root mean square errors of 21.123 and 19.468. Those numbers cannot arise from the designs as described. In a balanced two-period panel this estimator is exactly the difference between treated and comparison units in their average change over time, and under the stated designs (where the true effect is zero and the change is driven by the stated outcome function) its long-run bias is -12.18 in design 1 and -9.89 in design 2, roughly half the reported magnitudes. The gaps are hundreds of Monte Carlo standard errors over 10,000 replications, while the same calculation reproduces the reported design 4 bias almost exactly (-16.36 versus -16.39), which validates the calculation. In designs 3 and 4 the reported average variance for this estimator is also about two and a half times its actual sampling variance (ratios 2.48 and 2.63 against the exact large-sample variance), so its intervals there are far wider than its actual variability warrants. The qualitative message that this estimator is badly biased survives (a bias of -12.18 is still nearly five standard errors from zero), but the Table 1 magnitudes for this headline comparison method are materially wrong in three of the four designs.
  - **Anchor (Table 1, two-way fixed effects row, DGP1 and DGP2 columns, `table`, `parsed/paper.md`):**
    > $\widehat{\tau}^{fe}$ | -20.952 | -20.965 | 21.123 | 6392.2 | 0.000 | 9.906 |
  - **Anchor (Table 1, two-way fixed effects row, DGP3 and DGP4 columns, `table`, `parsed/paper.md`):**
    > $\widehat{\tau}^{fe}$ | -13.170 | -13.194 | 13.364 | 12687.9 | 0.004 | 13.960 |
  - **Anchor (Simulation 1, definition of DGP1, `text`, `parsed/paper.md`):**
    > DGP1. \ Y_{0}\left( 0\right) & =f_{reg}\left( Z\right) +v\left( Z,D\right)
  - **Anchor (Simulation 1, paragraph after the four designs, `text`, `parsed/paper.md`):**
    > In the aforementioned DGPs, the true ATT is zero, and $v$ plays
  - **Anchor (Simulation 1, discussion of Table 1, `text`, `parsed/paper.md`):**
    > First, note that the TWFE estimator $\widehat{\tau }^{fe}$ is severely

### [MEDIUM] Table 1 outcome-regression biases in DGP3 and DGP4 are about a third smaller in magnitude than the stated designs imply (`tkt_da40ed76754c`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `code_table_mismatch`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** When the outcome model is misspecified (designs 3 and 4), Table 1 reports that the outcome-regression-only estimator has average bias -1.384 in design 3 and -5.204 in design 4. Under the designs as described, with the outcome change modelled by linear regression on the observed covariates fitted among comparison units, the long-run biases are -2.13 and -7.31: the reported values understate the magnitude of this estimator's failure by roughly 35 percent in design 3 and 29 percent in design 4. The gaps are about 59 and 162 Monte Carlo standard errors over 10,000 replications, using the standard errors implied by Table 1's own root mean square errors. The same calculation correctly returns zero bias in designs 1 and 2, where the outcome model is correctly specified, as Table 1 reports. This does not overturn the qualitative conclusion that the outcome-only estimator fails when its model is wrong - the corrected biases are larger, so that conclusion is strengthened - but the printed magnitudes, and every comparison of bias sizes built on them in the discussion of the both-models-wrong design, are not the magnitudes the stated designs produce. My own replications from the stated design (1,000-2,000 draws) give -2.10 and -7.27, confirming the exact-integration values, so this is not a finite-sample artefact.

**Evidence Anchors:**
- **Location:** Table 1, outcome regression row, DGP3 and DGP4 columns (`table`, file `parsed/paper.md`)
> $\widehat{\tau}^{reg}$ | -1.384 | -1.365 | 1.868 | 1514.4 | 0.800 | 4.816 |
- **Location:** Table 1, outcome regression row, DGP4 columns (`table`, file `parsed/paper.md`)
> -5.204 | -5.171 | 5.364 | 1666.6 | 0.015 | 5.053 |
- **Location:** Simulation 1, definition of DGP3 (`text`, file `parsed/paper.md`)
> DGP3. \ Y_{0}\left( 0\right) & =f_{reg}\left( X\right) +v\left( X,D\right)
- **Location:** Simulation 1, description of estimator implementation (`text`, file `parsed/paper.md`)
> consider OR models for $\Delta Y\,$ instead of OR models for $Y_{0}$ and $
- **Location:** Simulation 1, paragraph after the four designs (`text`, file `parsed/paper.md`)
> working models are misspecified. The simulation results are presented in

**Math / Logic Trace:**

The panel outcome-regression estimator averages, over treated units, the observed change minus a linear model for the change fitted by OLS among comparison units on the observed covariates (the paper states it uses models for the change rather than separate period models; with separate period models on the same comparison sample the fitted change model is algebraically identical). Its probability limit is E[p(Xps) * (f_reg(Wreg) - Z'beta*)]/E[p(Xps)], where beta* is the population OLS coefficient from regressing the change (conditional mean f_reg(Wreg); the time-invariant term cancels and the true ATT is 0) on (1,Z) under the comparison-unit distribution, i.e. weighted by (1-p). Exact Gauss-Hermite integration over the stated X~N(0,I4) distribution, with the transformed covariates standardized by their population moments, gives probability limits 0.000 (DGP1), 0.000 (DGP2), -2.131 (DGP3) and -7.315 (DGP4), versus Table 1 average biases -0.001, -0.001, -1.384 and -5.204. Monte Carlo standard errors from Table 1's own RMSE/bias pairs are 0.013 (DGP3) and 0.013 (DGP4), so the gaps of +0.747 and +2.111 are roughly 59 and 162 Monte Carlo standard errors; they cannot be simulation noise over 10,000 replications, and direct replications from the stated design give -2.10 (2,000 reps) and -7.27 (1,000 reps). Fitting the change model on all units instead of comparison units would give -0.30 and -2.22, so the printed values match neither the estimator as defined nor that variant either. As with the TWFE row, the printed Table 1 outcome-regression row in the misspecified designs is not reproducible from the design and estimator as described; the correction enlarges, rather than overturns, the reported failure of the outcome-only estimator under misspecification.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** When the outcome model is misspecified (designs 3 and 4), Table 1 reports that the outcome-regression-only estimator has average bias -1.384 in design 3 and -5.204 in design 4. Under the designs as described, with the outcome change modelled by linear regression on the observed covariates fitted among comparison units, the long-run biases are -2.13 and -7.31: the reported values understate the magnitude of this estimator's failure by roughly 35 percent in design 3 and 29 percent in design 4. The gaps are about 59 and 162 Monte Carlo standard errors over 10,000 replications, using the standard errors implied by Table 1's own root mean square errors. The same calculation correctly returns zero bias in designs 1 and 2, where the outcome model is correctly specified, as Table 1 reports. This does not overturn the qualitative conclusion that the outcome-only estimator fails when its model is wrong - the corrected biases are larger, so that conclusion is strengthened - but the printed magnitudes, and every comparison of bias sizes built on them in the discussion of the both-models-wrong design, are not the magnitudes the stated designs produce. My own replications from the stated design (1,000-2,000 draws) give -2.10 and -7.27, confirming the exact-integration values, so this is not a finite-sample artefact.
  - **Anchor (Table 1, outcome regression row, DGP3 and DGP4 columns, `table`, `parsed/paper.md`):**
    > $\widehat{\tau}^{reg}$ | -1.384 | -1.365 | 1.868 | 1514.4 | 0.800 | 4.816 |
  - **Anchor (Table 1, outcome regression row, DGP4 columns, `table`, `parsed/paper.md`):**
    > -5.204 | -5.171 | 5.364 | 1666.6 | 0.015 | 5.053 |
  - **Anchor (Simulation 1, definition of DGP3, `text`, `parsed/paper.md`):**
    > DGP3. \ Y_{0}\left( 0\right) & =f_{reg}\left( X\right) +v\left( X,D\right)
  - **Anchor (Simulation 1, description of estimator implementation, `text`, `parsed/paper.md`):**
    > consider OR models for $\Delta Y\,$ instead of OR models for $Y_{0}$ and $
  - **Anchor (Simulation 1, paragraph after the four designs, `text`, `parsed/paper.md`):**
    > working models are misspecified. The simulation results are presented in


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
