# Audit Report: Robots at Work

## Executive Summary

- **Paper ID:** `10_1162_rest_a_00754_99d5354e92`
- **Status:** `in_review`
- **Authors:** Georg Graetz, Guy Michaels
- **Year:** 2018
- **Venue:** The Review of Economics and Statistics
- **Discipline:** Social Sciences
- **DOI:** `10.1162/rest_a_00754`
- **Paper Type:** `quasi_experimental`
- **Identification Strategy:** Long-difference (1993-2007) country-industry panel OLS with country fixed effects (country trends in first differences) and, in the preferred demanding specification, industry fixed effects (industry trends); weighted by 1993 within-country hours shares. Two-stage least squares (2SLS/IV) instruments the percentile of the change in robot density with an industry-level replaceability index: the fraction of 1980 US hours in occupations whose tasks (by 2012 IFR robot applications) could be replaced by robots. Alternative IVs (1993 robot density percentile and a shift-share of global initial industry density x country densification) are used in robustness checks. Robot stock is built from IFR deliveries by perpetual inventory (10% depreciation, 1993 IFR stock as initial value).
- **Generated At:** 2026-12-18 01:51:32 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 4 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 3 |
| Total Tickets | 7 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Introduction; Section 4.1 Main results; Tables 3-4 and Appendix Table A3] (Tables: Table 3, Table 4 Panel A (OLS) and Panel B (2SLS, replaceable hours), Appendix Table A3 (industry trends), Appendix Table A6 (country-clustered SEs)): Greater robot densification (increase in robots per million hours) raised labor productivity (value added per hour) and value added in country-industries, 1993-2007, in both OLS and replaceability-IV estimates.
  > robot density distribution corresponds to an increase of about 0.36-0.57 in the logarithm of labor
- **`C2`** [Abstract; Introduction; Section 4.1 Main results; Table 4 columns (5)-(6); Appendix Tables A3-A4] (Tables: Table 3 columns (5)-(6), Table 4 Panel A columns (5)-(6) and Panel B columns (5)-(6), Appendix Table A3 Panel B): Robot densification had no significant effect on total hours worked in country-industries, although 2SLS point estimates are negative.
  > in total hours worked: the estimated coefficients are all both small and imprecise.
- **`C3`** [Abstract; Introduction; Section 4.3 Magnitudes; Appendix Table A14; Conclusions] (Tables: Appendix Table A14 (counterfactual percentage losses), Table 4 / Appendix Table A3 (source estimates used for the counterfactual)): Robot densification from 1993-2007 raised aggregate annual GDP and labor-productivity growth by about 0.37 and 0.36 percentage points respectively (about 5 percent higher 2007 levels), based on conservative lower-range OLS estimates.
  > 1993-2007 raised annual growth of GDP and labor productivity by 0.37 and 0.36 percentage
- **`C4`** [Section 4.4 Additional results; Table 6; Abstract and Conclusions summaries] (Tables: Table 6 (TFP, mean wages, labor share)): Robot densification increased total factor productivity and average wages, with no statistically significant effect on the labor share.
  > without controls and with country trends suggest that robot densification increased TFP.
- **`C5`** [Abstract; Introduction; Section 4.4 Additional results; Table 7; Appendix Table A15] (Tables: Table 7 (hours and wage bills by skill group), Appendix Table A15 (skill shares in hours and wage bills)): Robot densification reduced hours worked by low-skilled workers (and, to a lesser extent, middle-skilled workers), with no effect on high-skilled hours, shifting skill shares away from low-skilled workers.
  > lesser extent) middle-skilled workers. We also find that robots had no effect on hours worked

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_5e6514243126` | `sample_drift` | `HIGH` | sec:results_2 | max_N=238 | min_analysis_N=27 (-211, -88.7%) | Unexplained sample size drop from 238 (table:table_5) to 27 (sec:results_2): drop of 211 observations (88.7%) with no nearby exclusion/attrition explanation. (`Observations [∆ln(VA/H) (1)] = 238 (table:table_5) -> 27 observations (sec:results_2)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 4)

### [HIGH] Appendix Table A15 wage-bill-share majority-significant claim fails at 5% (`tkt_fa885eb37a61`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 4.4 says a majority of the high- and low-skilled wage-bill share estimates in Appendix Table A15 are significant and reads this as evidence of a shift in demand from low- to high-skilled workers. Recomputing t-statistics from the reported coefficients and standard errors shows only 4 of the 8 relevant estimates (high/low x OLS/IV x with/without country trends) are significant at 5%: 3 of 4 for high-skilled but only 1 of 4 for low-skilled. One low-skilled estimate is positive. The high-skilled side supports a relative gain, but the claimed majority and the low-skilled side of the wage-bill shift are overstated.

**Evidence Anchors:**
- **Location:** Section 4.4 Additional results (`text`, file `parsed/paper.md`)
> shares. Here the majority of the estimates for high- and low-skilled workers are significant,
- **Location:** Section 4.4 Additional results (`text`, file `parsed/paper.md`)
> providing evidence that robot densification shifts demand from the low-skilled towards the

**Math / Logic Trace:**

