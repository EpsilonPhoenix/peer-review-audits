# Audit Report: Difference-in-Differences with a Continuous Treatment

## Executive Summary

- **Paper ID:** `arxiv_2107_02637_260bfcca4d`
- **Status:** `in_review`
- **Authors:** Brantly Callaway, Andrew Goodman-Bacon, Pedro H. C. Sant'Anna
- **Year:** 2021
- **Venue:** American Economic Review
- **Discipline:** Physical Sciences
- **DOI:** `10.1257/aer.20240137`
- **arXiv ID:** `2107.02637`
- **Paper Type:** `theoretical_formal`
- **Identification Strategy:** Difference-in-differences with a continuous or multi-valued treatment: standard parallel trends on untreated potential outcomes identifies local level effects LATT(d|d); strong parallel trends additionally identifies global ATT(d) and average causal responses ACRT(d) by ruling out selection bias across dose groups. Popular linear TWFE is decomposed into alternative weighted integrals of these building blocks. Empirical application uses nonparametric sieve estimation of dose-response functions in the Medicare PPS setting.
- **Generated At:** 2026-12-17 23:35:05 UTC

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
| In Progress | 4 |
| Total Tickets | 5 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Baseline two-period case, Identification under parallel trends, Theorem thm:att]: Under standard parallel trends for untreated potential outcomes, the dose-specific local level effect LATT(d|d) is identified as the change in outcomes for dose group d minus the change for the untreated group, and the treated-average summary LATT^loc is identified as the change for all treated units (D>0) minus the change for untreated units.
  > Furthermore, $\LATT^{\loc} = \E[\Delta Y | D>0] - \E[\Delta Y | D=0]$.
- **`C2`** [Baseline two-period case, Identification under parallel trends, Theorem thm:acr and Figure F3 discussion]: Under standard parallel trends alone, average causal response parameters are not identified by comparing different dose groups: such comparisons mix a causal effect with selection bias arising when the same dose would have different effects for different dose groups.
  > comparisons of paths of outcomes among different dose groups recover a mix of causal effect parameters and selection bias terms.
- **`C3`** [Baseline two-period case, Identification under strong parallel trends, Theorem thm:ate]: Under the typically stronger strong parallel trends assumption, which equates the counterfactual evolution of all treated units at dose d to the observed evolution of dose group d and thereby restricts treatment-effect heterogeneity across dose groups, global ATT(d) and ACRT(d) are identified and the selection bias in dose-group comparisons is eliminated.
  > \ATT(d) = \E[\Delta Y | D=d] - \E[\Delta Y | D=0].
- **`C4`** [What Parameter Does TWFE Estimate, Theorem thm:twfe-pt parts (a)-(d) and following discussion; Table tab:twfe-weights referenced] (Tables: Table tab:twfe-weights (referenced in text, not extracted in parsed/tables)): The linear TWFE coefficient beta^twfe admits multiple incompatible decompositions with undesirable weighting: as a level-effect integral its weights integrate to zero with negative weights below the mean dose, as a scaled-level integral it also has negative weights, and as a causal-response integral its positive weights integrating to one still include selection bias under standard parallel trends and do not match the treated dose distribution even under strong parallel trends.
  > the weighting associated with any of the decompositions of $\beta^{twfe}$ has some undesirable properties, making $\beta^{twfe}$ an unappealing causal summary parameter in DiD setups with continuous treatments.
