# Audit Report: Unlocking the value of artificial intelligence in human resource management through AI capability framework

## Executive Summary

- **Paper ID:** `10_1016_j_hrmr_2022_100899_0ac0bff6d0`
- **Status:** `in_review`
- **Authors:** Soumyadeb Chowdhury, Prasanta Kumar Dey, Sian Joel-Edgar, Sudeshna Bhattacharya, Oscar Rodríguez-Espíndola, Amélie Abadie, Linh Truong
- **Year:** 2022
- **Venue:** Human Resource Management Review
- **Discipline:** Social Sciences
- **DOI:** `10.1016/j.hrmr.2022.100899`
- **Paper Type:** `review_survey`
- **Identification Strategy:** No causal identification strategy; systematic literature review using Latent Dirichlet Allocation (LDA) topic modelling of titles/abstracts followed by manual screening, coding and thematic synthesis
- **Generated At:** 2026-12-18 01:22:44 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 5 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 3 |
| Total Tickets | 8 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 2. Review Methodology and Figure 1: Selection process for the review] (Tables: Table 7): The review funnel starts with 14,376 records, falls to 12,812 after duplicate removal and to 216 articles under 35 topics after first screening, then to 72 eligible articles under 18 topics plus 12 from cross-referencing, for a final included set of 84 articles.
  > We found 84 articles relevant to the study matching these 18
topics.
- **`C2`** [Abstract; Section 4. Framework Development and Table 2: Resources to develop AI Capability] (Tables: Table 2): Organisations need to develop non-technical resources beyond technical resources - including human skills and competencies, leadership, team co-ordination, organisational culture and innovation mindset, governance strategy, and AI-employee integration strategy - to obtain value from AI in HRM.
  > Our findings show that organisations need to think beyond
technical resources, and focus on developing non-technical ones such as human skills and
competencies, leadership, team co-ordination, organisational culture and innovation mindset,
governance strategy, and most importantly AI-employee integration strategy.
- **`C3`** [Section 3. Findings; summarised in Figure 1 and Appendix 2 / Table 7] (Tables: Table 7): The review synthesises the included literature into five themes: (1) Applications of AI in HRM, (2) Collective Intelligence (AI-human collaboration), (3) AI and employment, (4) Drivers to AI adoption, and (5) Barriers to AI adoption.
  > The key research themes stemming from our review and analysis are:
(1) Applications of AI in HRM; (2) Collective Intelligence (i.e., AI-human collaboration); (3) AI and
employment; (4) Drivers to AI adoption; (5) Barriers to AI adoption.
- **`C4`** [Abstract; Section 4. Framework Development; Section 5.3 Practical Implications] (Tables: Table 2): The proposed AI capability framework offers managers a systematic way to self-assess organisational readiness to adopt and implement AI-enabled solutions in HRM.
  > our proposed framework offers a systematic
way for the managers to self-assess organisational readiness to adopt and implement AI-enabled
solutions in HRM.
- **`C5`** [Section 5.1 Research Propositions] (Tables: Table 2): The proposed framework's impact on organisational creativity, innovation, dynamic capability and business productivity is not empirically tested in this paper and warrants empirical investigation; Section 5.1 instead proposes research questions/propositions A1-A10.
  > the impact of the proposed
capabilities on organisational creativity, innovation, dynamic capability, and business productivity,
warrants empirical investigation.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_8d20a0a3f637` | `sample_drift` | `HIGH` | sec:methods | max_N=14376 | min_analysis_N=12 (-14364, -99.9%) | Unexplained sample size drop from 14376 (sec:methods) to 12 (sec:methods): drop of 14364 observations (99.9%) with no nearby exclusion/attrition explanation. (`n = 14376 (sec:methods) -> n=12 (sec:methods)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 5)

### [HIGH] Five Section 3 themes cannot be traced to the 18 topics in Appendix 2 (`tkt_ae20e3677c17`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3 says the literature was clustered into five themes and Figure 1 says 'Themes =5 from 18 topics', but Section 3 and Appendix 2 never assign each topic T1-T18 to a theme, give the number of articles per topic, or state the grouping rule. Appendix 2 names only 28-29 unique works across the 18 topics (31 citation entries including an undated Johnson fragment in T16), compared with the stated 84 articles matching those topics, and seven topics have a single named citation entry in that table. Topic T6 is even labelled 'Drivers and barriers to AI adoption', spanning two of the five themes separately listed in Section 3. A reader therefore cannot reproduce or check the five-theme synthesis, even though the paper describes the review process as transparent and reproducible.

**Evidence Anchors:**
- **Location:** Section 2, Figure 1: Selection process for the review (`text`, file `parsed/paper.md`)
> Themes =5 from 18 topics
- **Location:** Section 3. Findings (`text`, file `parsed/paper.md`)
> The key research themes stemming from our review and analysis are:
> (1) Applications of AI in HRM; (2) Collective Intelligence (i.e., AI-human collaboration); (3) AI and
> employment; (4) Drivers to AI adoption; (5) Barriers to AI adoption.
- **Location:** Section 3. Findings (`text`, file `parsed/paper.md`)
> cluster similar features to form research themes
- **Location:** Section 2. Review Methodology, Article Screening (`text`, file `parsed/paper.md`)
> We found 84 articles relevant to the study matching these 18
> topics.
- **Location:** Section 2. Review Methodology (`text`, file `parsed/paper.md`)
> to ensure that the review process is transparent, easily reproducible, and critically analyses and
> systematises research themes (stemming from the review).
- **Location:** Appendix 2 / Table 7, topic T6 (`table`, file `parsed/paper.md`)
> | T6 | Drivers and barriers to AI adoption | Tariq et al. (2021), Alsheibani et
- **Location:** Appendix 2 / Table 7, topic T1 (`table`, file `parsed/paper.md`)
> | T1 | AI and workforce analytics | Margherita, 2021 |
- **Location:** Appendix 2 / Table 7, topic T5 (`table`, file `parsed/paper.md`)
> | T5 | AI and organizational resilience | Arslan et al. (2021) |