t = coefficient/SE, two-sided normal p (large sample, robust SEs). High: 1.99/1.52 p=0.190, 4.62/1.29 p<0.001, 6.34/2.43 p=0.009, 6.72/1.94 p=0.001 (3/4 significant). Low: 1.00/3.00 p=0.739, -2.70/1.48 p=0.068, -5.89/4.32 p=0.173, -7.88/2.72 p=0.004 (1/4 significant). Total 4/8 at 5%, not a majority (which would need at least 5/8). At 10% the count is 5/8, but the paper elsewhere uses the 5% level and one low estimate has the opposite sign.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 4.4 says a majority of the high- and low-skilled wage-bill share estimates in Appendix Table A15 are significant and reads this as evidence of a shift in demand from low- to high-skilled workers. Recomputing t-statistics from the reported coefficients and standard errors shows only 4 of the 8 relevant estimates (high/low x OLS/IV x with/without country trends) are significant at 5%: 3 of 4 for high-skilled but only 1 of 4 for low-skilled. One low-skilled estimate is positive. The high-skilled side supports a relative gain, but the claimed majority and the low-skilled side of the wage-bill shift are overstated.
  - **Anchor (Section 4.4 Additional results, `text`, `parsed/paper.md`):**
    > shares. Here the majority of the estimates for high- and low-skilled workers are significant,
  - **Anchor (Section 4.4 Additional results, `text`, `parsed/paper.md`):**
    > providing evidence that robot densification shifts demand from the low-skilled towards the
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed from Appendix Table A15 wage-bill shares (B1 OLS, B2 IV): high-skilled 1.99(1.52) p=0.190, 4.62(1.29) p<0.001, 6.34(2.43) p=0.009, 6.72(1.94) p=0.001 (3/4 at 5%); low-skilled 1.00(3.00) p=0.739, -2.70(1.48) p=0.068, -5.89(4.32) p=0.173, -7.88(2.72) p=0.004 (1/4 at 5%). Total 4/8, not a majority at 5%. Checked full context: the paper itself uses the five percent level elsewhere, Table A15 notes state no 10% or one-sided criterion, and the preceding hours-share discussion ('exception of one' significant high-skilled estimate) is also consistent with a 5% count, not 10%. One low-skilled estimate is positive (+1.00). The high-skilled side (3/4) does support a relative gain, so the flaw is specifically the claimed majority and the low-skilled side of the wage-bill shift, not the entire relative-skill pattern.
  - **Anchor (Section 4.4 Additional results, `text`, `parsed/paper.md`):**
    > shares. Here the majority of the estimates for high- and low-skilled workers are significant,
  - **Anchor (Section 4.4 Additional results, `text`, `parsed/paper.md`):**
    > providing evidence that robot densification shifts demand from the low-skilled towards the
  - **Anchor (Section 4.1 Main results, `text`, `parsed/paper.md`):**
    > with a reduction in working hours, although the estimates are not significant at the five percent

### [HIGH] Definitive no-effect claim for high-skilled hours is not established by imprecise estimates (`tkt_d24d33c9193c`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Introduction states definitively that robots had no effect on hours worked by high-skilled workers. Table 7 instead shows imprecise estimates that are merely not significantly different from zero: for example the IV estimate with country trends is 0.035 with standard error 0.168, a 95% interval from about -0.29 to 0.36, and the IV estimate without country trends is -0.030 with standard error 0.213. Those intervals include substantial negative effects, a large fraction of the estimated low-skilled reduction. The correct statement is failure to reject zero, not demonstrated absence of an effect; the hedged language in Section 4.4 does not support the definitive Introduction wording.

**Evidence Anchors:**
- **Location:** Introduction (`text`, file `parsed/paper.md`)
> lesser extent) middle-skilled workers. We also find that robots had no effect on hours worked
- **Location:** Introduction (`text`, file `parsed/paper.md`)
> by high-skilled workers. These results are consistent with viewing robotics technology as skill

**Math / Logic Trace:**

95% interval = coef +/- 1.96*SE (Table 7, high-skilled hours): OLS no trends -0.025 (0.121) -> [-0.262,0.212]; OLS with trends 0.179 (0.102) -> [-0.021,0.379]; IV no trends -0.030 (0.213) -> [-0.447,0.387]; IV with trends 0.035 (0.168) -> [-0.294,0.364]. All include zero (so 'no significant effect' is correct) but the IV intervals also include effects such as -0.29 to -0.45, comparable in size to the low-skilled IV estimate with country trends of -0.431 (0.146). Absence of significance with wide intervals cannot establish a zero effect.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Introduction states definitively that robots had no effect on hours worked by high-skilled workers. Table 7 instead shows imprecise estimates that are merely not significantly different from zero: for example the IV estimate with country trends is 0.035 with standard error 0.168, a 95% interval from about -0.29 to 0.36, and the IV estimate without country trends is -0.030 with standard error 0.213. Those intervals include substantial negative effects, a large fraction of the estimated low-skilled reduction. The correct statement is failure to reject zero, not demonstrated absence of an effect; the hedged language in Section 4.4 does not support the definitive Introduction wording.
  - **Anchor (Introduction, `text`, `parsed/paper.md`):**
    > lesser extent) middle-skilled workers. We also find that robots had no effect on hours worked
  - **Anchor (Introduction, `text`, `parsed/paper.md`):**
    > by high-skilled workers. These results are consistent with viewing robotics technology as skill
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified Table 7 high-skilled hours: OLS -0.025(0.121) 95% CI [-0.262,0.212], 0.179(0.102) [-0.021,0.379]; IV -0.030(0.213) [-0.447,0.387], 0.035(0.168) [-0.294,0.364]. All include zero, so 'no significant effect' is correct, but the IV intervals also include large negative effects comparable to the low-skilled IV estimate -0.431(0.146), and no equivalence test is reported. Defence checked in full text: the authors elsewhere use the qualified forms 'no significant effect' for aggregate hours in the same Introduction paragraph and 'cannot reject a zero effect' for the labor share, and Section 4.4 hedges skill results with 'may have', so dropping the qualifier for high-skilled hours in the Introduction is an unsupported definitive claim. This does not prove a high-skilled effect exists; it shows absence of an effect is not established.
  - **Anchor (Introduction, `text`, `parsed/paper.md`):**
    > lesser extent) middle-skilled workers. We also find that robots had no effect on hours worked
  - **Anchor (Introduction, `text`, `parsed/paper.md`):**
    > by high-skilled workers. These results are consistent with viewing robotics technology as skill
  - **Anchor (Introduction, `text`, `parsed/paper.md`):**
    > OLS and 2SLS estimates show no significant effect of robot densification on aggregate hours
  - **Anchor (Section 4.4 Additional results, `text`, `parsed/paper.md`):**
    > cannot reject a zero effect of robot densification on the labor share.

