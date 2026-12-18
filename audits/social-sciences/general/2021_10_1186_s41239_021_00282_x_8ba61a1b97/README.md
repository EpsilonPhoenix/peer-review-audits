# Audit Report: Emergency remote teaching in higher education: mapping the first global online semester

## Executive Summary

- **Paper ID:** `10_1186_s41239_021_00282_x_8ba61a1b97`
- **Status:** `in_review`
- **Authors:** Melissa Bond, Svenja Bedenlier, Victoria I. Marín, Marion Händel
- **Year:** 2021
- **Venue:** International Journal of Educational Technology in Higher Education
- **Discipline:** Social Sciences
- **DOI:** `10.1186/s41239-021-00282-x`
- **PMCID:** `PMC8403509`
- **Paper Type:** `meta_analysis`
- **Identification Strategy:** Systematic mapping review of 282 primary empirical studies with narrative synthesis, descriptive frequency tabulation, and Leximancer computer-assisted content analysis; no causal identification strategy or pooled effect-size estimation
- **Generated At:** 2026-12-18 02:25:47 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 7 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 1 |
| Total Tickets | 8 |
| Deterministic Forensics Flags | 2 |
| Flags by Severity | high: 1, medium: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Section 2.3 Inclusion/exclusion criteria; Fig. 1 PRISMA diagram] (Tables: Table 3 (table_3), Fig. 1 PRISMA diagram): The mapping review collates 282 primary empirical studies of higher-education teaching and learning during the first COVID-19 semester in 2020, identified from 11,686 yielded items after screening and full-text assessment.
  > describes the characteristics of 282 primary empirical studies.
- **`C2`** [Section 3.2.4.1 Approach and study design; Section 3.2.4.2 Data collection and analysis] (Tables: Table 21 (table_21), Appendix H data analysis methods (table_21/table_22)): Included studies were predominantly quantitative in approach descriptors as reported, overwhelmingly cross-sectional, and most commonly analysed with descriptive statistics.
  > The vast majority were cross-sectional studies (92.2%, n = 260) and thereby provide an overview on the situation under consideration.
- **`C3`** [Abstract; Section 3.2.2 Sample focus; Section 3.2.6 Study focus, Table 8] (Tables: Table 8 (table_5), Appendix D participant focus (table_16, table_17)): Studies focused predominantly on students, especially undergraduates, and the leading topic was student perceptions of online learning.
  > higher education students (see Appendix D), especially undergraduates (46.1%, n = 130).
- **`C4`** [Section 3.1.1 Where, when and by whom were studies published; Section 3.2.3 Discipline and education setting, Table 6; Fig. 2] (Tables: Table 6 (table_3_2), Table 4 (table_2)): Participant disciplines were concentrated in Health & Welfare and Natural Sciences, Mathematics & Statistics, while author affiliations spanned 73 countries with the United States most prevalent.
  > The most researched disciplines were Health & Welfare (27.3%), followed by Natural Sciences, Mathematics & Statistics (24.1%) and Education (16%).
- **`C5`** [Abstract; Section 3.3 Technology use for emergency remote teaching; Fig. 6] (Tables: Appendix tool counts (table_25), Fig. 6 co-occurrence matrix, Appendix B tool typology (table_13)): Synchronous collaboration tools, especially video conferencing, were the most frequently reported educational technology for emergency remote teaching, commonly combined with text-based and multimodal production tools.
  > The most often mentioned type of tools were synchronous collaboration tools, especially video conferencing systems (e.g. Zoom, Teams, Google Meet, etc.) (51.8%, see Appendix I).

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_ca61d22250a9` | `sample_drift` | `HIGH` | sec:results | max_N=400 | min_analysis_N=262 (-138, -34.5%) | Unexplained sample size drop from 400 (sec:methods_5) to 262 (sec:results): drop of 138 observations (34.5%) with no nearby exclusion/attrition explanation. (`400 participants (sec:methods_5) -> n = 262 (sec:results)`) |
| `flg_a7273432e21e` | `table_math` | `MEDIUM` | table:table_24 | expected 100% | 9.20% | Percentage column 'N Studies [%]' in table_24 sums to 9.20% instead of 100% (tolerance ±1.15%). (`Column 'N Studies [%]' percentages (23 rows)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 7)

### [MEDIUM] Co-occurrence percentages in Section 3.3 use an undefined denominator and overstate shares of synchronous-tool studies (`tkt_6a5d99c0ae00`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.3 says synchronous collaboration tools were combined with text-based tools in 86% of all possible cases, with multimodal production tools in 81%, and with social networking tools in 77%, and then describes these as much or strikingly higher than in pre-pandemic research. The paper never defines what 'all possible cases' means. Read naturally, as a share of the 146 studies that used synchronous tools, those figures are impossible: 86% of 146 would be about 126 studies, but only 90 studies used text-based tools at all, and 77% of 146 would be about 112 studies, but only 40 used social networking tools. Recounting the study-by-study list in Appendix A shows the overlaps are 77, 79, 31 and 80 studies. Those overlaps are 86%, 81%, 77% and 68% of the smaller of each pair of tool counts, but only 53%, 54%, 21% and 55% of the synchronous-tool studies. Presenting the smaller-group figures without defining the denominator therefore makes the combinations with synchronous tools look far more common among synchronous-tool studies than they are, and it makes the comparisons with pre-pandemic percentages hard to interpret from the paper alone. The main finding that synchronous tools were the most frequent single tool type is unaffected, but this part of the evidence for how tools were combined is distorted.

