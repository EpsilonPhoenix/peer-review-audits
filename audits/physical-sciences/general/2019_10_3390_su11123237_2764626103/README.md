# Audit Report: Pro-Environmental Behaviours and Value-Belief-Norm Theory: Assessing Unobserved Heterogeneity of Two Ethnic Groups

## Executive Summary

- **Paper ID:** `10_3390_su11123237_2764626103`
- **Status:** `completed`
- **Authors:** Ezlika M. Ghazali, Bang Nguyen, Dilip S. Mutum, Su-Fei Yap
- **Year:** 2019
- **Venue:** Sustainability
- **Discipline:** Physical Sciences
- **DOI:** `10.3390/su11123237`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Cross-sectional purposive survey (N=581: 307 Malays, 274 Chinese in Klang Valley, Malaysia) analyzed with Partial Least Squares Structural Equation Modeling (SmartPLS 3.0) and Multi-Group Analysis (Henseler MGA and Permutation tests) extending Value-Belief-Norm theory with social norms.
- **Generated At:** 2026-12-28 22:21:03 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 3 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 3 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Section 4.4; Table 7] (Tables: table_7): Social norms predict every type of pro-environmental behaviour except utility-saving behaviours, in contrast to other constructs in VBN theory.
  > The results suggest that social norms predict each type of PEB, in contrast to other constructs in VBN theory, except for utility-saving behaviours.
- **`C2`** [Section 4.5; Table 9; Section 5.1; Table 10] (Tables: table_9, table_10): Multi-group analysis reveals significant differences between Malay and Chinese ethnic groups for six (Section 4.5) or seven (Section 5.1, Table 10) hypothesized relationships.
  > The results displayed in Table 9 reveal the significant differences between Malay and Chinese ethnic groups for six of the relationships.
