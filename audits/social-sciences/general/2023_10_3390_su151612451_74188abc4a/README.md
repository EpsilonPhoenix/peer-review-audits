# Audit Report: New Era of Artificial Intelligence in Education: Towards a Sustainable Multifaceted Revolution

## Executive Summary

- **Paper ID:** `10_3390_su151612451_74188abc4a`
- **Status:** `completed`
- **Authors:** Firuz Kamalov, David Santandreu Calonge, Ikhlaas Gurrib
- **Year:** 2023
- **Venue:** Sustainability
- **Discipline:** Social Sciences
- **DOI:** `10.3390/su151612451`
- **arXiv ID:** `2305.18303v2`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Scoping review following PRISMA-ScR; no causal identification strategy - descriptive/thematic synthesis of included literature (2019-June 2023)
- **Generated At:** 2026-12-17 23:31:22 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 4 total (4 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 0 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 1 |
| Total Tickets | 1 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Methodology / Section 3 Scoping Review] (Tables: Table 1): Evidence base and method: a scoping review searching Scopus and Google Scholar in May-June 2023 for 2019-June 2023 yielded 107 results (55 + 0 + 52 from three Boolean searches) and included 44 articles meeting the criteria (Table 1).
  > a total of 107 results.
- **`C2`** [Section 4 Results, Phase 5; Tables 2-5] (Tables: Table 2, Table 3, Table 4, Table 5): Four overarching application themes emerged from the 44 studies: (1) Personalized Learning, (2) Intelligent Tutoring Systems (ITS), (3) Assessment Automation, and (4) Teacher-Student Collaboration, each unpacked with benefits and challenges.
  > from the data: (1) Personalized Learning, (2) Intelligent Tutoring Systems (ITS), (3) Assessment Automation, and (4) Teacher–Student Collaboration.
- **`C3`** [Section 5 Advantages of AI in Education (Sections 5.1-5.3); Abstract; Tables 2-5] (Tables: Table 2, Table 3, Table 4, Table 5): Key claimed advantages of AI in education are (1) enhanced learning outcomes, (2) time and cost efficiency, and (3) global access to quality education.
  > learning outcomes, (2) time and cost efficiency, and (3) global access to quality education.
- **`C4`** [Section 6 Challenges and Ethical Considerations (Sections 6.1-6.4), especially 6.3 Plagiarism and Academic Integrity; Tables 2-5] (Tables: Table 2, Table 3, Table 4, Table 5): Key challenges are (1) data privacy and security, (2) bias and discrimination, (3) plagiarism and academic integrity, and (4) the teacher-student relationship; as an example, a cited Swedish survey of 5894 students reported 95% familiar with ChatGPT, 56% positive about using chatbots, 35% using ChatGPT regularly, 60% opposed to a ban on chatbots, and 77% against a ban on other AI tools.
  > related to AI include the following: (1) data privacy and security, (2) bias and discrimination,
- **`C5`** [Abstract; Section 1 Introduction; Section 8 Conclusions; Data Availability Statement] (Tables: Table 2, Table 3, Table 4, Table 5): Overall conclusion: the only way forward is to embrace AI in education while implementing guardrails to prevent its abuse; the authors frame this as a theoretical overview and state that an empirical study is required to provide more concrete results, with no new data created or analyzed in this study.
  > embrace the new technology, while implementing guardrails to prevent its abuse.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_dcec282f5867` | `sample_drift` | `HIGH` | sec:7_3_ai_literacy_and_ethics_education | max_N=5894 | min_analysis_N=450 (-5444, -92.4%) | Unexplained sample size drop from 5894 (sec:6_3_plagiarism_and_academic_integrity) to 450 (sec:7_3_ai_literacy_and_ethics_education): drop of 5444 observations (92.4%) with no nearby exclusion/attrition explanation. (`5894 students (sec:6_3_plagiarism_and_academic_integrity) -> 450 students (sec:7_3_ai_literacy_and_ethics_education)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 1)

Preserved for precision auditing, false-positive analysis, and prompt tuning.

<details>
<summary>Expand 1 withdrawn ticket(s)</summary>

### [HIGH] Screening counts in Section 3 do not reconcile: 21 records are unaccounted for (`tkt_3f728ff03828`)