**Math / Logic Trace:**

Premise 1 (Section 2 Figure 1 and Section 3): five themes are formed by clustering/coding the 18 topics. Premise 2 (Appendix 2 / Table 7): the 18 topics are listed with citations only - no theme column, no articles-per-topic counts, no keyword clusters and no coding rule are given in Section 3 or Appendix 2. Counting the Appendix 2 entries hardcoded in the verification script: 31 citation entries, 29 unique named works including the undated Johnson fragment in T16 (28 excluding it), with Krekel 2019 and Saha 2017 each listed for two topics, and 7 topics with a single entry. Against the stated 84 articles matching the 18 topics, 84-29=55 articles are not named for any topic in Appendix 2 (29/84=34.5% named). Topic T6's label contains both 'Drivers' and 'barriers', matching themes 4 and 5 simultaneously, so even a label-level assignment is not a partition of 18 topics into 5 themes. Conclusion: the topic-to-theme derivation behind claim C3 is unauditable from the published synthesis. This does not prove the five themes are substantively wrong, but they cannot be reproduced or checked as stated.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3 says the literature was clustered into five themes and Figure 1 says 'Themes =5 from 18 topics', but Section 3 and Appendix 2 never assign each topic T1-T18 to a theme, give the number of articles per topic, or state the grouping rule. Appendix 2 names only 28-29 unique works across the 18 topics (31 citation entries including an undated Johnson fragment in T16), compared with the stated 84 articles matching those topics, and seven topics have a single named citation entry in that table. Topic T6 is even labelled 'Drivers and barriers to AI adoption', spanning two of the five themes separately listed in Section 3. A reader therefore cannot reproduce or check the five-theme synthesis, even though the paper describes the review process as transparent and reproducible.
  - **Anchor (Section 2, Figure 1: Selection process for the review, `text`, `parsed/paper.md`):**
    > Themes =5 from 18 topics
  - **Anchor (Section 3. Findings, `text`, `parsed/paper.md`):**
    > The key research themes stemming from our review and analysis are:
    > (1) Applications of AI in HRM; (2) Collective Intelligence (i.e., AI-human collaboration); (3) AI and
    > employment; (4) Drivers to AI adoption; (5) Barriers to AI adoption.
  - **Anchor (Section 3. Findings, `text`, `parsed/paper.md`):**
    > cluster similar features to form research themes
  - **Anchor (Section 2. Review Methodology, Article Screening, `text`, `parsed/paper.md`):**
    > We found 84 articles relevant to the study matching these 18
    > topics.
  - **Anchor (Section 2. Review Methodology, `text`, `parsed/paper.md`):**
    > to ensure that the review process is transparent, easily reproducible, and critically analyses and
    > systematises research themes (stemming from the review).
  - **Anchor (Appendix 2 / Table 7, topic T6, `table`, `parsed/paper.md`):**
    > | T6 | Drivers and barriers to AI adoption | Tariq et al. (2021), Alsheibani et
  - **Anchor (Appendix 2 / Table 7, topic T1, `table`, `parsed/paper.md`):**
    > | T1 | AI and workforce analytics | Margherita, 2021 |
  - **Anchor (Appendix 2 / Table 7, topic T5, `table`, `parsed/paper.md`):**
    > | T5 | AI and organizational resilience | Arslan et al. (2021) |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed independently. I inspected Sections 2-6 (including the Conclusion limitations), Appendices 1-2 and Tables 5-7: topic codes T1-T18 occur only in the Appendix 2/Table 7 topic list, which has no theme column, articles-per-topic counts, keyword clusters or grouping rule, and Section 4 groups themes for the framework without assigning any topic to a theme. Re-running the hardcoded count reproducing Appendix 2 gives 31 citation entries, 29 unique named works including the undated Johnson fragment in T16 (28 excluding it), Krekel 2019 and Saha 2017 each listed twice, and 7 single-entry topics (T1,T5,T7,T8,T9,T11,T14); against the stated 84 articles matching the 18 topics, 55 are not named in Appendix 2 (34.5% named). T6 is labelled 'Drivers and barriers to AI adoption', spanning separately listed themes 4 and 5 in Section 3. The generic limitations acknowledgement that the authors relied on expert judgement does not supply the missing mapping, so the five-theme synthesis behind C3 remains unauditable despite the paper's claim of a transparent, easily reproducible process.
  - **Anchor (Section 2, Figure 1: Selection process for the review, `text`, `parsed/paper.md`):**
    > Themes =5 from 18 topics
  - **Anchor (Section 3. Findings, `text`, `parsed/paper.md`):**
    > The key research themes stemming from our review and analysis are:
    > (1) Applications of AI in HRM; (2) Collective Intelligence (i.e., AI-human collaboration); (3) AI and
    > employment; (4) Drivers to AI adoption; (5) Barriers to AI adoption.
  - **Anchor (Section 3. Findings, `text`, `parsed/paper.md`):**
    > cluster similar features to form research themes
  - **Anchor (Section 2. Review Methodology, Article Screening, `text`, `parsed/paper.md`):**
    > We found 84 articles relevant to the study matching these 18
    > topics.
  - **Anchor (Section 2. Review Methodology, `text`, `parsed/paper.md`):**
    > to ensure that the review process is transparent, easily reproducible, and critically analyses and
    > systematises research themes (stemming from the review).
  - **Anchor (Appendix 2 / Table 7, topic T6, `table`, `parsed/paper.md`):**
    > | T6 | Drivers and barriers to AI adoption | Tariq et al. (2021), Alsheibani et
  - **Anchor (Appendix 2 / Table 7, topic T1, `table`, `parsed/paper.md`):**
    > | T1 | AI and workforce analytics | Margherita, 2021 |
  - **Anchor (Appendix 2 / Table 7, topic T5, `table`, `parsed/paper.md`):**
    > | T5 | AI and organizational resilience | Arslan et al. (2021) |

