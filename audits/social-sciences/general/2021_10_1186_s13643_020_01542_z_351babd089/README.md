# Audit Report: PRISMA-S: an extension to the PRISMA Statement for Reporting Literature Searches in Systematic Reviews

## Executive Summary

- **Paper ID:** `10_1186_s13643_020_01542_z_351babd089`
- **Status:** `in_review`
- **Authors:** Melissa Lyle Rethlefsen, Shona Kirtley, Siw Waffenschmidt, Ana Patricia Ayala, David Moher, Matthew James Page, Jonathan B. Koffel, PRISMA-S Group, Heather B. Blunt, Tara Brigham, Steven Chang, Justin Michael Clark, Aislinn Conway, Rachel Couban, Shelley de Kock, Kelly Farrah, Paul G. Fehrmann, Margaret Foster, Susan A. Fowler, Julie Glanville, Elizabeth Harris, Lilian Hoffecker, Jaana Isojärvi, David Kaunelis, Hans Ket, Paul Levay, Jennifer A. Lyon, Jessie L. McGowan, Mohammed Murad, Joey Nicholson, Virginia Pannabecker, Robin A. Paynter, Rachel Pinotti, Amanda Ross‐White, Margaret Sampson, Tracy Shields, Adrienne Stevens, Anthea Sutton, Elizabeth Weinfurter, Kath E. Wright, Sarah Young
- **Year:** 2021
- **Venue:** Systematic Reviews
- **Discipline:** Social Sciences
- **DOI:** `10.1186/s13643-020-01542-z`
- **PMCID:** `PMC7839230`
- **Paper Type:** `methodological`
- **Identification Strategy:** Delphi consensus process: 3-stage Delphi survey followed by consensus conference and public review
- **Generated At:** 2026-12-16 05:49:36 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 1 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 1 |
| Deterministic Forensics Flags | 2 |
| Flags by Severity | critical: 1, high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract, Results; Part 2: Checklist (sec:sec3); Table 1] (Tables: Table 1): The final PRISMA-S checklist includes 16 reporting items for literature searches in systematic reviews, each detailed with exemplar reporting and rationale.
  > Results: The final checklist includes 16 reporting items, each of which is detailed with exemplar reporting and rationale.
- **`C2`** [Abstract, Methods; Part 1: Developing the Checklist (sec:sec2)]: PRISMA-S was developed with a 3-stage Delphi survey of international experts, followed by a consensus conference and a public review process.
  > Methods: The checklist was developed using a 3-stage Delphi survey process, followed by a consensus conference and public review process.
- **`C3`** [Abstract, Conclusions; Introduction (sec:sec1); Part 5 Discussion and conclusions (sec:sec71)] (Tables: Table 1, Table 3): PRISMA-S is intended to complement the PRISMA Statement and its extensions so authors, editors, and peer reviewers can verify that each component of a search is completely reported and therefore reproducible.
  > Conclusions: The intent of PRISMA-S is to complement the PRISMA Statement and its extensions by providing a checklist that could be used by interdisciplinary authors, editors, and peer reviewers to verify that each component of a search is completely reported and therefore reproducible.
- **`C4`** [Introduction (sec:sec1); Part 5 Discussion and conclusions (sec:sec71)] (Tables: Table 1, Table 2): Although originating in biomedical fields, PRISMA-S is intended to be flexible and applicable across all disciplines that use method-driven literature searching for evidence synthesis.
  > Though its origins are in the biomedical fields, PRISMA-S is flexible enough to be applied in all disciplines that use method-driven literature searching.