### [HIGH] Aggregate 0.37-point counterfactual is presented without its wide estimation uncertainty (`tkt_5e5161a75eb0`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The aggregate calculation scales the whole sampled robot increase by two OLS point estimates, 0.352 for labor productivity and 0.358 for value added, and the text describes the resulting roughly 0.37 percentage-point annual gain as conservative because those points are below the IV points. No interval is reported for the counterfactual in the Abstract, Introduction, Section 4.3 or Conclusions. Each input estimate has standard error 0.144 in Appendix Table A3, about 41% of the point estimate, so its 95% range runs from about 0.07 to 0.64. Rescaling Appendix Table A14 in proportion to that input range (an approximation made explicit in the script) maps to roughly 0.08 to 0.65 percentage points per year rather than a single conservative 0.37. The direction remains positive at the lower bound, but the precision and 'conservative' framing of the magnitude are overstated.

**Evidence Anchors:**
- **Location:** Section 4.3 Magnitudes (`text`, file `parsed/paper.md`)
> and industry trends, setting bβVA/H = 0.352 and bβVA = 0.358.35 Since these estimates are lower
- **Location:** Section 4.3 Magnitudes (`text`, file `parsed/paper.md`)
> than our IV estimates, the results reported here may be viewed as conservative. The bottom
- **Location:** Section 4.3 Magnitudes (`text`, file `parsed/paper.md`)
> and labor productivity by about 0.37 percentage points. This figure is fairly comparable to the

**Math / Logic Trace:**

Appendix Table A3 Panel B: beta_VA/H=0.352 (SE 0.144), beta_VA=0.358 (SE 0.144); 95% ranges 0.352+/-1.96*0.144=[0.070,0.634] and 0.358+/-1.96*0.144=[0.076,0.640]. Section 4.3 counterfactual log change is beta*(q-q0) cell by cell, so mean log losses scale approximately with beta. Using Appendix Table A14 mean losses (VA/H 15.8% robot-using, 5.1% all industries; VA 16.0% and 5.2%) and converting all-industry log loss over 14 years gives at the points 0.374 and 0.381 pp/year, at beta-1.96SE 0.078 and 0.085 pp/year, and at beta+1.96SE 0.642 and 0.651 pp/year. OLS<IV for point estimates does not make the OLS point a statistical lower bound.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The aggregate calculation scales the whole sampled robot increase by two OLS point estimates, 0.352 for labor productivity and 0.358 for value added, and the text describes the resulting roughly 0.37 percentage-point annual gain as conservative because those points are below the IV points. No interval is reported for the counterfactual in the Abstract, Introduction, Section 4.3 or Conclusions. Each input estimate has standard error 0.144 in Appendix Table A3, about 41% of the point estimate, so its 95% range runs from about 0.07 to 0.64. Rescaling Appendix Table A14 in proportion to that input range (an approximation made explicit in the script) maps to roughly 0.08 to 0.65 percentage points per year rather than a single conservative 0.37. The direction remains positive at the lower bound, but the precision and 'conservative' framing of the magnitude are overstated.
  - **Anchor (Section 4.3 Magnitudes, `text`, `parsed/paper.md`):**
    > and industry trends, setting bβVA/H = 0.352 and bβVA = 0.358.35 Since these estimates are lower
  - **Anchor (Section 4.3 Magnitudes, `text`, `parsed/paper.md`):**
    > than our IV estimates, the results reported here may be viewed as conservative. The bottom
  - **Anchor (Section 4.3 Magnitudes, `text`, `parsed/paper.md`):**
    > and labor productivity by about 0.37 percentage points. This figure is fairly comparable to the
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified Appendix Table A3 inputs beta(VA/H)=0.352(SE 0.144) and beta(VA)=0.358(SE 0.144), i.e. 95% ranges about [0.070,0.634] and [0.076,0.640], and Appendix Table A14 mean losses (15.8%/5.1% and 16.0%/5.2% over 14 years). Because each cell counterfactual log change is beta*(q-q0), rescaling the implied mean log loss in proportion to beta (explicit approximation in the reviewer script, robust to a linear-in-log alternative) maps the point about 0.37-0.38 pp/year to roughly 0.08 to 0.65 pp/year. Defence checked: Section 4.3 explains 'conservative' only as OLS points below IV points ('may be viewed as conservative') and the abstract as 'lower range of our estimates' -- an estimator-choice statement, not a statistical lower bound given SEs about 41% of the points. No interval for the counterfactual appears in Abstract, Introduction, Section 4.3 or Conclusions, and footnotes 35-36 give no such interval. Direction remains positive at the lower bound; the flaw is the precise/conservative framing of the magnitude.
  - **Anchor (Section 4.3 Magnitudes, `text`, `parsed/paper.md`):**
    > and industry trends, setting bβVA/H = 0.352 and bβVA = 0.358.35 Since these estimates are lower
  - **Anchor (Section 4.3 Magnitudes, `text`, `parsed/paper.md`):**
    > than our IV estimates, the results reported here may be viewed as conservative. The bottom
  - **Anchor (Section 4.3 Magnitudes, `text`, `parsed/paper.md`):**
    > and labor productivity by about 0.37 percentage points. This figure is fairly comparable to the
  - **Anchor (Introduction, `text`, `parsed/paper.md`):**
    > points, respectively.6 This figure is a conservative one as it is based on the lower range of