### [HIGH] Appendix 1 applications are not traceable to the 18 topics or the 84-article corpus (`tkt_402ad2854771`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.1 presents Appendix 1 as the list of HR practices where AI has been used, derived from an Excel list of applications reported in the literature. Appendix 1 (Tables 5 and 6) lists 11 contexts but only 17 reference slots and 16 unique author-year references. Five contexts - Onboarding, Employee engagement, Career Development, Compensation packages, and Workforce management Analytics - have only one reference each. Only four of the 16 Appendix 1 references (Bughin 2018; Krekel 2019; Margherita 2021; Wang 2021) also appear among the citations printed for topics T1-T18 in Appendix 2; the other 12 do not. No per-context article counts from the 84-article set are given, so a context supported by a single example cannot be distinguished from a corpus-wide pattern, and the applications cannot be traced back through the topics and themes to the reviewed corpus.

**Evidence Anchors:**
- **Location:** Section 3.1 AI Applications (`text`, file `parsed/paper.md`)
> A list of HRM practices where AI has been
> used is presented in Appendix 1.
- **Location:** Section 2. Review Methodology (`text`, file `parsed/paper.md`)
> (1) list of applications of AI in HRM reported in the literature; (2) list of drivers (for AI
> adoption in HRM) outlined in the existing research; (3) list of AI adoption barriers discussed in these
- **Location:** Appendix 1 (`appendix`, file `parsed/paper.md`)
> ## Appendix 1: AI Applications in HRM
- **Location:** Appendix 1 / Table 5, context 3-Onboarding (single listed reference) (`table`, file `parsed/paper.md`)
> roles. | Babic et al.
> (2021) |
- **Location:** Appendix 1 / Table 6, context 7-Compensation packages (single listed reference) (`table`, file `parsed/paper.md`)
> smart pay compensation. | Zehir et al.
> (2020) |
- **Location:** Appendix 1 / Table 6, context 11-HR Budget and resource allocation (`table`, file `parsed/paper.md`)
> services, in an efficient manner, and identify new priorities. | Ahmed
> (2018),
> Altmeyer,
> 2019. |
- **Location:** Appendix 2 / Table 7, topic T1 (`table`, file `parsed/paper.md`)
> | T1 | AI and workforce analytics | Margherita, 2021 |

**Math / Logic Trace:**

