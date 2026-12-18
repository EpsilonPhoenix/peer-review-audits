# Audit Report: Towards an understanding of teacher attrition: A meta-analysis of burnout, job satisfaction, and teachers’ intentions to quit

## Executive Summary

- **Paper ID:** `10_1016_j_tate_2021_103425_a793421cdf`
- **Status:** `in_review`
- **Authors:** Daniel J. Madigan, Lisa E. Kim
- **Year:** 2021
- **Venue:** Teaching and Teacher Education
- **Discipline:** Social Sciences
- **DOI:** `10.1016/j.tate.2021.103425`
- **Paper Type:** `meta_analysis`
- **Identification Strategy:** Random-effects meta-analysis of bivariate correlations (Fisher's Z back-transformed to r+, using Meta-Essentials); meta-regression and subgroup analyses for moderators; meta-analytic correlation-matrix multiple regression and relative-weights analysis for comparative importance. Primary studies are mostly cross-sectional, so there is no causal identification strategy.
- **Generated At:** 2026-12-18 03:11:08 UTC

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

- **`C1`** [Abstract; Results, Overall Meta-Analytic Effect Sizes (Burnout); Table 3] (Tables: Table 1, Table 3): All three burnout dimensions are positively related to teachers' intentions to quit: exhaustion r+ = .41 (95% CI .32, .50; k = 11; N = 3,842), depersonalization r+ = .32 (95% CI .13, .49; k = 7; N = 2,261), and reduced accomplishment r+ = .21 (95% CI .04, .36; k = 6; N = 2,136).
  > relationship with intentions to quit (r+ = .41; 95% CI = .32, .50; N = 3,842).
- **`C2`** [Abstract; Results, Overall Meta-Analytic Effect Sizes (Job Satisfaction); Table 3] (Tables: Table 2, Table 3): Job satisfaction is negatively related to teachers' intentions to quit: r+ = -.40 (95% CI -.47, -.32; k = 14; N = 6,678).
  > negative relationship with intentions to quit (r+ = –.40; 95% CI = –.47, –.32; N = 6,678).
- **`C3`** [Abstract; Results, Comparison (first paragraph); supplementary material] (Tables: Table 5): Burnout dimensions are negatively related to job satisfaction (Results section): exhaustion r+ = -.42 (95% CI -.48, -.36; N = 14,217), depersonalization r+ = -.33 (95% CI -.38, -.28; N = 6,340), and reduced accomplishment r+ = -.30 (95% CI -.38, -.22; N = 7,831). Note the Abstract reports depersonalization as r+ = -.38, inconsistent with -.33 in Results.
  > N = 14,217). Depersonalization showed a medium negative relationship with job satisfaction
- **`C4`** [Abstract; Results, Moderator Analysis; Figures 2-4; Table 4] (Tables: Table 4): Publication year significantly moderates each burnout-intentions relationship, with effects strengthening over time (exhaustion beta = .78, p < .001; depersonalization beta = .69, p = .029; reduced accomplishment beta = .88, p < .001), while age, percentage female, and teaching experience do not significantly moderate the burnout relationships and no tested moderator significantly moderates the job satisfaction-intentions relationship.
  > relationship seems to have increased over time. We have plotted these relationships in
- **`C5`** [Abstract; Results, Comparison; Discussion, Burnout or Job Satisfaction?; Table 5] (Tables: Table 5): Together, exhaustion, depersonalization, reduced accomplishment, and job satisfaction explain 27% of the variance in teachers' intentions to quit in a meta-analytic multiple regression; combined burnout accounts for 63% of the explained variance (exhaustion 36.46%, depersonalization 16.60%, reduced accomplishment 9.80%) versus 37.14% for job satisfaction, so the authors conclude burnout overall is the more important predictor, although exhaustion and job satisfaction are each about 37% individually.
  > Table 5. Overall, the model explained 27% of the variance in intentions to quit. Exhaustion

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 5)

### [HIGH] Reported 27% variance explained is incompatible with Table 5 coefficients (`tkt_e70651f3f785`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The model in Table 5 has coefficients of .24 for exhaustion, .10 for depersonalization, .04 for reduced accomplishment and -.25 for job satisfaction, while the four predictors correlate .41, .32, .21 and -.40 with intentions to quit. For a regression like this, the share of variance explained must equal the sum of each coefficient multiplied by its predictor's correlation, which comes to 23.9% from the printed numbers. Even allowing every printed number to be rounded to two decimal places, the value cannot exceed 24.9%, so the reported 27% is unreachable. The Discussion also describes the model as explaining 'over a quarter' of the variance, but the paper's own numbers imply just under a quarter. The relative ordering of predictors is unaffected, but the amount of variance supposedly explained is overstated by about 3 percentage points.

**Evidence Anchors:**
- **Location:** Results: Comparison (`text`)
> Overall, the model explained 27% of the variance in intentions to quit.
- **Location:** Table 5 (`table`)
> | Exhaustion | .24 | 36.46 |
- **Location:** Table 5 (`table`)
> | Job satisfaction | –.25 | 37.14 |
- **Location:** Results: Overall Meta-Analytic Effect Sizes (Burnout) (`text`)
> (r+ = .41; 95% CI = .32, .50; N = 3,842).
- **Location:** Discussion: Burnout or Job Satisfaction? (`text`)
> they explain over a quarter of the variance in intentions to quit

**Math / Logic Trace:**

