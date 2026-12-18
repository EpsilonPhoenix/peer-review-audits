# Audit Report: European Union Regulations on Algorithmic Decision Making and a “Right to Explanation”

## Executive Summary

- **Paper ID:** `10_1609_aimag_v38i3_2741_2fba600328`
- **Status:** `completed`
- **Authors:** Bryce Goodman, Seth R Flaxman
- **Year:** 2017
- **Venue:** AI Magazine
- **Discipline:** Physical Sciences
- **DOI:** `10.1609/aimag.v38i3.2741`
- **arXiv ID:** `1606.08813`
- **Paper Type:** `review_survey`
- **Identification Strategy:** No causal identification strategy; narrative legal/policy review with one illustrative synthetic simulation (Figure 2)
- **Generated At:** 2026-12-18 00:11:05 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 3 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 3 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract]: The GDPR will restrict automated individual decision-making that significantly affects users and will effectively create a right to explanation, whereby a user can ask for an explanation of an algorithmic decision made about them.
  > it will restrict automated individual decision-making (that is, algorithms that make decisions based on userlevel predictors) which “significantly affect” users. The law will also effectively create a “right to explanation,”
whereby a user can ask for an explanation of an algorithmic decision that was made about them. We argue that
- **`C2`** [Introduction, Figure 1 (Article 22 excerpt), pp. 1-2; Background, p. 3]: GDPR Article 22 gives data subjects the right not to be subject to a decision based solely on automated processing, including profiling, that produces legal effects or similarly significantly affects them, subject to contract, legal-authorisation and explicit-consent exceptions with safeguards.
  > 1. The data subject shall have the right not to be subject to a decision based solely on automated processing, including profiling,
which produces legal effects concerning him or her or similarly significantly affects him or her.
- **`C3`** [Non-discrimination section, concluding paragraph, p. 5]: For non-discrimination, the GDPR presents a dilemma: under a minimal interpretation covering only explicitly sensitive variables the requirement is ineffective, and under a maximal interpretation covering any correlated variables it is infeasible.
  > GDPR thus presents us with a dilemma with two horns: under the minimal interpretation the non-discrimination
requirement is ineffective, under the maximal interpretation it is infeasible. However it would be premature to
- **`C4`** [Non-discrimination section, pp. 4-5, and Figure 2 caption]: In the illustrative loan simulation, a risk-averse algorithm that approves only when the lower end of the 95% confidence interval exceeds a 90% threshold denies credit to non-whites when they are less than 30% of the population, even though true repayment probability (95%) is equal for whites and non-whites; this is termed uncertainty bias.
  > Figure 2: An illustration of uncertainty bias: a hypothetical algorithm is used to predict the probability of loan
repayment in a setting in which the ground truth is that non-whites and whites are equally likely to repay. The
algorithm is risk averse, so it makes an offer when the lower end of the 95% confidence interval for its predictions
lie above a fixed approval threshold of 90% (dashed line). When non-whites are less than 30% of the population,
and assuming a simple random sample, the algorithm exhibits what we term “uncertainty bias”—the underrepresentation of non-whites means that predictions for non-whites have less certainty, so they are not offered loans. As
- **`C5`** [Conclusion, p. 7]: The authors conclude that, properly applied, algorithms can make more accurate predictions and offer increased transparency and fairness over human decision-makers.
  > We believe that, properly