- **`C5`** [Continuous DiD in Practice: Causal Effects of Medicare PPS, Average Treatment Effects of PPS and Average Causal Responses to PPS sections, Figures F5-F8]: In the re-examined Medicare PPS application (1983 Medicare inpatient share as continuous dose, depreciation share as capital-labor ratio), the reform raised capital-labor ratios on average by about 18 percent, while the dose-distribution-weighted average causal response is near zero and sharply different from the TWFE coefficient of 1.14, with negative estimated causal responses for most positive doses casting doubt on strong parallel trends and the simple two-factor model.
  > The average across all doses ($\widehat{\LATT}^{\loc}$) is 0.80 (s.e. = 0.05), or about 18 percent of the 1983 mean outcome (measured by the depreciation share) of 4.5.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [MEDIUM] Local strong parallel trends on a dose sub-region is not weaker than the global condition (`tkt_47b5b5122eac`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the extensions, the authors replace a condition about all treated units with a similar-looking condition about only the units inside a chosen dose range, and describe the second condition as weaker. Changing the group being averaged changes the condition itself: the all-treated condition can hold while the limited-range condition fails, and the limited-range condition can hold while the all-treated condition fails. The limited-range condition still supports comparisons inside that range when it is assumed directly, so the comparison formula under that assumed condition is not the problem. The problem is presenting it as a relaxation of the all-treated condition, which overstates how much is being given up and can mislead readers about what has actually been assumed.

**Evidence Anchors:**
- **Location:** Identification under strong parallel trends, definition of strong parallel trends (`text`, file `parsed/paper.md`)
> \E[Y_{t=2}(d) - Y_{t=1}(0)|D>0] = \E[Y_{t=2}(d) - Y_{t=1}(0) | D=d].
- **Location:** Extensions, Relaxing Strong Parallel Trends, local strong parallel trends equation for a sub-region (`text`, file `parsed/paper.md`)
> \E[Y_{t=2}(d) - Y_{t=1}(0) | D \in \mathcal{D}_s] = \E[Y_{t=2}(d) - Y_{t=1}(0)|D=d]
- **Location:** Extensions, Relaxing Strong Parallel Trends, paragraph following the local strong parallel trends equation (`text`, file `parsed/paper.md`)
> While the assumption in \Cref{eqn:local-spt} is weaker than SPT, the tradeoff is that now only comparisons within the set $\mathcal{D}_s$ have a causal interpretation.

**Math / Logic Trace:**

Global strong parallel trends equates, for each dose d, a mean averaged over all treated units (D>0) with the mean for dose group D=d. The local version equates, for each d in a sub-region Ds, a mean averaged only over units with D in Ds with the mean for D=d. Because the averaging set differs (all treated units versus only Ds units), neither equality is a logical consequence of the other for a proper sub-region. Counterexample with three equally sized treated dose groups 1, 2, 3 and Ds={1,2}, writing M[d][actual group] for the conditional mean of Y_{t=2}(d)-Y_{t=1}(0): Case A sets M[1]=[0,3,-3] and M[2]=[3,0,-3] (and M[0]=M[3]=[0,0,0]), so the all-treated average is 0 and equals the own-group mean for every d, i.e. global strong parallel trends holds, while the Ds average is (0+3)/2=1.5, not the own-group mean 0, so the local condition fails for d=1,2. Case B sets M[1]=M[2]=[0,0,9], so the Ds average is 0 and the local condition holds, while the all-treated average is 3, not 0, so global fails. In both cases the untreated-outcome means M[0] are 0 for every treated group and for the untreated group, so ordinary parallel trends for untreated outcomes also holds and does not restore nesting. Hence 'weaker than SPT' is false in general; at most the local condition is a different, incomparable restriction targeted at a sub-population (it coincides with the global condition for positive doses only in the special case Ds is all positive doses, apart from the dose-zero part of the global condition).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the extensions, the authors replace a condition about all treated units with a similar-looking condition about only the units inside a chosen dose range, and describe the second condition as weaker. Changing the group being averaged changes the condition itself: the all-treated condition can hold while the limited-range condition fails, and the limited-range condition can hold while the all-treated condition fails. The limited-range condition still supports comparisons inside that range when it is assumed directly, so the comparison formula under that assumed condition is not the problem. The problem is presenting it as a relaxation of the all-treated condition, which overstates how much is being given up and can mislead readers about what has actually been assumed.
  - **Anchor (Identification under strong parallel trends, definition of strong parallel trends, `text`, `parsed/paper.md`):**
    > \E[Y_{t=2}(d) - Y_{t=1}(0)|D>0] = \E[Y_{t=2}(d) - Y_{t=1}(0) | D=d].
  - **Anchor (Extensions, Relaxing Strong Parallel Trends, local strong parallel trends equation for a sub-region, `text`, `parsed/paper.md`):**
    > \E[Y_{t=2}(d) - Y_{t=1}(0) | D \in \mathcal{D}_s] = \E[Y_{t=2}(d) - Y_{t=1}(0)|D=d]
  - **Anchor (Extensions, Relaxing Strong Parallel Trends, paragraph following the local strong parallel trends equation, `text`, `parsed/paper.md`):**
    > While the assumption in \Cref{eqn:local-spt} is weaker than SPT, the tradeoff is that now only comparisons within the set $\mathcal{D}_s$ have a causal interpretation.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. Global strong parallel trends (for all d in D) equates, for each dose d, the mean of Y_t2(d)-Y_t1(0) over all treated units (D>0) with the mean for dose group D=d. The local version instead averages only over units with D in a sub-region D_s and equates that to the own-group mean for d in D_s. Because the averaging population changes, neither condition implies the other for a proper sub-region, so calling the local condition weaker than SPT is false in general. Counterexample with three equally sized treated groups 1,2,3 and D_s={1,2}, writing M[d] for conditional means given actual groups 1,2,3: Case A sets M[1]=[0,3,-3], M[2]=[3,0,-3], M[0]=M[3]=[0,0,0]. The D>0 average is 0 and equals the own-group mean for every d (global holds, including d=0), while the D_s average is (0+3)/2=1.5, not the own-group mean 0 (local fails for d=1,2). Case B sets M[1]=M[2]=[0,0,9], M[0]=M[3]=[0,0,0]. The D_s average is 0 and equals the own-group mean (local holds), while the D>0 average is 3, not 0 (global fails). In both cases untreated-outcome means are 0 for all groups, so ordinary parallel trends also holds and does not restore nesting. No footnote, appendix text, or surrounding discussion in the parsed paper imposes D_s equal to all positive doses or any extra condition that would restore nesting; the authors explicitly note non-nesting with ordinary parallel trends yet still assert the local condition is weaker than SPT. This flaw concerns only that weaker-than claim, not the comparison formula that follows when the local condition is assumed directly.
  - **Anchor (Identification under strong parallel trends, definition of strong parallel trends, quantifier, `text`, `parsed/paper.md`):**
    > For all $d \in \mathcal{D}$,
  - **Anchor (Identification under strong parallel trends, definition of strong parallel trends, `text`, `parsed/paper.md`):**
    > \E[Y_{t=2}(d) - Y_{t=1}(0)|D>0] = \E[Y_{t=2}(d) - Y_{t=1}(0) | D=d].
  - **Anchor (Extensions, Relaxing Strong Parallel Trends, introduction of the sub-region condition, `text`, `parsed/paper.md`):**
    > A second possibility for relaxing strong parallel trends is to define a sub-region $\mathcal{D}_s \subseteq \mathcal{D}_+$ for which strong parallel trends holds, i.e., to assume that
  - **Anchor (Extensions, Relaxing Strong Parallel Trends, local strong parallel trends equation for a sub-region, `text`, `parsed/paper.md`):**
    > \E[Y_{t=2}(d) - Y_{t=1}(0) | D \in \mathcal{D}_s] = \E[Y_{t=2}(d) - Y_{t=1}(0)|D=d]
  - **Anchor (Extensions, Relaxing Strong Parallel Trends, paragraph following the local strong parallel trends equation, `text`, `parsed/paper.md`):**
    > While the assumption in \Cref{eqn:local-spt} is weaker than SPT, the tradeoff is that now only comparisons within the set $\mathcal{D}_s$ have a causal interpretation.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (4)

### [LOW] Continuous-dose breakdown into causal response and selection bias assumes separate derivatives that are not assumed to exist (`tkt_4aef2105d842`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** For a continuous dose, the paper splits the slope of the observed outcome path into two separate pieces: a causal-response piece holding the dose group fixed, and a selection-bias piece holding the dose fixed while varying the group. The stated smoothness assumption only says the overall observed path (where dose and group move together) is differentiable. That does not guarantee that either separate piece has a derivative. A concrete example in the verification script has a flat observed path (slope zero everywhere) with parallel trends and a positive treated density, yet both separate difference quotients oscillate between 0 and about 1.5 instead of converging, so the two named terms in the breakdown need not exist. The discrete-dose version of the same breakdown is unaffected, and the continuous formula is correct once the extra smoothness of the counterfactual mean functions is added, so this is a localized missing-regularity problem rather than a failure of the main selection-bias message.

**Evidence Anchors:**
- **Location:** Identification under parallel trends, assumption on continuous or multi-valued discrete treatment, part (a) (`text`, file `parsed/paper.md`)
> $\E[\Delta Y|D=d]$ is differentiable on $\mathcal{D}_+^c$.
- **Location:** Identification under parallel trends, theorem on causal responses, part (b) (`text`, file `parsed/paper.md`)
> \frac{\partial \E[\Delta Y | D=d]}{\partial d} = \frac{\partial \LATT(d|d)}{\partial d} &= \LACRT(d|d) + \underbrace{\frac{\partial \LATT(d|l)}{\partial l} \Big|_{l=d}}_{local selection bias};
- **Location:** Parameters of Interest with a Continuous Treatment, definition of average causal response parameters (`text`, file `parsed/paper.md`)
> \LACRT(d|d^\prime) = \frac{\partial \LATT(l|d^\prime)}{\partial l} \bigg|_{l=d}
- **Location:** Appendix, proof of the theorem on causal responses, part (b) limit step (`text`, file `parsed/paper.md`)
> The result holds by taking the limit as $h\rightarrow 0$ and the definition of $\LACRT(d|d)$.

**Math / Logic Trace:**

Let M(a,b)=E[Y_{t=2}(a)|D=b] and set the period-1 untreated mean to 0 for every group, with a positive untreated mass and a positive treated density on an interval. Define M(a,b)=a*(a-b)*sin(1/(a-b)) for a != b and M(a,a)=0. Then M(0,b)=0 for every b, so parallel trends for untreated potential outcomes holds (the untreated trend is 0 in every group). The observed diagonal is E[Delta Y|D=d]=M(d,d)=0 for every d, hence differentiable with derivative 0, exactly the only differentiability the continuous-treatment assumption states. But LATT(a|b)=M(a,b)-M(0,b)=M(a,b). At d=1.5, the dose-fixed-group difference quotient is [M(d+h,d)-M(d,d)]/h=(d+h)*sin(1/h), which equals about 0 along h=1/(2*pi*n) and about 1.5 along h=1/(2*pi*n+pi/2), so the causal-response derivative need not exist. The group-fixed-dose quotient is [M(d,d+h)-M(d,d)]/h=d*sin(1/h), which likewise oscillates between 0 and 1.5, so the local selection-bias derivative need not exist either. In the proof's finite-difference decomposition the two terms are -(d+h)*sin(1/h) and +(d+h)*sin(1/h): their sum is 0, matching the diagonal derivative, but neither term converges separately. Therefore taking the limit term by term, as the proof step quoted in the anchors does, requires additional assumptions that the relevant partial derivatives of E[Y_{t=2}(l)|D=d'] in l and of LATT(d|l) in l exist (for example joint differentiability in dose and dose group). The stated assumption on the diagonal observed path alone is insufficient for part (b) as written.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** For a continuous dose, the paper splits the slope of the observed outcome path into two separate pieces: a causal-response piece holding the dose group fixed, and a selection-bias piece holding the dose fixed while varying the group. The stated smoothness assumption only says the overall observed path (where dose and group move together) is differentiable. That does not guarantee that either separate piece has a derivative. A concrete example in the verification script has a flat observed path (slope zero everywhere) with parallel trends and a positive treated density, yet both separate difference quotients oscillate between 0 and about 1.5 instead of converging, so the two named terms in the breakdown need not exist. The discrete-dose version of the same breakdown is unaffected, and the continuous formula is correct once the extra smoothness of the counterfactual mean functions is added, so this is a localized missing-regularity problem rather than a failure of the main selection-bias message.
  - **Anchor (Identification under parallel trends, assumption on continuous or multi-valued discrete treatment, part (a), `text`, `parsed/paper.md`):**
    > $\E[\Delta Y|D=d]$ is differentiable on $\mathcal{D}_+^c$.
  - **Anchor (Identification under parallel trends, theorem on causal responses, part (b), `text`, `parsed/paper.md`):**
    > \frac{\partial \E[\Delta Y | D=d]}{\partial d} = \frac{\partial \LATT(d|d)}{\partial d} &= \LACRT(d|d) + \underbrace{\frac{\partial \LATT(d|l)}{\partial l} \Big|_{l=d}}_{local selection bias};
  - **Anchor (Parameters of Interest with a Continuous Treatment, definition of average causal response parameters, `text`, `parsed/paper.md`):**
    > \LACRT(d|d^\prime) = \frac{\partial \LATT(l|d^\prime)}{\partial l} \bigg|_{l=d}
  - **Anchor (Appendix, proof of the theorem on causal responses, part (b) limit step, `text`, `parsed/paper.md`):**
    > The result holds by taking the limit as $h\rightarrow 0$ and the definition of $\LACRT(d|d)$.

