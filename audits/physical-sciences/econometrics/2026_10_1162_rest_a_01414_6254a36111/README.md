# Audit Report: Difference-in-Differences Estimators of Intertemporal Treatment Effects

## Executive Summary

- **Paper ID:** `10_1162_rest_a_01414_6254a36111`
- **Status:** `in_review`
- **Authors:** Clément de Chaisemartin, Xavier D’Haultfœuille
- **Year:** 2026
- **Venue:** The Review of Economics and Statistics
- **Discipline:** Physical Sciences
- **DOI:** `10.1162/rest_a_01414`
- **arXiv ID:** `2007.04267`
- **Paper Type:** `methodological`
- **Identification Strategy:** Difference-in-differences under no-anticipation (Assumption 1) and parallel trends in the status-quo potential outcome for groups with the same period-one treatment (Assumption 2), in staggered first-switch designs: switchers are compared with not-yet-switchers who had the same baseline treatment and have not yet changed treatment; the Favara and Imbs (2015) application compares counties in states that lift banking restrictions at different times and intensities with counties in states that have not yet deregulated
- **Generated At:** 2026-12-17 23:12:51 UTC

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
| Withdrawn (`WITHDRAWN`) | 1 |
| In Progress | 3 |
| Total Tickets | 6 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 3, Estimation of the non-normalized event-study effects (Lemma 1)]: Under no anticipation and parallel trends in the status-quo outcome among groups with the same period-one treatment, the proposed DIDl event-study estimator is conditionally unbiased for the average actual-versus-status-quo effect of having been exposed to a weakly higher treatment dose for l periods.
  > Lemma 1 implies that DIDlis conditionally unbiased for δlunder Assumptions 1 and 2.
- **`C2`** [Abstract; Section 3, Normalized actual-versus-status-quo and event-study effects (Lemma 2)]: The proposed normalized DID estimators are unbiased for a weighted average of the effects of the current treatment and its first l-1 lags, with weights summing to one and non-negative under Design Restriction 2, giving them a slope interpretation that the non-normalized DIDl estimators lack in general designs.
  > for a weighted average of the effect of the current treatment and of its l−1 first lags
- **`C3`** [Introduction; Section 4, Current Practice (Propositions 1-3, especially Proposition 2 on local projections)] (Tables: table_2): The three conventional TWFE regressions used for dynamic effects in non-binary/non-staggered designs (treatment-intensity-by-period-FE, local-projection, and distributed-lag) need not estimate a convex combination of the underlying effects and may violate no-sign-reversal; the local-projection version is biased even with homogeneous treatment effects.
  > those three re-gressions may not estimate a convex combination of the δg,ls.
- **`C4`** [Section 5, DIDl estimators for the loan-volume outcome; Figure 1 (top panels)]: In the Favara and Imbs (2015) banking-deregulation application, the effect on log loan-volume growth builds up with years of exposure and becomes statistically significant and persistent (DID5 = 0.148), contrary to Favara and Imbs' finding of short-lived effects; their local-projection coefficients become small because the sum of decomposition weights falls and turns negative at longer horizons.
  > (DID5 = 0.148, s.e.=0.064).
