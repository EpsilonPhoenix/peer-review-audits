# Audit Report: Organizational culture: a systematic review

## Executive Summary

- **Paper ID:** `10_1080_23311975_2024_2340129_72642d91ae`
- **Status:** `completed`
- **Authors:** Addisalem Tadesse Bogale, Kenenisa Lemi Debela
- **Year:** 2024
- **Venue:** Cogent Business & Management
- **Discipline:** Social Sciences
- **DOI:** `10.1080/23311975.2024.2340129`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Systematic literature review (PRISMA-guided structured review) using descriptive and thematic content analysis; no causal identification strategy
- **Generated At:** 2026-12-18 02:40:53 UTC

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

- **`C1`** [Abstract; Section 3.2 Data collection] (Tables: Table 1, Table 2, Table 3): The review screened peer-reviewed English-language articles from January 2014 to December 2022 across nine listed databases and included 52 articles meeting its selection criteria.
  > A total of 52 articles, meeting the defined selection criteria, underwent thorough review and analysis
- **`C2`** [Section 4.1 Types of research; Section 5 Discussions] (Tables: Table 1, Table 2, Table 3): Among the included studies, 37% were quantitative empirical, 33% qualitative empirical, 17% mixed empirical, and 13% theoretical, so 87% were empirical investigations.
  > studies were divided into four categories: quantitative empirical research (37%), qualitative empirical research (33%), mixed empirical research (17%), and theoretical research (13%). We verified that 87% of the studies were empirical investigations.
- **`C3`** [Section 4.5.1 Organizational culture dimensions; Abstract] (Tables: Table 1): By the authors' count, the most frequently used organizational culture dimensions were innovation culture (11 times), teamwork culture (9 times), result-oriented culture (9 times), masculinity (7 times), and involvement, power distance, collectivism, and individualism (6 times each), with no consensus on which dimensions belong in the construct.
  > Based on our count result, the most frequently used OC dimensions are innovation culture (used 11 times), teamwork culture (9 times), result-oriented culture (9 times), masculinity (7 times), involvement, power distance, collectivism, and individualism (each used 6 times).
- **`C4`** [Abstract; Section 4.5.2 Perspectives of OC (4.5.2.1-4.5.2.3)] (Tables: Table 1, Table 2): The creation and change of organizational culture are organized into three perspectives: functional (environmental factors subdivided into ecological/man-made threats, market changes, rules and regulations, industry characteristics, and technology), leader-trait (leader personality, values, and demographic attributes), and cultural transfer (leaders carrying culture from prior positions).
  > This review delves into the existing literature on the creation and modification of OCs, utilizing three distinct perspectives: functional, leader-trait, and culture transfer.
- **`C5`** [Abstract; Section 4.5.3 Organizational culture orientations] (Tables: Table 2, Table 3): Cultural orientations in the reviewed literature fall into four categories: workplace orientation, business orientation, system orientation, and group orientation.
  > Based on the review result, cultural orientations are mainly investigated under four categories, such as workplace orientation, business orientation, system orientation, and group orientation.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 4)

### [HIGH] Included studies fall outside the stated January 2014 to December 2022 window (`tkt_782695cf3699`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The review says it only included peer-reviewed articles from January 2014 to December 2022, but its own list of 52 studies includes Belay et al. (2023) as entry 15 and Carvalho et al. (2023) as entry 52. The conclusion also describes the coverage as 2014 to 2023, contradicting the stated limits. Removing the ineligible studies would change the review sample and every percentage based on 52 studies.

**Evidence Anchors:**
- **Location:** Section 3.2 Data collection (`text`, file `parsed/paper.md`)
> the past 9 years (from January 2014–December 2022)
- **Location:** Appendix A, Table 1, entry 15 (`table`, file `parsed/paper.md`)
> | 15. Belay et al.
- **Location:** Appendix A, Table 1, entry 15 (`table`, file `parsed/paper.md`)
> (2023) | quantitative | SEM |
- **Location:** Section 4.5.1 Organizational culture dimensions (`text`, file `parsed/paper.md`)
> et al. (2023) examined cultural dimensions, such as innovation, adaptability, collaboration, and ethical
- **Location:** Appendix A, Table 3, entry 52 (`table`, file `parsed/paper.md`)
> | 52. | Carvalho et al.
- **Location:** Appendix A, Table 3, entry 52 (`table`, file `parsed/paper.md`)
> (2023) | Qualitative | Case study |
- **Location:** Section 7 Conclusion (`text`, file `parsed/paper.md`)
> 2014 to 2023, our review draws from a diverse array of databases and journals