### [LOW] Strong parallel trends does not make the local selection terms zero (`tkt_02d215697210`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The TWFE theorem says that under strong parallel trends the selection-bias terms in the causal-response and scaled 2x2 decompositions become zero. As those terms are defined in the theorem, that is not generally true: a concrete example satisfying both ordinary and strong parallel trends has a nonzero local selection term, and the local causal response differs from the global causal response by exactly that amount. The final decomposition written with the global causal response still holds, because the global response equals the local response plus the selection term; what is misstated is the claim that the selection term itself vanishes.

**Evidence Anchors:**
- **Location:** Theorem thm:twfe-pt, closing paragraph after parts (a)-(d), in the section "What Parameter Does TWFE Estimate?" (`text`, file `parsed/paper.md`)
> then the selection bias terms from Part (a) and Part (d) become zero
- **Location:** Theorem thm:twfe-pt, part (a) Causal Response Decomposition (`text`, file `parsed/paper.md`)
> \underbrace{\frac{\partial \LATT(l|h)}{\partial h}\Big|_{h=l}}_{selection bias}
- **Location:** Strong Parallel Trends assumption (strong parallel trends) (`text`, file `parsed/paper.md`)
> \E[Y_{t=2}(d) - Y_{t=1}(0)|D>0] = \E[Y_{t=2}(d) - Y_{t=1}(0) | D=d].
- **Location:** Theorem thm:twfe-pt, closing paragraph after parts (a)-(d), in the section "What Parameter Does TWFE Estimate?" (`text`, file `parsed/paper.md`)
> one needs to replace $\LACRT(l|l)$ with $\ACRT(l)$ in Part (a)