- **`C5`** [Section 5, DIDl estimators for the houses-prices outcome; Figure 1 (bottom-centre panel)]: For house-price growth in the same banking-deregulation application, the DIDl effect builds up over exposure length and is significant at the 5% level after five years (DID5 = 0.026), with small and fairly precisely estimated placebos that suggest any differential pre-trend would if anything downward-bias the estimates.
  > after five years of exposure (DID5 = 0.026, s.e.=0.010).

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [HIGH] Pre-trend check covers only 3 years while long-horizon effects need up to 8 years (`tkt_0db9ac975626`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Figure 1 the loan-volume and house-price effects are shown for up to eight years of exposure, but the before-deregulation comparison ('placebo') is shown for only three years. The two longer placebo checks, covering only 128 and 120 of the 905 switching counties, are dropped. A joint non-significant result over 3 years (p=0.400 for loans, p=0.703 for house prices) therefore cannot rule out county-versus-control trend differences over the remaining years that would bias the five- and eight-year effects. The text warns about this limit for loans, but the house-price discussion presents the small placebos as reassuring and the introduction presents the long-run effects without this qualification.

**Evidence Anchors:**
- **Location:** Section 5, DIDl and DIDn estimators, Details on the design (`text`, file `parsed/paper.md`)
> only three apply to more than 50% of the 905 counties
- **Location:** Section 5, DIDl and DIDn estimators, Details on the design (`text`, file `parsed/paper.md`)
> The four and fifth placebos only apply to 128 and 120 counties respectively, so we do
- **Location:** Section 5, DIDl estimators for the loan-volume outcome (`text`, file `parsed/paper.md`)
> the parallel-trends assumption over three years, whereas that assumption has to hold for
- **Location:** Section 5, DIDl estimators for the loan-volume outcome (`text`, file `parsed/paper.md`)
> eight years for DID8 to be unbiased. Overall, even if the placebos do not clearly indicate
- **Location:** Section 5, Figure 1 loan-volume panel (`text`, file `parsed/paper.md`)
> are jointly insignificant (F-test p-value=0.400). But the placebos are relatively large, and
- **Location:** Section 5, DIDl estimators for the house-prices outcome (`text`, file `parsed/paper.md`)
> (F-test p-value=0.703). For this outcome, the placebos are small, fairly precisely estimated,

**Math / Logic Trace:**

1) The estimand at horizon 8 requires comparable status-quo trends over 8 years; the paper states this explicitly. 2) Reported placebos mimic horizons 1-3 only: coverage is 3/8 = 0.375 of the longest horizon and 3/5 = 0.600 of the horizon at which the headline 5%-significant DID5 results appear, leaving 5 uncovered years for DID8. 3) Dropped placebos 4 and 5 cover only 128/905 = 0.141 and 120/905 = 0.133 of switchers, so extending the pre-check is not shown either. 4) Joint p-values 0.400 (loans) and 0.703 (house prices) are failures to reject zero pre-differences over the checked 3 years; they are not bounds on trend differences in years 4-8. Hence long-horizon persistence in C4/C5 rests on an extrapolation of the trend assumption well beyond what is tested, contrary to the reassuring house-price reading.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Figure 1 the loan-volume and house-price effects are shown for up to eight years of exposure, but the before-deregulation comparison ('placebo') is shown for only three years. The two longer placebo checks, covering only 128 and 120 of the 905 switching counties, are dropped. A joint non-significant result over 3 years (p=0.400 for loans, p=0.703 for house prices) therefore cannot rule out county-versus-control trend differences over the remaining years that would bias the five- and eight-year effects. The text warns about this limit for loans, but the house-price discussion presents the small placebos as reassuring and the introduction presents the long-run effects without this qualification.
  - **Anchor (Section 5, DIDl and DIDn estimators, Details on the design, `text`, `parsed/paper.md`):**
    > only three apply to more than 50% of the 905 counties
  - **Anchor (Section 5, DIDl and DIDn estimators, Details on the design, `text`, `parsed/paper.md`):**
    > The four and fifth placebos only apply to 128 and 120 counties respectively, so we do
  - **Anchor (Section 5, DIDl estimators for the loan-volume outcome, `text`, `parsed/paper.md`):**
    > the parallel-trends assumption over three years, whereas that assumption has to hold for
  - **Anchor (Section 5, DIDl estimators for the loan-volume outcome, `text`, `parsed/paper.md`):**
    > eight years for DID8 to be unbiased. Overall, even if the placebos do not clearly indicate
  - **Anchor (Section 5, Figure 1 loan-volume panel, `text`, `parsed/paper.md`):**
    > are jointly insignificant (F-test p-value=0.400). But the placebos are relatively large, and
  - **Anchor (Section 5, DIDl estimators for the house-prices outcome, `text`, `parsed/paper.md`):**
    > (F-test p-value=0.703). For this outcome, the placebos are small, fairly precisely estimated,
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed in its narrowed form. The arithmetic and design facts are correct: only three placebos are reported, covering 3 of the 8 years needed for DID8, and placebos 4-5 cover only 128 and 120 of 905 counties. The authors do candidly warn for loans that they can only test three years whereas eight years are needed and that undetected violations could substantially bias estimates, so that part is addressed. The residual flaw the ticket identifies remains: for house prices the text presents the same three-year placebos as small and fairly precise and concludes any differential pre-trend would downward-bias the effects, without repeating the three-versus-eight-year limitation, and the introduction presents very persistent effects on credit supply and house prices without that qualification. Three precisely estimated pre-trend years cannot establish the direction of bias over the remaining years, and the Web Appendix sign argument for placebos requires an additional sign-homogeneity condition not invoked for this house-price claim. The loan-volume caveat therefore does not cure the house-price and introduction overreach.
  - **Anchor (Section 5, Details on the design, `text`, `parsed/paper.md`):**
    > only three apply to more than 50% of the 905 counties
  - **Anchor (Section 5, DIDl estimators for the loan-volume outcome, `text`, `parsed/paper.md`):**
    > the parallel-trends assumption over three years, whereas that assumption has to hold for
  - **Anchor (Section 5, DIDl estimators for the loan-volume outcome, `text`, `parsed/paper.md`):**
    > eight years for DID8 to be unbiased. Overall, even if the placebos do not clearly indicate
  - **Anchor (Section 5, DIDl estimators for the house-prices outcome, `text`, `parsed/paper.md`):**
    > (F-test p-value=0.703). For this outcome, the placebos are small, fairly precisely estimated,
  - **Anchor (Section 5, DIDl estimators for the house-prices outcome, `text`, `parsed/paper.md`):**
    > suggest that if anything, differential pre-trends would downward-bias the estimated effects.
  - **Anchor (Introduction, revisit of Favara and Imbs (2015), `text`, `parsed/paper.md`):**
    > have very persistent effects on the growth of credit supply and house prices.

### [MEDIUM] Failing to reject constant normalized effects (p=0.328) is treated as evidence against short-lived effects (`tkt_be09b58dce1d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** For loan volume, the paper tests whether the normalized effects are constant over exposure length and reports p=0.328. It then says this non-rejection 'goes against' the conclusion that deregulation effects are short-lived. But a p-value of 0.328 only means the data do not reject exact constancy at conventional levels; it does not show constancy is true, especially since the first normalized estimate is described as much larger than the others yet imprecisely estimated, and no standard errors or power calculation for this test are reported in the text. The test is also run on a reduced sample of 632 counties (773 counties with an 8-year estimate, minus 141 in multiple-change states), so it need not represent all switchers.