**Math / Logic Trace:**

Stated window (Section 3.2): January 2014 to December 2022. Publication years for all 52 Appendix A entries in Tables 1-3, taken in entry order, contain exactly two years after 2022: entry 15 = 2023 (Belay et al.) and entry 52 = 2023 (Carvalho et al.). Outside-window count = 2/52 = 3.8%. The conclusion separately describes the span as 2014 to 2023, which contradicts the Section 3.2 inclusion limit instead of resolving it.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The review says it only included peer-reviewed articles from January 2014 to December 2022, but its own list of 52 studies includes Belay et al. (2023) as entry 15 and Carvalho et al. (2023) as entry 52. The conclusion also describes the coverage as 2014 to 2023, contradicting the stated limits. Removing the ineligible studies would change the review sample and every percentage based on 52 studies.
  - **Anchor (Section 3.2 Data collection, `text`, `parsed/paper.md`):**
    > the past 9 years (from January 2014–December 2022)
  - **Anchor (Appendix A, Table 1, entry 15, `table`, `parsed/paper.md`):**
    > | 15. Belay et al.
  - **Anchor (Appendix A, Table 1, entry 15, `table`, `parsed/paper.md`):**
    > (2023) | quantitative | SEM |
  - **Anchor (Section 4.5.1 Organizational culture dimensions, `text`, `parsed/paper.md`):**
    > et al. (2023) examined cultural dimensions, such as innovation, adaptability, collaboration, and ethical
  - **Anchor (Appendix A, Table 3, entry 52, `table`, `parsed/paper.md`):**
    > | 52. | Carvalho et al.
  - **Anchor (Appendix A, Table 3, entry 52, `table`, `parsed/paper.md`):**
    > (2023) | Qualitative | Case study |
  - **Anchor (Section 7 Conclusion, `text`, `parsed/paper.md`):**
    > 2014 to 2023, our review draws from a diverse array of databases and journals
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. Section 3.2 limits the search to peer-reviewed English articles from January 2014 to December 2022, but Appendix A entry 15 is Belay et al. (2023) and entry 52 is Carvalho et al. (2023); both 2023 dates are also used in the body text. My recount of the 52 entry years finds exactly those two years after 2022 (2/52 = 3.8%). I checked the Discussion, Limitations (Section 9) and appendices: the Limitations section only mentions exclusion of pre-2014 work and gives no online-first or other exception for 2023 papers, and the Conclusion's '2014 to 2023' wording contradicts rather than resolves the stated inclusion limit. Major because removing ineligible entries would change the 52-study denominator behind the review's percentages.
  - **Anchor (Section 3.2 Data collection, `text`, `parsed/paper.md`):**
    > the past 9 years (from January 2014–December 2022)
  - **Anchor (Appendix A, Table 1, entry 15, `table`, `parsed/paper.md`):**
    > | 15. Belay et al.
  - **Anchor (Appendix A, Table 1, entry 15, `table`, `parsed/paper.md`):**
    > (2023) | quantitative | SEM |
  - **Anchor (Section 4.5.1 Organizational culture dimensions, `text`, `parsed/paper.md`):**
    > et al. (2023) examined cultural dimensions, such as innovation, adaptability, collaboration, and ethical
  - **Anchor (Appendix A, Table 3, entry 52, `table`, `parsed/paper.md`):**
    > | 52. | Carvalho et al.
  - **Anchor (Appendix A, Table 3, entry 52, `table`, `parsed/paper.md`):**
    > (2023) | Qualitative | Case study |
  - **Anchor (Section 7 Conclusion, `text`, `parsed/paper.md`):**
    > 2014 to 2023, our review draws from a diverse array of databases and journals

### [HIGH] Reported research-type percentages do not match the Appendix A research-approach labels (`tkt_6a5efc2fbadf`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 4.1 reports 37% quantitative, 33% qualitative, 17% mixed and 13% theoretical studies, and repeats that 87% were empirical. Counting the research approach shown for all 52 entries in Appendix A Tables 1 to 3 gives 25 quantitative, 10 qualitative, 1 mixed-methods, 6 conceptual and 10 review papers. On those labels, empirical work is 36 of 52 studies (69.2%), not 87%, and mixed-methods work is a single study, not about 9 of 52.

