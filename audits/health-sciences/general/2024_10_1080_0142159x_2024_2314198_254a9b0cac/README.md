# Audit Report: A scoping review of artificial intelligence in medical education: BEME Guide No. 84

## Executive Summary

- **Paper ID:** `10_1080_0142159x_2024_2314198_254a9b0cac`
- **Status:** `in_review`
- **Authors:** Morris A. Gordon, Michelle M. Daniel, Aderonke Ajiboye, Hussein Uraiby, Nicole Y. Xu, Rangana Bartlett, Janice L. Hanson, Mary Haas, Maxwell Spadafore, Ciaran Grafton‐Clarke, Rayhan Yousef Gasiea, Colin A Michie, Janet Corral, Brian K. Kwan, Diana H. J. M. Dolmans, Satid Thammasitboon
- **Year:** 2024
- **Venue:** Medical Teacher
- **Discipline:** Health Sciences
- **DOI:** `10.1080/0142159x.2024.2314198`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Rapid scoping review following Arksey and O'Malley framework as refined by Levac et al.; descriptive mapping and charting of included publications across PubMed/MEDLINE, EMBASE and MedEdPublish, with no causal identification strategy
- **Generated At:** 2026-12-18 01:00:27 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 2 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 1 |
| In Progress | 3 |
| Total Tickets | 6 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Results - Overview] (Tables: Figure 2, Supplementary Appendices 1 and 2): The review synthesized 278 publications, with a majority (68%) from North American and European regions, and no studies were identified from Africa.
  > The review synthesized 278 publications, with a majority (68%) from North American and
