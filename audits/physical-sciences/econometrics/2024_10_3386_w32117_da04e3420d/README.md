# Audit Report: Difference-in-differences with a Continuous Treatment

## Executive Summary

- **Paper ID:** `10_3386_w32117_da04e3420d`
- **Status:** `in_review`
- **Authors:** Brantly Callaway, Andrew Goodman-Bacon, Pedro H. C. Sant’Anna
- **Year:** 2024
- **Venue:** National Bureau of Economic Research
- **Discipline:** Physical Sciences
- **DOI:** `10.3386/w32117`
- **arXiv ID:** `2107.02637v8`
- **Paper Type:** `theoretical_formal`
- **Identification Strategy:** Continuous-treatment difference-in-differences: level effects ATT(d|d) identified under parallel trends (PT) on untreated potential outcomes; dose-group causal responses ACRT(d)/ATT(d) identified only under stronger strong parallel trends (SPT); TWFE coefficient decomposed (Theorem 3.4) versus forward-engineered binary, parametric and sieve-nonparametric DiD estimators
- **Generated At:** 2026-12-18 02:35:26 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 2 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 2 |
| Total Tickets | 4 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 3.2.1 Identification under parallel trends, Theorem 3.1; Introduction]: Under standard parallel trends for untreated potential outcomes (Assumption PT, with Assumptions 1-3), the dose-specific level effect ATT(d|d) is identified as the change in outcomes for dose group d minus the change for the untreated group, and the average level effect for treated units ATTloc is identified by the treated-vs-untreated change in outcomes (Theorem 3.1).
  > Theorem 3.1. Under Assumptions 1, 2, 3, and PT, ATT(d|d) is identified for all d ∈D+, and it is
given by
ATT(d|d) = E[∆Y |D = d] −E[∆Y |D = 0].
Furthermore, ATT loc = E[∆Y |D > 0] −E[∆Y |D = 0].
- **`C2`** [Introduction; Section 3.2.2 Identification under strong parallel trends, Theorems 3.2-3.3 and Corollary 3.1]: Comparing different dose groups does not identify average causal responses under PT alone: such comparisons mix the causal response with selection bias arising from different average effects of the same dose across dose groups (Theorem 3.2). Identifying ATT(d) and ACRT(d) requires the stronger strong parallel trends assumption SPT (Theorem 3.3 and Corollary 3.1).
  > Comparisons between adjacent dose groups, however, do not identify average causal response
parameters under the “standard” parallel trends assumption.
- **`C3`** [Introduction; Section 3.3, Theorem 3.4 and Table 1: TWFE Decomposition Weights] (Tables: Table 1): The popular linear TWFE coefficient βtwfe admits multiple decompositions (Theorem 3.4, Table 1), none of which is a clear policy-relevant average treatment effect: as a levels decomposition its weights integrate to zero, with negative weights below the mean dose and positive weights above; the causal-response decomposition integrates to one but includes selection bias, uses weights unlike the treated dose distribution, and is sensitive to the untreated share—dropping the untreated group shrinks βtwfe by 78% in the application without changing the underlying average causal responses.
  > For instance, we show that βtwfe can be expressed as a weighted integral of average level treatment effect parameters but where the weights integrate to zero, indicating that βtwfe should not
be interpreted as an average (level) treatment effect.
- **`C4`** [Introduction (application summary); Section 6 Continuous DiD in Practice: Causal Effects of Medicare PPS, Sections 6.1-6.2, Figures 1, 5 and 6]: In the Medicare PPS application (balanced panel of 5,881 hospitals, average pre-period 1980-1983 vs average post-period 1984-1986), the reform raised capital-labor ratios on average by about 18 percent—ATTloc estimate 0.80 (s.e. = 0.05), about 18% of the 1983 mean depreciation share of 4.5—which is 50 percent larger than the comparable TWFE estimate, supporting the conclusion that PPS favored capital over labor (Sections 6.1-6.2, Figures 1 and 5-6).
  > We find that the reform raised capital-labor ratios
