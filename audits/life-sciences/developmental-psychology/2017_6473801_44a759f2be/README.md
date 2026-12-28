# Audit Report: 6473801

## Executive Summary

- **Paper ID:** `6473801_44a759f2be`
- **Status:** `completed`
- **Authors:** Laurence D. Steinberg, Grace Icenogle, Elizabeth P. Shulman, Kaitlyn Breiner, Jason M. Chein, Dario Bacchini, Lei Chang, Nandita Chaudhary, Laura Di Giunta, Kenneth A. Dodge, Kostas A. Fanti, Jennifer E. Lansford, Patrick S. Malone, Paul Odhiambo Oburu, Concetta Pastorelli, Ann T. Skinner, Emma Sorbring, Sombat Tapanya, Liliana María Uribe Tirado, Liane Peña Alampay, Suha M. Al‐Hassan, Hanan M. S. Takash
- **Year:** 2017
- **Venue:** Developmental Science
- **Discipline:** Life Sciences
- **DOI:** `10.1111/desc.12532`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Cross-sectional multinational study (N=5,105, ages 10-30, 11 countries) using FIML and bootstrapped SEs/CIs (3,000 resamples) in Mplus 7.31 with quadratic age regressions controlling for parent education and WASI IQ.
- **Generated At:** 2026-12-28 22:17:07 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 0 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 0 |
| Deterministic Forensics Flags | 9 |
| Flags by Severity | high: 9 |

### Extracted Load-Bearing Claims

- **`C1`** [sec:procedures & Table 1] (Tables: table_1): After excluding 172 unusable assessments (3.18%), the final analytic sample comprises 5,105 participants (2,578 females, M age = 17.08, SD = 5.92) across 11 countries and 7 age groups.
  > A small number of assessments (3.2%, N=172) were rated as unusable (e.g., the participant did not appear to understand the questions or tasks, did not pay attention to instructions, or was obviously disengaged); these cases were dropped from the sample. After accounting for unusable assessments and missing data on certain key variables (see the subsequent discussion of “missingness”), the final sample comprised 5,105 participants (2,578 females, M age = 17.08, SD = 5.92) (see Table 1).
- **`C2`** [Results & Table 4] (Tables: table_4): Across the full sample, the sensation-seeking composite follows an inverted-U trajectory (b_age = 0.35, SE = 0.15, p = .02; b_age^2 = -0.19, SE = 0.03, p < .001), peaking around age 19 and declining significantly from ages 20-30 (b = -2.00, SE = 0.47, p < .001).
  > As expected, the age pattern of the sensation-seeking composite within the whole sample followed an inverted-U pattern (bage = 0.35, SE = 0.15, p = .02; bage2 = −0.19, SE = 0.03 p < .001), increasing across adolescence, peaking around age 19, and subsequently declining into adulthood (see Table 4).
- **`C3`** [Abstract, Results & Table 4] (Tables: table_4): Across the full sample, the self-regulation composite increases steadily from preadolescence into young adulthood (b_age = 2.60, SE = 0.15, p < .001; b_age^2 = -0.20, SE = 0.03, p < .001), plateauing between ages 23 and 26 with a non-significant slope for ages 25-30 (b = -0.77, SE = 1.40, p = .59).
  > whereas self-regulation increased steadily from preadolescence into young adulthood, reaching a plateau between ages 23 and 26.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_e43c46a72556` | `sample_drift` | `HIGH` | sec:procedures | max_N=5105 | min_analysis_N=172 (-4933, -96.6%) | Unexplained sample size drop from 5105 (sec:procedures) to 172 (sec:procedures): drop of 4933 observations (96.6%) with no nearby exclusion/attrition explanation. (`5,105 participants (sec:procedures) -> N=172 (sec:procedures)`) |
| `flg_04e52eca95c1` | `table_math` | `HIGH` | table:table_1 | 1161 | 1052 | Column total mismatch in table_1 [109]: reported total is 1161, but constituent rows sum to 1052 (tolerance ±0.5). (`Total [109]: 1161`) |
| `flg_1269448de920` | `table_math` | `HIGH` | table:table_1 | 661 | 602 | Column total mismatch in table_1 [59]: reported total is 661, but constituent rows sum to 602 (tolerance ±0.5). (`Total [59]: 661`) |
| `flg_23c04ab9bb76` | `table_math` | `HIGH` | table:table_1 | 646 | 586 | Column total mismatch in table_1 [60]: reported total is 646, but constituent rows sum to 586 (tolerance ±0.5). (`Total [60]: 646`) |
| `flg_29b4c98f5e4c` | `table_math` | `HIGH` | table:table_1 | 5105 | 4617 | Column total mismatch in table_1 [488]: reported total is 5105, but constituent rows sum to 4617 (tolerance ±0.5). (`Total [488]: 5105`) |
| `flg_5604843d693c` | `table_math` | `HIGH` | table:table_1 | 615 | 555 | Column total mismatch in table_1 [60]: reported total is 615, but constituent rows sum to 555 (tolerance ±0.5). (`Total [60]: 615`) |
| `flg_ce79c9c8d2e6` | `table_math` | `HIGH` | table:table_1 | 677 | 616 | Column total mismatch in table_1 [61]: reported total is 677, but constituent rows sum to 616 (tolerance ±0.5). (`Total [61]: 677`) |
| `flg_ead9330c4f0f` | `table_math` | `HIGH` | table:table_1 | 647 | 587 | Column total mismatch in table_1 [60]: reported total is 647, but constituent rows sum to 587 (tolerance ±0.5). (`Total [60]: 647`) |
| `flg_f74df694775b` | `table_math` | `HIGH` | table:table_1 | 698 | 619 | Column total mismatch in table_1 [79]: reported total is 698, but constituent rows sum to 619 (tolerance ±0.5). (`Total [79]: 698`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
