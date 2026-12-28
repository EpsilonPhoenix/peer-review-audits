# Audit Report: Women’s experiences and satisfaction with having a cesarean birth: An integrative review

## Executive Summary

- **Paper ID:** `10_1111_birt_12478_7b0b8dd24a`
- **Status:** `completed`
- **Authors:** Dominiek D. Coates, Purshaiyna Thirukumar, Amanda Henry
- **Year:** 2019
- **Venue:** Birth
- **Discipline:** Health Sciences
- **DOI:** `10.1111/birt.12478`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Integrative literature review (Whittemore & Knafl, 2005) of 26 peer-reviewed studies (2008-2018) appraised with MMAT 2011
- **Generated At:** 2026-12-28 22:23:43 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 2 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 2 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Results, paragraph 1; Table 2] (Tables: Table 2): 26 studies (5,693 women who had a cesarean birth) were included; Results states 12 survey, 9 qualitative, and 4 cohort studies (sum=25), whereas Table 2 lists 12 survey, 9 qualitative, and 5 cohort studies (sum=26).
  > This review identified 26 studies for inclusion, including 5693 women who had a cesarean birth. As outlined in Table 2, included studies varied in terms of design, and consisted of 12 survey or questionnaire studies, nine qualitative studies, and four cohort studies (Table 2).
- **`C2`** [Results (Cesarean Birth Satisfaction and Experience)] (Tables: Table 3): Between 6% and 28% of women were dissatisfied with their cesarean birth, with emergency cesarean consistently associated with lower satisfaction than planned cesarean or vaginal birth.
  > It appears that between 6%-28% of women are dissatisfied with their cesarean birth 35,41,44,49.
- **`C3`** [Results (Experiences or factors that contribute to negative experience of care)] (Tables: Table 3): Four non-medical themes contribute to negative cesarean experiences (feeling ignored/disempowered, loss of control, not being informed, birth values favoring vaginal birth); Fenwick et al. (2009) [39] is cited with N=21 in the first theme and N=28 in the second.
  > An interview study by Fenwick et al. (2009) from the UK (N= 21) reported that women described the medical staff as lacking empathy

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_dc19423912d3` | `sample_drift` | `HIGH` | sec:results | max_N=6421 | min_analysis_N=16 (-6405, -99.8%) | Unexplained sample size drop from 6421 (sec:conclusion) to 16 (sec:results): drop of 6405 observations (99.8%) with no nearby exclusion/attrition explanation. (`N= 6,421 (sec:conclusion) -> n=16 (sec:results)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [LOW] Results reports 4 cohort studies (12+9+4=25), contradicting 26 total studies and Table 2's 5 cohort studies (`tkt_cdd2c98ce2b1`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Results paragraph 1 states that 26 studies were included, 'and consisted of 12 survey or questionnaire studies, nine qualitative studies, and four cohort studies (Table 2).' However, 12 + 9 + 4 = 25, not 26. Table 2 correctly lists 5 cohort studies (Sweden 32, 47; US 45, 46, 50), giving 12 + 9 + 5 = 26. This is a localized count typo in the prose that does not affect the review's findings.

**Evidence Anchors:**
- **Location:** Results, paragraph 1 (`text`, file `parsed/paper.md`)
> This review identified 26 studies for inclusion, including 5693 women who had a cesarean birth. As outlined in Table 2, included studies varied in terms of design, and consisted of 12 survey or questionnaire studies, nine qualitative studies, and four cohort studies (Table 2).

**Math / Logic Trace:**