**Evidence Anchors:**
- **Location:** Section 4.1 Types of research (`text`, file `parsed/paper.md`)
> studies were divided into four categories: quantitative empirical research (37%), qualitative empirical
- **Location:** Section 4.1 Types of research (`text`, file `parsed/paper.md`)
> research (33%), mixed empirical research (17%), and theoretical research (13%). We verified that 87% of
- **Location:** Section 4.1 Types of research (`text`, file `parsed/paper.md`)
> the studies were empirical investigations.
- **Location:** Section 5 Discussions (`text`, file `parsed/paper.md`)
> culture. Notably, the majority of the studies (87%) employed empirical methods, with quantitative (37%)
- **Location:** Section 4.3 Literature reviews and conceptual papers (`text`, file `parsed/paper.md`)
> Conceptual papers like Binder (2016) and Yip et al. (2020) contribute theoretical discussions, emphasizing
- **Location:** Section 4.3 Literature reviews and conceptual papers (`text`, file `parsed/paper.md`)
> landscape. However, these reviews may not contribute direct empirical evidence.
- **Location:** Appendix A, Table 1, entry 1 (`table`, file `parsed/paper.md`)
> 1. Yip et al. (2020) Conceptual |
- **Location:** Appendix A, Table 1, entry 2 (`table`, file `parsed/paper.md`)
> | 2. Ouellette et al. | Review paper | Systematic review |
- **Location:** Appendix A, Table 2, entry 24 (`table`, file `parsed/paper.md`)
> (2014) | Mixed-methods

**Math / Logic Trace:**

Claimed (Section 4.1): 37+33+17+13 = 100, empirical = 37+33+17 = 87. Those percentages in isolation could correspond to rounded counts 19/17/9/7 of 52, so the arithmetic alone is not the flaw. The flaw is against the paper's own Appendix A: counting the Research approach column for entries 1-52 in Tables 1-3 gives Quantitative 25, Qualitative 10, Mixed-methods 1, Conceptual 6, Review paper 10 (25+10+1+6+10 = 52). Section 4.3 itself treats conceptual papers as theoretical and review papers as not contributing direct empirical evidence, so empirical = 25+10+1 = 36/52 = 69.2%, and conceptual+review = 16/52 = 30.8%. Claimed versus appendix-label shares differ by about 11 points for quantitative (37 vs 48.1), 14 points for qualitative (33 vs 19.2), 15 points for mixed (17 vs 1.9) and 18 points for empirical (87 vs 69.2).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 4.1 reports 37% quantitative, 33% qualitative, 17% mixed and 13% theoretical studies, and repeats that 87% were empirical. Counting the research approach shown for all 52 entries in Appendix A Tables 1 to 3 gives 25 quantitative, 10 qualitative, 1 mixed-methods, 6 conceptual and 10 review papers. On those labels, empirical work is 36 of 52 studies (69.2%), not 87%, and mixed-methods work is a single study, not about 9 of 52.
  - **Anchor (Section 4.1 Types of research, `text`, `parsed/paper.md`):**
    > studies were divided into four categories: quantitative empirical research (37%), qualitative empirical
  - **Anchor (Section 4.1 Types of research, `text`, `parsed/paper.md`):**
    > research (33%), mixed empirical research (17%), and theoretical research (13%). We verified that 87% of
  - **Anchor (Section 4.1 Types of research, `text`, `parsed/paper.md`):**
    > the studies were empirical investigations.
  - **Anchor (Section 5 Discussions, `text`, `parsed/paper.md`):**
    > culture. Notably, the majority of the studies (87%) employed empirical methods, with quantitative (37%)
  - **Anchor (Section 4.3 Literature reviews and conceptual papers, `text`, `parsed/paper.md`):**
    > Conceptual papers like Binder (2016) and Yip et al. (2020) contribute theoretical discussions, emphasizing
  - **Anchor (Section 4.3 Literature reviews and conceptual papers, `text`, `parsed/paper.md`):**
    > landscape. However, these reviews may not contribute direct empirical evidence.
  - **Anchor (Appendix A, Table 1, entry 1, `table`, `parsed/paper.md`):**
    > 1. Yip et al. (2020) Conceptual |
  - **Anchor (Appendix A, Table 1, entry 2, `table`, `parsed/paper.md`):**
    > | 2. Ouellette et al. | Review paper | Systematic review |
  - **Anchor (Appendix A, Table 2, entry 24, `table`, `parsed/paper.md`):**
    > (2014) | Mixed-methods
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified by recounting the Research approach column for all 52 Appendix A entries in Tables 1-3: Quantitative 25, Qualitative 10, Mixed-methods 1, Conceptual 6, Review paper 10 (total 52). That gives empirical work (quantitative + qualitative + mixed) of 36/52 = 69.2%, not the 87% claimed in Sections 4.1 and 5, and mixed-methods of 1/52 = 1.9%, not 17%. The paper itself supports this grouping: Section 4.3 says conceptual papers lack empirical evidence and review papers may not contribute direct empirical evidence, and the text after Figure 2 acknowledges conceptual and review papers among the selected approaches. No footnote, Discussion passage or Limitations note (which only acknowledges possible subjectivity in content analysis) reconciles Figure 2's 37/33/17/13 split with the appendix labels; subjectivity does not explain, for example, claiming about 9 mixed studies when only one entry is labelled mixed-methods.
  - **Anchor (Section 4.1 Types of research, `text`, `parsed/paper.md`):**
    > studies were divided into four categories: quantitative empirical research (37%), qualitative empirical
  - **Anchor (Section 4.1 Types of research, `text`, `parsed/paper.md`):**
    > research (33%), mixed empirical research (17%), and theoretical research (13%). We verified that 87% of
  - **Anchor (Section 4.1 Types of research, `text`, `parsed/paper.md`):**
    > the studies were empirical investigations.
  - **Anchor (Section 5 Discussions, `text`, `parsed/paper.md`):**
    > culture. Notably, the majority of the studies (87%) employed empirical methods, with quantitative (37%)
  - **Anchor (Section 4.3 Literature reviews and conceptual papers, `text`, `parsed/paper.md`):**
    > Conceptual papers like Binder (2016) and Yip et al. (2020) contribute theoretical discussions, emphasizing
  - **Anchor (Section 4.3 Literature reviews and conceptual papers, `text`, `parsed/paper.md`):**
    > landscape. However, these reviews may not contribute direct empirical evidence.
  - **Anchor (Appendix A, Table 1, entry 1, `table`, `parsed/paper.md`):**
    > 1. Yip et al. (2020) Conceptual |
  - **Anchor (Appendix A, Table 1, entry 2, `table`, `parsed/paper.md`):**
    > | 2. Ouellette et al. | Review paper | Systematic review |
  - **Anchor (Appendix A, Table 2, entry 24, `table`, `parsed/paper.md`):**
    > (2014) | Mixed-methods

