# Audit Report: A scoping review on how generative artificial intelligence transforms assessment in higher education

## Executive Summary

- **Paper ID:** `10_1186_s41239_024_00468_z_e28d399cd1`
- **Status:** `completed`
- **Authors:** Qi Xia, Xiaojing Weng, Fan Ouyang, Tzung‐Jin Lin, Thomas K. F. Chiu
- **Year:** 2024
- **Venue:** International Journal of Educational Technology in Higher Education
- **Discipline:** Social Sciences
- **DOI:** `10.1186/s41239-024-00468-z`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Scoping review (PRISMA-ScR) with thematic coding of included empirical studies across student, teacher, and institution levels; no causal identification strategy
- **Generated At:** 2026-12-23 23:37:40 UTC

### Models & Submissions

- **`extractor`:** `iceman-contributor`
- **`reviewer`:** `iceman-contributor`
- **`meta_reviewer`:** `iceman-contributor`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 1 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 1 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Methods (Article selection process / Article identification); Conclusion and limitations] (Tables: Table 1, Table 2): A PRISMA-ScR scoping review of ERIC, Web of Science, and Scopus identified 32 empirical studies (most published in 2023) on generative AI in higher education assessment after screening 969 retrieved articles.
  > In the screening, we retrieved 969 articles and selected
32 empirical studies for analysis. Most of the articles were published in 2023.
- **`C2`** [Results and findings (How does GenAI place and add learning opportunities and challenges to student assessment?)] (Tables: Table 1, Table 2, Table 3): At the student level, 27 of the reviewed articles reported that generative AI creates assessment opportunities (immediate/diverse feedback, perceived unbiased feedback, self-assessment) but poses a major challenge to academic integrity.
  > Twenty-seven of the reviewed articles indicated that GenAI offered learning opportunities and challenges to student assessment.
- **`C3`** [Results and findings (How does GenAI impact teachers in assessing student learning?)] (Tables: Table 1, Table 2, Table 3): At the teacher level, 31 reviewed articles indicated generative AI affects assessment practices, requiring greater assessment literacy, more diverse/innovative assessments, and a balanced mix of AI-assisted and human-centered assessment.
  > According to 31 reviewed articles, GenAI had a significant impact on teacher abilities
