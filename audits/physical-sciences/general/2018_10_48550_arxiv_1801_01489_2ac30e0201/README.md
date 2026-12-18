# Audit Report: All Models are Wrong, but Many are Useful: Learning a Variable's Importance by Studying an Entire Class of Prediction Models Simultaneously

## Executive Summary

- **Paper ID:** `10_48550_arxiv_1801_01489_2ac30e0201`
- **Status:** `in_review`
- **Authors:** Aaron Fisher, Cynthia D Rudin, Francesca Dominici
- **Year:** 2018
- **Venue:** PubMed
- **Discipline:** Physical Sciences
- **DOI:** `10.48550/arxiv.1801.01489`
- **PMCID:** `PMC8323609`
- **arXiv ID:** `1801.01489`
- **Paper Type:** `methodological`
- **Identification Strategy:** No causal identification strategy; theoretical derivation of permutation-based Model Reliance (MR) and Model Class Reliance (MCR) bounds, bootstrap confidence intervals, simulations, and an observational application to Broward County COMPAS data with a prespecified RKHS linear model class and train/held-out split
- **Generated At:** 2026-12-18 02:46:36 UTC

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
| In Progress | 4 |
| Total Tickets | 7 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Section 4 (Model Class Reliance); Section 11 Conclusion]: Model Class Reliance (MCR) is proposed as the range of variable-importance values across all well-performing models in a prespecified class, giving a more comprehensive description of importance than a single model's variable importance because many models may fit well while relying on different covariates.
  > In this paper, we propose model class reliance (MCR) as the range of VI
values across all well-performing model in a prespecified class.
- **`C2`** [Abstract; Sections 3, 8 and Appendix B]: Permutation-based variable importance for a single model is derived to connect to U-statistics, conditional variable importance, conditional causal effects, and linear model coefficients, and probabilistic bounds for MCR are derived using a generalizable technique.
  > Specifically, we derive connections between
permutation importance estimates for a single prediction model, U-statistics, conditional
variable importance, conditional causal effects, and linear model coefficients.
- **`C3`** [Section 9.2 and 9.2.1 Simulations of Bootstrap Confidence Intervals; Figure 7]: In simulations under model misspecification, MCR-Linear bootstrap intervals gave proper coverage for reliance up to moderate nonlinearity (gamma = 0.3) where Standard-Linear began to break down, but both failed at gamma >= 0.4; Condition 21 (bootstrap coverage of population MCR) held conservatively with at least 95.9% of bootstrap CIs containing population-level MCR.
  > MCR-Linear gave proper coverage for up to moderate levels of misspecification (γ = 0.3),
where Standard-Linear began to break down (Figure 7).
- **`C4`** [Section 10.1 Results; Figure 8]: In the Broward County COMPAS application, race and sex (inadmissible variables) play a null-to-modest role: empirical MCR is [1.00, 1.56] with bootstrap 95% CI [1.00, 1.73], compared with reference-model MR of 1.09 and Algorithm Reliance of 0.94, implying under the stated assumptions that COMPAS reliance on race/sex or unmeasured proxies above 1.73 is inconsistent with the observed interval at the 5% level.
  > The MCR range for “inadmissible variables” is equal to [1.00,1.56], indicating that for
any model in FD,rk with empirical loss no more than ε above that of fref, the model’s loss
can increase by no more than 56% if race and sex are permuted.
- **`C5`** [Section 10.1 Results; Figure 8]: In the same COMPAS application, admissible variables (age, number of priors, felony indicator) are more important: empirical MCR is [1.77, 3.61] with bootstrap 95% CI [1.62, 3.96], compared with reference-model MR of 2.78 and Algorithm Reliance of 1.87.
  > For “admissible variables” the MCR range is equal to [1.77,3.61], with a 95% bootstrap