**Evidence Anchors:**
- **Location:** Section 5, normalized DID estimators for the loan-volume outcome (`text`, file `parsed/paper.md`)
> larger than the other estimates but also imprecisely estimated, all estimates are relatively
- **Location:** Section 5, normalized DID estimators for the loan-volume outcome (`text`, file `parsed/paper.md`)
> close to each other, suggesting that treatment effects are relatively stable over time, and that
- **Location:** Section 5, normalized DID estimators for the loan-volume outcome (`text`, file `parsed/paper.md`)
> The test is not rejected (p-value = 0.328), which goes against the authors
- **Location:** Section 5, normalized DID estimators for the loan-volume outcome (`text`, file `parsed/paper.md`)
> we restrict the sample of switchers to the 773 counties for which DIDg,8 can be computed,
- **Location:** Section 5, normalized DID estimators for the loan-volume outcome (`text`, file `parsed/paper.md`)
> and further discard 141 switchers in states that experienced more than one treatment change

**Math / Logic Trace:**

Equality test: H0 is constancy of normalized effects across l. p = 0.328 > 0.10 > 0.05, so H0 is not rejected; logically this is 'insufficient evidence against H0', not evidence that H0 holds (accepting the null). Converting non-rejection into a substantive claim that effects do not decay requires either an equivalence bound or reported precision/power, neither of which is given: the text flags DIDn_1 as much larger but imprecise, so the pattern most suggestive of an initially large, decaying per-lag effect is exactly the least precisely estimated point, and the joint equality test can easily lack power against it. The restricted sample is 773 - 141 = 632 counties (141/773 = 0.182 discarded), further limiting the test's scope. The C4 rebuttal of Favara and Imbs' short-lived finding is therefore overstated insofar as it leans on this non-rejection.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** For loan volume, the paper tests whether the normalized effects are constant over exposure length and reports p=0.328. It then says this non-rejection 'goes against' the conclusion that deregulation effects are short-lived. But a p-value of 0.328 only means the data do not reject exact constancy at conventional levels; it does not show constancy is true, especially since the first normalized estimate is described as much larger than the others yet imprecisely estimated, and no standard errors or power calculation for this test are reported in the text. The test is also run on a reduced sample of 632 counties (773 counties with an 8-year estimate, minus 141 in multiple-change states), so it need not represent all switchers.
  - **Anchor (Section 5, normalized DID estimators for the loan-volume outcome, `text`, `parsed/paper.md`):**
    > larger than the other estimates but also imprecisely estimated, all estimates are relatively
  - **Anchor (Section 5, normalized DID estimators for the loan-volume outcome, `text`, `parsed/paper.md`):**
    > close to each other, suggesting that treatment effects are relatively stable over time, and that
  - **Anchor (Section 5, normalized DID estimators for the loan-volume outcome, `text`, `parsed/paper.md`):**
    > The test is not rejected (p-value = 0.328), which goes against the authors
  - **Anchor (Section 5, normalized DID estimators for the loan-volume outcome, `text`, `parsed/paper.md`):**
    > we restrict the sample of switchers to the 773 counties for which DIDg,8 can be computed,
  - **Anchor (Section 5, normalized DID estimators for the loan-volume outcome, `text`, `parsed/paper.md`):**
    > and further discard 141 switchers in states that experienced more than one treatment change
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** The ticket is correct that a non-rejection at p=0.328 is not proof of exact constancy, but it overstates the authors' language and role of this test into a major non-significant-spin flaw. The authors themselves use hedged wording — estimates are close, suggesting effects are relatively stable — and in the same passage they flag that the first normalized estimate is much larger but imprecisely estimated; Figure 1 displays 95% confidence intervals on all panels, so precision is shown rather than hidden. They also state results are not very different without the sample restriction, answering the reduced-sample scope concern in the main text. Most importantly, the persistence rebuttal does not lean solely on p=0.328: the non-normalized loan effect is reported significant at five years and the local-projection weight decomposition is presented as the explanation for vanishing coefficients. Read in full context this is a suggestive, hedged interpretation of a formal equality test, not a claim that non-rejection proves constancy. The ideal text would avoid treating non-rejection as affirmative evidence and would report directional tests/power, but as a major flaw the ticket is overstated.
  - **Anchor (Section 5, normalized DID estimators for the loan-volume outcome, `text`, `parsed/paper.md`):**
    > close to each other, suggesting that treatment effects are relatively stable over time, and that
  - **Anchor (Section 5, normalized DID estimators for the loan-volume outcome, `text`, `parsed/paper.md`):**
    > larger than the other estimates but also imprecisely estimated, all estimates are relatively
  - **Anchor (Section 5, normalized DID estimators for the loan-volume outcome, `text`, `parsed/paper.md`):**
    > (results are not very different if one does not restrict the sample)
  - **Anchor (Figure 1 notes, confidence intervals, `text`, `parsed/paper.md`):**
    > shown in red on all panels.
  - **Anchor (Section 5, DIDl estimators for the loan-volume outcome, `text`, `parsed/paper.md`):**
    > (DID5 = 0.148, s.e.=0.064)
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `DEFENDED`
  - **Rationale:** DEFENDED on new grounds. The Meta-Reviewer is right that surrounding language is hedged and that separate context exists, but neither point answers the specific sentence at issue. A significant cumulative effect at five years shows the total effect is still present at year five; it does not show that current and lagged per-year effects are equal. Likewise, showing that older local-projection coefficients shrink because their weights sum to less than one, or below zero, explains those coefficients mechanically whatever the true lag pattern is. The paper's own Appendix separates the tests: equality of lag effects is one implication, while positive-but-decreasing lag effects, the tend-to-disappear pattern, has its own multivariate inequality test, which Section 5 does not report. My new 1/l calculation makes the missed point concrete: in the restricted sample each lag receives weight 1/l, and the text says the first normalized estimate is much larger than the later, relatively close estimates. For any such ordering a>b, the implied average effect of lags 1 to 7 at horizon 8, (8b-a)/7, is below b and below a, so the point pattern itself describes declining lag effects; the equality test (p=0.328, 7 restrictions over 8 horizons) merely fails to distinguish that pattern from constancy given the imprecise first estimate. The Introduction stronger claim of very persistent effects, said to differ sharply from Favara and Imbs, therefore rests in this passage on treating non-rejection as affirmative evidence against short-lived effects, without the directional test the Appendix provides or an equivalence or power analysis.
  - **Anchor (Section 5, normalized DID estimators for the loan-volume outcome, `text`, `parsed/paper.md`):**
    > deregulations only have short-lived effects on mortgage volume.
  - **Anchor (Introduction, revisit of Favara and Imbs (2015), `text`, `parsed/paper.md`):**
    > have very persistent effects on the growth of credit supply and house prices.
  - **Anchor (Web Appendix 1.9, discussion of Lemma 7, `appendix`, `parsed/paper.md`):**
    > treatment effects tend to disappear as time since exposure increases.
  - **Anchor (Web Appendix 1.9, Lemma 7 Point 2 testable implication, `appendix`, `parsed/paper.md`):**
    > positive but decreasing with the number of lags, and of the null hypothesis that treatment effects
  - **Anchor (Web Appendix 1.9, testing the implications of Lemma 7, `appendix`, `parsed/paper.md`):**
    > a joint equality test for the first testable implication, and a multivariate inequality test for the
  - **Anchor (Section 5, normalized DID estimators for the loan-volume outcome, restricted sample, `text`, `parsed/paper.md`):**
    > each lag receives a weight equal to 1/l.
  - **Anchor (Section 5, normalized DID estimators for the loan-volume outcome, `text`, `parsed/paper.md`):**
    > larger than the other estimates but also imprecisely estimated, all estimates are relatively
  - **Anchor (Section 5, DIDl estimators for the loan-volume outcome, `text`, `parsed/paper.md`):**
    > (DID5 = 0.148, s.e.=0.064)
  - **Verification Command (`analysis`):** `python3 -c "p=0.328; print('constancy_p_value=%.3f'%p); print('rejected_at_5pct=%s'%(p<0.05)); print('rejected_at_10pct=%s'%(p<0.10)); print('equality_restrictions_for_constancy_over_8_horizons=%d'%7); [print('example_didn1_over_later_level=%.1f implied_avg_lag1_to_7_at_l8_over_later_level=%.3f'%(a,(8-a)/7)) for a in (1.5,2.0,3.0)]; print('note=ratios_are_illustrative_examples_satisfying_text_ordering_not_paper_estimates')"` (exit `0` — constancy_p_value=0.328; rejected_at_5pct=False; rejected_at_10pct=False; equality_restrictions_for_constancy_over_8_horizons=7; example_didn1_over_later_level=1.5 implied_avg_lag1_to_7_at_l8_over_later_level=0.929; example_didn1_over_later_level=2.0 implied_avg_lag1_to_7_at_l8_over_later_level=0.857; example_didn1_over_later_level=3.0 implied_avg_lag1_to_7_at_l8_over_later_level=0.714; ratios are illustrative scale-free examples satisfying the text ordering (first estimate much larger), not paper estimates)