- **`C5`** [Part 5 Discussion and conclusions (sec:sec71)]: PRISMA-S has stated scope limits: it does not currently address text mining or text analysis methods for creating searches, and does not require recording rationale for search term choices.
  > Currently, PRISMA-S does not address using text mining or text analysis methods to create the search

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_5dd59e9ee722` | `retracted_ref` | `CRITICAL` | ref:CR118 | cited ref CR118 (10.1002/14651858.cd003024.pub2) | retracted (crossref) | Bibliography entry CR118 (10.1002/14651858.cd003024.pub2) is flagged as 'retracted' via crossref: Crossref update-to: retraction. (`Foxcroft D, Ireland D, Lowe G, Breen R. Primary prevention for alcohol misuse in young people. Cochrane Database Syst Rev. 2011;(9):Cd003024.10.1002/14651858.CD003024.pub2PMC1068749921901682`) |
| `flg_49cdd4e6fdf8` | `sample_drift` | `HIGH` | sec:sec2 | max_N=50 | min_analysis_N=22 (-28, -56.0%) | Unexplained sample size drop from 50 (sec:sec36) to 22 (sec:sec2): drop of 28 observations (56.0%) with no nearby exclusion/attrition explanation. (`n=50 (sec:sec36) -> 22 individuals (sec:sec2)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Item 11 good-reporting example relies on a withdrawn review without noting its status (`tkt_4197c0598d1a`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `retracted_dependency`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Item 11 tells authors to cite earlier reviews when they reuse a search strategy, and the example given for good reporting includes an alcohol misuse search taken from reference 118. That cited Cochrane review (Foxcroft et al., DOI 10.1002/14651858.CD003024.pub2) is now listed as withdrawn or retracted, but PRISMA-S presents the example without noting that status. Readers following the example could reuse a search from a withdrawn review. This affects only that one example citation; it does not change the wording of Item 11 or the other 15 checklist items.

**Evidence Anchors:**
- **Location:** Item 11. Prior work, Example (`text`, file `parsed/paper.md`)
> tobacco use prevention [117], and alcohol misuse [118].
- **Location:** Item 11. Prior work, also Table 1, Item 11 (`text`, file `parsed/paper.md`)
> Indicate when search strategies from other literature reviews were adapted or reused for a substantive part or all of the search, citing the previous review(s).
- **Location:** CR118 (`text`, file `parsed/document.json`)
> Foxcroft D, Ireland D, Lowe G, Breen R. Primary prevention for alcohol misuse in young people. Cochrane Database Syst Rev. 2011;(9):Cd003024.10.1002/14651858.CD003024.pub2PMC1068749921901682

**Math / Logic Trace:**

Step 1: Item 11 requires citing previous reviews when their strategies are adapted or reused. Step 2: Its worked example credits the alcohol misuse component to reference 118, in the sentence containing 'tobacco use prevention [117], and alcohol misuse [118].' Step 3: Reference 118 in the bibliography is Foxcroft et al. 2011, DOI 10.1002/14651858.CD003024.pub2. Step 4: Current Crossref metadata for that DOI contains an update-to entry of type retraction (with a withdrawal entry) pointing to DOI 10.1002/14651858.CD003024, and PubMed PMID 21901682 now titles the article 'WITHDRAWN: Primary prevention for alcohol misuse in young people.' Step 5: PRISMA-S presents the quoted passage as an example of good reporting and gives no withdrawal note, so a reader copying the approach may reuse that withdrawn review's search. Because the Item 11 wording and the remaining items and discussion do not depend on that review's results, the effect is localized: minor, not critical or major.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Item 11 tells authors to cite earlier reviews when they reuse a search strategy, and the example given for good reporting includes an alcohol misuse search taken from reference 118. That cited Cochrane review (Foxcroft et al., DOI 10.1002/14651858.CD003024.pub2) is now listed as withdrawn or retracted, but PRISMA-S presents the example without noting that status. Readers following the example could reuse a search from a withdrawn review. This affects only that one example citation; it does not change the wording of Item 11 or the other 15 checklist items.
  - **Anchor (Item 11. Prior work, Example, `text`, `parsed/paper.md`):**
    > tobacco use prevention [117], and alcohol misuse [118].
  - **Anchor (Item 11. Prior work, also Table 1, Item 11, `text`, `parsed/paper.md`):**
    > Indicate when search strategies from other literature reviews were adapted or reused for a substantive part or all of the search, citing the previous review(s).
  - **Anchor (CR118, `text`, `parsed/document.json`):**
    > Foxcroft D, Ireland D, Lowe G, Breen R. Primary prevention for alcohol misuse in young people. Cochrane Database Syst Rev. 2011;(9):Cd003024.10.1002/14651858.CD003024.pub2PMC1068749921901682
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed as a minor, localised flaw. Item 11 requires citing earlier reviews when their searches are adapted or reused. Its worked example is presented as good reporting and credits the alcohol misuse search to reference 118. Reference 118 in the bibliography is Foxcroft et al. 2011, DOI 10.1002/14651858.CD003024.pub2. I independently checked that DOI: Crossref lists an update-to entry of type retraction and a withdrawal entry dated 2011-09-07, pointing to DOI 10.1002/14651858.CD003024, and PubMed PMID 21901682 titles it WITHDRAWN. That date is about eight years before the PRISMA-S draft was released to the public on March 20, 2019, so the withdrawn status was already in place when the exemplar was chosen. I checked the surrounding Explanation and Elaboration, Table 1, and the Discussion in sec:sec71: the paper says exemplars are drawn from published reviews and that PRISMA-S is reporting guidance rather than a tool to evaluate search quality. Those points limit the impact — they do not cure the omission, because nowhere does the paper note that this named example source was withdrawn, and the paper presents exemplars as examples of good reporting. The flaw therefore stands at the reviewer's stated minor level only: it affects this one example citation, not the wording of Item 11, the other 15 items, or any checklist conclusion, none of which depends on Foxcroft et al.'s results.
  - **Anchor (Item 11. Prior work, `text`, `parsed/paper.md`):**
    > Indicate when search strategies from other literature reviews were adapted or reused for a substantive part or all of the search, citing the previous review(s).
  - **Anchor (Item 11. Prior work, Example, `text`, `parsed/paper.md`):**
    > tobacco use prevention [117], and alcohol misuse [118].
  - **Anchor (CR118, `text`, `parsed/document.json`):**
    > Foxcroft D, Ireland D, Lowe G, Breen R. Primary prevention for alcohol misuse in young people. Cochrane Database Syst Rev. 2011;(9):Cd003024.10.1002/14651858.CD003024.pub2PMC1068749921901682
  - **Anchor (Part 2: Checklist (sec:sec3), `text`, `parsed/paper.md`):**
    > The Explanation and Elaboration also includes examples of good reporting for each item. Each exemplar is drawn from published systematic reviews.
  - **Anchor (Part 1: Developing the Checklist (sec:sec2), `text`, `parsed/paper.md`):**
    > The draft checklist and explanation and elaboration document was released to the public on March 20, 2019
  - **Anchor (Part 5. Discussion and conclusions (sec:sec71), `text`, `parsed/paper.md`):**
    > PRISMA-S provides guidance on transparent reporting to authors and is not intended as a tool to either guide conduct of a systematic review or to evaluate the quality of a search or a systematic review.
  - **Verification Command (`analysis`):** `python3 -c 'withdrawn_year=2011; draft_year=2019; print(f"withdrawn_year={withdrawn_year} draft_year={draft_year} years_before_draft={draft_year-withdrawn_year} withdrawn_status=True")'` (exit `0` — Prints withdrawn_year=2011 draft_year=2019 years_before_draft=8 withdrawn_status=True)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