**Math / Logic Trace:**

Construction: let treated dose H be Uniform(1/5,1) (an atom at 0 does not affect the calculations), set Y_1(0)=0, and for dose group h let the mean of Y_2(d) be phi(d,h)=d+(h-d)*d*u(h) with u(h)=cos(2*pi*(h-1/5)/(4/5)). Then phi(0,h)=0 for every h, so every group's untreated trend is 0 and ordinary parallel trends holds. Also int u = int h*u = 0 over [1/5,1], so E[(H-d)u(H)]=0 for all d; hence E[Y_2(d)-Y_1(0)|D>0]=d=phi(d,d)=E[Y_2(d)-Y_1(0)|D=d] for every treated d, and both sides are 0 at d=0. Thus strong parallel trends as stated in the paper also holds. Now LATT(l|h)=phi(l,h)-phi(0,h)=phi(l,h). At l=0.3, the part (a) selection term d/dh LATT(l|h) at h=l equals l*u(l)=0.3*cos(pi/4)=3*sqrt(2)/20=0.21213, not zero. The local causal response is d/dx phi(x,l) at x=l = 1-l*u(l)=0.78787, their sum is 1, and the global ACRT(l) (derivative of E[phi(d,H)|D>0]=d) is also 1. So ACRT = LACRT + selection, with selection nonzero and LACRT != ACRT. For part (d) at l=0.3, h=0.5, the selection term (LATT(l|h)-LATT(l|l))/(h-l) = l*u(h) = -0.21213, also nonzero. Therefore the literal claim that both selection-bias terms become zero under strong parallel trends is false; only the sum identity (global response = local response + selection) makes the rewritten ACRT decomposition correct. This does not overturn the paper's main TWFE weighting conclusions, hence minor impact.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The TWFE theorem says that under strong parallel trends the selection-bias terms in the causal-response and scaled 2x2 decompositions become zero. As those terms are defined in the theorem, that is not generally true: a concrete example satisfying both ordinary and strong parallel trends has a nonzero local selection term, and the local causal response differs from the global causal response by exactly that amount. The final decomposition written with the global causal response still holds, because the global response equals the local response plus the selection term; what is misstated is the claim that the selection term itself vanishes.
  - **Anchor (Theorem thm:twfe-pt, closing paragraph after parts (a)-(d), in the section "What Parameter Does TWFE Estimate?", `text`, `parsed/paper.md`):**
    > then the selection bias terms from Part (a) and Part (d) become zero
  - **Anchor (Theorem thm:twfe-pt, part (a) Causal Response Decomposition, `text`, `parsed/paper.md`):**
    > \underbrace{\frac{\partial \LATT(l|h)}{\partial h}\Big|_{h=l}}_{selection bias}
  - **Anchor (Strong Parallel Trends assumption (strong parallel trends), `text`, `parsed/paper.md`):**
    > \E[Y_{t=2}(d) - Y_{t=1}(0)|D>0] = \E[Y_{t=2}(d) - Y_{t=1}(0) | D=d].
  - **Anchor (Theorem thm:twfe-pt, closing paragraph after parts (a)-(d), in the section "What Parameter Does TWFE Estimate?", `text`, `parsed/paper.md`):**
    > one needs to replace $\LACRT(l|l)$ with $\ACRT(l)$ in Part (a)