by about 18 percent (on average), which is 50 percent larger than the comparable TWFE estimate
because of the weighting issues highlighted by our decompositions.
- **`C5`** [Introduction (application summary); Section 6.3 Average Causal Responses to PPS, Figures 9-10]: Estimated average causal responses to Medicare PPS are quite large at low subsidy levels (implying elasticities of substitution greater than 2) yet slightly/strongly negative for most positive doses—negative for doses above m = 0.41 covering 71 percent of treated hospitals. The dose-weighted average causal response ACRTglob is -0.08 (s.e. = 0.19), not significantly different from zero and far from TWFE βtwfe = 1.14, and pre-trend estimates reject in 1981, casting doubt on strong parallel trends and/or the simple two-factor homothetic production model (Sections 6.3-6.4, Figures 9-10).
  > We estimate negative ACRT(m) parameters for doses above m = 0.41, a range that includes 71 percent of treated hospitals.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [LOW] Theorem 3.2(b) needs the two marginal effects to exist separately, which Assumption 4(a) does not guarantee (`tkt_2728c3c67b42`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Theorem 3.2(b) splits the slope of observed outcome changes with dose into two parts: a causal-response part and a selection-bias part. The paper's continuous-dose assumption only states that the observed conditional mean is differentiable, so only the combined slope is guaranteed to exist. The two parts need not exist separately. In the counterexample in the verification script, parallel trends holds, the observed mean equals the dose so its slope is 1 everywhere, yet the causal-response difference quotient equals 1 plus sin(1/h), which approaches 1 along one sequence of tiny dose increments and 2 along another, so that marginal effect has no limit and the right-hand side of Theorem 3.2(b) is undefined. Adding an assumption that the average effect function is differentiable in both the dose and the dose-group arguments (equivalently, that both marginal-effect limits exist) fixes the statement. This does not affect the paper's main identification conclusions: the discrete-dose selection-bias decomposition, Theorem 3.1, and the strong-parallel-trends results in Theorem 3.3 all hold without this extra smoothness.

**Evidence Anchors:**
- **Location:** Section 3.2.1, Assumption 4(a) (`text`)
> +, and E[∆Y |D = d] is differentiable on Dc
- **Location:** Section 3.2.1, Theorem 3.2(b) (`text`)
> = ACRT(d|d) + ∂ATT(d|l)
- **Location:** Section 3.1, footnote on causal-response notation (`text`)
> we do not require Yt(d) to be differentiable (or even continuous), but rather
- **Location:** Appendix A.1, proof of Theorem 3.2 (`text`)
> holds by using the arguments in Equations (A.3) and (A.4). The result holds by taking the limit as

**Math / Logic Trace:**

Let doses lie in (0,2), set the untreated trend to 0 for every group (so PT holds), and define the mean potential outcome for group g at dose l by mu(l|g)=l+(l-g)sin(1/(l-g)) for l!=g and mu(g|g)=g. Then the observed mean m(d)=E[delta Y|D=d]=mu(d|d)=d is differentiable with m'(d)=1, satisfying Assumption 4(a)'s differentiability requirement on E[delta Y|D=d]. With ATT(l|g)=mu(l|g)-mu(0|g), the right-hand difference quotient defining ACRT(d|d) is [ATT(d+h|d)-ATT(d|d)]/h = 1+sin(1/h) for h>0 (the mu(0|d) and diagonal terms cancel). Taking h_k=1/(2 pi k) gives quotient 1 for all k, while h_k'=1/(2 pi k+pi/2) gives quotient 2 for all k; both sequences tend to 0, so the limit defining ACRT(d|d) does not exist. Hence the decomposition in Theorem 3.2(b), m'(d)=ACRT(d|d)+selection-bias derivative, has an undefined right-hand side under Assumptions 1-4(a) and PT alone, even though m'(d)=1. The appendix proof obtains part (b) by taking h->0 in a sum of two difference quotients, which requires each quotient to converge separately; Assumption 4(a) only gives convergence of their sum (the total derivative of ATT(d|d)=m(d)-constant). The needed extra regularity is joint differentiability of ATT(l|d') in (l,d') at the diagonal, or direct assumption that both marginal limits exist. Theorem 3.3(c) is unaffected because under SPT ACRT(d) is the derivative of ATT(d)=m(d)-constant, which Assumption 4(a) does guarantee.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Theorem 3.2(b) splits the slope of observed outcome changes with dose into two parts: a causal-response part and a selection-bias part. The paper's continuous-dose assumption only states that the observed conditional mean is differentiable, so only the combined slope is guaranteed to exist. The two parts need not exist separately. In the counterexample in the verification script, parallel trends holds, the observed mean equals the dose so its slope is 1 everywhere, yet the causal-response difference quotient equals 1 plus sin(1/h), which approaches 1 along one sequence of tiny dose increments and 2 along another, so that marginal effect has no limit and the right-hand side of Theorem 3.2(b) is undefined. Adding an assumption that the average effect function is differentiable in both the dose and the dose-group arguments (equivalently, that both marginal-effect limits exist) fixes the statement. This does not affect the paper's main identification conclusions: the discrete-dose selection-bias decomposition, Theorem 3.1, and the strong-parallel-trends results in Theorem 3.3 all hold without this extra smoothness.
  - **Anchor (Section 3.2.1, Assumption 4(a), `text`):**
    > +, and E[∆Y |D = d] is differentiable on Dc
  - **Anchor (Section 3.2.1, Theorem 3.2(b), `text`):**
    > = ACRT(d|d) + ∂ATT(d|l)
  - **Anchor (Section 3.1, footnote on causal-response notation, `text`):**
    > we do not require Yt(d) to be differentiable (or even continuous), but rather
  - **Anchor (Appendix A.1, proof of Theorem 3.2, `text`):**
    > holds by using the arguments in Equations (A.3) and (A.4). The result holds by taking the limit as
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed independently. Assumption 4(a) only requires the observed conditional mean E[change in Y | D=d] to be differentiable, so only its total slope is guaranteed to exist. I re-ran a corrected counterexample (setting the untreated mean mu(0|g)=0 for every group g, with pre-period mean 0, so parallel trends holds with trend 0; for l>0, mu(l|g)=l+(l-g)sin(1/(l-g)) when l!=g and mu(g|g)=g): the observed mean is m(d)=d with slope 1, satisfying Assumption 4(a), yet the difference quotient defining ACRT(1|1) equals 1+sin(1/h), which tends to 1 along h=1/(2*pi*k) and to 2 along h=1/(2*pi*k+pi/2), so that marginal effect has no limit and the right-hand side of Theorem 3.2(b) is undefined. The appendix proof takes the limit of a sum of two difference quotients; convergence of the sum (the observed slope) does not imply convergence of each part. I found no defense in the text, footnotes, or appendix: the footnote explicitly allows the potential-outcome function not to be differentiable, and no separate differentiability of ATT(l|d') in its dose and group arguments is assumed in Section 3. This is a minor regularity gap only: the discrete-dose decomposition in Theorem 3.2(a)/(c), Theorem 3.1, and Theorem 3.3(c) under strong parallel trends (where ACRT(d) is the derivative of ATT(d)=observed mean minus a constant) are unaffected. Adding an assumption that both marginal-effect limits exist fixes the statement.
  - **Anchor (Section 3.2.1, Assumption 4(a), `text`):**
    > +, and E[∆Y |D = d] is differentiable on Dc
  - **Anchor (Section 3.2.1, Theorem 3.2(b), `text`):**
    > = ACRT(d|d) + ∂ATT(d|l)
  - **Anchor (Section 3.1, footnote on causal-response notation, `footnote`):**
    > we do not require Yt(d) to be differentiable (or even continuous), but rather
  - **Anchor (Appendix A.1, proof of Theorem 3.2, `appendix`):**
    > holds by using the arguments in Equations (A.3) and (A.4). The result holds by taking the limit as
  - **Anchor (Section 3.2.2, Theorem 3.3(c), `text`):**
    > ACRT(d) = ∂E[∆Y |D = d]
  - **Verification Command (`analysis`):** `python3 -c "import math; mu=lambda l,g: 0.0 if l==0 else (l if l==g else l+(l-g)*math.sin(1/(l-g))); att=lambda l,g: mu(l,g)-mu(0.0,g); d=1.0; [print(k, round((att(d+1/(2*math.pi*k),d)-att(d,d))*(2*math.pi*k),6), round((att(d+1/(2*math.pi*k+math.pi/2),d)-att(d,d))*(2*math.pi*k+math.pi/2),6)) for k in (10,100,1000,10000)]"` (exit `0` — Prints 1.0 and 2.0 for k=10,100,1000,10000: the ACRT(1|1) difference quotient has two different limit points (1 and 2) as h->0+, so the limit does not exist, while the observed mean m(d)=d has slope 1.)

### [LOW] Scaled-level weights need not be negative when every treated dose exceeds the overall mean dose (`tkt_be17eab6dcb6`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper presents the scaled-by-dose decomposition as one that displays negative weights while its weights still add up to one. That blanket statement needs an extra condition: some treated doses must lie below the overall mean dose. In an allowed case where 90 percent of units are untreated and treated doses lie between 10 and 11, the overall mean dose is only 1.05, so every treated dose is above the mean. The scaled weight for a treated dose is then positive, the weight at dose zero is zero, and the weights sum to one, so this decomposition is a positive weighted average in that case. The decomposition formulas and their zero and one totals are correct; only the universal negative-weight interpretation is missing the support condition, so the main formulas and the Medicare application are not overturned.

**Evidence Anchors:**
- **Location:** Introduction, discussion of the TWFE decompositions in Theorem 3.4 (`text`)
> their dose, also displays negative weights, though their weights integrate up to one and not zero.
- **Location:** Section 3.3, discussion of Theorem 3.4 part (c) on scaled levels (`text`)
> includes negative weights under the same conditions as in part (b), though the weights integrate
- **Location:** Section 3.3, Theorem 3.4 part (c) (`text`)
> where ws(l) ≶0 for l ≶E[D], and
- **Location:** Section 3.2, discussion of Assumption 4(a) on treatment support (`text`)
> Assumption 4(a) allows for the smallest value of the treatment to be arbitrarily close to zero or
- **Location:** Section 3.2, discussion of Assumption 4(a) on treatment support (`text`)
> strictly larger than zero, both of which are common in applications.

**Math / Logic Trace:**

Take a dose distribution satisfying Assumptions 2 and 4(a): P(D=0)=0.9 and D given D>0 is uniform on (10,11), so the treated density is positive throughout (dL,dU)=(10,11) and the smallest treated dose is strictly above zero, which the paper explicitly allows. The overall mean is E[D]=0.1*10.5=1.05, which is below dL=10, and Var(D)=0.1*(331/3)-1.05^2=9.930833. For every treated dose l in (10,11), l>0, l-E[D]>0 and f_D(l)=0.1>0, so the Table 1 scaled-level weight ws(l)=l(l-E[D])f_D(l)/Var(D) is strictly positive; its smallest limiting value at l=10 is 0.901234. At l=0 the factor l makes ws(0)=0. Hence there are no negative scaled-level weights at all, while the integral of ws over treated doses is E[D(D-E[D])]/Var(D)=1, so the scaled decomposition is a convex (positive, summing-to-one) weighted average of ATT(l|l)/l in this case. The same support point applies to the levels discussion: treated levels weights (l-E[D])f_D(l)/Var(D) are all positive here and integrate over treated doses to E[D]P(D=0)/Var(D)=0.095158, exactly offset by the zero-dose weight wlev0=-0.095158 attached to ATT(0|0)=0, so a negative weight on a treated level effect does not arise. Negative treated weights in parts (b) and (c) therefore require the missing condition that the treated support extends below E[D] with positive density (dL<E[D] with mass below the mean), not merely the sign rule ws(l) has the sign of l-E[D] where the density is positive. This is localized: the four decomposition identities in Theorem 3.4 and Table 1, their combined zero/one integrals, and the causal-response weights were re-derived and numerically verified, and the levels decomposition still is not a summing-to-one average in this case (its treated weights total 0.095158).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper presents the scaled-by-dose decomposition as one that displays negative weights while its weights still add up to one. That blanket statement needs an extra condition: some treated doses must lie below the overall mean dose. In an allowed case where 90 percent of units are untreated and treated doses lie between 10 and 11, the overall mean dose is only 1.05, so every treated dose is above the mean. The scaled weight for a treated dose is then positive, the weight at dose zero is zero, and the weights sum to one, so this decomposition is a positive weighted average in that case. The decomposition formulas and their zero and one totals are correct; only the universal negative-weight interpretation is missing the support condition, so the main formulas and the Medicare application are not overturned.
  - **Anchor (Introduction, discussion of the TWFE decompositions in Theorem 3.4, `text`):**
    > their dose, also displays negative weights, though their weights integrate up to one and not zero.
  - **Anchor (Section 3.3, discussion of Theorem 3.4 part (c) on scaled levels, `text`):**
    > includes negative weights under the same conditions as in part (b), though the weights integrate
  - **Anchor (Section 3.3, Theorem 3.4 part (c), `text`):**
    > where ws(l) ≶0 for l ≶E[D], and
  - **Anchor (Section 3.2, discussion of Assumption 4(a) on treatment support, `text`):**
    > Assumption 4(a) allows for the smallest value of the treatment to be arbitrarily close to zero or
  - **Anchor (Section 3.2, discussion of Assumption 4(a) on treatment support, `text`):**
    > strictly larger than zero, both of which are common in applications.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed as a localized, minor overstatement in the interpretation of Theorem 3.4, not in the decomposition formulas themselves. I independently checked Theorem 3.4, Table 1, the surrounding Section 3.3 discussion, footnote 6, Remark 3.2, and the appendix discussion, and found no condition requiring treated doses below the overall mean dose E[D]. The sign rule in Theorem 3.4(c) is correct conditionally (the scaled weight has the sign of l-E[D] where the density is positive), but it does not guarantee that any treated dose lies below E[D]. A distribution allowed by the paper's assumptions makes this concrete: 90% untreated (P(D=0)=0.9, allowed since Assumption 2 only requires P(D=0)>0) and treated doses uniform on (10,11) (allowed since Assumption 4(a) explicitly allows the smallest treated dose to be strictly larger than zero). Then E[D]=0.1*10.5=1.05, which is below the smallest treated dose 10, and Var(D)=9.930833. The scaled-level weight l(l-E[D])f_D(l)/Var(D) with f_D(l)=0.1 is therefore positive for every treated dose (limiting value 0.901234 at l=10, increasing on (10,11)), equals 0 at l=0, and still integrates to 1. So in this allowed case the scaled decomposition has no negative weights at all, contrary to the unconditional Introduction and part (c) discussion sentences. The same case shows treated levels weights are all positive (integrating to 0.095158 over treated doses, exactly offset by the zero-dose weight -0.095158 attached to ATT(0|0)=0). The four decomposition identities and their zero/one weight totals in Theorem 3.4 and Table 1 were re-derived and are correct, so this flaw is minor and does not overturn the main formulas or the Medicare application; it only means the negative-weight interpretation needs the missing support condition that some treated mass lies below E[D].
  - **Anchor (Introduction, discussion of the TWFE decompositions in Theorem 3.4, `text`):**
    > their dose, also displays negative weights, though their weights integrate up to one and not zero.
  - **Anchor (Section 3.3, discussion of Theorem 3.4 part (c) on scaled levels, `text`):**
    > includes negative weights under the same conditions as in part (b), though the weights integrate
  - **Anchor (Section 3.3, Theorem 3.4 part (c), `text`):**
    > where ws(l) ≶0 for l ≶E[D], and
  - **Anchor (Section 3.2, discussion of Assumption 4(a) on treatment support, `text`):**
    > Assumption 4(a) allows for the smallest value of the treatment to be arbitrarily close to zero or
  - **Anchor (Section 3.2, discussion of Assumption 4(a) on treatment support, `text`):**
    > strictly larger than zero, both of which are common in applications.
  - **Anchor (Section 3.2, Assumption 2 (Treatment), `text`):**
    > In addition, P(D = 0) > 0.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (2)

### [LOW] Comparison-group weight on treated hospitals is about a third, not more than half (`tkt_f5b8822c9212`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Section 6.2 the paper explains why the TWFE coefficient is pulled down by saying that slightly more than half of the weight on the comparison group's outcome paths falls on hospitals with a positive dose. In the weighted comparison of Equation (3.1), each hospital is weighted by how far its dose is from the overall mean dose (about 0.39). Integrating the dose density plotted in Figure 7, positive-dose hospitals below that mean contribute a weight integral of 0.0269, while untreated hospitals contribute 0.0588, so the weighted share on positive-dose hospitals is 31 percent, not more than half. The more-than-half figure matches the unweighted headcount share (57 percent of below-mean hospitals have a positive dose), which is not the weight used in Equation (3.1). The direction of the bias is unchanged, since any positive weighted share pulls the comparison group's average up, and the reported numerator (0.60) and denominator (0.53) themselves check out, so the main estimates are unaffected.

**Evidence Anchors:**
- **Location:** Section 6.2, paragraph discussing Equation (3.1) and the TWFE numerator and denominator (`text`)
> more than half of the weight on paths of outcomes in the effective comparison group falls on hospitals
- **Location:** Section 6.2, paragraph discussing Equation (3.1) and the TWFE numerator and denominator (`text`)
> with a positive dose. This biases βtwfe downward relative to ATT loc—our estimate of the numerator
- **Location:** Section 6.2, Figure 7 caption (`text`)
> Figure 7: Weighting Schemes for TWFE and Dose Distribution Among Treated

**Math / Logic Trace:**

Of the 5,881 hospitals, 4,987 have a positive dose (Section 6.2), so the untreated share is 894/5881 = 0.1520 and the treated share is 0.8480. The treated-dose density plotted in Figure 7 integrates to a treated mean dose of 0.4564 (the paper reports 0.45), giving an overall mean dose E[D] = 0.8480 x 0.4564 = 0.3870. Equation (3.1) weights below-mean hospitals in proportion to their distance below E[D]. Integrating the Figure 7 density, the positive-dose contribution is integral from 0 to E[D] of (E[D]-m) f(m) dm = 0.02694 over all hospitals, while untreated hospitals (dose 0, distance E[D]) contribute E[D] x 0.1520 = 0.05883. The weighted share on positive-dose hospitals is therefore 0.02694 / (0.02694 + 0.05883) = 0.314, not more than one half. The same extracted density reproduces the paper's Equation (3.1) denominator (upper component 0.5818 minus lower component 0.0531 = 0.5287, reported as 0.53) and, combined with the Figure 5 effect curve, the reported numerator of 0.60, which validates the extraction. By contrast, the unweighted headcount share P(0<D<E[D]) / P(D<=E[D]) = 0.203/(0.203+0.152) = 0.572 is indeed slightly more than half, but that is a count share, not the distance weight in Equation (3.1).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Section 6.2 the paper explains why the TWFE coefficient is pulled down by saying that slightly more than half of the weight on the comparison group's outcome paths falls on hospitals with a positive dose. In the weighted comparison of Equation (3.1), each hospital is weighted by how far its dose is from the overall mean dose (about 0.39). Integrating the dose density plotted in Figure 7, positive-dose hospitals below that mean contribute a weight integral of 0.0269, while untreated hospitals contribute 0.0588, so the weighted share on positive-dose hospitals is 31 percent, not more than half. The more-than-half figure matches the unweighted headcount share (57 percent of below-mean hospitals have a positive dose), which is not the weight used in Equation (3.1). The direction of the bias is unchanged, since any positive weighted share pulls the comparison group's average up, and the reported numerator (0.60) and denominator (0.53) themselves check out, so the main estimates are unaffected.
  - **Anchor (Section 6.2, paragraph discussing Equation (3.1) and the TWFE numerator and denominator, `text`):**
    > more than half of the weight on paths of outcomes in the effective comparison group falls on hospitals
  - **Anchor (Section 6.2, paragraph discussing Equation (3.1) and the TWFE numerator and denominator, `text`):**
    > with a positive dose. This biases βtwfe downward relative to ATT loc—our estimate of the numerator
  - **Anchor (Section 6.2, Figure 7 caption, `text`):**
    > Figure 7: Weighting Schemes for TWFE and Dose Distribution Among Treated

### [LOW] Stated significance range mixes the point-wise and uniform bands in Figure 5 (`tkt_b0faf67116ef`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 6.2 states that the effect is rejected as zero for doses between 0.05 and 0.78, a range said to contain 96 percent of treated hospitals. Reading the two plotted bands in Figure 5, the dark point-wise band excludes zero from about 0.048 to 0.882, while the wider uniform band excludes zero from about 0.101 to 0.782. The quoted range therefore takes its lower endpoint from the point-wise band and its upper endpoint from the uniform band, and its 96 percent figure matches the uniform band's range (about 96.5 percent of treated hospitals), not the stated range, which contains about 98.3 percent of treated hospitals. Under either band on its own the effect is still rejected over most of the dose support, so the average level effect and the paper's conclusions are unaffected.

**Evidence Anchors:**
- **Location:** Section 6.2, discussion of the Figure 5 estimates of ATT(m|m) (`text`)
> for values of m below 5 percent, but we reject zero for doses between 0.05 and 0.78, which contains
- **Location:** Section 6.2, discussion of the Figure 5 estimates of ATT(m|m) (`text`)
> 96 percent of treated hospitals.
- **Location:** Section 6.2, Figure 5 notes (`text`)
> confidence interval, and the lighter-shaded region is the 95-percent honest and sup-norm rate-adaptive uniform confidence band.

**Math / Logic Trace:**

Figure 5's notes define the dark band as the 95-percent point-wise interval and the lighter band as the uniform band. Reading the plotted band edges in Figure 5, the dark band's lower edge crosses zero at doses 0.048 and 0.882, while the light band's lower edge crosses zero at doses 0.101 and 0.782. So no single band gives the quoted 0.05 to 0.78 range: 0.05 matches the point-wise lower crossing and 0.78 matches the uniform upper crossing. Cumulative treated-hospital shares at these thresholds, from the dose histogram plotted in Figure 5 (the Figure 7 density gives the same values within 0.002), are F(0.05)=0.0109 and F(0.78)=0.9940, so the stated range contains 0.9940-0.0109 = 0.9831, about 98.3 percent, not 96 percent. The uniform band's own range contains F(0.782)-F(0.101) = 0.9942-0.0287 = 0.9655, about 96.5 percent, matching the quoted percent; the point-wise range contains 0.9990-0.0105 = 0.9885. The sentence thus combines three numbers from two different bands.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 6.2 states that the effect is rejected as zero for doses between 0.05 and 0.78, a range said to contain 96 percent of treated hospitals. Reading the two plotted bands in Figure 5, the dark point-wise band excludes zero from about 0.048 to 0.882, while the wider uniform band excludes zero from about 0.101 to 0.782. The quoted range therefore takes its lower endpoint from the point-wise band and its upper endpoint from the uniform band, and its 96 percent figure matches the uniform band's range (about 96.5 percent of treated hospitals), not the stated range, which contains about 98.3 percent of treated hospitals. Under either band on its own the effect is still rejected over most of the dose support, so the average level effect and the paper's conclusions are unaffected.
  - **Anchor (Section 6.2, discussion of the Figure 5 estimates of ATT(m|m), `text`):**
    > for values of m below 5 percent, but we reject zero for doses between 0.05 and 0.78, which contains
  - **Anchor (Section 6.2, discussion of the Figure 5 estimates of ATT(m|m), `text`):**
    > 96 percent of treated hospitals.
  - **Anchor (Section 6.2, Figure 5 notes, `text`):**
    > confidence interval, and the lighter-shaded region is the 95-percent honest and sup-norm rate-adaptive uniform confidence band.


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