### [HIGH] Table 5 Panel D equality p-values cannot be produced from the reported coefficients and standard errors (`tkt_c74c3d93bd98`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Table 5, Panel D compares the full-sample (Panel A) relationship between the share of replaceable hours and 1993-2007 growth with the same relationship among the 27 country-industries that still had no robots in 2007. For labor productivity Panel A is 1.153 (standard error 0.206) and Panel D is -0.286 (1.030), a difference of 1.439. Even if the two estimates were perfectly correlated, the standard error of their difference could be no smaller than 1.030 minus 0.206, which is 0.824, so the two-sided p-value could be no smaller than about 0.081. The table reports 0.021. The same impossibility holds for value added (reported 0.262, minimum possible about 0.448) and for hours (reported 0.498, minimum possible about 0.638). Standard calculations give p-values around 0.15-0.17, 0.51-0.52 and 0.69-0.70, so Panel D does not statistically distinguish never-adopters from the full sample, and its wide confidence intervals include both zero and the benchmark estimates. The reported row therefore overstates the falsification evidence coming from Panel D. Panel C's separate pre-period test is not itself shown to be wrong, and this error alone does not overturn the main productivity finding, but Panel D as printed cannot be relied on.

**Evidence Anchors:**
- **Location:** Table 5, Panel A (`table`, file `parsed/paper.md`)
> | A. Growth in outcome 1993-2007 (benchmark) |  |  |  |
- **Location:** Table 5, Panel A (`table`, file `parsed/paper.md`)
> | Share of hours replaceable | 1.153 | 0.802 | -0.351 |
- **Location:** Table 5, Panel A standard errors (`table`, file `parsed/paper.md`)
> |  | (0.206) | (0.210) | (0.204) |
- **Location:** Table 5, Panel D (`table`, file `parsed/paper.md`)
> | D. Growth in outcome 1993-2007, non-adopters (2007) |  |  |  |
- **Location:** Table 5, Panel D (`table`, file `parsed/paper.md`)
> | Share of hours replaceable | -0.286 | -0.154 | 0.132 |
- **Location:** Table 5, Panel D standard errors (`table`, file `parsed/paper.md`)
> |  | (1.030) | (1.469) | (1.229) |
- **Location:** Table 5, bottom rows (`table`, file `parsed/paper.md`)
> | p-value of test for equality, A versus D | 0.021 | 0.262 | 0.498 |
- **Location:** Section 4.1, discussion of Table 5 (`text`, file `parsed/paper.md`)
> Lastly, panel D of Table 5 presents a different falsification check, where we restrict the sample

**Math / Logic Trace:**

