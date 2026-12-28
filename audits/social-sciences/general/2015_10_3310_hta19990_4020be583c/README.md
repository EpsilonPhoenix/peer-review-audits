# Audit Report: Behaviour change techniques: the development and evaluation of a taxonomic method for reporting and describing behaviour change interventions (a suite of five studies involving consensus methods, randomised controlled trials and analysis of qualitative data)

## Executive Summary

- **Paper ID:** `10_3310_hta19990_4020be583c`
- **Status:** `completed`
- **Authors:** Susan Michie, Caroline E Wood, Marie Johnston, Charles Abraham, Jill J. Francis, Wendy Hardeman
- **Year:** 2015
- **Venue:** Health Technology Assessment
- **Discipline:** Social Sciences
- **DOI:** `10.3310/hta19990`
- **PMCID:** `PMC4781650`
- **Paper Type:** `methodological`
- **Identification Strategy:** Multi-study HTA monograph (suite of five studies: consensus methods, Delphi, open-sort grouping, coder training evaluation with pre/post t-tests and correlations, RCTs, and qualitative evaluation) developing and validating the 93-item Behaviour Change Technique Taxonomy (BCTTv1).
- **Generated At:** 2026-12-28 22:17:19 UTC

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
| Deterministic Forensics Flags | 12 |
| Flags by Severity | critical: 3, high: 2, medium: 7 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract]: The monograph develops and evaluates a taxonomic method (BCTTv1) for specifying behaviour change interventions in terms of component BCTs across five studies.
  > Behaviour change techniques: the development and evaluation of a taxonomic method for reporting and describing behaviour change interventions (a suite of five studies involving consensus methods, randomised controlled trials and analysis of qualitative data)
- **`C2`** [Study 4 / sec:3_1_social_support_unspecified]: In the coder training evaluation, trainee agreement with expert consensus increased from mean PABAK = 0.39 (SD 0.29) before training to 0.50 (SD 0.28) after training, reported as t(108) = 3.26; p < 0.0001.
  > overall, trainee agreement with expert consensus increased, t(108) = 3.26; p < 0.0001 (before training: mean PABAK = 0.39, SD = 0.29; after training: mean PABAK = 0.50, SD = 0.28).
- **`C3`** [Study 4 / sec:3_1_social_support_unspecified]: Across the 17 BCTs assessed, the number of high confidence ratings ('++') assigned by trainees increased, reported as t(16) = -3.40; p < 0.001.
  > Across the 17 BCTs assessed, the number of high confidence ratings increased, t(16) = –3.40; p < 0.001.
- **`C4`** [sec:10_1_material_incentive_behaviour_2]: In evaluating trained coders' confidence versus intercoder reliability, mean PABAK scores tended to be negatively correlated with confidence, reported as r(78) = -0.37; p = 0.07 (two tailed).
  > Perhaps surprisingly, mean PABAK scores were not positively correlated with confidence, but rather tended to be negatively correlated, r(78) = –0.37; p = 0.07 (two tailed).