Results prose: 12 + 9 + 4 = 25 ≠ 26. Table 2: Survey (12) + Cohort (5: refs 32, 45, 46, 47, 50) + Qualitative (9) = 26.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_study_counts.py
```
- **Observed Summary:** Results sum = 25 vs. Table 2 sum = 26 (4 vs. 5 cohort studies).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Results paragraph 1 states that 26 studies were included, 'and consisted of 12 survey or questionnaire studies, nine qualitative studies, and four cohort studies (Table 2).' However, 12 + 9 + 4 = 25, not 26. Table 2 correctly lists 5 cohort studies (Sweden 32, 47; US 45, 46, 50), giving 12 + 9 + 5 = 26. This is a localized count typo in the prose that does not affect the review's findings.
  - **Anchor (Results, paragraph 1, `text`, `parsed/paper.md`):**
    > This review identified 26 studies for inclusion, including 5693 women who had a cesarean birth. As outlined in Table 2, included studies varied in terms of design, and consisted of 12 survey or questionnaire studies, nine qualitative studies, and four cohort studies (Table 2).
  - **Verification Command (`analysis`):** `python3 verify_study_counts.py` (exit `0` — Results sum = 25 vs. Table 2 sum = 26 (4 vs. 5 cohort studies).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified: Results paragraph 1 states 12 survey + 9 qualitative + 4 cohort studies (= 25), contradicting the 26 total studies and Table 2's 5 cohort studies (refs 32, 45, 46, 47, 50; sum = 26). Confirmed (minor).
  - **Anchor (Results, paragraph 1, `text`, `parsed/paper.md`):**
    > This review identified 26 studies for inclusion, including 5693 women who had a cesarean birth. As outlined in Table 2, included studies varied in terms of design, and consisted of 12 survey or questionnaire studies, nine qualitative studies, and four cohort studies (Table 2).
  - **Verification Command (`analysis`):** `python3 verify_study_counts.py` (exit `0` — Results sum = 25 vs. Table 2 sum = 26.)

### [LOW] Conflicting sample sizes reported for Fenwick et al. (2009) [39]: N=21 vs. N=28 (`tkt_303d54537131`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `sample_size_drift`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Within the same Results section ('Experiences or factors that contribute to negative experience of care'), the authors cite the same interview study Fenwick et al. (2009) [39] with two different sample sizes: '(N= 21)' under 'Feeling ignored and disempowered' and '(N=28)' under 'Experiencing a loss of control'. This is a localized transcription error that does not alter the qualitative synthesis.

**Evidence Anchors:**
- **Location:** Results (Feeling ignored and disempowered) (`text`, file `parsed/paper.md`)
> An interview study by Fenwick et al. (2009) from the UK (N= 21) reported that women described the medical staff as lacking empathy
- **Location:** Results (Experiencing a loss of control) (`text`, file `parsed/paper.md`)
> This observation is supported by the interview study by Fenwick et al. (2009) (N=28) which found that women who had an emergency cesarean reported feeling more out of control

**Math / Logic Trace:**

Both sentences cite reference [39] (Fenwick et al., 2009) with inconsistent sample sizes: N=21 vs. N=28 (difference of 7 participants).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Within the same Results section ('Experiences or factors that contribute to negative experience of care'), the authors cite the same interview study Fenwick et al. (2009) [39] with two different sample sizes: '(N= 21)' under 'Feeling ignored and disempowered' and '(N=28)' under 'Experiencing a loss of control'. This is a localized transcription error that does not alter the qualitative synthesis.
  - **Anchor (Results (Feeling ignored and disempowered), `text`, `parsed/paper.md`):**
    > An interview study by Fenwick et al. (2009) from the UK (N= 21) reported that women described the medical staff as lacking empathy
  - **Anchor (Results (Experiencing a loss of control), `text`, `parsed/paper.md`):**
    > This observation is supported by the interview study by Fenwick et al. (2009) (N=28) which found that women who had an emergency cesarean reported feeling more out of control
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified verbatim: Fenwick et al. (2009) [39] is cited as '(N= 21)' under 'Feeling ignored and disempowered' and '(N=28)' under 'Experiencing a loss of control'. Confirmed as a localized transcription discrepancy (minor).
  - **Anchor (Results (Feeling ignored and disempowered), `text`, `parsed/paper.md`):**
    > An interview study by Fenwick et al. (2009) from the UK (N= 21) reported that women described the medical staff as lacking empathy


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
