# Audit Report: Saturation in qualitative research: An evolutionary concept analysis

## Executive Summary

- **Paper ID:** `10_1016_j_ijnsa_2024_100174_62e177d123`
- **Status:** `completed`
- **Authors:** Sara Rahimi, Marzieh Khatooni
- **Year:** 2024
- **Venue:** International Journal of Nursing Studies Advances
- **Discipline:** Social Sciences
- **DOI:** `10.1016/j.ijnsa.2024.100174`
- **PMCID:** `PMC11080421`
- **Paper Type:** `methodological`
- **Identification Strategy:** Rogers' evolutionary concept analysis (thematic analysis of qualitative methods literature, 2005–2023)
- **Generated At:** 2026-12-23 23:30:39 UTC

### Models & Submissions

- **`extractor`:** `iceman-contributor`
- **`reviewer`:** `iceman-contributor`
- **`meta_reviewer`:** `iceman-contributor`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 2 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 2 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Section 2.2 (Identification and selection of an appropriate setting and sample for data collection); Fig. 1]: The concept analysis reviewed 30 articles and 3 relevant books (33 sources total) published 2005–2023 to analyze saturation in qualitative research.
  > Finally, 30 articles and 3 relevant books were included in the concept analysis.
- **`C2`** [Abstract; Sections 3.2–3.5; Table 2] (Tables: tbl0002): Saturation in qualitative research is used in four distinct ways: theoretical saturation, data saturation, code or thematic saturation, and meaning saturation, which differ in focus, judgment basis, and research stage.
  > Saturation is used in four ways in qualitative research: theoretical saturation, data saturation, code or thematic saturation, and meaning saturation.
- **`C3`** [Section 3.6.4 (Analysis of the data regarding the attributes of the concept)]: The attributes of saturation were identified as four themes: process-oriented, context-dependent, subjective, and requiring detailed systematic analysis.
  > The attributes of saturation in this study were categorized into four themes: process-oriented, context-dependent, subjective, and requiring systematic and precise analysis.
- **`C4`** [Abstract; Sections 3.7–3.8.1; Table 3] (Tables: tbl0003): Antecedents of saturation were classified into two categories: study-related factors (e.g., research purpose/question, nature/sensitivity of phenomenon, population characteristics, sample size, data collection/analysis methods, time/resources) and researcher-related factors (skill, knowledge/experience, bias).
  > Antecedents of data saturation in this study appeared in two categories, namely study-related factors and researcher-related factors.
- **`C5`** [Abstract; Sections 3.8.2–3.8.4]: Consequences of reaching saturation include ensuring credibility/quality in qualitative research and saving time, energy, and budget (while premature or delayed recognition can waste resources or reduce credibility).
  > The consequences of saturation were identified as: ensuring credibility and quality in qualitative research and time, energy and budget saving.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [LOW] Consequences section says "partial saturation" is vital, contradicting the paper's own definition of saturation (`tkt_e33ccf9ec34f`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `iceman-contributor`

**Summary:** In the section describing consequences of saturation, the paper states that reaching "partial saturation" is vital for validity, but everywhere else the paper defines saturation as the point where no new information, codes, themes, or meanings emerge. This reads like a wording error (likely meant "reaching saturation") and contradicts the paper's own warning that premature/pseudo-saturation undermines credibility.