**Evidence Anchors:**
- **Location:** Section 3.3 Technology use for emergency remote teaching, co-occurrence paragraph (`text`)
> used with other technology types, being combined with text-based tools in 86% of all possible
- **Location:** Section 3.3 Technology use for emergency remote teaching, co-occurrence paragraph (`text`)
> cases, with multimodal production tools in 81% of all possible cases, and with social
- **Location:** Appendix J, synchronous collaboration tools row (`table`)
> | Synchronous collaboration tools | 146 |  | 51.8 |
- **Location:** Appendix J, social networking tools row (`table`)
> | Social networking tools | 40 |  | 14.2 |

**Math / Logic Trace:**

Appendix J counts: synchronous collaboration tools 146, text-based 90, multimodal 98, social networking 40, LMS 117 (out of 282). Appendix A recount overlaps with synchronous tools: text-based 77, multimodal 79, social networking 31, LMS 80. Shares of the 146 synchronous-tool studies are 77/146=52.7%, 79/146=54.1%, 31/146=21.2% and 80/146=54.8%. Shares of the smaller group in each pair are 77/90=85.6%, 79/98=80.6%, 31/40=77.5% and 80/117=68.4%, matching the reported 86%, 81%, 77% and 68%. If the reported percentages were shares of synchronous-tool studies they would imply 125.6, 118.3 and 112.4 studies for the first three pairs, exceeding the total number of studies using the other tool (90, 98 and 40), which is impossible. The paper does not define 'all possible cases' as the smaller group, so the percentages are undefined and misleading in context.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.3 says synchronous collaboration tools were combined with text-based tools in 86% of all possible cases, with multimodal production tools in 81%, and with social networking tools in 77%, and then describes these as much or strikingly higher than in pre-pandemic research. The paper never defines what 'all possible cases' means. Read naturally, as a share of the 146 studies that used synchronous tools, those figures are impossible: 86% of 146 would be about 126 studies, but only 90 studies used text-based tools at all, and 77% of 146 would be about 112 studies, but only 40 used social networking tools. Recounting the study-by-study list in Appendix A shows the overlaps are 77, 79, 31 and 80 studies. Those overlaps are 86%, 81%, 77% and 68% of the smaller of each pair of tool counts, but only 53%, 54%, 21% and 55% of the synchronous-tool studies. Presenting the smaller-group figures without defining the denominator therefore makes the combinations with synchronous tools look far more common among synchronous-tool studies than they are, and it makes the comparisons with pre-pandemic percentages hard to interpret from the paper alone. The main finding that synchronous tools were the most frequent single tool type is unaffected, but this part of the evidence for how tools were combined is distorted.
  - **Anchor (Section 3.3 Technology use for emergency remote teaching, co-occurrence paragraph, `text`):**
    > used with other technology types, being combined with text-based tools in 86% of all possible
  - **Anchor (Section 3.3 Technology use for emergency remote teaching, co-occurrence paragraph, `text`):**
    > cases, with multimodal production tools in 81% of all possible cases, and with social
  - **Anchor (Appendix J, synchronous collaboration tools row, `table`):**
    > | Synchronous collaboration tools | 146 |  | 51.8 |
  - **Anchor (Appendix J, social networking tools row, `table`):**
    > | Social networking tools | 40 |  | 14.2 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified by recounting the study-by-study Appendix A technology codes (merged split Vlasova continuation row). The recount reproduces every Appendix J marginal exactly (synchronous collaboration tools 146, LMS 117, multimodal production tools 98, text-based tools 90, social networking tools 40, out of 282) and gives synchronous-tool overlaps of 77 with text-based tools, 79 with multimodal production tools, 31 with social networking tools and 80 with LMS. Those overlaps are 77/90=85.6%, 79/98=80.6%, 31/40=77.5% and 80/117=68.4% of the smaller/other tool group, matching the reported 86%, 81%, 77% and 68%, but only 77/146=52.7%, 79/146=54.1%, 31/146=21.2% and 80/146=54.8% of the 146 synchronous-tool studies. Read as shares of synchronous-tool studies, as the sentence subject suggests, the reported figures are impossible: 86% of 146 is about 126 studies although only 90 used text-based tools at all, and 77% of 146 is about 112 although only 40 used social networking tools. I searched the full text, Discussion, Limitations and the Fig. 6 note: the phrase 'all possible cases' appears only in this paragraph and is never defined as the smaller/other tool's total, and the Fig. 6 note defines only abbreviations. The percentages are therefore undefined in the paper and materially overstate how common these combinations were among synchronous-tool studies, and the pre-pandemic comparisons built on them cannot be interpreted from the paper alone. The main finding that synchronous tools were the most frequent single type is unaffected, consistent with a major flaw in this part of the evidence.
  - **Anchor (Section 3.3 Technology use for emergency remote teaching, co-occurrence paragraph, `text`):**
    > used with other technology types, being combined with text-based tools in 86% of all possible
  - **Anchor (Section 3.3 Technology use for emergency remote teaching, co-occurrence paragraph, `text`):**
    > cases, with multimodal production tools in 81% of all possible cases, and with social
  - **Anchor (Appendix J, synchronous collaboration tools row, `table`):**
    > | Synchronous collaboration tools | 146 |  | 51.8 |
  - **Anchor (Appendix J, text-based tools row, `table`):**
    > | Text-based tools | 90 |  | 31.9 |
  - **Anchor (Appendix J, multimodal production tools row, `table`):**
    > | Multimodal production tools | 98 |  | 34.8 |
  - **Anchor (Appendix J, social networking tools row, `table`):**
    > | Social networking tools | 40 |  | 14.2 |
  - **Anchor (Section 3.3 Technology use for emergency remote teaching, pre-pandemic comparison, `text`):**
    > tools and LMS (68%) was strikingly higher than that found in the review by Bond et al. (2020),
  - **Anchor (Fig. 6 caption, Section 3.3 / Discussion, `text`):**
    > Fig. 6. Co-occurrence of tools across the sample (n = 282).