- **`C5`** [sec:16_2_imaginary_reward]: The pattern of mean PABAK scores at time 1 and time 2 did not significantly change, reported as t(15) = -0.05; p = 0.97.
  > The pattern of mean PABAK scores at time 1 and time 2 did not significantly change, t(15) = –0.05; p = 0.97.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_1e6c1eead9b7` | `prompt_injection` | `CRITICAL` | pdf:page_49 | — | — | Concealed PDF text containing reviewer/prompt keywords detected (white_text) (`Domain label and associated BCTs Mean confidence rating Associated probability 95% confidence intervals ICC ( p < 0.005) Lower Upper`) |
| `flg_541c14a0360a` | `prompt_injection` | `CRITICAL` | pdf:page_48 | — | — | Concealed PDF text containing reviewer/prompt keywords detected (white_text) (`Domain label and associated BCTs Mean confidence rating Associated probability 95% confidence intervals ICC ( p < 0.005) Lower Upper`) |
| `flg_c6affd5ad5a1` | `prompt_injection` | `CRITICAL` | pdf:page_47 | — | — | Concealed PDF text containing reviewer/prompt keywords detected (white_text) (`Domain label and associated BCTs Mean confidence rating Associated probability 95% confidence intervals ICC ( p < 0.005) Lower Upper`) |
| `flg_e4369f71b132` | `sample_drift` | `HIGH` | sec:3_1_social_support_unspecified | max_N=190 | min_analysis_N=13 (-177, -93.2%) | Unexplained sample size drop from 190 (sec:abstract_2) to 13 (sec:3_1_social_support_unspecified): drop of 177 observations (93.2%) with no nearby exclusion/attrition explanation. (`n = 190 (sec:abstract_2) -> t(11) = (sec:3_1_social_support_unspecified)`) |
| `flg_f81ac4218c50` | `statcheck` | `HIGH` | sec:10_1_material_incentive_behaviour_2 | p = 0.07 | p=0.0007 | Gross decision error (falsely_nonsignificant) at alpha=0.05: 'r(78) = –0.37; p = 0.07' recomputes to two-tailed p = 0.0007. |
| `flg_a5c6c23ea318` | `statcheck` | `MEDIUM` | sec:3_1_social_support_unspecified | p < 0.0001 | p=0.0015 | Statistical p-value inconsistency in 't(108) = 3.26; p < 0.0001': recomputes to two-tailed p = 0.0015. |
| `flg_beeb7cd8baa4` | `statcheck` | `MEDIUM` | sec:3_1_social_support_unspecified | p < 0.001 | p=0.0037 | Statistical p-value inconsistency in 't(16) = –3.40; p < 0.001': recomputes to two-tailed p = 0.0037. |
| `flg_c1d57edb6017` | `statcheck` | `MEDIUM` | sec:16_2_imaginary_reward | p = 0.97 | p=0.9608 | Statistical p-value inconsistency in 't(15) = –0.05; p = 0.97': recomputes to two-tailed p = 0.9608. |
| `flg_1c2e2e4ce915` | `table_math` | `MEDIUM` | table:table_60 | expected 100% | 719.00% | Percentage column 'Top 10%' in table_60 sums to 719.00% instead of 100% (tolerance ±4.50%). (`Column 'Top 10%' percentages (9 rows)`) |
| `flg_6a77439e04e7` | `table_math` | `MEDIUM` | table:table_61 | expected 100% | 646.00% | Percentage column 'Top 10%' in table_61 sums to 646.00% instead of 100% (tolerance ±4.00%). (`Column 'Top 10%' percentages (8 rows)`) |
| `flg_cf280f7caceb` | `table_math` | `MEDIUM` | table:table_60 | expected 100% | 603.00% | Percentage column 'Your Practice' in table_60 sums to 603.00% instead of 100% (tolerance ±4.50%). (`Column 'Your Practice' percentages (9 rows)`) |
| `flg_cfdadc48ac39` | `table_math` | `MEDIUM` | table:table_61 | expected 100% | 494.00% | Percentage column 'Your Practice' in table_61 sums to 494.00% instead of 100% (tolerance ±4.00%). (`Column 'Your Practice' percentages (8 rows)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [HIGH] Gross decision error (falsely nonsignificant): r(78) = -0.37 reported as p = 0.07 (two-tailed) vs actual p = 0.00073 (`tkt_2584e929e28d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `statcheck_decision_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The monograph reports that mean PABAK reliability tended to be negatively correlated with trained coders' confidence, citing 'r(78) = –0.37; p = 0.07 (two tailed)'. Recomputing from r = -0.37 and df = 78 gives t = -3.5174 and two-tailed p = 0.000730—nearly 96 times smaller than 0.07 and highly significant at alpha = 0.05 and 0.001.

**Evidence Anchors:**
- **Location:** sec:10_1_material_incentive_behaviour_2 (`text`, file `parsed/paper.md`)
> Perhaps surprisingly, mean PABAK scores were not positively correlated with confidence, but rather tended to be negatively correlated, r(78) = –0.37; p = 0.07 (two tailed).

**Math / Logic Trace:**

t = r * sqrt(df / (1 - r^2)) = -0.37 * sqrt(78 / (1 - 0.1369)) = -3.5174. Two-tailed p = 2 * P(T_78 >= 3.5174) = 0.000730 (one-tailed p = 0.000365). Reported p = 0.07 (two-tailed) is a gross decision error (falsely nonsignificant at alpha=0.05, ratio 95.9x).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The monograph reports that mean PABAK reliability tended to be negatively correlated with trained coders' confidence, citing 'r(78) = –0.37; p = 0.07 (two tailed)'. Recomputing from r = -0.37 and df = 78 gives t = -3.5174 and two-tailed p = 0.000730—nearly 96 times smaller than 0.07 and highly significant at alpha = 0.05 and 0.001.
  - **Anchor (sec:10_1_material_incentive_behaviour_2, `text`, `parsed/paper.md`):**
    > Perhaps surprisingly, mean PABAK scores were not positively correlated with confidence, but rather tended to be negatively correlated, r(78) = –0.37; p = 0.07 (two tailed).
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in scipy: r(78) = -0.37 gives t = -3.5174 and exact two-tailed p = 0.000730 (one-tailed p = 0.000365). Reporting 'p = 0.07 (two tailed)' is a gross decision error (95.9x too large; falsely nonsignificant at alpha = 0.05).

### [MEDIUM] p-value inconsistency: t(108) = 3.26 reported as p < 0.0001 vs computed two-tailed p = 0.00149 (`tkt_9811aabca3f5`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `statcheck_decision_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In evaluating coder training, the text states trainee agreement with expert consensus increased with 't(108) = 3.26; p < 0.0001'. For t(108) = 3.26, the exact two-tailed p-value is 0.001491 (and even one-tailed is 0.000745), neither of which satisfies p < 0.0001. The result remains significant at alpha = 0.05.

**Evidence Anchors:**
- **Location:** Study 4 / sec:3_1_social_support_unspecified (`text`, file `parsed/paper.md`)
> overall, trainee agreement with expert consensus increased, t(108) = 3.26; p < 0.0001 (before training: mean PABAK = 0.39, SD = 0.29; after training: mean PABAK = 0.50, SD = 0.28).

**Math / Logic Trace:**

t(108) = 3.26 -> two-tailed p = 0.001491 (one-tailed p = 0.000745), both > 0.0001.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In evaluating coder training, the text states trainee agreement with expert consensus increased with 't(108) = 3.26; p < 0.0001'. For t(108) = 3.26, the exact two-tailed p-value is 0.001491 (and even one-tailed is 0.000745), neither of which satisfies p < 0.0001. The result remains significant at alpha = 0.05.
  - **Anchor (Study 4 / sec:3_1_social_support_unspecified, `text`, `parsed/paper.md`):**
    > overall, trainee agreement with expert consensus increased, t(108) = 3.26; p < 0.0001 (before training: mean PABAK = 0.39, SD = 0.29; after training: mean PABAK = 0.50, SD = 0.28).
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in scipy: t(108) = 3.26 gives two-tailed p = 0.001491 (one-tailed p = 0.000745). Neither satisfies reported p < 0.0001; significance at alpha = 0.05 is unchanged.

### [MEDIUM] p-value inconsistency: t(16) = -3.40 reported as p < 0.001 vs computed two-tailed p = 0.00366 (`tkt_bf3e8daf00b0`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `statcheck_decision_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The monograph reports that across 17 BCTs assessed, high-confidence ratings increased with 't(16) = –3.40; p < 0.001'. For t(16) = -3.40, the exact two-tailed p-value is 0.003660 (and one-tailed p = 0.001830), neither of which satisfies p < 0.001. The result remains significant at alpha = 0.05.

**Evidence Anchors:**
- **Location:** Study 4 / sec:3_1_social_support_unspecified (`text`, file `parsed/paper.md`)
> Across the 17 BCTs assessed, the number of high confidence ratings increased, t(16) = –3.40; p < 0.001.

**Math / Logic Trace:**

t(16) = -3.40 -> two-tailed p = 0.003660 (one-tailed p = 0.001830), both > 0.001.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The monograph reports that across 17 BCTs assessed, high-confidence ratings increased with 't(16) = –3.40; p < 0.001'. For t(16) = -3.40, the exact two-tailed p-value is 0.003660 (and one-tailed p = 0.001830), neither of which satisfies p < 0.001. The result remains significant at alpha = 0.05.
  - **Anchor (Study 4 / sec:3_1_social_support_unspecified, `text`, `parsed/paper.md`):**
    > Across the 17 BCTs assessed, the number of high confidence ratings increased, t(16) = –3.40; p < 0.001.
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in scipy: t(16) = -3.40 gives two-tailed p = 0.003660 (one-tailed p = 0.001830). Neither satisfies reported p < 0.001; significance at alpha = 0.05 is unchanged.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