### [MEDIUM] Peak publication year claims contradict the years of the 52 listed studies (`tkt_ba9c4358aeef`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 4.4 says the largest number of publications occurred in 2021 and 2023, while Section 5 says publications peaked in 2021 and 2022. Counting the years of the 52 listed studies gives 8 studies in 2020, 7 in 2021, 8 in 2022 and only 2 in 2023, so 2023 is the smallest year, not a peak, and the counts do not rise steadily since 2018.

**Evidence Anchors:**
- **Location:** Section 4.4 Publications per year (`text`, file `parsed/paper.md`)
> the number of publications has been increasing since 2018, and the
- **Location:** Section 4.4 Publications per year (`text`, file `parsed/paper.md`)
> largest number of publications occurred in the years 2021 and 2023.
- **Location:** Section 5 Discussions (`text`, file `parsed/paper.md`)
> peaking in 2021 and 2022

**Math / Logic Trace:**

Counting publication years for the 52 Appendix A entries in Tables 1-3 gives: 2014:5, 2015:6, 2016:3, 2017:5, 2018:5, 2019:3, 2020:8, 2021:7, 2022:8, 2023:2 (total 52). The maximum is 8, in 2020 and 2022. Section 4.4 calls 2023 (2 studies, the minimum year) one of the two largest years, and Section 5 omits 2020 which ties 2022 at the maximum. Counts since 2018 are [5, 3, 8, 7, 8, 2], so they do not increase steadily.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 4.4 says the largest number of publications occurred in 2021 and 2023, while Section 5 says publications peaked in 2021 and 2022. Counting the years of the 52 listed studies gives 8 studies in 2020, 7 in 2021, 8 in 2022 and only 2 in 2023, so 2023 is the smallest year, not a peak, and the counts do not rise steadily since 2018.
  - **Anchor (Section 4.4 Publications per year, `text`, `parsed/paper.md`):**
    > the number of publications has been increasing since 2018, and the
  - **Anchor (Section 4.4 Publications per year, `text`, `parsed/paper.md`):**
    > largest number of publications occurred in the years 2021 and 2023.
  - **Anchor (Section 5 Discussions, `text`, `parsed/paper.md`):**
    > peaking in 2021 and 2022
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. Counting the publication years of the 52 Appendix A entries gives 2014:5, 2015:6, 2016:3, 2017:5, 2018:5, 2019:3, 2020:8, 2021:7, 2022:8, 2023:2. The maximum is therefore 8 in 2020 and 2022; 2023 has the fewest studies (2), so Section 4.4's claim that the largest number occurred in 2021 and 2023 is wrong, and Section 5's 'peaking in 2021 and 2022' omits 2020 which ties 2022 at the maximum and also contradicts Section 4.4. Counts since 2018 are [5, 3, 8, 7, 8, 2], so they do not steadily increase. I found no footnote, appendix note or Discussion/Limitations passage explaining a different counting basis for Figure 3. Minor impact because this is a descriptive trend claim, but it is a genuine internal contradiction.
  - **Anchor (Section 4.4 Publications per year, `text`, `parsed/paper.md`):**
    > the number of publications has been increasing since 2018, and the
  - **Anchor (Section 4.4 Publications per year, `text`, `parsed/paper.md`):**
    > largest number of publications occurred in the years 2021 and 2023.
  - **Anchor (Section 5 Discussions, `text`, `parsed/paper.md`):**
    > peaking in 2021 and 2022