### [LOW] Weighted comparison-group share is misstated in the Medicare TWFE explanation (`tkt_20b043ebd6b3`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In explaining why the TWFE coefficient (1.14) is close to the average level effect (0.80), the paper says that slightly more than half of the weight in the effective comparison group falls on hospitals with a positive dose. That is the headcount share, not the weight actually used in the binarized comparison described in the paper, where each hospital is weighted by how far its dose is from the mean dose. Using the paper's own counts (5,881 hospitals, 4,987 treated and 894 untreated) and the dose histogram in Figure 5, the positive-dose share of that distance-weighted comparison group is about 32%, not over half. The headcount share below the mean dose is about 56%, which matches the quoted wording only if headcount is mistaken for the distance weight. The same calculation reproduces the paper's weighted-distance denominator of 0.53, so the underlying estimates are unaffected; only this explanatory sentence conflates two different shares.

**Evidence Anchors:**
- **Location:** Continuous DiD in Practice: Causal Effects of Medicare PPS, Average Treatment Effects of PPS, discussion of the binarized TWFE numerator (`text`, file `parsed/paper.md`)
> slightly more than half of the weight on paths of outcomes in the effective comparison group falls on hospitals with a positive dose.
- **Location:** What Parameter Does TWFE Estimate, discussion of the binarized TWFE representation (`text`, file `parsed/paper.md`)
> The numerator of Equation \eqref{eq:twfe-binarized} shows that $\beta^{twfe}$ compares weighted average outcome changes above and below $\E[D]$ with weights proportional to how far a unit's dose is from $\E[D]$.
- **Location:** Continuous DiD in Practice: Causal Effects of Medicare PPS, sample description (`text`, file `parsed/paper.md`)
> which comprises 5881 hospitals
- **Location:** Continuous DiD in Practice: Causal Effects of Medicare PPS, Average Treatment Effects of PPS, parametric comparison paragraph (`text`, file `parsed/paper.md`)
> Overall, we have 4987 observations with a positive treatment dose.
- **Location:** Continuous DiD in Practice: Causal Effects of Medicare PPS, Average Treatment Effects of PPS, binarized numerator discussion (`text`, file `parsed/paper.md`)
> our estimate of the numerator in \Cref{eq:twfe-binarized} is 0.60.
- **Location:** Continuous DiD in Practice: Causal Effects of Medicare PPS, Average Treatment Effects of PPS, binarized denominator discussion (`text`, file `parsed/paper.md`)
> is estimated to be 0.53, and dividing by 0.53 results in $\beta^{twfe}$ being upward biased relative to $\LATT^{\loc}$.