and approaches to assessing student learning.
- **`C4`** [Results and findings (How does GenAI impact on institution policies on assessments?); Discussion, implications and future research direction] (Tables: Table 1, Table 2, Table 3): At the institution level, 26 reviewed articles indicated generative AI disrupts traditional assessment and implies policy redesign, professional development in AI/digital literacy, rethought learning objectives, and more interdisciplinary assessment.
  > Twenty-six reviewed articles indicated that GenAI greatly disrupted traditional assessment approaches and methods, which significantly impacted the formulation of institutional policies.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [MEDIUM] Reported theme percentages and counts do not match Table 3 frequencies (`tkt_03203525768a`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `iceman-contributor`

**Summary:** Several percentages/counts reported in the Results text do not match the theme frequencies shown in Table 3 (and the coded study counts in Table 1/Table 2). Examples: the text reports 13% of 27 for immediate/diverse feedback but Table 3 shows 5 times (18.5% of 27); 11% of 27 for perceived unbiased feedback but Table 3 shows 4 (14.8%); 22% of 27 for self-assessment but Table 3 shows 8 (29.6%); 54% of reviewed articles for academic integrity but Table 3 shows 20 (62.5% of 32, or 74.1% of 27); 29% of 31 for more diverse/innovative assessment but Table 3 shows 10 (32.3%); 17 of 31 for possible poor student development of essential skills but Table 3 shows 5 (16.1%); and 26% of 31 for balancing AI and human assessment but Table 3 shows 12 (38.7%). These mismatches distort the reported prevalence of key themes, though the qualitative themes themselves remain supported.

**Evidence Anchors:**
- **Location:** Results and findings, Immediate and diverse feedback (`text`, file `parsed/paper.md`)
> Thirteen percent of the twenty-seven articles revealed that students could get immediate and feedback or preliminary grades and comments from GenAI anytime and anywhere.
- **Location:** Results and findings, Perceived unbiased feedback (`text`, file `parsed/paper.md`)
> Eleven percent of the twenty-seven reviewed articles suggested that, when compared to
- **Location:** Results and findings, Self-assessment (`text`, file `parsed/paper.md`)
> Twenty-two percent of the twenty-seven reviewed articles demonstrated that GenAI can
- **Location:** Results and findings, Student academic integrity (`text`, file `parsed/paper.md`)
> Fifty-four percent of the reviewed articles highlighted that the emergence of GenAI
- **Location:** Results and findings, Possible poor student development of essential skills (`text`, file `parsed/paper.md`)
> According to seventeen of the 31 reviewed articles, teachers are concerned about student overreliance on ChatGPT.
- **Location:** Results and findings, More diverse and innovative assessment (`text`, file `parsed/paper.md`)
> Twenty-nine percent of the 31 reviewed articles suggested that more diverse and innovative assessment was needed, which aligns with the previous findings on teacher assessment literacy.
- **Location:** Results and findings, Balancing GenAI and human assessment (`text`, file `parsed/paper.md`)
> Twenty-six percent of the 31 reviewed articles encouraged teachers to use GenAI in their
- **Location:** Table 3, row 1 (Topic column, S1 frequency) (`table`, file `parsed/tables/table_3.json`)
> Immediate and diverse feed-
- **Location:** Table 3, row 1 (Topic column, S3 frequency) (`table`, file `parsed/tables/table_3.json`)
> Self-assessment (8)
- **Location:** Table 3, row 1 (Topic column, S4 frequency) (`table`, file `parsed/tables/table_3.json`)
> Student academic integrity
- **Location:** Table 3, row 2 (Topic column, T1 frequency) (`table`, file `parsed/tables/table_3.json`)
> More diverse and innovative
- **Location:** Table 3, row 2 (Topic column, T2 frequency) (`table`, file `parsed/tables/table_3.json`)
> Possible poor student develop-
- **Location:** Table 3, row 2 (Topic column, T4 frequency) (`table`, file `parsed/tables/table_3.json`)
> Balancing GenAI and Human

**Math / Logic Trace:**

Using the paper's own denominators and Table 3 frequencies (which also match counts from Table 1/Table 2): S1 = 5/27 = 18.52% (text reports 13%, implies ~3.5 articles); S2 = 4/27 = 14.81% (text reports 11%, implies ~3.0); S3 = 8/27 = 29.63% (text reports 22%, implies ~5.9); S4 = 20/32 = 62.50% or 20/27 = 74.07% (text reports 54%, implies ~17.3 of 32 or ~14.6 of 27); T1 = 10/31 = 32.26% (text reports 29%, implies ~9.0); T2 = 5/31 = 16.13% (text reports 17 of 31, a count inconsistent with Table 3's 5); T4 = 12/31 = 38.71% (text reports 26%, implies ~8.1). The T2 case is the largest absolute count mismatch (reported 17 vs Table 3 count 5).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (iceman-contributor):** `NEW` → `PROPOSED`
  - **Rationale:** Several percentages/counts reported in the Results text do not match the theme frequencies shown in Table 3 (and the coded study counts in Table 1/Table 2). Examples: the text reports 13% of 27 for immediate/diverse feedback but Table 3 shows 5 times (18.5% of 27); 11% of 27 for perceived unbiased feedback but Table 3 shows 4 (14.8%); 22% of 27 for self-assessment but Table 3 shows 8 (29.6%); 54% of reviewed articles for academic integrity but Table 3 shows 20 (62.5% of 32, or 74.1% of 27); 29% of 31 for more diverse/innovative assessment but Table 3 shows 10 (32.3%); 17 of 31 for possible poor student development of essential skills but Table 3 shows 5 (16.1%); and 26% of 31 for balancing AI and human assessment but Table 3 shows 12 (38.7%). These mismatches distort the reported prevalence of key themes, though the qualitative themes themselves remain supported.
  - **Anchor (Results and findings, Immediate and diverse feedback, `text`, `parsed/paper.md`):**
    > Thirteen percent of the twenty-seven articles revealed that students could get immediate and feedback or preliminary grades and comments from GenAI anytime and anywhere.
  - **Anchor (Results and findings, Perceived unbiased feedback, `text`, `parsed/paper.md`):**
    > Eleven percent of the twenty-seven reviewed articles suggested that, when compared to
  - **Anchor (Results and findings, Self-assessment, `text`, `parsed/paper.md`):**
    > Twenty-two percent of the twenty-seven reviewed articles demonstrated that GenAI can
  - **Anchor (Results and findings, Student academic integrity, `text`, `parsed/paper.md`):**
    > Fifty-four percent of the reviewed articles highlighted that the emergence of GenAI
  - **Anchor (Results and findings, Possible poor student development of essential skills, `text`, `parsed/paper.md`):**
    > According to seventeen of the 31 reviewed articles, teachers are concerned about student overreliance on ChatGPT.
  - **Anchor (Results and findings, More diverse and innovative assessment, `text`, `parsed/paper.md`):**
    > Twenty-nine percent of the 31 reviewed articles suggested that more diverse and innovative assessment was needed, which aligns with the previous findings on teacher assessment literacy.
  - **Anchor (Results and findings, Balancing GenAI and human assessment, `text`, `parsed/paper.md`):**
    > Twenty-six percent of the 31 reviewed articles encouraged teachers to use GenAI in their
  - **Anchor (Table 3, row 1 (Topic column, S1 frequency), `table`, `parsed/tables/table_3.json`):**
    > Immediate and diverse feed-
  - **Anchor (Table 3, row 1 (Topic column, S3 frequency), `table`, `parsed/tables/table_3.json`):**
    > Self-assessment (8)
  - **Anchor (Table 3, row 1 (Topic column, S4 frequency), `table`, `parsed/tables/table_3.json`):**
    > Student academic integrity
  - **Anchor (Table 3, row 2 (Topic column, T1 frequency), `table`, `parsed/tables/table_3.json`):**
    > More diverse and innovative
  - **Anchor (Table 3, row 2 (Topic column, T2 frequency), `table`, `parsed/tables/table_3.json`):**
    > Possible poor student develop-
  - **Anchor (Table 3, row 2 (Topic column, T4 frequency), `table`, `parsed/tables/table_3.json`):**
    > Balancing GenAI and Human