CI of [1.62, 3.96]. Under our assumptions, this implies if COMPAS relied on age, number
of priors, felony indication, or their unmeasured proxies by a factor lower than 1.77, then
intervals as high as what we observe would occur with probability < 0.05. This result is
consistent with Rudin et al. (2019), who find age to be highly predictive of COMPAS score.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_4dfb434f5ff6` | `sample_drift` | `HIGH` | sec:9_2_simulations_of_bootstrap_confidence_interval | max_N=2873 | min_analysis_N=400 (-2473, -86.1%) | Unexplained sample size drop from 2873 (sec:methods_7) to 400 (sec:9_2_simulations_of_bootstrap_confidence_interval): drop of 2473 observations (86.1%) with no nearby exclusion/attrition explanation. (`2,873 observations (sec:methods_7) -> n = 400 (sec:9_2_simulations_of_bootstrap_confidence_interval)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [HIGH] Admissible-variables 5% threshold uses the point estimate instead of the bootstrap interval bound (`tkt_798fe557bbe2`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 10.1 reports the admissible-variables range as [1.77, 3.61] with a 95% bootstrap interval of [1.62, 3.96], but then claims that reliance below 1.77 would produce intervals as high as observed with probability below 0.05. That threshold is the empirical lower bound, not the lower bound of the reported 95% interval. Values between 1.62 and 1.77 lie inside the reported interval, so they are not excluded at the 5% level by the paper's own interval. The analogous inadmissible claim correctly uses the interval endpoint (1.73, not the empirical upper bound 1.56). The correct admissible threshold from the reported interval is 1.62, so the stated threshold overstates the proven lower bound by 0.15 (about 9.3%). The qualitative conclusion that admissible variables matter more than no reliance survives, but the specific 5% exclusion claim for all values below 1.77 does not.

**Evidence Anchors:**
- **Location:** Section 10.1 Results, Figure 8 discussion (`text`, file `parsed/paper.md`)
> For “admissible variables” the MCR range is equal to [1.77,3.61], with a 95% bootstrap
> CI of [1.62, 3.96]. Under our assumptions, this implies if COMPAS relied on age, number
> of priors, felony indication, or their unmeasured proxies by a factor lower than 1.77, then
> intervals as high as what we observe would occur with probability < 0.05.
- **Location:** Section 10.1 Results, Figure 8 discussion (`text`, file `parsed/paper.md`)
> The bootstrap 95% CI for MCR on “inadmissible
> variables” is [1.00, 1.73]. Thus, under our assumptions, if COMPAS relied on sex, race, or
> their unmeasured proxies by a factor greater than 1.73, then intervals as low as what we
> observe would occur with probability < 0.05.

**Math / Logic Trace:**

1) Reported admissible empirical range = [1.77, 3.61] and reported 95% bootstrap interval = [1.62, 3.96]. 2) A 5% exclusion threshold obtained by inverting that interval must use the interval endpoint: on the lower side, 1.62. This is exactly how the parallel inadmissible sentence works: it uses the interval upper endpoint 1.73, not the empirical upper bound 1.56. 3) The admissible sentence instead uses 1.77, the empirical lower bound, ignoring the bootstrap widening from 1.77 down to 1.62. 4) Counterexample: 1.70 is below the claimed threshold 1.77 but satisfies 1.62 <= 1.70 <= 3.96, so 1.70 is inside the reported 95% interval and cannot be excluded at the 5% level by that interval. 5) Gap = 1.77 - 1.62 = 0.15; relative overstatement = 0.15 / 1.62 = 9.26%. Hence the claim for every reliance factor below 1.77 is unsupported; only values below 1.62 are excluded by the reported interval (on the paper's own inversion logic).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 10.1 reports the admissible-variables range as [1.77, 3.61] with a 95% bootstrap interval of [1.62, 3.96], but then claims that reliance below 1.77 would produce intervals as high as observed with probability below 0.05. That threshold is the empirical lower bound, not the lower bound of the reported 95% interval. Values between 1.62 and 1.77 lie inside the reported interval, so they are not excluded at the 5% level by the paper's own interval. The analogous inadmissible claim correctly uses the interval endpoint (1.73, not the empirical upper bound 1.56). The correct admissible threshold from the reported interval is 1.62, so the stated threshold overstates the proven lower bound by 0.15 (about 9.3%). The qualitative conclusion that admissible variables matter more than no reliance survives, but the specific 5% exclusion claim for all values below 1.77 does not.
  - **Anchor (Section 10.1 Results, Figure 8 discussion, `text`, `parsed/paper.md`):**
    > For “admissible variables” the MCR range is equal to [1.77,3.61], with a 95% bootstrap
    > CI of [1.62, 3.96]. Under our assumptions, this implies if COMPAS relied on age, number
    > of priors, felony indication, or their unmeasured proxies by a factor lower than 1.77, then
    > intervals as high as what we observe would occur with probability < 0.05.
  - **Anchor (Section 10.1 Results, Figure 8 discussion, `text`, `parsed/paper.md`):**
    > The bootstrap 95% CI for MCR on “inadmissible
    > variables” is [1.00, 1.73]. Thus, under our assumptions, if COMPAS relied on sex, race, or
    > their unmeasured proxies by a factor greater than 1.73, then intervals as low as what we
    > observe would occur with probability < 0.05.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed independently in Section 10.1. The admissible empirical MCR range is [1.77, 3.61] and its reported 95% bootstrap CI is [1.62, 3.96], yet the 5% exclusion sentence uses 1.77, the empirical lower bound, instead of the CI lower endpoint 1.62. The parallel inadmissible sentence correctly uses its CI endpoint 1.73 rather than the empirical upper bound 1.56, establishing the paper's own inversion convention; Section 9.2 likewise defines the CI lower endpoint from the bootstrap distribution of MCR- values. A value such as 1.70 is below the claimed 1.77 threshold but lies inside [1.62, 3.96], so it is not excluded at the 5% level by the reported interval. The gap is 1.77 - 1.62 = 0.15 (0.15/1.62 = 9.26% relative to the correct threshold). I checked Section 10.2 (Discussion & Limitations), the Section 11 conclusion, the left-truncation note/Appendix A.2, and all occurrences of 1.77/1.62 in the paper: no footnote or appendix supplies an alternative 5th-percentile/bootstrap distribution that would justify 1.77 as the 5% threshold; 1.77 appears only as the empirical MCR- lower bound. The qualitative point that admissible reliance exceeds 1 survives (1.62 > 1), but the specific claim for every factor below 1.77 is unsupported; the CI-based threshold is 1.62.
  - **Anchor (Section 10.1 Results, Figure 8 discussion, `text`, `parsed/paper.md`):**
    > For “admissible variables” the MCR range is equal to [1.77,3.61], with a 95% bootstrap
    > CI of [1.62, 3.96]. Under our assumptions, this implies if COMPAS relied on age, number
    > of priors, felony indication, or their unmeasured proxies by a factor lower than 1.77, then
    > intervals as high as what we observe would occur with probability < 0.05.
  - **Anchor (Section 10.1 Results, Figure 8 discussion, `text`, `parsed/paper.md`):**
    > The bootstrap 95% CI for MCR on “inadmissible
    > variables” is [1.00, 1.73]. Thus, under our assumptions, if COMPAS relied on sex, race, or
    > their unmeasured proxies by a factor greater than 1.73, then intervals as low as what we
    > observe would occur with probability < 0.05.

### [HIGH] Impossible covariate distribution in the Section 9.2 simulation: zero variances paired with covariance 1/4 (`tkt_cb7109e7e133`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Section 9.2 simulation says each of the two inputs has variance 0 but covariance 1/4 with the other. No pair of random variables can have those values: zero variance means each input is always 0, so the two inputs cannot move together at all. Taken literally, the true regression function is always 0, the noise variance and the threshold epsilon are both 0, and the outcome is always 0, so the reliance measure plotted in Figure 7 is undefined (it divides by a zero loss). The simulation behind Figure 7 therefore cannot be reproduced from the paper as written. Variance 1 for each input would be a valid, plausible intended specification, but the paper does not state that, and its code statement covers Sections 9.1 and 10 rather than this simulation, so a correction naming the values actually used is needed.

**Evidence Anchors:**
- **Location:** Section 9.2, page 37 (`text`)
> multivariate normal distribution with E(X1) = E(X2) = 0, Var(X1) = Var(X2) = 0, and
- **Location:** Section 9.2, page 37 (`text`)
> Cov(X1, X2) = 1/4; and E is a normally distributed noise variable with mean zero and
- **Location:** Section 9.2, page 37 (`text`)
> E := Var(f0(X)). We consider sample sizes of n = 400 and 800, of which
- **Location:** Section 9.2, page 37 (`text`)
> We set the performance threshold ε equal to 0.1 × σ2
- **Location:** Appendix A.1, Code (`text`)
> R code for our example in Section 9.1 and analysis in Section 10 is available at https:

**Math / Logic Trace:**

Step 1 (Cauchy-Schwarz): |Cov(X1,X2)| <= sqrt(Var(X1)*Var(X2)) = sqrt(0*0) = 0, which contradicts the printed Cov = 1/4. Step 2: the printed covariance matrix [[0, 1/4],[1/4, 0]] has determinant -0.0625 and eigenvalues -0.25 and +0.25, so it is not positive semidefinite; no multivariate normal (indeed no random vector) has these moments. Step 3 (literal consequences): mean 0 with variance 0 implies X1 = X2 = 0 almost surely, hence f0(X) = 0, Var(f0(X)) = 0, sigma_E^2 = 0, epsilon = 0.1*sigma_E^2 = 0, and Y = 0 almost surely; model reliance for f0 then divides by an expected loss of 0 and is undefined. So Figure 7 cannot have been generated from the distribution as printed. (With Var = 1 each, Cov = 1/4 would be a valid correlation of 0.25, which suggests a plausible intended value, but that is not what the paper states.)

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Section 9.2 simulation says each of the two inputs has variance 0 but covariance 1/4 with the other. No pair of random variables can have those values: zero variance means each input is always 0, so the two inputs cannot move together at all. Taken literally, the true regression function is always 0, the noise variance and the threshold epsilon are both 0, and the outcome is always 0, so the reliance measure plotted in Figure 7 is undefined (it divides by a zero loss). The simulation behind Figure 7 therefore cannot be reproduced from the paper as written. Variance 1 for each input would be a valid, plausible intended specification, but the paper does not state that, and its code statement covers Sections 9.1 and 10 rather than this simulation, so a correction naming the values actually used is needed.
  - **Anchor (Section 9.2, page 37, `text`):**
    > multivariate normal distribution with E(X1) = E(X2) = 0, Var(X1) = Var(X2) = 0, and
  - **Anchor (Section 9.2, page 37, `text`):**
    > Cov(X1, X2) = 1/4; and E is a normally distributed noise variable with mean zero and
  - **Anchor (Section 9.2, page 37, `text`):**
    > E := Var(f0(X)). We consider sample sizes of n = 400 and 800, of which
  - **Anchor (Section 9.2, page 37, `text`):**
    > We set the performance threshold ε equal to 0.1 × σ2
  - **Anchor (Appendix A.1, Code, `text`):**
    > R code for our example in Section 9.1 and analysis in Section 10 is available at https:
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in Section 9.2: the printed specification Var(X1)=Var(X2)=0 together with Cov(X1,X2)=1/4 is mathematically impossible. Cauchy-Schwarz gives |Cov| <= sqrt(0*0)=0, contradicting 0.25, and the printed matrix [[0,1/4],[1/4,0]] has determinant -0.0625 (eigenvalues -0.25 and +0.25), so it is not positive semidefinite and no random vector has these moments. I searched the Discussion/Limitations (Sections 10.2 and 11), footnotes, Appendix A.1, and the full text for a correction: the only Var(X1)=Var(X2)=0 statement is this Section 9.2 line, no Var=1 value is stated for Section 9.2 (the Var=1 values in Section 9.1 are for the different conditional distribution X|Y=-1 in the toy example and do not correct Section 9.2), and the Appendix A.1 code statement covers Sections 9.1 and 10 only, not this simulation. Taken literally, mean 0 with variance 0 forces X1=X2=0 almost surely, f0(X)=0, sigma_E^2=Var(f0(X))=0 and epsilon=0.1*sigma_E^2=0, so reliance (a ratio with expected loss in the denominator) is undefined and Figure 7 cannot be reproduced from the paper as written. Var=1 each (correlation 0.25) would be a valid plausible intended value, but the paper does not state it, so a correction naming the values actually used is required. Major, not critical: the flaw destroys reproducibility of the printed simulation, but does not by itself prove the plotted results (presumably generated under some valid specification) are wrong.
  - **Anchor (Section 9.2, page 37, `text`):**
    > multivariate normal distribution with E(X1) = E(X2) = 0, Var(X1) = Var(X2) = 0, and
  - **Anchor (Section 9.2, page 37, `text`):**
    > Cov(X1, X2) = 1/4; and E is a normally distributed noise variable with mean zero and
  - **Anchor (Section 9.2, page 37, `text`):**
    > E := Var(f0(X)). We consider sample sizes of n = 400 and 800, of which
  - **Anchor (Section 9.2, page 37, `text`):**
    > We set the performance threshold ε equal to 0.1 × σ2
  - **Anchor (Appendix A.1, Code, `text`):**
    > R code for our example in Section 9.1 and analysis in Section 10 is available at https:
  - **Verification Command (`analysis`):** `python3 -c 'import math; var1=0.0; var2=0.0; cov=0.25; print("CauchySchwarz bound", math.sqrt(var1*var2)); print("printed Cov", cov); print("determinant", var1*var2-cov*cov)'` (exit `0` — Prints CauchySchwarz bound 0.0, printed Cov 0.25, determinant -0.0625: the bound 0 contradicts Cov=0.25 and the negative determinant confirms the printed covariance matrix is impossible.)

### [LOW] No Monte Carlo repetition count or uncertainty reported for the Figure 7 coverage and Condition 21 (95.9%) claims (`tkt_5339d9ef13c4`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 9.2.1 reports coverage rates in Figure 7 and says Condition 21 held 'conservatively' because at least 95.9% of intervals contained the population-level interval. But the paper never reports how many simulation repetitions were run in each scenario (the 500 it mentions is the number of bootstrap resamples used to build each single interval, not the number of repetitions of the whole experiment), and it provides no table of the coverage rates or interval widths behind Figure 7; the statement that MCR intervals were typically 2-4 times larger is likewise given without any widths. The gap between the reported 95.9% and the nominal 95% level is only 0.9 percentage points, which is smaller than ordinary simulation noise unless roughly 1,865 or more repetitions per scenario were used. Readers therefore cannot tell whether the 'proper coverage' and 'holds conservatively' claims are statistically supported or just simulation noise.

**Evidence Anchors:**
- **Location:** Section 9.2.1, page 37 (`text`)
> MCR-Linear gave proper coverage for up to moderate levels of misspecification (γ = 0.3),
- **Location:** Section 9.2, page 37 (`text`)
> across b = 1, . . . , 500.
- **Location:** Figure 7 caption, page 38 (`text`)
> aim to have at least 95% coverage for each scenario (dashed horizontal line).
- **Location:** Section 9.2.1, page 38 (`text`)
> Linear were typically larger than intervals for Standard-Linear by a factor of approximately
- **Location:** Section 9.2.1, page 38 (`text`)
> appears to hold conservatively for all scenarios studied–within each scenario, at least 95.9%
- **Location:** Section 9.2.1, page 38 (`text`)
> of bootstrap CIs contained population-level MCR.

**Math / Logic Trace:**

For a coverage proportion p estimated from R independent simulation repetitions, the Monte Carlo standard error is sqrt(p(1-p)/R). With the reported p = 0.959 versus the nominal 0.95 (difference 0.9 percentage points): R=100 gives SE 1.98 points (z=0.45), R=500 gives 0.89 points (z=1.01), R=1000 gives 0.63 points (z=1.44), and the excess reaches z=1.96 only at R=1865 repetitions in a single scenario. The repetition count R is nowhere reported in Section 9.2 or Figure 7 (500 is the inner bootstrap count per interval), and the 95.9% figure itself does not pin R down (the smallest R that can round to 95.9% is 49). Hence the 'holds conservatively' and 'proper coverage' conclusions cannot be assessed from what is reported; this is a reporting flaw that weakens, but does not by itself overturn, the qualitative Figure 7 pattern.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 9.2.1 reports coverage rates in Figure 7 and says Condition 21 held 'conservatively' because at least 95.9% of intervals contained the population-level interval. But the paper never reports how many simulation repetitions were run in each scenario (the 500 it mentions is the number of bootstrap resamples used to build each single interval, not the number of repetitions of the whole experiment), and it provides no table of the coverage rates or interval widths behind Figure 7; the statement that MCR intervals were typically 2-4 times larger is likewise given without any widths. The gap between the reported 95.9% and the nominal 95% level is only 0.9 percentage points, which is smaller than ordinary simulation noise unless roughly 1,865 or more repetitions per scenario were used. Readers therefore cannot tell whether the 'proper coverage' and 'holds conservatively' claims are statistically supported or just simulation noise.
  - **Anchor (Section 9.2.1, page 37, `text`):**
    > MCR-Linear gave proper coverage for up to moderate levels of misspecification (γ = 0.3),
  - **Anchor (Section 9.2, page 37, `text`):**
    > across b = 1, . . . , 500.
  - **Anchor (Figure 7 caption, page 38, `text`):**
    > aim to have at least 95% coverage for each scenario (dashed horizontal line).
  - **Anchor (Section 9.2.1, page 38, `text`):**
    > Linear were typically larger than intervals for Standard-Linear by a factor of approximately
  - **Anchor (Section 9.2.1, page 38, `text`):**
    > appears to hold conservatively for all scenarios studied–within each scenario, at least 95.9%
  - **Anchor (Section 9.2.1, page 38, `text`):**
    > of bootstrap CIs contained population-level MCR.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified as a reporting flaw. Section 9.2.1 and Figure 7 report coverage rates, describe MCR-Linear as giving proper coverage up to gamma=0.3 and both methods failing at gamma>=0.4, state MCR intervals were typically 2-4 times larger, and state Condition 21 held conservatively because within each scenario at least 95.9% of bootstrap CIs contained population-level MCR. I searched Sections 9.2-9.2.1, the Figure 7 caption, the Discussion/Limitations, Appendix A.1, footnotes, and the full text (repetitions/repeated/runs/Monte Carlo/simulation count): no number of Monte Carlo repetitions of the whole experiment per scenario is ever reported, and no table of coverage rates or interval widths behind Figure 7 is provided. The only 500s in Section 9.2 are inner bootstrap resamples used to build each single interval (across b=1,...,500), not repetitions of the experiment. Recomputing the Monte Carlo error myself: for p=0.959 versus the nominal 0.95, excess 0.9 points, SE=sqrt(p(1-p)/R) is 1.98 points at R=100 (z=0.45), 0.89 at R=500 (z=1.01), 0.63 at R=1000 (z=1.44), reaching z=1.96 only at R=1865 repetitions in a single scenario, and the smallest R that can round to 95.9% is 49 (47/49). Without R, readers cannot judge whether proper coverage / holds conservatively are supported or simulation noise. The R1 ticket's minor tier is correctly calibrated: this weakens confidence in the precise coverage claims but does not by itself overturn the qualitative Figure 7 pattern, and no text in the paper addresses the omission.
  - **Anchor (Section 9.2.1, page 37, `text`):**
    > MCR-Linear gave proper coverage for up to moderate levels of misspecification (γ = 0.3),
  - **Anchor (Section 9.2, page 37, `text`):**
    > across b = 1, . . . , 500.
  - **Anchor (Figure 7 caption, page 38, `text`):**
    > aim to have at least 95% coverage for each scenario (dashed horizontal line).
  - **Anchor (Section 9.2.1, page 38, `text`):**
    > Linear were typically larger than intervals for Standard-Linear by a factor of approximately
  - **Anchor (Section 9.2.1, page 38, `text`):**
    > appears to hold conservatively for all scenarios studied–within each scenario, at least 95.9%
  - **Anchor (Section 9.2.1, page 38, `text`):**
    > of bootstrap CIs contained population-level MCR.
  - **Verification Command (`analysis`):** `python3 -c 'import math; p=0.959; nom=0.95; print("excess pp", round((p-nom)*100,1)); [print(R, round(math.sqrt(p*(1-p)/R)*100,2), round((p-nom)/math.sqrt(p*(1-p)/R),2)) for R in (100,500,1000)]; print("R_needed_z1.96", math.ceil(p*(1-p)*(1.96/(p-nom))**2))'` (exit `0` — Prints excess 0.9 percentage points; Monte Carlo SE/z of 1.98/0.45 at R=100, 0.89/1.01 at R=500, 0.63/1.44 at R=1000; and R_needed_z1.96 = 1865, confirming the 95.9% excess cannot be judged without the undisclosed repetition count.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (4)

### [HIGH] Lemma 18 RKHS loss bound has the wrong sign on mu in the upper-endpoint term (`tkt_a0b34ad10097`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 7.4.2 (Lemma 18) claims that the RKHS model class satisfies the bounded-loss assumption with an explicit constant Bind. The second term of that constant uses (largest outcome + (mu + sqrt(rD*rk)))^2. But an RKHS model in the class can output as little as mu - sqrt(rD*rk), so the worst loss at the largest outcome uses (largest outcome - mu + sqrt(rD*rk))^2, with the opposite sign on mu. When mu is negative the printed bound can be below the actual loss, so it is not a valid upper bound. For example, with mu = -0.5, outcomes in [-1, 1] and sqrt(rD*rk) = 0, the printed Bind is 0.25 while the constant model predicting -0.5 loses 2.25 at outcome 1. For mu at least 0 the printed term is conservative, which is why positive-outcome uses are unaffected, but the lemma as stated is false in general and any finite-sample bound fed an understated Bind is anti-conservative.

**Evidence Anchors:**
- **Location:** Section 7.4.2, Lemma 18 statement (`text`, file `parsed/paper.md`)
> Lemma 18 (Loss upper bound for regression in a RKHS) Assume that Y is bounded within
- **Location:** Section 7.4.2, Lemma 18 Bind formula, second (largest-outcome) term (`text`, file `parsed/paper.md`)
> y∈Y (y) + (μ + √rDrk)
- **Location:** Section 7.4.2, Lemma 18 conclusion (`text`, file `parsed/paper.md`)
> Thus, for regression models in a RKHS, we can satisfy Assumption 1 for all models in
- **Location:** Appendix C.8, proof of Lemma 18 (`appendix`, file `parsed/paper.md`)
> . The smallest possible model output will similarly be lower bounded by

**Math / Logic Trace:**

1) By construction an RKHS model is f(x) = mu + v(x)'alpha with alpha'KD*alpha <= rk and v(x)'KD^{-1}v(x) <= rD, so by Cauchy-Schwarz in the KD inner product the output lies in [mu - S, mu + S] where S = sqrt(rD*rk). 2) The worst squared loss over outcomes in [y_min, y_max] and outputs in that interval is max{(y_min-(mu+S))^2, (y_max-(mu-S))^2}; the second term is (y_max - mu + S)^2. 3) Lemma 18 instead prints (y_max + (mu+S))^2 = (y_max + mu + S)^2, i.e. it negates mu as well as S in the lower output endpoint; Appendix C.8 makes the same sign slip when it states the smallest output bound. 4) Counterexample: mu = -0.5, S = 0 (rk = 0), Y in [-1,1]. Printed Bind = max{(-1+0.5)^2, (1-0.5)^2} = 0.25. The model is forced to predict mu = -0.5, and at y = 1 its loss is (1+0.5)^2 = 2.25 > 0.25. 5) Hence the printed constant does not upper-bound individual losses, so Assumption 1 is not established by this lemma for negative mu, and downstream bounds using this Bind (Qout/Qin-type terms) can be too narrow.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 7.4.2 (Lemma 18) claims that the RKHS model class satisfies the bounded-loss assumption with an explicit constant Bind. The second term of that constant uses (largest outcome + (mu + sqrt(rD*rk)))^2. But an RKHS model in the class can output as little as mu - sqrt(rD*rk), so the worst loss at the largest outcome uses (largest outcome - mu + sqrt(rD*rk))^2, with the opposite sign on mu. When mu is negative the printed bound can be below the actual loss, so it is not a valid upper bound. For example, with mu = -0.5, outcomes in [-1, 1] and sqrt(rD*rk) = 0, the printed Bind is 0.25 while the constant model predicting -0.5 loses 2.25 at outcome 1. For mu at least 0 the printed term is conservative, which is why positive-outcome uses are unaffected, but the lemma as stated is false in general and any finite-sample bound fed an understated Bind is anti-conservative.
  - **Anchor (Section 7.4.2, Lemma 18 statement, `text`, `parsed/paper.md`):**
    > Lemma 18 (Loss upper bound for regression in a RKHS) Assume that Y is bounded within
  - **Anchor (Section 7.4.2, Lemma 18 Bind formula, second (largest-outcome) term, `text`, `parsed/paper.md`):**
    > y∈Y (y) + (μ + √rDrk)
  - **Anchor (Section 7.4.2, Lemma 18 conclusion, `text`, `parsed/paper.md`):**
    > Thus, for regression models in a RKHS, we can satisfy Assumption 1 for all models in
  - **Anchor (Appendix C.8, proof of Lemma 18, `appendix`, `parsed/paper.md`):**
    > . The smallest possible model output will similarly be lower bounded by

### [LOW] Theorem 4 proof uses exponent n instead of 2*floor(n/2) in the U-statistic Hoeffding bound (`tkt_358ba9c48b88`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Appendix B.3 (Line B.15), the proof of Theorem 4 bounds the deviation of the switched-loss estimator, a degree-2 U-statistic, with an exponent proportional to n. The Hoeffding result it cites (Hoeffding 1963 Eq. 5.7; Serfling 1980 Theorem A) gives the exponent with 2*floor(n/2) in place of n. The two agree for even n but differ for odd n, where the cited bound is weaker by one factor. With the proof's own numbers at n = 3 and delta = 0.05, the claimed switched-loss term is delta/3 = 0.0167 while the cited inequality only yields 0.0822, so the total failure bound actually proven is about 0.116 rather than the stated 0.05. The same exponent is used again in the uniform switched-loss bound in Appendix B.5.4. This is a proof-constant gap for odd sample sizes only; the actual probabilities may still satisfy the stated bound by a sharper argument, and the empirical bootstrap intervals do not use these constants.

**Evidence Anchors:**
- **Location:** Appendix B.3.3, proof of Theorem 4 (`appendix`, file `parsed/paper.md`)
> In Line B.15, above, recall that ˆeorig(f+,ε) and ˆeswitch(f+,ε) are both U-statistics. Note
- **Location:** Appendix B.3.3, citation for Line B.15 (`appendix`, file `parsed/paper.md`)
> This allows us to apply Eq 5.7 of Hoeffding, 1963 (see also Eq 1 on page 201 of Serfling,
- **Location:** Appendix B.3, Line B.15 right-hand side (`appendix`, file `parsed/paper.md`)
> from Hoeffding’s bound
- **Location:** Appendix B.5.4, uniform switched-loss bound (`appendix`, file `parsed/paper.md`)
> In Line B.34, above, we apply Eq 5.7 of Hoeffding, 1963 (see also Eq 1 on page 201 of

**Math / Logic Trace:**

1) The proof sets the switched-loss threshold t = Bind*sqrt(log(6/delta)/n) and in Line B.15 evaluates its probability by 2*exp(-n*t^2/Bind^2) = 2*exp(-log(6/delta)) = delta/3. 2) For a degree-2 U-statistic, Hoeffding Eq. 5.7 (as in Serfling Theorem A) states P(|U-theta| > t) <= 2*exp(-2*floor(n/2)*t^2/(range)^2). 3) For even n, 2*floor(n/2) = n and the proof's arithmetic is correct; for odd n, 2*floor(n/2) = n-1, so the cited bound gives 2*exp(-(n-1)*log(6/delta)/n) = 2*(delta/6)^((n-1)/n) > delta/3. 4) Numerically, n = 3, delta = 0.05: cited term = 0.0822 versus claimed 0.0167; adding the delta/3 from Step 1 and the correctly computed original-loss term delta/3 gives a proven total of 0.1156 > 0.05. 5) Therefore, for odd n the stated delta-level guarantee of Theorems 4 (and the analogous uniform bound behind Theorem 5) is not established by the cited inequality, although the statement itself might be recoverable with a sharper argument.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Appendix B.3 (Line B.15), the proof of Theorem 4 bounds the deviation of the switched-loss estimator, a degree-2 U-statistic, with an exponent proportional to n. The Hoeffding result it cites (Hoeffding 1963 Eq. 5.7; Serfling 1980 Theorem A) gives the exponent with 2*floor(n/2) in place of n. The two agree for even n but differ for odd n, where the cited bound is weaker by one factor. With the proof's own numbers at n = 3 and delta = 0.05, the claimed switched-loss term is delta/3 = 0.0167 while the cited inequality only yields 0.0822, so the total failure bound actually proven is about 0.116 rather than the stated 0.05. The same exponent is used again in the uniform switched-loss bound in Appendix B.5.4. This is a proof-constant gap for odd sample sizes only; the actual probabilities may still satisfy the stated bound by a sharper argument, and the empirical bootstrap intervals do not use these constants.
  - **Anchor (Appendix B.3.3, proof of Theorem 4, `appendix`, `parsed/paper.md`):**
    > In Line B.15, above, recall that ˆeorig(f+,ε) and ˆeswitch(f+,ε) are both U-statistics. Note
  - **Anchor (Appendix B.3.3, citation for Line B.15, `appendix`, `parsed/paper.md`):**
    > This allows us to apply Eq 5.7 of Hoeffding, 1963 (see also Eq 1 on page 201 of Serfling,
  - **Anchor (Appendix B.3, Line B.15 right-hand side, `appendix`, `parsed/paper.md`):**
    > from Hoeffding’s bound
  - **Anchor (Appendix B.5.4, uniform switched-loss bound, `appendix`, `parsed/paper.md`):**
    > In Line B.34, above, we apply Eq 5.7 of Hoeffding, 1963 (see also Eq 1 on page 201 of

### [LOW] Equation 7.9 imposes a strict RKHS constraint that excludes boundary models in Equation 7.6 (`tkt_1430d4d89366`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 7.4 defines the RKHS class by the closed constraint that the model's RKHS norm is at most rk, and Equation 7.7 defines that quantity as alpha'KD*alpha, so models with alpha'KD*alpha exactly equal to rk are included. The equivalent minimization problem in Equations 7.8-7.9, however, imposes the strict constraint alpha'KD*alpha < rk. Boundary models are precisely where a regularized optimum (and often an extreme MCR model) typically lies, and over the open set the problem may have an infimum but no minimizer, while the binary-search lemmas require an actual minimizer. The infimum value is unchanged by continuity, so this is a formulation inconsistency - Equation 7.9 should use at most rk - rather than a change to the optimal value.

**Evidence Anchors:**
- **Location:** Section 7.4, Equation 7.6 definition of the RKHS class (`text`, file `parsed/paper.md`)
> ∥fα∥k ≤rk,
- **Location:** Section 7.4, text introducing Equation 7.7 (`text`, file `parsed/paper.md`)
> Above, the norm ∥fα∥k is defined as
- **Location:** Section 7.4.1, Equation 7.9 (`text`, file `parsed/paper.md`)
> α′KDα < rk.
- **Location:** Section 7.4.1, equivalence claim for Equations 7.8-7.9 (`text`, file `parsed/paper.md`)
> minimizing the linear combination ξorigˆeorig(fα)+ξswitchˆeswitch(fα) over FD,rk is equivalent to the minimization problem

**Math / Logic Trace:**

1) Eq. 7.6: the class is {f_alpha : ||f_alpha||_k <= rk}. Eq. 7.7 defines ||f_alpha||_k as alpha'KD*alpha, so the class includes every alpha with alpha'KD*alpha = rk. 2) Eq. 7.9 instead constrains alpha'KD*alpha < rk, a strictly smaller, open feasible set; the text nevertheless calls the two problems equivalent. 3) One-dimensional instance of the Eq. 7.8 form, KD = 1, rk = 1, objective (alpha-2)^2: the closed problem is minimized at the boundary alpha = 1 with value 1, which Eq. 7.6 includes and Eq. 7.9 excludes; over alpha < 1 the objective decreases toward 1 as alpha approaches 1 but never attains it. 4) Lemmas 9 and 13 and the Section 2 standing assumption that argmin solutions exist require an attained minimizer g, so as printed the RKHS computation problem does not always supply the object the binary search needs; with <= in place of < the two formulations coincide.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 7.4 defines the RKHS class by the closed constraint that the model's RKHS norm is at most rk, and Equation 7.7 defines that quantity as alpha'KD*alpha, so models with alpha'KD*alpha exactly equal to rk are included. The equivalent minimization problem in Equations 7.8-7.9, however, imposes the strict constraint alpha'KD*alpha < rk. Boundary models are precisely where a regularized optimum (and often an extreme MCR model) typically lies, and over the open set the problem may have an infimum but no minimizer, while the binary-search lemmas require an actual minimizer. The infimum value is unchanged by continuity, so this is a formulation inconsistency - Equation 7.9 should use at most rk - rather than a change to the optimal value.
  - **Anchor (Section 7.4, Equation 7.6 definition of the RKHS class, `text`, `parsed/paper.md`):**
    > ∥fα∥k ≤rk,
  - **Anchor (Section 7.4, text introducing Equation 7.7, `text`, `parsed/paper.md`):**
    > Above, the norm ∥fα∥k is defined as
  - **Anchor (Section 7.4.1, Equation 7.9, `text`, `parsed/paper.md`):**
    > α′KDα < rk.
  - **Anchor (Section 7.4.1, equivalence claim for Equations 7.8-7.9, `text`, `parsed/paper.md`):**
    > minimizing the linear combination ξorigˆeorig(fα)+ξswitchˆeswitch(fα) over FD,rk is equivalent to the minimization problem