- **`C3`** [Abstract; Section 3.3; Section 4.1; Table 3] (Tables: table_3): Sample consists of 581 respondents (307 Malays, 274 Chinese), with more females in both groups (stated as 291 Malay females in Section 4.1 vs 219 in Table 3; Chinese stated as n=278 in Section 3.3).
  > There were more female respondents in both the Malay (291) and Chinese (162) ethnic groups.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_d356f013cda6` | `sample_drift` | `HIGH` | sec:results_2 | max_N=581 | min_analysis_N=274 (-307, -52.8%) | Unexplained sample size drop from 581 (sec:abstract) to 274 (sec:results_2): drop of 307 observations (52.8%) with no nearby exclusion/attrition explanation. (`581 respondents (sec:abstract) -> n = 274 (sec:results_2)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [HIGH] Table 7 assigns impossible '**' (p<0.01) stars to t=1.577 (H10) and t=1.904 (H19a) while omitting stars on t=2.517 (H19) (`tkt_6889c4acfacb`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `statcheck_decision_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Table 7's footnote defines '* p < 0.05, ** p < 0.01', yet multiple rows display impossible significance stars. H10 Full Sample (PN->GP) reports Std. Beta=-0.070, SE=0.045, t=1.577 (p=0.115 two-tailed, p=0.057 one-tailed) yet is labeled '**' (p<0.01). H19 Full Sample (SN->US) reports Std. Beta=0.179, SE=0.071, t=2.517 (p=0.012 two-tailed, p=0.006 one-tailed) with NO significance star—even though the Abstract claims social norms fail to predict utility-saving behaviour. Immediately next to it, H19a Malays (SN->US) reports t=1.904 (p=0.057 two-tailed) marked '**' while simultaneously saying 'Not Supp.'

**Evidence Anchors:**
- **Location:** Abstract (`text`)
> The results suggest that social norms predict each type of PEB, in contrast to other constructs in VBN theory, except for utility-saving behaviours.
- **Location:** Table 7 (p. 16) (`table`)
> H10 PN →GP −0.070 0.045 1.577 ** 0.096 0.006
- **Location:** Table 7 (p. 16) (`table`)
> H19 SN →US 0.179 0.071 2.517 0.037
- **Location:** Table 7 (p. 16) (`table`)
> H19a 0.248 0.130 1.904 ** 0.069 Not Supp.
- **Location:** Table 7 Notes (p. 17) (`footnote`)
> * p < 0.05, ** p < 0.01. Not Supp = Not Supported.

**Math / Logic Trace:**

Using normal approximation (df=580/306):
- H10 Full: |b/se|=1.556, t=1.577 -> p(2t)=0.1148, p(1t)=0.0574 (cannot be ** p<0.01).
- H19 Full: |b/se|=2.521, t=2.517 -> p(2t)=0.0118, p(1t)=0.0059 (significant, yet unstarred).
- H19a Malay: |b/se|=1.908, t=1.904 -> p(2t)=0.0569, p(1t)=0.0285 (marked ** yet labeled Not Supp.).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_p9_t1.py
```
- **Observed Summary:** Confirmed H10 Full (t=1.577, p2=0.115) marked **, H19 Full (t=2.517, p2=0.012) unstarred, and H19a (t=1.904, p2=0.057) marked ** while labeled Not Supp.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Table 7's footnote defines '* p < 0.05, ** p < 0.01', yet multiple rows display impossible significance stars. H10 Full Sample (PN->GP) reports Std. Beta=-0.070, SE=0.045, t=1.577 (p=0.115 two-tailed, p=0.057 one-tailed) yet is labeled '**' (p<0.01). H19 Full Sample (SN->US) reports Std. Beta=0.179, SE=0.071, t=2.517 (p=0.012 two-tailed, p=0.006 one-tailed) with NO significance star—even though the Abstract claims social norms fail to predict utility-saving behaviour. Immediately next to it, H19a Malays (SN->US) reports t=1.904 (p=0.057 two-tailed) marked '**' while simultaneously saying 'Not Supp.'
  - **Anchor (Abstract, `text`):**
    > The results suggest that social norms predict each type of PEB, in contrast to other constructs in VBN theory, except for utility-saving behaviours.
  - **Anchor (Table 7 (p. 16), `table`):**
    > H10 PN →GP −0.070 0.045 1.577 ** 0.096 0.006
  - **Anchor (Table 7 (p. 16), `table`):**
    > H19 SN →US 0.179 0.071 2.517 0.037
  - **Anchor (Table 7 (p. 16), `table`):**
    > H19a 0.248 0.130 1.904 ** 0.069 Not Supp.
  - **Anchor (Table 7 Notes (p. 17), `footnote`):**
    > * p < 0.05, ** p < 0.01. Not Supp = Not Supported.
  - **Verification Command (`analysis`):** `python3 verify_p9_t1.py` (exit `0` — Confirmed H10 Full (t=1.577, p2=0.115) marked **, H19 Full (t=2.517, p2=0.012) unstarred, and H19a (t=1.904, p2=0.057) marked ** while labeled Not Supp.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in Table 7 (p. 16-17): H10 Full reports t=1.577 (p2=0.115, p1=0.057) yet is starred '**', H19 Full reports t=2.517 (p2=0.012, p1=0.006) with no star (contradicting Abstract's claim that social norms do not predict utility-saving behaviour), and H19a reports t=1.904 (p2=0.057) starred '**' yet labeled 'Not Supp.' Confirmed genuine statcheck/star-assignment flaw.
  - **Anchor (Table 7 (p. 16), `table`):**
    > H10 PN →GP −0.070 0.045 1.577 ** 0.096 0.006
  - **Anchor (Table 7 (p. 16), `table`):**
    > H19 SN →US 0.179 0.071 2.517 0.037
  - **Verification Command (`analysis`):** `python3 verify_p9_t1.py` (exit `0` — Confirmed impossible ** stars on H10 (t=1.577) and H19a (t=1.904) and missing star on H19 (t=2.517).)

### [MEDIUM] Table 9 MGA uses unadjusted p<0.10/p>0.90 (0/19 permutation tests <0.05) and text contradicts itself (6 vs 7 differences) (`tkt_2c466dabf735`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `multiple_comparisons`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Table 9 (p. 18), the authors run 19 multi-group comparisons between Malays and Chinese using Henseler's MGA and permutation tests with a significance threshold of '* p < 0.1 or p > 0.9' (a 20% two-sided false-positive rate per test) and no multiple-testing correction. Zero of the 19 permutation tests achieve p < 0.05 (the smallest is H6 at p = 0.053); six fall between 0.053 and 0.099 (H4, H5, H6, H9, H12, H18). Moreover, H13 (PN->SN) passes Henseler MGA (p=0.902, YES) but fails permutation (p=0.109, NO), leading Section 4.5 to report 'six of the relationships' while Section 5.1 and Table 10 report 'seven' differences.

**Evidence Anchors:**
- **Location:** Section 4.5 (`text`)
> The results displayed in Table 9 reveal the significant differences between Malay and Chinese ethnic groups for six of the relationships.
- **Location:** Section 5.1 (`text`)
> They were similar with regards to 12 of the relationships. However, there were differences between the two groups with regards to seven of the hypothesised relationships.
- **Location:** Table 9 (p. 18) (`table`)
> H13 PN →SN 0.354 0.445 0.05 0.05 7.00 8.96 p < 0.001 p < 0.001 (0.275,0.413) (0.377,0.509) −0.091 0.902 0.109 YES/NO
- **Location:** Table 9 Notes (p. 18) (`footnote`)
> * p < 0.1 or p > 0.9, M = Malay, C = Chinese, a = two-tailed, 95% confidence level, b = one-tailed, 90% confidence level.

**Math / Logic Trace:**

Across 19 permutation p-values in Table 9: count(p < 0.05) = 0 (min = 0.053 for H6); count(p < 0.10) = 6 (H4=0.098, H5=0.099, H6=0.053, H9=0.069, H12=0.057, H18=0.055). H13 has permutation p=0.109 (NO) vs Henseler p=0.902 (YES), explaining the 6 (Sec 4.5) vs 7 (Sec 5.1/Table 10) contradiction.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_p9_t2.py
```
- **Observed Summary:** Confirmed 0/19 permutation tests reach p<0.05 (min 0.053), 6/19 reach p<0.10, and H13 drives the 6-vs-7 contradiction.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 9 (p. 18), the authors run 19 multi-group comparisons between Malays and Chinese using Henseler's MGA and permutation tests with a significance threshold of '* p < 0.1 or p > 0.9' (a 20% two-sided false-positive rate per test) and no multiple-testing correction. Zero of the 19 permutation tests achieve p < 0.05 (the smallest is H6 at p = 0.053); six fall between 0.053 and 0.099 (H4, H5, H6, H9, H12, H18). Moreover, H13 (PN->SN) passes Henseler MGA (p=0.902, YES) but fails permutation (p=0.109, NO), leading Section 4.5 to report 'six of the relationships' while Section 5.1 and Table 10 report 'seven' differences.
  - **Anchor (Section 4.5, `text`):**
    > The results displayed in Table 9 reveal the significant differences between Malay and Chinese ethnic groups for six of the relationships.
  - **Anchor (Section 5.1, `text`):**
    > They were similar with regards to 12 of the relationships. However, there were differences between the two groups with regards to seven of the hypothesised relationships.
  - **Anchor (Table 9 (p. 18), `table`):**
    > H13 PN →SN 0.354 0.445 0.05 0.05 7.00 8.96 p < 0.001 p < 0.001 (0.275,0.413) (0.377,0.509) −0.091 0.902 0.109 YES/NO
  - **Anchor (Table 9 Notes (p. 18), `footnote`):**
    > * p < 0.1 or p > 0.9, M = Malay, C = Chinese, a = two-tailed, 95% confidence level, b = one-tailed, 90% confidence level.
  - **Verification Command (`analysis`):** `python3 verify_p9_t2.py` (exit `0` — Confirmed 0/19 permutation tests reach p<0.05 (min 0.053), 6/19 reach p<0.10, and H13 drives the 6-vs-7 contradiction.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in Table 9 (p. 18): 0 of 19 permutation tests reach p<0.05 (smallest is H6 at p=0.053), yet the authors claim ethnic differences using unadjusted p<0.1 or p>0.9 (20% two-sided false-positive rate per test) across 19 hypotheses. H13 (Henseler p=0.902 YES, permutation p=0.109 NO) drives the contradiction between Section 4.5 ('six') and Section 5.1/Table 10 ('seven'). Confirmed genuine major methodological/reporting flaw.
  - **Anchor (Section 4.5, `text`):**
    > The results displayed in Table 9 reveal the significant differences between Malay and Chinese ethnic groups for six of the relationships.
  - **Anchor (Table 9 Notes (p. 18), `footnote`):**
    > * p < 0.1 or p > 0.9, M = Malay, C = Chinese, a = two-tailed, 95% confidence level, b = one-tailed, 90% confidence level.
  - **Verification Command (`analysis`):** `python3 verify_p9_t2.py` (exit `0` — Confirmed 0/19 permutation tests < 0.05 and H13 explains the 6-vs-7 contradiction.)

### [LOW] Sample counts in prose contradict Table 3 (Malay females 291 vs 219; Chinese n=278 vs 274) (`tkt_8a9c397759d7`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Two minor sample-count typos appear in the text relative to Table 3 and the Abstract: Section 4.1 reports 'Malay (291)' female respondents, whereas Table 3 reports 219 (88 male + 219 female = 307); and Section 3.3 reports 'Chinese (n = 278)', which would sum with Malay n=307 to 585 instead of the reported 581 (Table 3 and Abstract give n=274).

**Evidence Anchors:**
- **Location:** Section 4.1 (`text`)
> There were more female respondents in both the Malay (291) and Chinese (162) ethnic groups.
- **Location:** Table 3 (`table`)
> Female 219 (71.3%) 162 (59.1%)
- **Location:** Section 3.3 (`text`)
> Samples for both Malay (n = 307) and Chinese (n = 278) participants were greater than the suggested minimum

**Math / Logic Trace:**

Table 3: Malays 88+219=307 (prose 291 vs 219, diff=72); Chinese 112+162=274 (Sec 3.3 states 278; 307+278=585 != 581).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_p9_t3.py
```
- **Observed Summary:** Confirmed Malay females transposed (291 vs 219) and Chinese n=278 vs 274.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Two minor sample-count typos appear in the text relative to Table 3 and the Abstract: Section 4.1 reports 'Malay (291)' female respondents, whereas Table 3 reports 219 (88 male + 219 female = 307); and Section 3.3 reports 'Chinese (n = 278)', which would sum with Malay n=307 to 585 instead of the reported 581 (Table 3 and Abstract give n=274).
  - **Anchor (Section 4.1, `text`):**
    > There were more female respondents in both the Malay (291) and Chinese (162) ethnic groups.
  - **Anchor (Table 3, `table`):**
    > Female 219 (71.3%) 162 (59.1%)
  - **Anchor (Section 3.3, `text`):**
    > Samples for both Malay (n = 307) and Chinese (n = 278) participants were greater than the suggested minimum
  - **Verification Command (`analysis`):** `python3 verify_p9_t3.py` (exit `0` — Confirmed Malay females transposed (291 vs 219) and Chinese n=278 vs 274.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 3: Section 4.1 transposes Malay female count (291 vs 219) and Section 3.3 misstates Chinese n=278 vs 274 (307+278=585 vs 581). Confirmed genuine minor reporting errors.
  - **Anchor (Section 4.1, `text`):**
    > There were more female respondents in both the Malay (291) and Chinese (162) ethnic groups.
  - **Anchor (Table 3, `table`):**
    > Female 219 (71.3%) 162 (59.1%)
  - **Verification Command (`analysis`):** `python3 verify_p9_t3.py` (exit `0` — Confirmed 291 vs 219 and 278 vs 274.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
