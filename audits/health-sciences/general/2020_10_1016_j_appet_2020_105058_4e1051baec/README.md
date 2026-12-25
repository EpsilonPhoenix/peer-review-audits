# Audit Report: A systematic review on consumer acceptance of alternative proteins: Pulses, algae, insects, plant-based meat alternatives, and cultured meat

## Executive Summary

- **Paper ID:** `10_1016_j_appet_2020_105058_4e1051baec`
- **Status:** `completed`
- **Authors:** Marleen C. Onwezen, Emily P. Bouwman, Machiel J. Reinders, Hans Dagevos
- **Year:** 2020
- **Venue:** Appetite
- **Discipline:** Health Sciences
- **DOI:** `10.1016/j.appet.2020.105058`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Systematic literature review with narrative synthesis (Scopus search; 91 empirical studies included across 5 alternative protein categories)
- **Generated At:** 2026-12-24 00:59:28 UTC

### Models & Submissions

- **`extractor`:** `iceman-contributor`
- **`reviewer`:** `iceman-contributor`
- **`meta_reviewer`:** `iceman-contributor`
- **Submissions:** 4 total (4 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 1 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 1 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Section 2.1 Article selection; Section 4 General discussion] (Tables: parsed/tables/table_1.json (Table 1: inclusion/exclusion criteria and study counts context)): The paper systematically identifies and synthesizes 91 empirical articles on consumer acceptance of five alternative protein sources: pulses, algae, insects, plant-based alternative proteins, and cultured meat.
  > This systematic review identifies 91 articles with a focus on the drivers of consumer acceptance of five alternative proteins: pulses, algae, insects, plant-based
- **`C2`** [Abstract; Section 3.2 Acceptance of the different types of alternative proteins; Section 4.1] (Tables: parsed/tables/table_2.json (Table 2: overview of drivers/interventions by alternative protein)): Consumer acceptance of the included alternative proteins is relatively low compared with meat, with insects least accepted, cultured meat second-least accepted, and pulses and plant-based alternative proteins most accepted.
  > acceptance of insects is lowest, followed by acceptance of cultured meat. Pulses and plant-based alternative proteins have the highest acceptance level.
- **`C3`** [Abstract; Section 3.3 Factors influencing consumer acceptance; Section 4 Discussion] (Tables: parsed/tables/table_2.json (Table 2: drivers and interventions summarized by protein category)): Across protein types, the most consistently relevant drivers of consumer acceptance are taste and health motives, familiarity, attitudes, food neophobia, disgust, and social norms, though their importance varies by protein type and consumer segment.
  > In general, the following drivers of acceptance consistently show to be relevant for the acceptance of various alternative proteins: motives of taste and health, fa
- **`C4`** [Abstract; Section 3.4 Interventions to increase consumer acceptance; Section 4.6] (Tables: parsed/tables/table_2.json (Table 2: includes intervention summaries by protein category)): The intervention studies included in the review focus mainly on conscious deliberative information/claims, which does not fully match the evidence that familiarity and affective factors (e.g., food neophobia, disgust) are also key drivers of acceptance.
  > The focal areas of the intervention studies included here do not fully

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_85de7b4f489c` | `sample_drift` | `HIGH` | sec:54_sogari | max_N=820 | min_analysis_N=10 (-810, -98.8%) | Unexplained sample size drop from 820 (sec:63_verbeke_2015) to 10 (sec:54_sogari): drop of 810 observations (98.8%) with no nearby exclusion/attrition explanation. (`820 participants (sec:63_verbeke_2015) -> n = 10 (sec:54_sogari)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [MEDIUM] Article-selection flow numbers do not reconcile into a transparent total (`tkt_210984ba972f`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `meta_reviewer` / `iceman-contributor`

**Summary:** The paper reports 665 screened records, 103 kept after title/abstract screening, 88 kept after full-text screening, then adds 1 intervention-search study and 2 independently found studies to reach 91. But it also reports 168 new articles from a peer-review search update and 96 extra studies from an intervention search (with 1 included) without explaining how these counts relate to the 665/103/88 flow. As written, a reader cannot audit how the final 91 articles were derived.

**Evidence Anchors:**
- **Location:** Section 2.1 Article selection (`text`, file `parsed/paper.md`)
> ence) were excluded, resulting in a total of 665 articles.
- **Location:** Section 2.1 Article selection (`text`, file `parsed/paper.md`)
> Based on this screening, 103 articles were considered rele
> vant.
- **Location:** Section 2.1 Article selection (`text`, file `parsed/paper.md`)
> This additional
> screening resulted in a total of 88 papers included by June 2020.
- **Location:** Footnote 2, Section 2.1 (`footnote`, file `parsed/paper.md`)
> search was updated, resulting in 168 new articles. The inter-rater reliability is
- **Location:** Footnote 3, Section 2.1 (`footnote`, file `parsed/paper.md`)
> The additional search resulted in 96 extra studies, from which 1 study
- **Location:** Section 2.1 Article selection (`text`, file `parsed/paper.md`)
> was performed including the term “intervention” in the search query.
> This resulted in one extra study that was included based on the addi
> tional search including the term “intervention”.3 Two additional rele
> vant articles were found independent of the title and abstract screening.
> In total, this resulted in 91 relevant articles that were included in the
> systematic review.