Hardcoded counts from Appendix 1 and Appendix 2 in the verification script: Appendix 1 has 11 contexts, 17 reference slots and 16 unique author-year references (Upadhyay and Khandelwal 2018 is the only exact author-year repeat; van Esch 2021 and Van Esch 2019 are printed as different years). Contexts 3, 4, 5, 7 and 10 have one reference each (5/11=45.5%). 16 unique references are 19.0% of the stated 84-article corpus, and no context-level counts from that corpus are provided. Intersecting the 16 Appendix 1 references with the unique works printed for topics T1-T18 gives only Bughin 2018, Krekel 2019, Margherita 2021 and Wang 2021 (4); the other 12 Appendix 1 references are not listed for any T1-T18 topic. Conclusion: as published, the eleven applications are neither counted against the 84-article corpus nor linked to the 18 topics, so Theme 1's evidence base cannot be verified.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.1 presents Appendix 1 as the list of HR practices where AI has been used, derived from an Excel list of applications reported in the literature. Appendix 1 (Tables 5 and 6) lists 11 contexts but only 17 reference slots and 16 unique author-year references. Five contexts - Onboarding, Employee engagement, Career Development, Compensation packages, and Workforce management Analytics - have only one reference each. Only four of the 16 Appendix 1 references (Bughin 2018; Krekel 2019; Margherita 2021; Wang 2021) also appear among the citations printed for topics T1-T18 in Appendix 2; the other 12 do not. No per-context article counts from the 84-article set are given, so a context supported by a single example cannot be distinguished from a corpus-wide pattern, and the applications cannot be traced back through the topics and themes to the reviewed corpus.
  - **Anchor (Section 3.1 AI Applications, `text`, `parsed/paper.md`):**
    > A list of HRM practices where AI has been
    > used is presented in Appendix 1.
  - **Anchor (Section 2. Review Methodology, `text`, `parsed/paper.md`):**
    > (1) list of applications of AI in HRM reported in the literature; (2) list of drivers (for AI
    > adoption in HRM) outlined in the existing research; (3) list of AI adoption barriers discussed in these
  - **Anchor (Appendix 1, `appendix`, `parsed/paper.md`):**
    > ## Appendix 1: AI Applications in HRM
  - **Anchor (Appendix 1 / Table 5, context 3-Onboarding (single listed reference), `table`, `parsed/paper.md`):**
    > roles. | Babic et al.
    > (2021) |
  - **Anchor (Appendix 1 / Table 6, context 7-Compensation packages (single listed reference), `table`, `parsed/paper.md`):**
    > smart pay compensation. | Zehir et al.
    > (2020) |
  - **Anchor (Appendix 1 / Table 6, context 11-HR Budget and resource allocation, `table`, `parsed/paper.md`):**
    > services, in an efficient manner, and identify new priorities. | Ahmed
    > (2018),
    > Altmeyer,
    > 2019. |
  - **Anchor (Appendix 2 / Table 7, topic T1, `table`, `parsed/paper.md`):**
    > | T1 | AI and workforce analytics | Margherita, 2021 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed independently from Appendix 1 (Tables 5-6) and Appendix 2 (Table 7). Appendix 1 lists 11 contexts with 17 reference slots and 16 unique author-year references; contexts 3,4,5,7 and 10 have one reference each (5/11=45.5%); 16 is 19.0% of the stated 84-article corpus and no per-context counts from that corpus are given anywhere in Section 3.1 or the appendices. Intersecting the 16 Appendix 1 references with the works printed for T1-T18 yields only Bughin 2018, Krekel 2019, Margherita 2021 and Wang 2021 (4 of 16); the other 12 are not listed for any topic. Even treating the Appendix 1 column as selected examples does not cure the defect: there is still no link from any context to a topic, theme count or corpus article, so Theme 1's evidence base cannot be traced back through the published synthesis to the 84-article corpus.
  - **Anchor (Section 3.1 AI Applications, `text`, `parsed/paper.md`):**
    > A list of HRM practices where AI has been
    > used is presented in Appendix 1.
  - **Anchor (Section 2. Review Methodology, `text`, `parsed/paper.md`):**
    > (1) list of applications of AI in HRM reported in the literature; (2) list of drivers (for AI
    > adoption in HRM) outlined in the existing research; (3) list of AI adoption barriers discussed in these
  - **Anchor (Appendix 1, `appendix`, `parsed/paper.md`):**
    > ## Appendix 1: AI Applications in HRM
  - **Anchor (Appendix 1 / Table 5, context 3-Onboarding (single listed reference), `table`, `parsed/paper.md`):**
    > roles. | Babic et al.
    > (2021) |
  - **Anchor (Appendix 1 / Table 6, context 7-Compensation packages (single listed reference), `table`, `parsed/paper.md`):**
    > smart pay compensation. | Zehir et al.
    > (2020) |
  - **Anchor (Appendix 1 / Table 6, context 11-HR Budget and resource allocation, `table`, `parsed/paper.md`):**
    > services, in an efficient manner, and identify new priorities. | Ahmed
    > (2018),
    > Altmeyer,
    > 2019. |
  - **Anchor (Appendix 2 / Table 7, topic T1, `table`, `parsed/paper.md`):**
    > | T1 | AI and workforce analytics | Margherita, 2021 |

### [HIGH] Framework presented as a ready readiness self-assessment while its key links remain untested (`tkt_f83df60656f4`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Abstract and Section 5.3 present the framework as a way for managers to assess readiness and objectively identify the resources needed for AI in HRM. Table 2, however, is only a list of 14 resources with descriptions and references, with no scoring items, weights or thresholds for turning the list into a readiness judgement. Section 5.1 itself says the impact of the proposed capabilities on creativity, innovation, dynamic capability and productivity still warrants empirical investigation, and its first two questions ask what the relationship with valued outcomes is (A1) and how resources should be prioritised objectively (A2). A manager therefore cannot yet use the list as an objective readiness test; at most it is a prompt for discussion pending validation.

**Evidence Anchors:**
- **Location:** Abstract (`text`)
> way for the managers to self-assess organisational readiness to adopt and implement AI-enabled
- **Location:** Section 5.3 Practical Implications (`text`)
> Firstly, the AI capability framework proposed in this article can be used by HRM practitioners to assess
- **Location:** Section 5.3 Practical Implications (`text`)
> help to objectively identify both technical and non-technical resources required to operationalise AI
- **Location:** Section 4. Framework Development, Table 2 (`table`)
> Table 2: Resources to develop AI Capability
- **Location:** Section 5.1 Research Propositions (`text`)
> warrants empirical investigation. Such studies will help to objectively understand the relationship
- **Location:** Section 5.1 Research Propositions (`text`)
> A2: How can we prioritize organisational resources required to adopt AI objectively

**Math / Logic Trace:**

