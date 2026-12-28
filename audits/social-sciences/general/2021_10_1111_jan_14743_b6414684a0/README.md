# Audit Report: Undertaking a scoping review: A practical guide for nursing and midwifery students, clinicians, researchers, and academics

## Executive Summary

- **Paper ID:** `10_1111_jan_14743_b6414684a0`
- **Status:** `completed`
- **Authors:** Danielle Pollock, Ellen L. Davies, Micah D.J. Peters, Andrea C. Tricco, Lyndsay A. Alexander, Patricia A. McInerney, Christina M. Godfrey, Hanan Khalil, Zachary Munn
- **Year:** 2021
- **Venue:** Journal of Advanced Nursing
- **Discipline:** Social Sciences
- **DOI:** `10.1111/jan.14743`
- **PMCID:** `PMC8049063`
- **Paper Type:** `methodological`
- **Identification Strategy:** Narrative methodological discussion paper synthesizing the updated JBI 2020 scoping review guidance and PRISMA-ScR reporting guideline with illustrative published scoping review examples; no primary empirical dataset or statistical estimation.
- **Generated At:** 2026-12-28 21:48:59 UTC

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

- **`C1`** [Abstract; Introduction; Data Sources (sec 3)]: This discussion paper summarizes available methodological resources and best-practice guidelines for conducting and reporting scoping reviews in nursing and midwifery, drawing on the JBI 2020 guidance and PRISMA-ScR.
  > The PRISMA‐ScR contains 20 essential items, which should be reported and two optional items
- **`C2`** [Discussion (sec 4.1)]: Scoping reviews map evidence and clarify concepts rather than providing recommendations for clinical practice or guidelines; systematic reviews should be used for questions of feasibility, appropriateness, meaningfulness, or effectiveness.
  > the role of a scoping review is not to provide recommendations for practice or to inform clinical guidelines.
- **`C3`** [Discussion (sec 4.5, 4.6); Table 1] (Tables: jan14743_tbl_0001): The PCC mnemonic (Population, Concept, Context) is recommended for formulating scoping review questions, objectives, eligibility criteria, and search strategies, illustrated with two protocol examples in Table 1.
  > the recommended format is the ‘PCC’ mnemonic, where the Population, Concept, and Context are described

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Illustrative scoping review question on succession planning is cited to an unrelated systematic review on spaced education (`tkt_29ac9a91fb76`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Section 4.5 ('Developing review objectives and questions'), the paper presents the question 'What is known from the existing literature about succession planning in nursing education?' as an example of a broad scoping review question and cites '(Phillips et al., 2019, p. 888)'. However, the sole Phillips et al. (2019) entry in the reference list is 'Effectiveness of the spaced education pedagogy for clinicians' continuing professional development: A systematic review' (Medical Education, 53(9), 886–902), which is both a different topic and a systematic review rather than a scoping review.

**Evidence Anchors:**
- **Location:** Discussion, Section 4.5 (`text`)
> about succession planning in nursing education?’ (Phillips et al., 2019, p. 888)
- **Location:** References (Phillips et al., 2019) (`text`)
> Effectiveness of the spaced education pedagogy for clinicians' continuing professional development: A systematic review.

**Math / Logic Trace:**

In-text citation '(Phillips et al., 2019, p. 888)' is used to attribute a scoping review question on succession planning in nursing education. Cross-checking the reference list reveals only one Phillips et al. (2019) paper: J. L. Phillips et al. (2019), Medical Education 53(9): 886–902 (doi:10.1111/medu.13895), whose title concerns 'spaced education pedagogy for clinicians' continuing professional development' and is explicitly a systematic review (likely a citation-manager selection error when citing another Phillips et al. 2019 paper).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Section 4.5 ('Developing review objectives and questions'), the paper presents the question 'What is known from the existing literature about succession planning in nursing education?' as an example of a broad scoping review question and cites '(Phillips et al., 2019, p. 888)'. However, the sole Phillips et al. (2019) entry in the reference list is 'Effectiveness of the spaced education pedagogy for clinicians' continuing professional development: A systematic review' (Medical Education, 53(9), 886–902), which is both a different topic and a systematic review rather than a scoping review.
  - **Anchor (Discussion, Section 4.5, `text`):**
    > about succession planning in nursing education?’ (Phillips et al., 2019, p. 888)
  - **Anchor (References (Phillips et al., 2019), `text`):**
    > Effectiveness of the spaced education pedagogy for clinicians' continuing professional development: A systematic review.
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against the full reference list: Section 4.5 attributes the scoping review question 'What is known from the existing literature about succession planning in nursing education?' to '(Phillips et al., 2019, p. 888)', whereas the sole Phillips et al. (2019) entry in References is a Medical Education systematic review on spaced education pedagogy for clinicians' continuing professional development (pp. 886–902). Confirmed as a genuine minor bibliographic mismatch.
  - **Anchor (References (Phillips et al., 2019), `text`):**
    > Effectiveness of the spaced education pedagogy for clinicians' continuing professional development: A systematic review.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
