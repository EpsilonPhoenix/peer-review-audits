# Audit Report: Academic Stress and Mental Well-Being in College Students: Correlations, Affected Groups, and COVID-19

## Executive Summary

- **Paper ID:** `10_3389_fpsyg_2022_886344_2da22e9c4a`
- **Status:** `completed`
- **Authors:** Georgia Barbayannis, Mahindra Bandari, Xiang Zheng, Humberto Baquerizo, Keith W. Pecor, Xue Ming
- **Year:** 2022
- **Venue:** Frontiers in Psychology
- **Discipline:** Social Sciences
- **DOI:** `10.3389/fpsyg.2022.886344`
- **PMCID:** `PMC9169886`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Cross-sectional online survey (Prolific convenience sample, N=843 full-time US college students aged 18-30, October 2021) with Pearson correlation between PAS and SWEMWBS, main-effects MANOVA for gender/race-ethnicity/year of study, Tukey post-hoc tests, and chi-square tests for COVID-19 stress response; no causal identification strategy
- **Generated At:** 2026-12-18 02:23:38 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 4 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 4 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract and Results (Figure 1)]: Higher perceived academic stress is associated with worse mental well-being across all respondents (PAS higher scores mean lower stress, so PAS and SWEMWBS are positively correlated).
  > significantly correlated (r = 0.53, p < 0.001; Figure 1), indicating
- **`C2`** [Abstract, Results and Discussion (Figure 2, Table 2)] (Tables: Table 2): Gender differences: non-binary students report the highest academic stress and lowest mental well-being, men the opposite (lowest stress/highest well-being), and women are intermediate on well-being; women and non-binary students report higher academic stress than men.
  > higher academic stress than men, as indicated by PAS scores. The same pattern held
- **`C3`** [Results and Discussion (Figure 4, Table 2)] (Tables: Table 2, Table 1): Year-of-study differences: second-year students report the most academic-related distress / highest academic stress (lowest PAS, since higher PAS = lower stress) and lowest psychological well-being, while first-year students have the highest PAS (lowest stress); third- and fourth-years are intermediate.
  > the most academic-related distress and lowest psychological
- **`C4`** [Results (Figure 3, Table 2) and Discussion] (Tables: Table 2, Table 1): Race/ethnicity: although the omnibus MANOVA for race/ethnicity is statistically significant, there are no pairwise differences in academic stress levels or mental well-being among racial/ethnic groups.
  > differences in academic stress levels or mental well-being among
- **`C5`** [Abstract, Results and Discussion (Table 3)] (Tables: Table 3, Table 1): COVID-19 stress response: 80.4% report increased stress due to COVID-19; men are less likely than women/non-binary students to report increased stress, racial/ethnic groups respond similarly, and first-year students are less likely than other cohorts to report increased stress.
  > increased stress from COVID-19 (χ2 = 9.38, df = 3, p < 0.03).

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 4)

### [HIGH] Gender claims exceed the paper's own pairwise tests (`tkt_97841579dc05`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The abstract and discussion present non-binary students as having the lowest well-being and highest academic stress compared with gender-conforming students, and state that women and non-binary students reported higher academic stress than men on the PAS. The paper's own follow-up results are narrower: for SWEMWBS by gender women were intermediate and not significantly different from either men or non-binary students, Figure 2 letters (shown for SWEMWBS only) separate only men from non-binary students (Female AB, Male A, Nonbinary B), and the text states there were only two significant Tukey instances in total. So non-binary versus women on well-being is not established, women versus men on well-being is not established, and no PAS gender pair is among the significant instances. The descriptive ordering of group averages is presented as an established pattern against all comparison groups.