For standardized coefficients beta = Rxx^-1 r_xy from a correlation-matrix regression (the Method states all four predictors were entered simultaneously on a matrix of meta-analytic correlations), R^2 = r_xy^T Rxx^-1 r_xy = sum_i beta_i * r_i exactly. Printed products: .24*.41=.0984, .10*.32=.0320, .04*.21=.0084, (-.25)(-.40)=.1000; sum=.2388 (23.9%). Rounding bounds: all values printed to 2dp, so each true beta and r lies within +/-.005; all four products are positive, giving min sum (|beta|-.005)(|r|-.005)=.2291 and max sum (|beta|+.005)(|r|+.005)=.2488. Reporting 27% would require R^2>=.265, outside the reachable range. Hence the printed betas, printed correlations and printed 27% cannot all come from the same regression.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The model in Table 5 has coefficients of .24 for exhaustion, .10 for depersonalization, .04 for reduced accomplishment and -.25 for job satisfaction, while the four predictors correlate .41, .32, .21 and -.40 with intentions to quit. For a regression like this, the share of variance explained must equal the sum of each coefficient multiplied by its predictor's correlation, which comes to 23.9% from the printed numbers. Even allowing every printed number to be rounded to two decimal places, the value cannot exceed 24.9%, so the reported 27% is unreachable. The Discussion also describes the model as explaining 'over a quarter' of the variance, but the paper's own numbers imply just under a quarter. The relative ordering of predictors is unaffected, but the amount of variance supposedly explained is overstated by about 3 percentage points.
  - **Anchor (Results: Comparison, `text`):**
    > Overall, the model explained 27% of the variance in intentions to quit.
  - **Anchor (Table 5, `table`):**
    > | Exhaustion | .24 | 36.46 |
  - **Anchor (Table 5, `table`):**
    > | Job satisfaction | –.25 | 37.14 |
  - **Anchor (Results: Overall Meta-Analytic Effect Sizes (Burnout), `text`):**
    > (r+ = .41; 95% CI = .32, .50; N = 3,842).
  - **Anchor (Discussion: Burnout or Job Satisfaction?, `text`):**
    > they explain over a quarter of the variance in intentions to quit
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed. I checked Method, Results: Comparison, Discussion: Burnout or Job Satisfaction?, Limitations, footnotes and Table 5; no passage defines an alternative model or explains 27%. The Method says all four predictors were entered simultaneously on a meta-analytic correlation matrix, so for standardized coefficients R-squared equals sum(beta_i * r_i). Printed Table 5 betas .24, .10, .04, -.25 with predictor-intentions correlations .41, .32, .21, -.40 give .0984 + .0320 + .0084 + .1000 = .2388 (23.9%). Allowing +/-.005 rounding on every printed beta and correlation gives a maximum of .2487, still below the .265 needed to round to 27%. The Discussion claim of 'over a quarter' is likewise unsupported by the paper's own printed numbers. The predictor ordering is unaffected, but the reported amount of variance explained is genuinely inconsistent.
  - **Anchor (Results: Comparison, `text`):**
    > Overall, the model explained 27% of the variance in intentions to quit.
  - **Anchor (Table 5, `table`):**
    > | Exhaustion | .24 | 36.46 |
  - **Anchor (Table 5, `table`):**
    > | Job satisfaction | –.25 | 37.14 |
  - **Anchor (Results: Overall Meta-Analytic Effect Sizes (Burnout), `text`):**
    > (r+ = .41; 95% CI = .32, .50; N = 3,842).
  - **Anchor (Discussion: Burnout or Job Satisfaction?, `text`):**
    > they explain over a quarter of the variance in intentions to quit
  - **Anchor (Method: Meta-Analytic Procedure, `text`):**
    > used this matrix to run a multiple regression analysis where all burnout dimensions and job

### [HIGH] Table 5 relative weights cannot be reproduced from the reported correlation matrix (`tkt_c57f43444c91`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `code_table_mismatch`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 5 gives relative weights of 36.46% (exhaustion), 16.60% (depersonalization), 9.80% (reduced accomplishment) and 37.14% (job satisfaction). These were computed with Tonidandel and LeBreton relative-weights code from a correlation matrix combining this meta-analysis with Lee and Ashforth (1996) burnout intercorrelations, which are never printed in the paper. Recovering the intercorrelations implied by Table 5's own coefficients (about .53, .29 and .24) and re-running the standard Johnson/Tonidandel calculation gives about 36.4%, 17.9%, 6.6% and 39.1% instead: reduced accomplishment is overstated by over 3 percentage points and job satisfaction understated by about 2. Searching every intercorrelation combination that reproduces the printed coefficients still cannot match all four printed weights within 2.1 percentage points. The predictor ordering survives, but the published weights behind the '63% versus 37%' headline split are not the weights implied by the paper's own numbers.

**Evidence Anchors:**
- **Location:** Method: Meta-Analytic Procedure (`text`)
> conducted relative weights analyses using the R code provided by Tonidandel and LeBreton
- **Location:** Table 5 (`table`)
> | Depersonalization | .10 | 16.60 |
- **Location:** Table 5 (`table`)
> | Reduced accomplishment | .04 | 9.80 |
- **Location:** Table 5 (`table`)
> | Job satisfaction | –.25 | 37.14 |
- **Location:** Results: Comparison (`text`)
> burnout explained 63% of the explained variance

**Math / Logic Trace:**

