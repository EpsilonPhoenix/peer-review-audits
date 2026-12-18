# Audit Report: Quasi-Experimental Shift-Share Research Designs

## Executive Summary

- **Paper ID:** `10_1093_restud_rdab030_348adee843`
- **Status:** `in_review`
- **Authors:** Борусяк Кирилл Константинович, Peter Hull, Xavier Jaravel
- **Year:** 2021
- **Venue:** The Review of Economic Studies
- **Discipline:** Physical Sciences
- **DOI:** `10.1093/restud/rdab030`
- **PMCID:** `PMC10289799`
- **arXiv ID:** `1806.01221`
- **Paper Type:** `methodological`
- **Identification Strategy:** Shift-share (Bartik) IV identified by quasi-random assignment of the underlying shocks, with equivalence to a shock-level IV regression using shocks as instruments (exposure shares may be endogenous); ADH application is an illustrative commuting-zone SSIV/2SLS with SIC3-clustered shock-level inference
- **Generated At:** 2026-12-18 01:49:42 UTC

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
| Deterministic Forensics Flags | 1 |
| Flags by Severity | medium: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Section 2.3, Proposition 1 (eqs. 6-7)] (Tables: Table 4 (table_6), Figure C1): Equivalence: the SSIV coefficient is numerically identical to the coefficient from an exposure-weighted shock-level IV regression using the underlying shocks as the instrument for exposure-weighted aggregates of the residualized treatment (Proposition 1, eqs. 6-7); SSIV orthogonality to the residual is equivalent to orthogonality between the shocks and a shock-level unobservable, so shock exogeneity (not share exogeneity) can justify the instrument.
  > SSIV regression coefficients can similarly be obtained from an equivalent shock-level regression, motivating shock-level conditions for their consistency.
- **`C2`** [Section 3, Propositions 2-4 and Assumptions 3-6; Section 4.2 (incomplete shares)] (Tables: Table 4 (table_6)): Consistency conditions: SSIV is consistent if shocks are (conditionally) quasi-randomly assigned and mutually uncorrelated across many sufficiently dispersed shocks (Assumptions 3-4; clustered/autocorrelated extensions Assumptions 5-6), even when exposure shares are endogenous; conditional assignment is isolated by including exposure-weighted shift-share controls sum_n s_ln q_n (e.g. period-interacted lagged manufacturing shares, or lagged sector shares) in the observation-level regression (Proposition 4), and incomplete-share designs additionally require the sum-of-shares control.
  > we assume shocks are as-good-as-randomly assigned as if arising from a natural experiment. This is enough for the shift-share instrument to be valid: i.e. for the shocks to be uncorrelated with the relevant unobservables in expectation.
- **`C3`** [Section 5.1-5.2, Proposition 5; Section 6.2.3-6.2.4] (Tables: Table 3 (table_4_2, table_5), Table 4 (table_6), Table C2 (table_10)): Shock-level inference and testing: exposure-robust standard errors, first-stage F-statistics and falsification/balance and pre-trend tests should be obtained from the equivalent shock-level IV regression (Proposition 5), using conventional heteroskedasticity-robust SEs (clustered at SIC3 in the ADH application) that are asymptotically valid under Assumptions B3-B6 and conservative under weaker general-control assumptions.
  > estimating SSIV coefficients at the level of identifying variation (shocks) can yield asymptotically valid standard errors.
- **`C4`** [Section 6.2.4, Table 4; Appendix Tables C1-C5] (Tables: Table 4 (table_6), Table 1 (table_2), Table 2 (table_3), Table C1 (table_9), Table C3 (table_11), Table C4 (table_12), Table C5 (table_13)): ADH empirical illustration (stated aim: illustrate framework, not reassess ADH): for U.S. commuting zones 1990-2007, the within-period manufacturing-shock specification (Table 4 col.3, period-specific lagged manufacturing-share control) estimates an effect of Chinese import exposure on manufacturing employment of -0.267 (exposure-robust SE 0.099), roughly half the ADH replication -0.596 (0.114, col.1); estimates stay negative/significant with 10-sector (-0.310, SE 0.134), production (-0.290, SE 0.129) and industry-fixed-effect (-0.432, SE 0.205) shift-share controls.
  > With these controls the SSIV point estimate is -0.267 with an exposure-robust standard error of 0.099.