- **R4 — `meta_reviewer` (muse-ember-1.1-max):** `DEFENDED` → `CONSENSUS_FLAW`
  - **Rationale:** Final adjudication: the flaw is established in its narrow form. The Round 2 challenge correctly noted hedged surrounding language, a significant cumulative loan effect at five years, and a local-projection decomposition, but none of those answers the specific inference at issue. A significant cumulative DID5 shows a total effect remains at year five; it does not show current and lagged per-year effects are equal. The weight decomposition explains why local-projection coefficients shrink mechanically whatever the true lag pattern is. The text itself reports the first normalized estimate as much larger but imprecise, then treats failure to reject constancy at p=0.328 as going against short-lived effects. Non-rejection is not affirmative evidence for constancy, especially with no equivalence bound or power analysis. The Round 3 algebra strengthens this: in the restricted sample each lag has weight 1/l, so if the first normalized estimate exceeds the later level, the implied average of lags 1-7 at horizon 8, (8b-a)/7, lies below the later level, i.e. the point pattern points toward declining lag effects rather than constancy. The paper's own appendix separates this case: positive-but-decreasing lag effects have a multivariate inequality test, distinct from the joint equality test reported in Section 5, and that directional test is not reported. The hedged word 'suggesting' therefore does not cure the later substantive use of the non-rejection, which supports the Introduction's stronger claim of very persistent effects differing sharply from Favara and Imbs. This decision concerns only that non-significant-spin inference; it does not by itself overturn the DIDl estimates or the local-projection decomposition.
  - **Anchor (Section 5, normalized DID estimators for the loan-volume outcome, `text`, `parsed/paper.md`):**
    > The test is not rejected (p-value = 0.328), which goes against the authors
  - **Anchor (Section 5, normalized DID estimators for the loan-volume outcome, `text`, `parsed/paper.md`):**
    > deregulations only have short-lived effects on mortgage volume.
  - **Anchor (Section 5, normalized DID estimators for the loan-volume outcome, `text`, `parsed/paper.md`):**
    > larger than the other estimates but also imprecisely estimated, all estimates are relatively
  - **Anchor (Section 5, normalized DID estimators for the loan-volume outcome, `text`, `parsed/paper.md`):**
    > close to each other, suggesting that treatment effects are relatively stable over time, and that
  - **Anchor (Section 5, normalized DID estimators for the loan-volume outcome, restricted sample, `text`, `parsed/paper.md`):**
    > each lag receives a weight equal to 1/l.
  - **Anchor (Introduction, revisit of Favara and Imbs (2015), `text`, `parsed/paper.md`):**
    > have very persistent effects on the growth of credit supply and house prices.
  - **Anchor (Web Appendix 1.9, discussion of Lemma 7, `appendix`, `parsed/paper.md`):**
    > treatment effects tend to disappear as time since exposure increases.
  - **Anchor (Web Appendix 1.9, Lemma 7 Point 2 testable implication, `appendix`, `parsed/paper.md`):**
    > positive but decreasing with the number of lags, and of the null hypothesis that treatment effects
  - **Anchor (Web Appendix 1.9, testing the implications of Lemma 7, `appendix`, `parsed/paper.md`):**
    > a joint equality test for the first testable implication, and a multivariate inequality test for the
  - **Anchor (Section 5, DIDl estimators for the loan-volume outcome, `text`, `parsed/paper.md`):**
    > (DID5 = 0.148, s.e.=0.064)
  - **Verification Command (`analysis`):** `python3 -c "p=0.328; print('constancy_p_value=%.3f'%p); print('rejected_at_5pct=%s'%(p<0.05)); print('rejected_at_10pct=%s'%(p<0.10)); print('equality_restrictions_for_constancy_over_8_horizons=%d'%7); [print('example_didn1_over_later_level=%.1f implied_avg_lag1_to_7_at_l8_over_later_level=%.3f'%(a,(8-a)/7)) for a in (1.5,2.0,3.0)]; print('restricted_counties=%d'%(773-141)); print('note=ratios_are_illustrative_examples_satisfying_text_ordering_not_paper_estimates')"` (exit `0` — constancy_p_value=0.328; rejected_at_5pct=False; rejected_at_10pct=False; equality_restrictions_for_constancy_over_8_horizons=7; example_didn1_over_later_level=1.5 implied_avg_lag1_to_7_at_l8_over_later_level=0.929; example_didn1_over_later_level=2.0 implied_avg_lag1_to_7_at_l8_over_later_level=0.857; example_didn1_over_later_level=3.0 implied_avg_lag1_to_7_at_l8_over_later_level=0.714; restricted_counties=632; ratios are illustrative scale-free examples satisfying the text ordering (first estimate much larger), not paper estimates)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (3)