Matrix order: exhaustion, depersonalization, reduced accomplishment, job satisfaction; r_xy=(.41,.32,.21,-.40); burnout-job-satisfaction entries (-.42,-.33,-.30) per Results. Unknown Lee-and-Ashforth entries a=r(exh,dep), b=r(exh,red), c=r(dep,red) are recovered from Rxx*beta=r_xy using printed betas (.24,.10,.04,-.25): solving rows 1-3 gives a=.532, b=.294, c=.244, which reproduces betas (.238,.099,.039,-.255) and R^2=.240. Johnson/Tonidandel weights via symmetric square root Lambda=V D^1/2 V^T, gamma=Lambda^-1 r_xy, raw_j=sum_k Lambda_jk^2 gamma_k^2, rescaled by R^2: 36.44/17.91/6.56/39.08% vs printed 36.46/16.60/9.80/37.14% (largest gap: reduced accomplishment, -3.24 points recomputed-minus-printed). Exhaustive 0.01-step grid a in [.30,.75], b,c in [0,.60], for dep-JS=-.33 and -.38, keeping only matrices whose betas round to Table 5 values: closest achievable weight vector still differs by 2.16 points on some predictor (at dep-JS=-.38, a=.53,b=.36,c=.05: 35.55/18.74/7.64/38.07). So no single correlation matrix consistent with the printed coefficients generates the printed weights under this algorithm.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 5 gives relative weights of 36.46% (exhaustion), 16.60% (depersonalization), 9.80% (reduced accomplishment) and 37.14% (job satisfaction). These were computed with Tonidandel and LeBreton relative-weights code from a correlation matrix combining this meta-analysis with Lee and Ashforth (1996) burnout intercorrelations, which are never printed in the paper. Recovering the intercorrelations implied by Table 5's own coefficients (about .53, .29 and .24) and re-running the standard Johnson/Tonidandel calculation gives about 36.4%, 17.9%, 6.6% and 39.1% instead: reduced accomplishment is overstated by over 3 percentage points and job satisfaction understated by about 2. Searching every intercorrelation combination that reproduces the printed coefficients still cannot match all four printed weights within 2.1 percentage points. The predictor ordering survives, but the published weights behind the '63% versus 37%' headline split are not the weights implied by the paper's own numbers.
  - **Anchor (Method: Meta-Analytic Procedure, `text`):**
    > conducted relative weights analyses using the R code provided by Tonidandel and LeBreton
  - **Anchor (Table 5, `table`):**
    > | Depersonalization | .10 | 16.60 |
  - **Anchor (Table 5, `table`):**
    > | Reduced accomplishment | .04 | 9.80 |
  - **Anchor (Table 5, `table`):**
    > | Job satisfaction | –.25 | 37.14 |
  - **Anchor (Results: Comparison, `text`):**
    > burnout explained 63% of the explained variance
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed. I checked the Method relative-importance paragraphs, Results: Comparison, Discussion, Table 5 footnotes and Limitations; the paper never prints the Lee and Ashforth intercorrelations and gives no bootstrap or alternative-weighting explanation that would reconcile Table 5. Recovering the three burnout intercorrelations from Rxx*beta = r_xy using the printed values (depersonalization-job satisfaction -.33) gives .532, .294, .244, reproducing betas .238, .099, .039, -.255 and R-squared .240. The stated Johnson/Tonidandel symmetric-square-root calculation then gives 36.44 / 17.91 / 6.56 / 39.08 percent versus printed 36.46 / 16.60 / 9.80 / 37.14, with reduced accomplishment off by 3.24 points. Using the Abstract depersonalization value -.38 also fails (36.13 / 18.69 / 7.28 / 37.90). The reviewer's grid requiring betas to round to Table 5 has a closest maximum error of 2.16 points; my expanded search allowing every printed correlation to move +/-.005 and wider intercorrelations still left at least 1.52 points maximum error, far above two-decimal rounding. Dominance/LMG weights for the implied matrix also miss (37.11 / 17.83 / 6.42 / 38.64). Combined burnout still exceeds job satisfaction on recomputation (about 61 vs 39 percent), so the exact published weights and 63/37 split, not the qualitative ordering, are the flaw.
  - **Anchor (Method: Meta-Analytic Procedure, `text`):**
    > conducted relative weights analyses using the R code provided by Tonidandel and LeBreton
  - **Anchor (Table 5, `table`):**
    > | Depersonalization | .10 | 16.60 |
  - **Anchor (Table 5, `table`):**
    > | Reduced accomplishment | .04 | 9.80 |
  - **Anchor (Table 5, `table`):**
    > | Job satisfaction | –.25 | 37.14 |
  - **Anchor (Results: Comparison, `text`):**
    > burnout explained 63% of the explained variance
  - **Anchor (Method: Meta-Analytic Procedure, `text`):**
    > Following MacCann et al. (2020), the correlations were drawn
  - **Anchor (Method: Meta-Analytic Procedure, `text`):**
    > (1996) for intercorrelations between burnout dimensions (which are based on 47 studies).

### [LOW] Abstract and Results report different depersonalization-job satisfaction correlations (`tkt_a4755d206eae`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Abstract reports depersonalization's relationship with job satisfaction as r+ = -.38, but the Results comparison reports the same relationship as r+ = -.33 with a 95% confidence interval from -.38 to -.28. The abstract value is exactly the lower confidence limit from Results, suggesting the confidence bound was copied in place of the estimate. Only the Results value (-.33) is consistent with Table 5: using -.33 in the correlation matrix reproduces Table 5's depersonalization coefficient of .10, whereas using -.38 gives .08. Readers therefore encounter two different headline values for one effect, although the sign and conclusion (a medium negative relationship) are unchanged either way.

**Evidence Anchors:**
- **Location:** Abstract (`text`)
> depersonalization [r+ = −.38]
- **Location:** Results: Comparison (`text`)
> (r+ = −.33; 95% Confidence Interval = −.38, −.28; N = 6,340)
- **Location:** Table 5 (`table`)
> | Depersonalization | .10 | 16.60 |

**Math / Logic Trace:**

