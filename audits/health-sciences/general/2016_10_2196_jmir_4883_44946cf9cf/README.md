# Audit Report: The Effectiveness of Self-Management Mobile Phone and Tablet Apps in Long-term Condition Management: A Systematic Review

## Executive Summary

- **Paper ID:** `10_2196_jmir_4883_44946cf9cf`
- **Status:** `completed`
- **Authors:** Lisa Whitehead, Philippa Seaton
- **Year:** 2016
- **Venue:** Journal of Medical Internet Research
- **Discipline:** Health Sciences
- **DOI:** `10.2196/jmir.4883`
- **PMCID:** `PMC4886099`
- **Paper Type:** `review_survey`
- **Identification Strategy:** PRISMA-guided systematic review of 9 randomized controlled trials (2005-2016) evaluating mobile phone and tablet self-management apps for diabetes, cardiovascular disease, and chronic lung disease, assessed with the Cochrane risk-of-bias tool.
- **Generated At:** 2026-12-28 22:14:38 UTC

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

- **`C1`** [Abstract; Results (Impact on Clinical Outcomes); Table 1] (Tables: table1): Of 9 included RCTs (5 diabetes, 3 chronic lung disease, 1 cardiovascular disease), 6 demonstrated a statistically significant improvement in the primary clinical outcome and 3 showed no significant between-group difference (prose states 2 studies while citing 3).
  > Significant differences between groups on the primary outcomes were reported in 6 studies [21-23,25-27]. No significant differences on the primary outcomes were found in 2 studies [24,28,29].
- **`C2`** [Abstract; Results (Interventions); Discussion]: Of 5 studies evaluating an app-only intervention arm, 3 demonstrated a statistically significant improvement and 2 did not.
  > Of the 5 studies that explored the impact of using an app only as the intervention tool on clinical outcomes [22-24,26,28], 3 studies [22,23,26] demonstrated a significant change in symptom management and 2 [24,28] did not.
- **`C3`** [Results (Costs)]: In the 1 costed study with educator input (n=36), messaging cost A$290.93 (A$8.08/participant) and 72 hours of diabetes educator time at A$28.85/hr cost A$2,077.20.
  > With the hourly rate of A$28.85, the cost to the study was A$2077.20.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Results prose states '2 studies' showed no significant effect while citing 3 references [24,28,29] and Table 1 reports 3 (`tkt_8fa36d5d1a0a`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Results -> Impact on Clinical Outcomes, the paper states: 'Significant differences between groups on the primary outcomes were reported in 6 studies [21-23,25-27]. No significant differences on the primary outcomes were found in 2 studies [24,28,29].' The prose count sums to 8 rather than the 9 included studies, contradicts the 3 references listed immediately after, and contradicts Table 1, which correctly sums to 6 significant and 3 non-significant studies (total = 9). This is a clear localized counting/typographical error that does not alter the paper's conclusions.

**Evidence Anchors:**
- **Location:** Results (Impact on Clinical Outcomes) (`text`)
> Significant differences between groups on the primary outcomes were reported in 6 studies [21-23,25-27]. No significant differences on the primary outcomes were found in 2 studies [24,28,29].
- **Location:** Table 1 (`table`)
> Total clinical outcome studies | 6 | 3 | 9

**Math / Logic Trace:**

Table 1: Significant = 2+2+0+2 = 6; No significant = 0+1+1+1 = 3; Total = 9. Prose: 6 + 2 = 8 != 9, while citing 3 references [24,28,29].

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_p5_t1.py
```
- **Observed Summary:** Confirmed Table 1 totals 6+3=9 while prose states 6+2=8 and cites 3 refs [24,28,29]; cost calculations verified exact.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Results -> Impact on Clinical Outcomes, the paper states: 'Significant differences between groups on the primary outcomes were reported in 6 studies [21-23,25-27]. No significant differences on the primary outcomes were found in 2 studies [24,28,29].' The prose count sums to 8 rather than the 9 included studies, contradicts the 3 references listed immediately after, and contradicts Table 1, which correctly sums to 6 significant and 3 non-significant studies (total = 9). This is a clear localized counting/typographical error that does not alter the paper's conclusions.
  - **Anchor (Results (Impact on Clinical Outcomes), `text`):**
    > Significant differences between groups on the primary outcomes were reported in 6 studies [21-23,25-27]. No significant differences on the primary outcomes were found in 2 studies [24,28,29].
  - **Anchor (Table 1, `table`):**
    > Total clinical outcome studies | 6 | 3 | 9
  - **Verification Command (`analysis`):** `python3 verify_p5_t1.py` (exit `0` — Confirmed Table 1 totals 6+3=9 while prose states 6+2=8 and cites 3 refs [24,28,29]; cost calculations verified exact.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 1 and Results text: Table 1 correctly sums to 6 significant and 3 non-significant studies (total = 9), while Results (Impact on Clinical Outcomes) says '2 studies [24,28,29]'. Confirmed as a genuine minor typographical/counting error with no impact on the review's conclusions.
  - **Anchor (Results (Impact on Clinical Outcomes), `text`):**
    > Significant differences between groups on the primary outcomes were reported in 6 studies [21-23,25-27]. No significant differences on the primary outcomes were found in 2 studies [24,28,29].
  - **Anchor (Table 1, `table`):**
    > Total clinical outcome studies | 6 | 3 | 9
  - **Verification Command (`analysis`):** `python3 verify_p5_t1.py` (exit `0` — Confirmed Table 1 reports 6+3=9 while prose states 6+2=8 and cites 3 refs [24,28,29].)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