### [HIGH] Proposition 3 needs common never-treated trends, not only the stated parallel-trends assumption (`tkt_c64b49121ddc`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Proposition 3 is stated under Assumptions 1-2, but those assumptions only require a common status-quo trend among groups that start with the same baseline dose. Groups starting at different doses can have different never-treated trends, and a regression with only group and period effects cannot absorb that difference. In a six-group example satisfying the stated assumptions and a correctly specified distributed-lag model with a constant effect of 2, the distributed-lag coefficient is 0.461 instead of the decomposition's prediction of 2. The result needs an extra condition, such as everyone starting at zero or a common trend in the never-treated outcome.

**Evidence Anchors:**
- **Location:** Section 4.3, Proposition 3 (`text`, file `parsed/paper.md`)
> Proposition 3 (Application of Corollary 1 in de Chaisemartin and D’Haultfœuille (2023a)
- **Location:** Section 4.3, Proposition 3 (`text`, file `parsed/paper.md`)
> to Regression 3) If Regression 3 is well-defined, Assumptions 1-2 hold and for all g and
- **Location:** Section 2, Assumption 2 (`text`, file `parsed/paper.md`)
> Assumption 2 requires that if two groups have the same period-one treatment, then they have

**Math / Logic Trace:**

The proof of the decomposition writes Y_{g,t}=Y_{g,t}(0^t)+sum_l gamma^l_{g,t}D_{g,t-l} and uses Regression 3's group and period fixed effects to absorb E[Y_{g,t}(0^t)|D]. That step is valid if the all-zero outcome has a group-plus-period form, or if every group has D_{g,1}=0 so the status quo in Assumption 2 is the all-zero outcome. Assumption 2 as stated imposes common trends only for groups with the same D_{g,1}, for the status-quo outcome that keeps that baseline dose. It does not equate all-zero trends across different baseline doses. Counterexample (K=0): D paths in the script have baseline-0 groups switching up at periods 3, 5, or never and baseline-1 groups switching down at periods 4, 5, or never. Let Y_{g,t}(d)=alpha_g+t*1{D_{g,1}=1}+2*d_t, alpha_g=0,10,...,50. No anticipation holds (only current d_t matters). Status-quo trends are 0 for every baseline-0 group and 1 for every baseline-1 group, so Assumption 2 holds. The linear model holds with gamma_{g,t}^0=2 for all cells and all binary (indeed all real) doses. Proposition 3 predicts the coefficient is a weighted average of gamma with weights summing to one, hence 2. OLS of Y on group effects, period effects and D gives 0.4611398964, because the term t*1{D_{g,1}=1} is neither group-plus-period nor spanned by the regressors and is correlated with the residualised treatment. Weight sum for the own lag is printed as 1.0, so the failure is the omitted baseline-specific trend term, not weight normalisation. Restricting to D_{g,1}=0 for all g, or assuming common all-zero trends (or baseline-dose-by-period effects), repairs the proposition; as printed the exact decomposition and its weight-sum claims do not follow from Assumptions 1-2.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Proposition 3 is stated under Assumptions 1-2, but those assumptions only require a common status-quo trend among groups that start with the same baseline dose. Groups starting at different doses can have different never-treated trends, and a regression with only group and period effects cannot absorb that difference. In a six-group example satisfying the stated assumptions and a correctly specified distributed-lag model with a constant effect of 2, the distributed-lag coefficient is 0.461 instead of the decomposition's prediction of 2. The result needs an extra condition, such as everyone starting at zero or a common trend in the never-treated outcome.
  - **Anchor (Section 4.3, Proposition 3, `text`, `parsed/paper.md`):**
    > Proposition 3 (Application of Corollary 1 in de Chaisemartin and D’Haultfœuille (2023a)
  - **Anchor (Section 4.3, Proposition 3, `text`, `parsed/paper.md`):**
    > to Regression 3) If Regression 3 is well-defined, Assumptions 1-2 hold and for all g and
  - **Anchor (Section 2, Assumption 2, `text`, `parsed/paper.md`):**
    > Assumption 2 requires that if two groups have the same period-one treatment, then they have