Logic trace: (1) A usable objective readiness assessment needs, at minimum, scored items and a rule for combining or prioritising resources. (2) Table 2 supplies 14 named resources under four columns (Resource Type, Resources, Description, Reference) and 0 scoring, weighting or threshold columns (see verification script). (3) Section 5.1 concedes that the resource-to-outcome relationship (A1) and objective prioritisation (A2) are still open questions and that the impact 'warrants empirical investigation'. Therefore the Abstract and Section 5.3 readiness claim presupposes exactly the validated relationship and prioritisation that Section 5.1 says do not yet exist. This weakens claim C4 (a ready systematic self-assessment) but does not by itself refute the literature-synthesis claim C2 that non-technical resources are discussed as important, so the tier is major rather than critical.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Abstract and Section 5.3 present the framework as a way for managers to assess readiness and objectively identify the resources needed for AI in HRM. Table 2, however, is only a list of 14 resources with descriptions and references, with no scoring items, weights or thresholds for turning the list into a readiness judgement. Section 5.1 itself says the impact of the proposed capabilities on creativity, innovation, dynamic capability and productivity still warrants empirical investigation, and its first two questions ask what the relationship with valued outcomes is (A1) and how resources should be prioritised objectively (A2). A manager therefore cannot yet use the list as an objective readiness test; at most it is a prompt for discussion pending validation.
  - **Anchor (Abstract, `text`):**
    > way for the managers to self-assess organisational readiness to adopt and implement AI-enabled
  - **Anchor (Section 5.3 Practical Implications, `text`):**
    > Firstly, the AI capability framework proposed in this article can be used by HRM practitioners to assess
  - **Anchor (Section 5.3 Practical Implications, `text`):**
    > help to objectively identify both technical and non-technical resources required to operationalise AI
  - **Anchor (Section 4. Framework Development, Table 2, `table`):**
    > Table 2: Resources to develop AI Capability
  - **Anchor (Section 5.1 Research Propositions, `text`):**
    > warrants empirical investigation. Such studies will help to objectively understand the relationship
  - **Anchor (Section 5.1 Research Propositions, `text`):**
    > A2: How can we prioritize organisational resources required to adopt AI objectively
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed after checking Sections 4, 5.1-5.3, the Conclusion/limitations and all tables. The Abstract and Section 5.3 present the framework as a systematic self-assessment that can objectively identify technical and non-technical resources, but Table 2 provides only 14 named resources under Resource Type / Resources / Description / Reference columns, with no scoring items, weights or thresholds anywhere in the paper. Section 5.1 itself leaves the resource-outcome relationship (A1) and objective prioritisation (A2) as open questions and says the impact warrants empirical investigation; the Conclusion likewise lists validation of the framework and future empirical evidence as still needed. The only questionnaire mentioned (Section 5.3) gathers employees' existing AI skills and knowledge; it is not a Table 2 readiness instrument. No footnote, appendix or table supplies the missing scoring or prioritisation rule, so the major flaw stands as stated.
  - **Anchor (Abstract, `text`):**
    > way for the managers to self-assess organisational readiness to adopt and implement AI-enabled
  - **Anchor (Section 5.3 Practical Implications, `text`):**
    > Firstly, the AI capability framework proposed in this article can be used by HRM practitioners to assess
  - **Anchor (Section 5.3 Practical Implications, `text`):**
    > help to objectively identify both technical and non-technical resources required to operationalise AI
  - **Anchor (Section 4. Framework Development, Table 2, `table`):**
    > Table 2: Resources to develop AI Capability
  - **Anchor (Section 5.1 Research Propositions, `text`):**
    > warrants empirical investigation. Such studies will help to objectively understand the relationship
  - **Anchor (Section 5.1 Research Propositions, `text`):**
    > A2: How can we prioritize organisational resources required to adopt AI objectively
  - **Anchor (Section 5.3 Practical Implications, `text`):**
    > disseminate a questionnaire through the existing employee management system that will help to gather
  - **Anchor (Section 6. Conclusion and Future Direction, `text`):**
    > validation of the AI capability framework

### [MEDIUM] Conclusion lists four theme items while calling them five key themes (`tkt_dc3192b2e6dc`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3 lists five separately numbered themes, with Drivers to AI adoption (theme 4) and Barriers to AI adoption (theme 5) as distinct themes and distinct subsections 3.4 and 3.5. The Conclusion instead says the review identified five key themes and then lists only four semicolon-separated items, merging 'AI drivers and barriers to adoption' into a single item and renaming the third theme from 'AI and employment' to 'AI employment and skills'. This is a localized reporting inconsistency - the five Section 3 subsections still exist - but the Conclusion misstates the structure of the five-theme synthesis in claim C3.

**Evidence Anchors:**
- **Location:** Section 3. Findings (`text`, file `parsed/paper.md`)
> The key research themes stemming from our review and analysis are:
> (1) Applications of AI in HRM; (2) Collective Intelligence (i.e., AI-human collaboration); (3) AI and
> employment; (4) Drivers to AI adoption; (5) Barriers to AI adoption.
- **Location:** Section 3.4 (`text`, file `parsed/paper.md`)
> ### 3.4 Drivers to AI adoption
- **Location:** Section 3.5 (`text`, file `parsed/paper.md`)
> 3.5 Barriers to AI adoption.
- **Location:** Section 6. Conclusion and Future Direction (`text`, file `parsed/paper.md`)
> review has identified five key themes in the literature: AI applications in HRM; collective intelligence;
> AI employment and skills; AI drivers and barriers to adoption.

**Math / Logic Trace:**

