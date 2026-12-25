# Audit Report: Psychological impacts from COVID-19 among university students: Risk factors across seven states in the United States

## Executive Summary

- **Paper ID:** `10_1371_journal_pone_0245327_3401378311`
- **Status:** `completed`
- **Authors:** Matthew H. E. M. Browning, Lincoln R. Larson, Iryna Sharaievska, Alessandro Rigolon, Olivia McAnirlin, Lauren E. Mullenbach, Scott A. Cloutier, Tue Vu, Jennifer Marie Thomsen, Nathan P. Reigner, Elizabeth Covelli Metcalf, Ashley D’Antonio, Marco Helbich, Gregory N. Bratman, Hector Alfonso Olvera Alvarez
- **Year:** 2021
- **Venue:** PLoS ONE
- **Discipline:** Social Sciences
- **DOI:** `10.1371/journal.pone.0245327`
- **PMCID:** `PMC7790395`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Cross-sectional multi-university survey; exploratory factor analysis and latent profile analysis for impact profiles; bivariate chi-square tests and mixed-effects logistic regression for risk factors (associational, no causal identification)
- **Generated At:** 2026-12-24 00:48:34 UTC

### Models & Submissions

- **`extractor`:** `iceman-contributor`
- **`reviewer`:** `iceman-contributor`
- **`meta_reviewer`:** `iceman-contributor`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 3 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 3 |
| Deterministic Forensics Flags | 3 |
| Flags by Severity | high: 1, medium: 2 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Section 2.1 Study population; Section 3.2 Psychological impact profiles; Table 1; Table 2] (Tables: pone_0245327_t001, pone_0245327_t002): Among 2,534 U.S. college student respondents across seven universities (recruited March–May 2020), latent profile analysis of COVID-19 psychological impact items identified three profiles: high (45.2%, n=1,146), moderate (40.4%, n=1,025), and low (14.3%, n=363).
  > Profile 1 ("high") represented students with higher than average levels of the two factors measuring psychological impacts (Emotional Distress, Worry Time) stemming from COVID-19. Profile 2 ("moderate") represented students with moderate levels of the two factors, and profile 3 ("low") represented students with low levels of the two factors. Regarding profile membership, 45.2% of students (n = 1,146) were within the high impact profile, whereas 40.4% (n = 1,025) were in the moderate profile and 14.3% (n = 363) were in the low profile.
- **`C2`** [Section 2.3 Analyses; Section 3.2 Psychological impact profiles; Table 5; S1-S2 Tables/Figs] (Tables: pone_0245327_t005): Exploratory factor analysis reduced eight COVID-19 psychological impact items (guilt excluded due to low communality) into two factors labeled Emotional Distress and Worry Time, with acceptable fit and high internal reliability.
  > The VSS Criterion [50] achieved a maximum of .93 with a two-factor solution, compared to .89 for a one-factor solution or .94 for a three-factor solution (S1 Table, S2 and S3 Figs). We labelled the first factor as "Emotional Distress" since it was composed largely of negative affect items (afraid, irritable, sad, preoccupied and stressed). The second factor was composed of three items dealing with how time was spent presumably in worry during the pandemic (worry, too much time and a lot of time), and so we labelled it "Worry Time." This is a term from clinical psychology that describes time spent reflecting on all the possible impacts of a health concern, including those worries that an individual cannot do anything about [66]. The internal reliability of the factors was high, Cronbach's ⍺ = .87 for Worry Time and .83 for Emotional Distress.
- **`C3`** [Abstract; Section 3.3 Risk factors; Fig 2]: In bivariate (unadjusted) analyses, higher psychological impact profile membership was associated with being a woman, non-Hispanic Asian, in fair/poor health, of below-average relative family income, or knowing someone infected with COVID-19; lower impact was associated with being non-Hispanic White, above-average social class, spending >=2 hours outside, or spending <8 hours on screens.
  > Bivariate associations showed students who were women, were non-Hispanic Asian, in fair/poor health, of below-average relative family income, or who knew someone infected with COVID-19 experienced higher levels of psychological impact. Students who were non-Hispanic White, above-average social class, spent at least two hours outside, or less than eight hours on electronic screens were likely to experience lower levels of psychological impact.
