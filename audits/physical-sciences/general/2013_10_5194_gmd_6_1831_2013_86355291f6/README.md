# Audit Report: Evaluation of the United States National Air Quality Forecast Capability experimental real-time predictions in 2010 using Air Quality System ozone and NO 2 measurements

## Executive Summary

- **Paper ID:** `10_5194_gmd_6_1831_2013_86355291f6`
- **Status:** `completed`
- **Authors:** Tianfeng Chai, Hyun Cheol Kim, P. Lee, Daniel Tong, Li Pan, Youhua Tang, Jianping Huang, Jeff McQueen, Marina Tsidulko, Ivanka Štajner
- **Year:** 2013
- **Venue:** Geoscientific model development
- **Discipline:** Physical Sciences
- **DOI:** `10.5194/gmd-6-1831-2013`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Model-observation evaluation of 2010 US NAQFC (CMAQ v4.6 CB05) experimental real-time hourly ozone and NO2 predictions against quality-assured EPA AQS observations (1,124 ozone monitors, 408 NO2 monitors) across 6 US regions and CONUS
- **Generated At:** 2026-12-28 22:27:24 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 4 total (3 passed, 1 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 1 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 1 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract, Tables 1-4] (Tables: table_1, table_2, table_3, table_4): Over CONUS in 2010, NAQFC overestimated ozone and NO2 with annual biases of +5.6 and +5.1 ppbv and RMSEs of 15.4 and 13.4 ppbv, respectively.
  > It is found that both ozone and NO2 are overestimated over the contiguous US (CONUS), with annual biases of +5.6 and +5.1 ppbv, respectively. The annual root mean square errors (RMSEs) are 15.4 ppbv for ozone and 13.4 ppbv for NO2.
- **`C2`** [Abstract, Results (sec:results_2), Table 1] (Tables: table_1): Annual regional ozone biases are highest in the Southeast (+10.5 ppbv) and lowest in Lower Middle (+3.7 ppbv) and Pacific Coast (+4.0 ppbv); the largest negative monthly biases are reported as −8.5 ppbv (Upper Middle, Feb) and −5.6 ppbv (Northeast, Feb) in text vs −8.1 and −5.6 in Table 1.
  > The most pronounced negative biases are seen in February in the Upper Middle and Northeast regions, with monthly average biases of −8.5 and −5.6 ppbv, respectively.
- **`C3`** [Abstract, Table 5] (Tables: table_5, table_6): Using the 75 ppbv daily maximum 8-hour ozone threshold over CONUS for 2010, HIT = 0.64, CSI = 0.17, FAR = 0.81, ETS = 0.16, and POC = 0.96 (N = 299,890).
  > Using the 75 ppbv standard, the hit rate and proportion of correct over CONUS for the entire year are 0.64 and 0.96, respectively.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Text reports Upper Middle February ozone bias as −8.5 ppbv, conflicting with Table 1 (−8.1 ppbv) (`tkt_201f719593ff`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Section 4.1 (Annual performance), the paper cites Table 1 and reports: 'The most pronounced negative biases are seen in February in the Upper Middle and Northeast regions, with monthly average biases of −8.5 and −5.6 ppbv, respectively.' Table 1 confirms −5.6 ppbv for Northeast February, but lists −8.1 ppbv (not −8.5 ppbv) for Upper Middle February. All other verified table-text numbers and all 80 categorical statistics in Tables 5–6 check out exactly.

**Evidence Anchors:**
- **Location:** Section 4.1 (Annual performance) (`text`, file `parsed/paper.md`)
> The most pronounced negative biases are seen in February in the Upper Middle and Northeast regions, with monthly average biases of −8.5 and −5.6 ppbv, respectively.
- **Location:** Table 1, Upper Middle, Feb (`table`, file `parsed/tables/table_1.json`)
> −8.1

**Math / Logic Trace:**

Text reports Upper Middle Feb ozone bias = −8.5 ppbv; Table 1 reports −8.1 ppbv. Difference = 0.4 ppbv (4.9%). Northeast Feb (−5.6 ppbv) matches identically.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 -c "print(round(-8.1 - (-8.5), 2))"
```
- **Observed Summary:** 0.4

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Section 4.1 (Annual performance), the paper cites Table 1 and reports: 'The most pronounced negative biases are seen in February in the Upper Middle and Northeast regions, with monthly average biases of −8.5 and −5.6 ppbv, respectively.' Table 1 confirms −5.6 ppbv for Northeast February, but lists −8.1 ppbv (not −8.5 ppbv) for Upper Middle February. All other verified table-text numbers and all 80 categorical statistics in Tables 5–6 check out exactly.
  - **Anchor (Section 4.1 (Annual performance), `text`, `parsed/paper.md`):**
    > The most pronounced negative biases are seen in February in the Upper Middle and Northeast regions, with monthly average biases of −8.5 and −5.6 ppbv, respectively.
  - **Anchor (Table 1, Upper Middle, Feb, `table`, `parsed/tables/table_1.json`):**
    > −8.1
  - **Verification Command (`analysis`):** `python3 -c "print(round(-8.1 - (-8.5), 2))"` (exit `0` — 0.4)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified verbatim: Section 4.1 states Upper Middle February ozone bias was −8.5 ppbv, whereas Table 1 reports −8.1 ppbv (0.4 ppbv mismatch). All 80 categorical verification metrics in Tables 5–6 and the remaining verified table-text numbers check out cleanly.
  - **Verification Command (`analysis`):** `python3 -c "print(round(-8.1 - (-8.5), 2))"` (exit `0` — 0.4)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