### [LOW] Conclusion labels the work a meta-analysis although the methods describe a structured descriptive review (`tkt_289815574260`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The conclusion describes the work as a systematic review and meta-analysis. The methods instead say the authors preferred a structured review and used descriptive and thematic content analysis, with no combining of effect sizes across studies. Readers are therefore given a stronger-sounding method label than the analysis actually performed.

**Evidence Anchors:**
- **Location:** Section 7 Conclusion (`text`, file `parsed/paper.md`)
> In undertaking this comprehensive systematic review and meta-analysis of OC, we have endeavored to
- **Location:** Section 3.1 Study design (`text`, file `parsed/paper.md`)
> framework-based reviews, bibliometric reviews, and meta-analysis reviews. Among these review methods,
- **Location:** Section 3.1 Study design (`text`, file `parsed/paper.md`)
> we preferred the structured review method to properly understand OC, identify trends, and draw any
- **Location:** Section 3.3 Data analysis (`text`, file `parsed/paper.md`)
> descriptive and thematic content analysis was used

**Math / Logic Trace:**

Section 3.1 lists meta-analysis reviews as one possible review type and states the authors preferred the structured review method. Section 3.3 states the analysis was descriptive and thematic content analysis (tabulation/charts and manual coding plus interpretation). No pooled effect sizes, meta-analytic weights, heterogeneity statistics or combined estimate are described anywhere in the methods or results. The Section 7 label 'systematic review and meta-analysis' therefore does not match the analysis actually described.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The conclusion describes the work as a systematic review and meta-analysis. The methods instead say the authors preferred a structured review and used descriptive and thematic content analysis, with no combining of effect sizes across studies. Readers are therefore given a stronger-sounding method label than the analysis actually performed.
  - **Anchor (Section 7 Conclusion, `text`, `parsed/paper.md`):**
    > In undertaking this comprehensive systematic review and meta-analysis of OC, we have endeavored to
  - **Anchor (Section 3.1 Study design, `text`, `parsed/paper.md`):**
    > framework-based reviews, bibliometric reviews, and meta-analysis reviews. Among these review methods,
  - **Anchor (Section 3.1 Study design, `text`, `parsed/paper.md`):**
    > we preferred the structured review method to properly understand OC, identify trends, and draw any
  - **Anchor (Section 3.3 Data analysis, `text`, `parsed/paper.md`):**
    > descriptive and thematic content analysis was used
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. Section 3.1 lists meta-analysis reviews as one possible review type and states the authors preferred the structured review method; Section 3.3 states the analysis was descriptive and thematic content analysis (tabulation/charts, manual coding, interpretation). No pooled effect sizes, meta-analytic weights, heterogeneity statistics or combined estimate are described anywhere in the Methods, Results, Discussion or appendices, and the Limitations section itself calls the work 'this systematic review'. The Conclusion's label 'systematic review and meta-analysis' therefore overstates the method actually performed. Minor impact because the underlying descriptive synthesis is still visible, but readers are given a stronger method label than the analysis supports.
  - **Anchor (Section 7 Conclusion, `text`, `parsed/paper.md`):**
    > In undertaking this comprehensive systematic review and meta-analysis of OC, we have endeavored to
  - **Anchor (Section 3.1 Study design, `text`, `parsed/paper.md`):**
    > framework-based reviews, bibliometric reviews, and meta-analysis reviews. Among these review methods,
  - **Anchor (Section 3.1 Study design, `text`, `parsed/paper.md`):**
    > we preferred the structured review method to properly understand OC, identify trends, and draw any
  - **Anchor (Section 3.3 Data analysis, `text`, `parsed/paper.md`):**
    > descriptive and thematic content analysis was used


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