Abstract depersonalization-job-satisfaction r+=-.38 vs Results r+=-.33 (95% CI -.38,-.28; N=6,340): discrepancy of .05, and -.38 equals the CI lower bound exactly. Sensitivity: with the remaining matrix entries at the values implied by Table 5 betas (a=.532,b=.294,c=.244, exhaustion-JS=-.42, reduced-JS=-.30, r_xy as printed), dep-JS=-.33 yields depersonalization beta=.099 (rounds to printed .10) while dep-JS=-.38 yields beta=.082 (rounds to .08, contradicting Table 5). The Results value, not the Abstract value, is the one consistent with the published regression.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Abstract reports depersonalization's relationship with job satisfaction as r+ = -.38, but the Results comparison reports the same relationship as r+ = -.33 with a 95% confidence interval from -.38 to -.28. The abstract value is exactly the lower confidence limit from Results, suggesting the confidence bound was copied in place of the estimate. Only the Results value (-.33) is consistent with Table 5: using -.33 in the correlation matrix reproduces Table 5's depersonalization coefficient of .10, whereas using -.38 gives .08. Readers therefore encounter two different headline values for one effect, although the sign and conclusion (a medium negative relationship) are unchanged either way.
  - **Anchor (Abstract, `text`):**
    > depersonalization [r+ = −.38]
  - **Anchor (Results: Comparison, `text`):**
    > (r+ = −.33; 95% Confidence Interval = −.38, −.28; N = 6,340)
  - **Anchor (Table 5, `table`):**
    > | Depersonalization | .10 | 16.60 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed on the core discrepancy. The Abstract reports the depersonalization-job satisfaction correlation as r+ = -.38, while Results: Comparison reports the same relationship as r+ = -.33 (95% CI -.38, -.28; N = 6,340). No footnote or text defines a different estimand or sample that would explain the .05 difference, and the Abstract value equals the Results confidence-interval lower bound exactly. I treat the reviewer's Table 5 sensitivity check as secondary (holding intercorrelations implied under -.33 fixed, -.38 moves the depersonalization beta to .082 versus the printed .10, while -.33 gives .099); the consensus does not depend on that conditional check because the two headline values conflict directly. Sign and medium-effect interpretation are unchanged, consistent with the minor tier.
  - **Anchor (Abstract, `text`):**
    > depersonalization [r+ = −.38]
  - **Anchor (Results: Comparison, `text`):**
    > (r+ = −.33; 95% Confidence Interval = −.38, −.28; N = 6,340)
  - **Anchor (Table 5, `table`):**
    > | Depersonalization | .10 | 16.60 |

### [LOW] Subgroup 'no differences' claim rests on overlapping confidence intervals, with no between-group test reported (`tkt_c2b41814d8c0`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper states that subgroup differences were examined by whether the 95% confidence intervals overlapped, and then reports that effects showed no differences across countries and school levels for job satisfaction. Overlap is not a test of whether two subgroup effects differ, and it cannot prove they are the same: the tertiary interval (-.65 to .05) and the mixed-level interval (-.87 to .21, based on only 2 studies in Table 4) both include zero and are very wide, so they overlap with almost everything. A direct interval for the tertiary-versus-mixed difference is wide enough to include large differences. At most, the paper could say no difference was detected; it reported no between-group test for country or school level.

**Evidence Anchors:**
- **Location:** Method: Meta-Analytic Procedure (`text`)
> categories can be examined by comparing the overlap between 95% confidence intervals for
- **Location:** Results: Moderator Analysis (Job Satisfaction) (`text`)
> based on the overlap of 95% confidence intervals, subgroup analyses suggested that
- **Location:** Results: Moderator Analysis (Job Satisfaction) (`text`)
> Countries = -.41 [-.55, -.26]) or domains (Tertiary= -.35[-.65, .05]; Secondary= -.38 [-.50, -
- **Location:** Results: Moderator Analysis (Job Satisfaction) (`text`)
> .25]; Mixed = -.51 [-.87, .21]). See Table 4 for an overview of the number of effects.

**Math / Logic Trace:**

The script hardcodes the Results subgroup values and the Table 4 subgroup sizes (country k=6 and 7; tertiary k=3, secondary k=5, mixed k=2). Tertiary width is 0.70 and includes zero; Mixed width is 1.08 and includes zero; the two intervals overlap over [-0.65, 0.05]. Recovering standard errors from the interval widths in Fisher's Z units (using the t critical values for df=k-1 that reproduce the printed intervals) gives SE=0.096 for tertiary and 0.061 for mixed, so the tertiary-minus-mixed difference (0.197 in Z units) has an approximate 95% interval of [-0.03, 0.42], compatible with no difference and with large differences. Overlap of two 95% intervals is neither a 5%-level test of the difference nor evidence of equality, and no between-group test is reported for country or domain. The script does not claim a significant difference exists; it shows sameness was not established.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper states that subgroup differences were examined by whether the 95% confidence intervals overlapped, and then reports that effects showed no differences across countries and school levels for job satisfaction. Overlap is not a test of whether two subgroup effects differ, and it cannot prove they are the same: the tertiary interval (-.65 to .05) and the mixed-level interval (-.87 to .21, based on only 2 studies in Table 4) both include zero and are very wide, so they overlap with almost everything. A direct interval for the tertiary-versus-mixed difference is wide enough to include large differences. At most, the paper could say no difference was detected; it reported no between-group test for country or school level.
  - **Anchor (Method: Meta-Analytic Procedure, `text`):**
    > categories can be examined by comparing the overlap between 95% confidence intervals for
  - **Anchor (Results: Moderator Analysis (Job Satisfaction), `text`):**
    > based on the overlap of 95% confidence intervals, subgroup analyses suggested that
  - **Anchor (Results: Moderator Analysis (Job Satisfaction), `text`):**
    > Countries = -.41 [-.55, -.26]) or domains (Tertiary= -.35[-.65, .05]; Secondary= -.38 [-.50, -
  - **Anchor (Results: Moderator Analysis (Job Satisfaction), `text`):**
    > .25]; Mixed = -.51 [-.87, .21]). See Table 4 for an overview of the number of effects.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified independently: the Method says subgroup differences were judged by overlap of 95% intervals, the Results applies that rule and reports no differences for job satisfaction by country or school level, and no direct between-group test is reported anywhere in the target sections or Discussion. The quoted tertiary interval [-.65, .05] and mixed interval [-.87, .21] (mixed based on only 2 studies in Table 4) both include zero and are very wide (widths .70 and 1.08); converting to Fisher's Z and forming the tertiary-minus-mixed difference gives an approximate 95% interval of [-0.03, 0.42], compatible with both no difference and large differences. Overlapping intervals therefore cannot establish that subgroup effects are equal. The Discussion caution about unexplained heterogeneity does not supply the missing test. Consensus flaw, minor as the ticket states.
  - **Anchor (Method: Meta-Analytic Procedure, `text`):**
    > categories can be examined by comparing the overlap between 95% confidence intervals for
  - **Anchor (Results: Moderator Analysis (Job Satisfaction), `text`):**
    > based on the overlap of 95% confidence intervals, subgroup analyses suggested that
  - **Anchor (Results: Moderator Analysis (Job Satisfaction), `text`):**
    > Countries = -.41 [-.55, -.26]) or domains (Tertiary= -.35[-.65, .05]; Secondary= -.38 [-.50, -
  - **Anchor (Results: Moderator Analysis (Job Satisfaction), `text`):**
    > .25]; Mixed = -.51 [-.87, .21]). See Table 4 for an overview of the number of effects.