### [MEDIUM] Combined surveys-and-grades count in Section 3.2.4.2 uses the total for grades alone (`tkt_d5cf773ab3bf`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.2.4.2 describes the most common combinations of data-collection methods and gives surveys plus student grades as 7.4% (n = 21). Appendix G shows that 21 studies used student grades in total, but only 14 used both surveys and student grades; 14 of 282 is 5.0%. The combined category is still the second most common combination, but its size is overstated by 7 studies.

**Evidence Anchors:**
- **Location:** Section 3.2.4.2 Data collection and analysis (`text`)
> followed by surveys and student grades (7.4%, n
> = 21)
- **Location:** Appendix G, crosstabulation of data collection methods (`table`)
> | Survey |  |  | FG |  |  | SSI |  |  | D/T |  |  | Grades |  |  | AD |  |  | DB |  |  | I (U) |  |  | FN |  |  | IDI |  |  | OBS |  |  | EI |  |
- **Location:** Appendix G, crosstabulation of data collection methods, Survey row (`table`)
> Survey |  | 234 |  | 6 |  |  | 16 |  |  | 4 |  |  | 14 |  |  | 8 |  |  | 1 |  |  | 6 |  |  | 1 |  |  | 2 |  |  | 0 |  |  | 0 |  |
- **Location:** Appendix G, data collection methods list (`table`)
> Student grades | 21

**Math / Logic Trace:**

Appendix G total for student grades = 21 studies (21/282 = 7.4%). In the Appendix G crosstabulation, the Survey row entry under Grades is 14, and the Grades row entry under Survey is also 14. The combined surveys-and-grades group is therefore 14 studies, i.e. 14/282 = 5.0%, not 21 studies (7.4%). The text figure reuses the grades-alone total.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.2.4.2 describes the most common combinations of data-collection methods and gives surveys plus student grades as 7.4% (n = 21). Appendix G shows that 21 studies used student grades in total, but only 14 used both surveys and student grades; 14 of 282 is 5.0%. The combined category is still the second most common combination, but its size is overstated by 7 studies.
  - **Anchor (Section 3.2.4.2 Data collection and analysis, `text`):**
    > followed by surveys and student grades (7.4%, n
    > = 21)
  - **Anchor (Appendix G, crosstabulation of data collection methods, `table`):**
    > | Survey |  |  | FG |  |  | SSI |  |  | D/T |  |  | Grades |  |  | AD |  |  | DB |  |  | I (U) |  |  | FN |  |  | IDI |  |  | OBS |  |  | EI |  |
  - **Anchor (Appendix G, crosstabulation of data collection methods, Survey row, `table`):**
    > Survey |  | 234 |  | 6 |  |  | 16 |  |  | 4 |  |  | 14 |  |  | 8 |  |  | 1 |  |  | 6 |  |  | 1 |  |  | 2 |  |  | 0 |  |  | 0 |  |
  - **Anchor (Appendix G, data collection methods list, `table`):**
    > Student grades | 21
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in Section 3.2.4.2 and Appendix G (data-collection list and crosstabulation, tables 19-20). Student grades total 21 studies, but the Survey x Grades cell is 14 (symmetric in the Grades row), i.e. 14/282=5.0%, not the combined 21 (7.4%) stated in the text. I found no footnote, Discussion or Limitations explanation that redefines the combined category; the 7.4% figure is the grades-alone total reused for the combination. Minor only: it remains the second-largest combination.
  - **Anchor (Section 3.2.4.2 Data collection and analysis, `text`):**
    > followed by surveys and student grades (7.4%, n
    > = 21)
  - **Anchor (Appendix G, crosstabulation of data collection methods, `table`):**
    > | Survey |  |  | FG |  |  | SSI |  |  | D/T |  |  | Grades |  |  | AD |  |  | DB |  |  | I (U) |  |  | FN |  |  | IDI |  |  | OBS |  |  | EI |  |
  - **Anchor (Appendix G, crosstabulation of data collection methods, Survey row, `table`):**
    > Survey |  | 234 |  | 6 |  |  | 16 |  |  | 4 |  |  | 14 |  |  | 8 |  |  | 1 |  |  | 6 |  |  | 1 |  |  | 2 |  |  | 0 |  |  | 0 |  |
  - **Anchor (Appendix G, data collection methods list, `table`):**
    > Student grades | 21

### [MEDIUM] Interview share in Section 3.2.4.2 counts semi-structured interviews only (`tkt_d9d209cfad95`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.2.4.2 says studies were followed by interviews at 14.5%. That percentage matches semi-structured interviews alone (41 studies). Appendix G also lists interviews not specified (10), in-depth interviews (3) and expert interviews (1), with no overlaps between interview types in the crosstabulation, giving 55 studies (19.5%) using interviews of some kind. In the same paragraph the combined surveys-plus-interviews figure of 24 does aggregate the subtypes (16 + 6 + 2), so the headline figure is inconsistent with the paper's own combined calculation.

**Evidence Anchors:**
- **Location:** Section 3.2.4.2 Data collection and analysis (`text`)
> followed by interviews
> (14.5%) and students grades (7.4%)
- **Location:** Appendix G, data collection methods list (`table`)
> Semi-structured interviews | 41
- **Location:** Appendix G, data collection methods list (`table`)
> Interviews (not specified) | 10
- **Location:** Appendix G, data collection methods list (`table`)
> In-depth interviews | 3
- **Location:** Appendix G, data collection methods list (`table`)
> Expert interviews | 1
- **Location:** Section 3.2.4.2 Data collection and analysis (`text`)
> surveys and interviews (8.5%, n = 24)
- **Location:** Appendix G, crosstabulation of data collection methods, Survey row (`table`)
> Survey |  | 234 |  | 6 |  |  | 16 |  |  | 4 |  |  | 14 |  |  | 8 |  |  | 1 |  |  | 6 |  |  | 1 |  |  | 2 |  |  | 0 |  |  | 0 |  |