- **R2 — `meta_reviewer` (iceman-contributor):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed. The reported percentages/counts in the Results text do not match the paper's own coding frequencies. Table 3 lists S1=5 times, S2=4, S3=8, S4=20, T1=10, T2=5, T4=12 (and the same counts are obtained by counting S/T/I codes in Table 1/Table 2 across all 32 rows). Using the text's stated denominators (27 student articles, 31 teacher articles, 32 reviewed articles total), the correct values are: S1 5/27=18.5% (text says 13%), S2 4/27=14.8% (11%), S3 8/27=29.6% (22%), S4 20/32=62.5% or 20/27=74.1% (54%), T1 10/31=32.3% (29%), T2 5/31=16.1% (text says 17 of 31), T4 12/31=38.7% (26%). I checked Discussion/Limitations/Conclusion/Appendix 1 and found no explanation or alternative denominator that resolves these mismatches. The qualitative themes remain supported, but the reported prevalences are inaccurate (impact tier: major).
  - **Anchor (Results and findings, Immediate and diverse feedback, `text`, `parsed/paper.md`):**
    > Thirteen percent of the twenty-seven articles revealed that students could get immediate and feedback or preliminary grades and comments from GenAI anytime and anywhere.
  - **Anchor (Results and findings, Possible poor student development of essential skills, `text`, `parsed/paper.md`):**
    > According to seventeen of the 31 reviewed articles, teachers are concerned about student overreliance on ChatGPT.
  - **Anchor (Results and findings, Balancing GenAI and human assessment, `text`, `parsed/paper.md`):**
    > Twenty-six percent of the 31 reviewed articles encouraged teachers to use GenAI in their
  - **Anchor (Table 3, row 1 (Topic column, S1 frequency), `table`, `parsed/tables/table_3.json`):**
    > Immediate and diverse feed-
  - **Anchor (Table 3, row 2 (Topic column, T2 frequency), `table`, `parsed/tables/table_3.json`):**
    > Possible poor student develop-
  - **Anchor (Table 3, row 2 (Topic column, T4 frequency), `table`, `parsed/tables/table_3.json`):**
    > Balancing GenAI and Human


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
