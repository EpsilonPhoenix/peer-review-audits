# Audit Report: A scoping review on generative AI and large language models in mitigating medication related harm

## Executive Summary

- **Paper ID:** `10_1038_s41746_025_01565_7_6cf3df7444`
- **Status:** `completed`
- **Authors:** Jasmine Chiat Ling Ong, Michael Hao Chen, Ning Ng, Kabilan Elangovan, Nichole Yue Ting Tan, Liyuan Jin, Qihuang Xie, Daniel Shu Wei Ting, Rosa Rodríguez-Monguió, David Westfall Bates, Nan Liu
- **Year:** 2025
- **Venue:** npj Digital Medicine
- **Discipline:** Health Sciences
- **DOI:** `10.1038/s41746-025-01565-7`
- **PMCID:** `PMC11953325`
- **Paper Type:** `review_survey`
- **Identification Strategy:** PRISMA-ScR scoping review of 4 databases (PubMed, Web of Science, Embase, Scopus) from Jan 1, 2012 to Oct 15, 2024; 3988 records identified, 2601 after deduplication, 30 studies included; no quality appraisal or meta-analysis performed
- **Generated At:** 2026-12-28 22:12:36 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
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

- **`C1`** [Abstract & Section 'Results']: The scoping review screened 3988 articles across 4 databases (2601 after deduplication) and included 30 studies, none of which tested GenAI/LLM models prospectively in clinical settings.
  > The search yielded 3988 articles from all databases, with 2601 remaining after removing duplicates. After applying inclusion and exclusion criteria, 30 articles were included for this review.
- **`C2`** [Section 'Study characteristics']: The 30 included studies cover three application areas: 7 on drug-drug interactions (refs 13-19), 12 on clinical decision support (refs 9, 20-30), and the remaining 11 on adverse event monitoring and pharmacovigilance.
  > Seven studies focused on the identification, classification, or prediction of drug-drug interactions (DDI)13–19. Twelve studies assessed the performance and utility of GenAI as decision support tools in medication reconciliation and deprescribing20,21, aid dosing calculation of crushed tablets22, assist medication chart review9,23–25, and provision of drug information26–30. The rest of the studies focused on the application of GenAI in adverse event monitoring from specific drug classes and enhancing pharmacovigilance processes.
- **`C3`** [Section 'Model types']: None of the reviewed studies reported using RAG or fine-tuning to enhance model performance, although later sentences describe fine-tuned BERT and BART models.
  > None of the studies reported the use of additional techniques to enhance model performance, such as retrieval-augmented generation or fine-tuning.
- **`C4`** [Table 1] (Tables: Table 1): Table 1 defines medication-related harm with reference 76 (which in the reference list is the Rayyan systematic review screening tool paper).
  > The harm caused by medication if taken incorrectly, monitored insufficiently or as the result of an error, accident or communication problem76.
- **`C5`** [Section 'Discussion']: The authors conclude they cannot provide conclusive evidence that GenAI reduces medication-related harms in clinical settings.
  > In our review, we are unable to provide conclusive evidence that GenAI will reduce medication-related harms when applied in clinical settings.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Table 1 cites Rayyan systematic-review software paper [76] for the definition of medication-related harm (`tkt_89881f9ae308`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Table 1 ('Key concepts and definitions used in this scoping review'), the row for 'Medication related harm' ends with superscript citation 76. In the reference list, reference 76 is Ouzzani et al. (2016), 'Rayyan—a web and mobile app for systematic reviews' (Syst. Rev.), which is correctly cited in Methods for abstract screening but does not define medication-related harm. This is a localized, minor citation error that does not affect the scoping review's findings.

**Evidence Anchors:**
- **Location:** Table 1, row 'Medication related harm' (`table`, file `parsed/tables/tab1.json`)
> The harm caused by medication if taken incorrectly, monitored insufficiently or as the result of an error, accident or communication problem76.
- **Location:** Section 'Methods — Search strategy and selection criteria' (`text`, file `parsed/paper.md`)
> Based on these criteria, abstracts were screened for eligibility by two independent reviewers using the Rayyan online tool76.

**Math / Logic Trace:**

Cross-checking reference 76 in parsed/references.json shows title='Rayyan—a web and mobile app for systematic reviews', year=2016, venue='Syst. Rev.'. It matches the Methods citation ('Rayyan online tool76') but is unrelated to defining 'medication related harm' in Table 1.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 1 ('Key concepts and definitions used in this scoping review'), the row for 'Medication related harm' ends with superscript citation 76. In the reference list, reference 76 is Ouzzani et al. (2016), 'Rayyan—a web and mobile app for systematic reviews' (Syst. Rev.), which is correctly cited in Methods for abstract screening but does not define medication-related harm. This is a localized, minor citation error that does not affect the scoping review's findings.
  - **Anchor (Table 1, row 'Medication related harm', `table`, `parsed/tables/tab1.json`):**
    > The harm caused by medication if taken incorrectly, monitored insufficiently or as the result of an error, accident or communication problem76.
  - **Anchor (Section 'Methods — Search strategy and selection criteria', `text`, `parsed/paper.md`):**
    > Based on these criteria, abstracts were screened for eligibility by two independent reviewers using the Rayyan online tool76.
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 1 and parsed/references.json: reference 76 is indeed Ouzzani et al. (2016), 'Rayyan—a web and mobile app for systematic reviews' (Syst. Rev.), which is correctly cited in Methods for abstract screening but misattributed in Table 1 as the source defining medication-related harm. Minor localized citation error with no impact on the review's main conclusions.
  - **Anchor (Table 1, row 'Medication related harm', `table`, `parsed/tables/tab1.json`):**
    > The harm caused by medication if taken incorrectly, monitored insufficiently or as the result of an error, accident or communication problem76.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
