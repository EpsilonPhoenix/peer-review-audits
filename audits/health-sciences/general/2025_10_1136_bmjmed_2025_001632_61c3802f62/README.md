# Audit Report: Reporting guideline for chatbot health advice studies: the Chatbot Assessment Reporting Tool (CHART) statement

## Executive Summary

- **Paper ID:** `10_1136_bmjmed_2025_001632_61c3802f62`
- **Status:** `completed`
- **Authors:** The CHART Collaborative
- **Year:** 2025
- **Venue:** BMJ Medicine
- **Discipline:** Health Sciences
- **DOI:** `10.1136/bmjmed-2025-001632`
- **PMCID:** `PMC12320030`
- **Paper Type:** `methodological`
- **Identification Strategy:** EQUATOR-aligned reporting guideline development: systematic review (7,752 screened, 137 included -> 120 candidate items), 2-round modified Delphi survey (531/1,043 = 50.9% participation, +28 additional items), 3 synchronous expert panel meetings (n=48 stakeholders, >=80% consensus threshold), and 2-round pilot testing.
- **Generated At:** 2026-12-28 21:59:54 UTC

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

- **`C1`** [Section 'Methods' (sec:s2)]: The systematic review screened 7,752 articles to include 137 CHA studies, identifying 120 candidate checklist items.
  > We screened 7752 articles to identify 137 eligible articles of interest. Considerable variation in method and reporting was observed, and we identified 120 candidate checklist items for CHART (online supplemental appendix 1).
- **`C2`** [Section 'Modified Delphi consensus survey' (sec:s2_1)]: During the two-round modified Delphi survey, 531/1,043 (50.9%) invited members participated and generated 28 additional candidate items, yet the text reports a total of 140 candidate items rated (120 + 28 = 148).
  > Advisory committee members were also able to suggest additional checklist items during the second round, generating a total of 28 additional candidate checklist items across both Delphi rounds. A total of 531/1043 (50.9%) members participated in both Delphi Consensus rounds, rating a total of 140 candidate checklist items for review by the expert panel (online supplemental appendix 1).
- **`C3`** [Section 'Expert panel consensus' (sec:s2_2) & Section 'Results' (sec:s3)] (Tables: t2, t3): The final CHART checklist consists of 12 items comprising 39 subitems, plus a 9-item abstract checklist.
  > The CHART checklist consists of 12 items comprising 39 subitems for the complete and transparent reporting of CHA studies.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Candidate checklist item count mismatch: 120 initial + 28 added = 148, but Delphi text reports 140 rated (`tkt_dcd4d32e6e8a`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Section 'Methods', the paper states that 120 candidate checklist items were identified from the systematic review. In Section 'Modified Delphi consensus survey', it states that 28 additional candidate checklist items were generated across both Delphi rounds, and in the very next sentence reports that 531/1,043 (50.9%) participants rated 'a total of 140 candidate checklist items for review by the expert panel.' Because 120 + 28 = 148, 8 candidate items are unaccounted for (e.g., possibly merged, deduplicated, or added after round 2 without being rated, though this is not stated in the main text). This is a localized, minor reporting discrepancy.

**Evidence Anchors:**
- **Location:** Section 'Methods' (sec:s2) (`text`, file `parsed/paper.md`)
> We screened 7752 articles to identify 137 eligible articles of interest. Considerable variation in method and reporting was observed, and we identified 120 candidate checklist items for CHART (online supplemental appendix 1).
- **Location:** Section 'Modified Delphi consensus survey' (sec:s2_1) (`text`, file `parsed/paper.md`)
> Advisory committee members were also able to suggest additional checklist items during the second round, generating a total of 28 additional candidate checklist items across both Delphi rounds. A total of 531/1043 (50.9%) members participated in both Delphi Consensus rounds, rating a total of 140 candidate checklist items for review by the expert panel (online supplemental appendix 1).

**Math / Logic Trace:**

120 initial candidate items (Methods) + 28 additional candidate items across both Delphi rounds (sec:s2_1) = 148 total items. Reported total rated = 140. Unexplained discrepancy = 148 - 140 = 8 items.

**Reproducible Verification Command:**
- **Working Subdir:** `.` (expected exit code: `0`)
```bash
python3 analysis/verify_chart_items.py
```
- **Observed Summary:** Initial (120) + Added (28) = 148 vs Reported total (140); discrepancy: 8 items unaccounted for. Delphi participation 531/1043 = 50.91% (matches 50.9%).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Section 'Methods', the paper states that 120 candidate checklist items were identified from the systematic review. In Section 'Modified Delphi consensus survey', it states that 28 additional candidate checklist items were generated across both Delphi rounds, and in the very next sentence reports that 531/1,043 (50.9%) participants rated 'a total of 140 candidate checklist items for review by the expert panel.' Because 120 + 28 = 148, 8 candidate items are unaccounted for (e.g., possibly merged, deduplicated, or added after round 2 without being rated, though this is not stated in the main text). This is a localized, minor reporting discrepancy.
  - **Anchor (Section 'Methods' (sec:s2), `text`, `parsed/paper.md`):**
    > We screened 7752 articles to identify 137 eligible articles of interest. Considerable variation in method and reporting was observed, and we identified 120 candidate checklist items for CHART (online supplemental appendix 1).
  - **Anchor (Section 'Modified Delphi consensus survey' (sec:s2_1), `text`, `parsed/paper.md`):**
    > Advisory committee members were also able to suggest additional checklist items during the second round, generating a total of 28 additional candidate checklist items across both Delphi rounds. A total of 531/1043 (50.9%) members participated in both Delphi Consensus rounds, rating a total of 140 candidate checklist items for review by the expert panel (online supplemental appendix 1).
  - **Verification Command (`.`):** `python3 analysis/verify_chart_items.py` (exit `0` — Initial (120) + Added (28) = 148 vs Reported total (140); discrepancy: 8 items unaccounted for. Delphi participation 531/1043 = 50.91% (matches 50.9%).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Methods (sec:s2) and Modified Delphi (sec:s2_1): 120 initial candidate items + 28 added across both Delphi rounds = 148, whereas the text reports 140 candidate items rated for expert panel review without explaining the 8-item discrepancy (e.g., whether 8 items were deduplicated or suggested after round 2). Confirmed as CONSENSUS_FLAW (minor).
  - **Anchor (Section 'Methods' (sec:s2), `text`, `parsed/paper.md`):**
    > We screened 7752 articles to identify 137 eligible articles of interest. Considerable variation in method and reporting was observed, and we identified 120 candidate checklist items for CHART (online supplemental appendix 1).
  - **Anchor (Section 'Modified Delphi consensus survey' (sec:s2_1), `text`, `parsed/paper.md`):**
    > Advisory committee members were also able to suggest additional checklist items during the second round, generating a total of 28 additional candidate checklist items across both Delphi rounds. A total of 531/1043 (50.9%) members participated in both Delphi Consensus rounds, rating a total of 140 candidate checklist items for review by the expert panel (online supplemental appendix 1).


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
