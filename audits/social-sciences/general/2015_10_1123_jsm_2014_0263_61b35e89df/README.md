# Audit Report: Sport for Development: An Integrated Literature Review

## Executive Summary

- **Paper ID:** `10_1123_jsm_2014_0263_61b35e89df`
- **Status:** `completed`
- **Authors:** Nico Schulenkorf, Emma Sherry, Katie Rowe
- **Year:** 2015
- **Venue:** Journal of Sport Management
- **Discipline:** Social Sciences
- **DOI:** `10.1123/jsm.2014-0263`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Integrative literature review following Whittemore and Knafl's (2005) five-step process across N = 437 included peer-reviewed SFD journal articles published 2000-2013 (173 excluded from 610 screened), summarized via descriptive frequency tables and charts.
- **Generated At:** 2026-12-28 22:18:49 UTC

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

- **`C1`** [Methods / article selection] (Tables: table_9): The review screened 610 articles, resulting in the inclusion of 437 articles and exclusion of 173 articles.
  > resulted in the inclusion of 437 of those articles and exclusion of 173 articles.
- **`C2`** [Table 4 (page 36)] (Tables: table_6): Table 4 ranks researcher locations with 5 or more occurrences, listing 'NZ' (7) and 'New Zealand' (5) as two separate entries alongside USA (128), UK (113), Australia (87), and Canada (69).
  > NZ 7
- **`C3`** [Abstract] (Tables: table_6): Although the majority of SFD projects are carried out in Africa, Asia, and Latin America, 90% of SFD authors are based in North America, Europe, and Australia.
  > 90% of SFD authors are based in North America, Europe, and Australia.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Table 4 double-lists New Zealand as two separate rows ('NZ' = 7 and 'New Zealand' = 5) (`tkt_f9d63bf8db5b`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Table 4 (page 36), which ranks Researcher Location counts of 5 or more, New Zealand is split across two unmerged rows: 'NZ' with frequency 7 (ranked 8th) and 'New Zealand' with frequency 5 (listed last, 16th). Merging the duplicate alias yields a combined count of 12, moving New Zealand to rank 6th ahead of Sweden (9) and Denmark (8). This is a localized coding/aggregation error that does not alter the paper's main geographic conclusion.

**Evidence Anchors:**
- **Location:** Table 4, Researcher Location (page 36) (`table`)
> NZ 7
- **Location:** Table 4, Researcher Location (page 36) (`table`)
> New Zealand 5

**Math / Logic Trace:**

Table 4 Researcher Location lists 16 rows with counts >= 5: USA (128), UK (113), Australia (87), Canada (69), South Africa (22), Sweden (9), Denmark (8), NZ (7), Finland (6), Greece (6), Norway (6), Switzerland (6), Belgium (5), Germany (5), Holland (5), New Zealand (5). Summing the two synonymous entries NZ (7) + New Zealand (5) = 12, which belongs at rank #6 (between South Africa = 22 and Sweden = 9), reducing the distinct country rows from 16 to 15.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 4 (page 36), which ranks Researcher Location counts of 5 or more, New Zealand is split across two unmerged rows: 'NZ' with frequency 7 (ranked 8th) and 'New Zealand' with frequency 5 (listed last, 16th). Merging the duplicate alias yields a combined count of 12, moving New Zealand to rank 6th ahead of Sweden (9) and Denmark (8). This is a localized coding/aggregation error that does not alter the paper's main geographic conclusion.
  - **Anchor (Table 4, Researcher Location (page 36), `table`):**
    > NZ 7
  - **Anchor (Table 4, Researcher Location (page 36), `table`):**
    > New Zealand 5
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in Table 4 (page 36): the Researcher Location column lists 'NZ 7' at rank 8 and 'New Zealand 5' at rank 16 as two separate unmerged rows. Merging them gives New Zealand = 12 (rank 6, ahead of Sweden = 9 and Denmark = 8). Severity is minor as it is a localized coding/aggregation error that does not alter the paper's main conclusions.
  - **Anchor (Table 4, Researcher Location (page 36), `table`):**
    > NZ 7
  - **Anchor (Table 4, Researcher Location (page 36), `table`):**
    > New Zealand 5


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