applied, algorithms can not only make more accurate predictions, but offer increased transparency and fairness
over their human counterparts (cf. [23]).

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [HIGH] Figure 2 loan example: group approval is a matter of chance, not the guaranteed outcomes stated in the text (`tkt_dae8655e76f7`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper states that in all cases every white person will be offered credit, that non-white people will not be extended credit whenever they are under 30% of the population, and that everyone is offered a loan as the non-white share approaches 50%. Recomputing the stated rule (500 people, 95% true repayment chance for both groups, approve only when the lower end of the 95% range is above 90%) for repeated samples shows these outcomes are not guaranteed: a group at 30% passes in only about 52% of samples, each group in a 50/50 population passes in about 81% of samples, and whites pass in about 98% of samples when non-whites are 5%. The smaller group is still harder to approve on average, so the direction of the example stands, but the categorical guarantees do not.

**Evidence Anchors:**
- **Location:** Non-discrimination section, discussion of Figure 2, p. 5 (`text`)
> white individuals will be offered credit since the true probability is 95% and the sample size is large enough for
- **Location:** Non-discrimination section, discussion of Figure 2, p. 5 (`text`)
> total population, they will not be extended credit due to the uncertainty inherent in the small sample.
- **Location:** Figure 2 caption, p. 5 (`text`)
> the non-white percentage approaches 50% the uncertainty approaches that of whites and everyone is offered loans.

**Math / Logic Trace:**

Stated inputs (Figure 2 discussion and caption): total sample 500, true repayment probability 0.95 for both groups, approval iff the lower end of the 95% confidence interval exceeds 0.90. Approval in a group of size n with k repayments is monotone in k, so under the repeatedly generated samples described in the paper the approval probability is P(K >= k_min) for K ~ Binomial(n, 0.95), where k_min is the smallest k whose lower interval bound exceeds 0.90. Exact calculation (verification script, logit-transformed interval as produced by logistic regression and, identically here, the Wilson score interval): n=150 (30% non-white) needs k>=143 and passes with probability 0.5228, not 0; n=250 (50/50) needs k>=235 and passes with probability 0.8113, not 1; n=350 whites when non-whites are 30% passes with probability 0.9246; n=475 whites when non-whites are 5% passes with probability 0.9844, not 1 ('in all cases'). For fairness, evaluating the logit lower bound at the true 0.95 gives 0.9000 at n=145 and 0.9012 at n=150, so the expected-value crossing near 29-30% is confirmed; the flaw is the deterministic wording ('in all cases', 'will not be extended credit', 'everyone is offered loans'), which sampling variation in the paper's own repeatedly generated datasets contradicts.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper states that in all cases every white person will be offered credit, that non-white people will not be extended credit whenever they are under 30% of the population, and that everyone is offered a loan as the non-white share approaches 50%. Recomputing the stated rule (500 people, 95% true repayment chance for both groups, approve only when the lower end of the 95% range is above 90%) for repeated samples shows these outcomes are not guaranteed: a group at 30% passes in only about 52% of samples, each group in a 50/50 population passes in about 81% of samples, and whites pass in about 98% of samples when non-whites are 5%. The smaller group is still harder to approve on average, so the direction of the example stands, but the categorical guarantees do not.
  - **Anchor (Non-discrimination section, discussion of Figure 2, p. 5, `text`):**
    > white individuals will be offered credit since the true probability is 95% and the sample size is large enough for
  - **Anchor (Non-discrimination section, discussion of Figure 2, p. 5, `text`):**
    > total population, they will not be extended credit due to the uncertainty inherent in the small sample.
  - **Anchor (Figure 2 caption, p. 5, `text`):**
    > the non-white percentage approaches 50% the uncertainty approaches that of whites and everyone is offered loans.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed after checking the full text, Figure 2 caption, footnote 3 and the discussion after the figure: nothing qualifies the guarantees as applying only at the true value, in expectation, or in one plotted run. The caption itself says 'assuming a simple random sample'. Under the process as described (repeatedly generated datasets of 500, true repayment probability 0.95 for both groups, logistic-regression fit, approve only if the lower end of the 95% interval is above 0.90) approval is random. I reran the reviewer's standalone script (exit 0; logit and Wilson intervals give the same thresholds here): a group of 150 needs at least 143 repayments and passes with probability 0.5228, not 0; each group of 250 at 50/50 needs at least 235 and passes with probability 0.8113, not 1; whites (n=350) pass with probability 0.9246 and whites at a 5% non-white share (n=475) with probability 0.9844, not 1 as 'in all cases' requires. All probabilities are strictly between 0 and 1, contradicting the categorical wording. Fairness caveat already in the ticket: the lower bound evaluated at the true 0.95 crosses 0.90 near n=145-150, so the direction of uncertainty bias and the approximate 30% expected crossing stand; the flaw is the unqualified guarantee, not the mechanism.
  - **Anchor (Non-discrimination section, discussion of Figure 2, p. 5, `text`):**
    > white individuals will be offered credit since the true probability is 95% and the sample size is large enough for
  - **Anchor (Non-discrimination section, discussion of Figure 2, p. 5, `text`):**
    > total population, they will not be extended credit due to the uncertainty inherent in the small sample.
  - **Anchor (Figure 2 caption, p. 5, `text`):**
    > the non-white percentage approaches 50% the uncertainty approaches that of whites and everyone is offered loans.

### [MEDIUM] Figure 2 plotted curve does not match the curve implied by its stated settings and cannot be reproduced from the paper (`tkt_2fcec674b4ba`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper says it repeatedly generated datasets of 500 with a 95% repayment chance for everyone and used a logistic regression with a 95% range and a 90% approval line, but it gives no code, random seed, number of repetitions, or rule for turning repetitions into the plotted points, and the vertical axis is labelled only as the predicted probability even though approval depends on the lower end of the range. Digitising Figure 2 shows the white curve matches the expected lower-bound curve from the stated settings to within about 0.1 percentage points at every plotted share, while the black non-white curve is 52.8% at a 5% share instead of the expected 75.9% (logit) or 79.0% (Wilson), and 75.4% at 10% instead of 84.2% or 85.1%. The black curve also falls at seven steps as the share rises, which an expected curve cannot do. The plotted curve therefore appears to contain undisclosed single-draw noise, so its exact shape and crossing point cannot be checked or reproduced from the paper.

**Evidence Anchors:**
- **Location:** Non-discrimination section, Figure 2 simulation description, pp. 4-5 (`text`)
> repeatedly generated synthetic datasets of size 500, varying the true proportion of non-whites in the population. In
- **Location:** Non-discrimination section, Figure 2 simulation description, pp. 4-5 (`text`)
> 95% probability of repayment regardless of race. Using a logistic regression classifier, we consider a case in which
- **Location:** Figure 2 vertical axis label, p. 5 (`text`)
> Predicted probability of repayment
- **Location:** Figure 2 caption, p. 5 (`text`)
> lie above a fixed approval threshold of 90% (dashed line). When non-whites are less than 30% of the population,

**Math / Logic Trace:**

From the stated settings the expected lower bound at the true value 0.95 is a strictly increasing function of group size n: logit-transformed lower bound = inverse-logit(logit(0.95) - 1.959964/sqrt(n*0.95*0.05)), and similarly for the Wilson interval. Digitised Figure 2 heights (verification script embeds all 47 plotted heights, in percent): at a 5% share (n=25) the black curve is 52.803 against 75.875 (logit) and 79.047 (Wilson), gaps of 23.07 and 26.24 points; at 10% (n=50) it is 75.377 against 84.193 and 85.141; at 15% gaps are still 2.34/2.80 points, shrinking to 0.03/0.17 at 30%. The red white curve, by contrast, is within 0.100 points of the same logit calculation at all 47 plotted shares (group size 500 minus the non-white count), which validates the calculation and the digitisation. The black curve is non-monotonic (falls at 16%->17%, 22%->23%, 32%->33%, 36%->37%, 38%->39%, 45%->46%, 49%->50%) and has no plotted points at 2%, 3% or 4%, so it is not the expected curve, an average over a stated number of repetitions, or any curve a reader can regenerate: the paper discloses no seed, code, repetition count, model formula beyond 'logistic regression classifier', interval construction, or aggregation rule.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper says it repeatedly generated datasets of 500 with a 95% repayment chance for everyone and used a logistic regression with a 95% range and a 90% approval line, but it gives no code, random seed, number of repetitions, or rule for turning repetitions into the plotted points, and the vertical axis is labelled only as the predicted probability even though approval depends on the lower end of the range. Digitising Figure 2 shows the white curve matches the expected lower-bound curve from the stated settings to within about 0.1 percentage points at every plotted share, while the black non-white curve is 52.8% at a 5% share instead of the expected 75.9% (logit) or 79.0% (Wilson), and 75.4% at 10% instead of 84.2% or 85.1%. The black curve also falls at seven steps as the share rises, which an expected curve cannot do. The plotted curve therefore appears to contain undisclosed single-draw noise, so its exact shape and crossing point cannot be checked or reproduced from the paper.
  - **Anchor (Non-discrimination section, Figure 2 simulation description, pp. 4-5, `text`):**
    > repeatedly generated synthetic datasets of size 500, varying the true proportion of non-whites in the population. In
  - **Anchor (Non-discrimination section, Figure 2 simulation description, pp. 4-5, `text`):**
    > 95% probability of repayment regardless of race. Using a logistic regression classifier, we consider a case in which
  - **Anchor (Figure 2 vertical axis label, p. 5, `text`):**
    > Predicted probability of repayment
  - **Anchor (Figure 2 caption, p. 5, `text`):**
    > lie above a fixed approval threshold of 90% (dashed line). When non-whites are less than 30% of the population,
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed on the ticket's core claims. I independently extracted the Figure 2 vector paths from the PDF (page 5) rather than trusting the reviewer's digitisation and obtained the same 47 points per curve (shares 1% and 5%-50%; no points at 2%, 3% or 4%). The white curve is within 0.100 percentage points of the logit lower bound evaluated at the stated true value 0.95 at every plotted share. The non-white curve is 52.803% at a 5% share against 75.875% (logit) or 79.047% (Wilson), and 75.377% at 10% against 84.193% or 85.141%; it falls at seven steps as the share rises, which the expected lower-bound curve (strictly increasing in group size) cannot do. The paper states only the prose settings (size 500, 95% true repayment, logistic regression, 95% interval, 90% threshold) with no seed, code, repetition count, aggregation rule, interval construction or further model specification anywhere in the full text; there is no appendix and replication/ is empty. The vertical axis also labels the plotted lower-bound quantity only as 'Predicted probability of repayment' although the approval rule uses the lower end of the interval. Caveat: the ticket's 'appears to contain undisclosed single-draw noise' is hedged and the exact undisclosed mechanism is not proven (the black curve is systematically below the at-true curve at small shares, so another undisclosed fitting choice could produce it); that speculation is not needed for the verified core that the plotted curve does not match the curve implied by the stated settings and cannot be reproduced from the paper.
  - **Anchor (Non-discrimination section, Figure 2 simulation description, pp. 4-5, `text`):**
    > repeatedly generated synthetic datasets of size 500, varying the true proportion of non-whites in the population. In
  - **Anchor (Non-discrimination section, Figure 2 simulation description, pp. 4-5, `text`):**
    > 95% probability of repayment regardless of race. Using a logistic regression classifier, we consider a case in which
  - **Anchor (Figure 2 vertical axis label, p. 5, `text`):**
    > Predicted probability of repayment
  - **Anchor (Figure 2 caption, p. 5, `text`):**
    > lie above a fixed approval threshold of 90% (dashed line). When non-whites are less than 30% of the population,

### [LOW] Financial data is presented as an Article 9 sensitive category, but the Article 9 list reproduced in the paper does not include finances (`tkt_b203a7e219e4`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the example of the minimal interpretation of the non-discrimination duty, the paper says a system would avoid variables coding for race, finances, or any of the other sensitive categories referred to in Article 9. Financial or economic data is not in the Article 9 special-category list that the paper itself reproduces (racial or ethnic origin, political opinions, religious or philosophical beliefs, trade-union membership, genetic data, biometric data, health data, and data about sex life or sexual orientation). Treating finances as an Article 9 category widens that example beyond the cited legal text. The race-based example that carries the argument is unaffected, so the error is local rather than undermining the paper's main dilemma.

**Evidence Anchors:**
- **Location:** Non-discrimination section, minimal interpretation discussion, p. 4 (`text`)
> race, finances, or any of the other categories of sensitive information referred to in Article 9. However, it is widely
- **Location:** Non-discrimination section, Article 9 list, p. 4 (`text`)
> personal data revealing racial or ethnic origin, political opinions, religious or philosophical beliefs,

**Math / Logic Trace:**

Set comparison: the sentence places 'race' and 'finances' together with 'any of the other categories ... referred to in Article 9', i.e. it presents finances as a member of the Article 9 sensitive-category set. The Article 9(1) list reproduced in the paper (racial or ethnic origin; political opinions; religious or philosophical beliefs; trade-union membership; genetic data; biometric data for unique identification; health data; sex life or sexual orientation) does not contain financial or economic data, which the GDPR treats as ordinary personal data (economic situation appears elsewhere in the GDPR, in the profiling definition, but not as an Article 9 special category). Hence finances is not a member of the cited set and the example overstates the minimal interpretation's scope.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the example of the minimal interpretation of the non-discrimination duty, the paper says a system would avoid variables coding for race, finances, or any of the other sensitive categories referred to in Article 9. Financial or economic data is not in the Article 9 special-category list that the paper itself reproduces (racial or ethnic origin, political opinions, religious or philosophical beliefs, trade-union membership, genetic data, biometric data, health data, and data about sex life or sexual orientation). Treating finances as an Article 9 category widens that example beyond the cited legal text. The race-based example that carries the argument is unaffected, so the error is local rather than undermining the paper's main dilemma.
  - **Anchor (Non-discrimination section, minimal interpretation discussion, p. 4, `text`):**
    > race, finances, or any of the other categories of sensitive information referred to in Article 9. However, it is widely
  - **Anchor (Non-discrimination section, Article 9 list, p. 4, `text`):**
    > personal data revealing racial or ethnic origin, political opinions, religious or philosophical beliefs,
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed as a minor, local error. The minimal-interpretation paragraph defines its scope as direct use of explicitly sensitive data and then says this includes variables coding for 'race, finances, or any of the other categories of sensitive information referred to in Article 9'; the word 'other' places finances in the Article 9 set. The Article 9 list the paper itself reproduces on p. 4 (racial or ethnic origin, political opinions, religious or philosophical beliefs, trade-union membership, genetic data, biometric data, health data, sex life or sexual orientation) contains no financial or economic category; economic situation appears elsewhere in the GDPR profiling definition discussed on p. 3, not as an Article 9 special category. No footnote or later passage corrects this. The race-based example carrying the argument and the minimal/maximal dilemma are unaffected, so the ticket's minor tier is appropriate.
  - **Anchor (Non-discrimination section, minimal interpretation discussion, p. 4, `text`):**
    > race, finances, or any of the other categories of sensitive information referred to in Article 9. However, it is widely
  - **Anchor (Non-discrimination section, Article 9 list, p. 4, `text`):**
    > personal data revealing racial or ethnic origin, political opinions, religious or philosophical beliefs,


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
