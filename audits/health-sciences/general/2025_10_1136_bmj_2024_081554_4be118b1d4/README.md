# Audit Report: FUTURE-AI: international consensus guideline for trustworthy and deployable artificial intelligence in healthcare

## Executive Summary

- **Paper ID:** `10_1136_bmj_2024_081554_4be118b1d4`
- **Status:** `completed`
- **Authors:** Karim Lekadir, Alejandro Federico Frangi, Antonio R. Porras, Ben Glocker, Celia Cintas, Curtis P. Langlotz, Eva Weicken, Folkert Wouter Asselbergs, Fred Prior, Gary S. Collins, Georgios A. Kaissis, Gianna Tsakou, Irène Buvat, Jayashree Kalpathy–Cramer, John Mongan, Julia A. Schnabel, Kaisar Kushibar, Katrine Riklund, Kostas Marias, Lameck Mbangula Amugongo, Lauren A. Fromont, Lena Maier‐Hein, Leonor Cerdá-Alberich, Luis Martí‐Bonmatí, M. Jorge Cardoso, Maciej Bobowicz, Mahsa Shabani, Manolis Tsiknakis, María A. Zuluaga, Marie-Christine Fritzsche, Marina Camacho, Marius George Linguraru, Markus A. Wenzel, Marleen de Bruijne, Martin G. Tolsgaard, Melanie Goisauf, Mónica Cano Abadía, Nikolaos Papanikolaou, Noussair Lazrak, Oriol Pujol, Richard O. Osuala, Sandy A. Napel, Sara Colantonio, Smriti Joshi, Stefan Klein, Susanna Aussó, Wendy Rogers, Zohaib Salahuddin, Martijn P. A. Starmans
- **Year:** 2025
- **Venue:** BMJ
- **Discipline:** Health Sciences
- **DOI:** `10.1136/bmj-2024-081554`
- **PMCID:** `PMC11795397`
- **Paper Type:** `methodological`
- **Identification Strategy:** Modified Delphi consensus: iterative expert survey, qualitative synthesis of feedback, and online consensus meetings over 24 months; no causal identification strategy (no RCT, quasi-experiment, or regression-based identification)
- **Generated At:** 2026-12-16 05:41:40 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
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

- **`C1`** [Abstract (Methods) and Introduction]: The FUTURE-AI consortium comprises 117 interdisciplinary experts from 50 countries representing all continents, including AI scientists, clinical researchers, biomedical ethicists, and social scientists.
  > interdisciplinary experts from 50 countries representing all continents
- **`C2`** [Abstract (Findings); Introduction; Methods (definition of guiding principles)] (Tables: Table 1, Table 2): The FUTURE-AI framework is organised around six guiding principles (Fairness, Universality, Traceability, Usability, Robustness, and Explainability) with a set of 30 best practices covering the entire lifecycle of healthcare AI from design to monitoring.
  > Through consensus, a set of 30 best practices were defined
- **`C3`** [Methods (Rounds 1-7); Abstract (Methods)] (Tables: Table 2): The guideline was established through international consensus over a 24-month period using a modified Delphi approach with seven iterative rounds, reducing 55 preliminary recommendations to a revised list of 22 and then expanding to the final 30 (including 6 new General recommendations).
  > established through international consensus over a 24-month period using a modified Delphi
- **`C4`** [Methods (Final consensus vote); Discussion] (Tables: Table 2): In the final consensus vote, all recommendations were approved with less than 5% disagreement among all FUTURE-AI members.
  > all the recommendations were approved with less than 5% disagreement