**Math / Logic Trace:**

The binarized numerator weights a hospital below the overall mean dose mu by (mu - dose), normalized within the below-mean group; untreated hospitals have dose 0, so their total weight is mu * P(D=0). The positive-dose share is therefore integral_{0}^{mu} (mu-d) f_D(d) dd divided by that integral plus mu*P(D=0). Hardcoding the Figure 5 histogram (fifty 0.02 bins, heights proportional to treated counts scaled to 4,987, plus 894 untreated) gives treated mean 0.4564 and overall mean 0.3870, a positive-dose distance-weight numerator of 159.6 hospital-dose units against an untreated weight of 346.0, i.e. a share of 0.3157. The same bins give a headcount share of 0.5641 below the mean and a weighted-distance denominator of 0.5276, matching the paper's 0.53, which confirms the bins and weights are the ones used for the numerator/denominator discussion. Hence 'slightly more than half' describes the 56% headcount share, not the roughly 32% share of the distance weights that actually enter the weighted averages and produce the quoted numerator 0.60.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In explaining why the TWFE coefficient (1.14) is close to the average level effect (0.80), the paper says that slightly more than half of the weight in the effective comparison group falls on hospitals with a positive dose. That is the headcount share, not the weight actually used in the binarized comparison described in the paper, where each hospital is weighted by how far its dose is from the mean dose. Using the paper's own counts (5,881 hospitals, 4,987 treated and 894 untreated) and the dose histogram in Figure 5, the positive-dose share of that distance-weighted comparison group is about 32%, not over half. The headcount share below the mean dose is about 56%, which matches the quoted wording only if headcount is mistaken for the distance weight. The same calculation reproduces the paper's weighted-distance denominator of 0.53, so the underlying estimates are unaffected; only this explanatory sentence conflates two different shares.
  - **Anchor (Continuous DiD in Practice: Causal Effects of Medicare PPS, Average Treatment Effects of PPS, discussion of the binarized TWFE numerator, `text`, `parsed/paper.md`):**
    > slightly more than half of the weight on paths of outcomes in the effective comparison group falls on hospitals with a positive dose.
  - **Anchor (What Parameter Does TWFE Estimate, discussion of the binarized TWFE representation, `text`, `parsed/paper.md`):**
    > The numerator of Equation \eqref{eq:twfe-binarized} shows that $\beta^{twfe}$ compares weighted average outcome changes above and below $\E[D]$ with weights proportional to how far a unit's dose is from $\E[D]$.
  - **Anchor (Continuous DiD in Practice: Causal Effects of Medicare PPS, sample description, `text`, `parsed/paper.md`):**
    > which comprises 5881 hospitals
  - **Anchor (Continuous DiD in Practice: Causal Effects of Medicare PPS, Average Treatment Effects of PPS, parametric comparison paragraph, `text`, `parsed/paper.md`):**
    > Overall, we have 4987 observations with a positive treatment dose.
  - **Anchor (Continuous DiD in Practice: Causal Effects of Medicare PPS, Average Treatment Effects of PPS, binarized numerator discussion, `text`, `parsed/paper.md`):**
    > our estimate of the numerator in \Cref{eq:twfe-binarized} is 0.60.
  - **Anchor (Continuous DiD in Practice: Causal Effects of Medicare PPS, Average Treatment Effects of PPS, binarized denominator discussion, `text`, `parsed/paper.md`):**
    > is estimated to be 0.53, and dividing by 0.53 results in $\beta^{twfe}$ being upward biased relative to $\LATT^{\loc}$.