- **Verdict:** `WITHDRAWN`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3 reports 107 search results and says 44 articles met the inclusion criteria, with listed exclusions of 15 non-English papers, 23 published before 2019, and 4 without full text. Those exclusions total 42, so 107 minus 42 leaves 65 articles, not 44. The remaining 21 records are not explained by any exclusion reason given in the text or Figure 4. The same passage also says the database search was limited to 2019-June 2023, yet counts 23 exclusions for being published before 2019, which cannot come from a search limited in that way as written. Together, these inconsistencies mean the screening process that produced the 44 included studies cannot be reproduced from the paper's own numbers.

**Evidence Anchors:**
- **Location:** Section 3 (Scoping Review), Methodology (`text`)
> a total of 107 results.
- **Location:** Section 3 (Scoping Review), Methodology, Phase 2 (`text`)
> the database search was limited to the past five years (2019 to June 2023).
- **Location:** Section 3 (Scoping Review), Methodology, Phase 3 (`text`)
> published in a language other than English (15), (b) were published before 2019 (23), and
- **Location:** Section 3 (Scoping Review), Methodology, Phase 3, and Figure 4 (`text`)
> (c) lacked full-text availability (4), as shown in Figure 4. A total of 44 articles met the

**Math / Logic Trace:**

Listed exclusions: 15 + 23 + 4 = 42. Reported search total minus listed exclusions: 107 - 42 = 65 expected remaining articles. Reported included articles: 44. Unexplained gap: 65 - 44 = 21 records (19.6% of the 107 search results; 32.3% of the expected 65). No additional exclusion category (such as duplicate removal) is reported in the passage to account for these 21 records. Separately, a search described as limited to 2019-June 2023 cannot as written yield 23 records excluded for having been published before 2019, so either the date limit or the pre-2019 exclusion count is misstated.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3 reports 107 search results and says 44 articles met the inclusion criteria, with listed exclusions of 15 non-English papers, 23 published before 2019, and 4 without full text. Those exclusions total 42, so 107 minus 42 leaves 65 articles, not 44. The remaining 21 records are not explained by any exclusion reason given in the text or Figure 4. The same passage also says the database search was limited to 2019-June 2023, yet counts 23 exclusions for being published before 2019, which cannot come from a search limited in that way as written. Together, these inconsistencies mean the screening process that produced the 44 included studies cannot be reproduced from the paper's own numbers.
  - **Anchor (Section 3 (Scoping Review), Methodology, `text`):**
    > a total of 107 results.
  - **Anchor (Section 3 (Scoping Review), Methodology, Phase 2, `text`):**
    > the database search was limited to the past five years (2019 to June 2023).
  - **Anchor (Section 3 (Scoping Review), Methodology, Phase 3, `text`):**
    > published in a language other than English (15), (b) were published before 2019 (23), and
  - **Anchor (Section 3 (Scoping Review), Methodology, Phase 3, and Figure 4, `text`):**
    > (c) lacked full-text availability (4), as shown in Figure 4. A total of 44 articles met the
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** The reviewer's headline claim is refuted by Figure 4, which the reviewer said does not explain the gap. I inspected the Figure 4 image itself (PDF page 8; the parsed text layer contains only its caption, which is why the boxes were missed). Figure 4 shows the full screening chain: Records Identified Through Database Search (n=107); duplicates removed (n=16); Records Screened (n=91); Records Excluded at screening (n=5); Full-Text Articles Assessed for Eligibility (n=86); then eligibility exclusions of 15 (language other than English) + 23 (published before 2019) + 4 (lacked full-text availability) = 42; Articles Included (n=44). The arithmetic reconciles exactly: 107-16=91, 91-5=86, 86-42=44. The supposedly unexplained 21 records are exactly 16 duplicates removed plus 5 screening-stage exclusions, both shown in Figure 4. The secondary wording point about describing the search as limited to 2019-June 2023 while also applying a before-2019 eligibility exclusion is loose phrasing at most; it does not support the ticket's central claim that 21 records are unaccounted for or that the 44 included studies cannot be reproduced from the paper's own numbers, because Figure 4 does account for them.
  - **Anchor (Section 3 (Scoping Review), Methodology, `text`):**
    > a total of 107 results.
  - **Anchor (Section 3 (Scoping Review), Methodology, Phase 3, `text`):**
    > (c) lacked full-text availability (4), as shown in Figure 4. A total of 44 articles met the
  - **Anchor (Figure 4 caption, after Table 1, `text`):**
    > Figure 4. Overview of literature search process using PRISMA-ScR.
  - **Anchor (Section 3 (Scoping Review), Methodology, Phase 3, `text`):**
    > published in a language other than English (15), (b) were published before 2019 (23), and
  - **Verification Command (`analysis`):** `python3 -c "total=107; duplicates_removed=16; screened=total-duplicates_removed; screening_excluded=5; fulltext_assessed=screened-screening_excluded; eligibility_excluded=15+23+4; included=fulltext_assessed-eligibility_excluded; print(f'{total}-{duplicates_removed}={screened}'); print(f'{screened}-{screening_excluded}={fulltext_assessed}'); print(f'{fulltext_assessed}-{eligibility_excluded}={included}'); print(f'explained gap: {duplicates_removed+screening_excluded}'); assert screened==91 and fulltext_assessed==86 and included==44; print('Reconciled: 16 duplicates + 5 screening exclusions = 21')"` (exit `0` — Prints 107-16=91, 91-5=86, 86-42=44, explained gap: 21, and 'Reconciled: 16 duplicates + 5 screening exclusions = 21', exiting 0. Numbers transcribed from Figure 4 boxes (107 identified, 16 duplicates removed, 91 screened, 5 excluded, 86 assessed, 15+23+4 eligibility exclusions, 44 included).)
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `WITHDRAWN`
  - **Rationale:** Withdrawn because the Meta-Reviewer's invalidating evidence genuinely refutes my R1 claim, and I have now verified it myself by rendering PDF page 8. My R1 search relied on the parsed text layer, which contains only the Figure 4 caption and not the boxes inside the figure image, so I wrongly said the gap was not explained in Figure 4. The invalidating EvidenceAnchor is 'Figure 4. Overview of literature search process using PRISMA-ScR.' together with '(c) lacked full-text availability (4), as shown in Figure 4. A total of 44 articles met the', and the invalidating VerificationCommand transcribed from the Figure 4 boxes shows the screening chain reconciles exactly: Records Identified (n=107), duplicates removed (n=16), Records Screened (n=91), Records Excluded at screening (n=5), Full-Text Articles Assessed for Eligibility (n=86), eligibility exclusions 15+23+4=42, Articles Included (n=44). That is 107-16=91, 91-5=86, and 86-42=44, so the 21 records I called unaccounted for are exactly 16 duplicates plus 5 screening-stage exclusions. The secondary wording point about describing the search as limited to 2019-June 2023 while also listing 23 pre-2019 exclusions is loose phrasing at most and does not rescue the ticket's central claim that the 44 included studies cannot be reproduced from the paper's own numbers, because Figure 4 does reproduce them. I therefore withdraw this ticket in full.
  - **Anchor (Section 3 (Scoping Review), Methodology, `text`):**
    > a total of 107 results.
  - **Anchor (Section 3 (Scoping Review), Methodology, Phase 3, `text`):**
    > (c) lacked full-text availability (4), as shown in Figure 4. A total of 44 articles met the
  - **Anchor (Figure 4 caption, after Table 1 (PDF page 8), `text`):**
    > Figure 4. Overview of literature search process using PRISMA-ScR.
  - **Anchor (Section 3 (Scoping Review), Methodology, Phase 3, `text`):**
    > published in a language other than English (15), (b) were published before 2019 (23), and
  - **Verification Command (`analysis`):** `python3 -c "total=107; dup=16; screened=total-dup; scr_excl=5; assessed=screened-scr_excl; elig_excl=15+23+4; included=assessed-elig_excl; print(f'{total}-{dup}={screened}'); print(f'{screened}-{scr_excl}={assessed}'); print(f'{assessed}-{elig_excl}={included}'); print(f'gap explained: {dup+scr_excl}'); assert screened==91 and assessed==86 and included==44 and dup+scr_excl==21; print('Reconciled: 16 duplicates + 5 screening exclusions = 21')"` (exit `0` — Prints 107-16=91, 91-5=86, 86-42=44, gap explained: 21, and 'Reconciled: 16 duplicates + 5 screening exclusions = 21', exiting 0. Numbers hardcoded from Figure 4 boxes on rendered PDF page 8 (107 identified, 16 duplicates removed, 91 screened, 5 excluded, 86 assessed, 15+23+4 eligibility exclusions, 44 included), matching the Meta-Reviewer's VerificationCommand.)

</details>