**Math / Logic Trace:**

Interview subtypes in Appendix G: 41 + 10 + 3 + 1 = 55 distinct studies (all pairwise overlaps between interview subtypes are zero in the crosstabulation), i.e. 55/282 = 19.5%. The stated 14.5% equals 41/282, the semi-structured subtype alone. Combined surveys-and-interviews in the text is 24 (8.5%); the crosstabulation Survey row gives 16 with semi-structured, 6 with unspecified and 2 with in-depth interviews, totalling 24, confirming that subtypes are aggregated for the combined figure but not for the headline interview share.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.2.4.2 says studies were followed by interviews at 14.5%. That percentage matches semi-structured interviews alone (41 studies). Appendix G also lists interviews not specified (10), in-depth interviews (3) and expert interviews (1), with no overlaps between interview types in the crosstabulation, giving 55 studies (19.5%) using interviews of some kind. In the same paragraph the combined surveys-plus-interviews figure of 24 does aggregate the subtypes (16 + 6 + 2), so the headline figure is inconsistent with the paper's own combined calculation.
  - **Anchor (Section 3.2.4.2 Data collection and analysis, `text`):**
    > followed by interviews
    > (14.5%) and students grades (7.4%)
  - **Anchor (Appendix G, data collection methods list, `table`):**
    > Semi-structured interviews | 41
  - **Anchor (Appendix G, data collection methods list, `table`):**
    > Interviews (not specified) | 10
  - **Anchor (Appendix G, data collection methods list, `table`):**
    > In-depth interviews | 3
  - **Anchor (Appendix G, data collection methods list, `table`):**
    > Expert interviews | 1
  - **Anchor (Section 3.2.4.2 Data collection and analysis, `text`):**
    > surveys and interviews (8.5%, n = 24)
  - **Anchor (Appendix G, crosstabulation of data collection methods, Survey row, `table`):**
    > Survey |  | 234 |  | 6 |  |  | 16 |  |  | 4 |  |  | 14 |  |  | 8 |  |  | 1 |  |  | 6 |  |  | 1 |  |  | 2 |  |  | 0 |  |  | 0 |  |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in Section 3.2.4.2 and Appendix G. The stated 14.5% equals semi-structured interviews alone (41/282). The other interview subtypes are 10 unspecified + 3 in-depth + 1 expert, with zero pairwise overlaps among interview subtypes in the crosstabulation, giving 55 distinct studies (19.5%) using any interview type. The same paragraph's combined surveys-and-interviews n=24 aggregates subtypes (16 semi-structured + 6 unspecified + 2 in-depth + 0 expert), proving the authors use 'interviews' as an umbrella there; no Discussion/Limitations/footnote defence explains using only the semi-structured subtype for the headline share.
  - **Anchor (Section 3.2.4.2 Data collection and analysis, `text`):**
    > followed by interviews
    > (14.5%) and students grades (7.4%)
  - **Anchor (Appendix G, data collection methods list, `table`):**
    > Semi-structured interviews | 41
  - **Anchor (Appendix G, data collection methods list, `table`):**
    > Interviews (not specified) | 10
  - **Anchor (Appendix G, data collection methods list, `table`):**
    > In-depth interviews | 3
  - **Anchor (Appendix G, data collection methods list, `table`):**
    > Expert interviews | 1
  - **Anchor (Section 3.2.4.2 Data collection and analysis, `text`):**
    > surveys and interviews (8.5%, n = 24)
  - **Anchor (Appendix G, crosstabulation of data collection methods, Survey row, `table`):**
    > Survey |  | 234 |  | 6 |  |  | 16 |  |  | 4 |  |  | 14 |  |  | 8 |  |  | 1 |  |  | 6 |  |  | 1 |  |  | 2 |  |  | 0 |  |  | 0 |  |

### [MEDIUM] Appendix H counts some studies both as not described and under named analysis methods (`tkt_03c05dc6c3b8`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Appendix H lists 23 studies whose analysis was not explicitly mentioned or described, and the main text reports the same group as 8.2%. The Appendix H crosstabulation nevertheless also places 15 of those studies under descriptive statistics, 6 under qualitative analysis and 1 under inferential statistics, with no explanation of how a study can be in the not-described group and a named-methods group at the same time. Removing the 15 descriptive-statistics overlaps would still leave descriptive statistics as the largest analysis category, so the main ranking is unchanged.

**Evidence Anchors:**
- **Location:** Section 3.2.4.2 Data collection and analysis (`text`)
> 8.2% did not
> explicitly mention in their report, how they undertook their analysis.
- **Location:** Appendix H, data analysis methods list (`table`)
> Not explicitly mentioned in the article | 23
- **Location:** Appendix H, crosstabulation of data analysis methods, header row (`table`)
> | QA |  |  | DS |  |  | IS |  |  | CA |  |  | CLU |  |  | N/M |  |  | PA |  |  | MLA |  |  | AHP |  |
- **Location:** Appendix H, crosstabulation of data analysis methods, N/M row (`table`)
> N/M | 6 |  |  | 15 |  |  | 1 |  |  | 0 |  |  | 0 |  |  |  | 23 |  | 0 |  |  | 0 |  |  | 0 |  |
- **Location:** Appendix H, crosstabulation note (`table`)
> N/M = Not explicitly described in the study

**Math / Logic Trace:**