### [LOW] Summary understates pre-treatment response trends relative to post-treatment responses (`tkt_b26c0ed28665`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The closing summary says the pre-treatment violations of parallel trends are small relative to post-treatment effects. That describes the level event study, where the largest pre-treatment estimate is about one quarter of the post-treatment average. It does not describe the causal-response event study discussed just before the summary: there the 1981 pre-treatment estimate is about 0.83 while the annotated post-treatment average is 0.22, nearly four times smaller, and the average of the three pre-treatment years is about 0.40, almost twice the post-treatment average. A reader relying on the unqualified summary sentence would therefore understate how large the pre-treatment problem is for the response estimates that the paper uses to question strong parallel trends. Correcting the sentence strengthens, rather than overturns, the paper's caution about those response estimates, and it does not change any reported level or response estimate.

**Evidence Anchors:**
- **Location:** Continuous DiD in Practice: Causal Effects of Medicare PPS, closing summary of the empirical application (`text`, file `parsed/paper.md`)
> We find evidence against parallel trends in pre-treatment periods, though the magnitudes of these violations are small relative to estimated effects in post-treatment periods.
- **Location:** Continuous DiD in Practice: Causal Effects of Medicare PPS, Average Causal Responses to PPS, pre-treatment discussion (`text`, file `parsed/paper.md`)
> Our estimates of these pre-trends reject this in 1981, which is a pre-treatment period.
- **Location:** Continuous DiD in Practice: Causal Effects of Medicare PPS, Average Causal Responses to PPS, event-study figure notes (`text`, file `parsed/paper.md`)
> The figure plots the event-study estimates of $\ACRT^{es}_{\glob}(e)$, with their 95% pointwise confidence intervals reported in black, and the 95% uniform confidence bands reported in red