Count the items exactly as printed, hardcoded in the verification script. Section 3: items (1)-(5) = 5 themes, with Drivers and Barriers separate. Conclusion: after the words 'five key themes', the semicolon-separated list is (1) AI applications in HRM; (2) collective intelligence; (3) AI employment and skills; (4) AI drivers and barriers to adoption = 4 items, and item 4 contains both 'drivers' and 'barriers'. 5 claimed versus 4 listed, a difference of 1, caused by merging themes 4 and 5. Because Section 3 does contain five subsections (3.1-3.5), this misstatement in the Conclusion does not by itself change the findings; hence minor impact.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3 lists five separately numbered themes, with Drivers to AI adoption (theme 4) and Barriers to AI adoption (theme 5) as distinct themes and distinct subsections 3.4 and 3.5. The Conclusion instead says the review identified five key themes and then lists only four semicolon-separated items, merging 'AI drivers and barriers to adoption' into a single item and renaming the third theme from 'AI and employment' to 'AI employment and skills'. This is a localized reporting inconsistency - the five Section 3 subsections still exist - but the Conclusion misstates the structure of the five-theme synthesis in claim C3.
  - **Anchor (Section 3. Findings, `text`, `parsed/paper.md`):**
    > The key research themes stemming from our review and analysis are:
    > (1) Applications of AI in HRM; (2) Collective Intelligence (i.e., AI-human collaboration); (3) AI and
    > employment; (4) Drivers to AI adoption; (5) Barriers to AI adoption.
  - **Anchor (Section 3.4, `text`, `parsed/paper.md`):**
    > ### 3.4 Drivers to AI adoption
  - **Anchor (Section 3.5, `text`, `parsed/paper.md`):**
    > 3.5 Barriers to AI adoption.
  - **Anchor (Section 6. Conclusion and Future Direction, `text`, `parsed/paper.md`):**
    > review has identified five key themes in the literature: AI applications in HRM; collective intelligence;
    > AI employment and skills; AI drivers and barriers to adoption.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed by direct counting. Section 3 lists five numbered themes with Drivers (theme 4) and Barriers (theme 5) separate, and Sections 3.4 and 3.5 are distinct subsections. The Conclusion states 'five key themes' and then lists four semicolon-separated items - AI applications in HRM; collective intelligence; AI employment and skills; AI drivers and barriers to adoption - merging Drivers and Barriers into the fourth item and renaming theme 3. The five Section 3 subsections do exist, so this is correctly a minor, localised reporting inconsistency in C3 rather than a change to the findings themselves.
  - **Anchor (Section 3. Findings, `text`, `parsed/paper.md`):**
    > The key research themes stemming from our review and analysis are:
    > (1) Applications of AI in HRM; (2) Collective Intelligence (i.e., AI-human collaboration); (3) AI and
    > employment; (4) Drivers to AI adoption; (5) Barriers to AI adoption.
  - **Anchor (Section 3.4, `text`, `parsed/paper.md`):**
    > ### 3.4 Drivers to AI adoption
  - **Anchor (Section 3.5, `text`, `parsed/paper.md`):**
    > 3.5 Barriers to AI adoption.
  - **Anchor (Section 6. Conclusion and Future Direction, `text`, `parsed/paper.md`):**
    > review has identified five key themes in the literature: AI applications in HRM; collective intelligence;
    > AI employment and skills; AI drivers and barriers to adoption.

### [LOW] Duplicate A8 label and out-of-order A7/A8 in the Section 5.1 research agenda (`tkt_0d29fa6a29f6`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 5.1 presents its research agenda as questions labelled A1 to A10, but there are 11 questions in total. The skills question is labelled A8 and appears before A7, and a later ethics and governance question is also labelled A8. Anyone citing or testing 'A8' therefore cannot tell which question is meant. The error is confusing for readers following the agenda, but it does not change the review's substantive findings.

**Evidence Anchors:**
- **Location:** Section 5.1 Research Propositions, AI Skills Development (`text`)
> A8: What are the factors that will help to determine skills, competencies and knowledge
- **Location:** Section 5.1 Research Propositions, AI Skills Development (`text`)
> A7: What will be the influence of reskilling and upskilling employees on AI adoption and
- **Location:** Section 5.1 Research Propositions, Extremely less researched themes (`text`)
> A8: How CSR principles and strategies within organisations can help account for AI ethics,

**Math / Logic Trace:**