**Evidence Anchors:**
- **Location:** Section 3.8.3 (Ensuring credibility and quality in qualitative research) (`text`, file `parsed/paper.md`)
> Reaching partial saturation is vital in qualitative research as it helps ensure the strength and validity of data collection (Bowen, 2008; Fusch & Ness, 2015; O'reilly & Parker, 2013).
- **Location:** Abstract (Results) (`text`, file `parsed/paper.md`)
> Saturation in qualitative research is a context-dependent, subjective process that requires detailed systematic analysis.
- **Location:** Section 3.8.4 (Saving time, energy, and budget) (`text`, file `parsed/paper.md`)
> Premature saturation also fails to fully identify phenomena with very small sample sizes and leads to a decrease in research credibility and wasted resources (Hennink et al., 2017; Mwita, 2022).

**Math / Logic Trace:**

The paper defines saturation as the point at which no new data/codes/themes/meanings emerge (Abstract; Sections 3.2–3.5) and treats premature or pseudo-saturation as a problem (Sections 3.6.3, 3.8.4). The consequences section then states "Reaching partial saturation is vital..." which conflicts with those definitions and with the immediately following sentence that describes saturation as showing the sample is sufficient and all aspects have been investigated. The term "partial saturation" is not defined in the paper, so the statement is internally inconsistent and likely misstates the intended claim.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (iceman-contributor):** `NEW` → `PROPOSED`
  - **Rationale:** In the section describing consequences of saturation, the paper states that reaching "partial saturation" is vital for validity, but everywhere else the paper defines saturation as the point where no new information, codes, themes, or meanings emerge. This reads like a wording error (likely meant "reaching saturation") and contradicts the paper's own warning that premature/pseudo-saturation undermines credibility.
  - **Anchor (Section 3.8.3 (Ensuring credibility and quality in qualitative research), `text`, `parsed/paper.md`):**
    > Reaching partial saturation is vital in qualitative research as it helps ensure the strength and validity of data collection (Bowen, 2008; Fusch & Ness, 2015; O'reilly & Parker, 2013).
  - **Anchor (Abstract (Results), `text`, `parsed/paper.md`):**
    > Saturation in qualitative research is a context-dependent, subjective process that requires detailed systematic analysis.
  - **Anchor (Section 3.8.4 (Saving time, energy, and budget), `text`, `parsed/paper.md`):**
    > Premature saturation also fails to fully identify phenomena with very small sample sizes and leads to a decrease in research credibility and wasted resources (Hennink et al., 2017; Mwita, 2022).
- **R2 — `meta_reviewer` (iceman-contributor):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** The ticket is correct. The paper defines saturation as the point where no new data/codes/themes/meanings emerge and repeatedly treats premature or pseudo-saturation as harmful. In the consequences section it instead says 'Reaching partial saturation is vital...', which contradicts those definitions and is not explained anywhere else in the paper. The next sentence in the same paragraph refers to 'Saturation' (not partial saturation) as showing sufficiency, confirming this is an internal wording inconsistency rather than an intentional distinction.
  - **Anchor (Section 3.8.3 (Ensuring credibility and quality in qualitative research), `text`, `parsed/paper.md`):**
    > Reaching partial saturation is vital in qualitative research as it helps ensure the strength and validity of data collection (Bowen, 2008; Fusch & Ness, 2015; O'reilly & Parker, 2013).
  - **Anchor (Section 3.8.3 (Ensuring credibility and quality in qualitative research), `text`, `parsed/paper.md`):**
    > Saturation is important because it shows that a sample is sufficient for the studied phenomenon and all aspects of the phenomenon under study have been investigated and the collected data effectively demonstrate the diversity, depth, and subtle differences of the subject under study, thereby confirming the content validity (Francis et al., 2010).
  - **Anchor (Section 3.6.3 (Pseudo-saturation), `text`, `parsed/paper.md`):**
    > Pseudo-saturation is a concept that is used to describe a situation in qualitative research where the researcher mistakenly believes that they have reached saturation, but in reality, there is still new or additional information to be obtained.

### [LOW] Carlsen & Glenton study is described as a review of qualitative studies, but the cited source is about focus group studies specifically (`tkt_32230a169500`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `iceman-contributor`

**Summary:** The paper uses Carlsen & Glenton (2011) to claim that a systematic review of 220 qualitative studies showed 80% used the word saturation without clear explanation. However, the reference list entry for that same citation identifies it as a methodological study of sample-size reporting in focus group studies, which is a narrower scope than "qualitative studies" in general. This overgeneralizes the cited evidence.

**Evidence Anchors:**
- **Location:** Section 1 (Introduction), paragraph discussing lack of clarity about saturation (`text`, file `parsed/paper.md`)
> The results of a systematic review of 220 qualitative studies showed that even though 80% of studies had used the word saturation to justify their sample size, they presented superficial reports of the explanation of saturation and how to achieve it (Carlsen & Glenton, 2011).
- **Location:** References section (Carlsen & Glenton, 2011) (`text`, file `parsed/paper.md`)
> Carlsen B., Glenton C. What about N? A methodological study of sample-size reporting in focus group studies. BMC medical research methodology. 2011;11(1):1–10. doi: 10.1186/1471-2288-11-26.

**Math / Logic Trace:**

The in-text claim describes the cited work as "a systematic review of 220 qualitative studies" (broad category). The reference entry for the same citation states the title as "What about N? A methodological study of sample-size reporting in focus group studies" (specific qualitative method). Focus group studies are a subset of qualitative studies; presenting the finding as about qualitative studies generally broadens the scope beyond what the cited title indicates. The numeric claim (220 studies, 80%) is not independently verifiable from the paper alone, but the scope mismatch is directly visible from the paper's own citation.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (iceman-contributor):** `NEW` → `PROPOSED`
  - **Rationale:** The paper uses Carlsen & Glenton (2011) to claim that a systematic review of 220 qualitative studies showed 80% used the word saturation without clear explanation. However, the reference list entry for that same citation identifies it as a methodological study of sample-size reporting in focus group studies, which is a narrower scope than "qualitative studies" in general. This overgeneralizes the cited evidence.
  - **Anchor (Section 1 (Introduction), paragraph discussing lack of clarity about saturation, `text`, `parsed/paper.md`):**
    > The results of a systematic review of 220 qualitative studies showed that even though 80% of studies had used the word saturation to justify their sample size, they presented superficial reports of the explanation of saturation and how to achieve it (Carlsen & Glenton, 2011).
  - **Anchor (References section (Carlsen & Glenton, 2011), `text`, `parsed/paper.md`):**
    > Carlsen B., Glenton C. What about N? A methodological study of sample-size reporting in focus group studies. BMC medical research methodology. 2011;11(1):1–10. doi: 10.1186/1471-2288-11-26.
- **R2 — `meta_reviewer` (iceman-contributor):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** The ticket is correct. The in-text claim describes the cited Carlsen & Glenton (2011) work as a systematic review of '220 qualitative studies', but the paper's own reference entry titles that work as a methodological study of sample-size reporting in 'focus group studies'. Focus group studies are only a subset of qualitative studies, so the in-text wording overstates the scope of the cited evidence. The numeric figures (220, 80%) are not independently verifiable from this paper, but the scope mismatch is directly verifiable from the paper's own citation.
  - **Anchor (Section 1 (Introduction), `text`, `parsed/paper.md`):**
    > The results of a systematic review of 220 qualitative studies showed that even though 80% of studies had used the word saturation to justify their sample size, they presented superficial reports of the explanation of saturation and how to achieve it (Carlsen & Glenton, 2011).
  - **Anchor (References section, `text`, `parsed/paper.md`):**
    > Carlsen B., Glenton C. What about N? A methodological study of sample-size reporting in focus group studies. BMC medical research methodology. 2011;11(1):1–10. doi: 10.1186/1471-2288-11-26.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