- **`C5`** [Discussion; Table 2 (Res. vs Dep. columns: + recommended, ++ highly recommended)] (Tables: Table 2): Compliance ratings differ by tool stage: for deployable AI tools, 26 of 30 recommendations are rated highly recommended, whereas for research/proof-of-concept tools only 12 are rated highly recommended (the rest recommended).
  > For deployable AI tools, 26 recommendations out of 30 are rated as highly recommended

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Research-tool highly-recommended count in Table 2 is 13, not the 12 stated in the Discussion (`tkt_58fb05160511`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Discussion states that for research and proof-of-concept tools only 12 of the 30 recommendations are highly recommended, compared with 26 for deployable tools. Counting the highly-recommended marks in Table 2 gives 26 for deployable tools, as stated, but 13, not 12, for research tools (17 are rated only recommended). The research-tool count in the text is therefore understated by one. This does not change the 30-item list itself, but the quoted comparison should read 13 of 30, not 12 of 30, for research tools.

**Evidence Anchors:**
- **Location:** Discussion (`text`, file `parsed/paper.md`)
> only 12 recommendations are rated as highly
- **Location:** Discussion (`text`, file `parsed/paper.md`)
> For deployable AI tools, 26 recommendations out of 30 are rated as highly recommended (Table
- **Location:** Table 2 caption (`table`, file `parsed/paper.md`)
> research (Res.) and deployable (Dep.) AI tools (+: Recommended, ++: Highly recommended).
- **Location:** Table 2, General recommendation 4 (`table`, file `parsed/paper.md`)
> Define adequate evaluation plan (e.g. datasets, metrics, reference methods)
> ++
> ++

**Math / Logic Trace:**

Table 2 defines ++ as highly recommended and + as recommended in the Res. (research) and Dep. (deployable) columns. Transcribing all 30 rows in order (Fairness 1-3, Universality 1-4, Traceability 1-6, Usability 1-5, Robustness 1-3, Explainability 1-2, General 1-7) and counting ++ gives: research ++ at rows 1, 4, 6, 9, 14, 19, 20, 21, 22, 24, 25, 26 and 27, i.e. 13, with 17 rated + only (13+17=30); deployable ++ at all rows except 2, 5, 23 and 30, i.e. 26, with 4 rated + only (26+4=30). The Discussion claim of 26 for deployable tools matches, but its claim of 12 for research tools contradicts the recount: discrepancy = 13 - 12 = 1 (13/30 = 43.3% versus the claimed 12/30 = 40.0%).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Discussion states that for research and proof-of-concept tools only 12 of the 30 recommendations are highly recommended, compared with 26 for deployable tools. Counting the highly-recommended marks in Table 2 gives 26 for deployable tools, as stated, but 13, not 12, for research tools (17 are rated only recommended). The research-tool count in the text is therefore understated by one. This does not change the 30-item list itself, but the quoted comparison should read 13 of 30, not 12 of 30, for research tools.
  - **Anchor (Discussion, `text`, `parsed/paper.md`):**
    > only 12 recommendations are rated as highly
  - **Anchor (Discussion, `text`, `parsed/paper.md`):**
    > For deployable AI tools, 26 recommendations out of 30 are rated as highly recommended (Table
  - **Anchor (Table 2 caption, `table`, `parsed/paper.md`):**
    > research (Res.) and deployable (Dep.) AI tools (+: Recommended, ++: Highly recommended).
  - **Anchor (Table 2, General recommendation 4, `table`, `parsed/paper.md`):**
    > Define adequate evaluation plan (e.g. datasets, metrics, reference methods)
    > ++
    > ++
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently confirmed. Table 2 defines ++ as highly recommended and + as recommended for research (Res.) and deployable (Dep.) tools. Recounting all 30 rows in parsed/paper.md and in parsed tables table_2/table_3 gives 13 research ++ ratings (17 research + ratings) and 26 deployable ++ ratings (4 deployable + ratings). The Discussion correctly states 26 for deployable tools but states only 12 for research tools, understating the table count by one (13-12=1). I found no footnote, caption note, appendix entry, or other text that excludes one research item or otherwise explains the 12 figure.
  - **Anchor (Discussion, `text`, `parsed/paper.md`):**
    > only 12 recommendations are rated as highly
  - **Anchor (Discussion, `text`, `parsed/paper.md`):**
    > For deployable AI tools, 26 recommendations out of 30 are rated as highly recommended (Table
  - **Anchor (Table 2 caption, `table`, `parsed/paper.md`):**
    > research (Res.) and deployable (Dep.) AI tools (+: Recommended, ++: Highly recommended).
  - **Anchor (Table 2, Traceability recommendation 2, `table`, `parsed/paper.md`):**
    > Provide documentation (e.g. technical, clinical)
    > ++
    > ++
  - **Anchor (Table 2, General recommendation 4, `table`, `parsed/paper.md`):**
    > Define adequate evaluation plan (e.g. datasets, metrics, reference methods)
    > ++
    > ++
  - **Verification Command (`analysis`):** `python3 -c "res=['++','+','+','++','+','++','+','+','++','+','+','+','+','++','+','+','+','+','++','++','++','++','+','++','++','++','++','+','+','+']; dep=['++','+','++','++','+','++','++','++','++','++','++','++','++','++','++','++','++','++','++','++','++','++','+','++','++','++','++','++','++','+']; print('total',len(res)); print('research_highly_recommended',res.count('++')); print('deployable_highly_recommended',dep.count('++')); print('claimed_research',12); print('discrepancy',res.count('++')-12)"` (exit `0` — total 30; research_highly_recommended 13; deployable_highly_recommended 26; claimed_research 12; discrepancy 1)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