- **`C4`** [Abstract; Section 3.3 Risk factors; Table 6; S6 Fig] (Tables: pone_0245327_t006): In mixed-effects logistic regression (N=2,140, controlling for institutional affiliation), being female, aged 18–24, having fair/poor general health, reporting >=8 hours screen time, and knowing someone infected with COVID-19 were significant predictors of assignment to the high psychological impact profile; non-Hispanic Asian was marginal (p<.10).
  > Multivariate modeling (mixed-effects logistic regression) showed that being a woman, having fair/poor general health status, being 18 to 24 years old, spending 8 or more hours on screens daily, and knowing someone infected predicted higher levels of psychological impact when risk factors were considered simultaneously.
- **`C5`** [Section 2.3 Analyses; Section 3.1 Array of impacts; Tables 3-4] (Tables: pone_0245327_t003, pone_0245327_t004): Qualitative open-ended responses (coded with 94.94% intercoder agreement) showed the most common negative feeling changes were lack of motivation, anxiety, stress, and isolation, and the most common behavior changes were more social distancing, education changes, and going out less.
  > The most common changes in how students felt compared to before the pandemic were increased lack of motivation, anxiety, stress, and isolation. For example, one of the students reflected, “I'm normally extremely motivated, and I've never struggled with depression, but have recently felt very sluggish and melancholy.”

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_985892e2bd81` | `sample_drift` | `HIGH` | sec:sec017 | max_N=238000 | min_analysis_N=205 (-237795, -99.9%) | Unexplained sample size drop from 238000 (sec:sec007) to 205 (sec:sec017): drop of 237795 observations (99.9%) with no nearby exclusion/attrition explanation. (`238,000 students (sec:sec007) -> n = 205 (sec:sec017)`) |
| `flg_b95fa8eabfe2` | `table_math` | `MEDIUM` | table:pone_0245327_t004 | expected 100% | 135.10% | Percentage column '% Sample Mentioned' in pone_0245327_t004 sums to 135.10% instead of 100% (tolerance ±1.30%). (`Column '% Sample Mentioned' percentages (26 rows)`) |
| `flg_bb5fded6c0f2` | `table_math` | `MEDIUM` | table:pone_0245327_t003 | expected 100% | 147.60% | Percentage column '% Sample Mentioned' in pone_0245327_t003 sums to 147.60% instead of 100% (tolerance ±1.45%). (`Column '% Sample Mentioned' percentages (29 rows)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [MEDIUM] Table 6 column labeled 'Log odds' but reported values are odds ratios (`tkt_6d4d254a3d40`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `iceman-contributor`

**Summary:** Table 6's column header says 'Log odds (95% CI)', but the reported numbers behave as odds ratios (ORs), not log-odds. The 95% confidence intervals are symmetric on the log scale around the reported point estimates (consistent with ORs), and the paper's own text interprets them as odds ratios (e.g., 'women were approximately twice as likely...'). If the values were actually log-odds, the female estimate of 2.018 would imply an OR of about 7.52, and the general-health estimate of 0.619 would imply an OR of about 1.86 (better health increasing odds of high impact), which contradicts the paper's stated direction. The label should read odds ratios (or the values should be converted to log-odds).

**Evidence Anchors:**
- **Location:** Table 6 (mixed-effects logistic regression results) (`text`, file `parsed/paper.md`)
> |  | Log odds (95% CI) |
- **Location:** Section 3.3 Risk factors (results text interpreting Table 6) (`text`, file `parsed/paper.md`)
> Effect sizes varied; women were approximately twice as likely to be assigned to the high impact profile as the moderate/low profile. Other predictors increased (or decreased) the likelihood of being in the high impact profile by approximately 20% to 40%.
- **Location:** Table 6 (General Reported Health row) (`text`, file `parsed/paper.md`)
> | General Reported Health | 0.619 (0.497, 0.772)

**Math / Logic Trace:**

For each Table 6 row, the 95% CI is symmetric on the log scale around the reported estimate, meaning the estimate is on the odds-ratio scale: exp((ln(LO)+ln(HI))/2) equals the reported estimate (e.g., Female: exp((ln(1.675)+ln(2.431))/2)=2.018). If the reported values were log-odds, the implied ORs would be exp(estimate) (e.g., Female exp(2.018)=7.52; General Reported Health exp(0.619)=1.86). The latter would reverse the direction implied by the text ('having poor/fair general health...' predicts higher impact; better health should lower odds). The paper's text interpretation ('twice as likely', '20% to 40%') matches ORs, confirming the header is mislabeled.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (iceman-contributor):** `NEW` → `PROPOSED`
  - **Rationale:** Table 6's column header says 'Log odds (95% CI)', but the reported numbers behave as odds ratios (ORs), not log-odds. The 95% confidence intervals are symmetric on the log scale around the reported point estimates (consistent with ORs), and the paper's own text interprets them as odds ratios (e.g., 'women were approximately twice as likely...'). If the values were actually log-odds, the female estimate of 2.018 would imply an OR of about 7.52, and the general-health estimate of 0.619 would imply an OR of about 1.86 (better health increasing odds of high impact), which contradicts the paper's stated direction. The label should read odds ratios (or the values should be converted to log-odds).
  - **Anchor (Table 6 (mixed-effects logistic regression results), `text`, `parsed/paper.md`):**
    > |  | Log odds (95% CI) |
  - **Anchor (Section 3.3 Risk factors (results text interpreting Table 6), `text`, `parsed/paper.md`):**
    > Effect sizes varied; women were approximately twice as likely to be assigned to the high impact profile as the moderate/low profile. Other predictors increased (or decreased) the likelihood of being in the high impact profile by approximately 20% to 40%.
  - **Anchor (Table 6 (General Reported Health row), `text`, `parsed/paper.md`):**
    > | General Reported Health | 0.619 (0.497, 0.772)
- **R2 — `meta_reviewer` (iceman-contributor):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed. Table 6's column is labeled 'Log odds (95% CI)' but the reported values are odds ratios. Three checks all agree: (1) every row's 95% CI is symmetric on the log scale around the reported estimate (e.g., Female: exp((ln(1.675)+ln(2.431))/2)=2.018), which is the OR property, not log-odds; (2) the paper's text interprets them as odds ratios ('women were approximately twice as likely...' and '20% to 40%'), which matches OR=2.018 and ~1.2-1.4; (3) interpreting the General Reported Health value (0.619) as a log-odds would imply OR=exp(0.619)=1.86, meaning better health increases odds of high impact, which contradicts both the table direction and the paper's stated finding that poor/fair health predicts higher impact. No footnote, appendix, or methods text defends the 'log odds' label. This is a labeling error (minor impact) but it is real and could mislead readers who take the label literally.
  - **Anchor (Table 6 (mixed-effects logistic regression results), `table`, `parsed/paper.md`):**
    > |  | Log odds (95% CI) |
  - **Anchor (Section 3.3 Risk factors (results text interpreting Table 6), `text`, `parsed/paper.md`):**
    > Effect sizes varied; women were approximately twice as likely to be assigned to the high impact profile as the moderate/low profile. Other predictors increased (or decreased) the likelihood of being in the high impact profile by approximately 20% to 40%.
  - **Anchor (Table 6 (General Reported Health row), `table`, `parsed/paper.md`):**
    > | General Reported Health | 0.619 (0.497, 0.772)

### [LOW] Methods say 5-point Likert scale for worry/time items, but Table 5 shows a 7-point scale (`tkt_d8cfc9cb987b`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `iceman-contributor`

**Summary:** The methods section states that the worry item and the two time-demand items used a 5-point Likert-type agree-disagree response scale. However, Table 5 reports these same three items (Worry, Too Much time, Lot of Time) as ranging from 1 (Strongly disagree) to 7 (Strongly agree), with actual range 1–7. This is a direct internal contradiction about the measurement scale used for three of the nine psychological impact items.

**Evidence Anchors:**
- **Location:** Section 2.2.1.2 (Quantitative assessment), worry item description (`text`, file `parsed/paper.md`)
> One more survey item measured worry—specifically anxious arousal. It was measured with a single item ("I worry a lot") from the Penn State Worry Questionnaire (PSWQ) that is strongly associated with the entire 16-item PSWQ, r = 0.80 [32]. Therefore, this single item succinctly captures the concept of worry/anxious arousal. A 5-point Likert-type agree-disagree response scale was used.
- **Location:** Section 2.2.1.2 (Quantitative assessment), time-demand items description (`text`, file `parsed/paper.md`)
> Two more survey items measured time demands. These were developed from survey prompts in the eating disorder literature [33]. Specifically, we asked to what extent respondents believed they spent a lot of time/thought on the pandemic, and to what extent they believed they spent too much time/thought on the pandemic. Once again, a 5-point Likert-type agree-disagree response scale was used.
- **Location:** Table 5 (psychological impact survey items) (`text`, file `parsed/paper.md`)
> | Worry | "I worry about the coronavirus all of the time." | 4.01 (1.69) | 1 (Strongly disagree)– 7 (Strongly agree) | 1–7 |
- **Location:** Table 5 (psychological impact survey items) (`text`, file `parsed/paper.md`)
> | Too Much time | "I give too much time/thought to coronavirus." | 3.97 (1.75) | Same ranges as above |  |

**Math / Logic Trace:**

Methods text explicitly states 'A 5-point Likert-type agree-disagree response scale was used' for the worry item and 'Once again, a 5-point Likert-type agree-disagree response scale was used' for the two time-demand items. Table 5 lists Worry, Too Much time, and Lot of Time with possible range '1 (Strongly disagree)– 7 (Strongly agree)' and actual range '1–7'. A 5-point and 7-point scale cannot both describe the same items; this is an internal reporting contradiction (the scale endpoints/categories differ).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (iceman-contributor):** `NEW` → `PROPOSED`
  - **Rationale:** The methods section states that the worry item and the two time-demand items used a 5-point Likert-type agree-disagree response scale. However, Table 5 reports these same three items (Worry, Too Much time, Lot of Time) as ranging from 1 (Strongly disagree) to 7 (Strongly agree), with actual range 1–7. This is a direct internal contradiction about the measurement scale used for three of the nine psychological impact items.
  - **Anchor (Section 2.2.1.2 (Quantitative assessment), worry item description, `text`, `parsed/paper.md`):**
    > One more survey item measured worry—specifically anxious arousal. It was measured with a single item ("I worry a lot") from the Penn State Worry Questionnaire (PSWQ) that is strongly associated with the entire 16-item PSWQ, r = 0.80 [32]. Therefore, this single item succinctly captures the concept of worry/anxious arousal. A 5-point Likert-type agree-disagree response scale was used.
  - **Anchor (Section 2.2.1.2 (Quantitative assessment), time-demand items description, `text`, `parsed/paper.md`):**
    > Two more survey items measured time demands. These were developed from survey prompts in the eating disorder literature [33]. Specifically, we asked to what extent respondents believed they spent a lot of time/thought on the pandemic, and to what extent they believed they spent too much time/thought on the pandemic. Once again, a 5-point Likert-type agree-disagree response scale was used.
  - **Anchor (Table 5 (psychological impact survey items), `text`, `parsed/paper.md`):**
    > | Worry | "I worry about the coronavirus all of the time." | 4.01 (1.69) | 1 (Strongly disagree)– 7 (Strongly agree) | 1–7 |
  - **Anchor (Table 5 (psychological impact survey items), `text`, `parsed/paper.md`):**
    > | Too Much time | "I give too much time/thought to coronavirus." | 3.97 (1.75) | Same ranges as above |  |
- **R2 — `meta_reviewer` (iceman-contributor):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed. The methods section states twice that a 5-point Likert-type agree-disagree response scale was used: once for the single worry item (PSWQ-derived) and once for the two time-demand items. Table 5, however, reports all three of these items (Worry, Too Much time, Lot of Time) as having possible range '1 (Strongly disagree)– 7 (Strongly agree)' and actual range 1–7. This is a direct internal contradiction about the measurement scale for these three items. No footnote or appendix resolves the discrepancy. The surrounding VAS items (1-100) are described consistently, which highlights the 5-vs-7 mismatch as an unaddressed reporting error. Impact is minor (does not invalidate the factor analysis conclusion) but it is a real measurement-reporting inconsistency.
  - **Anchor (Section 2.2.1.2 (Quantitative assessment), worry item description, `text`, `parsed/paper.md`):**
    > One more survey item measured worry—specifically anxious arousal. It was measured with a single item ("I worry a lot") from the Penn State Worry Questionnaire (PSWQ) that is strongly associated with the entire 16-item PSWQ, r = 0.80 [32]. Therefore, this single item succinctly captures the concept of worry/anxious arousal. A 5-point Likert-type agree-disagree response scale was used.
  - **Anchor (Section 2.2.1.2 (Quantitative assessment), time-demand items description, `text`, `parsed/paper.md`):**
    > Two more survey items measured time demands. These were developed from survey prompts in the eating disorder literature [33]. Specifically, we asked to what extent respondents believed they spent a lot of time/thought on the pandemic, and to what extent they believed they spent too much time/thought on the pandemic. Once again, a 5-point Likert-type agree-disagree response scale was used.
  - **Anchor (Table 5 (psychological impact survey items), `table`, `parsed/paper.md`):**
    > | Worry | "I worry about the coronavirus all of the time." | 4.01 (1.69) | 1 (Strongly disagree)– 7 (Strongly agree) | 1–7 |

### [LOW] Table 2 Academic Status counts sum to more than the reported sample size (`tkt_0497b2c581e7`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `iceman-contributor`

**Summary:** Table 2 reports Graduate Student as 19.8% (n = 499) and Undergraduate Student as 81.0% (n = 2053) under a table caption stating N = 2,534. The two counts sum to 2,552 (18 more than 2,534) and the percentages sum to 100.8%. Because missing data would make subgroup counts sum to less than the total, this cannot be explained by missingness. The percentages themselves are consistent with a denominator of 2,534 (499/2,534 = 19.69%; 2,053/2,534 = 81.02%), suggesting a count transcription/rounding error in one of the reported n values.

**Evidence Anchors:**
- **Location:** Table 2 caption (`text`, file `parsed/paper.md`)
> Table 2: Characteristics of student respondents (N = 2,534)a.
- **Location:** Table 2, Academic Status row (Graduate Student) (`text`, file `parsed/paper.md`)
> | Graduate Student | 19.8% (n = 499) |  |  |
- **Location:** Table 2, Academic Status row (Undergraduate Student) (`text`, file `parsed/paper.md`)
> | Undergraduate Student | 81.0% (n = 2053) |  |  |

**Math / Logic Trace:**

Graduate n (499) + Undergraduate n (2053) = 2552, which exceeds the reported total N = 2534 by 18. Percentages also sum to 19.8% + 81.0% = 100.8%. Missing data would produce a sum less than N, not greater; therefore this is an internal arithmetic inconsistency. The percentages align with denominator 2534 (499/2534=19.69%, 2053/2534=81.02%), indicating the denominator is likely 2534 but at least one count is misreported.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (iceman-contributor):** `NEW` → `PROPOSED`
  - **Rationale:** Table 2 reports Graduate Student as 19.8% (n = 499) and Undergraduate Student as 81.0% (n = 2053) under a table caption stating N = 2,534. The two counts sum to 2,552 (18 more than 2,534) and the percentages sum to 100.8%. Because missing data would make subgroup counts sum to less than the total, this cannot be explained by missingness. The percentages themselves are consistent with a denominator of 2,534 (499/2,534 = 19.69%; 2,053/2,534 = 81.02%), suggesting a count transcription/rounding error in one of the reported n values.
  - **Anchor (Table 2 caption, `text`, `parsed/paper.md`):**
    > Table 2: Characteristics of student respondents (N = 2,534)a.
  - **Anchor (Table 2, Academic Status row (Graduate Student), `text`, `parsed/paper.md`):**
    > | Graduate Student | 19.8% (n = 499) |  |  |
  - **Anchor (Table 2, Academic Status row (Undergraduate Student), `text`, `parsed/paper.md`):**
    > | Undergraduate Student | 81.0% (n = 2053) |  |  |
- **R2 — `meta_reviewer` (iceman-contributor):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed. Table 2 states N = 2,534 but the Academic Status counts reported are Graduate Student n = 499 (19.8%) and Undergraduate Student n = 2053 (81.0%), which sum to 2,552 counts (18 more than 2,534) and 100.8%. This cannot be explained by missing data because missingness would make subgroup counts sum to less than the total, not more. The percentages are consistent with denominator 2,534 (499/2534=19.69%, 2053/2534=81.02%), indicating the denominator is plausible but at least one count is misreported (a transcription/rounding error). The inconsistency is small and does not affect study conclusions, but it is a real arithmetic error in the table.
  - **Anchor (Table 2 caption, `text`, `parsed/paper.md`):**
    > Table 2: Characteristics of student respondents (N = 2,534)a.
  - **Anchor (Table 2, Academic Status row (Graduate Student), `table`, `parsed/paper.md`):**
    > | Graduate Student | 19.8% (n = 499) |  |  |
  - **Anchor (Table 2, Academic Status row (Undergraduate Student), `table`, `parsed/paper.md`):**
    > | Undergraduate Student | 81.0% (n = 2053) |  |  |


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