Appendix H gives the not-mentioned group as 23 studies (23/282 = 8.2%). Its crosstabulation N/M row reads 6 under QA (qualitative analysis), 15 under DS (descriptive statistics) and 1 under IS (inferential statistics), against a diagonal total of 23. At least 15 of the 23 not-mentioned studies (65.2%) are therefore simultaneously counted as using descriptive statistics. Descriptive statistics total 227; without those 15 overlapping studies it would be 212 (75.2%), still the largest category, so this is a coding-consistency problem rather than a change to the headline ranking.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Appendix H lists 23 studies whose analysis was not explicitly mentioned or described, and the main text reports the same group as 8.2%. The Appendix H crosstabulation nevertheless also places 15 of those studies under descriptive statistics, 6 under qualitative analysis and 1 under inferential statistics, with no explanation of how a study can be in the not-described group and a named-methods group at the same time. Removing the 15 descriptive-statistics overlaps would still leave descriptive statistics as the largest analysis category, so the main ranking is unchanged.
  - **Anchor (Section 3.2.4.2 Data collection and analysis, `text`):**
    > 8.2% did not
    > explicitly mention in their report, how they undertook their analysis.
  - **Anchor (Appendix H, data analysis methods list, `table`):**
    > Not explicitly mentioned in the article | 23
  - **Anchor (Appendix H, crosstabulation of data analysis methods, header row, `table`):**
    > | QA |  |  | DS |  |  | IS |  |  | CA |  |  | CLU |  |  | N/M |  |  | PA |  |  | MLA |  |  | AHP |  |
  - **Anchor (Appendix H, crosstabulation of data analysis methods, N/M row, `table`):**
    > N/M | 6 |  |  | 15 |  |  | 1 |  |  | 0 |  |  | 0 |  |  |  | 23 |  | 0 |  |  | 0 |  |  | 0 |  |
  - **Anchor (Appendix H, crosstabulation note, `table`):**
    > N/M = Not explicitly described in the study
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in Appendix H (table 22). 'Not explicitly mentioned/described' totals 23 studies (8.2%), yet its crosstabulation row also places 6 of them under qualitative analysis, 15 under descriptive statistics and 1 under inferential statistics (diagonal 23), symmetrically reflected in those rows. The Appendix H note defines N/M as not explicitly described and no text/footnote/Discussion passage explains simultaneous coding as both undescribed and under a named method. Minor: removing the 15 descriptive overlaps leaves 212 descriptive-statistics studies, still the largest category.
  - **Anchor (Section 3.2.4.2 Data collection and analysis, `text`):**
    > 8.2% did not
    > explicitly mention in their report, how they undertook their analysis.
  - **Anchor (Appendix H, data analysis methods list, `table`):**
    > Not explicitly mentioned in the article | 23
  - **Anchor (Appendix H, crosstabulation of data analysis methods, header row, `table`):**
    > | QA |  |  | DS |  |  | IS |  |  | CA |  |  | CLU |  |  | N/M |  |  | PA |  |  | MLA |  |  | AHP |  |
  - **Anchor (Appendix H, crosstabulation of data analysis methods, N/M row, `table`):**
    > N/M | 6 |  |  | 15 |  |  | 1 |  |  | 0 |  |  | 0 |  |  |  | 23 |  | 0 |  |  | 0 |  |  | 0 |  |
  - **Anchor (Appendix H, crosstabulation note, `table`):**
    > N/M = Not explicitly described in the study

### [LOW] Appendix J gives 41.8% for learning management systems instead of 41.5% (`tkt_6e6270c82b19`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Appendix J, the row for learning management systems (LMS) lists 117 studies out of 282 but gives the share as 41.8%. The correct share is 117 divided by 282, which is 41.5% when rounded to one decimal place, and that is the figure the main text in Section 3.3 correctly uses. The appendix figure is therefore too high by 0.3 percentage points. This is a small, localised table error: it does not change the ranking of tool types and does not change the main conclusion that synchronous collaboration tools were most frequent, so its impact is minor.

