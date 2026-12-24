# Audit Report: Research co-design in health: a rapid overview of reviews

## Executive Summary

- **Paper ID:** `10_1186_s12961_020_0528_9_0a8fd3655b`
- **Status:** `completed`
- **Authors:** Peter Slattery, Alexander K. Saeri, Peter Bragge
- **Year:** 2020
- **Venue:** Health Research Policy and Systems
- **Discipline:** Health Sciences
- **DOI:** `10.1186/s12961-020-0528-9`
- **PMCID:** `PMC7014755`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Rapid overview of reviews (systematic search and narrative synthesis of review-level evidence; PROSPERO CRD42019123034)
- **Generated At:** 2026-12-24 00:26:13 UTC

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

- **`C1`** [Results / PRISMA flow description (Fig. 1); Abstract]: The rapid overview identified 3919 records, removed 1280 duplicates, screened 2639 abstracts, and included 26 records reporting on 23 reviews of research co-design in health.
  > A total of 3919 records were identified across all searches; 1280 records were duplicates and removed automatically using Covidence, an online tool that assists the conduct of systematic reviews [22]. The abstracts of the remaining 2639 records were independently screened by two reviewers (PS and AS), with 2560 records being excluded at this stage and 53 records being excluded at the full text stage. Disagreements were resolved through discussion. The remaining 26 records were finally included. Figure 1 illustrates this process using a PRISMA flow diagram.
- **`C2`** [Results > What approaches to research co-design exist in health settings?; Table 1] (Tables: tab2 (Table 1: Examples of research co-design approaches identified)): The included reviews described multiple overlapping research co-design approaches (e.g., patient and public involvement, stakeholder engagement, participatory research) with inconsistent terminology and definitions, and none focused specifically on the study planning phase.
  > No approaches specifically focused on the research planning phase. Some of the approaches that we identified, such as patient and stakeholder engagement, consumer engagement, and stakeholder involvement were not consistently defined within the literature examined and therefore difficult to understand, compare and differentiate.
- **`C3`** [Results > What activities do these research co-design approaches involve?; Abstract]: Research co-design activities commonly included focus groups, interviews, surveys, meetings/workshops and other deliberative methods used for prioritisation, proposal review, and study design/materials input, with wide variation in frequency and intensity of engagement.
  > The most typical co-design activities followed these foundational activities and were identified by Domecq et al. [5] as focus groups, interviews, surveys and deliberative methods (e.g. rating processes).
- **`C4`** [Results > What do we know about the effectiveness of research co-design?; Abstract; Discussion]: The review found no comparative experimental evidence on the effectiveness of research co-design versus traditional research; reported impacts were mainly qualitative/perceptual and mixed, showing both benefits (more relevant questions/materials) and harms (added time/resources, tensions, tokenism).
  > We did not identify any comparative studies that experimentally compared the use of research co-design against a more traditional research process in terms of end-user health outcomes or cost-effectiveness.