**Evidence Anchors:**
- **Location:** Abstract (`text`)
> SWEMWBS scores revealed the lowest mental health and
- **Location:** Abstract (`text`)
> highest academic stress in non-binary individuals, and the opposite trend was observed
- **Location:** Abstract (`text`)
> higher academic stress than men, as indicated by PAS scores. The same pattern held
- **Location:** Discussion, paragraph on gender effects (`text`)
> non-binary students, in comparison to gender-conforming students,
- **Location:** Discussion, paragraph on gender effects (`text`)
> reported the highest stress levels and worst psychological well-being. Although there is a paucity of research examining the
- **Location:** Results, Tukey post-hoc paragraph (`text`)
> between men (high) and non-binary individuals (low) and not
- **Location:** Results, Tukey post-hoc paragraph (`text`)
> significantly different from either group (Figure 2). Second-year
- **Location:** Figure 2 caption (`text`)
> Different letters for SWEMWBS scores indicate different statistical groupings
- **Location:** Results, Tukey post-hoc paragraph (`text`)
> there were only two instances in which Tukey’s post-hoc

**Math / Logic Trace:**

1) Figure 2 letter rule (caption: different letters = different groupings at p<0.05, letters for SWEMWBS only): Female=AB, Male=A, Nonbinary=B. Shared letters mean not significant, so Female-Male share A (not significant) and Female-Nonbinary share B (not significant); only Male-Nonbinary are disjoint (significant). 2) Results text confirms women were not significantly different from either group on SWEMWBS. 3) Because Figure 2 shows no PAS letters and the text caps the total at only two significant Tukey instances (the other being the PAS year contrast in Figure 4), no PAS gender pairwise difference is reported significant, contradicting the abstract sentence that women and non-binary students reported higher academic stress than men as a tested finding and the discussion claim of highest stress/worst well-being versus gender-conforming students collectively.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The abstract and discussion present non-binary students as having the lowest well-being and highest academic stress compared with gender-conforming students, and state that women and non-binary students reported higher academic stress than men on the PAS. The paper's own follow-up results are narrower: for SWEMWBS by gender women were intermediate and not significantly different from either men or non-binary students, Figure 2 letters (shown for SWEMWBS only) separate only men from non-binary students (Female AB, Male A, Nonbinary B), and the text states there were only two significant Tukey instances in total. So non-binary versus women on well-being is not established, women versus men on well-being is not established, and no PAS gender pair is among the significant instances. The descriptive ordering of group averages is presented as an established pattern against all comparison groups.
  - **Anchor (Abstract, `text`):**
    > SWEMWBS scores revealed the lowest mental health and
  - **Anchor (Abstract, `text`):**
    > highest academic stress in non-binary individuals, and the opposite trend was observed
  - **Anchor (Abstract, `text`):**
    > higher academic stress than men, as indicated by PAS scores. The same pattern held
  - **Anchor (Discussion, paragraph on gender effects, `text`):**
    > non-binary students, in comparison to gender-conforming students,
  - **Anchor (Discussion, paragraph on gender effects, `text`):**
    > reported the highest stress levels and worst psychological well-being. Although there is a paucity of research examining the
  - **Anchor (Results, Tukey post-hoc paragraph, `text`):**
    > between men (high) and non-binary individuals (low) and not
  - **Anchor (Results, Tukey post-hoc paragraph, `text`):**
    > significantly different from either group (Figure 2). Second-year
  - **Anchor (Figure 2 caption, `text`):**
    > Different letters for SWEMWBS scores indicate different statistical groupings
  - **Anchor (Results, Tukey post-hoc paragraph, `text`):**
    > there were only two instances in which Tukey’s post-hoc
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against the full text, Figure 2 caption, Discussion and Limitations. The abstract/discussion claim non-binary students have the highest stress and worst well-being versus gender-conforming students collectively and that women and non-binary students have higher PAS stress than men. The paper's own Results state women were intermediate on SWEMWBS and not significantly different from either men or non-binary students, Figure 2 letters are for SWEMWBS only (separating only men from non-binary students), and only two Tukey instances were significant in total (the other being the PAS year contrast), so no PAS gender pairwise difference and no women-vs-men or women-vs-non-binary SWEMWBS difference is established. The Limitations caveat about lower statistical power for non-binary students does not cure the unqualified abstract/discussion claims, and no footnote, appendix or replication file provides a defense.
  - **Anchor (Abstract, `text`):**
    > SWEMWBS scores revealed the lowest mental health and
  - **Anchor (Abstract, `text`):**
    > highest academic stress in non-binary individuals, and the opposite trend was observed
  - **Anchor (Abstract, `text`):**
    > higher academic stress than men, as indicated by PAS scores. The same pattern held
  - **Anchor (Discussion, paragraph on gender effects, `text`):**
    > non-binary students, in comparison to gender-conforming students,
  - **Anchor (Discussion, paragraph on gender effects, `text`):**
    > reported the highest stress levels and worst psychological well-being. Although there is a paucity of research examining the
  - **Anchor (Results, Tukey post-hoc paragraph, `text`):**
    > significantly different from either group (Figure 2). Second-year
  - **Anchor (Figure 2 caption, `text`):**
    > Different letters for SWEMWBS scores indicate different statistical groupings