Let d = beta_A - beta_D. Var(d) = SE_A^2 + SE_D^2 - 2*rho*SE_A*SE_D with rho <= 1, so SE(d) >= |SE_D - SE_A| for any correlation. Labor productivity: d = 1.153-(-0.286)=1.439, min SE(d)=1.030-0.206=0.824, max |z|=1.746, min two-sided p=0.0807, but reported p=0.021 (implied SE(d)=0.624, implied rho=1.68>1). Value added: d = 0.802-(-0.154)=0.956, min SE(d)=1.469-0.210=1.259, max |z|=0.759, min p=0.4477, but reported p=0.262 (implied rho=2.39>1). Hours: d = -0.351-0.132=-0.483, min SE(d)=1.229-0.204=1.025, max |z|=0.471, min p=0.6375, but reported p=0.498 (implied rho=2.08>1). Under independence the p-values are 0.1707, 0.5194, 0.6982; under the nested-subsample formula Var(d)=Var_subsample-Var_full they are 0.1539, 0.5108, 0.6902. That nested formula reproduces the same-period Panel B row almost exactly (computed 0.6718/0.9270/0.6929 vs reported 0.679/0.927/0.687), confirming Panel D is the anomaly rather than a different rounding convention. No t-distribution refinement can rescue the reported values, since t tails are heavier than normal tails for the same ratio.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 5, Panel D compares the full-sample (Panel A) relationship between the share of replaceable hours and 1993-2007 growth with the same relationship among the 27 country-industries that still had no robots in 2007. For labor productivity Panel A is 1.153 (standard error 0.206) and Panel D is -0.286 (1.030), a difference of 1.439. Even if the two estimates were perfectly correlated, the standard error of their difference could be no smaller than 1.030 minus 0.206, which is 0.824, so the two-sided p-value could be no smaller than about 0.081. The table reports 0.021. The same impossibility holds for value added (reported 0.262, minimum possible about 0.448) and for hours (reported 0.498, minimum possible about 0.638). Standard calculations give p-values around 0.15-0.17, 0.51-0.52 and 0.69-0.70, so Panel D does not statistically distinguish never-adopters from the full sample, and its wide confidence intervals include both zero and the benchmark estimates. The reported row therefore overstates the falsification evidence coming from Panel D. Panel C's separate pre-period test is not itself shown to be wrong, and this error alone does not overturn the main productivity finding, but Panel D as printed cannot be relied on.
  - **Anchor (Table 5, Panel A, `table`, `parsed/paper.md`):**
    > | A. Growth in outcome 1993-2007 (benchmark) |  |  |  |
  - **Anchor (Table 5, Panel A, `table`, `parsed/paper.md`):**
    > | Share of hours replaceable | 1.153 | 0.802 | -0.351 |
  - **Anchor (Table 5, Panel A standard errors, `table`, `parsed/paper.md`):**
    > |  | (0.206) | (0.210) | (0.204) |
  - **Anchor (Table 5, Panel D, `table`, `parsed/paper.md`):**
    > | D. Growth in outcome 1993-2007, non-adopters (2007) |  |  |  |
  - **Anchor (Table 5, Panel D, `table`, `parsed/paper.md`):**
    > | Share of hours replaceable | -0.286 | -0.154 | 0.132 |
  - **Anchor (Table 5, Panel D standard errors, `table`, `parsed/paper.md`):**
    > |  | (1.030) | (1.469) | (1.229) |
  - **Anchor (Table 5, bottom rows, `table`, `parsed/paper.md`):**
    > | p-value of test for equality, A versus D | 0.021 | 0.262 | 0.498 |
  - **Anchor (Section 4.1, discussion of Table 5, `text`, `parsed/paper.md`):**
    > Lastly, panel D of Table 5 presents a different falsification check, where we restrict the sample
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed. Table 5 Panel A (full sample) reports replaceable-hours effects of 1.153 (standard error 0.206) for labor productivity, 0.802 (0.210) for value added and -0.351 (0.204) for hours. Panel D (the 27 country-industries still with no robots in 2007) reports -0.286 (1.030), -0.154 (1.469) and 0.132 (1.229). The table row 'p-value of test for equality, A versus D' gives 0.021, 0.262 and 0.498. Those three numbers cannot be p-values for equality of the two printed estimates: for any two estimates, the standard error of their difference is at least the gap between their two standard errors, a bound reached only at perfect correlation. The smallest possible two-sided p-values are therefore about 0.081 for productivity (difference 1.439, smallest possible standard error of the difference 0.824), 0.448 for value added (difference 0.956, smallest possible 1.259) and 0.638 for hours (difference -0.483, smallest possible 1.025). All three reported values are smaller, and they imply correlations of 1.68, 2.39 and 2.08, which are impossible because a correlation cannot exceed 1. Ordinary calculations give p-values around 0.15-0.17, 0.51-0.52 and 0.69-0.70, so Panel D as printed does not significantly distinguish never-adopters from the benchmark. I checked for a defense in the main text, footnote 30, the tables and the appendices and found none: the paper describes these simply as tests for equality of coefficients across panels and discloses no one-sided test, pooled restriction or different set of standard errors that could produce the Panel D row. A one-sided reading still fails for productivity (smallest possible about 0.040, above the reported 0.021) and contradicts the other rows; using a t distribution would only make p-values larger for the same ratio; and rounding to three decimals cannot bridge gaps this large. Footnote 30 only warns that 2007 non-adopters might be special and points to the similarity of Panels A and B; it does not explain the Panel D calculations. The same-period Panel B row matches the nested-subsample calculation almost exactly (computed 0.672, 0.927, 0.693 versus reported 0.679, 0.927, 0.687), and Panel C values are feasible, so this is an isolated Panel D error rather than a misreading of the method. The coefficients themselves are internally consistent (productivity equals value added minus hours in every panel), which isolates the fault to the Panel D equality row. That row overstates the Panel D falsification evidence, although this error alone does not overturn the separate Panel C pre-period test or the main productivity estimates.
  - **Anchor (Table 5, Panel A, `table`, `parsed/paper.md`):**
    > | A. Growth in outcome 1993-2007 (benchmark) |  |  |  |
  - **Anchor (Table 5, Panel A, `table`, `parsed/paper.md`):**
    > | Share of hours replaceable | 1.153 | 0.802 | -0.351 |
  - **Anchor (Table 5, Panel A standard errors, `table`, `parsed/paper.md`):**
    > |  | (0.206) | (0.210) | (0.204) |
  - **Anchor (Table 5, Panel D, `table`, `parsed/paper.md`):**
    > | D. Growth in outcome 1993-2007, non-adopters (2007) |  |  |  |
  - **Anchor (Table 5, Panel D, `table`, `parsed/paper.md`):**
    > | Share of hours replaceable | -0.286 | -0.154 | 0.132 |
  - **Anchor (Table 5, Panel D standard errors, `table`, `parsed/paper.md`):**
    > |  | (1.030) | (1.469) | (1.229) |
  - **Anchor (Table 5, bottom rows, `table`, `parsed/paper.md`):**
    > | p-value of test for equality, A versus D | 0.021 | 0.262 | 0.498 |
  - **Anchor (Table 5, bottom rows, `table`, `parsed/paper.md`):**
    > | p-value of test for equality, A versus B | 0.679 | 0.927 | 0.687 |
  - **Anchor (Section 4.1, discussion of Table 5, `text`, `parsed/paper.md`):**
    > Lastly, panel D of Table 5 presents a different falsification check, where we restrict the sample
  - **Anchor (Section 4.1, discussion of Table 5 Panel D, `text`, `parsed/paper.md`):**
    > to industries that did not yet adopt robots in 2007. This sample is small, comprising only
  - **Anchor (Footnote 30, `footnote`, `parsed/paper.md`):**
    > that these country-industries might be special, and the relationships between outcomes and replaceability might not
  - **Verification Command (`analysis`):** `python3 -c "import math; p=lambda z: math.erfc(abs(z)/math.sqrt(2)); A=[(1.153,0.206),(0.802,0.210),(-0.351,0.204)]; B=[(0.912,0.605),(0.872,0.792),(-0.041,0.811)]; D=[(-0.286,1.030),(-0.154,1.469),(0.132,1.229)]; RB=[0.679,0.927,0.687]; RD=[0.021,0.262,0.498]; print('PanelB nested'); [print(f'diff={a[0]-b[0]:.3f} p_nested={p((a[0]-b[0])/math.sqrt(b[1]**2-a[1]**2)):.4f} reported={r}') for a,b,r in zip(A,B,RB)]; print('PanelD min possible'); [print(f'diff={a[0]-d[0]:.3f} min_p={p((a[0]-d[0])/abs(d[1]-a[1])):.4f} reported={r}') for a,d,r in zip(A,D,RD)]"` (exit `0` — Panel B nested p-values computed as 0.6718, 0.9270 and 0.6929 versus reported 0.679, 0.927 and 0.687. Panel D minimum possible two-sided p-values are 0.0807, 0.4477 and 0.6375 versus reported 0.021, 0.262 and 0.498, so all three reported Panel D values lie below the smallest value any correlation can produce.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (3)

### [HIGH] Replaceability IV varies only across 14 industries, yet inference never clusters at the industry level and cannot absorb industry trends (`tkt_728c5211e347`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The replaceability instrument is defined at the industry level: one value for each of 14 industries, repeated across 17 countries to give 238 country-industry cells. The paper acknowledges that this prevents including industry trends in the 2SLS estimates. Yet Table 4 inference uses robust errors and Appendix Table A6 clusters only by country, never by industry - the level at which the instrument varies and at which industry-wide shocks operate. The paper's own Appendix Table A3 shows industry-wide movements are large: adding industry trends cuts the OLS percentile effect on productivity from 0.572 to 0.352 (-38.5%) and on value added from 0.602 to 0.358 (-40.5%), and cuts the non-parametric top-quartile effects by 54-59% to insignificance (t = 1.39 and 1.60). The IV is purely a between-industry comparison (first-stage F = 152.6 in Appendix Table A5 corresponds to t^2 = 152.4 from 1.321/0.107, treating 238 cells as independent instrument variation), so it cannot absorb those industry trends and its reported precision is unverified at the relevant level. The OLS percentile results with industry trends remain significant, so this does not by itself erase the productivity association, but it weakens the IV part of Claims C1-C2.

**Evidence Anchors:**
- **Location:** Section 3, construction of the replaceability instrument (`text`, file `parsed/paper.md`)
> Our instrument for robot densification is an industry-level measure that we call replaceability.
- **Location:** Introduction, footnote 5 on the instrument (`footnote`, file `parsed/paper.md`)
> 5Since our instrument only varies at the industry level, we cannot allow for industry-specific trends in our 2SLS
- **Location:** Section 4.1, paragraph introducing alternative instruments (`text`, file `parsed/paper.md`)
> Our replaceability instrument is constructed at the industry level and thus it does not
> predict within-industry variation in robot densification. We therefore consider two alternative
- **Location:** Introduction, sample description (`text`, file `parsed/paper.md`)
> in 14 industries in 17 countries from 1993-2007. Averaged across the 17 countries in our dataset,
- **Location:** Text introducing Appendix Table A6 (`text`, file `parsed/paper.md`)
> errors that are not clustered. Appendix Table A6, however, reports estimates using the same specifications as Table 4, except that standard errors are clustered by country. The estimated standard
- **Location:** Appendix Table A3 Panel B, percentile OLS without and with industry trends (`table`, file `parsed/paper.md`)
> Percentile of ∆(#robots/hours)/100
> 0.572
> 0.352
> 0.602
> 0.358
> 0.030
> 0.006
> (0.118)
> (0.144)
> (0.121)
> (0.144)
> (0.099)
> (0.094)
- **Location:** Appendix Table A3 Panel A, top-quartile effects without and with industry trends (`table`, file `parsed/paper.md`)
> ∆(#robots/hours), quartile 4
> 0.446
> 0.184
> 0.491
> 0.225
> 0.045
> 0.041
> (0.109)
> (0.132)
> (0.114)
> (0.141)
> (0.086)
> (0.071)

**Math / Logic Trace:**

Design: 17 countries x 14 industries = 238 cells; instrument index replaceable_i has one value per industry, so at most 14 distinct instrument values repeated 17 times. First stage (Appendix Table A5): 1.321 (0.107), t=12.35, t^2=152.4 vs reported F=152.6, computed from 238 cells. Industry-trend attenuation (Appendix Table A3): percentile OLS Delta ln(VA/H) 0.572 (t=4.85) -> 0.352 (t=2.44), -38.5%; Delta ln(VA) 0.602 (t=4.98) -> 0.358 (t=2.49), -40.5%; non-parametric top quartile Delta ln(VA/H) 0.446 (t=4.09) -> 0.184 (t=1.39), -58.7%; Delta ln(VA) 0.491 (t=4.31) -> 0.225 (t=1.60), -54.2%. Industry-level outcome movements are therefore first-order in the paper's own estimates, while no specification clusters by industry and the IV cannot include industry trends (perfect collinearity, footnote 32 in the paper).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The replaceability instrument is defined at the industry level: one value for each of 14 industries, repeated across 17 countries to give 238 country-industry cells. The paper acknowledges that this prevents including industry trends in the 2SLS estimates. Yet Table 4 inference uses robust errors and Appendix Table A6 clusters only by country, never by industry - the level at which the instrument varies and at which industry-wide shocks operate. The paper's own Appendix Table A3 shows industry-wide movements are large: adding industry trends cuts the OLS percentile effect on productivity from 0.572 to 0.352 (-38.5%) and on value added from 0.602 to 0.358 (-40.5%), and cuts the non-parametric top-quartile effects by 54-59% to insignificance (t = 1.39 and 1.60). The IV is purely a between-industry comparison (first-stage F = 152.6 in Appendix Table A5 corresponds to t^2 = 152.4 from 1.321/0.107, treating 238 cells as independent instrument variation), so it cannot absorb those industry trends and its reported precision is unverified at the relevant level. The OLS percentile results with industry trends remain significant, so this does not by itself erase the productivity association, but it weakens the IV part of Claims C1-C2.
  - **Anchor (Section 3, construction of the replaceability instrument, `text`, `parsed/paper.md`):**
    > Our instrument for robot densification is an industry-level measure that we call replaceability.
  - **Anchor (Introduction, footnote 5 on the instrument, `footnote`, `parsed/paper.md`):**
    > 5Since our instrument only varies at the industry level, we cannot allow for industry-specific trends in our 2SLS
  - **Anchor (Section 4.1, paragraph introducing alternative instruments, `text`, `parsed/paper.md`):**
    > Our replaceability instrument is constructed at the industry level and thus it does not
    > predict within-industry variation in robot densification. We therefore consider two alternative
  - **Anchor (Introduction, sample description, `text`, `parsed/paper.md`):**
    > in 14 industries in 17 countries from 1993-2007. Averaged across the 17 countries in our dataset,
  - **Anchor (Text introducing Appendix Table A6, `text`, `parsed/paper.md`):**
    > errors that are not clustered. Appendix Table A6, however, reports estimates using the same specifications as Table 4, except that standard errors are clustered by country. The estimated standard
  - **Anchor (Appendix Table A3 Panel B, percentile OLS without and with industry trends, `table`, `parsed/paper.md`):**
    > Percentile of ∆(#robots/hours)/100
    > 0.572
    > 0.352
    > 0.602
    > 0.358
    > 0.030
    > 0.006
    > (0.118)
    > (0.144)
    > (0.121)
    > (0.144)
    > (0.099)
    > (0.094)
  - **Anchor (Appendix Table A3 Panel A, top-quartile effects without and with industry trends, `table`, `parsed/paper.md`):**
    > ∆(#robots/hours), quartile 4
    > 0.446
    > 0.184
    > 0.491
    > 0.225
    > 0.045
    > 0.041
    > (0.109)
    > (0.132)
    > (0.114)
    > (0.141)
    > (0.086)
    > (0.071)

### [MEDIUM] Country-clustered errors make the IV hours effect significant, contrary to the no-effect summary for Appendix Table A6 (`tkt_40efc6eb0a3c`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `statcheck_decision_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 4 describes the IV hours estimates (-0.289 and -0.266) as not significant at the 5% level, and the abstract and introduction summarise this as no significant effect on total hours worked. Appendix Table A6 repeats the same IV estimates with standard errors clustered by country (0.118 and 0.123 in columns (5)-(6)). Those give t = -2.45 and t = -2.16; with 17 countries (16 degrees of freedom) the two-sided p-values are 0.026 and 0.046, so both are significant at 5% under the paper's own clustered calculation. The IV standard errors also fall by 30.2% and 20.6%, so the statement that clustered errors 'do not change by much' does not hold for the IV panel and the significance flip for hours is not reported. The hours evidence is therefore sensitive to the error calculation presented in the paper, weakening the unqualified no-effect claim for total hours (Claim C2), although this alone does not overturn the productivity and value-added results.

**Evidence Anchors:**
- **Location:** Section 4.1 Main results, discussion of Table 4 Panel B columns (5)-(6) (`text`, file `parsed/paper.md`)
> with a reduction in working hours, although the estimates are not significant at the five percent
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> and total factor productivity. While robots had no significant effect on total hours worked, there is
- **Location:** Text introducing Appendix Table A6 (end of Section 4.1) (`text`, file `parsed/paper.md`)
> errors do not change by much, and all our main estimates remain statistically significant.
- **Location:** Appendix Table A6, Panel B columns (1)-(6) (`table`, file `parsed/paper.md`)
> Percentile of ∆(#robots/hours)/100
> 0.833
> 0.873
> 0.545
> 0.607
> -0.289
> -0.266
- **Location:** Appendix Table A6, Panel B clustered standard errors columns (1)-(6) (`table`, file `parsed/paper.md`)
> (0.116)
> (0.126)
> (0.120)
> (0.132)
> (0.118)
> (0.123)
- **Location:** Appendix Table A6 note (`table`, file `parsed/paper.md`)
> Robust standard errors, clustered by country, in parentheses. Regressions are weighted by each industry’s 1993 share of

**Math / Logic Trace:**

Table 4 Panel B columns (5)-(6), robust errors: -0.289 (0.169), t=-1.71, p~0.087; -0.266 (0.155), t=-1.72, p~0.086, not significant at 5%. Appendix Table A6 Panel B, same coefficients with country-clustered errors: -0.289 (0.118), t=-2.449, p_t16=0.026; -0.266 (0.123), t=-2.163, p_t16=0.046. Both cross the 5% threshold even with only 16 cluster degrees of freedom (17 countries). Standard errors fall 30.2% (0.169->0.118) and 20.6% (0.155->0.123), contradicting 'do not change by much' for the IV panel. OLS hours estimates remain near zero, so the correct reading is that the IV hours result is error-specification sensitive, not a settled zero.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 4 describes the IV hours estimates (-0.289 and -0.266) as not significant at the 5% level, and the abstract and introduction summarise this as no significant effect on total hours worked. Appendix Table A6 repeats the same IV estimates with standard errors clustered by country (0.118 and 0.123 in columns (5)-(6)). Those give t = -2.45 and t = -2.16; with 17 countries (16 degrees of freedom) the two-sided p-values are 0.026 and 0.046, so both are significant at 5% under the paper's own clustered calculation. The IV standard errors also fall by 30.2% and 20.6%, so the statement that clustered errors 'do not change by much' does not hold for the IV panel and the significance flip for hours is not reported. The hours evidence is therefore sensitive to the error calculation presented in the paper, weakening the unqualified no-effect claim for total hours (Claim C2), although this alone does not overturn the productivity and value-added results.
  - **Anchor (Section 4.1 Main results, discussion of Table 4 Panel B columns (5)-(6), `text`, `parsed/paper.md`):**
    > with a reduction in working hours, although the estimates are not significant at the five percent
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > and total factor productivity. While robots had no significant effect on total hours worked, there is
  - **Anchor (Text introducing Appendix Table A6 (end of Section 4.1), `text`, `parsed/paper.md`):**
    > errors do not change by much, and all our main estimates remain statistically significant.
  - **Anchor (Appendix Table A6, Panel B columns (1)-(6), `table`, `parsed/paper.md`):**
    > Percentile of ∆(#robots/hours)/100
    > 0.833
    > 0.873
    > 0.545
    > 0.607
    > -0.289
    > -0.266
  - **Anchor (Appendix Table A6, Panel B clustered standard errors columns (1)-(6), `table`, `parsed/paper.md`):**
    > (0.116)
    > (0.126)
    > (0.120)
    > (0.132)
    > (0.118)
    > (0.123)
  - **Anchor (Appendix Table A6 note, `table`, `parsed/paper.md`):**
    > Robust standard errors, clustered by country, in parentheses. Regressions are weighted by each industry’s 1993 share of

### [LOW] Appendix Table A7 Panel C is described as precisely estimated despite insignificant OLS value-added estimates and a first-stage F of 5.7 (`tkt_b89f62b9bee4`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The text introducing Appendix Table A7 panels B and C says the OLS and 2SLS estimates for labour productivity and value added are 'all positive and precisely estimated'. For Panel C (robot services relative to the wage bill) that is not borne out by the table: OLS Delta ln(VA) is 0.120 (0.079), t = 1.52, p approx. 0.13, and 0.127 (0.070), t = 1.81, p approx. 0.07; OLS Delta ln(VA/H) without country trends is 0.133 (0.069), t = 1.93, p approx. 0.054. None reaches the 5% level used elsewhere in the paper for the hours results. The Panel C instrument's first-stage F is 5.7 in every column - which a footnote itself calls 'unfortunately rather weak', well below the conventional threshold of 10 - so the nominal IV t-statistics in that panel cannot be read as precise either. This concerns only the alternative robot-services functional form; the main percentile form in Table 4 and Appendix Table A7 Panels A-B has first-stage F statistics well above 10, so the main productivity conclusion is not overturned by this panel.

**Evidence Anchors:**
- **Location:** Section 4.2, discussion of Appendix Table A7 panels B and C (`text`, file `parsed/paper.md`)
> 2SLS estimates for labor productivity and value added are all positive and precisely estimated.33
- **Location:** Footnote 33 to Appendix Table A7 discussion (`footnote`, file `parsed/paper.md`)
> 33In the last functional form, however, our instrument is unfortunately rather weak.
- **Location:** Appendix Table A7 Panel C1 (OLS), robot services/wage bill coefficients and standard errors (`table`, file `parsed/paper.md`)
> ∆(1, 000 × robot services/wage bill)
> 0.133
> 0.126
> 0.120
> 0.127
> -0.013
> 0.002
> (0.069)
> (0.053)
> (0.079)
> (0.070)
> (0.021)
> (0.032)
- **Location:** Appendix Table A7 Panel C2 first-stage F statistics (`table`, file `parsed/paper.md`)
> First-stage F statistic
> 5.7
> 5.7
> 5.7
> 5.7
> 5.7
> 5.7

**Math / Logic Trace:**

Appendix Table A7 Panel C1 OLS: Delta ln(VA) 0.120/0.079 = 1.52 (p~0.13) and 0.127/0.070 = 1.81 (p~0.07); Delta ln(VA/H) col.(1) 0.133/0.069 = 1.93 (p~0.054). All fail at 5%. Panel C2 first-stage F = 5.7 < 10 in all columns, as the paper's own footnote concedes the instrument is weak there. The preceding sentence claiming all Panel B and C OLS and 2SLS productivity/value-added estimates are precisely estimated therefore overstates Panel C.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The text introducing Appendix Table A7 panels B and C says the OLS and 2SLS estimates for labour productivity and value added are 'all positive and precisely estimated'. For Panel C (robot services relative to the wage bill) that is not borne out by the table: OLS Delta ln(VA) is 0.120 (0.079), t = 1.52, p approx. 0.13, and 0.127 (0.070), t = 1.81, p approx. 0.07; OLS Delta ln(VA/H) without country trends is 0.133 (0.069), t = 1.93, p approx. 0.054. None reaches the 5% level used elsewhere in the paper for the hours results. The Panel C instrument's first-stage F is 5.7 in every column - which a footnote itself calls 'unfortunately rather weak', well below the conventional threshold of 10 - so the nominal IV t-statistics in that panel cannot be read as precise either. This concerns only the alternative robot-services functional form; the main percentile form in Table 4 and Appendix Table A7 Panels A-B has first-stage F statistics well above 10, so the main productivity conclusion is not overturned by this panel.
  - **Anchor (Section 4.2, discussion of Appendix Table A7 panels B and C, `text`, `parsed/paper.md`):**
    > 2SLS estimates for labor productivity and value added are all positive and precisely estimated.33
  - **Anchor (Footnote 33 to Appendix Table A7 discussion, `footnote`, `parsed/paper.md`):**
    > 33In the last functional form, however, our instrument is unfortunately rather weak.
  - **Anchor (Appendix Table A7 Panel C1 (OLS), robot services/wage bill coefficients and standard errors, `table`, `parsed/paper.md`):**
    > ∆(1, 000 × robot services/wage bill)
    > 0.133
    > 0.126
    > 0.120
    > 0.127
    > -0.013
    > 0.002
    > (0.069)
    > (0.053)
    > (0.079)
    > (0.070)
    > (0.021)
    > (0.032)
  - **Anchor (Appendix Table A7 Panel C2 first-stage F statistics, `table`, `parsed/paper.md`):**
    > First-stage F statistic
    > 5.7
    > 5.7
    > 5.7
    > 5.7
    > 5.7
    > 5.7


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