- **`C5`** [Section 5.3; Appendix A.11, Tables C7-C8] (Tables: Table C7 (table_15), Table C8 (table_16)): Monte-Carlo finite-sample performance (calibrated to ADH col.3, 10,000 benchmark draws): exposure-robust/null-imposed SSIV tests have rejection rates near the nominal 5% and similar to conventional shock-level IV, including at 1/HHI=20, and the appropriately constructed shock-level first-stage F remains a useful weak-instrument rule of thumb under many instruments (Tables C7-C8, Appendix A.11).
  > Monte-Carlo simulations confirm the accuracy of our asymptotic approximations in moderately-sized samples of shocks, and that the finite-sample properties of SSIV are similar to those of conventional shock-level IV regressions which use the same shocks as instruments.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_3336eb26f4f4` | `table_math` | `MEDIUM` | table:table_15 | expected 100% | 57.10% | Percentage column 'col_4' in table_15 sums to 57.10% instead of 100% (tolerance ±0.35%). (`Column 'col_4' percentages (7 rows)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [HIGH] Benchmark simulation over-rejects and is described as close to the nominal rate (`tkt_815d99dcdd77`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Table C7 the main exposure-robust shift-share test (not imposing the null) rejects a true null 7.6% of the time at a nominal 5% level with normal shocks and 8.0% in the wild-bootstrap benchmark, and 7.3% even at the stressed concentration 1/HHI=20 described as performing well. Appendix A.11 states 10,000 benchmark simulations, so the Monte Carlo standard error at 5% is only 0.218 percentage points: 7.6% is 2.6 points (+52% relative, z=+11.93) and 8.0% is 3.0 points (+60%, z=+13.76) above nominal, not simulation noise. The text nevertheless calls the 7.6% rate close to nominal and the abstract/Section 5.3 summarize the simulations as confirming accuracy. The version that imposes the null is near 5% in the benchmark (5.2% and 4.9%), so the finite-sample reassurance holds for that variant, not for the headline non-imposed test; descriptively that headline test also reaches 9.7% at 100 regions and 10.4% at 25 regions in Table C7 rows (h)-(i), where the text says rejection rates are not significantly affected.

**Evidence Anchors:**
- **Location:** Appendix A.11 discussion of Table C7 row (a) (`appendix`)
> to the nominal rate of 5% for both SSIV and conventional IV (7.6% and 6.8%, respectively), and in
- **Location:** Abstract (`text`)
> Monte-Carlo simulations confirm the accuracy of our asymptotic approximations in moderately-sized
- **Location:** Appendix A.11 discussion of Table C7 row (b) (`appendix`)
> better: the rejection rate is 8.0% vs. 14.2% for conventional IV.
- **Location:** Appendix A.11 discussion of Table C7 rows (h)-(i), smaller numbers of regions (`appendix`)
> significantly affected (even though unreported standard errors expectedly increase).

**Math / Logic Trace:**

Appendix A.11: benchmark uses 10,000 simulations. Under a correct 5% test the simulation standard error is sqrt(0.05*0.95/10000)=0.00218=0.218pp. Table C7 row (a) SSIV exposure-robust =7.6%: (7.6-5.0)/0.218=+11.93 SE, +52% relative excess. Row (b) wild-bootstrap SSIV =8.0%: (8.0-5.0)/0.218=+13.76 SE, +60% relative. By contrast SSIV null-imposed rows (a)/(b) are 5.2%/4.9% (z=+0.92/-0.46), i.e. calibrated. Hence systematic over-rejection of the non-imposed test is real in the authors' own simulations, while the prose characterization (close to nominal / confirms accuracy / not significantly affected at L=100,25 where rates are 9.7%/10.4%) overstates it. This weakens the finite-sample evidence claim C5/C3; it does not by itself overturn the asymptotic theory.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Table C7 the main exposure-robust shift-share test (not imposing the null) rejects a true null 7.6% of the time at a nominal 5% level with normal shocks and 8.0% in the wild-bootstrap benchmark, and 7.3% even at the stressed concentration 1/HHI=20 described as performing well. Appendix A.11 states 10,000 benchmark simulations, so the Monte Carlo standard error at 5% is only 0.218 percentage points: 7.6% is 2.6 points (+52% relative, z=+11.93) and 8.0% is 3.0 points (+60%, z=+13.76) above nominal, not simulation noise. The text nevertheless calls the 7.6% rate close to nominal and the abstract/Section 5.3 summarize the simulations as confirming accuracy. The version that imposes the null is near 5% in the benchmark (5.2% and 4.9%), so the finite-sample reassurance holds for that variant, not for the headline non-imposed test; descriptively that headline test also reaches 9.7% at 100 regions and 10.4% at 25 regions in Table C7 rows (h)-(i), where the text says rejection rates are not significantly affected.
  - **Anchor (Appendix A.11 discussion of Table C7 row (a), `appendix`):**
    > to the nominal rate of 5% for both SSIV and conventional IV (7.6% and 6.8%, respectively), and in
  - **Anchor (Abstract, `text`):**
    > Monte-Carlo simulations confirm the accuracy of our asymptotic approximations in moderately-sized
  - **Anchor (Appendix A.11 discussion of Table C7 row (b), `appendix`):**
    > better: the rejection rate is 8.0% vs. 14.2% for conventional IV.
  - **Anchor (Appendix A.11 discussion of Table C7 rows (h)-(i), smaller numbers of regions, `appendix`):**
    > significantly affected (even though unreported standard errors expectedly increase).
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified from Table C7 and Appendix A.11: the benchmark design uses 10,000 simulations, giving a Monte Carlo SE of sqrt(0.05*0.95/10000)=0.218pp at the nominal 5% rate. The headline exposure-robust (null-not-imposed) SSIV test rejects 7.6% with normal shocks (+2.6pp, +52% relative, z=+11.93) and 8.0% in the wild-bootstrap benchmark (+3.0pp, +60%, z=+13.76); at 1/HHI=20 it is still 7.3% (+46% relative). I checked the authors' defenses: they print the exact rates, note the null-imposed variant is closer (5.2%/4.9% in rows (a)/(b), which are calibrated), and call the roughly 7% rate at 1/HHI=20 'satisfactory'. That transparency does not cure the unqualified prose that the 7.6% rate is 'close to the nominal rate of 5%', that Section 5.3 says the asymptotic approximation 'performs well' at 1/HHI=20, and that the abstract says the simulations 'confirm the accuracy' - those statements are about the headline non-imposed test used for the Table 4 standard errors, whose systematic over-rejection in the authors' own benchmark is many Monte Carlo SEs from nominal, not simulation noise. Rows (h)-(i) (9.7% at L=100, 10.4% at L=25 vs 8.0% benchmark) are supporting descriptive evidence for the 'not significantly affected' sentence; the consensus rests on rows (a)-(b) where the 10,000-simulation design is explicit. This weakens the finite-sample reassurance in C5/C3; it does not overturn the asymptotic theory.
  - **Anchor (Appendix A.11 discussion of Table C7 row (a), `appendix`):**
    > to the nominal rate of 5% for both SSIV and conventional IV (7.6% and 6.8%, respectively), and in
  - **Anchor (Abstract, `text`):**
    > Monte-Carlo simulations confirm the accuracy of our asymptotic approximations in moderately-sized
  - **Anchor (Appendix A.11 discussion of Table C7 row (b), `appendix`):**
    > better: the rejection rate is 8.0% vs. 14.2% for conventional IV.
  - **Anchor (Appendix A.11 discussion of Table C7 rows (h)-(i), smaller numbers of regions, `appendix`):**
    > significantly affected (even though unreported standard errors expectedly increase).
  - **Anchor (Table C7, Panel A row (a), `table`):**
    > (a) | Normal shocks | 7.6% 5.2% 6.8% | 5.0%
  - **Anchor (Table C7, Panel A row (b), `table`):**
    > (b) | Wild bootstrap (benchmark) | 8.0% 4.9% 14.2% | 4.0%
  - **Anchor (Appendix A.11, simulation design, `appendix`):**
    > We then generate 10,000 simulated samples by drawing shocks

### [MEDIUM] Many-instrument strength measure does not decline monotonically and panels are not matched (`tkt_dfc105f97836`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table C8 is described in Appendix A.11 as showing bias growing with the number of instruments at the same time as the first-stage F-statistic declines, after adjusting the conventional panel so the two panels' F-statistics approximately match. The table does not show either statement cleanly. Median F falls from J=1 to J=25, then rises at J=50 in both panels (SSIV panel: 6.4 to 7.7; conventional panel: 10.0 to 11.2) while median bias rises further (SSIV: 43.2% to 72.1% of a standard deviation; conventional: 57.0% to 80.2%) and rejection rates rise (15.0% to 23.0%; 17.7% to 22.0%). The conventional-to-SSIV median-F ratios are 1.09, 1.31, 1.45, 1.56 and 1.45 for J=1,5,10,25,50, so the panels are approximately matched only at J=1. F above the conventional 10 also coexists with large bias in the table (for example conventional J=10: F=13.2, bias 27.1%, rejection 14.9%). The broad fall in F from J=1 to J=25 is real, so this is a localized misdescription of the last step and of panel comparability, not a reversal of the whole many-weak-instrument pattern.

**Evidence Anchors:**
- **Location:** Appendix A.11, Many Weak Instruments discussion of Table C8 (`appendix`)
> now non-trivial and grows with J, at the same time as the F-statistic declines. However, the level of
- **Location:** Appendix A.11, Many Weak Instruments discussion of Table C8 (`appendix`)
> make the F-statistics approximately match between the two panels. We find that the median bias is
- **Location:** Table C8, Panel A (SSIV), median first-stage F row (`table`)
> Median first-stage F | 54.3 14.8 9.1 6.4 | 7.7
- **Location:** Table C8, Panel B (conventional shock-level IV), median first-stage F row (`table`)
> Median first-stage F | 59.4 19.4 13.2 10.0 | 11.2

**Math / Logic Trace:**

Hardcode Table C8 columns J=1,5,10,25,50. Step changes in median F: Panel A [-39.5,-5.7,-2.7,+1.3] and Panel B [-40.0,-6.2,-3.2,+1.2]; the last step is positive in both panels while bias and rejection both increase at that step. Panel B/Panel A median-F ratios = [59.4/54.3, 19.4/14.8, 13.2/9.1, 10.0/6.4, 11.2/7.7] = [1.094,1.311,1.451,1.562,1.455], i.e. up to 56% higher, not approximately matched beyond J=1. Therefore the sentences claiming F declines (without qualification) and that F was adjusted to approximately match across panels are contradicted by the table's own last column and ratios.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table C8 is described in Appendix A.11 as showing bias growing with the number of instruments at the same time as the first-stage F-statistic declines, after adjusting the conventional panel so the two panels' F-statistics approximately match. The table does not show either statement cleanly. Median F falls from J=1 to J=25, then rises at J=50 in both panels (SSIV panel: 6.4 to 7.7; conventional panel: 10.0 to 11.2) while median bias rises further (SSIV: 43.2% to 72.1% of a standard deviation; conventional: 57.0% to 80.2%) and rejection rates rise (15.0% to 23.0%; 17.7% to 22.0%). The conventional-to-SSIV median-F ratios are 1.09, 1.31, 1.45, 1.56 and 1.45 for J=1,5,10,25,50, so the panels are approximately matched only at J=1. F above the conventional 10 also coexists with large bias in the table (for example conventional J=10: F=13.2, bias 27.1%, rejection 14.9%). The broad fall in F from J=1 to J=25 is real, so this is a localized misdescription of the last step and of panel comparability, not a reversal of the whole many-weak-instrument pattern.
  - **Anchor (Appendix A.11, Many Weak Instruments discussion of Table C8, `appendix`):**
    > now non-trivial and grows with J, at the same time as the F-statistic declines. However, the level of
  - **Anchor (Appendix A.11, Many Weak Instruments discussion of Table C8, `appendix`):**
    > make the F-statistics approximately match between the two panels. We find that the median bias is
  - **Anchor (Table C8, Panel A (SSIV), median first-stage F row, `table`):**
    > Median first-stage F | 54.3 14.8 9.1 6.4 | 7.7
  - **Anchor (Table C8, Panel B (conventional shock-level IV), median first-stage F row, `table`):**
    > Median first-stage F | 59.4 19.4 13.2 10.0 | 11.2
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified from Table C8 (J=1,5,10,25,50): median first-stage F falls from J=1 to J=25 then rises at J=50 in both panels (Panel A SSIV 6.4 to 7.7; Panel B conventional 10.0 to 11.2) while median bias rises further (Panel A 43.2% to 72.1% of SD; Panel B 57.0% to 80.2%) and rejection rates rise (15.0% to 23.0%; 17.7% to 22.0%). Step changes are Panel A [-39.5,-5.7,-2.7,+1.3] and Panel B [-40.0,-6.2,-3.2,+1.2]. Panel B/Panel A median-F ratios are [1.094,1.311,1.451,1.562,1.455], so after the stated adjustment of the conventional first-stage coefficient the panels are approximately matched only at J=1, not up to 56% apart at J=25. I checked for a defense in Appendix A.11/Section 5.3: the text states the adjustment was made 'in order to make the F-statistics approximately match' and that bias grows 'at the same time as the F-statistic declines', with no qualification of the final-step reversal or of the imperfect matching (smaller simulation counts at high J, 500 at J=25 and 300 at J=50 in the table, are not discussed as explaining it). F above 10 also coexists with large bias in the same table (e.g. Panel B J=10: F=13.2, bias 27.1%, rejection 14.9%). As the ticket itself notes, the broad J=1-to-25 decline is real, so this is a localized but genuine misdescription of the last step and of panel comparability, weakening the clean F-as-rule-of-thumb presentation in C5 at minor tier.
  - **Anchor (Appendix A.11, Many Weak Instruments discussion of Table C8, `appendix`):**
    > now non-trivial and grows with J, at the same time as the F-statistic declines. However, the level of
  - **Anchor (Appendix A.11, Many Weak Instruments discussion of Table C8, `appendix`):**
    > make the F-statistics approximately match between the two panels. We find that the median bias is
  - **Anchor (Table C8, Panel A (SSIV), median first-stage F row, `table`):**
    > Median first-stage F | 54.3 14.8 9.1 6.4 | 7.7
  - **Anchor (Table C8, Panel B (conventional shock-level IV), median first-stage F row, `table`):**
    > Median first-stage F | 59.4 19.4 13.2 10.0 | 11.2
  - **Anchor (Table C8, Panel A (SSIV), median bias row, `table`):**
    > Median bias, % of std. dev. | 0.3% 14.6% 28.3% 43.2% | 72.1%
  - **Anchor (Table C8, Panel B (conventional shock-level IV), median bias row, `table`):**
    > Median bias, % of std. dev. | -0.3% 10.1% 27.1% 57.0% | 80.2%

### [LOW] Section 6.2.4 text misreports Table 4 columns 4 and 6 (`tkt_1ea0a5789480`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the discussion of Table 4, the column without the original regional controls is quoted with a standard error of 0.134, whereas Table 4 reports 0.107 for that column. The column adding production controls is quoted in the text as -0.293 with a standard error of 0.125, whereas Table 4 reports -0.290 with a standard error of 0.129. The text values for that column match a different appendix specification (Table C4, column 2) that combines two sets of controls. The sign and the 5% significance conclusion are unchanged under either set of numbers, and the preferred specification is reported correctly, so this is a localized reporting error rather than a result-changing one.

**Evidence Anchors:**
- **Location:** Section 6.2.4, discussion of Table 4 column 4 (no regional controls) (`text`)
> with a point estimate of -0.314 and an exposure-robust standard error of 0.134
- **Location:** Section 6.2.4, discussion of Table 4 column 6 (production controls) (`text`)
> regression coefficient of -0.293 and an exposure-robust standard error of 0.125
- **Location:** Table 4, coefficient row, columns 1-7 (`table`)
> | Coefficient | -0.596 | -0.489 | -0.267 | -0.314 | -0.310 | -0.290 | -0.432 |
- **Location:** Table 4, standard-error row, columns 1-7 (`table`)
> | Regional controls | (0.114) | (0.100) | (0.099) | (0.107) | (0.134) | (0.129) | (0.205) |
- **Location:** Appendix Table C4, coefficient row, column 2 (`table`)
> | Coefficient | -0.200 | -0.293 | -0.241 | -0.232 |

**Math / Logic Trace:**

Column 4: Table 4 reports -0.314 (0.107), so t = -0.314/0.107 = -2.935 (normal p = 0.0033). The text reports the same point estimate with SE 0.134, giving t = -2.343 (p = 0.0191). The text standard error is 0.027 (25.2%) larger than the table value; 0.134 is the Table 4 standard error printed for column 5. Column 6: Table 4 reports -0.290 (0.129), t = -2.248 (p = 0.0246). The text reports -0.293 (0.125), t = -2.344 (p = 0.0191); those two numbers are exactly the Appendix Table C4 column 2 entries for a different, combined-control specification. Both pairs remain negative and significant at 5%, so the error does not change any conclusion.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the discussion of Table 4, the column without the original regional controls is quoted with a standard error of 0.134, whereas Table 4 reports 0.107 for that column. The column adding production controls is quoted in the text as -0.293 with a standard error of 0.125, whereas Table 4 reports -0.290 with a standard error of 0.129. The text values for that column match a different appendix specification (Table C4, column 2) that combines two sets of controls. The sign and the 5% significance conclusion are unchanged under either set of numbers, and the preferred specification is reported correctly, so this is a localized reporting error rather than a result-changing one.
  - **Anchor (Section 6.2.4, discussion of Table 4 column 4 (no regional controls), `text`):**
    > with a point estimate of -0.314 and an exposure-robust standard error of 0.134
  - **Anchor (Section 6.2.4, discussion of Table 4 column 6 (production controls), `text`):**
    > regression coefficient of -0.293 and an exposure-robust standard error of 0.125
  - **Anchor (Table 4, coefficient row, columns 1-7, `table`):**
    > | Coefficient | -0.596 | -0.489 | -0.267 | -0.314 | -0.310 | -0.290 | -0.432 |
  - **Anchor (Table 4, standard-error row, columns 1-7, `table`):**
    > | Regional controls | (0.114) | (0.100) | (0.099) | (0.107) | (0.134) | (0.129) | (0.205) |
  - **Anchor (Appendix Table C4, coefficient row, column 2, `table`):**
    > | Coefficient | -0.200 | -0.293 | -0.241 | -0.232 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Section 6.2.4, Table 4 and Appendix Table C4, with no correction in the Discussion, footnotes or appendices. Table 4 column 4 is -0.314 (0.107), t=-2.935, whereas the text quotes the same point estimate with standard error 0.134 (t=-2.343); 0.134 is the Table 4 standard error for column 5. Table 4 column 6 is -0.290 (0.129), t=-2.248, whereas the text quotes -0.293 (0.125), t=-2.344, which exactly matches the different combined-control specification in Appendix Table C4 column 2. Both pairs keep the same sign and 5% significance and the preferred column 3 is reported correctly, so this is a genuine but minor, localized reporting error as the ticket states.
  - **Anchor (Section 6.2.4, discussion of Table 4 column 4 (no regional controls), `text`):**
    > with a point estimate of -0.314 and an exposure-robust standard error of 0.134
  - **Anchor (Section 6.2.4, discussion of Table 4 column 6 (production controls), `text`):**
    > regression coefficient of -0.293 and an exposure-robust standard error of 0.125
  - **Anchor (Table 4, coefficient row, columns 1-7, `table`):**
    > | Coefficient | -0.596 | -0.489 | -0.267 | -0.314 | -0.310 | -0.290 | -0.432 |
  - **Anchor (Table 4, standard-error row, columns 1-7, `table`):**
    > | Regional controls | (0.114) | (0.100) | (0.099) | (0.107) | (0.134) | (0.129) | (0.205) |
  - **Anchor (Appendix Table C4, coefficient row, column 2, `table`):**
    > | Coefficient | -0.200 | -0.293 | -0.241 | -0.232 |


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (1)

### [MEDIUM] Stringent Table 4 columns 6-7 and the combined-control check lose 5% significance under null-imposed intervals (`tkt_9bb4ff759d4a`)

- **Verdict:** `DEFENDED`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper presents the later Table 4 columns as showing that the manufacturing-employment result is stable under stricter controls, and describes the appendix combined-control results as stable across specifications. That stability holds for the point estimates, but not for 5% statistical significance under the paper's alternative null-imposed confidence intervals in Appendix Table C2: the production-control column's interval is [-0.699, 0.002] and the industry fixed-effect column's interval is [-1.207, 0.122], both of which include zero, even though their Table 4 standard errors imply t-statistics above 2. The combined-control specification in Appendix Table C4, column 4 (-0.232, standard error 0.122) is also not significant at 5% (t = -1.90). The preferred column 3 interval [-0.568, -0.028] still excludes zero, so the main result survives; the fragility concerns the stricter robustness columns. A footnote also summarizes the null-imposed widening as 30-50%, but column 7 is 65% wider than its normal interval.

**Evidence Anchors:**
- **Location:** Section 6.2.4, summary of Table 4 columns 5-7 (`text`)
> Broadly, these results demonstrate the stability of the SSIV regression coefficient under alternative
- **Location:** Section 6.2.4, summary of Appendix Table C4 (`text`)
> The regression coefficients remain stable across all specifications
- **Location:** Section 6.2.4, footnote on null-imposed confidence intervals (`footnote`)
> more substantially, by 30–50%, although more so on the left end, suggesting that much larger effects are not rejected
- **Location:** Appendix Table C2, null-imposed confidence interval row (lower bounds) (`table`)
> | Confidence interval with | [-1.059, | [-0.832, | [-0.568, | [-0.637, | [-0.705, | [-0.699, | [-1.207, |
- **Location:** Appendix Table C2, null-imposed confidence interval row (upper bounds) (`table`)
> | the null imposed | -0.396] | -0.309] | -0.028] | -0.018] | -0.002] | 0.002] | 0.122] |
- **Location:** Appendix Table C4, coefficient row, column 4 (`table`)
> | Coefficient | -0.200 | -0.293 | -0.241 | -0.232 |
- **Location:** Appendix Table C4, standard-error row, column 4 (`table`)
> lt | (0.093) | (0.125) | (0.115) | (0.122) |

**Math / Logic Trace:**

Normal-interval width = 2 x 1.96 x Table 4 SE. Column 6: null-imposed width = 0.002 - (-0.699) = 0.701 vs normal width 2x1.96x0.129 = 0.506, i.e. 38.6% wider, and the interval includes zero (upper bound 0.002), despite t = -0.290/0.129 = -2.248 in Table 4. Column 7: width = 0.122 - (-1.207) = 1.329 vs normal 2x1.96x0.205 = 0.804, i.e. 65.4% wider (outside the footnoted 30-50% range; using a t critical value near 1.98 for 136 clusters still gives about 64%), and the interval includes zero, despite t = -0.432/0.205 = -2.107. Columns 1-5 null widths are 33-48% wider and exclude zero. Appendix Table C4 column 4: t = -0.232/0.122 = -1.902, normal p = 0.057, not significant at 5%. Preferred specification (Table 4 column 3) null interval [-0.568, -0.028] excludes zero, so this weakens only the stringent-control robustness claim, not the headline column-3 estimate.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper presents the later Table 4 columns as showing that the manufacturing-employment result is stable under stricter controls, and describes the appendix combined-control results as stable across specifications. That stability holds for the point estimates, but not for 5% statistical significance under the paper's alternative null-imposed confidence intervals in Appendix Table C2: the production-control column's interval is [-0.699, 0.002] and the industry fixed-effect column's interval is [-1.207, 0.122], both of which include zero, even though their Table 4 standard errors imply t-statistics above 2. The combined-control specification in Appendix Table C4, column 4 (-0.232, standard error 0.122) is also not significant at 5% (t = -1.90). The preferred column 3 interval [-0.568, -0.028] still excludes zero, so the main result survives; the fragility concerns the stricter robustness columns. A footnote also summarizes the null-imposed widening as 30-50%, but column 7 is 65% wider than its normal interval.
  - **Anchor (Section 6.2.4, summary of Table 4 columns 5-7, `text`):**
    > Broadly, these results demonstrate the stability of the SSIV regression coefficient under alternative
  - **Anchor (Section 6.2.4, summary of Appendix Table C4, `text`):**
    > The regression coefficients remain stable across all specifications
  - **Anchor (Section 6.2.4, footnote on null-imposed confidence intervals, `footnote`):**
    > more substantially, by 30–50%, although more so on the left end, suggesting that much larger effects are not rejected
  - **Anchor (Appendix Table C2, null-imposed confidence interval row (lower bounds), `table`):**
    > | Confidence interval with | [-1.059, | [-0.832, | [-0.568, | [-0.637, | [-0.705, | [-0.699, | [-1.207, |
  - **Anchor (Appendix Table C2, null-imposed confidence interval row (upper bounds), `table`):**
    > | the null imposed | -0.396] | -0.309] | -0.028] | -0.018] | -0.002] | 0.002] | 0.122] |
  - **Anchor (Appendix Table C4, coefficient row, column 4, `table`):**
    > | Coefficient | -0.200 | -0.293 | -0.241 | -0.232 |
  - **Anchor (Appendix Table C4, standard-error row, column 4, `table`):**
    > lt | (0.093) | (0.125) | (0.115) | (0.122) |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** The interval arithmetic is correct (Table C2 column 6 ends at 0.002 and column 7 at 0.122; Appendix Table C4 column 4 gives t=-1.90), but the ticket as a major non-significant-spin flaw is overstated and already addressed. The verbatim claims are about stability of the regression coefficient, not about significance under the null-imposed procedure: the text says the results demonstrate stability of the SSIV regression coefficient and that regression coefficients remain stable. The only main-text significance claim is for preferred Table 4 column 3, whose null-imposed interval [-0.568, -0.028] still excludes zero. The authors publish the null-imposed intervals in Appendix Table C2 and in footnote 47 warn that imposing the null widens the interval and that much larger effects are not rejected, describing null-imposed intervals only as an alternative that may have better finite-sample properties. Their primary exposure-robust standard errors are presented as asymptotically valid (Proposition 5) and the appendix states their Monte-Carlo coverage was satisfactory. Applying the alternative interval as the sole arbiter therefore contradicts the authors' stated primary inference rather than exposing a hidden contradiction in their wording. The footnote's 30-50% widening summary does understate column 7 (about 65% wider than 2x1.96x0.205), but that minor summary slip does not sustain the ticket's major spin characterization.
  - **Anchor (Section 6.2.4, summary of Table 4 columns 5-7, `text`):**
    > Broadly, these results demonstrate the stability of the SSIV regression coefficient under alternative
  - **Anchor (Section 6.2.4, summary of Appendix Table C4, `text`):**
    > The regression coefficients remain stable across all specifications
  - **Anchor (Section 6.2.4, footnote 47 on null-imposed confidence intervals, `footnote`):**
    > more substantially, by 30–50%, although more so on the left end, suggesting that much larger effects are not rejected
  - **Anchor (Appendix Table C2, null-imposed confidence interval row (lower bounds), `table`):**
    > | Confidence interval with | [-1.059, | [-0.832, | [-0.568, | [-0.637, | [-0.705, | [-0.699, | [-1.207, |
  - **Anchor (Appendix Table C2, null-imposed confidence interval row (upper bounds), `table`):**
    > | the null imposed | -0.396] | -0.309] | -0.028] | -0.018] | -0.002] | 0.002] | 0.122] |
  - **Anchor (Section 6.2.4, footnote 47 on null-imposed confidence intervals, `footnote`):**
    > which may have better finite-sample properties
  - **Anchor (Appendix B discussion of finite-sample coverage, `appendix`):**
    > conventional exposure-robust confidence intervals to be satisfactory
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `DEFENDED`
  - **Rationale:** DEFENDED in narrowed form. I accept the meta-reviewer's reading that the two quoted passages speak only of coefficient stability, and that the preferred third column survives even the wider interval; this response does not repeat the original major-spin framing. What survives the challenge is the narrower factual core the meta-review itself concedes arithmetically. First, the defence that null-imposed intervals are merely an external alternative contradicts passages not cited in Round 2: Appendix B.2 describes that procedure as having superior finite-sample performance and better coverage with few shocks, and the Rotemberg-weight discussion warns that high-leverage residuals biased toward zero produce too small standard errors, an issue addressed by computing intervals with the null imposed. Second, the satisfactory-coverage Monte Carlo invoked against the ticket is benchmarked on the column-3 specification, so it does not settle finite-sample behaviour for the production-control and industry-fixed-effect columns, where the first-stage F falls from 123.6 to 63.3 and 27.6. Third, the combined-control column in Table C4 fails at 5% even on its primary standard error, and the new calculation below shows the seventh column's widening remains above 60% using a t(135) critical value (136 SIC3 groups) rather than 1.96, so the footnoted 30-50% range is not a rounding artefact. Withdrawing would therefore erase conceded interval, combined-control and footnote-range errors; the ticket is defended only as that narrowed robustness-significance flaw, with column 3 explicitly excepted.
  - **Anchor (Section 6.2.4, footnote 47 on null-imposed confidence intervals, `footnote`):**
    > more substantially, by 30–50%, although more so on the left end, suggesting that much larger effects are not rejected
  - **Anchor (Appendix Table C2, null-imposed confidence interval row (lower bounds), `table`):**
    > | Confidence interval with | [-1.059, | [-0.832, | [-0.568, | [-0.637, | [-0.705, | [-0.699, | [-1.207, |
  - **Anchor (Appendix Table C2, null-imposed confidence interval row (upper bounds), `table`):**
    > | the null imposed | -0.396] | -0.309] | -0.028] | -0.018] | -0.002] | 0.002] | 0.122] |
  - **Anchor (Appendix Table C4, coefficient row, column 4, `table`):**
    > | Coefficient | -0.200 | -0.293 | -0.241 | -0.232 |
  - **Anchor (Appendix Table C4, standard-error row, column 4, `table`):**
    > lt | (0.093) | (0.125) | (0.115) | (0.122) |
  - **Anchor (Appendix B.2, Null-Imposed Inference Procedure, `appendix`):**
    > implementation for the alternative inference procedure that may have superior finite-sample performance
  - **Anchor (Appendix B.2, Null-Imposed Inference Procedure, `appendix`):**
    > can generate confidence intervals with better coverage in situations with few shocks
  - **Anchor (Appendix A, discussion of skewed Rotemberg weights and high-leverage shocks, `appendix`):**
    > which may lead to underestimation of the residual variance and too small standard errors
  - **Anchor (Appendix A, discussion of skewed Rotemberg weights and high-leverage shocks, `appendix`):**
    > This issue can be addressed, for instance, by computing confidence intervals with the null imposed
  - **Anchor (Appendix A.11, Monte-Carlo simulation design, `appendix`):**
    > We base our benchmark data-generating process for SSIV on the specification in column 3 of Table 4.
  - **Verification Command (`analysis`):** `python3 -c '
import math

# Hardcoded from the paper: Table 4 / Table C2 (cols 1-7), Table C4 col.4, Table 4 F-stats.
# ses col.4 is 0.107 in Table 4/Table C2 (body text 6.2.4 prints 0.134 for col.4; table value used here).
coefs = [-0.596, -0.489, -0.267, -0.314, -0.310, -0.290, -0.432]
ses = [0.114, 0.100, 0.099, 0.107, 0.134, 0.129, 0.205]
null_ci = [(-1.059, -0.396), (-0.832, -0.309), (-0.568, -0.028),
           (-0.637, -0.018), (-0.705, -0.002), (-0.699, 0.002),
           (-1.207, 0.122)]
fstats = [185.6, 166.7, 123.6, 272.4, 64.6, 63.3, 27.6]
crit_n = 1.96
crit_t = 1.978  # approx t(0.975, 135) for 136 SIC3 groups; sensitivity check only

for i in (3, 6, 7):
    lo, hi = null_ci[i - 1]
    w_null = hi - lo
    for name, crit in (("normal", crit_n), ("t135", crit_t)):
        w_norm = 2 * crit * ses[i - 1]
        pct = (w_null / w_norm - 1) * 100
        print(f"col{i} {name}: null width {w_null:.3f}, normal width {w_norm:.3f}, {pct:.1f}% wider, includes zero: {lo <= 0 <= hi}")
    print(f"col{i} t-stat (Table 4 SE): {coefs[i-1]/ses[i-1]:.3f}, F-stat: {fstats[i-1]}")

t_c4 = -0.232 / 0.122
p_c4 = math.erfc(abs(t_c4) / math.sqrt(2))
print(f"Table C4 col4: t={t_c4:.3f}, two-sided normal p={p_c4:.4f}, |t| below 1.96 and below t135 crit 1.978: {abs(t_c4) < crit_t}")

assert null_ci[5][1] == 0.002 and null_ci[5][0] <= 0 <= null_ci[5][1], "col6 null CI must include zero"
assert null_ci[6][1] == 0.122 and null_ci[6][0] <= 0 <= null_ci[6][1], "col7 null CI must include zero"
assert null_ci[2][1] == -0.028 < 0, "col3 null CI must exclude zero (preferred spec survives)"
w7 = null_ci[6][1] - null_ci[6][0]
assert (w7 / (2 * crit_n * ses[6]) - 1) * 100 > 60, "col7 widening >60% under normal crit"
assert (w7 / (2 * crit_t * ses[6]) - 1) * 100 > 60, "col7 widening >60% under t135 crit"
assert abs(t_c4) < crit_n and p_c4 > 0.05, "C4 col4 not significant at 5%"
assert fstats[6] < fstats[2], "col7 F below col3 F"
print("ALL CHECKS PASS: cols6-7 include zero under null-imposed CIs; col3 excludes zero; col7 widening exceeds 50% under both critical values; Table C4 col4 t=-1.902 p=0.057 not significant at 5%.")
'` (exit `0` — cols6-7 null-imposed CIs include zero (upper bounds 0.002, 0.122) though Table 4 t=-2.248/-2.107; col3 CI [-0.568,-0.028] excludes zero; col7 widening 65.4% (normal crit 1.96) / 63.9% (t135 crit 1.978), both above 50%; Table C4 col4 t=-1.902, normal p=0.0572 > 0.05; col7 F=27.6 below col3 F=123.6. ALL CHECKS PASS.)


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