### [LOW] Sample averages in the text are unweighted study means, not averages over the 6,678 teachers (`tkt_8e032ed08dd9`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Immediately after giving the total of 6,678 teachers, the paper says they were on average 37.8 years old, 68.9% female and had 12.1 years of experience. Those three numbers are the simple averages of the study-level means in Table 2, giving each study equal weight regardless of its size, and each uses only the studies that reported that characteristic (age 8 of 14 studies, experience 9 of 14, percentage female 11 of 14). Weighting by the number of teachers in those same reported studies gives 38.4 years, 12.9 years of experience and 73.0% female instead. So the sentences describe an average of studies, not the average teacher in the pooled sample, and they hide how much of the sample is missing from each average.

**Evidence Anchors:**
- **Location:** Results: Sample Characteristics (Job Satisfaction) (`text`)
> total of 6,678 teachers were recruited. They were on average 37.8 years old, 68.9% female,
- **Location:** Results: Sample Characteristics (Job Satisfaction) (`text`)
> and had 12.1 years of experience.
- **Location:** Table 2 (`table`)
> | Ladebo (2005) | P | Nigeria | 165 | 36.40 | 10.00 | 74.54 | -.44 |

**Math / Logic Trace:**

From the Table 2 values hardcoded in the script: age, simple mean of the 8 available study means = 37.82 (paper 37.8) versus teacher-weighted mean over the same 2,981 teachers = 38.39; experience, simple mean of 9 study means = 12.15 (paper 12.1) versus weighted = 12.92; percentage female, simple mean of 11 study means = 68.91 (paper 68.9) versus weighted = 72.95 (73.0). The paper's numbers therefore match study-level unweighted means on partial subsets, while the sentence attaches them to the pooled total of 6,678 teachers ('They were on average ...'), i.e. a teacher-level claim.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Immediately after giving the total of 6,678 teachers, the paper says they were on average 37.8 years old, 68.9% female and had 12.1 years of experience. Those three numbers are the simple averages of the study-level means in Table 2, giving each study equal weight regardless of its size, and each uses only the studies that reported that characteristic (age 8 of 14 studies, experience 9 of 14, percentage female 11 of 14). Weighting by the number of teachers in those same reported studies gives 38.4 years, 12.9 years of experience and 73.0% female instead. So the sentences describe an average of studies, not the average teacher in the pooled sample, and they hide how much of the sample is missing from each average.
  - **Anchor (Results: Sample Characteristics (Job Satisfaction), `text`):**
    > total of 6,678 teachers were recruited. They were on average 37.8 years old, 68.9% female,
  - **Anchor (Results: Sample Characteristics (Job Satisfaction), `text`):**
    > and had 12.1 years of experience.
  - **Anchor (Table 2, `table`):**
    > | Ladebo (2005) | P | Nigeria | 165 | 36.40 | 10.00 | 74.54 | -.44 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified from Table 2: simple averages of the available study means are age 37.82 (8 studies), experience 12.15 (9 studies) and percentage female 68.91 (11 studies), matching the reported 37.8, 12.1 and 68.9, whereas weighting the same reported studies by their teacher counts gives 38.39 years, 12.92 years and 72.95% female. The sentences immediately follow the pooled total ('total of 6,678 teachers were recruited. They were on average ...') and no note in Results, Discussion or footnotes says these are unweighted study averages over partial subsets. They therefore misdescribe the pooled teacher sample. This is a minor descriptive flaw; it does not change the job-satisfaction effect r+ = -.40.
  - **Anchor (Results: Sample Characteristics (Job Satisfaction), `text`):**
    > total of 6,678 teachers were recruited. They were on average 37.8 years old, 68.9% female,
  - **Anchor (Results: Sample Characteristics (Job Satisfaction), `text`):**
    > and had 12.1 years of experience. Out of the 14 samples, five samples recruited teachers
  - **Anchor (Table 2, `table`):**
    > | Ladebo (2005) | P | Nigeria | 165 | 36.40 | 10.00 | 74.54 | -.44 |


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (2)

### [MEDIUM] Job-satisfaction moderator tests silently drop studies with missing moderator values (age: 8 of 14 studies) (`tkt_ad301b5a8510`)

- **Verdict:** `DEFENDED`
- **Violation Type:** `undisclosed_exclusion`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** For job satisfaction, the paper reports that age, percentage female, experience and publication year did not moderate the link with intentions to quit, without giving a sample size for any of these tests. Table 2 shows age was reported in only 8 of the 14 studies (2,981 of 6,678 teachers), experience in 9 studies (5,056 teachers) and percentage female in 11 studies (6,032 teachers); only publication year was available for all 14. Re-running those tests on the reported subsets reproduces the paper's betas and non-significant p-values, so the subset results themselves are correct, but they are small tests using only the studies that happened to report each characteristic, and the paper never tells the reader that. Presenting them simply as tests that did not moderate overstates how much evidence there was against moderation, especially as the overall spread of effects remained large (I2 = 86.42 in Table 3).