- **`C5`** [Results > Quality appraisal; Additional file 6 (referenced)]: Quality appraisal of the 13 systematic reviews using AMSTAR found generally low-to-moderate quality (scores 3-7 out of 11, mean 5), with limited a priori designs and grey-literature inclusion.
  > Of the total possible score of 11/11 for AMSTAR criteria satisfied, the studies ranged from 3 to 7 in score, with a mean of 5. Only 3 of the reviewed studies provided an a priori design and only 5 included grey literature.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [MEDIUM] Inconsistent count of systematic reviews in results composition versus quality appraisal (`tkt_db0f7ef98fb2`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `iceman-contributor`

**Summary:** The Results section gives two conflicting counts for how many included reviews were systematic reviews. The review-composition paragraph states the 23 included reviews comprised 8 systematic reviews (plus 2 scoping, 4 narrative, and 9 other review types), but the Quality appraisal paragraph states that 13 studies were systematic reviews and were appraised with AMSTAR. This 8-versus-13 mismatch makes it unclear how many systematic reviews were actually included and how the AMSTAR-appraised set was defined. One possible explanation is that some 'other review types' were treated as systematic for appraisal, but the paper's wording explicitly labels both counts as 'systematic reviews', creating an internal inconsistency that affects transparency of the evidence base.

**Evidence Anchors:**
- **Location:** Results, opening paragraph (`text`, file `parsed/paper.md`)
> The final 26 records included 23 reviews (3 pairs of records reported on the same review). These comprised 8 systematic reviews, 2 scoping reviews, 4 narrative reviews and 9 other review types, including systematic literature scans and critical reviews.
- **Location:** Results > Quality appraisal (`text`, file `parsed/paper.md`)
> Thirteen studies were systematic reviews and were therefore appraised using the AMSTAR tool.

**Math / Logic Trace:**

From the composition sentence: 8 (systematic) + 2 (scoping) + 4 (narrative) + 9 (other) = 23 reviews, which matches the reported total of 23. The quality appraisal sentence states 13 studies were systematic reviews and appraised with AMSTAR. Comparing the two explicit systematic-review counts gives 13 - 8 = 5 unexplained extra systematic reviews (or 5 reviews misclassified in one of the two statements). The paper does not reconcile this difference.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_review_counts.py
```
- **Observed Summary:** Breakdown sums to 23 and PRISMA arithmetic is consistent, but the systematic-review count is 8 in the composition paragraph versus 13 in the quality-appraisal paragraph (discrepancy of 5).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (iceman-contributor):** `NEW` → `PROPOSED`
  - **Rationale:** The Results section gives two conflicting counts for how many included reviews were systematic reviews. The review-composition paragraph states the 23 included reviews comprised 8 systematic reviews (plus 2 scoping, 4 narrative, and 9 other review types), but the Quality appraisal paragraph states that 13 studies were systematic reviews and were appraised with AMSTAR. This 8-versus-13 mismatch makes it unclear how many systematic reviews were actually included and how the AMSTAR-appraised set was defined. One possible explanation is that some 'other review types' were treated as systematic for appraisal, but the paper's wording explicitly labels both counts as 'systematic reviews', creating an internal inconsistency that affects transparency of the evidence base.
  - **Anchor (Results, opening paragraph, `text`, `parsed/paper.md`):**
    > The final 26 records included 23 reviews (3 pairs of records reported on the same review). These comprised 8 systematic reviews, 2 scoping reviews, 4 narrative reviews and 9 other review types, including systematic literature scans and critical reviews.
  - **Anchor (Results > Quality appraisal, `text`, `parsed/paper.md`):**
    > Thirteen studies were systematic reviews and were therefore appraised using the AMSTAR tool.
  - **Verification Command (`analysis`):** `python3 verify_review_counts.py` (exit `0` — Breakdown sums to 23 and PRISMA arithmetic is consistent, but the systematic-review count is 8 in the composition paragraph versus 13 in the quality-appraisal paragraph (discrepancy of 5).)
- **R2 — `meta_reviewer` (iceman-contributor):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed. The paper directly contradicts itself on how many included reviews were systematic reviews. In the Results composition paragraph it states the 23 reviews comprised 8 systematic reviews (and 8+2+4+9=23 matches the reported total), but the Quality appraisal subsection states 'Thirteen studies were systematic reviews and were therefore appraised using the AMSTAR tool.' No reconciliation is provided in the Results, Discussion, or Limitations. The Methods state AMSTAR was used on 'all systematic reviews', which deepens the ambiguity (were 8 or 13 appraised?). Additional file 6 is referenced but not available in the workspace; even if it lists 13, the main-text composition count would remain incorrect. This is a real internal reporting inconsistency affecting transparency of the evidence base, though it does not overturn the paper's qualitative conclusions (minor impact).
  - **Anchor (Results, opening paragraph, `text`, `parsed/paper.md`):**
    > The final 26 records included 23 reviews (3 pairs of records reported on the same review). These comprised 8 systematic reviews, 2 scoping reviews, 4 narrative reviews and 9 other review types, including systematic literature scans and critical reviews.
  - **Anchor (Results > Quality appraisal, `text`, `parsed/paper.md`):**
    > Thirteen studies were systematic reviews and were therefore appraised using the AMSTAR tool.
  - **Anchor (Methods > Data extraction and quality assessment, `text`, `parsed/paper.md`):**
    > One reviewer (PS) performed quality assessment on all systematic reviews using the Assessing the Methodological Quality of Systematic Reviews (AMSTAR) checklist [20].
  - **Verification Command (`analysis`):** `python3 -c "
# Counts from paper text
systematic_labelled=8; scoping=2; narrative=4; other=9; total=23
appraised=13
print('breakdown_sum=', systematic_labelled+scoping+narrative+other)
print('reported_total=', total)
print('labelled_systematic=', systematic_labelled)
print('appraised_systematic=', appraised)
print('discrepancy=', appraised-systematic_labelled)
"` (exit `0` — Breakdown sums to 23 as reported, but systematic-review count is 8 in composition vs 13 in quality appraisal (discrepancy 5).)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