### [HIGH] Second-year claims exceed the paper's own pairwise tests (`tkt_296392d83c24`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The discussion states that second-year students reported the most academic-related distress and the lowest psychological well-being relative to students in other years. The paper's own follow-up results do not support that blanket statement: for PAS by year, third- and fourth-year students were intermediate and not statistically different from the other two groups, Figure 4 letters (shown for PAS only) are Year1=A, Year2=B, Year3=AB, Year4=AB, so Year2 differs significantly only from Year1, not from Year3 or Year4; and Figure 4 shows no SWEMWBS letters, so no well-being pairwise difference by year is reported significant. Presenting second-year students as lowest on well-being versus all other years, and as a group needing year-targeted resources on that basis, goes beyond the reported tests.

**Evidence Anchors:**
- **Location:** Results, subgroup paragraph (`text`)
> students, and second-year students reported higher academic
- **Location:** Discussion, paragraph on year of study (`text`)
> the most academic-related distress and lowest psychological
- **Location:** Discussion, paragraph on year of study (`text`)
> well-being relative to students in other years of study. We
- **Location:** Results, Tukey post-hoc paragraph (`text`)
> first-year students had the highest scores. Third- and fourthyear students were intermediate and not statistically different
- **Location:** Results, Tukey post-hoc paragraph (`text`)
> from the other two groups (Figure 4). There were no pairwise
- **Location:** Figure 4 caption (`text`)
> Different letters for PAS scores indicate different statistical groupings
- **Location:** Results, Tukey post-hoc paragraph (`text`)
> there were only two instances in which Tukey’s post-hoc

**Math / Logic Trace:**

1) Figure 4 letter rule (caption: different letters = different groupings at p<0.05, letters for PAS only): Year1=A, Year2=B, Year3=AB, Year4=AB. Year2 shares B with Year3 and Year4, so Year2 vs Year3 and Year2 vs Year4 are not significant; the only disjoint PAS pair is Year1-Year2, which the Results text also states (third- and fourth-years intermediate and not statistically different from the other two groups). 2) No SWEMWBS letters are shown in Figure 4 and the caption limits letters to PAS, so no SWEMWBS year pair is reported significant. 3) Therefore 'most distress relative to other years' is established only against Year1, and 'lowest psychological well-being relative to other years' is not established by any reported pairwise test.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The discussion states that second-year students reported the most academic-related distress and the lowest psychological well-being relative to students in other years. The paper's own follow-up results do not support that blanket statement: for PAS by year, third- and fourth-year students were intermediate and not statistically different from the other two groups, Figure 4 letters (shown for PAS only) are Year1=A, Year2=B, Year3=AB, Year4=AB, so Year2 differs significantly only from Year1, not from Year3 or Year4; and Figure 4 shows no SWEMWBS letters, so no well-being pairwise difference by year is reported significant. Presenting second-year students as lowest on well-being versus all other years, and as a group needing year-targeted resources on that basis, goes beyond the reported tests.
  - **Anchor (Results, subgroup paragraph, `text`):**
    > students, and second-year students reported higher academic
  - **Anchor (Discussion, paragraph on year of study, `text`):**
    > the most academic-related distress and lowest psychological
  - **Anchor (Discussion, paragraph on year of study, `text`):**
    > well-being relative to students in other years of study. We
  - **Anchor (Results, Tukey post-hoc paragraph, `text`):**
    > first-year students had the highest scores. Third- and fourthyear students were intermediate and not statistically different
  - **Anchor (Results, Tukey post-hoc paragraph, `text`):**
    > from the other two groups (Figure 4). There were no pairwise
  - **Anchor (Figure 4 caption, `text`):**
    > Different letters for PAS scores indicate different statistical groupings
  - **Anchor (Results, Tukey post-hoc paragraph, `text`):**
    > there were only two instances in which Tukey’s post-hoc
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. The Discussion states second-year students had the most distress and lowest well-being relative to students in other years, but the Results state third- and fourth-year students were intermediate and not statistically different from the other two groups on PAS, Figure 4 letters (PAS only: Year1 A, Year2 B, Year3 AB, Year4 AB) separate Year2 only from Year1, and no SWEMWBS year pairwise difference is reported significant among only two significant Tukey instances in total. The Limitations discussion of small effects does not support the blanket relative-to-other-years wording in the Discussion/Conclusion, and no footnote or appendix rescues it.
  - **Anchor (Results, subgroup paragraph, `text`):**
    > students, and second-year students reported higher academic
  - **Anchor (Discussion, paragraph on year of study, `text`):**
    > the most academic-related distress and lowest psychological
  - **Anchor (Discussion, paragraph on year of study, `text`):**
    > well-being relative to students in other years of study. We
  - **Anchor (Results, Tukey post-hoc paragraph, `text`):**
    > first-year students had the highest scores. Third- and fourthyear students were intermediate and not statistically different
  - **Anchor (Results, Tukey post-hoc paragraph, `text`):**
    > from the other two groups (Figure 4). There were no pairwise
  - **Anchor (Figure 4 caption, `text`):**
    > Different letters for PAS scores indicate different statistical groupings