**Math / Logic Trace:**

From the causal-response event-study figure (1983 baseline), the pre-treatment point estimates are 0.191 (1980), 0.828 (1981) and 0.170 (1982), and the figure annotates the post-treatment average as 0.220. Hence 1981/post-average = 0.828/0.220 = 3.76 and mean(1980-1982)/post-average = 0.396/0.220 = 1.80, so the response pre-trends are larger, not smaller, than the post-treatment response average. By contrast in the level event-study figure the largest absolute pre-treatment estimate is 0.211 against an annotated post-treatment average of 0.755, a ratio of 0.28. The summary sentence is therefore accurate for levels but inaccurate as an unqualified statement covering the response event study that immediately precedes it.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The closing summary says the pre-treatment violations of parallel trends are small relative to post-treatment effects. That describes the level event study, where the largest pre-treatment estimate is about one quarter of the post-treatment average. It does not describe the causal-response event study discussed just before the summary: there the 1981 pre-treatment estimate is about 0.83 while the annotated post-treatment average is 0.22, nearly four times smaller, and the average of the three pre-treatment years is about 0.40, almost twice the post-treatment average. A reader relying on the unqualified summary sentence would therefore understate how large the pre-treatment problem is for the response estimates that the paper uses to question strong parallel trends. Correcting the sentence strengthens, rather than overturns, the paper's caution about those response estimates, and it does not change any reported level or response estimate.
  - **Anchor (Continuous DiD in Practice: Causal Effects of Medicare PPS, closing summary of the empirical application, `text`, `parsed/paper.md`):**
    > We find evidence against parallel trends in pre-treatment periods, though the magnitudes of these violations are small relative to estimated effects in post-treatment periods.
  - **Anchor (Continuous DiD in Practice: Causal Effects of Medicare PPS, Average Causal Responses to PPS, pre-treatment discussion, `text`, `parsed/paper.md`):**
    > Our estimates of these pre-trends reject this in 1981, which is a pre-treatment period.
  - **Anchor (Continuous DiD in Practice: Causal Effects of Medicare PPS, Average Causal Responses to PPS, event-study figure notes, `text`, `parsed/paper.md`):**
    > The figure plots the event-study estimates of $\ACRT^{es}_{\glob}(e)$, with their 95% pointwise confidence intervals reported in black, and the 95% uniform confidence bands reported in red


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