Count in printed order (Section 5.1): A1, A2, A3, A4, A5, A6, A8, A7, A8, A9, A10 = 11 items but only 10 unique labels. The verification script confirms duplicate labels {'A8': 2}, A8 at 1-based positions 7 and 9, and A8 printed before A7. Hence the A1-A10 labelling scheme is not one-to-one: 'A8' is ambiguous between the skills question and the ethics/governance question, and the sequence is out of order. Because the ambiguity affects only how the future agenda is referenced, not any reported result, the tier is minor.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 5.1 presents its research agenda as questions labelled A1 to A10, but there are 11 questions in total. The skills question is labelled A8 and appears before A7, and a later ethics and governance question is also labelled A8. Anyone citing or testing 'A8' therefore cannot tell which question is meant. The error is confusing for readers following the agenda, but it does not change the review's substantive findings.
  - **Anchor (Section 5.1 Research Propositions, AI Skills Development, `text`):**
    > A8: What are the factors that will help to determine skills, competencies and knowledge
  - **Anchor (Section 5.1 Research Propositions, AI Skills Development, `text`):**
    > A7: What will be the influence of reskilling and upskilling employees on AI adoption and
  - **Anchor (Section 5.1 Research Propositions, Extremely less researched themes, `text`):**
    > A8: How CSR principles and strategies within organisations can help account for AI ethics,
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed in Section 5.1. In printed order the agenda runs A1, A2, A3, A4, A5, A6, A8 (skills), A7 (reskilling), a second A8 (CSR/ethics), A9, A10: 11 items with only 10 unique labels, and A8 before A7. A full-text search finds exactly these three A7/A8 mentions and no footnote, erratum, appendix or later passage correcting or disambiguating the duplicate label. Anyone citing A8 therefore cannot tell whether the skills question or the ethics/governance question is meant. The flaw is correctly rated minor because it affects only referencing of the future agenda, not the review's substantive findings.
  - **Anchor (Section 5.1 Research Propositions, AI Skills Development, `text`):**
    > A8: What are the factors that will help to determine skills, competencies and knowledge
  - **Anchor (Section 5.1 Research Propositions, AI Skills Development, `text`):**
    > A7: What will be the influence of reskilling and upskilling employees on AI adoption and
  - **Anchor (Section 5.1 Research Propositions, Extremely less researched themes, `text`):**
    > A8: How CSR principles and strategies within organisations can help account for AI ethics,


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (3)

### [CRITICAL] Final article count is 84 in Section 2 but 69 in the Conclusion (`tkt_e0738862674a`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `sample_size_drift`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 2 and Figure 1 build the included set step by step to 72 eligible articles plus 12 found by cross-referencing, for 84 articles in total, and the text states that 84 articles matched the 18 topics. Section 6 instead says that 69 articles were found to be relevant. That is a gap of 15 articles, about 18% of the Section 2 total, with no explanation of which articles were removed, added, or counted differently. A reader therefore cannot tell whether the themes and framework rest on 69 or 84 articles.

**Evidence Anchors:**
- **Location:** Section 2. Review Methodology, Article Screening (`text`, file `parsed/paper.md`)
> (72 articles + 12 from cross-referencing)
- **Location:** Section 2. Review Methodology, Article Screening (`text`, file `parsed/paper.md`)
> We found 84 articles relevant to the study matching these 18
- **Location:** Section 6. Conclusion and Future Direction (`text`, file `parsed/paper.md`)
> 69 articles were found to be relevant

**Math / Logic Trace:**

Section 2 / Figure 1: 72 eligible + 12 cross-referenced = 84 articles. Section 6: 69 relevant articles. Difference: 84 - 69 = 15 articles (17.9% of 84). No exclusion, recount, or changed definition is stated between the two passages, so both numbers cannot describe the same final included set.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 2 and Figure 1 build the included set step by step to 72 eligible articles plus 12 found by cross-referencing, for 84 articles in total, and the text states that 84 articles matched the 18 topics. Section 6 instead says that 69 articles were found to be relevant. That is a gap of 15 articles, about 18% of the Section 2 total, with no explanation of which articles were removed, added, or counted differently. A reader therefore cannot tell whether the themes and framework rest on 69 or 84 articles.
  - **Anchor (Section 2. Review Methodology, Article Screening, `text`, `parsed/paper.md`):**
    > (72 articles + 12 from cross-referencing)
  - **Anchor (Section 2. Review Methodology, Article Screening, `text`, `parsed/paper.md`):**
    > We found 84 articles relevant to the study matching these 18
  - **Anchor (Section 6. Conclusion and Future Direction, `text`, `parsed/paper.md`):**
    > 69 articles were found to be relevant

### [HIGH] Journal list is 98 journals in Section 2 but 62 in the Conclusion (`tkt_42f2f88c98ea`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `undisclosed_exclusion`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 2 starts from 59 journals in HRM, general management, international business and information management, adds Operations Management journals and other named venues, and ends with a final list of 98 journals ranked 3, 4 and 4*. Section 6 says the review covered 62 top-tier journals in HRM, general management, international business and information management, with no Operations Management journals mentioned, and the limitations paragraph gives a different ranking set that also includes 3*. The 36-journal gap is never reconciled, so the searched journal set, which is the sampling frame for the whole review, is undefined.

