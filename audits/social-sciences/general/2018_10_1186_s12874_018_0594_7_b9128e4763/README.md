# Audit Report: Characterising and justifying sample size sufficiency in interview-based studies: systematic analysis of qualitative health research over a 15-year period

## Executive Summary

- **Paper ID:** `10_1186_s12874_018_0594_7_b9128e4763`
- **Status:** `completed`
- **Authors:** Konstantina Vasileiou, Julie C. Barnett, Susan Thorpe, Terry P. Young
- **Year:** 2018
- **Venue:** BMC Medical Research Methodology
- **Discipline:** Social Sciences
- **DOI:** `10.1186/s12874-018-0594-7`
- **PMCID:** `PMC6249736`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** No causal identification; observational systematic content and thematic analysis of 214 published single-interview-per-participant qualitative health articles from 2003-2017 in three journals, with descriptive statistics and Kruskal-Wallis, Mann-Whitney U, chi-square and point-biserial comparisons across journals
- **Generated At:** 2026-12-18 00:05:41 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 5 total (5 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 5 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 5 |
| Deterministic Forensics Flags | 2 |
| Flags by Severity | high: 2 |

### Extracted Load-Bearing Claims

- **`C1`** [Results - Sample size justifications, Table 2] (Tables: table_2): Sample-size justification was uncommon overall (60 of 214 articles, 28.0%) and strongly journal-dependent: 10/21 (47.6%) in BMJ, 26/53 (49.1%) in BJHP and 24/140 (17.1%) in SHI provided some justification; journal was significantly associated with justification (chi-square(2)=23.83, p<.001; odds ratios 4.8 for BJHP vs SHI and 4.5 for BMJ vs SHI).
  > Ten (47.6%) of the 21 BMJ studies, 26 (49.1%) of the 53 BJHP papers and 24 (17.1%) of the 140 SHI articles provided some sort of sample size justification.
- **`C2`** [Results, Table 1 and accompanying text] (Tables: table_1): Interview sample sizes differed by journal: BJHP studies were significantly smaller than BMJ and SHI studies (pairwise p<.001 after Kruskal-Wallis), while BMJ and SHI did not differ significantly; means (medians) were BMJ 44.5 (31), BJHP 18.1 (15) and SHI 37.4 (30.5) interviews.
  > BJHP had significantly (p < .001) smaller samples sizes than those published either in the BMJ or the SHI.
- **`C3`** [Results - Sample size justifications (point-biserial and Mann-Whitney tests)] (Tables: table_1, table_2): Across all journals, providing a sample-size justification was not associated with the number of interviews conducted, although within BJHP justifying articles had larger samples than non-justifying articles.
  > There was no association between the number of interviews (i.e. sample size) conducted and the provision of a justification (rpb = .054, p = .433).
- **`C4`** [Results - Saturation and Table 3] (Tables: table_3): When sample size was justified, saturation was by far the most common justification (46 of 83 justifications, 55.4%), followed by pragmatic considerations (8, 9.6%); eleven qualitatively different justification types were identified in total.
  > Saturation was the most commonly invoked principle (55.4% of all justifications) deployed by studies across all three journals to justify the sufficiency of their sample size.
- **`C5`** [Results - Thematic analysis, Characterisations of sample size sufficiency]: In articles discussing sample size, the sample was predominantly characterised as small and discussed as a limitation (n=42), compared with only n=4 calling it sufficient and n=5 calling it large; smallness was linked to threats to generalizability and validity.
  > The analysis showed that there were three main characterisations of the sample size in the articles that provided relevant comments and discussion: (a) the vast majority of these qualitative studies (n = 42) considered their sample size as ‘small’ and this was seen and discussed as a limitation; only two articles viewed their small sample size as desirable and appropriate (b) a minority of articles (n = 4) proclaimed that their achieved sample size was ‘sufficient’; and (c) finally, a small group of studies (n = 5) characterised their sample size as ‘large’.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_d69fee1e6ae7` | `sample_drift` | `HIGH` | sec:results_3 | max_N=214 | min_analysis_N=11 (-203, -94.9%) | Unexplained sample size drop from 214 (sec:conclusion) to 11 (sec:results_3): drop of 203 observations (94.9%) with no nearby exclusion/attrition explanation. (`N = 214 (sec:conclusion) -> n = 11 (sec:results_3)`) |
| `flg_0ce51abae4d8` | `table_math` | `HIGH` | table:table_2 | 28 | 113.8 | Row total mismatch in table_2 (% of ‘justifying’ articles): reported total is 28, but row cells sum to 113.8 (tolerance ±0.15). (`% of ‘justifying’ articles [Total]: 28`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 5)

### [LOW] Text says fourteen articles gave two justifications, Table 2 shows fifteen (`tkt_36fc418ce855`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Results text states that fourteen studies (25%) provided two justifications, but Table 2 lists 2, 8 and 5 such articles in the three journals, totalling 15, and 15 of 60 is 25%. Using fourteen would give only 59 justifying articles and 81 justifications in total, contradicting the paper's own totals of 60 articles and 83 justifications. The tables themselves agree with each other, so this is a localized text error that does not change the main findings.

**Evidence Anchors:**
- **Location:** Results - Sample size justifications (`text`, file `parsed/paper.md`)
> fourteen studies (25%) provided two distinct justifications
- **Location:** Table 2 (`table`, file `parsed/paper.md`)
> | Two justifications | 2 | 8 | 5 | 15 (25%) |

**Math / Logic Trace:**

Table 2 two-justification row: 2+8+5=15. Articles with the text number: 42+14+1+2=59, not the reported 60; with 15: 42+15+1+2=60. 14/60=23.3%, whereas 15/60=25.0%. Justifications with fourteen: 42+28+3+8=81, not 83; with 15: 42+30+3+8=83, matching Table 3.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Results text states that fourteen studies (25%) provided two justifications, but Table 2 lists 2, 8 and 5 such articles in the three journals, totalling 15, and 15 of 60 is 25%. Using fourteen would give only 59 justifying articles and 81 justifications in total, contradicting the paper's own totals of 60 articles and 83 justifications. The tables themselves agree with each other, so this is a localized text error that does not change the main findings.
  - **Anchor (Results - Sample size justifications, `text`, `parsed/paper.md`):**
    > fourteen studies (25%) provided two distinct justifications
  - **Anchor (Table 2, `table`, `parsed/paper.md`):**
    > | Two justifications | 2 | 8 | 5 | 15 (25%) |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified from Table 2: the two-justifications row is 2+8+5=15, and 15/60=25.0%, matching the percentage in both text and table. Using the text word 'fourteen' gives 42+14+1+2=59 justifying articles (not the reported 60) and 42+28+3+8=81 justifications (not Table 3's 83). Using 15 gives exactly 60 articles and 83 justifications. I checked the surrounding Results, Discussion and tables for any explanation (e.g. a missing-data exclusion); none is given, and Tables 2 and 3 cross-foot with 15. This is a localized text error only.
  - **Anchor (Results - Sample size justifications, `text`, `parsed/paper.md`):**
    > fourteen studies (25%) provided two distinct justifications
  - **Anchor (Table 2, `table`, `parsed/paper.md`):**
    > | Two justifications | 2 | 8 | 5 | 15 (25%) |

### [LOW] Reported odds ratios for justifying by journal are overstated (`tkt_4146124821dc`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** From the paper's own Table 2 counts, the odds of providing a justification are 26/27 in BJHP and 10/11 in BMJ, versus 24/116 in SHI. These give odds ratios of 4.65 for BJHP versus SHI and 4.39 for BMJ versus SHI, which round to 4.7 and 4.4, not the reported 4.8 and 4.5. The journal association itself is correctly reported and highly significant, so only the stated magnitude of the odds ratios is slightly exaggerated.

**Evidence Anchors:**
- **Location:** Results - Sample size justifications (`text`, file `parsed/paper.md`)
> the odds of providing a justification were 4.8 times
- **Location:** Results - Sample size justifications (`text`, file `parsed/paper.md`)
> higher than if published in the SHI. Similarly if published in the BMJ, the odds of a study justifying its sample size were 4.5 times higher than in the SHI.
- **Location:** Table 2 (`table`, file `parsed/paper.md`)
> | Total N of ‘justifying’ articles | 10 | 26 | 24 | 60 |
- **Location:** Table 2 (`table`, file `parsed/paper.md`)
> | (out of eligible articles) | (21) | (53) | (140) | (214) |

**Math / Logic Trace:**

BJHP odds 26/27=0.9630; BMJ odds 10/11=0.9091; SHI odds 24/116=0.2069. Odds ratio BJHP vs SHI = 0.9630/0.2069 = 4.6543, rounds to 4.7 not 4.8. Odds ratio BMJ vs SHI = 0.9091/0.2069 = 4.3939, rounds to 4.4 not 4.5.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** From the paper's own Table 2 counts, the odds of providing a justification are 26/27 in BJHP and 10/11 in BMJ, versus 24/116 in SHI. These give odds ratios of 4.65 for BJHP versus SHI and 4.39 for BMJ versus SHI, which round to 4.7 and 4.4, not the reported 4.8 and 4.5. The journal association itself is correctly reported and highly significant, so only the stated magnitude of the odds ratios is slightly exaggerated.
  - **Anchor (Results - Sample size justifications, `text`, `parsed/paper.md`):**
    > the odds of providing a justification were 4.8 times
  - **Anchor (Results - Sample size justifications, `text`, `parsed/paper.md`):**
    > higher than if published in the SHI. Similarly if published in the BMJ, the odds of a study justifying its sample size were 4.5 times higher than in the SHI.
  - **Anchor (Table 2, `table`, `parsed/paper.md`):**
    > | Total N of ‘justifying’ articles | 10 | 26 | 24 | 60 |
  - **Anchor (Table 2, `table`, `parsed/paper.md`):**
    > | (out of eligible articles) | (21) | (53) | (140) | (214) |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Recomputed from Table 2 counts alone (BMJ 10/21, BJHP 26/53, SHI 24/140): BJHP odds 26/27=0.9630, BMJ odds 10/11=0.9091, SHI odds 24/116=0.2069. Hence BJHP vs SHI odds ratio = 4.6543 (rounds to 4.7, not 4.8) and BMJ vs SHI = 4.3939 (rounds to 4.4, not 4.5). I searched Methods/Results for any logistic or otherwise adjusted model that could legitimately produce different ratios; none is reported, so the plain 2x2 odds ratios are the only supported calculation. The chi-square association itself recomputes exactly (chi2=23.83), so only the two stated magnitudes are slightly overstated.
  - **Anchor (Results - Sample size justifications, `text`, `parsed/paper.md`):**
    > the odds of providing a justification were 4.8 times
  - **Anchor (Results - Sample size justifications, `text`, `parsed/paper.md`):**
    > higher than if published in the SHI. Similarly if published in the BMJ, the odds of a study justifying its sample size were 4.5 times higher than in the SHI.
  - **Anchor (Table 2, `table`, `parsed/paper.md`):**
    > | Total N of ‘justifying’ articles | 10 | 26 | 24 | 60 |
  - **Anchor (Table 2, `table`, `parsed/paper.md`):**
    > | (out of eligible articles) | (21) | (53) | (140) | (214) |

### [LOW] Percentages for rare justification types are understated (`tkt_f4bd859a3aa1`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 3 totals 83 justifications. The text gives 3.5% for the category used 3 times and 2.3% for categories used 2 times, but 3/83 is 3.6% and 2/83 is 2.4% to one decimal place. The underlying counts and the ranking of justification types are correct; only these two small percentages are each 0.1 percentage point too low.

**Evidence Anchors:**
- **Location:** Results - In line with existing research (`text`, file `parsed/paper.md`)
> subject matter under investigation (3.5% of all justifications) were used by 2 BMJ articles as guidance and a
- **Location:** Results - Richness and volume of data (`text`, file `parsed/paper.md`)
> volume of data collected (2.3% of all justifications) to
- **Location:** Results - Meet research design requirements (`text`, file `parsed/paper.md`)
> (2.3% of all justifications) that the study adopted was another justification used by 2 BMJ papers (BMJ16; BMJ08
- **Location:** Table 3 (`table`, file `parsed/paper.md`)
> |  | Total | 17 | 37 | 29 | 83 |

**Math / Logic Trace:**

83 justifications in total (Table 3 total row). 3/83*100=3.6145% rounds to 3.6%, not 3.5%. 2/83*100=2.4096% rounds to 2.4%, not 2.3%.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 3 totals 83 justifications. The text gives 3.5% for the category used 3 times and 2.3% for categories used 2 times, but 3/83 is 3.6% and 2/83 is 2.4% to one decimal place. The underlying counts and the ranking of justification types are correct; only these two small percentages are each 0.1 percentage point too low.
  - **Anchor (Results - In line with existing research, `text`, `parsed/paper.md`):**
    > subject matter under investigation (3.5% of all justifications) were used by 2 BMJ articles as guidance and a
  - **Anchor (Results - Richness and volume of data, `text`, `parsed/paper.md`):**
    > volume of data collected (2.3% of all justifications) to
  - **Anchor (Results - Meet research design requirements, `text`, `parsed/paper.md`):**
    > (2.3% of all justifications) that the study adopted was another justification used by 2 BMJ papers (BMJ16; BMJ08
  - **Anchor (Table 3, `table`, `parsed/paper.md`):**
    > |  | Total | 17 | 37 | 29 | 83 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Table 3 totals 83 justifications, and the paper's other percentages confirm that denominator (46/83=55.4%, 8/83=9.6%, 7/83=8.4%, 6/83=7.2%). Against that same denominator, a category used 3 times is 3/83=3.6145% (3.6% to one decimal, not the reported 3.5%) and a category used 2 times is 2/83=2.4096% (2.4%, not 2.3%). No footnote or alternative denominator is given in the text, Discussion or tables. Counts and rankings are unaffected; only these two small percentages are 0.1 percentage point too low.
  - **Anchor (Results - In line with existing research, `text`, `parsed/paper.md`):**
    > subject matter under investigation (3.5% of all justifications) were used by 2 BMJ articles as guidance and a
  - **Anchor (Results - Richness and volume of data, `text`, `parsed/paper.md`):**
    > volume of data collected (2.3% of all justifications) to
  - **Anchor (Results - Meet research design requirements, `text`, `parsed/paper.md`):**
    > (2.3% of all justifications) that the study adopted was another justification used by 2 BMJ papers (BMJ16; BMJ08
  - **Anchor (Table 3, `table`, `parsed/paper.md`):**
    > |  | Total | 17 | 37 | 29 | 83 |

### [LOW] BJHP mean ranks cannot both match the reported U statistic (`tkt_055c280c57c9`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** For BJHP the paper reports 26 justifying and 27 non-justifying articles, U=237.000, and mean ranks of 31.3 and 22.7. Those values cannot all be correct roundings: U=237 implies rank sums of 816 and 615, hence mean ranks of 31.4 and 22.8, and even the top of the rounding ranges for the reported means sums to less than the required total rank sum of 1431. The U value and the p<.05 conclusion are themselves consistent, so only the two reported mean ranks appear truncated or misreported by 0.1.

**Evidence Anchors:**
- **Location:** Results - Sample size justifications, BJHP Mann-Whitney test (`text`, file `parsed/paper.md`)
> ‘justifying’ articles (Mean rank = 31.3) had significantly
- **Location:** Results - Sample size justifications, BJHP Mann-Whitney test (`text`, file `parsed/paper.md`)
> rank = 22.7; U = 237.000, p < .05).

**Math / Logic Trace:**

Total rank sum for 53 articles is 53*54/2=1431. With n1=26, n2=27 and smaller U=237, the other U is 26*27-237=465. Rank sums are 465+26*27/2=816 (justifying, mean 816/26=31.3846 rounds to 31.4) and 237+27*28/2=615 (non-justifying, mean 615/27=22.7778 rounds to 22.8). Reported means give 26*31.3+27*22.7=1426.7, and their maximum rounded values give only 1429.35<1431.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** For BJHP the paper reports 26 justifying and 27 non-justifying articles, U=237.000, and mean ranks of 31.3 and 22.7. Those values cannot all be correct roundings: U=237 implies rank sums of 816 and 615, hence mean ranks of 31.4 and 22.8, and even the top of the rounding ranges for the reported means sums to less than the required total rank sum of 1431. The U value and the p<.05 conclusion are themselves consistent, so only the two reported mean ranks appear truncated or misreported by 0.1.
  - **Anchor (Results - Sample size justifications, BJHP Mann-Whitney test, `text`, `parsed/paper.md`):**
    > ‘justifying’ articles (Mean rank = 31.3) had significantly
  - **Anchor (Results - Sample size justifications, BJHP Mann-Whitney test, `text`, `parsed/paper.md`):**
    > rank = 22.7; U = 237.000, p < .05).
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** For BJHP, n1=26 justifying and n2=27 non-justifying articles (Table 2: 26 of 53 eligible). The total rank sum for 53 articles must be 53*54/2=1431. The reported U=237 (the smaller U) implies rank sums of 615 for non-justifying (237+27*28/2) and 816 for justifying (465+26*27/2), i.e. mean ranks 615/27=22.7778->22.8 and 816/26=31.3846->31.4 to one decimal. The reported 22.7 and 31.3 are each 0.1 too low, and even the top of their conventional rounding ranges gives only 31.35*26+22.75*27=1429.35<1431. No footnote explains a truncation convention, and the paper rounds elsewhere (e.g. 26/53=49.1%). The U value and p<.05 conclusion are consistent; only the two mean ranks are misreported.
  - **Anchor (Results - Sample size justifications, BJHP Mann-Whitney test, `text`, `parsed/paper.md`):**
    > ‘justifying’ articles (Mean rank = 31.3) had significantly
  - **Anchor (Results - Sample size justifications, BJHP Mann-Whitney test, `text`, `parsed/paper.md`):**
    > rank = 22.7; U = 237.000, p < .05).

### [LOW] Marginal BJHP result is reported without accounting for three journal tests (`tkt_4b043a4b4e1a`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `multiple_comparisons`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper reports a within-journal Mann-Whitney test of justifying versus non-justifying sample sizes for each of the three journals. Only the BJHP test is described as significant, at p<.05, and its U value corresponds to an unadjusted two-sided p of about 0.043. Correcting simply for the three journal tests gives an adjusted p of about 0.13, so the BJHP-specific claim should be treated as exploratory. The paper's overall finding of no association across all journals is unaffected.

**Evidence Anchors:**
- **Location:** Results - Sample size justifications, within-journal tests (`text`, file `parsed/paper.md`)
> did not differ significantly from each other. In the BJHP,
- **Location:** Results - Sample size justifications, BJHP Mann-Whitney test (`text`, file `parsed/paper.md`)
> rank = 22.7; U = 237.000, p < .05).

**Math / Logic Trace:**

BJHP: n1=26, n2=27, U=237. Mean U=351, SD=sqrt(26*27*54/12)=56.205, z=2.028, unadjusted two-sided normal p=0.0425. Three within-journal tests (BMJ, BJHP, SHI) were performed, so Bonferroni-adjusted p=3*0.0425=0.1276 and the per-test threshold for familywise 0.05 is 0.05/3=0.0167, which the unadjusted p exceeds.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper reports a within-journal Mann-Whitney test of justifying versus non-justifying sample sizes for each of the three journals. Only the BJHP test is described as significant, at p<.05, and its U value corresponds to an unadjusted two-sided p of about 0.043. Correcting simply for the three journal tests gives an adjusted p of about 0.13, so the BJHP-specific claim should be treated as exploratory. The paper's overall finding of no association across all journals is unaffected.
  - **Anchor (Results - Sample size justifications, within-journal tests, `text`, `parsed/paper.md`):**
    > did not differ significantly from each other. In the BJHP,
  - **Anchor (Results - Sample size justifications, BJHP Mann-Whitney test, `text`, `parsed/paper.md`):**
    > rank = 22.7; U = 237.000, p < .05).
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** The paper reports the same within-journal Mann-Whitney comparison for all three journals: BMJ and SHI non-significant, BJHP significant at p<.05, with no multiple-testing correction mentioned in Methods, Results, Discussion or the endnote (which only justifies the non-parametric choice on normality grounds). Independently recomputing BJHP (n1=26, n2=27, U=237): mean U=351, SD=56.205, z=2.028, unadjusted two-sided normal p=0.0425, consistent with the reported p<.05. Correcting for the three within-journal tests gives Bonferroni-adjusted p=3*0.0425=0.1276, above 0.05 (per-test threshold 0.0167). The ticket is correctly scoped as minor: the BJHP-specific result should be treated as exploratory/marginal, while the paper's overall no-association finding is unaffected.
  - **Anchor (Results - Sample size justifications, within-journal tests, `text`, `parsed/paper.md`):**
    > did not differ significantly from each other. In the BJHP,
  - **Anchor (Results - Sample size justifications, BJHP Mann-Whitney test, `text`, `parsed/paper.md`):**
    > rank = 22.7; U = 237.000, p < .05).


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
