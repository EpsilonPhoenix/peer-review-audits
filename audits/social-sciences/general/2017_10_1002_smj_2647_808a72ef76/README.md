# Audit Report: How Media Coverage of Corporate Social Irresponsibility Increases Financial Risk

## Executive Summary

- **Paper ID:** `10_1002_smj_2647_808a72ef76`
- **Status:** `completed`
- **Authors:** Julian Koelbel, Timo Busch, Leonhardt Jancso
- **Year:** 2017
- **Venue:** Strategic Management Journal
- **Discipline:** Social Sciences
- **DOI:** `10.1002/smj.2647`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Two-way fixed-effects panel regression (firm and quarter FE, two-way clustered SEs by GICS industry group and quarter) on 539 international firms (2008-2013, N=9,939 firm-quarters; N=3,431 nonzero-news quarters) relating RepRisk CSI media coverage, reach, and severity to log 5-year CDS spreads, plus an instrumental-variable specification (N=9,468).
- **Generated At:** 2026-12-28 22:22:36 UTC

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

- **`C1`** [Results; Table 4 (Model 1)] (Tables: table_4): Higher CSI media coverage increases firm credit risk (log 5-year CDS spread), with Model 1 coefficient b=0.0094 (p=0.031, N=9,939).
  > The model shows that CSI coverage (b = 0.0094; p = 0.031) has a positive effect on financial risk, supporting Hypothesis 1.
- **`C2`** [Data and Methodology; Table 2] (Tables: table_2): Every RepRisk news article is assigned to one of three mutually exclusive levels of reach (low/medium/high) and one of three levels of severity (low/medium/high), and separate counts decompose CSI coverage into these categories.
  > Based on these three equal-weighted subcategories, every news article is assigned to one of the three levels of severity.
- **`C3`** [Results; Table 5 (Models 1 & 3)] (Tables: table_5): High-reach CSI coverage drives financial risk, and within high-reach coverage, effect size increases monotonically with severity (HiRch_LoSev=0.0217, p=0.020; HiRch_MedSev=0.0328, p=0.010; HiRch_HiSev=0.1098, p=0.046).
  > Here, only the three counts with high reach have an effect on financial risk: HiRch_LoSev (b = 0.0217; p = 0.020), HiRch_MedSev (b = 0.0328; p = 0.010), and HiRch_HiSev (b = 0.1098; p = 0.046).

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [MEDIUM] Table 2 severity count means sum to 1.54 (+49.5% above CSI coverage mean of 1.03) (`tkt_55e059756069`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The Data and Methodology section states that every news article is assigned to one of three reach levels and one of three severity levels, and that count variables break down CSI coverage into those categories. For reach, Table 2 is internally consistent: Low (0.19) + Medium (0.65) + High (0.20) = 1.04, matching CSI coverage mean 1.03 within rounding, and its weighted mean (2.010) matches reported Average reach (2.01). For severity, however, Low (0.93) + Medium (0.58) + High (0.03) = 1.54, which exceeds CSI coverage mean (1.03) by +0.51 (+49.5%) and yields a weighted mean of 1.416 vs reported Average severity of 1.32. Either severity counts reflect a different unit/double-counting (undisclosed) or Table 2 contains a tabulation error.

**Evidence Anchors:**
- **Location:** Data and Methodology (Reach and severity of CSI coverage) (`text`)
> Based on these three equal-weighted subcategories, every news article is assigned to one of the three levels of severity.
- **Location:** Data and Methodology (Reach and severity of CSI coverage) (`text`)
> In the same way as we counted CSI coverage per firm and quarter, we produced separate counts for the occurrence of articles with High reach, Medium reach, and Low reach. The same procedure was applied to High severity, Medium severity, and Low severity.
- **Location:** Table 2 (p. 38) (`text`)
> CSI coverage 0.00 53.00 1.03 0.00 2.75

**Math / Logic Trace:**

Reach: 0.19 + 0.65 + 0.20 = 1.04 (vs CSI coverage mean 1.03, diff +0.01); weighted average = (1*0.19 + 2*0.65 + 3*0.20)/1.04 = 2.010 (matches reported 2.01). Severity: 0.93 + 0.58 + 0.03 = 1.54 (vs CSI coverage mean 1.03, diff +0.51, +49.5%); weighted average = (1*0.93 + 2*0.58 + 3*0.03)/1.54 = 1.416 (vs reported 1.32).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_p10_t1.py
```
- **Observed Summary:** Confirmed reach means sum to 1.04 (matches 1.03) while severity means sum to 1.54 (+49.5% above 1.03).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The Data and Methodology section states that every news article is assigned to one of three reach levels and one of three severity levels, and that count variables break down CSI coverage into those categories. For reach, Table 2 is internally consistent: Low (0.19) + Medium (0.65) + High (0.20) = 1.04, matching CSI coverage mean 1.03 within rounding, and its weighted mean (2.010) matches reported Average reach (2.01). For severity, however, Low (0.93) + Medium (0.58) + High (0.03) = 1.54, which exceeds CSI coverage mean (1.03) by +0.51 (+49.5%) and yields a weighted mean of 1.416 vs reported Average severity of 1.32. Either severity counts reflect a different unit/double-counting (undisclosed) or Table 2 contains a tabulation error.
  - **Anchor (Data and Methodology (Reach and severity of CSI coverage), `text`):**
    > Based on these three equal-weighted subcategories, every news article is assigned to one of the three levels of severity.
  - **Anchor (Data and Methodology (Reach and severity of CSI coverage), `text`):**
    > In the same way as we counted CSI coverage per firm and quarter, we produced separate counts for the occurrence of articles with High reach, Medium reach, and Low reach. The same procedure was applied to High severity, Medium severity, and Low severity.
  - **Anchor (Table 2 (p. 38), `text`):**
    > CSI coverage 0.00 53.00 1.03 0.00 2.75
  - **Verification Command (`analysis`):** `python3 verify_p10_t1.py` (exit `0` — Confirmed reach means sum to 1.04 (matches 1.03) while severity means sum to 1.54 (+49.5% above 1.03).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 2 (p. 38) and Data & Methodology text: reach counts sum to 0.19+0.65+0.20 = 1.04 (matching CSI coverage mean 1.03 and Average reach 2.01), whereas severity counts sum to 0.93+0.58+0.03 = 1.54 (+49.5% above CSI coverage mean 1.03; weighted mean 1.416 vs reported 1.32). Confirmed as a genuine undisclosed/erroneous table discrepancy that does not overturn the main high-reach regression findings.
  - **Anchor (Data and Methodology (Reach and severity of CSI coverage), `text`):**
    > Based on these three equal-weighted subcategories, every news article is assigned to one of the three levels of severity.
  - **Anchor (Table 2 (p. 38), `text`):**
    > CSI coverage 0.00 53.00 1.03 0.00 2.75
  - **Verification Command (`analysis`):** `python3 verify_p10_t1.py` (exit `0` — Confirmed severity means sum to 1.54 (+49.5% above CSI coverage mean 1.03).)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