### [HIGH] COVID-19 year claim exceeds the reported omnibus test (`tkt_cf18b98a1298`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** From an omnibus chi-square for year of study (reported chi2 = 9.38, df = 3, p < 0.03), the paper states first-year students were less likely than other cohorts to report increased COVID-19 stress, and the discussion/conclusion describe upperclassmen as disproportionately affected. Recomputing from the Table 3 counts reproduces the omnibus test (chi2 = 9.377, p = 0.0247), but no pairwise post-hoc tests are reported in the paper. The pairwise contrasts the blanket claim requires do not all hold: Year1 vs Year4 is 71.6% vs 80.0% increased stress with chi2 = 3.301, p = 0.0692 (not significant even before any correction), and Year1 vs Year2 (p = 0.0276) does not survive a Bonferroni correction for six pairwise tests (alpha = 0.0083); only Year1 vs Year3 (p = 0.0027) survives correction. A single omnibus result cannot establish that first-years differ from every other cohort, or that upperclassmen as a group were disproportionately affected (fourth-years, at 80.0%, are below second- and third-years).

**Evidence Anchors:**
- **Location:** Results, COVID-19 paragraph (`text`)
> first-year students were less likely than other cohorts to report
- **Location:** Results, COVID-19 paragraph (`text`)
> increased stress from COVID-19 (χ2 = 9.38, df = 3, p < 0.03).
- **Location:** Discussion, COVID-19 paragraph (`text`)
> students, and upperclassmen were disproportionately affected.
- **Location:** Table 3 caption (`table`)
> TABLE 3 | Impact of COVID-19 on stress level by gender, race/ethnicity, and year

**Math / Logic Trace:**