### [LOW] Lemma 24 ratio bound is false as stated without nonnegativity of the switched losses (`tkt_a951ade6834c`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Appendix B.2 (Lemma 24) states a bound on the difference between two ratios for arbitrary real constants, assuming only that the denominators are at least a positive constant and the numerators are at most another constant. As stated it is false: with borig = 1, Bswitch = 10, error tolerances 9 and 9, denominators 10 and 1, and numerators -91 and -100 (all hypotheses satisfied), the ratio difference is 90.9 while the lemma's bound is 9.9. The proof's interval step implicitly treats the numerators as nonnegative, which is true for the paper's nonnegative losses, so the intended applications in Theorems 4 and 5 are not affected; but the lemma needs the extra condition 0 <= Z, muZ to be correct as written.

**Evidence Anchors:**
- **Location:** Appendix B.2, Lemma 24 statement (`appendix`, file `parsed/paper.md`)
> Lemma 24 Let X, Z, μX, μZ, kX, kZ ∈R be constants satisfying |Z −μZ| ≤kZ and |X −μX| ≤
- **Location:** Appendix B.2, Lemma 24 ratio-bound hypotheses (`appendix`, file `parsed/paper.md`)
> Further, if there exists constants borig and Bswitch such that 0 < borig ≤X, μX and
- **Location:** Appendix B.2, proof of Lemma 24 (`appendix`, file `parsed/paper.md`)
> Showing Eq B.7, let AZ = max(Z, μZ), aX = min(X, μX), dZ = |Z −μZ|, and dX =

