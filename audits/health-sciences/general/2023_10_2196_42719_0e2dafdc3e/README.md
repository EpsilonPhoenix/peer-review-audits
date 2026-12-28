# Audit Report: Barriers to and Facilitators of Digital Health Among Culturally and Linguistically Diverse Populations: Qualitative Systematic Review

## Executive Summary

- **Paper ID:** `10_2196_42719_0e2dafdc3e`
- **Status:** `completed`
- **Authors:** Lara Whitehead, Jason Talevski, Farhad Fatehi, Alison Beauchamp
- **Year:** 2023
- **Venue:** Journal of Medical Internet Research
- **Discipline:** Health Sciences
- **DOI:** `10.2196/42719`
- **PMCID:** `PMC10015358`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Qualitative systematic review and inductive thematic synthesis (Thomas & Harden 2008) of 34 peer-reviewed qualitative, mixed-methods, and RCT studies (Jan 2011 - Jun 2022) appraised with MMAT 2018.
- **Generated At:** 2026-12-28 22:09:02 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 4 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 4 |
| Deterministic Forensics Flags | 2 |
| Flags by Severity | high: 1, medium: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Results / Study Characteristics; Table 1] (Tables: table1): Of 1419 identified studies (1418 database, 1 reference list), 148 (10.43%) full-text articles were assessed and 34 (2.4%) studies were included, with 17/34 (50%) in the US, 6/34 (18%) in Australia, and 4/34 (12%) in Canada, and sample sizes ranging from 5 to 197 (median 23).
  > Of these 1419 studies, 148 (10.43%) full-text articles were assessed for eligibility, with 34 (2.4%) studies included in this review (Figure 1).
- **`C2`** [Results / Study Quality; Table 1] (Tables: table1): 65% (22/34) of the included studies achieved a Mixed Methods Appraisal Tool (MMAT) quality rating of >=80% (at least 4 of 5 criteria met).
  > A total of 65% (22/34) of the studies had a rating of ≥80%, indicating that they met at least 4 of the 5 criteria for that study design.
- **`C3`** [Results / Description of Interventions; Table 2] (Tables: table2): 21/34 (62%) studies described a digital health intervention (Table 2), including 4 SMS, 6 internet-based, 5 apps, 2 videoconference, 2 websites, 1 digital survey, and 1 portal; 13/34 (38%) did not include an intervention.
  > A total of 62% (21/34) of the included studies described a DHT (Table 2).
- **`C4`** [Abstract; Results / Thematic Analysis Results / Overview; Table 3] (Tables: table3): Thematic synthesis produced descriptive themes (18 in Abstract, 20 in Results Overview, 18 in Table 3) grouped into 7 analytical themes: using technology, design components, language, culture, health and medical, trustworthiness, and interaction with others.
  > From the 34 studies analyzed, 20 descriptive themes related to barriers and facilitators were identified. From these, 7 overarching analytical themes were developed (Table 3).
- **`C5`** [Results / Thematic Analysis Results; Table 3] (Tables: table3): Key theme study counts reported in prose include Digital literacy skills barrier in 38% (13/34) of studies (citing 16 references, Table 3 reports 16), poor functionality in 29% (10/34), preference for own language in 29% (10/34), and privacy from others in 15% (5/34).
  > This finding was observed across all cultural groups and ages and in 38% (13/34) of the studies [30,31,34,35,38,39,42,43,50,​55-57,59,61,62,64].

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_df379e477166` | `sample_drift` | `HIGH` | document | max_N=34 | min_analysis_N=21 (-13, -38.2%) | Unexplained sample size drop from 34 (document) to 21 (document): drop of 13 observations (38.2%) with no nearby exclusion/attrition explanation. (`N=34 (document) -> N=21 (document)`) |
| `flg_a14e5a4acd0c` | `table_math` | `MEDIUM` | table:table1 | expected 100% | 2620.00% | Percentage column 'Health condition' in table1 sums to 2620.00% instead of 100% (tolerance ±17.00%). (`Column 'Health condition' percentages (34 rows)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 4)

### [MEDIUM] MMAT >=80% quality rating count mismatch: 22/34 (65%) in prose vs 23/34 (67.6%) in Table 1 (`tkt_f3ef39a18ab8`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Results (Study Quality), the authors report that 65% (22/34) of included studies achieved a Mixed Methods Appraisal Tool (MMAT) quality rating of >=80%. Summing the individual study ratings in Table 1 yields 12 studies rated 80% and 11 studies rated 100%, totaling 23/34 (67.65%, rounded 68%), with 8 at 60%, 1 at 40%, and 2 at 20%.