**Evidence Anchors:**
- **Location:** Section 2. Review Methodology, Selection of Articles (`text`, file `parsed/paper.md`)
> We also included Operations Management (OM) journals in our review.
- **Location:** Section 2. Review Methodology, Selection of Articles (`text`, file `parsed/paper.md`)
> Therefore, the final list comprised of 98 journals.
- **Location:** Section 2. Review Methodology, Selection of Articles (`text`, file `parsed/paper.md`)
> The final list focused on journals ranked 3,
- **Location:** Section 6. Conclusion and Future Direction (`text`, file `parsed/paper.md`)
> We reviewed potentially relevant studies in 62 top-tier HRM, GM, IB and IM journals
- **Location:** Section 6. Conclusion and Future Direction, limitations paragraph (`text`, file `parsed/paper.md`)
> (ABS ranking – 3, 3*, 4 and

**Math / Logic Trace:**

Section 2 final journal count = 98. Section 6 journal count = 62. Difference: 98 - 62 = 36 journals (36.7% of 98). Section 2 also includes Operations Management journals and ranks 3, 4 and 4*, while Section 6 lists only HRM, GM, IB and IM journals and ranks 3, 3*, 4 and 4*. No journal list or bridge from 59 initial journals to 98 and then to 62 is given, so the two passages cannot describe the same searched set.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 2 starts from 59 journals in HRM, general management, international business and information management, adds Operations Management journals and other named venues, and ends with a final list of 98 journals ranked 3, 4 and 4*. Section 6 says the review covered 62 top-tier journals in HRM, general management, international business and information management, with no Operations Management journals mentioned, and the limitations paragraph gives a different ranking set that also includes 3*. The 36-journal gap is never reconciled, so the searched journal set, which is the sampling frame for the whole review, is undefined.
  - **Anchor (Section 2. Review Methodology, Selection of Articles, `text`, `parsed/paper.md`):**
    > We also included Operations Management (OM) journals in our review.
  - **Anchor (Section 2. Review Methodology, Selection of Articles, `text`, `parsed/paper.md`):**
    > Therefore, the final list comprised of 98 journals.
  - **Anchor (Section 2. Review Methodology, Selection of Articles, `text`, `parsed/paper.md`):**
    > The final list focused on journals ranked 3,
  - **Anchor (Section 6. Conclusion and Future Direction, `text`, `parsed/paper.md`):**
    > We reviewed potentially relevant studies in 62 top-tier HRM, GM, IB and IM journals
  - **Anchor (Section 6. Conclusion and Future Direction, limitations paragraph, `text`, `parsed/paper.md`):**
    > (ABS ranking – 3, 3*, 4 and

### [HIGH] Topic-modelling and screening steps cannot be repeated from the details reported (`tkt_befc5a419080`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper says its process is transparent and easily reproducible, and it describes an R deduplication script, a computer topic model of titles and abstracts, a second unnamed computer method, and manual coding by the team. It does not report the text-cleaning steps, software package, random seed or settings, the rules for choosing topics, the cut-off for assigning an article to a topic, the keywords behind each topic, or a complete list of the included articles. Table 7 (Appendix 2) lists only 31 citation mentions (29 unique) across 18 topics, far short of the claimed 84 articles, so the final set cannot be reconstructed or checked.

**Evidence Anchors:**
- **Location:** Section 2. Review Methodology, opening paragraph (`text`, file `parsed/paper.md`)
> to ensure that the review process is transparent, easily reproducible, and critically analyses and
- **Location:** Section 2. Review Methodology, Article Screening (`text`, file `parsed/paper.md`)
> we used a script written in R open-source programming
- **Location:** Section 2. Review Methodology, Article Screening (`text`, file `parsed/paper.md`)
> First execution of topic modelling on 12,812 articles (after removing duplicates) resulted in 69 topics,
- **Location:** Section 2. Review Methodology, Article Screening (`text`, file `parsed/paper.md`)
> another algorithm (integrating variant of topic modelling and text mining) to identify manuscripts that
- **Location:** Section 2. Review Methodology, Article Screening (`text`, file `parsed/paper.md`)
> is transparent, reproducible, and devoid of human errors.
- **Location:** Appendix 2 (Table 7), topic T1 row (`table`, file `parsed/paper.md`)
> | T1 | AI and workforce analytics | Margherita, 2021 |

**Math / Logic Trace:**

Table 7 check: 18 topics, 31 citation mentions, 29 unique citations (Krekel et al. 2019 appears in T8 and T17, and Saha et al. 2017 appears in T12 and T18). Claimed final set = 84 articles, so at least 84 - 29 = 55 included articles are not identifiable from Table 7. Separately, the topic-model step (12,812 articles -> 69 topics -> 35 relevant topics -> 18 topics) depends on text preparation, software, random seed and settings, topic-choice rules and assignment cut-offs, none of which are reported, and the second computer method is not even named. The same inputs therefore cannot be expected to reproduce the same topics or article assignments, contrary to the transparency and reproducibility claim.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper says its process is transparent and easily reproducible, and it describes an R deduplication script, a computer topic model of titles and abstracts, a second unnamed computer method, and manual coding by the team. It does not report the text-cleaning steps, software package, random seed or settings, the rules for choosing topics, the cut-off for assigning an article to a topic, the keywords behind each topic, or a complete list of the included articles. Table 7 (Appendix 2) lists only 31 citation mentions (29 unique) across 18 topics, far short of the claimed 84 articles, so the final set cannot be reconstructed or checked.
  - **Anchor (Section 2. Review Methodology, opening paragraph, `text`, `parsed/paper.md`):**
    > to ensure that the review process is transparent, easily reproducible, and critically analyses and
  - **Anchor (Section 2. Review Methodology, Article Screening, `text`, `parsed/paper.md`):**
    > we used a script written in R open-source programming
  - **Anchor (Section 2. Review Methodology, Article Screening, `text`, `parsed/paper.md`):**
    > First execution of topic modelling on 12,812 articles (after removing duplicates) resulted in 69 topics,
  - **Anchor (Section 2. Review Methodology, Article Screening, `text`, `parsed/paper.md`):**
    > another algorithm (integrating variant of topic modelling and text mining) to identify manuscripts that
  - **Anchor (Section 2. Review Methodology, Article Screening, `text`, `parsed/paper.md`):**
    > is transparent, reproducible, and devoid of human errors.
  - **Anchor (Appendix 2 (Table 7), topic T1 row, `table`, `parsed/paper.md`):**
    > | T1 | AI and workforce analytics | Margherita, 2021 |


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