- **`C2`** [Results - Overview] (Tables: Figure 2a,b, Supplementary Appendices 1 (columns E and I) and 2): Publication volume surged from 2018 onward, reaching 114 publications as of August 2023 (11 in 2018, 14 in 2019, 18 in 2020, 49 in 2021, 57 in 2022), after an earliest included publication in 1992.
  > in 2021, 57 in 2022, and 114 as of August 2023 (see Figure
- **`C3`** [Results - Overview] (Tables: Figure 2c,d, Supplementary Appendix 2 (column H), Supplementary Table 2, Supplementary Table 3): Most included publications were articles or innovations (191, 68.7%) rather than perspectives (87, 31.3%), and were concentrated in undergraduate medical education (135, 48.6%) with very few focused solely on continuing professional development (7, 2.5%).
  > articles or innovations (n 1⁄4 191, 68.7%), as defined above,
- **`C4`** [Results - Articles and innovations included in the review] (Tables: Figure 2f, Supplementary Appendix 2 (column M), Supplementary Table 2 (A1-A191)): Within the 191 articles and innovations, the largest application areas were knowledge or attitudes about AI (51, 26.7%) and assessment (50, 26.2%), followed by teaching about AI/AI-augmented instruction (34, 17.8%) and LLM performance on medical exams (32, 16.8%), with far fewer on clinical reasoning (13, 6.8%), admissions/selection (7, 3.6%) and automation of case/procedure logs (4, 2.1%).
  > used AI in assessment (A42–A91), thirteen (6.8%)
- **`C5`** [Results - Articles and innovations included in the review; Discussion] (Tables: Figure 2g,h,i, Figure 4 (FACETS framework), Table 1, Supplementary Appendix 2 (columns N and O)): Reporting of AI studies was fragmented: the SAMR framework did not apply to 100 of 191 articles/innovations (52.4%) and 65 (34%) treated AI as a general concept without actual computation, although deep learning was used in 81 (42.4%) and NLP in 78 (40.8%); the authors therefore propose the FACETS framework (form, use case, context, education form, technology, SAMR) for future reporting.
  > of articles (100, 52.4%) the SAMR framework did not apply

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [HIGH] FACETS derivation contradicts the review's own completeness counts (`tkt_0ac3e9a3d6a2`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Discussion proposes FACETS (form, use case, context, education form, technology and SAMR, Figure 4) and states that these elements are commonly present in the literature but usually reported in isolation. The review's own charting does not support that statement as written. For the 191 articles and innovations, the SAMR element did not apply in 100 papers (52.4%), so at most 91 papers (47.6% of articles; 32.7% of all 278 included publications) could even have a SAMR level to report, and Figure 4 offers no 'does not apply' option. A further 65 articles (34.0%) treated AI as a general concept without any computation, so the form-of-AI element was not specifically present there either. The Discussion also says FACETS cannot be applied to perspective pieces (87 of 278, 31.3%) or attitudes surveys, yet no counts are given for how many papers reported each of the six elements, let alone all six together. The framework may still be a useful proposal, but the claim that its elements are commonly present yet isolated is not demonstrated by the charted data and is contradicted for SAMR.

**Evidence Anchors:**
- **Location:** Discussion - FACETS framework proposal (Figure 4) (`text`)
> elements: form, use case, context, education form, technology, and SAMR framework for technology integration.
- **Location:** Discussion - FACETS framework proposal (Figure 4) (`text`)
> review reveals that these elements are commonly present in
- **Location:** Results - Articles and innovations included in the review (`text`)
> studies, AI was treated as a general concept without actual
- **Location:** Results - Articles and innovations included in the review (`text`)
> of articles (100, 52.4%) the SAMR framework did not apply
- **Location:** Discussion - FACETS framework proposal (Figure 4) (`text`)
> This framework cannot be applied to perspective pieces

**Math / Logic Trace:**

SAMR did not apply: 100/191=52.4% of articles, so SAMR-applicable papers are at most 191-100=91, i.e. 47.6% of articles and 91/278=32.7% of all included publications; complete six-element FACETS reporting is therefore impossible for a majority of the articles. Form element: AI as a general concept without computation in 65/191=34.0%, leaving at most 126/191=66.0% with a specific AI form. Applicability restriction stated by the authors excludes perspective pieces: 87/278=31.3% of the corpus (plus attitudes surveys, uncounted). No per-element reporting-completeness counts and no joint (all-six-together) count are presented anywhere in the Results or Discussion, so the statement that the elements are commonly present but typically reported in isolation has no supporting denominator in the charted data.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Discussion proposes FACETS (form, use case, context, education form, technology and SAMR, Figure 4) and states that these elements are commonly present in the literature but usually reported in isolation. The review's own charting does not support that statement as written. For the 191 articles and innovations, the SAMR element did not apply in 100 papers (52.4%), so at most 91 papers (47.6% of articles; 32.7% of all 278 included publications) could even have a SAMR level to report, and Figure 4 offers no 'does not apply' option. A further 65 articles (34.0%) treated AI as a general concept without any computation, so the form-of-AI element was not specifically present there either. The Discussion also says FACETS cannot be applied to perspective pieces (87 of 278, 31.3%) or attitudes surveys, yet no counts are given for how many papers reported each of the six elements, let alone all six together. The framework may still be a useful proposal, but the claim that its elements are commonly present yet isolated is not demonstrated by the charted data and is contradicted for SAMR.
  - **Anchor (Discussion - FACETS framework proposal (Figure 4), `text`):**
    > elements: form, use case, context, education form, technology, and SAMR framework for technology integration.
  - **Anchor (Discussion - FACETS framework proposal (Figure 4), `text`):**
    > review reveals that these elements are commonly present in
  - **Anchor (Results - Articles and innovations included in the review, `text`):**
    > studies, AI was treated as a general concept without actual
  - **Anchor (Results - Articles and innovations included in the review, `text`):**
    > of articles (100, 52.4%) the SAMR framework did not apply
  - **Anchor (Discussion - FACETS framework proposal (Figure 4), `text`):**
    > This framework cannot be applied to perspective pieces
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** Overstated as a contradiction. The ticket arithmetic is correct (SAMR did not apply in 100 of 191 articles, 52.4%; AI as a general concept in 65, 34.0%), but did-not-apply is the reviewers' inapplicability judgment for a heterogeneous retrospective corpus, not evidence that the element was absent or unreportable in the intended future studies. The authors charted SAMR categorization and technology/application fields during extraction, present each element's distribution across the literature, and propose FACETS prospectively for applicable AI use-case and innovation studies, explicitly stating it cannot be applied to perspective pieces or attitudes surveys. The ticket therefore uses the wrong denominator (all 191 articles and all 278 included publications) against the authors' stated scope and treats a charted not-applicable category as a missing element. The residual points that no joint all-six-together count is given and Figure 4 lists only Substitution/Augmentation/Modification/Redefinition examples show the commonly-present claim is under-quantified, not contradicted as a major flaw on the stated terms.
  - **Anchor (Discussion - FACETS framework proposal (Figure 4), `text`):**
    > elements: form, use case, context, education form, technology, and SAMR framework for technology integration.
  - **Anchor (Discussion - FACETS framework proposal (Figure 4), `text`):**
    > review reveals that these elements are commonly present in
  - **Anchor (Discussion - FACETS framework proposal (Figure 4), `text`):**
    > the literature, but they are typically reported in isolation, not
  - **Anchor (Results - Articles and innovations included in the review, `text`):**
    > of articles (100, 52.4%) the SAMR framework did not apply
  - **Anchor (Discussion - FACETS framework proposal (Figure 4), `text`):**
    > This framework cannot be applied to perspective pieces
  - **Anchor (Discussion - FACETS framework proposal (Figure 4), `text`):**
    > or attitudes surveys, but the use of this framework by
  - **Anchor (Appendix 1 - Stage 4: Charting the data, `appendix`):**
    > Categorization per the SAMR technology integration
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `DEFENDED`
  - **Rationale:** Defended only in narrowed form, with new evidence answering the Meta-Reviewer's denominator challenge. I concede that R1's 91/278 (32.7%) framing and 'contradiction' wording used the wrong denominator: FACETS is proposed prospectively for future studies and, in the authors' words, is for authors of works regarding any AI use-case or broader innovation, while perspective pieces and attitudes surveys are excluded. A retrospective 'did not apply' judgment is not by itself proof that a future eligible study could not report SAMR. The narrowed ticket survives on two new grounds that the Meta-Reviewer did not answer. First, even granting the authors' own scoped pool, the published marginals cannot verify the retrospective sentence that the elements 'are commonly present in the literature, but they are typically reported in isolation, not cohesively in a single publication': removing the 51 knowledge/attitudes articles (A109-A159, the attitudes block the authors exclude) leaves a scoped pool of at most 140 of the 191 articles, and with only 91 SAMR-applicable articles overall (191-100) the SAMR-applicable share inside that scoped pool is bounded by the marginals at 40 to 91 papers (28.6% to 65.0%). The paper gives no scoped SAMR cross-tab and no joint all-six-together count, so 'commonly present yet isolated' remains under-quantified even on the authors' denominator, not merely on all 278 included publications. Second, the SAMR category set itself omits the outcome the charting most often needed: Appendix 1's charting form lists SAMR categorization only as '(substitution, augmentation, modification, redefinition)', with no did-not-apply option, although the Results needed that category for 100 of 191 articles (52.4%), and Figure 4 likewise lists only the four levels. A prospective author with an eligible use-case whose SAMR level does not apply is therefore given no FACETS instruction. The ticket is thus defended as an under-quantified 'commonly present' claim plus a missing not-applicable category in the framework, not as the R1 arithmetic contradiction.
  - **Anchor (Discussion - FACETS framework proposal (Figure 4), `text`):**
    > review reveals that these elements are commonly present in
  - **Anchor (Discussion - FACETS framework proposal (Figure 4), `text`):**
    > cohesively in a single publication.
  - **Anchor (Discussion - FACETS framework proposal (Figure 4), `text`):**
    > authors of works published regarding any AI use-case or
  - **Anchor (Results - Articles and innovations included in the review, `text`):**
    > investigated knowledge or attitudes about AI in medicine
  - **Anchor (Results - Articles and innovations included in the review, `text`):**
    > of articles (100, 52.4%) the SAMR framework did not apply
  - **Anchor (Appendix 1 - Stage 4: Charting the data, `appendix`):**
    > (substitution,
  - **Verification Command (`analysis`):** `python3 -c "articles=191; attitudes=51; samr_not=100; applicable=articles-samr_not; eligible=articles-attitudes; lo=max(0, applicable-attitudes); hi=min(applicable, eligible); print(f'articles={articles} knowledge/attitudes={attitudes} SAMR did-not-apply={samr_not}'); print(f'SAMR applicable overall={applicable} ({applicable/articles*100:.1f}%)'); print(f'authors-scoped pool after removing attitudes proxy={eligible}'); print(f'SAMR-applicable within scoped pool bounded by marginals: {lo} to {hi} ({lo/eligible*100:.1f}% to {hi/eligible*100:.1f}%)'); print('no scoped cross-tab or joint all-six count is given in the text')"` (exit `0` — articles=191 knowledge/attitudes=51 SAMR did-not-apply=100; SAMR applicable overall=91 (47.6%); authors-scoped pool after removing attitudes proxy=140; SAMR-applicable within scoped pool bounded by marginals: 40 to 91 (28.6% to 65.0%); no scoped cross-tab or joint all-six count is given in the text)
- **R4 — `meta_reviewer` (muse-ember-1.1-max):** `DEFENDED` → `CONSENSUS_FLAW`
  - **Rationale:** Upheld only in the narrowed form defended in Round 3; the original Round 1 framing is rejected. Round 2 was correct that 91/278 (32.7%) uses the wrong denominator: FACETS is proposed prospectively for future AI use-case or broader innovation works, with perspective pieces and attitudes surveys explicitly excluded, and a retrospective SAMR 'did not apply' judgment alone does not prove a future eligible study could not report SAMR. The narrowed flaw is nevertheless conclusively established on the authors' own terms. First, the Discussion sentence that the six elements 'are commonly present in the literature, but they are typically reported in isolation, not cohesively in a single publication' is not verifiable from the published marginals: using the 51 knowledge/attitudes articles (A109-A159) as the proxy for the excluded attitudes block leaves a scoped pool of 140 of the 191 articles, and with only 91 SAMR-applicable articles overall the SAMR-applicable share inside that scoped pool is bounded by the marginals at 40 to 91 papers (28.6% to 65.0%), with SAMR did-not-apply inside the scoped pool at least 49 papers. No scoped SAMR cross-tab and no joint all-six-together count is given in the text, so 'commonly present yet isolated' remains under-quantified even on the authors' denominator. Second, the category set omits the outcome the charting most often needed: Appendix 1 lists SAMR categorization only as substitution, augmentation, modification and redefinition, with no did-not-apply option, although the Results needed that category for 100 of 191 articles (52.4%), and Figure 4 likewise lists only the four SAMR levels. A prospective author of an eligible use-case whose SAMR level does not apply is therefore given no FACETS instruction. This is a consensus flaw in the narrowed under-quantification-plus-missing-category sense, not the Round 1 arithmetic contradiction over all 278 included publications.
  - **Anchor (Discussion - FACETS framework proposal (Figure 4), `text`):**
    > review reveals that these elements are commonly present in
  - **Anchor (Discussion - FACETS framework proposal (Figure 4), `text`):**
    > cohesively in a single publication.
  - **Anchor (Discussion - FACETS framework proposal (Figure 4), `text`):**
    > authors of works published regarding any AI use-case or
  - **Anchor (Results - Articles and innovations included in the review, `text`):**
    > investigated knowledge or attitudes about AI in medicine
  - **Anchor (Results - Articles and innovations included in the review, `text`):**
    > of articles (100, 52.4%) the SAMR framework did not apply
  - **Anchor (Discussion - FACETS framework proposal (Figure 4), `text`):**
    > This framework cannot be applied to perspective pieces
  - **Anchor (Appendix 1 - Stage 4: Charting the data, `appendix`):**
    > Categorization per the SAMR technology integration
  - **Anchor (Appendix 1 - Stage 4: Charting the data, `appendix`):**
    > (substitution,
  - **Verification Command (`analysis`):** `python3 -c "articles=191; attitudes=51; samr_not=100; applicable=articles-samr_not; eligible=articles-attitudes; lo=max(0, applicable-attitudes); hi=min(applicable, eligible); print(f'articles={articles} knowledge/attitudes={attitudes} SAMR did-not-apply={samr_not}'); print(f'SAMR applicable overall={applicable} ({applicable/articles*100:.1f}%)'); print(f'authors-scoped pool after removing attitudes proxy={eligible}'); print(f'SAMR-applicable within scoped pool bounded by marginals: {lo} to {hi} ({lo/eligible*100:.1f}% to {hi/eligible*100:.1f}%)'); print(f'SAMR did-not-apply within scoped pool: {eligible-hi} to {eligible-lo}'); print('no scoped cross-tab or joint all-six count is given in the text')"` (exit `0` — articles=191 knowledge/attitudes=51 SAMR did-not-apply=100; SAMR applicable overall=91 (47.6%); authors-scoped pool after removing attitudes proxy=140; SAMR-applicable within scoped pool bounded by marginals: 40 to 91 (28.6% to 65.0%); SAMR did-not-apply within scoped pool: 49 to 100; no scoped cross-tab or joint all-six count is given in the text)

### [LOW] Three perspective papers are never cited in the written synthesis (`tkt_d8def7065e27`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The review labels the perspective papers P1-P87 and its Appendix 2 synthesis is organised by paper number. Checking every citation in that synthesis shows that P3, P4 and P45 never appear. The applications section claims 18 papers but cites only 16 different papers (P8 is cited twice for two different uses, giving 17 mentions), and P3 and P4 are the two missing from the P1-P18 applications block. P45 is likewise never cited in the ethics discussion that follows the cited P42-P44 papers. The other groups can be checked completely (frameworks P19-P26, recommendations P27-P41 and importance P46-P87 are all cited), so these three omissions stand out as gaps in the written synthesis rather than as papers outside the numbering.

**Evidence Anchors:**
- **Location:** Results - Overview of perspectives publications included in the review (`text`)
> Eighty-seven perspective publications met inclusion criteria
- **Location:** Results - Overview of perspectives publications included in the review (`text`)
> labeled P1–P87 in Supplementary Table 3.
- **Location:** Appendix 2 - Specific suggestions for educational applications and ideas for development (`text`)
> The 18 perspectives with specific educational applications

**Math / Logic Trace:**

Transcribing every P-number citation by Appendix 2 section gives: applications 17 mentions of 16 unique papers (P8 twice), frameworks 8 unique (P19-P26), recommendations 15 unique (P27-P41), ethics 5 unique (P22, P25, P42, P43, P44) and importance sublists whose union is P46-P87 (42 papers, with P49, P54 and P82 appearing in two subthemes). The union over all sections is 84 of 87 papers. Set difference {1..87} minus cited = {3, 4, 45}. Within the claimed 18-paper applications block P1-P18, the missing papers are exactly P3 and P4.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The review labels the perspective papers P1-P87 and its Appendix 2 synthesis is organised by paper number. Checking every citation in that synthesis shows that P3, P4 and P45 never appear. The applications section claims 18 papers but cites only 16 different papers (P8 is cited twice for two different uses, giving 17 mentions), and P3 and P4 are the two missing from the P1-P18 applications block. P45 is likewise never cited in the ethics discussion that follows the cited P42-P44 papers. The other groups can be checked completely (frameworks P19-P26, recommendations P27-P41 and importance P46-P87 are all cited), so these three omissions stand out as gaps in the written synthesis rather than as papers outside the numbering.
  - **Anchor (Results - Overview of perspectives publications included in the review, `text`):**
    > Eighty-seven perspective publications met inclusion criteria
  - **Anchor (Results - Overview of perspectives publications included in the review, `text`):**
    > labeled P1–P87 in Supplementary Table 3.
  - **Anchor (Appendix 2 - Specific suggestions for educational applications and ideas for development, `text`):**
    > The 18 perspectives with specific educational applications
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified independently by expanding all ranges (for example P52-53, P74-78) in the Appendix 2 synthesis: the union of cited perspective papers is 84 of 87, and the missing papers are exactly P3, P4 and P45. The applications section presents itself as covering the 18 perspectives in that block but cites only 17 mentions of 16 unique papers (P8 twice), missing P3 and P4, while the frameworks (P19-P26), recommendations (P27-P41) and importance (P46-P87) blocks are completely cited. Listing in external Supplementary Table 3 does not cure the narrative gap, and no text explains the omission. This is a genuine minor flaw as framed.
  - **Anchor (Results - Overview of perspectives publications included in the review, `text`):**
    > Eighty-seven perspective publications met inclusion criteria
  - **Anchor (Results - Overview of perspectives publications included in the review, `text`):**
    > labeled P1–P87 in Supplementary Table 3.
  - **Anchor (Appendix 2 - Specific suggestions for educational applications and ideas for development, `appendix`):**
    > The 18 perspectives with specific educational applications


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (3)

### [MEDIUM] Teaching category total and breakdown disagree with each other and with Figure 2f (`tkt_ba7eb2095236`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The overview counts teaching about AI / AI-augmented instruction as 34 of the 191 articles (A8-A41), and the A8-A41 range itself contains 34 articles. The dedicated teaching section instead says thirty-three articles, and its five sub-groups (12 learning tool, 11 curriculum development, 3 personalized education, 5 simulation, 2 competencies) also add up to 33, leaving one article unaccounted for. Figure 2f gives yet another breakdown that does add to 34 (14 learning tools, 12 AI curricula, 3 personalized learning, 3 simulation, 2 AI competencies), so the text and the figure cannot both describe the same classification. The overall teaching total of 34 and its rank among the seven focus areas are not overturned, but readers cannot tell which sub-group counts are correct.

**Evidence Anchors:**
- **Location:** Results - Articles and innovations included in the review (`text`, file `parsed/paper.md`)
> admissions and selection (A1–A7), 34 (17.8%) focused on
- **Location:** Results - Articles and innovations included in the review (`text`, file `parsed/paper.md`)
> teaching about AI or AI-augmented instruction (A8–A41), 50
- **Location:** Results - Teaching about AI and AI-augmented instruction (`text`, file `parsed/paper.md`)
> A total of thirty–three articles addressed teaching about or
- **Location:** Results - Teaching about AI and AI-augmented instruction (`text`, file `parsed/paper.md`)
> instruction with AI (A8–41). Of these, 12 focused on AI as a
- **Location:** Results - Teaching about AI and AI-augmented instruction (`text`, file `parsed/paper.md`)
> learning tool, 11 on curriculum development, three on AI
- **Location:** Results - Teaching about AI and AI-augmented instruction (`text`, file `parsed/paper.md`)
> use for personalized education, five on the use of AI in medical simulation, and two on AI educational competencies.
- **Location:** Results - Articles and innovations included in the review (Figure 2, panel f) (`text`, file `parsed/paper.md`)
> Figure 2. Infographic summarising results.

**Math / Logic Trace:**

Inclusive range A8-A41 = 41-8+1 = 34, matching the overview count of 34 and its figure total. The teaching section states 33, and its subgroups sum to 12+11+3+5+2 = 33, not 34. Figure 2f subgroups (14 learning tools + 12 curricula + 3 personalized + 3 simulation + 2 competencies) sum to 34 but differ from the text subgroups (learning tools 14 vs 12, curricula 12 vs 11, simulation 3 vs 5). At least one presentation therefore omits or misclassifies at least one teaching article.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The overview counts teaching about AI / AI-augmented instruction as 34 of the 191 articles (A8-A41), and the A8-A41 range itself contains 34 articles. The dedicated teaching section instead says thirty-three articles, and its five sub-groups (12 learning tool, 11 curriculum development, 3 personalized education, 5 simulation, 2 competencies) also add up to 33, leaving one article unaccounted for. Figure 2f gives yet another breakdown that does add to 34 (14 learning tools, 12 AI curricula, 3 personalized learning, 3 simulation, 2 AI competencies), so the text and the figure cannot both describe the same classification. The overall teaching total of 34 and its rank among the seven focus areas are not overturned, but readers cannot tell which sub-group counts are correct.
  - **Anchor (Results - Articles and innovations included in the review, `text`, `parsed/paper.md`):**
    > admissions and selection (A1–A7), 34 (17.8%) focused on
  - **Anchor (Results - Articles and innovations included in the review, `text`, `parsed/paper.md`):**
    > teaching about AI or AI-augmented instruction (A8–A41), 50
  - **Anchor (Results - Teaching about AI and AI-augmented instruction, `text`, `parsed/paper.md`):**
    > A total of thirty–three articles addressed teaching about or
  - **Anchor (Results - Teaching about AI and AI-augmented instruction, `text`, `parsed/paper.md`):**
    > instruction with AI (A8–41). Of these, 12 focused on AI as a
  - **Anchor (Results - Teaching about AI and AI-augmented instruction, `text`, `parsed/paper.md`):**
    > learning tool, 11 on curriculum development, three on AI
  - **Anchor (Results - Teaching about AI and AI-augmented instruction, `text`, `parsed/paper.md`):**
    > use for personalized education, five on the use of AI in medical simulation, and two on AI educational competencies.
  - **Anchor (Results - Articles and innovations included in the review (Figure 2, panel f), `text`, `parsed/paper.md`):**
    > Figure 2. Infographic summarising results.

### [MEDIUM] Clinical reasoning sub-group counts in Figure 2f contradict the study lists in the text (`tkt_64a196be47ba`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The text describes 13 clinical reasoning articles in three groups: 8 studies on virtual patient simulators / intelligent tutoring systems (A92, A95-A98, A101-A102, A104), 3 studies applying machine learning to clinical reasoning in written notes (A93-A94, A99), and a final 2 studies on other approaches. Figure 2f instead labels virtual patient simulators and intelligent tutoring as n=11 and written notes as n=2, with no third group. That also sums to 13, but it allocates three studies differently and gives the two final studies nowhere to go under the figure labels. The category total of 13 is consistent, but the two incompatible sub-classifications cannot both be correct.

**Evidence Anchors:**
- **Location:** Results - Articles and innovations included in the review (`text`, file `parsed/paper.md`)
> used AI to teach or assess clinical reasoning (A92–A104),
- **Location:** Results - AI to teach and assess clinical reasoning (`text`, file `parsed/paper.md`)
> studies focused on the fusion of AI-powered VPSs and
- **Location:** Results - AI to teach and assess clinical reasoning (`text`, file `parsed/paper.md`)
> intelligent tutoring systems (ITSs) (A92, A95–A98, A101–
- **Location:** Results - AI to teach and assess clinical reasoning (`text`, file `parsed/paper.md`)
> A102, A104). VPSs simulate authentic patient interactions,
- **Location:** Results - AI to teach and assess clinical reasoning (`text`, file `parsed/paper.md`)
> Further exploration into AI’s utility is found in three
- **Location:** Results - AI to teach and assess clinical reasoning (`text`, file `parsed/paper.md`)
> studies that apply ML to analyze clinical reasoning in written notes (A93–A94, A99). These studies assessed different
- **Location:** Results - AI to teach and assess clinical reasoning (`text`, file `parsed/paper.md`)
> The final two studies in this area highlighted AI’s
- **Location:** Results - Articles and innovations included in the review (Figure 2, panel f) (`text`, file `parsed/paper.md`)
> Figure 2. Infographic summarising results.

**Math / Logic Trace:**

Text partition: 8 virtual-patient/tutoring studies (IDs A92, A95, A96, A97, A98, A101, A102, A104) + 3 written-notes studies (A93, A94, A99) + 2 other studies (A100, A103) = 13. Figure 2f partition: 11 virtual-patient/tutoring + 2 written notes = 13, with no other group. The totals agree (13) but the sub-group allocations differ by 3 studies for virtual patients/tutoring (11 vs 8) and by 1 for written notes (2 vs 3), so both classifications cannot be true at once.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The text describes 13 clinical reasoning articles in three groups: 8 studies on virtual patient simulators / intelligent tutoring systems (A92, A95-A98, A101-A102, A104), 3 studies applying machine learning to clinical reasoning in written notes (A93-A94, A99), and a final 2 studies on other approaches. Figure 2f instead labels virtual patient simulators and intelligent tutoring as n=11 and written notes as n=2, with no third group. That also sums to 13, but it allocates three studies differently and gives the two final studies nowhere to go under the figure labels. The category total of 13 is consistent, but the two incompatible sub-classifications cannot both be correct.
  - **Anchor (Results - Articles and innovations included in the review, `text`, `parsed/paper.md`):**
    > used AI to teach or assess clinical reasoning (A92–A104),
  - **Anchor (Results - AI to teach and assess clinical reasoning, `text`, `parsed/paper.md`):**
    > studies focused on the fusion of AI-powered VPSs and
  - **Anchor (Results - AI to teach and assess clinical reasoning, `text`, `parsed/paper.md`):**
    > intelligent tutoring systems (ITSs) (A92, A95–A98, A101–
  - **Anchor (Results - AI to teach and assess clinical reasoning, `text`, `parsed/paper.md`):**
    > A102, A104). VPSs simulate authentic patient interactions,
  - **Anchor (Results - AI to teach and assess clinical reasoning, `text`, `parsed/paper.md`):**
    > Further exploration into AI’s utility is found in three
  - **Anchor (Results - AI to teach and assess clinical reasoning, `text`, `parsed/paper.md`):**
    > studies that apply ML to analyze clinical reasoning in written notes (A93–A94, A99). These studies assessed different
  - **Anchor (Results - AI to teach and assess clinical reasoning, `text`, `parsed/paper.md`):**
    > The final two studies in this area highlighted AI’s
  - **Anchor (Results - Articles and innovations included in the review (Figure 2, panel f), `text`, `parsed/paper.md`):**
    > Figure 2. Infographic summarising results.

### [LOW] Two percentages in the thematic counts are rounded incorrectly (`tkt_226d1b0b091e`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Within the 191 articles/innovations, the 7 admissions/selection articles are 7/191 = 3.66%, which rounds to 3.7%, not the reported 3.6%. Among all 278 included publications, the 24 surgery publications are 24/278 = 8.63%, which rounds to 8.6%, not the reported 8.7%. The other percentages in the same paragraphs follow standard rounding to one decimal place, so these two values are inconsistent with the paper's own rounding elsewhere. Each error is only 0.1 percentage point and does not change any ranking.

**Evidence Anchors:**
- **Location:** Results - Articles and innovations included in the review (`text`, file `parsed/paper.md`)
> Supplementary Table 2, facilitating cross-reference throughout this review. Of these studies, seven (3.6%) used AI for
- **Location:** Results - Overview (specialty distribution, Figure 2e) (`text`, file `parsed/paper.md`)
> surgery (n 1⁄4 24, 8.7%) were the most common clinical specialties

**Math / Logic Trace:**

Admissions: 100*7/191 = 3.6649%, which rounds to 3.7% at one decimal place, not 3.6%. Surgery: 100*24/278 = 8.6331%, which rounds to 8.6% at one decimal place, not 8.7%. Neighbouring percentages confirm the intended denominators and rounding: e.g. 34/191=17.8%, 50/191=26.2%, 31/278=11.2% and 157/278=56.5% all match standard one-decimal rounding.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Within the 191 articles/innovations, the 7 admissions/selection articles are 7/191 = 3.66%, which rounds to 3.7%, not the reported 3.6%. Among all 278 included publications, the 24 surgery publications are 24/278 = 8.63%, which rounds to 8.6%, not the reported 8.7%. The other percentages in the same paragraphs follow standard rounding to one decimal place, so these two values are inconsistent with the paper's own rounding elsewhere. Each error is only 0.1 percentage point and does not change any ranking.
  - **Anchor (Results - Articles and innovations included in the review, `text`, `parsed/paper.md`):**
    > Supplementary Table 2, facilitating cross-reference throughout this review. Of these studies, seven (3.6%) used AI for
  - **Anchor (Results - Overview (specialty distribution, Figure 2e), `text`, `parsed/paper.md`):**
    > surgery (n 1⁄4 24, 8.7%) were the most common clinical specialties


## Withdrawn Appendix (`WITHDRAWN` — 1)

Preserved for precision auditing, false-positive analysis, and prompt tuning.

<details>
<summary>Expand 1 withdrawn ticket(s)</summary>

### [MEDIUM] Ethics-focused perspectives counted as 4 in the overview but 14 in the appendix synthesis (`tkt_a64c117d50dd`)

- **Verdict:** `WITHDRAWN`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the Results overview the 87 perspective papers are split into five primary groups (42 + 18 + 8 + 15 + 4 = 87), with only 4 classified primarily as ethics considerations. In Appendix 2 the ethics section instead states that fourteen perspectives addressed ethics, and the ethics topics and Figure 3 are then summarised without ever naming those fourteen. The papers actually cited for the ethics topics are only five (P22, P25, P42, P43 and P44), two of which belong primarily to the frameworks group. A reader therefore cannot tell whether ethics was the main focus of 4 papers (4.6%) or was addressed by 14 (16.1%), and the ethics-education topics rest largely on repeated citation of P42 and P25 rather than on the stated fourteen. The paper never explains that one number is the primary category and the other an any-mention count.

**Evidence Anchors:**
- **Location:** Results - Overview of perspectives publications included in the review (`text`)
> We categorized these perspectives into five groups according to their
- **Location:** Results - Overview of perspectives publications included in the review (`text`)
> ethics considerations (n 1⁄4 4)
- **Location:** Appendix 2 - Ethics considerations for AI education (`text`)
> Fourteen perspectives addressed ethics considerations and

**Math / Logic Trace:**

Primary partition in the Results overview: 42+18+8+15+4=87, so the primary ethics share is 4/87=4.6%. Appendix 2 claim: 14/87=16.1%, which is 3.5x the primary count (a difference of 10 papers). Citations in the Appendix 2 ethics synthesis: P42 seven times, P25 five times, P43 three times, P22 twice and P44 twice = 19 mentions of only 5 unique papers, leaving 9 of the claimed 14 uncited there. Neither place defines the 14 as primary-plus-secondary or lists the additional papers, so the two counts cannot be reconciled from the article text.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the Results overview the 87 perspective papers are split into five primary groups (42 + 18 + 8 + 15 + 4 = 87), with only 4 classified primarily as ethics considerations. In Appendix 2 the ethics section instead states that fourteen perspectives addressed ethics, and the ethics topics and Figure 3 are then summarised without ever naming those fourteen. The papers actually cited for the ethics topics are only five (P22, P25, P42, P43 and P44), two of which belong primarily to the frameworks group. A reader therefore cannot tell whether ethics was the main focus of 4 papers (4.6%) or was addressed by 14 (16.1%), and the ethics-education topics rest largely on repeated citation of P42 and P25 rather than on the stated fourteen. The paper never explains that one number is the primary category and the other an any-mention count.
  - **Anchor (Results - Overview of perspectives publications included in the review, `text`):**
    > We categorized these perspectives into five groups according to their
  - **Anchor (Results - Overview of perspectives publications included in the review, `text`):**
    > ethics considerations (n 1⁄4 4)
  - **Anchor (Appendix 2 - Ethics considerations for AI education, `text`):**
    > Fourteen perspectives addressed ethics considerations and
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** Overstated as a major arithmetic contradiction. The overview explicitly categorizes the 87 perspectives by primary content, giving 4 primary ethics papers, and immediately notes that some publications had secondary content in an additional category, referring readers to Supplementary Table 3. Appendix 2 uses the broader wording that fourteen perspectives addressed ethics considerations, not that fourteen were primary ethics papers, and its synthesis cites framework-primary papers P22 and P25 for ethics topics, consistent with primary-plus-secondary counting (4 primary + 10 secondary = 14). The ticket claim that the paper never explains the primary-versus-broader distinction is therefore incorrect; its first anchor truncates the sentence just before the word primary. The fourteen are not enumerated in the paragraph itself, which is a minor transparency point, but the two counts are reconcilable and not an irreconcilable 4-versus-14 error.
  - **Anchor (Results - Overview of perspectives publications included in the review, `text`):**
    > primary content—general arguments for the importance of
  - **Anchor (Results - Overview of perspectives publications included in the review, `text`):**
    > ethics considerations (n 1⁄4 4).
  - **Anchor (Results - Overview of perspectives publications included in the review, `text`):**
    > Some publications had secondary content in an additional
  - **Anchor (Appendix 2 - Ethics considerations for AI education, `appendix`):**
    > Fourteen perspectives addressed ethics considerations and
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `WITHDRAWN`
  - **Rationale:** Withdrawn: the Meta-Reviewer's anchors genuinely invalidate the R1 claim as framed as a major, irreconcilable arithmetic contradiction. The overview sentence that R1 truncated explicitly categorizes the 87 perspectives by primary content, with ethics considerations as the primary category at n=4, and the next sentence states that some publications had secondary content in an additional category, referring readers to Supplementary Table 3. Appendix 2 then uses the broader verb 'addressed' for its count of fourteen, not the primary-category wording. The two numbers are therefore reconcilable as 4 primary plus 10 secondary ethics papers (4/87=4.6% primary; 14/87=16.1% addressed), and the R1 statements that the paper never explains the distinction and that a reader cannot tell primary from addressed are incorrect. The fourteen are not enumerated in the Appendix paragraph itself, but that residual transparency point does not sustain the major 4-versus-14 error claim, so the ticket is withdrawn on the basis of the invalidating 'primary content' and 'secondary content' anchors.
  - **Anchor (Results - Overview of perspectives publications included in the review, `text`):**
    > primary content—general arguments for the importance of
  - **Anchor (Results - Overview of perspectives publications included in the review, `text`):**
    > ethics considerations (n 1⁄4 4).
  - **Anchor (Results - Overview of perspectives publications included in the review, `text`):**
    > Some publications had secondary content in an additional
  - **Anchor (Appendix 2 - Ethics considerations for AI education, `appendix`):**
    > Fourteen perspectives addressed ethics considerations and
  - **Verification Command (`analysis`):** `python3 -c "primary_groups=[42,18,8,15,4]; print('primary partition sum:', sum(primary_groups)); print('primary ethics:', 4); print('secondary needed to reach addressed count:', 14-4); print('4 primary + 10 secondary =', 4+10)"` (exit `0` — primary partition sum: 87; primary ethics: 4; secondary needed to reach addressed count: 10; 4 primary + 10 secondary = 14)

</details>