### [LOW] Proposition 3's linearity assumption covers only binary dose vectors (`tkt_f8ae2f6de087`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Proposition 3 assumes a linear dose response only when every dose is 0 or 1. The paper then treats the result as applicable to non-binary treatments. A dose of 2 can have a nonlinear effect while still agreeing with linearity at doses 0 and 1, which breaks the stated decomposition. In the script's example the effect implied by doses 0 and 1 is 1, so the proposition predicts a coefficient of 1, but the actual coefficient is 1.956. The assumption should cover the dose values that actually occur.

**Evidence Anchors:**
- **Location:** Section 4.3, Proposition 3 (`text`, file `parsed/paper.md`)
> such that for all d ∈{0, 1}t, Yg,t(d) =
- **Location:** Section 4.3, interpretation of Proposition 3 (`text`, file `parsed/paper.md`)
> Corollary 1 in de Chaisemartin and D’Haultfœuille (2023a) was only proven for binary treatments, but extending it to non-binary treatments is straightforward.

**Math / Logic Trace:**

Take K=0 so Proposition 3's model is Y_{g,t}(d)=Y_{g,t}(0)+gamma_{g,t}d_t. In the script D_{g,1}=0 for all groups (so baseline-trend issues are absent), Y_{g,t}=alpha_g+period effect+phi(D_{g,t}) with phi(d)=d^2, and actual doses are 0, 1 and 2. For every binary dose vector, phi(0)=0 and phi(1)=1, hence phi(d)=d and the Proposition 3 assumption holds with gamma_{g,t}=1. The proposition predicts a weighted average of gamma, i.e. 1. But at dose 2, phi(2)=4 whereas the linear model predicts gamma*2=2. OLS gives beta_dl,0=1.9555555556, not 1. Therefore the binary-only linearity assumption is insufficient for the non-binary extension claimed in the text; linearity must be assumed at the realised dose support. Under that strengthened assumption the algebra is correct, so this is a minor statement gap rather than a failure of the underlying weight argument.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Proposition 3 assumes a linear dose response only when every dose is 0 or 1. The paper then treats the result as applicable to non-binary treatments. A dose of 2 can have a nonlinear effect while still agreeing with linearity at doses 0 and 1, which breaks the stated decomposition. In the script's example the effect implied by doses 0 and 1 is 1, so the proposition predicts a coefficient of 1, but the actual coefficient is 1.956. The assumption should cover the dose values that actually occur.
  - **Anchor (Section 4.3, Proposition 3, `text`, `parsed/paper.md`):**
    > such that for all d ∈{0, 1}t, Yg,t(d) =
  - **Anchor (Section 4.3, interpretation of Proposition 3, `text`, `parsed/paper.md`):**
    > Corollary 1 in de Chaisemartin and D’Haultfœuille (2023a) was only proven for binary treatments, but extending it to non-binary treatments is straightforward.

### [LOW] Proposition 1 interpretation gives the wrong index range for placebo coefficients (`tkt_66b417a6bd71`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** After Proposition 1, the text says the coefficients for l=1 to F-2 should have expectation zero. Those are post-treatment years, where a real effect should generally appear. The zero-expectation placebo coefficients are the pre-treatment ones, with negative l. In the script example, the first two post-treatment coefficients equal 1 while the pre-treatment coefficients equal 0. Proposition 1 itself states the correct negative range, so this affects only the interpretation sentence, not the proposition.

