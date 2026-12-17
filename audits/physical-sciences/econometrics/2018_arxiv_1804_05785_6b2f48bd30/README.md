# Audit Report: Estimating Dynamic Treatment Effects in Event Studies with Heterogeneous Treatment Effects

## Executive Summary

- **Paper ID:** `arxiv_1804_05785_6b2f48bd30`
- **Status:** `in_review`
- **Authors:** Liyang Sun, Sarah Abraham
- **Year:** 2018
- **Venue:** Journal of Econometrics
- **Discipline:** Physical Sciences
- **DOI:** `10.1016/j.jeconom.2020.09.006`
- **arXiv ID:** `1804.05785`
- **Paper Type:** `methodological`
- **Identification Strategy:** Two-way fixed effects (TWFE) event-study / difference-in-differences with staggered timing under parallel trends and no anticipation; asymptotic decomposition of TWFE coefficients into cohort-specific CATT weights; proposed interaction-weighted (IW) estimator using a cohort-by-relative-period saturated regression with never-treated or last-treated cohort as control
- **Generated At:** 2026-12-17 22:41:55 UTC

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
| In Progress | 1 |
| Total Tickets | 4 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Section 'Estimators from linear two-way fixed effects regression' - Proposition 1 (no assumptions) and Proposition under parallel trends only, equations for mu_g]: Under parallel trends alone, each TWFE event-study coefficient mu_g is a linear combination not only of cohort-specific effects CATT_{e,l} for its own relative periods l in g, but also of CATT_{e,l'} from other included and excluded relative periods. Weights on the own bin sum to 1, on each other included bin sum to 0, and on excluded periods sum to -1, are nonlinear functions of cohort shares, and are not restricted to [0,1], so coefficients can be contaminated by effects from other periods.
  > the coefficient on a given lead or
lag can be contaminated by effects from other periods, and apparent
pretrends can arise solely from treatment effects heterogeneity. We
- **`C2`** [Section 'Invalidity of pretrend tests based on pre-period coefficients'; also 'Interpreting the coefficients under parallel trends and no anticipation assumptions']: Pre-treatment lead coefficients from TWFE event studies are not a valid test for pretrends without further assumptions on treatment-effect homogeneity and excluded-period effects: under parallel trends and no anticipation, a lead coefficient can be nonzero solely because it loads on post-treatment CATT_{e,l'>=0} from other periods when effects differ across cohorts, and it can also be zero despite pretrends/contamination.
  > Therefore without
strong assumptions, pre-period coefficients should not be used to
test for pretrends because contamination can lead to estimates that
are non-zero in the absence of pretrends or zero in the presence of
pre-trends.
- **`C3`** [Section 'Alternative estimation method' and 'Interaction-weighted estimator', Steps 1-3; 'Difference-in-differences estimator for CATT_{e,l}']: The proposed interaction-weighted (IW) estimator first estimates each CATT_{e,l} with a cohort-by-relative-period saturated TWFE regression (pre-period l=-1 excluded, i.e. s=e-1; never-treated cohort as control if present, otherwise last-treated cohort and dropping t >= max(E_i)), then averages the cohort estimates with sample cohort-share weights Pr(E_i=e | E_i in [-l, T-l]). By construction its weights are convex/sample shares, sum to one at each l, do not load on effects from other relative periods, and it is consistent and asymptotically normal under parallel trends and no anticipation.
  > Thus, our alternative estimator $\widehat{\nu}_{g}$ improves upon
the two-way fixed effects estimator $\widehat{\mu}_{g}$ by estimating
an interpretable weighted average of $CATT_{e,\ell\in g}$.
- **`C4`** [Section 'Illustrating weights in two-way fixed effects regression' and 'Comparing FE and IW estimates'; Figure 'Estimated Weights omega_{e,l}^{-2}'; Table 2 (table_2)] (Tables: table_2): In the HRS hospitalization illustration, the TWFE pretrend coefficient mu_{-2} is estimated from weights that load on CATT from other relative periods (including l=1,2,0,-3 as discussed) and falls outside the convex hull of its underlying CATT_{e,-2} estimates, whereas mu_0 falls inside the hull of CATT_{e,0}; IW estimates lie in the convex hull of the underlying CATT_{e,l} by construction.
  > Even though for both outcomes $\widehat{\mu}_{0}$
falls in the convex hull of its underlying $CATT_{e,0}$ estimates,
$\widehat{\mu}_{-2}$ turns out to be outside the convex hull of its
underlying $CATT_{e,-2}$ estimates.
- **`C5`** [Section 'Comparing FE and IW estimates'; Conclusions; Figure 'FE vs IW Estimates of the Effects of Hospitalization on Outcomes'; Table 2 (table_2)] (Tables: table_2): In this HRS application FE and IW estimates happen to be very similar in magnitude, preserving the big-picture Dobkin et al. finding of a substantial and persistent earnings decline after hospitalization and a transitory, comparatively small increase in out-of-pocket medical spending, despite the contamination/non-convex weighting problem for TWFE in general.
  > In this application, the FE estimates and IW estimates happen to be
very similar in their magnitude. The conclusion from \citet{dobkin_finkelstein_kluender_notowidigdo_aer2018}
based on FE estimates similar to ours still holds: we find a substantial
and persistent decline in the earnings due to hospitalization, and
the increase in out-of-pocket spending is transitory and small in
comparison.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [MEDIUM] No-anticipation formula drops the initial treatment period (relative period 0) (`tkt_8bacd227874f`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the section that adds the assumption of no behaviour change before treatment to parallel trends, the displayed formula keeps only relative periods greater than zero, and the following sentence says effects in relative periods less than or equal to zero are zero. That cutoff is wrong: the paper defines no anticipation as zero effects in pre-treatment relative periods, which are the negative values, while relative period 0 is the first treated period and can have a nonzero effect. In the paper's own three-period example, the coefficient for relative period -2 loads with weights +1/2 and -1/2 on the two cohorts' first-period effects, so dropping period 0 changes the answer whenever those effects differ. The three-period discussion repeats the same omission in words by moving from zero pre-treatment effects to expecting the -2 lead to be zero, even though the displayed decomposition right above it contains post-treatment terms. A direct calculation with zero pre-treatment effects, first-period effects of 2 and 0 for the two cohorts, and a later effect of 4 gives a -2 lead coefficient of 3, whereas the printed greater-than-zero formula gives 2. The same section later correctly refers to relative periods greater than or equal to zero, the parallel-trends-only decomposition above it is correct, and the three-period equation includes the period-0 terms, so this is a localized error in the stated no-anticipation formula and one sentence, not a failure of the main conclusions about contamination and invalid pre-trend tests.

**Evidence Anchors:**
- **Location:** Section 'Interpreting the coefficients under parallel trends and no anticipation assumptions', proposition display equation (`text`)
> \mu_{g}=\sum_{\ell'\in g,\ell'>0}\sum_{e}\omega_{e,\ell}^{g}CATT_{e,\ell}+\sum_{g'\neq g,g'\in\mathcal{G}}\sum_{\ell'\in g',\ell'>0}\sum_{e}\omega_{e,\ell'}^{g}CATT_{e,\ell'}+\sum_{\ell'\in g^{excl},\ell'>0}\sum_{e}\omega_{e,\ell'}^{g}CATT_{e,\ell'}.
- **Location:** Section 'Interpreting the coefficients under parallel trends and no anticipation assumptions', paragraph after the proposition (`text`)
> Once we restrict pre-treatment $CATT_{e,\ell\leq0}$ to be zero under
- **Location:** Section 'Identifying assumptions', no anticipatory behavior assumption (`text`)
> There is no treatment effect in pre-treatment periods i.e. $E[Y_{i,e+\ell}^{e}-Y_{i,e+\ell}^{\infty}\mid E_{i}=e]=0$
> for all $e\in supp(E_{i})$ and all $\ell<0$.
- **Location:** Section 'Interpreting the coefficients under parallel trends and no anticipation assumptions', discussion of pre-treatment coefficients (`text`)
> $\mu_{g}$ is a function of post-treatment $CATT_{e,\ell'\geq0}$
- **Location:** Section 'Invalidity of pretrend tests based on pre-period coefficients', three-period example decomposition of the -2 coefficient (`text`)
> \mu_{-2}= & \underbrace{CATT_{2,-2}}_{own period}+\underbrace{\frac{1}{2}CATT_{1,0}-\frac{1}{2}CATT_{2,0}}_{\ell'\in g^{incl},\ell'\neq-2}+\underbrace{\frac{1}{2}CATT_{1,1}-CATT_{1,-1}-\frac{1}{2}CATT_{2,-1}}_{\ell'\in g^{excl}}
- **Location:** Section 'Invalidity of pretrend tests based on pre-period coefficients', paragraph after the three-period example decomposition (`text`)
> the effects $CATT_{e,\ell<0}$ are zero and thus we expect $\mu_{-2}$
> to be zero regardless of the cohort shares. With homogeneous treatment

**Math / Logic Trace:**

1) The no-anticipation assumption sets the effect to zero only for relative periods ell<0; relative period ell=0 is the initial treatment period and is not restricted. 2) Starting from the correct parallel-trends-only decomposition and deleting the ell<0 terms therefore leaves sums over ell>=0, not ell>0. The printed display instead restricts every sum to ell'>0 (and its first sum also mixes ell' with a free ell), and the next sentence states the incorrect cutoff ell<=0. 3) Counterexample inside the paper's T=2 example (cohorts first treated in periods 1 and 2, included relative periods -2 and 0): set all pre-treatment effects to 0, set first-period effects to CATT_{1,0}=2 and CATT_{2,0}=0, set CATT_{1,1}=4, and use a common baseline trend so parallel trends holds. The paper's example weights give mu_{-2} = 0 + (1/2)(2) - (1/2)(0) + (1/2)(4) - 0 - 0 = 3, and a direct population two-way fixed effects regression on outcomes built from those effects also gives mu_{-2}=3.0. The printed ell'>0 formula deletes the two period-0 terms and gives (1/2)(4)=2.0, omitting exactly (1/2)(CATT_{1,0}-CATT_{2,0})=1.0. 4) The same counterexample shows mu_{-2} is not zero despite no anticipation, contrary to the sentence after the example decomposition. 5) Impact is minor rather than critical/major for the findings: later in the same section the authors correctly write post-treatment effects as ell'>=0 and pre-treatment effects as ell<0, the three-period equation itself includes the period-0 terms, and the following sentences correctly note that a nonzero excluded later effect can make the lead nonzero. Correcting >0 to >=0 restores the proposition and, if anything, adds another contamination channel for pre-trend coefficients.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the section that adds the assumption of no behaviour change before treatment to parallel trends, the displayed formula keeps only relative periods greater than zero, and the following sentence says effects in relative periods less than or equal to zero are zero. That cutoff is wrong: the paper defines no anticipation as zero effects in pre-treatment relative periods, which are the negative values, while relative period 0 is the first treated period and can have a nonzero effect. In the paper's own three-period example, the coefficient for relative period -2 loads with weights +1/2 and -1/2 on the two cohorts' first-period effects, so dropping period 0 changes the answer whenever those effects differ. The three-period discussion repeats the same omission in words by moving from zero pre-treatment effects to expecting the -2 lead to be zero, even though the displayed decomposition right above it contains post-treatment terms. A direct calculation with zero pre-treatment effects, first-period effects of 2 and 0 for the two cohorts, and a later effect of 4 gives a -2 lead coefficient of 3, whereas the printed greater-than-zero formula gives 2. The same section later correctly refers to relative periods greater than or equal to zero, the parallel-trends-only decomposition above it is correct, and the three-period equation includes the period-0 terms, so this is a localized error in the stated no-anticipation formula and one sentence, not a failure of the main conclusions about contamination and invalid pre-trend tests.
  - **Anchor (Section 'Interpreting the coefficients under parallel trends and no anticipation assumptions', proposition display equation, `text`):**
    > \mu_{g}=\sum_{\ell'\in g,\ell'>0}\sum_{e}\omega_{e,\ell}^{g}CATT_{e,\ell}+\sum_{g'\neq g,g'\in\mathcal{G}}\sum_{\ell'\in g',\ell'>0}\sum_{e}\omega_{e,\ell'}^{g}CATT_{e,\ell'}+\sum_{\ell'\in g^{excl},\ell'>0}\sum_{e}\omega_{e,\ell'}^{g}CATT_{e,\ell'}.
  - **Anchor (Section 'Interpreting the coefficients under parallel trends and no anticipation assumptions', paragraph after the proposition, `text`):**
    > Once we restrict pre-treatment $CATT_{e,\ell\leq0}$ to be zero under
  - **Anchor (Section 'Identifying assumptions', no anticipatory behavior assumption, `text`):**
    > There is no treatment effect in pre-treatment periods i.e. $E[Y_{i,e+\ell}^{e}-Y_{i,e+\ell}^{\infty}\mid E_{i}=e]=0$
    > for all $e\in supp(E_{i})$ and all $\ell<0$.
  - **Anchor (Section 'Interpreting the coefficients under parallel trends and no anticipation assumptions', discussion of pre-treatment coefficients, `text`):**
    > $\mu_{g}$ is a function of post-treatment $CATT_{e,\ell'\geq0}$
  - **Anchor (Section 'Invalidity of pretrend tests based on pre-period coefficients', three-period example decomposition of the -2 coefficient, `text`):**
    > \mu_{-2}= & \underbrace{CATT_{2,-2}}_{own period}+\underbrace{\frac{1}{2}CATT_{1,0}-\frac{1}{2}CATT_{2,0}}_{\ell'\in g^{incl},\ell'\neq-2}+\underbrace{\frac{1}{2}CATT_{1,1}-CATT_{1,-1}-\frac{1}{2}CATT_{2,-1}}_{\ell'\in g^{excl}}
  - **Anchor (Section 'Invalidity of pretrend tests based on pre-period coefficients', paragraph after the three-period example decomposition, `text`):**
    > the effects $CATT_{e,\ell<0}$ are zero and thus we expect $\mu_{-2}$
    > to be zero regardless of the cohort shares. With homogeneous treatment
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed independently. The no-anticipation assumption in the paper restricts effects only for relative periods before treatment (ell<0), so relative period 0 - the first treated period - is unrestricted and can be nonzero. The proposition's own statement and the following discussion say post-treatment means ell'>=0, and the appendix proof merely says to set the corresponding (ell<0) terms to zero; nothing in the text, footnotes, discussion or appendix defends the printed display, which restricts every sum to ell'>0, or the next sentence, which sets CATT_{e,ell} to zero for ell<=0. The paper's T=2 example makes the error concrete: its displayed weights for mu_{-2} include +1/2 on CATT_{1,0} and -1/2 on CATT_{2,0}, so deleting period 0 changes the coefficient whenever first-period effects differ across cohorts. With zero pre-treatment effects, CATT_{1,0}=2, CATT_{2,0}=0 and CATT_{1,1}=4, the correct >=0 decomposition and a direct population TWFE calculation both give mu_{-2}=3.0, whereas the printed >0 formula gives 2.0 (omitted contribution 1.0); the same numbers contradict the sentence expecting mu_{-2} to be zero under no anticipation alone. Impact stays minor/localized as the ticket states: the parallel-trends-only decomposition is correct, the three-period equation itself includes the period-0 terms, and the authors elsewhere correctly use ell'>=0 / ell<0, so correcting >0 to >=0 restores the proposition and strengthens, rather than undermines, the contamination/pretrend conclusions.
  - **Anchor (Section 'Interpreting the coefficients under parallel trends and no anticipation assumptions', proposition display equation, `text`):**
    > \mu_{g}=\sum_{\ell'\in g,\ell'>0}\sum_{e}\omega_{e,\ell}^{g}CATT_{e,\ell}+\sum_{g'\neq g,g'\in\mathcal{G}}\sum_{\ell'\in g',\ell'>0}\sum_{e}\omega_{e,\ell'}^{g}CATT_{e,\ell'}+\sum_{\ell'\in g^{excl},\ell'>0}\sum_{e}\omega_{e,\ell'}^{g}CATT_{e,\ell'}.
  - **Anchor (Section 'Interpreting the coefficients under parallel trends and no anticipation assumptions', paragraph after the proposition, `text`):**
    > Once we restrict pre-treatment $CATT_{e,\ell\leq0}$ to be zero under
  - **Anchor (Section 'Identifying assumptions', no anticipatory behavior assumption, `text`):**
    > There is no treatment effect in pre-treatment periods i.e. $E[Y_{i,e+\ell}^{e}-Y_{i,e+\ell}^{\infty}\mid E_{i}=e]=0$
    > for all $e\in supp(E_{i})$ and all $\ell<0$.
  - **Anchor (Section 'Interpreting the coefficients under parallel trends and no anticipation assumptions', proposition statement preceding the display, `text`):**
    > regression coefficient $\mu_{g}$ is a linear combination of post-treatment
    > $CATT_{e,\ell'}$ for all $\ell'\geq0$, with the same weights stated
  - **Anchor (Section 'Interpreting the coefficients under parallel trends and no anticipation assumptions', discussion of pre-treatment coefficients, `text`):**
    > $\mu_{g}$ is a function of post-treatment $CATT_{e,\ell'\geq0}$
  - **Anchor (Section 'Invalidity of pretrend tests based on pre-period coefficients', three-period example decomposition of the -2 coefficient, `text`):**
    > \mu_{-2}= & \underbrace{CATT_{2,-2}}_{own period}+\underbrace{\frac{1}{2}CATT_{1,0}-\frac{1}{2}CATT_{2,0}}_{\ell'\in g^{incl},\ell'\neq-2}+\underbrace{\frac{1}{2}CATT_{1,1}-CATT_{1,-1}-\frac{1}{2}CATT_{2,-1}}_{\ell'\in g^{excl}}
  - **Anchor (Section 'Invalidity of pretrend tests based on pre-period coefficients', paragraph after the three-period example decomposition, `text`):**
    > the effects $CATT_{e,\ell<0}$ are zero and thus we expect $\mu_{-2}$
    > to be zero regardless of the cohort shares. With homogeneous treatment
  - **Anchor (Online Appendix, Proof of Proposition 'dyno FE coeff weights no anti', `appendix`):**
    > Under the no anticipation assumption, setting the corresponding terms
    > to zero in the linear combination underlying $\mu_{g}$
  - **Verification Command (`analysis`):** `python3 -c 'print(0+0.5*2-0.5*0+0.5*4); print(0.5*4)'` (exit `0` — Outputs 3.0 and 2.0. With all pre-treatment effects zero, CATT_{1,0}=2, CATT_{2,0}=0 and CATT_{1,1}=4, the paper's T=2 weights including relative period 0 give 3.0, while deleting period 0 (the printed >0 restriction) gives 2.0; the omitted contribution is 1.0. A direct population TWFE calculation with the same effects also gives mu_{-2}=3.0.)

### [MEDIUM] Appendix cohort set for the IW weights is shifted for pre-treatment periods (`tkt_abca26935ffb`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the Online Appendix definition of the interaction-weighted estimator (Step 2, no-never-treated case), the set of cohorts averaged at relative period l is written as e from 1-l to max(E)-1-l. For post-treatment periods l=0,1 in the example below this gives the right cohorts, but for pre-treatment periods l=-2,-3 it is shifted up by one: it drops the earliest cohort that actually has an estimated cohort effect at that lead and instead includes the last-treated (control) cohort, whose effect Step 1 explicitly does not estimate. As written, the appendix asymptotic result therefore targets the wrong weighted average for lead (pre-treatment) IW estimates. The main-text estimator and the hospitalization application use the correct cohorts, so the empirical findings are not affected; the error is localized to the appendix formula/proof for leads.

**Evidence Anchors:**
- **Location:** Online Appendix, Supplementary results related to IW estimator, Step 2 definition of h^ell (`appendix`)
> $h^{\ell}=\{e:1-\ell\leq e\leq\max\{E_{i}\}-1-\ell\}$
- **Location:** Online Appendix, Supplementary results related to IW estimator, Step 1 interacted specification (control cohort excluded) (`appendix`)
> Y_{i,t} & =\alpha_{i}+\lambda_{t}+\sum_{e\neq\max\{E_{i}\}}\sum_{\ell\neq-1}\delta_{e,\ell}(\mathbf{1}\{E_{i}=e\}\cdot D_{i,t}^{\ell})+\epsilon_{i,t}
- **Location:** Online Appendix, Supplementary results related to IW estimator, Step 1 estimation window (`appendix`)
> on observations from $t=0,\dots,\max\{E_{i}\}-1$ and $E_{i}\neq0$.

**Math / Logic Trace:**

Take the paper's no-never-treated hospitalized example cohorts E in {1,2,3,4}, max(E)=4, estimation window t=0,...,3. Appendix Step 2 as written gives h^{-2}={e:3<=e<=5} intersected with support = {3,4}, and h^{-3}={4}. Step 1 estimates interactions only for e != max(E)=4 on t<=3, so at l=-2 the identified cohorts are e in {1,2,3} with t=e-2 in [0,3], i.e. {2,3}; at l=-3 only {3}. The appendix set therefore omits cohort 2 at l=-2 (whose delta_{2,-2} is estimated) and includes control cohort 4, whose delta is not in the Step-1 vector at all. For l=0,1 the written set happens to match {1,2,3} and {1,2}, which is why the appendix l=0 example is unaffected. Correct lower bound for leads is -l (intersected with e>=1, e!=max), not 1-l. Verification script hardcodes support {1,2,3,4}, max=4, window t<=3 and prints appendix_h vs correct_identified for l=-3,-2,0,1.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the Online Appendix definition of the interaction-weighted estimator (Step 2, no-never-treated case), the set of cohorts averaged at relative period l is written as e from 1-l to max(E)-1-l. For post-treatment periods l=0,1 in the example below this gives the right cohorts, but for pre-treatment periods l=-2,-3 it is shifted up by one: it drops the earliest cohort that actually has an estimated cohort effect at that lead and instead includes the last-treated (control) cohort, whose effect Step 1 explicitly does not estimate. As written, the appendix asymptotic result therefore targets the wrong weighted average for lead (pre-treatment) IW estimates. The main-text estimator and the hospitalization application use the correct cohorts, so the empirical findings are not affected; the error is localized to the appendix formula/proof for leads.
  - **Anchor (Online Appendix, Supplementary results related to IW estimator, Step 2 definition of h^ell, `appendix`):**
    > $h^{\ell}=\{e:1-\ell\leq e\leq\max\{E_{i}\}-1-\ell\}$
  - **Anchor (Online Appendix, Supplementary results related to IW estimator, Step 1 interacted specification (control cohort excluded), `appendix`):**
    > Y_{i,t} & =\alpha_{i}+\lambda_{t}+\sum_{e\neq\max\{E_{i}\}}\sum_{\ell\neq-1}\delta_{e,\ell}(\mathbf{1}\{E_{i}=e\}\cdot D_{i,t}^{\ell})+\epsilon_{i,t}
  - **Anchor (Online Appendix, Supplementary results related to IW estimator, Step 1 estimation window, `appendix`):**
    > on observations from $t=0,\dots,\max\{E_{i}\}-1$ and $E_{i}\neq0$.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified and found no valid defense in the main text, appendix, tables or footnotes. With the no-never-treated support {1,2,3,4}, max(E_i)=4 and Step-1 window t=0,...,3, the appendix set as written gives h^{-2}={3,4} and h^{-3}={4}. Step 1 instead estimates interactions only for e != max(E_i) on that window, so the identified cohorts are {2,3} at l=-2 and {3} at l=-3 (the cohorts whose deltas are reported in Table 2). The written set therefore drops cohort 2 at l=-2 and includes control cohort 4, whose delta is not estimated. For l=0,1 the sets coincide, so this is a genuine but minor, localized error in the appendix formula/proof for lead periods, as the ticket states.
  - **Anchor (Online Appendix, Supplementary results related to IW estimator, Step 2 definition of h^ell, `appendix`):**
    > $h^{\ell}=\{e:1-\ell\leq e\leq\max\{E_{i}\}-1-\ell\}$
  - **Anchor (Online Appendix, Supplementary results related to IW estimator, Step 1 interacted specification (control cohort excluded), `appendix`):**
    > Y_{i,t} & =\alpha_{i}+\lambda_{t}+\sum_{e\neq\max\{E_{i}\}}\sum_{\ell\neq-1}\delta_{e,\ell}(\mathbf{1}\{E_{i}=e\}\cdot D_{i,t}^{\ell})+\epsilon_{i,t}
  - **Anchor (Online Appendix, Supplementary results related to IW estimator, Step 1 estimation window, `appendix`):**
    > on observations from $t=0,\dots,\max\{E_{i}\}-1$ and $E_{i}\neq0$.

### [LOW] Relaxed parallel-trends condition uses period 0 instead of the chosen pre-period (`tkt_c52f744e0196`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the discussion of how to choose the pre-period and control cohorts for the difference-in-differences estimator of a cohort effect, the text says any pre-period s<e may be chosen and that this relaxes parallel trends to equality of the change from period 0 to the outcome period. That displayed condition is not sufficient for a DID that uses an arbitrary pre-period s: what is needed is equality of baseline trends from s to the outcome period. The period-0 condition works only if s=0 is specifically chosen, which the text does not state. This does not affect the paper's main IW estimator, which is proved under the full parallel-trends assumption for all period pairs; it is a localized error in the stated sufficient condition for the relaxed version.

**Evidence Anchors:**
- **Location:** Difference-in-differences estimator for CATT_{e,l} section, choice of pre-period and control cohorts (`text`)
> is likely to hold, we can choose any pre-period $s<e$ and include
- **Location:** Difference-in-differences estimator for CATT_{e,l} section, relaxed parallel-trends display (`text`)
> the parallel trends assumption to be just $E[Y_{i,e+\ell}^{\infty}-Y_{i,0}^{\infty}\vert E_{i}=e]=E[Y_{i,e+\ell}^{\infty}-Y_{i,0}^{\infty}\vert E_{i}>e+\ell]$.

**Math / Logic Trace:**

DID with pre-period s identifies CATT_{e,l} iff E[Y_{e+l}^inf-Y_s^inf|E=e]=E[Y_{e+l}^inf-Y_s^inf|E in C] (plus no anticipation), not the same equality with Y_0^inf unless s=0. Counterexample hardcoded in the script: e=2, l=0, s=1, control c=3. Baseline means cohort e: t0=0,t1=100,t2=0; control: 0,0,0. Displayed period-0 condition: 0-0=0 vs 0-0=0, holds. DID trend from s=1: (0-100)-(0-0)=-100, so with true CATT_{2,0}=0 the DID is biased by -100. Hence the displayed condition alone does not justify the DID for arbitrary s<e.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the discussion of how to choose the pre-period and control cohorts for the difference-in-differences estimator of a cohort effect, the text says any pre-period s<e may be chosen and that this relaxes parallel trends to equality of the change from period 0 to the outcome period. That displayed condition is not sufficient for a DID that uses an arbitrary pre-period s: what is needed is equality of baseline trends from s to the outcome period. The period-0 condition works only if s=0 is specifically chosen, which the text does not state. This does not affect the paper's main IW estimator, which is proved under the full parallel-trends assumption for all period pairs; it is a localized error in the stated sufficient condition for the relaxed version.
  - **Anchor (Difference-in-differences estimator for CATT_{e,l} section, choice of pre-period and control cohorts, `text`):**
    > is likely to hold, we can choose any pre-period $s<e$ and include
  - **Anchor (Difference-in-differences estimator for CATT_{e,l} section, relaxed parallel-trends display, `text`):**
    > the parallel trends assumption to be just $E[Y_{i,e+\ell}^{\infty}-Y_{i,0}^{\infty}\vert E_{i}=e]=E[Y_{i,e+\ell}^{\infty}-Y_{i,0}^{\infty}\vert E_{i}>e+\ell]$.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified and found no valid defense in the section, footnotes or appendix. The text says any pre-period s<e may be chosen, then states the relaxed condition using period 0. A DID using pre-period s needs equality of the change from s to e+l, not from 0. Counterexample recomputed: e=2, l=0, s=1, control cohort 3, baseline means cohort e {0:0,1:100,2:0} and control {0:0,1:0,2:0}. The displayed period-0 condition holds (0=0), but the DID from s=1 is (0-100)-(0-0)=-100 despite a true effect of 0. The period-0 condition would work only if s=0 were specifically chosen, which the text does not state. This is a genuine but minor, localized error in the relaxed sufficient condition; the main IW estimator uses s=e-1 under the full parallel-trends assumption.
  - **Anchor (Difference-in-differences estimator for CATT_{e,l} section, choice of pre-period and control cohorts, `text`):**
    > is likely to hold, we can choose any pre-period $s<e$ and include
  - **Anchor (Difference-in-differences estimator for CATT_{e,l} section, relaxed parallel-trends display, `text`):**
    > the parallel trends assumption to be just $E[Y_{i,e+\ell}^{\infty}-Y_{i,0}^{\infty}\vert E_{i}=e]=E[Y_{i,e+\ell}^{\infty}-Y_{i,0}^{\infty}\vert E_{i}>e+\ell]$.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (1)

### [LOW] Empirical decomposition equation double-counts relative period 0 (`tkt_417cfe09e4b3`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the hospitalization illustration, the printed formula that decomposes the pre-treatment coefficient for two periods before hospitalization lists the hospitalization-period effects (relative period 0) as a separate first term and then includes relative period 0 again inside the following sum over included periods -3 to 3 excluding -1. A correct decomposition counts each relative period once: its own period, the other included periods, and the excluded periods -4 and -1. As printed, the hospitalization-period effects would be double-counted. The surrounding text states the correct weight sums and the reported estimates come from the auxiliary regressions, so this looks like a display error that does not change the tables or figures, but the printed equation is mathematically wrong.

**Evidence Anchors:**
- **Location:** Empirical Illustration, 'Illustrating weights in two-way fixed effects regression', displayed decomposition of mu_-2 (eq. HRS-dyno-limit) (`text`, file `parsed/paper.md`)
> \sum_{e=1}^{4}\omega_{e,0}^{-2}CATT_{e,0}+\sum_{\ell=-3,\neq-1}^{3}\sum_{e=1}^{4}\omega_{e,\ell}^{-2}CATT_{e,\ell}+\sum_{\ell'=-4,-1}\sum_{e=1}^{4}\omega_{e,\ell'}^{-2}CATT_{e,\ell'}.
- **Location:** Proposition decomposition of a general dynamic fixed-effects coefficient into own-bin, other included, and excluded relative periods (`text`, file `parsed/paper.md`)
> \mu_{g}=\sum_{\ell\in g}\sum_{e}\omega_{e,\ell}^{g}CATT_{e,\ell}+\sum_{g'\neq g,g'\in\mathcal{G}}\sum_{\ell'\in g'}\sum_{e}\omega_{e,\ell'}^{g}CATT_{e,\ell'}+\sum_{\ell'\in g^{excl}}\sum_{e}\omega_{e,\ell'}^{g}CATT_{e,\ell'}.

**Math / Logic Trace:**

The first term covers only relative period 0. The second sum explicitly runs over l=-3,...,3 excluding -1, i.e. {-3,-2,0,1,2,3}, which also contains 0. The excluded sum covers {-4,-1}. Hence the printed right-hand side has 1+6+2=9 term groups but only 8 distinct relative periods (-4..3), with period 0 appearing twice. The general proposition partitions relative periods into disjoint own-bin, other-included, and excluded sets, so period 0 should appear exactly once. The standalone script enumerates these hardcoded sets and confirms the overlap is {0}.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the hospitalization illustration, the printed formula that decomposes the pre-treatment coefficient for two periods before hospitalization lists the hospitalization-period effects (relative period 0) as a separate first term and then includes relative period 0 again inside the following sum over included periods -3 to 3 excluding -1. A correct decomposition counts each relative period once: its own period, the other included periods, and the excluded periods -4 and -1. As printed, the hospitalization-period effects would be double-counted. The surrounding text states the correct weight sums and the reported estimates come from the auxiliary regressions, so this looks like a display error that does not change the tables or figures, but the printed equation is mathematically wrong.
  - **Anchor (Empirical Illustration, 'Illustrating weights in two-way fixed effects regression', displayed decomposition of mu_-2 (eq. HRS-dyno-limit), `text`, `parsed/paper.md`):**
    > \sum_{e=1}^{4}\omega_{e,0}^{-2}CATT_{e,0}+\sum_{\ell=-3,\neq-1}^{3}\sum_{e=1}^{4}\omega_{e,\ell}^{-2}CATT_{e,\ell}+\sum_{\ell'=-4,-1}\sum_{e=1}^{4}\omega_{e,\ell'}^{-2}CATT_{e,\ell'}.
  - **Anchor (Proposition decomposition of a general dynamic fixed-effects coefficient into own-bin, other included, and excluded relative periods, `text`, `parsed/paper.md`):**
    > \mu_{g}=\sum_{\ell\in g}\sum_{e}\omega_{e,\ell}^{g}CATT_{e,\ell}+\sum_{g'\neq g,g'\in\mathcal{G}}\sum_{\ell'\in g'}\sum_{e}\omega_{e,\ell'}^{g}CATT_{e,\ell'}+\sum_{\ell'\in g^{excl}}\sum_{e}\omega_{e,\ell'}^{g}CATT_{e,\ell'}.


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
