# Audit Report: What's Trending in Difference-in-Differences? A Synthesis of the Recent Econometrics Literature

## Executive Summary

- **Paper ID:** `arxiv_2201_01194_ec2f132e20`
- **Status:** `in_review`
- **Authors:** Jonathan Roth, Pedro H. C. Sant'Anna, Alyssa Bilinski, John Poe
- **Year:** 2022
- **Venue:** Journal of Econometrics
- **Discipline:** Physical Sciences
- **DOI:** `10.1016/j.jeconom.2023.03.008`
- **arXiv ID:** `2201.01194`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Difference-in-differences under parallel trends and no anticipation; two-way fixed effects in the canonical two-period model and heterogeneity-robust staggered DiD estimators using clean control groups
- **Generated At:** 2026-12-17 22:52:43 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 1 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 1 |
| Total Tickets | 2 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Introduction; The Basic Model]: In the canonical two-period DiD model, parallel trends plus no anticipation identify the ATT as the difference in outcome changes between treated and comparison groups, and the TWFE OLS coefficient equals that DiD estimand.
  > Together, these assumptions allow us to identify the average treatment effect on the treated (ATT).
- **`C2`** [Relaxing assumptions on treatment assignment and timing - Interpreting the estimand of two-way fixed effects models (Static TWFE); Introduction]: With staggered timing and heterogeneous treatment effects, static TWFE makes forbidden comparisons using already-treated units as controls, can place negative weights on some effects, and can yield a coefficient with the opposite sign to all individual treatment effects.
  > When treatment effects are heterogeneous, these ``forbidden'' comparisons potentially lead to severe drawbacks such as TWFE coefficients having the opposite sign of all individual-level treatment effects due to ``negative weighting'' problems.
- **`C3`** [Relaxing assumptions on treatment assignment and timing - Interpreting the estimand of two-way fixed effects models (Dynamic TWFE)]: Dynamic/event-study TWFE is interpretable with heterogeneity only in time since treatment, but under cohort-varying dynamic effects its coefficients can receive negative weights and cross-lag contamination, so pre-treatment leads need not be zero even under parallel trends.
  > Like the static specification, the dynamic specification thus fails to yield sensible estimates of dynamic causal effects under heterogeneity across cohorts.