**Evidence Anchors:**
- **Location:** Section 4.1, interpretation of Proposition 1 (`text`, file `parsed/paper.md`)
> Point 2 of Proposition 1 shows that for l∈{1, ..., F −2},
- **Location:** Section 4.1, Regression 1 (`text`, file `parsed/paper.md`)
> For l∈{−F + 2, ..., −1}, researchers
- **Location:** Section 4.1, Proposition 1 point 2 (`text`, file `parsed/paper.md`)
> for all l∈{−F + 2, ..., −1}, E

**Math / Logic Trace:**

Regression 1 indexes coefficients by the regressor I_g*1{t=F-1+l} for l in {-F+2,...,T-F+1}, l!=0. The paper's own text identifies l in {-F+2,...,-1} as the placebo (pre-treatment) coefficients and Proposition 1 point 2 states E[beta_fe,l|D]=0 for exactly that negative range when F>2. The interpretation sentence instead claims zero for l in {1,...,F-2}, which are the first F-2 post-treatment periods. Counterexample: F=4, T=7, I=(0,1,3), delta_{g,l}=I_g for treated groups so delta_{g,l}/I_g=1. By Proposition 1 point 1 (weights sum to one) beta_fe,1=beta_fe,2=1, as the OLS script confirms, whereas beta_fe,-1=beta_fe,-2=0. The range in the interpretation sentence therefore has the wrong sign; it should be l in {-(F-2),...,-1}. The PDF page image was checked to confirm the positive range is printed in the paper and is not a text-extraction artefact.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** After Proposition 1, the text says the coefficients for l=1 to F-2 should have expectation zero. Those are post-treatment years, where a real effect should generally appear. The zero-expectation placebo coefficients are the pre-treatment ones, with negative l. In the script example, the first two post-treatment coefficients equal 1 while the pre-treatment coefficients equal 0. Proposition 1 itself states the correct negative range, so this affects only the interpretation sentence, not the proposition.
  - **Anchor (Section 4.1, interpretation of Proposition 1, `text`, `parsed/paper.md`):**
    > Point 2 of Proposition 1 shows that for l∈{1, ..., F −2},
  - **Anchor (Section 4.1, Regression 1, `text`, `parsed/paper.md`):**
    > For l∈{−F + 2, ..., −1}, researchers
  - **Anchor (Section 4.1, Proposition 1 point 2, `text`, `parsed/paper.md`):**
    > for all l∈{−F + 2, ..., −1}, E


## Withdrawn Appendix (`WITHDRAWN` — 1)

Preserved for precision auditing, false-positive analysis, and prompt tuning.

<details>
<summary>Expand 1 withdrawn ticket(s)</summary>

### [MEDIUM] Horizon profile compares different county sets (905 counties at year 1, 773 at year 8) (`tkt_499af7d8105a`)

- **Verdict:** `WITHDRAWN`
- **Violation Type:** `sample_size_drift`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Each point in the Figure 1 build-up profile is estimated on a shrinking set of counties: 905 counties contribute at one year of exposure but only 773 at eight years, a loss of 132 counties (14.6%). Counties drop out when they switch too late to be observed for that many post-deregulation years, so the later points systematically exclude late-switching states. The paper calls the sets 'similar' and restricts the separate normalized-effects panel to a fixed sample, but the headline non-normalized profile itself is not shown on a constant county set. Rising estimates across horizons therefore mix a genuine time build-up with a changing mix of counties.

**Evidence Anchors:**
- **Location:** Section 5, DIDl and DIDn estimators, Details on the design (`text`, file `parsed/paper.md`)
> parameters apply to similar sets of counties:
- **Location:** Section 5, DIDl and DIDn estimators, Details on the design (`text`, file `parsed/paper.md`)
> respectively apply to 905 and 773 counties.
- **Location:** Section 5, DIDl and DIDn estimators, Details on the design (`text`, file `parsed/paper.md`)
> to a smaller subsample of counties (357, 238, and 1 county, respectively). Hence, we do not

**Math / Logic Trace:**

