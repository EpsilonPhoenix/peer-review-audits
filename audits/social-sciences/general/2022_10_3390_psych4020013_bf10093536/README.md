# Audit Report: Qualitative Methods with Nvivo Software: A Practical Guide for Analyzing Qualitative Data

## Executive Summary

- **Paper ID:** `10_3390_psych4020013_bf10093536`
- **Status:** `completed`
- **Authors:** David Brent Allsop, Joe M. Chelladurai, Elisabeth R. Kimball, Loren D. Marks, Justin J. Hendricks
- **Year:** 2022
- **Venue:** Psych
- **Discipline:** Social Sciences
- **DOI:** `10.3390/psych4020013`
- **Paper Type:** `methodological`
- **Identification Strategy:** Step-by-step methodological tutorial demonstrating Marks' team-based qualitative data analysis procedure implemented in NVivo software, including open coding, systematic coding, partner review, inter-rater reliability calculation, file merging, and Numeric Content Analysis (NCA); no primary empirical dataset.
- **Generated At:** 2026-12-28 21:51:29 UTC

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

- **`C1`** [Abstract; Introduction]: Qualitative scholarship in the social sciences increased 15-fold from 1995 to 2016, motivating structured, team-based, software-supported procedures for rigor and replicability.
  > From 1995 to 2016, there has been a 15-fold increase in qualitative scholarship in the
- **`C2`** [Section 3.4; Table 1] (Tables: table_1): Open coding may be limited only when there are more than 20 interviews and at least 200,000 words, based on 250 syllables/minute and 1.5 syllables/word (166.67 words/min, 10,000 words/hour).
  > there are more than 20 interviews, or approximately 200,000 words.
- **`C3`** [Section 7.2; Table 4] (Tables: table_4, table_5): Partner review produces counts of agreements and unresolvable disagreements (illustrated in Table 4 with 4 agreements and 2 unresolvable disagreements) used to compute inter-rater reliability (IRR).
  > Inter-rater reliability (IRR) is equal to the sum of agreements and unresolvable disagreements

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [HIGH] Inverted inter-rater reliability (IRR) formula yields values > 100% (150% on Table 4's example) (`tkt_1913815deb7d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Section 7.2 (immediately following Table 4), the paper defines inter-rater reliability (IRR) upside down as 'the sum of agreements and unresolvable disagreements divided by the number of agreements' — i.e., (A + D) / A instead of A / (A + D). Applied to Table 4's own worked example (4 agreements, 2 unresolvable disagreements), the stated formula gives (4 + 2) / 4 = 1.50 (150%), which is impossible for a proportion in [0, 1], increases as disagreements rise, and divides by zero when agreements = 0. The correct proportion-agreement formula gives 4 / (4 + 2) = 0.6667 (66.7%).

**Evidence Anchors:**
- **Location:** Section 7.2 (after Table 4 Cont.) (`text`)
> Inter-rater reliability (IRR) is equal to the sum of agreements and unresolvable disagreements
- **Location:** Section 7.2 (after Table 4 Cont.) (`text`)
> divided by the number of agreements.
- **Location:** Table 4 Cont., Step 12 (`table`)
> in total that makes for 4 agreements and 2 unresolvable disagreements

**Math / Logic Trace:**

Stated formula: IRR = (A + D) / A = 1 + D/A, which is bounded below by 1 (100%), grows strictly with disagreements D, and is undefined at A = 0. On Table 4's example (A=4, D=2): stated formula gives (4+2)/4 = 1.50 (150%), whereas the correct formula A/(A+D) gives 4/(4+2) = 0.6667 (66.7%).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Section 7.2 (immediately following Table 4), the paper defines inter-rater reliability (IRR) upside down as 'the sum of agreements and unresolvable disagreements divided by the number of agreements' — i.e., (A + D) / A instead of A / (A + D). Applied to Table 4's own worked example (4 agreements, 2 unresolvable disagreements), the stated formula gives (4 + 2) / 4 = 1.50 (150%), which is impossible for a proportion in [0, 1], increases as disagreements rise, and divides by zero when agreements = 0. The correct proportion-agreement formula gives 4 / (4 + 2) = 0.6667 (66.7%).
  - **Anchor (Section 7.2 (after Table 4 Cont.), `text`):**
    > Inter-rater reliability (IRR) is equal to the sum of agreements and unresolvable disagreements
  - **Anchor (Section 7.2 (after Table 4 Cont.), `text`):**
    > divided by the number of agreements.
  - **Anchor (Table 4 Cont., Step 12, `table`):**
    > in total that makes for 4 agreements and 2 unresolvable disagreements
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified verbatim in Section 7.2: the stated formula is '(agreements + unresolvable disagreements) / agreements', which is upside down. On Table 4's own example (4 agreements, 2 unresolvable disagreements) it yields 6/4 = 1.50 (150%) instead of 4/6 = 0.6667 (66.7%), increases with disagreements, and divides by zero when agreements = 0. Because this is a tutorial teaching researchers how to compute IRR, this is a confirmed major mathematical error.
  - **Anchor (Section 7.2 (after Table 4 Cont.), `text`):**
    > Inter-rater reliability (IRR) is equal to the sum of agreements and unresolvable disagreements
  - **Anchor (Section 7.2 (after Table 4 Cont.), `text`):**
    > divided by the number of agreements.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