Table 3 counts (no-change, increased): Year1 (38,96), Year2 (43,190), Year3 (39,212), Year4 (45,180). Omnibus recomputation: chi2 = 9.377, df = 3, p = 0.0247, matching the reported 9.38/p<0.03, so the omnibus arithmetic is correct. Pairwise demands of 'less likely than other cohorts': Year1-Year2 chi2=4.851 p=0.0276; Year1-Year3 chi2=8.974 p=0.0027; Year1-Year4 chi2=3.301 p=0.0692. Year1-Year4 is not significant uncorrected, and with Bonferroni alpha=0.05/6=0.0083 only Year1-Year3 remains significant. Hence the blanket other-cohorts/upperclassmen claim is unsupported; an omnibus chi-square alone does not identify which pairs differ.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** From an omnibus chi-square for year of study (reported chi2 = 9.38, df = 3, p < 0.03), the paper states first-year students were less likely than other cohorts to report increased COVID-19 stress, and the discussion/conclusion describe upperclassmen as disproportionately affected. Recomputing from the Table 3 counts reproduces the omnibus test (chi2 = 9.377, p = 0.0247), but no pairwise post-hoc tests are reported in the paper. The pairwise contrasts the blanket claim requires do not all hold: Year1 vs Year4 is 71.6% vs 80.0% increased stress with chi2 = 3.301, p = 0.0692 (not significant even before any correction), and Year1 vs Year2 (p = 0.0276) does not survive a Bonferroni correction for six pairwise tests (alpha = 0.0083); only Year1 vs Year3 (p = 0.0027) survives correction. A single omnibus result cannot establish that first-years differ from every other cohort, or that upperclassmen as a group were disproportionately affected (fourth-years, at 80.0%, are below second- and third-years).
  - **Anchor (Results, COVID-19 paragraph, `text`):**
    > first-year students were less likely than other cohorts to report
  - **Anchor (Results, COVID-19 paragraph, `text`):**
    > increased stress from COVID-19 (χ2 = 9.38, df = 3, p < 0.03).
  - **Anchor (Discussion, COVID-19 paragraph, `text`):**
    > students, and upperclassmen were disproportionately affected.
  - **Anchor (Table 3 caption, `table`):**
    > TABLE 3 | Impact of COVID-19 on stress level by gender, race/ethnicity, and year
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed from Table 3 counts Year1 (38,96), Year2 (43,190), Year3 (39,212), Year4 (45,180): omnibus chi2=9.377, df=3, p=0.0247 matches the paper, but no pairwise post-hoc test is reported. The contrast required by 'less likely than other cohorts' fails for Year1 vs Year4 (71.6% vs 80.0%, chi2=3.301, p=0.0692, not significant even uncorrected), and Year1 vs Year2 (p=0.0276) does not survive Bonferroni correction while only Year1 vs Year3 (p=0.0027) does. A df=3 omnibus test alone does not identify which cohorts differ, and the Discussion 'upperclassmen were disproportionately affected' wording inherits the same unsupported blanket comparison; a post-hoc pooled first-vs-rest test is not the reported test cited for the claim.
  - **Anchor (Results, COVID-19 paragraph, `text`):**
    > first-year students were less likely than other cohorts to report
  - **Anchor (Results, COVID-19 paragraph, `text`):**
    > increased stress from COVID-19 (χ2 = 9.38, df = 3, p < 0.03).
  - **Anchor (Discussion, COVID-19 paragraph, `text`):**
    > students, and upperclassmen were disproportionately affected.
  - **Anchor (Table 3 caption, `table`):**
    > TABLE 3 | Impact of COVID-19 on stress level by gender, race/ethnicity, and year

### [MEDIUM] Race discussion misstates the omnibus result and the pooled percentage (`tkt_5d4474554e32`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 2 reports a significant omnibus MANOVA for race/ethnicity (Pillai's trace 0.022, F = 2.32, p = 0.02); the accurate Results statement is that no pairwise Tukey differences were found. The discussion simplifies this to 'no significant differences regarding race or ethnicity' and then speculates that lower stress ratios in non-white participants (75 vs. 81) may reflect greater resilience. Pooling all non-white groups in Table 3 gives 222/283 = 78.4% reporting increased COVID-19 stress, versus 456/560 = 81.4% for White students, not 75 vs 81, and that pooled difference is not significant (chi2 = 1.063, p = 0.303). The 75% figure does not match the pooled non-white rate under the plain meaning of non-white participants, and a resilience explanation is offered for a small, non-significant gap.

**Evidence Anchors:**
- **Location:** Discussion, race/ethnicity paragraph (`text`)
> Although this study reported no significant differences
- **Location:** Discussion, race/ethnicity paragraph (`text`)
> regarding race or ethnicity, this does not indicate that minority
- **Location:** Discussion, race/ethnicity paragraph (`text`)
> lower ratios of stress reported in non-white participants in our
- **Location:** Discussion, race/ethnicity paragraph (`text`)
> study (75 vs. 81) may be because they are more accustomed to
- **Location:** Results, Tukey post-hoc paragraph (`text`)
> differences in academic stress levels or mental well-being among
- **Location:** Table 2 caption (`table`)
> TABLE 2 | Results of the MANOVA.
- **Location:** Table 2, Race/ethnicity row, Pillai's trace (`table`)
> 0.022