- **`C4`** [Relaxing assumptions on treatment assignment and timing - New Estimators For Staggered Timing and Recommendations; Table 1] (Tables: table_1): Heterogeneity-robust staggered DiD estimators (e.g. Callaway-Sant'Anna group-time ATT aggregation and imputation estimators) avoid forbidden comparisons, use researcher-specified weights and transparent clean control groups (never-treated or not-yet-treated), and should be preferred when effect heterogeneity is not ruled out; implementing software is listed in Table 1.
  > These methods allow one to estimate a well-defined causal parameter (under parallel trends), with transparent weights and transparent comparison groups (e.g. not-yet-treated or never-treated units).
- **`C5`** [Relaxing or allowing the parallel trends assumption to be violated - Parallel trends conditional on covariates, Testing for pre-existing trends, Issues with testing for pre-trends, Robust inference and sensitivity analysis, and Recommendations] (Tables: table_1): Parallel trends may hold only conditionally or be violated; insignificant pre-trends do not prove parallel trends (low power), conditioning on passing a pre-test creates pre-test bias, and the paper recommends power assessment, doubly-robust conditional DiD where appropriate, event-study plots and formal sensitivity/breakdown analysis (e.g. HonestDiD) rather than relying on pre-tests alone.
  > First, the absence of a significant pre-trend does not necessarily imply that parallel trends holds; in fact, these tests often have low power.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Fisher randomization test rejection rule is one-sided as written (`tkt_80eee4c88d10`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper describes a randomization test of the null hypothesis of no effect and gives the signed t-statistic as the example statistic, but then says to reject when the original statistic is larger than 95% of the permuted values. As written, that is a one-sided rule for positive effects: a very large negative t-statistic, which is strong evidence against no effect in a two-sided test, would have a very low percentile rank and would not be rejected. The test should instead be based on the absolute statistic (or an explicitly two-sided percentile rule) when the null is no effect in either direction.

**Evidence Anchors:**
- **Location:** Relaxing sampling assumptions - Inference procedures with few clusters, Fisher Randomization Tests paragraph (`text`, file `parsed/paper.md`)
> We then reject the null hypothesis of no effect if the test statistic using the original data is larger than 95% of the draws of the test statistics under the permuted treatment assignment.
- **Location:** Relaxing sampling assumptions - Inference procedures with few clusters, Fisher Randomization Tests paragraph (`text`, file `parsed/paper.md`)
> calculate some statistic of the data (e.g. the $t$-statistic of the DiD estimator)

**Math / Logic Trace:**

The stated null is no effect, i.e. a two-sided alternative, and the example statistic is the signed t-statistic. The written rule uses only the upper tail: reject if t_obs exceeds the 95th percentile of permuted signed t statistics. That region never rejects for large negative t_obs. Counterexample with a symmetric standard-normal permutation distribution: the 95th-percentile cutoff is 1.644854, so t_obs=-5.0 (percentile rank 0.000029%) does not reject under the signed rule, whereas a two-sided 5% rule rejects because |t_obs|=5.0 exceeds the |t| cutoff 1.959964. Hence the rule as written implements a positive one-sided test, not the stated no-effect test; using the absolute t-statistic fixes it.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper describes a randomization test of the null hypothesis of no effect and gives the signed t-statistic as the example statistic, but then says to reject when the original statistic is larger than 95% of the permuted values. As written, that is a one-sided rule for positive effects: a very large negative t-statistic, which is strong evidence against no effect in a two-sided test, would have a very low percentile rank and would not be rejected. The test should instead be based on the absolute statistic (or an explicitly two-sided percentile rule) when the null is no effect in either direction.
  - **Anchor (Relaxing sampling assumptions - Inference procedures with few clusters, Fisher Randomization Tests paragraph, `text`, `parsed/paper.md`):**
    > We then reject the null hypothesis of no effect if the test statistic using the original data is larger than 95% of the draws of the test statistics under the permuted treatment assignment.
  - **Anchor (Relaxing sampling assumptions - Inference procedures with few clusters, Fisher Randomization Tests paragraph, `text`, `parsed/paper.md`):**
    > calculate some statistic of the data (e.g. the $t$-statistic of the DiD estimator)
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in the full Fisher Randomization Tests paragraph: the stated null is no effect (the sharp null of no treatment effects for all units), the example statistic is the signed t-statistic of the DiD estimator, and the rejection rule is only that the original statistic be larger than 95% of permuted draws. As written this is an upper-tail rule for positive effects: a large negative signed t-statistic ranks in the lower tail and would not reject, even though it is strong evidence against no effect. No qualifying discussion of absolute values, a two-sided percentile rule, or a directional positive-only alternative appears in that paragraph, the surrounding recommendations, footnotes, appendix, or elsewhere in the paper. The illustration in the ticket is correct: with a symmetric standard-normal permutation distribution the 95th-percentile cutoff is 1.644854, so t_obs=-5.0 does not reject under the signed rule, whereas |t_obs|=5.0 exceeds the two-sided 1.959964 cutoff. The fix is to apply the percentile rule to the absolute statistic (or state an explicitly two-sided rule). This is a minor expositional error; it does not invalidate Fisher randomization tests in general properly implemented as two-sided tests.
  - **Anchor (Relaxing sampling assumptions - Inference procedures with few clusters, Fisher Randomization Tests paragraph, `text`, `parsed/paper.md`):**
    > We then reject the null hypothesis of no effect if the test statistic using the original data is larger than 95% of the draws of the test statistics under the permuted treatment assignment.
  - **Anchor (Relaxing sampling assumptions - Inference procedures with few clusters, Fisher Randomization Tests paragraph, `text`, `parsed/paper.md`):**
    > calculate some statistic of the data (e.g. the $t$-statistic of the DiD estimator)
  - **Anchor (Relaxing sampling assumptions - Inference procedures with few clusters, Fisher Randomization Tests paragraph, `text`, `parsed/paper.md`):**
    > If treatment is randomly assigned, then FRTs have exact finite-sample validity under the sharp null of no treatment effects for all units.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (1)

### [LOW] Dynamic TWFE coefficients are shifted by one period relative to the stated effect labels (`tkt_c600b5fe0631`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the dynamic (event-study) regression, the period just before treatment is the omitted baseline and is labeled 0, so the first treated period is labeled 1. The paper defines the effect in the first treated period with subscript 0 (counting periods since treatment starting at 0), but then says the regression coefficient with subscript s equals that effect. Those two numbering systems are off by one: the coefficient labeled 1 is the first-period effect, not the effect labeled 1 in the other system. This is a labeling inconsistency only; it does not change the paper's main warning that dynamic coefficients can be contaminated when effects differ across adoption cohorts.

**Evidence Anchors:**
- **Location:** Relaxing assumptions on treatment assignment and timing - Interpreting the estimand of two-way fixed effects models (Dynamic TWFE) (`text`, file `parsed/paper.md`)
> where $R_{i,t} = t - G_i +1$ is the time relative to treatment (e.g. $R_{i,t}=1$ in the first treated period for unit $i$), and the summation runs over all possible values of $R_{it}$ except for 0.
- **Location:** Relaxing assumptions on treatment assignment and timing - Interpreting the estimand of two-way fixed effects models (Dynamic TWFE) (`text`, file `parsed/paper.md`)
> if $\tau_{i,t}(g) = \sum_{s\geq0} \tau_{s} 1[t-g = s]$, so all units have treatment effect $\tau_s$ in the $s$-th period after treatment, then $\beta_s = \tau_s$

**Math / Logic Trace:**

The paper defines relative time as R = t - G + 1, with R = 1 in the first treated period, and omits R = 0, which is the last pre-treatment period. It separately defines a dynamic effect tau_s for s = t - g >= 0, so the first treated period (t = g) has s = 0 and effect tau_0. The dummy for that same period in the regression is 1[R = 1], whose coefficient is beta_1. Hence beta_1 must equal tau_0 under cohort-homogeneous dynamic effects, and in general beta_{s+1} = tau_s. The stated equality beta_s = tau_s instead assigns tau_0 to the omitted beta_0 and predicts beta_1 = tau_1. A noiseless simulation with tau_0=2, tau_1=5, tau_2=9, tau_3=14 for cohorts treated in periods 3, 4, 5 plus a never-treated cohort recovers beta_1=2, beta_2=5, beta_3=9, beta_4=14, confirming the one-period shift. The shift does not overturn the contamination conclusion for cohort-heterogeneous effects; it only mislabels the homogeneous-case mapping.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the dynamic (event-study) regression, the period just before treatment is the omitted baseline and is labeled 0, so the first treated period is labeled 1. The paper defines the effect in the first treated period with subscript 0 (counting periods since treatment starting at 0), but then says the regression coefficient with subscript s equals that effect. Those two numbering systems are off by one: the coefficient labeled 1 is the first-period effect, not the effect labeled 1 in the other system. This is a labeling inconsistency only; it does not change the paper's main warning that dynamic coefficients can be contaminated when effects differ across adoption cohorts.
  - **Anchor (Relaxing assumptions on treatment assignment and timing - Interpreting the estimand of two-way fixed effects models (Dynamic TWFE), `text`, `parsed/paper.md`):**
    > where $R_{i,t} = t - G_i +1$ is the time relative to treatment (e.g. $R_{i,t}=1$ in the first treated period for unit $i$), and the summation runs over all possible values of $R_{it}$ except for 0.
  - **Anchor (Relaxing assumptions on treatment assignment and timing - Interpreting the estimand of two-way fixed effects models (Dynamic TWFE), `text`, `parsed/paper.md`):**
    > if $\tau_{i,t}(g) = \sum_{s\geq0} \tau_{s} 1[t-g = s]$, so all units have treatment effect $\tau_s$ in the $s$-th period after treatment, then $\beta_s = \tau_s$


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