**Evidence Anchors:**
- **Location:** Appendix J (Technology used based on Bower's typology, n = 282), LMS row (`table`)
> | LMS | 117 |  | 41.8 |
- **Location:** Section 3.3 Technology use for emergency remote teaching (`text`)
> popular in these publications (41.5%), which is in line with the use of the main institutional
- **Location:** Appendix J heading (`appendix`)
> ## Appendix J. Technology used based on Bower’s (2016) typology (n = 282)

**Math / Logic Trace:**

117 / 282 * 100 = 41.4894%, which rounds to 41.5%. Appendix J reports 41.8%, an error of +0.3 percentage points. Section 3.3 reports 41.5% for the same 117 studies, confirming 41.5% is the intended correct value. Every other percentage in Appendix J recomputes correctly from its count out of 282.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Appendix J, the row for learning management systems (LMS) lists 117 studies out of 282 but gives the share as 41.8%. The correct share is 117 divided by 282, which is 41.5% when rounded to one decimal place, and that is the figure the main text in Section 3.3 correctly uses. The appendix figure is therefore too high by 0.3 percentage points. This is a small, localised table error: it does not change the ranking of tool types and does not change the main conclusion that synchronous collaboration tools were most frequent, so its impact is minor.
  - **Anchor (Appendix J (Technology used based on Bower's typology, n = 282), LMS row, `table`):**
    > | LMS | 117 |  | 41.8 |
  - **Anchor (Section 3.3 Technology use for emergency remote teaching, `text`):**
    > popular in these publications (41.5%), which is in line with the use of the main institutional
  - **Anchor (Appendix J heading, `appendix`):**
    > ## Appendix J. Technology used based on Bower’s (2016) typology (n = 282)
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. Appendix J is headed n=282 and its LMS row lists 117 studies at 41.8%, but 117/282*100=41.4894%, which rounds to 41.5% — the figure Section 3.3 correctly gives for the same count. The appendix value is therefore 0.3 percentage points too high. No defence exists in the Discussion, Limitations, footnotes or appendix heading: the stated denominator is 282, and the other Appendix J rows recompute correctly on 282 (for example 146/282=51.8%), so a different denominator such as 280, which would give 117/280=41.8% for LMS, would contradict those rows (146/280=52.1%, not the reported 51.8%). This is a small localised table error that does not change tool rankings or the main conclusion, consistent with the reviewer's minor impact tier.
  - **Anchor (Appendix J (Technology used based on Bower's typology, n = 282), LMS row, `table`):**
    > | LMS | 117 |  | 41.8 |
  - **Anchor (Section 3.3 Technology use for emergency remote teaching, `text`):**
    > popular in these publications (41.5%), which is in line with the use of the main institutional
  - **Anchor (Appendix J heading, `appendix`):**
    > ## Appendix J. Technology used based on Bower’s (2016) typology (n = 282)
  - **Anchor (Appendix J, synchronous collaboration tools row, `table`):**
    > | Synchronous collaboration tools | 146 |  | 51.8 |

### [LOW] Discipline totals in Table 6 do not match the study-by-study list for two small fields (`tkt_972b095b96f1`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `code_table_mismatch`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 6 reports Social Sciences, Journalism and Information in 26 studies and Other in 2 studies. Recounting the discipline entries for all 282 studies in the study-by-study list in Appendix A gives 25 for Social Sciences and 1 for Other (the Barrera et al. study); the other nine Table 6 discipline counts match the list exactly. The two differing fields are small and their percentages would change only slightly (Social Sciences 9.2% to 8.9%, Other 0.7% to 0.4% on the list recount), and the leading disciplines are unaffected.

**Evidence Anchors:**
- **Location:** Table 6, researched disciplines in the corpus (`table`)
> Social Sciences, Journalism & Information | 26 | 9.2
- **Location:** Table 6, researched disciplines in the corpus (`table`)
> Other | 2 | 0.7
- **Location:** Appendix A, study-by-study list (`table`)
> | Barrera et al. | S & C America | Colombia | S, T, SS | 2,432 | N/S | Edu, Eng, B, SSci, ICT, Other | N/S |
- **Location:** Appendix A, study-by-study list (`table`)
> | Händel et al. | Europe | Germany | S | 1,826 | UG, PG | A&H, NSM, H&W, Eng, B, SSci | D |
- **Location:** Appendix A, study-by-study list (`table`)
> | Watermeyer et al. | Europe | United Kingdom | T | 1148 | - | Edu, A&H, NSM, H&W, Eng, B, ICT, Ag | N/S |

**Math / Logic Trace:**

Counting discipline tokens across the 282 Appendix A entries (a study can have several disciplines) gives: Health & Welfare 77, Natural Science/Maths/Statistics 68, not specified 66, Education 45, Arts & Humanities 40, Engineering 30, Business 26, Social Sciences 25, ICT 16, Agriculture 2 and Other 1. Table 6 matches every count except Social Sciences (26 in Table 6 versus 25 in the list) and Other (2 versus 1; only Barrera et al. carries Other in the list). Percentages on a denominator of 282 would be 8.9% and 0.4% on the list recount, versus 9.2% and 0.7% in Table 6.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 6 reports Social Sciences, Journalism and Information in 26 studies and Other in 2 studies. Recounting the discipline entries for all 282 studies in the study-by-study list in Appendix A gives 25 for Social Sciences and 1 for Other (the Barrera et al. study); the other nine Table 6 discipline counts match the list exactly. The two differing fields are small and their percentages would change only slightly (Social Sciences 9.2% to 8.9%, Other 0.7% to 0.4% on the list recount), and the leading disciplines are unaffected.
  - **Anchor (Table 6, researched disciplines in the corpus, `table`):**
    > Social Sciences, Journalism & Information | 26 | 9.2
  - **Anchor (Table 6, researched disciplines in the corpus, `table`):**
    > Other | 2 | 0.7
  - **Anchor (Appendix A, study-by-study list, `table`):**
    > | Barrera et al. | S & C America | Colombia | S, T, SS | 2,432 | N/S | Edu, Eng, B, SSci, ICT, Other | N/S |
  - **Anchor (Appendix A, study-by-study list, `table`):**
    > | Händel et al. | Europe | Germany | S | 1,826 | UG, PG | A&H, NSM, H&W, Eng, B, SSci | D |
  - **Anchor (Appendix A, study-by-study list, `table`):**
    > | Watermeyer et al. | Europe | United Kingdom | T | 1148 | - | Edu, A&H, NSM, H&W, Eng, B, ICT, Ag | N/S |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recounted all 282 Appendix A study rows (excluding the 8 note rows in tables 6-12) by discipline token: Health & Welfare 77, Natural Science/Maths/Statistics 68, not specified 66, Education 45, Arts & Humanities 40, Engineering 30, Business 26, Social Sciences 25, ICT 16, Agriculture 2, Other 1. This matches Table 6 exactly except Social Sciences (Table 6: 26 vs list: 25) and Other (Table 6: 2 vs list: 1, only Barrera et al. carrying Other). As framed, it is a source-vs-source mismatch within the paper; percentages would be 8.9% and 0.4% on the list recount, leading disciplines unaffected.
  - **Anchor (Table 6, researched disciplines in the corpus, `table`):**
    > Social Sciences, Journalism & Information | 26 | 9.2
  - **Anchor (Table 6, researched disciplines in the corpus, `table`):**
    > Other | 2 | 0.7
  - **Anchor (Appendix A, study-by-study list, `table`):**
    > | Barrera et al. | S & C America | Colombia | S, T, SS | 2,432 | N/S | Edu, Eng, B, SSci, ICT, Other | N/S |
  - **Anchor (Appendix A, study-by-study list, `table`):**
    > | Händel et al. | Europe | Germany | S | 1,826 | UG, PG | A&H, NSM, H&W, Eng, B, SSci | D |
  - **Anchor (Appendix A, study-by-study list, `table`):**
    > | Watermeyer et al. | Europe | United Kingdom | T | 1148 | - | Edu, A&H, NSM, H&W, Eng, B, ICT, Ag | N/S |

### [LOW] Sample-size bands in Appendix E do not match the per-study numbers in Appendix A (`tkt_142c7bcdddb6`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `code_table_mismatch`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Appendix E bands the 282 studies by number of participants, and Section 3.2.2 highlights that 25.2% (71 studies) had more than 400 participants. Banding the per-study participant numbers printed in Appendix A instead gives 72 studies with more than 400, 50 with 51-100, 43 with 101-200 and 20 with 301-400, each differing by one study from Appendix E, although both total 282 and the small-study and not-clear counts agree. The large-study share would be 25.5% on the list recount rather than 25.2%, leaving the broad sample-size picture unchanged.

**Evidence Anchors:**
- **Location:** Appendix E, number of participants per study (`table`)
> 51-100 | 49 | 17.4
- **Location:** Appendix E, number of participants per study (`table`)
> 101-200 | 44 | 15.6
- **Location:** Appendix E, number of participants per study (`table`)
> 301-400 | 21 | 7.4
- **Location:** Appendix E, number of participants per study (`table`)
> More | 71 | 25.2
- **Location:** Section 3.2.2 Sample focus (`text`)
> 25.2% of the studies
> can be considered large, with more than 400 participants
- **Location:** Appendix A, study-by-study list, header (`table`)
> | Author | Continent | Country | Participants | # Participants | Study level | Discipline | Technology used |

**Math / Logic Trace:**

Applying the Appendix E bands (1-25, 26-50, 51-100, 101-200, 201-300, 301-400, more than 400, not clear) to the 282 participant numbers in Appendix A gives 46, 28, 50, 43, 19, 20, 72 and 4. Appendix E reports 46, 28, 49, 44, 19, 21, 71 and 4. Four bands differ by exactly one study each (relative differences +1, -1, +1, -1 in band order from 51-100 upward), consistent with two studies falling one band apart between the list and the bands; both sources total 282 studies.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Appendix E bands the 282 studies by number of participants, and Section 3.2.2 highlights that 25.2% (71 studies) had more than 400 participants. Banding the per-study participant numbers printed in Appendix A instead gives 72 studies with more than 400, 50 with 51-100, 43 with 101-200 and 20 with 301-400, each differing by one study from Appendix E, although both total 282 and the small-study and not-clear counts agree. The large-study share would be 25.5% on the list recount rather than 25.2%, leaving the broad sample-size picture unchanged.
  - **Anchor (Appendix E, number of participants per study, `table`):**
    > 51-100 | 49 | 17.4
  - **Anchor (Appendix E, number of participants per study, `table`):**
    > 101-200 | 44 | 15.6
  - **Anchor (Appendix E, number of participants per study, `table`):**
    > 301-400 | 21 | 7.4
  - **Anchor (Appendix E, number of participants per study, `table`):**
    > More | 71 | 25.2
  - **Anchor (Section 3.2.2 Sample focus, `text`):**
    > 25.2% of the studies
    > can be considered large, with more than 400 participants
  - **Anchor (Appendix A, study-by-study list, header, `table`):**
    > | Author | Continent | Country | Participants | # Participants | Study level | Discipline | Technology used |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently re-banded the 282 per-study participant numbers in Appendix A (tables 6-12, excluding note rows; the three 'N/S' entries plus the ambiguous Vlasova entry account for the 4 'Not clear' studies in Appendix E). Recount gives 46, 28, 50, 43, 19, 20, 72, 4 across 1-25/26-50/51-100/101-200/201-300/301-400/>400/not-clear, versus Appendix E's 46, 28, 49, 44, 19, 21, 71, 4. Four bands differ by one study (both totals 282); large studies would be 72/282=25.5% rather than 71 (25.2%). No footnote explains the discrepancy; broad sample-size picture unchanged, hence minor.
  - **Anchor (Appendix E, number of participants per study, `table`):**
    > 51-100 | 49 | 17.4
  - **Anchor (Appendix E, number of participants per study, `table`):**
    > 101-200 | 44 | 15.6
  - **Anchor (Appendix E, number of participants per study, `table`):**
    > 301-400 | 21 | 7.4
  - **Anchor (Appendix E, number of participants per study, `table`):**
    > More | 71 | 25.2
  - **Anchor (Section 3.2.2 Sample focus, `text`):**
    > 25.2% of the studies
    > can be considered large, with more than 400 participants
  - **Anchor (Appendix A, study-by-study list, header, `table`):**
    > | Author | Continent | Country | Participants | # Participants | Study level | Discipline | Technology used |


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 1)

Preserved for precision auditing, false-positive analysis, and prompt tuning.

<details>
<summary>Expand 1 withdrawn ticket(s)</summary>

### [LOW] Education-setting breakdown in Section 3.2.3 accounts for only 269 of 282 studies (`tkt_33bbb7ad3f25`)

- **Verdict:** `WITHDRAWN`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.2.3 breaks studies down by setting as 115 not from a specific course, discipline or department, 61 within a specific department, 75 course-specific, and 6.4% within a discipline or a specific study programme (the only whole number that rounds to 6.4% of 282 is 18). Those groups sum to 269 studies (95.4%), leaving 13 studies (4.6%) with no named setting in the paragraph, and course-specific studies (75) are in fact more common than department studies (61) although the department group is presented first after the general group. The leading general/perceptions group is unaffected.

**Evidence Anchors:**
- **Location:** Section 3.2.3 Discipline and education setting (`text`)
> In 40.8% of studies (n = 115), research was conducted with participants who were not sourced
> from a specific course, discipline or department, but generally investigated perceptions of
> teaching and learning in Summer 2020, followed by studies within a specific department
> (21.6%, n = 61). Course-specific research accounts for 26.6% (n = 75) of the studies, and 6.4%
> of the studies were conducted within a discipline or a specific study program (5%).

**Math / Logic Trace:**

115/282 = 40.8%, 61/282 = 21.6% and 75/282 = 26.6%, matching the text. For the final group, 18/282 = 6.4% and no other whole number rounds to 6.4%, so the group contains 18 studies. Total accounted for: 115 + 61 + 75 + 18 = 269 of 282 (95.4%); 13 studies (4.6%) are not assigned to any named category in the paragraph. The size order of the named groups is general (115), course-specific (75), department (61), discipline/programme (18).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.2.3 breaks studies down by setting as 115 not from a specific course, discipline or department, 61 within a specific department, 75 course-specific, and 6.4% within a discipline or a specific study programme (the only whole number that rounds to 6.4% of 282 is 18). Those groups sum to 269 studies (95.4%), leaving 13 studies (4.6%) with no named setting in the paragraph, and course-specific studies (75) are in fact more common than department studies (61) although the department group is presented first after the general group. The leading general/perceptions group is unaffected.
  - **Anchor (Section 3.2.3 Discipline and education setting, `text`):**
    > In 40.8% of studies (n = 115), research was conducted with participants who were not sourced
    > from a specific course, discipline or department, but generally investigated perceptions of
    > teaching and learning in Summer 2020, followed by studies within a specific department
    > (21.6%, n = 61). Course-specific research accounts for 26.6% (n = 75) of the studies, and 6.4%
    > of the studies were conducted within a discipline or a specific study program (5%).
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** Overstated as a definitive numeric flaw. The reviewer sums 115+61+75+18=269 (95.4%), inferring 18 from 6.4%, but ignores the trailing '(5%)' in its own quoted paragraph, placed immediately after 'specific study program'. Including that reported 5% gives 40.8+21.6+26.6+6.4+5.0=100.4%, and 5% of 282 is about 14 studies (13 studies is 4.6%, rounding to 5% whole), bringing an exhaustive reading to 282-283 studies, within one study. The paragraph never explicitly states the setting categories are mutually exclusive and exhaustive, so 'exactly 13 unaccounted' does not follow; at most the sentence is ambiguous/garbled (the unlabeled 5% needs clarification), which is not the proven 13-study omission claimed. The presentation-order point (75 course-specific vs 61 department) also does not by itself prove a numeric error.
  - **Anchor (Section 3.2.3 Discipline and education setting, `text`):**
    > In 40.8% of studies (n = 115), research was conducted with participants who were not sourced
    > from a specific course, discipline or department, but generally investigated perceptions of
    > teaching and learning in Summer 2020, followed by studies within a specific department
    > (21.6%, n = 61). Course-specific research accounts for 26.6% (n = 75) of the studies, and 6.4%
    > of the studies were conducted within a discipline or a specific study program (5%).
  - **Verification Command (`analysis`):** `python3 -c "N=282; named=[115,61,75,18]; print('named-count sum', sum(named), round(sum(named)/N*100,1)); print('percents incl trailing 5%:', 40.8+21.6+26.6+6.4+5.0); print('5% of 282 =', 0.05*N); print('named + approx14 =', sum(named)+14)"` (exit `0` — Named counts sum to 269 (95.4%), but including the paragraph's trailing 5% the reported percentages sum to 100.4% and 5% of 282 is about 14 studies, so named+~14 is 283 (282 if the 5% group is 13 studies, 4.6% rounded to 5%); the reviewer's definitive 13-unaccounted claim ignores that figure.)
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `WITHDRAWN`
  - **Rationale:** Withdrawn because the Meta-Reviewer's cited EvidenceAnchor genuinely invalidates the R1 claim as written: the same Section 3.2.3 paragraph ends '...within a discipline or a specific study program (5%)', and that trailing 5% was ignored in the R1 sum of 115+61+75+18=269. The VerificationCommand shows the reported percentages including the trailing 5% sum to 40.8+21.6+26.6+6.4+5.0=100.4%, and 13 studies are 4.6% of 282, rounding to 5% as a whole-number percentage, so 269+13=282. The paragraph therefore does not prove exactly 13 studies missing; at most the unlabeled trailing '(5%)' is ambiguous, which does not sustain the original ticket's definitive headline and title. The course-specific (75) versus department (61) presentation order also does not by itself establish a numeric error.
  - **Anchor (Section 3.2.3 Discipline and education setting, `text`):**
    > In 40.8% of studies (n = 115), research was conducted with participants who were not sourced
    > from a specific course, discipline or department, but generally investigated perceptions of
    > teaching and learning in Summer 2020, followed by studies within a specific department
    > (21.6%, n = 61). Course-specific research accounts for 26.6% (n = 75) of the studies, and 6.4%
    > of the studies were conducted within a discipline or a specific study program (5%).
  - **Verification Command (`analysis`):** `python3 -c "N=282; named=[115,61,75,18]; print('named-count sum', sum(named), round(sum(named)/N*100,1)); print('percents incl trailing 5%:', 40.8+21.6+26.6+6.4+5.0); print('13 as percent of 282:', round(13/N*100,1)); print('5% of 282 =', 0.05*N); print('named + 13 =', sum(named)+13)"` (exit `0` — Named counts sum to 269 (95.4%), but including the paragraph's trailing 5% the reported percentages sum to 100.4%; 13 studies are 4.6% of 282 (rounding to 5% whole) and 5% of 282 is about 14, so named + 13 = 282, invalidating the claim of exactly 13 unaccounted studies.)

</details>