**Evidence Anchors:**
- **Location:** Results: Moderator Analysis (Job Satisfaction) (`text`)
> Meta regression suggested that age (β = -.08, p = .81),
- **Location:** Results: Moderator Analysis (Job Satisfaction) (`text`)
> percentage female (β = -.26, p = .35), experience (β = .09, p = .75), and year (β = -.24, p =
- **Location:** Table 2 (`table`)
> | Conley & You (2009) | S | USA | 178 | – | – | – | -.25 |

**Math / Logic Trace:**

Table 2 coding: age is non-missing in 8 studies (Bukhari 450, Chughtai 125, Eldor 423, Hoigaard 191, Jamal 420, Ladebo 165, Latif 210, Vekeman 997; N=2,981, 44.6% of 6,678); experience in 9 studies (N=5,056, 75.7%); percentage female in 11 studies (N=6,032, 90.3%); year in all 14 (100%). The script recomputes DerSimonian-Laird weighted meta-regressions of Fisher's Z on each moderator using exactly those complete-case subsets: age standardized beta=-0.08, p=0.78 (paper -0.08, p=.81); percentage female -0.25, p=0.35 (paper -0.26, p=.35); experience 0.08, p=0.75 (paper 0.09, p=.75); year -0.23, p=0.35 (paper -0.24, p=.34). Hence the reported null decisions match the subsets actually used; the flaw is that the unstated denominators are 8-11 studies rather than 14, behind a blanket 'did not moderate' statement, while Table 3 heterogeneity (QT=95.76, I2=86.42) remains unexplained by any of them.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** For job satisfaction, the paper reports that age, percentage female, experience and publication year did not moderate the link with intentions to quit, without giving a sample size for any of these tests. Table 2 shows age was reported in only 8 of the 14 studies (2,981 of 6,678 teachers), experience in 9 studies (5,056 teachers) and percentage female in 11 studies (6,032 teachers); only publication year was available for all 14. Re-running those tests on the reported subsets reproduces the paper's betas and non-significant p-values, so the subset results themselves are correct, but they are small tests using only the studies that happened to report each characteristic, and the paper never tells the reader that. Presenting them simply as tests that did not moderate overstates how much evidence there was against moderation, especially as the overall spread of effects remained large (I2 = 86.42 in Table 3).
  - **Anchor (Results: Moderator Analysis (Job Satisfaction), `text`):**
    > Meta regression suggested that age (β = -.08, p = .81),
  - **Anchor (Results: Moderator Analysis (Job Satisfaction), `text`):**
    > percentage female (β = -.26, p = .35), experience (β = .09, p = .75), and year (β = -.24, p =
  - **Anchor (Table 2, `table`):**
    > | Conley & You (2009) | S | USA | 178 | – | – | – | -.25 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** Independent recount from Table 2 confirms the arithmetic (age in 8 of 14 studies covering 2,981 of 6,678 teachers, experience in 9 covering 5,056, percentage female in 11 covering 6,032, year in all 14) and the reviewer's rerun reproduces the reported non-significant results on those subsets. But the ticket as framed - 'silently drop' studies and 'never tells the reader' - is overstated and already partly addressed in the full text. Table 2 itself shows '-' where a characteristic was not reported, and the Discussion explicitly warns that 'there were too few studies for certain moderation analyses' because this 'was primarily the consequence of missing data,' phrasing the conclusion as no evidence of moderation rather than proof of none. What remains is missing per-test study counts in the Results paragraph, a reporting omission, not a major silent-exclusion flaw that invalidates the subset tests, whose betas and p-values reproduce.
  - **Anchor (Results: Moderator Analysis (Job Satisfaction), `text`):**
    > Meta regression suggested that age (β = -.08, p = .81),
  - **Anchor (Results: Moderator Analysis (Job Satisfaction), `text`):**
    > percentage female (β = -.26, p = .35), experience (β = .09, p = .75), and year (β = -.24, p =
  - **Anchor (Table 2, `table`):**
    > | Conley & You (2009) | S | USA | 178 | – | – | – | -.25 |
  - **Anchor (Discussion: Job Satisfaction and Intentions to Quit, `text`):**
    > It is also possible that there were too few studies for certain moderation
  - **Anchor (Discussion: Job Satisfaction and Intentions to Quit, `text`):**
    > consequence of missing data, we encourage researchers to systematically report as many
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `DEFENDED`
  - **Rationale:** I accept two parts of the meta-review: available-case fits reproduce the reported nulls, and dashes in Table 2 plus a generic missing-data caution mean 'silently'/'never tells' overstated the disclosure, so the original major framing does not stand. What the cited passages still do not supply is any per-test denominator. The Discussion refers only to too few studies for 'certain' analyses; it never identifies that age rested on 8 studies (2,981 teachers), experience on 9 (5,056), or percentage female on 11 (6,032), while the Results presents the four tests as one blanket verdict -- and mislabels that verdict's outcome as 'burnout dimensions' inside the job-satisfaction paragraph. New evidence from a different location reinforces the point: the Sample Characteristics averages of 37.8 years, 12.1 years' experience and 68.9% female, printed straight after the 6,678-teacher total, are unweighted means of only the reporting studies (teacher-weighted values over those same subsets are 38.39, 12.92 and 72.95), again with no subset size attached. Defended, therefore, only as a narrowed reporting flaw: readers must rebuild Table 2 to learn how thin each non-moderation test was.
  - **Anchor (Results: Moderator Analysis (Job Satisfaction), `text`):**
    > .34) did not moderate the relationships between burnout dimensions and intentions to quit.
  - **Anchor (Results: Sample Characteristics (Job Satisfaction), `text`):**
    > total of 6,678 teachers were recruited. They were on average 37.8 years old, 68.9% female,
  - **Anchor (Results: Sample Characteristics (Job Satisfaction), `text`):**
    > and had 12.1 years of experience. Out of the 14 samples, five samples recruited teachers
  - **Anchor (Discussion: Job Satisfaction and Intentions to Quit, `text`):**
    > analyses. Whereas two effect sizes are required for meta-analytic aggregation, a greater
  - **Anchor (Discussion: Job Satisfaction and Intentions to Quit, `text`):**
    > number of effect sizes will provide more accurate effect size estimates and therefore more
  - **Verification Command (`analysis`):** `python3 - << 'PY'
# New R3 check (ticket tkt_ad301b5a8510): are the Sample Characteristics
# averages for job satisfaction based on all 14 studies / 6,678 teachers,
# or only on studies reporting each characteristic?
# Hardcoded from Table 2: (N, Age, Experience, %Female); '-' coded None.
# Paper reports (Results: Sample Characteristics): 37.8 years old,
# 68.9% female, 12.1 years of experience, directly after the 6,678 total.
studies = [
    (450, 35.84, None, 38.22), (125, 39.00, 13.00, 34.00),
    (178, None, None, None), (177, None, 16.37, None),
    (2060, None, 13.80, 74.80), (498, None, 9.48, 94.10),
    (423, 42.47, 16.08, 88.00), (191, 33.70, 3.30, 65.60),
    (420, 42.00, 15.00, 43.00), (165, 36.40, 10.00, 74.54),
    (210, 35.00, None, 100.00), (493, None, None, 57.20),
    (291, None, None, None), (997, 38.16, 12.29, 88.60),
]
reported = {"age": 37.8, "experience": 12.1, "pct_female": 68.9}
print(f"All Table 2 job-satisfaction studies: k={len(studies)}, N={sum(s[0] for s in studies)}")
for idx, label in [(1, "age"), (2, "experience"), (3, "pct_female")]:
    rows = [s for s in studies if s[idx] is not None]
    ns = sum(s[0] for s in rows)
    simple = sum(s[idx] for s in rows) / len(rows)
    weighted = sum(s[idx] * s[0] for s in rows) / ns
    print(f"{label}: available k={len(rows)}/14, N={ns} | simple mean of available study means={simple:.2f} "
          f"| teacher-weighted over same subset={weighted:.2f} | paper reports {reported[label]}")
print("Conclusion: reported averages match unweighted available-case means, not all-teacher values;")
print("no subset k/N is stated next to the 6,678-teacher total or the moderator tests.")
PY` (exit `0` — All Table 2 studies: k=14, N=6678. Age available k=8/14, N=2981, simple mean 37.82, teacher-weighted 38.39, paper reports 37.8; experience available k=9/14, N=5056, simple mean 12.15, teacher-weighted 12.92, paper reports 12.1; pct_female available k=11/14, N=6032, simple mean 68.91, teacher-weighted 72.95, paper reports 68.9. Conclusion: reported averages match unweighted available-case means; no subset k/N is stated next to the 6,678-teacher total or the moderator tests.)

### [LOW] Table 4 job-satisfaction subgroup counts do not sum to the Table 3 total (`tkt_672b7eade2a5`)

- **Verdict:** `DEFENDED`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 3 gives the job-satisfaction total as 14 effects and 6,678 teachers. The job-satisfaction rows of Table 4 add up to 13 effects and 6,468 teachers for country (North America 6 effects / 3,624 teachers plus other countries 7 / 2,844, missing the one study whose country is shown as '-' in Table 2, Latif et al. 2017 with N=210) and to only 10 effects and 5,331 teachers for school level (secondary 5 / 2,916, tertiary 3 / 995, mixed 2 / 1,420, missing 1,347 teachers: the single primary study and the three studies whose school level is '-' in Table 2). Table 4 has no rows for these omitted categories, even though the text points readers to Table 4 for the number of effects in each subgroup. The counts shown for the listed categories are themselves correct; the flaw is that the table is incomplete and its rows do not reconcile with the Table 3 total.

**Evidence Anchors:**
- **Location:** Table 3 (`table`)
> | Job Satisfaction | 14 | 6,678 | –.40 | -.47, -.32 | 95.76* | 86.42 | 5384 | 2.71 | -0.94, 6.36 |
- **Location:** Table 4 (`table`)
> | North America | 6 | 3624 |
- **Location:** Table 4 (`table`)
> | Secondary | 5 | 2916 |
- **Location:** Table 2 (`table`)
> | Latif et al. (2017) | S | – | 210 | 35.00 | – | 100.00 | -.28 |

**Math / Logic Trace:**

Table 3 job-satisfaction total: k=14, N=6,678. Table 4 country rows: 6+7=13 effects and 3,624+2,844=6,468 teachers, leaving 1 effect and 210 teachers missing, exactly Latif et al. (2017) in Table 2 (country '-', N=210). Table 4 domain rows: 5+3+2=10 effects and 2,916+995+1,420=5,331 teachers, leaving 4 effects and 1,347 teachers missing, exactly Ladebo (2005) primary N=165 plus Cross & Billingsley (1994) N=498, Hoigaard et al. (2012) N=191 and Li (2013) N=493 with domain '-' (165+498+191+493=1,347). The script prints both reconciliations. Per-category counts were verified against Table 2, so this is an omission/non-reconciliation flaw rather than wrong listed counts.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 3 gives the job-satisfaction total as 14 effects and 6,678 teachers. The job-satisfaction rows of Table 4 add up to 13 effects and 6,468 teachers for country (North America 6 effects / 3,624 teachers plus other countries 7 / 2,844, missing the one study whose country is shown as '-' in Table 2, Latif et al. 2017 with N=210) and to only 10 effects and 5,331 teachers for school level (secondary 5 / 2,916, tertiary 3 / 995, mixed 2 / 1,420, missing 1,347 teachers: the single primary study and the three studies whose school level is '-' in Table 2). Table 4 has no rows for these omitted categories, even though the text points readers to Table 4 for the number of effects in each subgroup. The counts shown for the listed categories are themselves correct; the flaw is that the table is incomplete and its rows do not reconcile with the Table 3 total.
  - **Anchor (Table 3, `table`):**
    > | Job Satisfaction | 14 | 6,678 | –.40 | -.47, -.32 | 95.76* | 86.42 | 5384 | 2.71 | -0.94, 6.36 |
  - **Anchor (Table 4, `table`):**
    > | North America | 6 | 3624 |
  - **Anchor (Table 4, `table`):**
    > | Secondary | 5 | 2916 |
  - **Anchor (Table 2, `table`):**
    > | Latif et al. (2017) | S | – | 210 | 35.00 | – | 100.00 | -.28 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** The sums are as the reviewer calculates (country rows 6+7=13 effects, 3624+2844=6468 teachers vs Table 3 total 14/6678; domain rows 5+3+2=10 effects, 2916+995+1420=5331 vs 14/6678), and the listed category counts match Table 2. But calling this a table arithmetic error is wrong once the full text is checked: Sample Characteristics explicitly accounts for the omitted cases - one primary-school sample, 2 mixed, 3 with unclear domain, and 1 study with unclear country - and the Method restricts subgroup analyses to categories with at least two effect sizes, so the single primary study and 'unclear' cases cannot form Table 4 subgroup rows, which is described as an overview of each analysed subgroup. The omissions are therefore explained in the text; at most Table 4 lacks explicit omitted-category rows, a minor presentation point, not the arithmetic flaw framed in the ticket.
  - **Anchor (Table 3, `table`):**
    > | Job Satisfaction | 14 | 6,678 | –.40 | -.47, -.32 | 95.76* | 86.42 | 5384 | 2.71 | -0.94, 6.36 |
  - **Anchor (Table 4, `table`):**
    > | North America | 6 | 3624 |
  - **Anchor (Table 4, `table`):**
    > | Secondary | 5 | 2916 |
  - **Anchor (Results: Sample Characteristics (Job Satisfaction), `text`):**
    > primary school settings. The remaining samples were from either mixed levels (k = 2) or it
  - **Anchor (Results: Sample Characteristics (Job Satisfaction), `text`):**
    > was unclear (k = 3). In terms of where studies took place, six studies included samples from
  - **Anchor (Results: Sample Characteristics (Job Satisfaction), `text`):**
    > Pakistan, Norway), and for one study it was unclear. Of the 14 studies and 14 samples, all
  - **Anchor (Method: Meta-Analytic Procedure, `text`):**
    > two categories with more than one effect size (at least two effect sizes are required to
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `DEFENDED`
  - **Rationale:** I accept the meta-reviewer's correction that 'arithmetic error' was the wrong label: the listed Table 4 counts match Table 2, and the at-least-two-effects rule together with the Sample Characteristics prose explains why a single primary-school study and unclear cases were not analysed subgroups. Defended only in the residual form the meta-review itself identifies, the table still neither reconciles nor signals its own partial coverage. Results sends readers to Table 4 for an overview of subgroup effect counts, yet its domain rows sum to 10 effects and 5,331 teachers (71.4% of effects, 79.8% of teachers) against the Table 3 total of 14 and 6,678, with no Primary, Unclear, total or footnote row; country rows likewise stop at 13 effects and 6,468 teachers with no unclear-country row. Prose elsewhere accounts for the missing studies by count alone, but Table 4 gives no in-table marker and no teacher N for the omitted domain cases (165+498+191+493=1,347, rebuilt from Table 2). That is a minor presentation and reconciliation flaw, not wrong listed counts and not a threat to the subgroup conclusions.
  - **Anchor (Table 4, `table`):**
    > | Other countries | 7 | 2844 |
  - **Anchor (Table 4, `table`):**
    > | Tertiary | 3 | 995 |
  - **Anchor (Table 4, `table`):**
    > | Mixed | 2 | 1420 |
  - **Anchor (Results: Moderator Analysis (Job Satisfaction), `text`):**
    > .25]; Mixed = -.51 [-.87, .21]). See Table 4 for an overview of the number of effects.
  - **Anchor (Method: Meta-Analytic Procedure, `text`):**
    > calculate a meta-analytic effect; Higgins et al., 2019; Lipsey & Wilson, 2001).
  - **Verification Command (`analysis`):** `python3 - << 'PY'
# New R3 check (ticket tkt_672b7eade2a5): after accepting the meta-reviewer's
# explanation (Sample Characteristics k counts + at-least-two-effects rule),
# does Table 4 itself reconcile with the Table 3 total, or is it still partial?
# Hardcoded: Table 3 job satisfaction k=14, N=6,678; Table 4 rows;
# Table 2 omitted Ns; Sample Characteristics domain k (primary 1,
# secondary 5, tertiary 3, mixed 2, unclear 3) and country k
# (North America 6, other 7, unclear 1).
total_k, total_n = 14, 6678
country_k, country_n = 6 + 7, 3624 + 2844
domain_k, domain_n = 5 + 3 + 2, 2916 + 995 + 1420
prose_domain_k = 1 + 5 + 3 + 2 + 3
prose_country_k = 6 + 7 + 1
omitted_domain_n = 165 + 498 + 191 + 493
omitted_country_n = 210
print(f"Table 3 total: k={total_k}, N={total_n}")
print(f"Table 4 country rows: k={country_k} ({100*country_k/total_k:.1f}% of effects), "
      f"N={country_n} ({100*country_n/total_n:.1f}% of teachers); prose adds unclear k=1 -> {prose_country_k}; "
      f"omitted N={total_n-country_n} (Table 2 Latif N={omitted_country_n})")
print(f"Table 4 domain rows: k={domain_k} ({100*domain_k/total_k:.1f}% of effects), "
      f"N={domain_n} ({100*domain_n/total_n:.1f}% of teachers); prose accounts k={prose_domain_k} "
      f"only by adding primary k=1 + unclear k=3, which have no Table 4 rows")
print(f"Omitted domain teachers rebuilt from Table 2: 165+498+191+493={omitted_domain_n} "
      f"(= {total_n-domain_n} missing from Table 4 domain rows)")
print("Conclusion: prose explains the identities of the missing studies, but Table 4 rows")
print("remain partial (no primary/unclear/total rows) and do not sum to the Table 3 total.")
PY` (exit `0` — Table 3 total k=14, N=6678. Table 4 country rows k=13 (92.9%), N=6468 (96.9%), omitted N=210; domain rows k=10 (71.4%), N=5331 (79.8%); prose reaches k=14 only by adding primary k=1 + unclear k=3 (domain) or unclear k=1 (country), which have no Table 4 rows; omitted domain teachers 165+498+191+493=1347 matches the Table 4 shortfall. Conclusion: prose explains the identities of the missing studies, but Table 4 rows remain partial and do not sum to the Table 3 total.)


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