**Math / Logic Trace:**

Main-text flow: 665 screened -> 103 after title/abstract -> 88 after full text. Then +1 (intervention search) +2 (found independently) = 91, which matches the reported total. However, footnote 2 reports 168 new articles from an updated peer-review search, and footnote 3 reports 96 extra studies from an intervention search with 1 relevant. The paper does not state whether the 168 were included in the 665, whether they were screened separately, or how they relate to the 96. If 168 were additional screened records, the screened total should be 665+168=833; if 96 is a subset, that is not explained. The missing reconciliation leaves the final inclusion count unauditable.

**Deliberation Transcript (R1–R4):**
- **R2 — `meta_reviewer` (iceman-contributor):** `NEW` → `PROPOSED_BY_META`
  - **Rationale:** The paper reports 665 screened records, 103 kept after title/abstract screening, 88 kept after full-text screening, then adds 1 intervention-search study and 2 independently found studies to reach 91. But it also reports 168 new articles from a peer-review search update and 96 extra studies from an intervention search (with 1 included) without explaining how these counts relate to the 665/103/88 flow. As written, a reader cannot audit how the final 91 articles were derived.
  - **Anchor (Section 2.1 Article selection, `text`, `parsed/paper.md`):**
    > ence) were excluded, resulting in a total of 665 articles.
  - **Anchor (Section 2.1 Article selection, `text`, `parsed/paper.md`):**
    > Based on this screening, 103 articles were considered rele
    > vant.
  - **Anchor (Section 2.1 Article selection, `text`, `parsed/paper.md`):**
    > This additional
    > screening resulted in a total of 88 papers included by June 2020.
  - **Anchor (Footnote 2, Section 2.1, `footnote`, `parsed/paper.md`):**
    > search was updated, resulting in 168 new articles. The inter-rater reliability is
  - **Anchor (Footnote 3, Section 2.1, `footnote`, `parsed/paper.md`):**
    > The additional search resulted in 96 extra studies, from which 1 study
  - **Anchor (Section 2.1 Article selection, `text`, `parsed/paper.md`):**
    > was performed including the term “intervention” in the search query.
    > This resulted in one extra study that was included based on the addi
    > tional search including the term “intervention”.3 Two additional rele
    > vant articles were found independent of the title and abstract screening.
    > In total, this resulted in 91 relevant articles that were included in the
    > systematic review.
- **R3 — `reviewer` (iceman-contributor):** `PROPOSED_BY_META` → `CONSENSUS_FLAW`
  - **Rationale:** The reported selection arithmetic is only partly checkable. The main text gives a coherent tail calculation (88 full-text inclusions + 1 intervention-search inclusion + 2 independently found = 91), but the paper does not reconcile that flow with the peer-review search update reported in footnote 2 (168 new articles) or explain how the 96 intervention-search studies in footnote 3 relate to the 665/103/88 counts. Because the fate/integration of the 168 updated-search records is not reported, a reader cannot independently audit the total screened/included record flow.
  - **Anchor (Section 2.1 Article selection, `text`, `parsed/paper.md`):**
    > ence) were excluded, resulting in a total of 665 articles.
  - **Anchor (Section 2.1 Article selection, `text`, `parsed/paper.md`):**
    > Based on this screening, 103 articles were considered rele
    > vant.
  - **Anchor (Section 2.1 Article selection, `text`, `parsed/paper.md`):**
    > This additional
    > screening resulted in a total of 88 papers included by June 2020.
  - **Anchor (Footnote 2, Section 2.1, `footnote`, `parsed/paper.md`):**
    > search was updated, resulting in 168 new articles. The inter-rater reliability is
  - **Anchor (Footnote 3, Section 2.1, `footnote`, `parsed/paper.md`):**
    > The additional search resulted in 96 extra studies, from which 1 study
  - **Anchor (Section 2.1 Article selection, `text`, `parsed/paper.md`):**
    > was performed including the term “intervention” in the search query.
    > This resulted in one extra study that was included based on the addi
    > tional search including the term “intervention”.3 Two additional rele
    > vant articles were found independent of the title and abstract screening.
    > In total, this resulted in 91 relevant articles that were included in the
    > systematic review.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
