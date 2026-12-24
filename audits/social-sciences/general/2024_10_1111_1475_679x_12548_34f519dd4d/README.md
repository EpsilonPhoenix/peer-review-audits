# Audit Report: The Effects of Mandatory ESG Disclosure Around the World

## Executive Summary

- **Paper ID:** `10_1111_1475_679x_12548_34f519dd4d`
- **Status:** `completed`
- **Authors:** Philipp Krueger, Zacharias Sautner, Dragon Yongjun Tang, Rui Zhong
- **Year:** 2024
- **Venue:** Journal of Accounting Research
- **Discipline:** Social Sciences
- **DOI:** `10.1111/1475-679x.12548`
- **Paper Type:** `quasi_experimental`
- **Identification Strategy:** Staggered difference-in-differences around country-level mandatory ESG disclosure mandates (firm and industry-by-year fixed effects)
- **Generated At:** 2026-12-24 00:02:44 UTC

### Models & Submissions

- **`extractor`:** `iceman-contributor`
- **`reviewer`:** `iceman-contributor`
- **`meta_reviewer`:** `iceman-contributor`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 0 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 0 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Section 4.1 (Baseline Regressions: Average Treatment Effects); Table 3] (Tables: Table 3): Mandatory ESG disclosure mandates increase firm-level stock liquidity on average, as reflected in lower bid-ask spreads, lower Amihud illiquidity, fewer zero-return days, and a lower aggregate illiquidity factor.
  > We document a positive effect of ESG disclosure mandates
on firm-level stock liquidity.
- **`C2`** [Section 4.3 (Disclosure Implementation Mechanisms); Table 5] (Tables: Table 5): Liquidity benefits of mandatory ESG disclosure are larger when mandates are implemented by government institutions rather than stock exchanges, and when they require full compliance rather than comply-or-explain.
  > In line with these predictions, ESG disclosure mandates improve liquidity almost three times
more strongly when implemented by governments rather than stock exchanges. Moreover, the
liquidity improvements are around 50% stronger in countries where firms cannot evade full
compliance through a comply-or-explain option.
- **`C3`** [Section 4.4 (Formal and Informal Institutions); Table 6] (Tables: Table 6): The liquidity benefits of ESG disclosure mandates are stronger in countries with stricter informal institutions (social and environmental norms), with weaker evidence for formal enforcement mechanisms.
  > We document that stricter informal enforcement increases the liquidity benefits of ESG
disclosure mandates, while there is weaker evidence for formal enforcement mechanisms.
- **`C4`** [Section 4.5 (Voluntary Firm Disclosures and PRI Ownership); Table 7] (Tables: Table 7): Liquidity improvements from mandatory ESG disclosure are weaker for firms with stronger voluntary ESG/earnings disclosure and stronger for firms with higher ESG information demand proxied by PRI institutional ownership (post-2010).
  > Overall, we conclude that liquidity improvements from mandatory ESG disclosure are weaker
if treated firms voluntarily released sustainability reports prior to the disclosure rules.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_f83a2c682b1f` | `sample_drift` | `HIGH` | sec:3_5_1_voluntary_firm_disclosures_we_create_firm_ | max_N=17680 | min_analysis_N=9000 (-8680, -49.1%) | Unexplained sample size drop from 17680 (sec:methods) to 9000 (sec:3_5_1_voluntary_firm_disclosures_we_create_firm_): drop of 8680 observations (49.1%) with no nearby exclusion/attrition explanation. (`17,680 firms (sec:methods) -> 9,000 firms (sec:3_5_1_voluntary_firm_disclosures_we_create_firm_)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