**Math / Logic Trace:**

1) Lemma 24 asserts |Z/X - muZ/muX| <= qratio(kZ,kX) = Bswitch/borig - (Bswitch-kZ)/(borig+kX) whenever |Z-muZ| <= kZ, |X-muX| <= kX, 0 < borig <= X,muX and Z,muZ <= Bswitch. 2) Take borig=1, Bswitch=10, kX=kZ=9, X=10, muX=1, Z=-91, muZ=-100. All hypotheses hold (|X-muX|=9, |Z-muZ|=9, bounds satisfied), and qratio = 10 - (10-9)/(1+9) = 9.9. 3) But |Z/X - muZ/muX| = |-9.1 - (-100)| = 90.9 > 9.9, contradicting the lemma. 4) The failure is in the proof's claim that both ratios lie in the interval [min(Z,muZ)/max(X,muX), max(Z,muZ)/min(X,muX)]: with negative numerators this ordering reverses, and the width maximization that follows needs AZ-dZ >= 0. 5) Adding the condition 0 <= Z,muZ (satisfied by switched losses under the paper's nonnegative loss definition in Section 2) repairs the lemma; without it the statement is incorrect.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Appendix B.2 (Lemma 24) states a bound on the difference between two ratios for arbitrary real constants, assuming only that the denominators are at least a positive constant and the numerators are at most another constant. As stated it is false: with borig = 1, Bswitch = 10, error tolerances 9 and 9, denominators 10 and 1, and numerators -91 and -100 (all hypotheses satisfied), the ratio difference is 90.9 while the lemma's bound is 9.9. The proof's interval step implicitly treats the numerators as nonnegative, which is true for the paper's nonnegative losses, so the intended applications in Theorems 4 and 5 are not affected; but the lemma needs the extra condition 0 <= Z, muZ to be correct as written.
  - **Anchor (Appendix B.2, Lemma 24 statement, `appendix`, `parsed/paper.md`):**
    > Lemma 24 Let X, Z, μX, μZ, kX, kZ ∈R be constants satisfying |Z −μZ| ≤kZ and |X −μX| ≤
  - **Anchor (Appendix B.2, Lemma 24 ratio-bound hypotheses, `appendix`, `parsed/paper.md`):**
    > Further, if there exists constants borig and Bswitch such that 0 < borig ≤X, μX and
  - **Anchor (Appendix B.2, proof of Lemma 24, `appendix`, `parsed/paper.md`):**
    > Showing Eq B.7, let AZ = max(Z, μZ), aX = min(X, μX), dZ = |Z −μZ|, and dX =


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