Let S_l be the county set behind horizon l. The paper reports |S_1| = 905 and |S_8| = 773, so |S_1| - |S_8| = 132 and 132/905 = 0.146 of the year-1 counties are absent by year 8; only 773/905 = 0.854 are retained. The mechanism is visible just beyond the reported range: |S_9| = 357, a further drop of 416 counties (53.8% of S_8), proving S_l shrinks as l grows because late switchers cannot supply long post windows. Comparing DID1 (S_1) with DID5/DID8 (smaller nested sets) as a pure time profile therefore confounds horizon with composition: if late switchers have smaller effects, the profile rises mechanically even with no within-county build-up. Each individual DIDl can still be unbiased for its own subset, but the C4/C5 'builds up over time' reading needs the fixed-sample profile, which is shown only for the differently-defined normalized panel.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Each point in the Figure 1 build-up profile is estimated on a shrinking set of counties: 905 counties contribute at one year of exposure but only 773 at eight years, a loss of 132 counties (14.6%). Counties drop out when they switch too late to be observed for that many post-deregulation years, so the later points systematically exclude late-switching states. The paper calls the sets 'similar' and restricts the separate normalized-effects panel to a fixed sample, but the headline non-normalized profile itself is not shown on a constant county set. Rising estimates across horizons therefore mix a genuine time build-up with a changing mix of counties.
  - **Anchor (Section 5, DIDl and DIDn estimators, Details on the design, `text`, `parsed/paper.md`):**
    > parameters apply to similar sets of counties:
  - **Anchor (Section 5, DIDl and DIDn estimators, Details on the design, `text`, `parsed/paper.md`):**
    > respectively apply to 905 and 773 counties.
  - **Anchor (Section 5, DIDl and DIDn estimators, Details on the design, `text`, `parsed/paper.md`):**
    > to a smaller subsample of counties (357, 238, and 1 county, respectively). Hence, we do not
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** The counts are correct (905 at horizon 1, 773 at horizon 8; 357 at horizon 9), but framing this disclosed, definitional feature as a major sample-drift flaw is overstated. In Section 3 the target parameter at each horizon is explicitly defined as an average over the groups that can be estimated at that horizon, so the county set changing with horizon is part of the stated estimand, not hidden drift. In Section 5 the authors disclose the counts, describe the sets up to horizon 8 as similar, and deliberately stop at 8 before the collapse to 357 at horizon 9. They also present fixed-sample evidence: the normalized panel restricts switchers to counties with an eight-year estimate (and single-change states), the Web Appendix states the same-switchers option should be used to ensure effects apply to the same set of groups for the constancy test, and on that fixed sample the house-price normalized estimates increase with horizon while loan normalized estimates are stable. The ticket shows composition could in principle contribute to the profile, but it does not show that the disclosed 905-to-773 change explains the build-up, and the balanced normalized results corroborate persistence on a constant set. A balanced non-normalized profile would be a useful addition, but the major-flaw/sample-drift claim as stated is not sustained on full context.
  - **Anchor (Section 3, Definition of the non-normalized event-study effects, `text`, `parsed/paper.md`):**
    > be the number of groups for which δg,lcan be estimated.
  - **Anchor (Section 5, Details on the design, `text`, `parsed/paper.md`):**
    > parameters apply to similar sets of counties:
  - **Anchor (Section 5, Details on the design, `text`, `parsed/paper.md`):**
    > respectively apply to 905 and 773 counties.
  - **Anchor (Section 5, Details on the design, `text`, `parsed/paper.md`):**
    > to a smaller subsample of counties (357, 238, and 1 county, respectively). Hence, we do not
  - **Anchor (Section 5, normalized DID estimators for the loan-volume outcome, `text`, `parsed/paper.md`):**
    > we restrict the sample of switchers to the 773 counties for which DIDg,8 can be computed,
  - **Anchor (Web Appendix 1.9, Computation for Lemma 7 test, `appendix`, `parsed/paper.md`):**
    > should also be specified, to ensure event-study effects apply to the same set of groups,
  - **Anchor (Section 5, normalized DID estimators for the house-prices outcome, `text`, `parsed/paper.md`):**
    > Estimates increase with l: deregulations seem to also have
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `WITHDRAWN`
  - **Rationale:** WITHDRAWN as a major flaw. The Meta-Reviewer definitional evidence changes the assessment: each horizon target is defined for the groups estimable at that horizon, the authors disclose the fall from 905 to 773 counties and stop before the collapse at horizon 9, and the balanced normalized panel is estimated on the 773-county set. My new bound calculation also answers the quantitative question raised in Round 2: using the smallest possible retained set at year 5 (773, because horizon sets are nested), explaining the full DID1=0.043 to DID5=0.148 rise by changing counties alone would require the at most 132 dropped counties to have averaged -0.572 in year 1 if retained counties had no build-up, far outside the reported effect magnitudes, and any larger retained set would require an even more negative dropped mean. The footnote that the horizon 9 and 10 estimates are even larger than horizon 8 also runs against a rise manufactured by stopping at 8. A balanced non-normalized profile would still be a useful addition, but the disclosed, definitional change from 905 to 773 counties is not sustained as a major sample-drift flaw.
  - **Anchor (Section 3, Definition of the non-normalized event-study effects, `text`, `parsed/paper.md`):**
    > be the number of groups for which δg,lcan be estimated.
  - **Anchor (Section 5, normalized DID estimators for the loan-volume outcome, `text`, `parsed/paper.md`):**
    > we restrict the sample of switchers to the 773 counties for which DIDg,8 can be computed,
  - **Anchor (Section 5, Details on the design, `text`, `parsed/paper.md`):**
    > 38 do so for the first time in 1995, 1996, 1997, or 1998.
  - **Anchor (Section 5, DIDl estimators for the loan-volume outcome, footnote 22, `footnote`, `parsed/paper.md`):**
    > For the two outcomes we consider, the estimates of δ9 and δ10 are even larger than those of δ8.
  - **Verification Command (`analysis`):** `python3 -c "counties_did1=905; counties_did8=773; did1=0.043; did5=0.148; min_ret=counties_did8; dropped=counties_did1-min_ret; implied=(counties_did1*did1-min_ret*did5)/dropped; print('counties_did1=%d'%counties_did1); print('minimum_possible_counties_did5=%d'%min_ret); print('maximum_dropped_by_year5=%d'%dropped); print('share_dropped_by_year5_at_most=%.3f'%(dropped/counties_did1)); print('required_mean_effect_of_dropped_counties_in_year1_if_no_buildup_within_retained=%.3f'%implied); print('rise_did1_to_did5=%.3f'%(did5-did1))"` (exit `0` — counties_did1=905; minimum_possible_counties_did5=773; maximum_dropped_by_year5=132; share_dropped_by_year5_at_most=0.146; required_mean_effect_of_dropped_counties_in_year1_if_no_buildup_within_retained=-0.572; rise_did1_to_did5=0.105)

</details>