**Evidence Anchors:**
- **Location:** Results / Study Quality (`text`, file `parsed/paper.md`)
> A total of 65% (22/34) of the studies had a rating of ≥80%, indicating that they met at least 4 of the 5 criteria for that study design.

**Math / Logic Trace:**

Table 1 MMAT ratings (N=34): 100% appears 11 times, 80% appears 12 times, 60% appears 8 times, 40% appears 1 time, 20% appears 2 times. Count >=80% = 11 + 12 = 23. 23 / 34 = 67.65% (not 22/34 = 64.71% / 65%).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Results (Study Quality), the authors report that 65% (22/34) of included studies achieved a Mixed Methods Appraisal Tool (MMAT) quality rating of >=80%. Summing the individual study ratings in Table 1 yields 12 studies rated 80% and 11 studies rated 100%, totaling 23/34 (67.65%, rounded 68%), with 8 at 60%, 1 at 40%, and 2 at 20%.
  - **Anchor (Results / Study Quality, `text`, `parsed/paper.md`):**
    > A total of 65% (22/34) of the studies had a rating of ≥80%, indicating that they met at least 4 of the 5 criteria for that study design.
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against all 34 rows of Table 1: 11 studies are rated 100% and 12 are rated 80% (totaling 23/34 = 67.65%), with 8 at 60%, 1 at 40%, and 2 at 20%. Prose reports 65% (22/34). No footnote or text explains excluding a study from the >=80% count.

### [MEDIUM] Thematic synthesis study counts conflict between prose, citations, and Table 3 (plus non-included ref [64]) (`tkt_93c2c13ca84e`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Results (Thematic Analysis Results), several reported study counts disagree with their own citation lists and Table 3. Most notably, Digital literacy skills barriers are reported as 38% (13/34) in prose while citing 16 references and listing 16 studies in Table 3 (47.1%); additionally, citation [64] (Ghaddar et al., 2020) is not among the 34 included studies in Table 1. Discrepancies also appear for lack of personal connection (3/34 prose vs 9 in Table 3), distrust of web-based information (3/34 prose vs 4 citations vs 5 in Table 3), and limited literacy in first language (3/34 prose vs 4 citations and 4 in Table 3).

**Evidence Anchors:**
- **Location:** Results / Thematic Analysis Results / Using Technology / Digital Literacy (`text`, file `parsed/paper.md`)
> This finding was observed across all cultural groups and ages and in 38% (13/34) of the studies [30,31,34,35,38,39,42,43,50,​55-57,59,61,62,64].
- **Location:** Results / Thematic Analysis Results / Interaction With Others / Interaction With Health Care Providers (`text`, file `parsed/paper.md`)
> The limited personal connection inherent in most DHTs was considered to negatively affect the ability to build good relationships with providers in 9% (3/34) of the studies [32,50,62].
- **Location:** Results / Thematic Analysis Results / Trustworthiness / Information Reliability (`text`, file `parsed/paper.md`)
> Several studies (3/34, 9%) reported a lack of trust in web-based information, including in its currency and reliability [38,40,43,57].

**Math / Logic Trace:**

Digital literacy: prose claims 13/34 (38%), but bracketed citations list 16 refs [30,31,34,35,38,39,42,43,50,55,56,57,59,61,62,64] and Table 3 reports 16 (16/34 = 47.06%). Included studies in Table 1 correspond to refs [20] and [30]-[62]; ref [64] (Ghaddar et al., 2020) is absent from Table 1 yet counted in themes. Interaction with providers: prose states 3/34 (8.8%) vs Table 3 = 9 (26.5%). Information reliability: prose states 3/34 (8.8%) citing 4 studies vs Table 3 = 5 (14.7%). First-language literacy: prose states 3/34 (8.8%) citing 4 studies vs Table 3 = 4 (11.8%).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Results (Thematic Analysis Results), several reported study counts disagree with their own citation lists and Table 3. Most notably, Digital literacy skills barriers are reported as 38% (13/34) in prose while citing 16 references and listing 16 studies in Table 3 (47.1%); additionally, citation [64] (Ghaddar et al., 2020) is not among the 34 included studies in Table 1. Discrepancies also appear for lack of personal connection (3/34 prose vs 9 in Table 3), distrust of web-based information (3/34 prose vs 4 citations vs 5 in Table 3), and limited literacy in first language (3/34 prose vs 4 citations and 4 in Table 3).
  - **Anchor (Results / Thematic Analysis Results / Using Technology / Digital Literacy, `text`, `parsed/paper.md`):**
    > This finding was observed across all cultural groups and ages and in 38% (13/34) of the studies [30,31,34,35,38,39,42,43,50,​55-57,59,61,62,64].
  - **Anchor (Results / Thematic Analysis Results / Interaction With Others / Interaction With Health Care Providers, `text`, `parsed/paper.md`):**
    > The limited personal connection inherent in most DHTs was considered to negatively affect the ability to build good relationships with providers in 9% (3/34) of the studies [32,50,62].
  - **Anchor (Results / Thematic Analysis Results / Trustworthiness / Information Reliability, `text`, `parsed/paper.md`):**
    > Several studies (3/34, 9%) reported a lack of trust in web-based information, including in its currency and reliability [38,40,43,57].
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against prose, references, Table 1, and Table 3: Digital literacy skills barrier states 38% (13/34) while citing 16 references including [64] (Ghaddar et al., 2020), which is absent from Table 1's 34 included studies (refs [20] and [30]-[62]). Additional prose-vs-Table-3 discrepancies are confirmed for lack of personal connection (3/34 prose vs 9 Table 3), distrust of web-based information (3/34 prose vs 4 cited vs 5 Table 3), and first-language literacy (3/34 prose vs 4 cited vs 4 Table 3).