**Math / Logic Trace:**

1) Omnibus: with 2 outcomes and hypothesis df=4, Pillai V=0.022 gives F=2.316 (full main-effects error df 833; df 8,1666) p=0.0180, and F=2.330 (one-way error df 838; df 8,1676) p=0.0173; both <0.05 and both round to the reported p=0.02. So the omnibus race effect is significant; only the pairwise follow-ups are non-significant, which is a different statement from 'no significant differences'. 2) Table 3 pooled non-White increased stress: (50+58+60+54)/(66+78+74+65)=222/283=78.4%; White: 456/560=81.4%. The discussion's 75 vs 81 understates the pooled non-White rate by about 3.4 percentage points. 3) White vs pooled non-White chi-square from Table 3 counts [[104,456],[61,222]]: chi2=1.063, df=1, p=0.303, not significant, so the resilience speculation explains a non-significant difference.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 2 reports a significant omnibus MANOVA for race/ethnicity (Pillai's trace 0.022, F = 2.32, p = 0.02); the accurate Results statement is that no pairwise Tukey differences were found. The discussion simplifies this to 'no significant differences regarding race or ethnicity' and then speculates that lower stress ratios in non-white participants (75 vs. 81) may reflect greater resilience. Pooling all non-white groups in Table 3 gives 222/283 = 78.4% reporting increased COVID-19 stress, versus 456/560 = 81.4% for White students, not 75 vs 81, and that pooled difference is not significant (chi2 = 1.063, p = 0.303). The 75% figure does not match the pooled non-white rate under the plain meaning of non-white participants, and a resilience explanation is offered for a small, non-significant gap.
  - **Anchor (Discussion, race/ethnicity paragraph, `text`):**
    > Although this study reported no significant differences
  - **Anchor (Discussion, race/ethnicity paragraph, `text`):**
    > regarding race or ethnicity, this does not indicate that minority
  - **Anchor (Discussion, race/ethnicity paragraph, `text`):**
    > lower ratios of stress reported in non-white participants in our
  - **Anchor (Discussion, race/ethnicity paragraph, `text`):**
    > study (75 vs. 81) may be because they are more accustomed to
  - **Anchor (Results, Tukey post-hoc paragraph, `text`):**
    > differences in academic stress levels or mental well-being among
  - **Anchor (Table 2 caption, `table`):**
    > TABLE 2 | Results of the MANOVA.
  - **Anchor (Table 2, Race/ethnicity row, Pillai's trace, `table`):**
    > 0.022
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. Table 2 reports a significant race/ethnicity omnibus MANOVA (Pillai V=0.022, F=2.32, p=0.02; recomputed from Pillai under the main-effects model F=2.316, df 8,1666, p=0.0180), while the accurate Results statement is only that no pairwise Tukey differences were found; the Discussion drops 'pairwise' and says 'no significant differences'. Pooling all non-White groups in Table 3 gives (50+58+60+54)/(66+78+74+65)=222/283=78.4% increased stress versus White 456/560=81.4%, not 75 vs 81 (75% matches only a Black+East Asian subtotal, excluding Hispanic and Other participants whom the paper codes as non-White categories), and White vs pooled non-White chi2=1.063, p=0.303 is not significant. The hedged 'we speculate/may' wording does not cure the misstated omnibus result and pooled percentage.
  - **Anchor (Discussion, race/ethnicity paragraph, `text`):**
    > Although this study reported no significant differences
  - **Anchor (Discussion, race/ethnicity paragraph, `text`):**
    > regarding race or ethnicity, this does not indicate that minority
  - **Anchor (Discussion, race/ethnicity paragraph, `text`):**
    > lower ratios of stress reported in non-white participants in our
  - **Anchor (Discussion, race/ethnicity paragraph, `text`):**
    > study (75 vs. 81) may be because they are more accustomed to
  - **Anchor (Results, Tukey post-hoc paragraph, `text`):**
    > differences in academic stress levels or mental well-being among
  - **Anchor (Table 2 caption, `table`):**
    > TABLE 2 | Results of the MANOVA.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