### [LOW] Inconsistent descriptive theme count: 18 in Abstract and Table 3 vs 20 in Results Overview (`tkt_d37dc176542a`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The Abstract reports 18 descriptive themes grouped into 7 analytical themes, matching the 18 descriptive theme rows enumerated in Table 3. However, the Results Thematic Analysis Overview reports 20 descriptive themes referencing the same Table 3.

**Evidence Anchors:**
- **Location:** Abstract / Results (`text`, file `parsed/paper.md`)
> From the 34 studies analyzed, 18 descriptive themes were identified, each describing barriers to and facilitators of interacting with DHTs, which were grouped into 7 overarching analytical themes: using technology, design components, language, culture, health and medical, trustworthiness, and interaction with others.
- **Location:** Results / Thematic Analysis Results / Overview (`text`, file `parsed/paper.md`)
> From the 34 studies analyzed, 20 descriptive themes related to barriers and facilitators were identified. From these, 7 overarching analytical themes were developed (Table 3).

**Math / Logic Trace:**

Table 3 enumerates 3+3+3+2+3+2+2 = 18 descriptive themes under 7 analytical themes, matching the Abstract (18) but contradicting Results Overview (20).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The Abstract reports 18 descriptive themes grouped into 7 analytical themes, matching the 18 descriptive theme rows enumerated in Table 3. However, the Results Thematic Analysis Overview reports 20 descriptive themes referencing the same Table 3.
  - **Anchor (Abstract / Results, `text`, `parsed/paper.md`):**
    > From the 34 studies analyzed, 18 descriptive themes were identified, each describing barriers to and facilitators of interacting with DHTs, which were grouped into 7 overarching analytical themes: using technology, design components, language, culture, health and medical, trustworthiness, and interaction with others.
  - **Anchor (Results / Thematic Analysis Results / Overview, `text`, `parsed/paper.md`):**
    > From the 34 studies analyzed, 20 descriptive themes related to barriers and facilitators were identified. From these, 7 overarching analytical themes were developed (Table 3).
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified: Abstract states 18 descriptive themes and Table 3 enumerates 18 descriptive theme rows (3+3+3+2+3+2+2), whereas Results Overview states 20 descriptive themes while citing Table 3.

### [LOW] Unavailable full-text studies reported as 12% (4/34) using included studies as denominator (`tkt_8e57bcd23ef7`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Strengths and Limitations, the authors state they were unable to contact authors of '12% (4/34) of the studies where full text was not available.' Because the 34 studies in the denominator are the included studies (which met the full-text inclusion criterion), unavailable full-text articles cannot be a subset of them.

**Evidence Anchors:**
- **Location:** Discussion / Strengths and Limitations (`text`, file `parsed/paper.md`)
> In addition, we were unable to contact the authors of the 12% (4/34) of the studies where full text was not available.

**Math / Logic Trace:**

Inclusion criteria require full-text access ('accessible in full text'). Thus 4 unavailable full-text studies belong to the excluded/screened pool (148 full-text or 1419 total identified), not the N=34 included studies. 4/34 = 11.76% (~12%) is a mismatched denominator.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Strengths and Limitations, the authors state they were unable to contact authors of '12% (4/34) of the studies where full text was not available.' Because the 34 studies in the denominator are the included studies (which met the full-text inclusion criterion), unavailable full-text articles cannot be a subset of them.
  - **Anchor (Discussion / Strengths and Limitations, `text`, `parsed/paper.md`):**
    > In addition, we were unable to contact the authors of the 12% (4/34) of the studies where full text was not available.
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified: Inclusion criteria require accessible full text, so the 4 studies with unavailable full text cannot be a subset of the 34 included studies. Reporting 12% (4/34) uses the wrong denominator.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
