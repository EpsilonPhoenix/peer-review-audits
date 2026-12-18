# Audit Report: Social Capital, Trust, and Firm Performance: The Value of Corporate Social Responsibility during the Financial Crisis

## Executive Summary

- **Paper ID:** `10_1111_jofi_12505_f61a022444`
- **Status:** `in_review`
- **Authors:** Karl V. Lins, Henri Servaes, Ane Miren Tamayo
- **Year:** 2017
- **Venue:** The Journal of Finance
- **Discipline:** Social Sciences
- **DOI:** `10.1111/jofi.12505`
- **Paper Type:** `quasi_experimental`
- **Identification Strategy:** Natural-experiment continuous-treatment difference-in-differences around the 2008-2009 trust shock: pre-crisis year-end 2006 CSR interacted with Crisis (Aug 2008-Mar 2009) and Post-crisis dummies, with firm and time fixed effects and clustered standard errors, supplemented by cross-sectional crisis-return regressions controlling for four-factor loadings, two-digit SIC industry dummies, and pre-crisis firm characteristics/governance. CSR levels themselves are not exogenously assigned (authors note this limitation); identification rests on the unexpected crisis/trust shock interacting with pre-determined CSR.
- **Generated At:** 2026-12-18 00:25:59 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 5 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 3 |
| Total Tickets | 8 |
| Deterministic Forensics Flags | 9 |
| Flags by Severity | high: 7, medium: 2 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Section III.A Baseline results; Table II] (Tables: table_6, table_7, table_8): Firms entering the 2008-2009 crisis with high CSR (social capital) earned crisis stock returns about four to seven percentage points higher than low-CSR firms, robust to financial-health, firm-characteristic and governance controls.
  > During the 2008-2009 financial crisis, firms with high social capital, measured as corporate social responsibility (CSR) intensity, had stock returns that were four to seven percentage points higher than firms with low social capital.
- **`C2`** [Section III.C Comparing returns inside and outside of the crisis period; Table IV Panel A] (Tables: table_10): In firm-fixed-effects panel models, the CSR premium is concentrated in the crisis period (Aug 2008-Mar 2009) and is not present before/after: CSR x Crisis is positive and significant monthly, while CSR x Post-crisis is insignificant.
  > These results indicate that the excess returns earned by high-CSR firms are limited to the crisis period, consistent with our suggestion that social capital created through CSR pays off when trust in the economy unexpectedly declines.
- **`C3`** [Section IV The effect of CSR investments on operating performance and capital raising; Table VI] (Tables: table_15, table_16, table_17): High-CSR firms also had better real outcomes during the crisis - higher profitability, gross margins, sales growth and sales per employee, and raised more debt (but not more equity) - consistent with customer/employee/investor support channels, with some effects persisting post-crisis at attenuated levels.
  > High-CSR firms also experienced higher profitability, growth, and sales per employee relative to low-CSR firms, and they raised more debt.
- **`C4`** [Section III.B Excess returns during Enron/Worldcom and III.D shock to credit supply; Tables III and IV Panel B] (Tables: table_9, table_11): The CSR-return relation is specific to trust shocks rather than a generic credit-supply shock: it reappears around the Enron/WorldCom fraud crisis (using a positive-CSR dummy) but is absent in the July 2007-July 2008 credit-supply shock period, while the 2008-2009 crisis interaction remains significant.
  > We find no significant relation between CSR and stock returns during this earlier period of the crisis.
- **`C5`** [Section III.E-F Regional trust and Elements of CSR; Table IV Panels C-D] (Tables: table_12, table_13): The crisis CSR premium is larger in high-trust regions (2006 General Social Survey) than low-trust regions, and both internal-stakeholder (employees/diversity) and external-stakeholder (community/human rights/environment) CSR components are significant during the crisis.
  > increasing CSR by one standard deviation is associated with monthly excess returns of 1.05% in high-trust regions, but only 59 basis points in low-trust regions.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_3b7dceb65f62` | `sample_drift` | `HIGH` | table:table_9 | max_N=134194 | min_analysis_N=412 (-133782, -99.7%) | Unexplained sample size drop from 134194 (table:table_14) to 412 (table:table_9): drop of 133782 observations (99.7%) with no nearby exclusion/attrition explanation. (`N [CSR2008] = 134,194 (table:table_14) -> N [Raw return] = 412 (table:table_9)`) |
| `flg_2aae29853956` | `table_math` | `HIGH` | table:table_7 | coef=-0.113, se=0.046, stars='***' | \|t\|=2.46, p=0.0140 | Regression cell mismatch in table_7 (Long-term debt, Raw return): coef=-0.113, se=0.046 implies \|t\|=2.46 (p=0.0140), inconsistent with reported stars '***' (econ: overclaimed_stars (p_min=0.0126 > 0.01); psych: overclaimed_stars (p_min=0.0126 > 0.001)). (`Long-term debt [Raw return]: -0.113*** / (0.046)`) |
| `flg_46d19a0e13c4` | `table_math` | `HIGH` | table:table_13 | coef=0.0057, se=0.0040, stars='*' | \|t\|=1.43, p=0.1542 | Regression cell mismatch in table_13 (Ext. Stakeholder CSR * Post-crisis, Raw return): coef=0.0057, se=0.0040 implies \|t\|=1.43 (p=0.1542), inconsistent with reported stars '*' (econ: overclaimed_stars (p_min=0.1455 > 0.1); psych: overclaimed_stars (p_min=0.1455 > 0.05)). (`Ext. Stakeholder CSR * Post-crisis [Raw return]: 0.0057* / (0.0040)`) |
| `flg_4c8b01f829e1` | `table_math` | `HIGH` | table:table_13 | coef=0.0049, se=0.0029, stars='**' | \|t\|=1.69, p=0.0911 | Regression cell mismatch in table_13 (Int. Stakeholder CSR * Post-crisis, Abnormal return): coef=0.0049, se=0.0029 implies \|t\|=1.69 (p=0.0911), inconsistent with reported stars '**' (econ: overclaimed_stars (p_min=0.0824 > 0.05); psych: overclaimed_stars (p_min=0.0824 > 0.01)). (`Int. Stakeholder CSR * Post-crisis [Abnormal return]: 0.0049** / (0.0029)`) |
| `flg_7e81d92e3c4f` | `table_math` | `HIGH` | table:table_15 | coef=19.586, se=10.125, stars='**' | \|t\|=1.93, p=0.0531 | Regression cell mismatch in table_15 (CSR * Post-crisis, Sales per employee): coef=19.586, se=10.125 implies \|t\|=1.93 (p=0.0531), inconsistent with reported stars '**' (econ: overclaimed_stars (p_min=0.0530 > 0.05); psych: overclaimed_stars (p_min=0.0530 > 0.01)). (`CSR * Post-crisis [Sales per employee]: 19.586** (10.125)`) |
| `flg_8e2580d5ae94` | `table_math` | `HIGH` | table:table_6 | coef=-0.112, se=0.046, stars='***' | \|t\|=2.43, p=0.0149 | Regression cell mismatch in table_6 (Long-term debt, Raw return): coef=-0.112, se=0.046 implies \|t\|=2.43 (p=0.0149), inconsistent with reported stars '***' (econ: overclaimed_stars (p_min=0.0134 > 0.01); psych: overclaimed_stars (p_min=0.0134 > 0.001)). (`Long-term debt [Raw return]: -0.112*** / (0.046)`) |
| `flg_c5a98e3988f4` | `table_math` | `HIGH` | table:table_6 | coef=-0.588, se=0.260, stars='***' | \|t\|=2.26, p=0.0237 | Regression cell mismatch in table_6 (Constant, Raw return): coef=-0.588, se=0.260 implies \|t\|=2.26 (p=0.0237), inconsistent with reported stars '***' (econ: overclaimed_stars (p_min=0.0233 > 0.01); psych: overclaimed_stars (p_min=0.0233 > 0.001)). (`Constant [Raw return]: -0.588*** / (0.260)`) |
| `flg_5ff4cd2a1fb8` | `table_math` | `MEDIUM` | table:table_7 | coef=-0.288, se=0.044, stars='none' | \|t\|=6.55, p=0.0000 | Regression cell mismatch in table_7 (Momentum, Abnormal): coef=-0.288, se=0.044 implies \|t\|=6.55 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Momentum [Abnormal]: -0.288 / (0.044)`) |
| `flg_7cde0b6a4122` | `table_math` | `MEDIUM` | table:table_6 | coef=-0.285, se=0.044, stars='none' | \|t\|=6.48, p=0.0000 | Regression cell mismatch in table_6 (Momentum, Abnormal): coef=-0.285, se=0.044 implies \|t\|=6.48 (p=0.0000), inconsistent with reported stars 'none' (econ: missing_stars (p_max=0.0000 < 0.1); psych: missing_stars (p_max=0.0000 < 0.05)). (`Momentum [Abnormal]: -0.285 / (0.044)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 5)

### [HIGH] Regional-trust difference described as substantial despite a non-significant abnormal-return test (`tkt_cbca1b937936`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section III.E concludes that CSR paid off more in high-trust regions and describes the abnormal-return gap as substantial, but the direct high-minus-low test in Table IV Panel C gives p = 0.06 for raw returns (only marginal) and p = 0.64 for abnormal returns (no evidence of a difference). The abnormal-return difference is 0.0041 per unit of CSR, about 0.16 percentage points per month for a one-standard-deviation CSR increase, and is statistically indistinguishable from zero. This weakens the regional-trust channel claim: half of the headline evidence is null and the other half is borderline. It does not by itself overturn the main crisis-period CSR premium in Table IV Panel A, whose crisis coefficient is strongly significant and whose post-crisis coefficient is insignificant.

**Evidence Anchors:**
- **Location:** Section III.E Regional trust and the relation between CSR and returns (`text`, file `parsed/paper.md`)
> depending on whether the firm is headquartered in a high- or low-trust region. The results indicate that crisisperiod returns are more affected by CSR in high-trust regions compared to low-trust regions. For raw returns,
- **Location:** Section III.E Regional trust and the relation between CSR and returns (`text`, file `parsed/paper.md`)
> level. For abnormal returns, there is also a substantial difference between the two sets of regions although it is of
- **Location:** Table IV Panel C (`table`, file `parsed/paper.md`)
> | CSR * Crisis * (High – Low Trust) | 0.0121 | 0.0041 |
- **Location:** Table IV Panel C (`table`, file `parsed/paper.md`)
> | (p-value) | (0.06) | (0.64) |

**Math / Logic Trace:**

High-minus-low crisis difference: raw 0.0275-0.0154=0.0121 with reported p=0.06 (significant only at the 10% level, not at 5%); abnormal 0.0171-0.0130=0.0041 with reported p=0.64 (distinguishable from zero at neither 5% nor 10%). The abnormal point difference times one standard deviation of CSR (0.381) is only 0.0041*0.381=0.0016, about 0.16 percentage points per month, and its test is decisively non-significant. That both regional coefficients are individually significant does not test whether they differ from each other; the direct difference test in the table is the relevant evidence, and it is marginal for raw returns and null for abnormal returns.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section III.E concludes that CSR paid off more in high-trust regions and describes the abnormal-return gap as substantial, but the direct high-minus-low test in Table IV Panel C gives p = 0.06 for raw returns (only marginal) and p = 0.64 for abnormal returns (no evidence of a difference). The abnormal-return difference is 0.0041 per unit of CSR, about 0.16 percentage points per month for a one-standard-deviation CSR increase, and is statistically indistinguishable from zero. This weakens the regional-trust channel claim: half of the headline evidence is null and the other half is borderline. It does not by itself overturn the main crisis-period CSR premium in Table IV Panel A, whose crisis coefficient is strongly significant and whose post-crisis coefficient is insignificant.
  - **Anchor (Section III.E Regional trust and the relation between CSR and returns, `text`, `parsed/paper.md`):**
    > depending on whether the firm is headquartered in a high- or low-trust region. The results indicate that crisisperiod returns are more affected by CSR in high-trust regions compared to low-trust regions. For raw returns,
  - **Anchor (Section III.E Regional trust and the relation between CSR and returns, `text`, `parsed/paper.md`):**
    > level. For abnormal returns, there is also a substantial difference between the two sets of regions although it is of
  - **Anchor (Table IV Panel C, `table`, `parsed/paper.md`):**
    > | CSR * Crisis * (High – Low Trust) | 0.0121 | 0.0041 |
  - **Anchor (Table IV Panel C, `table`, `parsed/paper.md`):**
    > | (p-value) | (0.06) | (0.64) |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed after checking Section III.E in full, the two caveats that follow the Panel C discussion, and the Conclusion. The authors transparently report the raw-return high-minus-low difference as significant only at the 6% level, but then describe the abnormal-return gap as a 'substantial difference' and conclude that the evidence supports the trust channel; the Conclusion repeats without qualification that excess returns were higher in more trusting regions. Table IV Panel C's direct difference test gives raw 0.0121 (p=0.06, not significant at 5%) and abnormal 0.0041 (p=0.64), i.e. about 0.16 percentage points per month per standard deviation of CSR, statistically indistinguishable from zero. That both regional crisis coefficients are individually significant does not test their equality. The stated caveats (trust in people versus trust in firms; stability of regional trust) do not address the insignificant abnormal-return difference. This weakens claim C5's regional-trust channel but does not overturn the main Panel A crisis premium.
  - **Anchor (Section III.E Regional trust and the relation between CSR and returns, `text`, `parsed/paper.md`):**
    > depending on whether the firm is headquartered in a high- or low-trust region. The results indicate that crisisperiod returns are more affected by CSR in high-trust regions compared to low-trust regions. For raw returns,
  - **Anchor (Section III.E Regional trust and the relation between CSR and returns, `text`, `parsed/paper.md`):**
    > level. For abnormal returns, there is also a substantial difference between the two sets of regions although it is of
  - **Anchor (Table IV Panel C, `table`, `parsed/paper.md`):**
    > | CSR * Crisis * (High – Low Trust) | 0.0121 | 0.0041 |
  - **Anchor (Table IV Panel C, `table`, `parsed/paper.md`):**
    > | (p-value) | (0.06) | (0.64) |
  - **Anchor (Conclusion, `text`, `parsed/paper.md`):**
    > find that the excess returns are higher for firms headquartered in regions where individuals are more trusting.

### [MEDIUM] Table VI post-crisis sales-per-employee stars overstate 5% significance (`tkt_ae36e5599cfb`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `statcheck_decision_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Table VI column (v), the sales-per-employee result for the post-crisis period is reported as 19.586 with two stars, which in this table means it is significant at the 5% level. Dividing the estimate by its standard error (19.586 / 10.125) gives a t-value of 1.93 and a two-sided p-value of 0.053, so it clears only the 10% level (one star), not the 5% level. The gap cannot be explained by rounding of the reported numbers. The crisis-period sales-per-employee result in the same column is correctly marked and is not affected, so the main crisis finding stands; only the strength of evidence for post-crisis persistence of this one outcome is overstated.

**Evidence Anchors:**
- **Location:** Table VI, column (v) Sales per employee, CSR * Post-crisis row (`table`, file `parsed/paper.md`)
> | CSR * Post-crisis | 0.282** (0.117) | 1.256*** (0.442) | 1.285*** (0.398) | 0.635 (1.815) | 19.586** (10.125) |
- **Location:** Section IV, sales-per-employee discussion of Table VI column (v) (`text`, file `parsed/paper.md`)
> persists after the crisis, but at half the rate.27

**Math / Logic Trace:**

Table VI column (v), CSR * Post-crisis: coef=19.586, SE=10.125, reported '**' (p<0.05 convention, confirmed by neighbouring cells such as 0.282** (0.117), t=2.41, p=0.016, and 2.285* (1.253) in column (vii), t=1.82, p=0.068). t = 19.586/10.125 = 1.9344. Two-sided normal p = erfc(1.9344/sqrt(2)) = 0.0531. Since 0.0531 > 0.05, '**' is incorrect; since 0.0531 < 0.10, only '*' is supported. Rounding bounds with 3-decimal reporting: t is between 19.5855/10.1255=1.9343 and 19.5865/10.1245=1.9346, so p is between 0.0530 and 0.0531 in all cases and can never reach 0.05. Crisis cell for comparison: 38.434/10.183=3.77, p=0.0002, correctly '***', so the error is localised to the post-crisis persistence claim for this outcome.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Table VI column (v), the sales-per-employee result for the post-crisis period is reported as 19.586 with two stars, which in this table means it is significant at the 5% level. Dividing the estimate by its standard error (19.586 / 10.125) gives a t-value of 1.93 and a two-sided p-value of 0.053, so it clears only the 10% level (one star), not the 5% level. The gap cannot be explained by rounding of the reported numbers. The crisis-period sales-per-employee result in the same column is correctly marked and is not affected, so the main crisis finding stands; only the strength of evidence for post-crisis persistence of this one outcome is overstated.
  - **Anchor (Table VI, column (v) Sales per employee, CSR * Post-crisis row, `table`, `parsed/paper.md`):**
    > | CSR * Post-crisis | 0.282** (0.117) | 1.256*** (0.442) | 1.285*** (0.398) | 0.635 (1.815) | 19.586** (10.125) |
  - **Anchor (Section IV, sales-per-employee discussion of Table VI column (v), `text`, `parsed/paper.md`):**
    > persists after the crisis, but at half the rate.27
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. Table VI column (v), CSR * Post-crisis for sales per employee is reported as 19.586** (10.125). Recomputing t = 19.586/10.125 = 1.9344 gives a two-sided p-value of 0.0531, which is above 0.05 and below 0.10, so only one star is supported in this table's convention. Because 1.9344 is below the 1.96 two-sided 5% critical value (and every t critical value is at least 1.96), the conclusion p > 0.05 holds for any degrees of freedom, not only under a normal approximation. Rounding cannot rescue the stars: with three-decimal reporting t lies between 1.9343 and 1.9346 and p between 0.0530 and 0.0531 in all cases. A one-tailed defence is ruled out by neighbouring cells in the same table using the two-sided convention: 0.282** (0.117) has t = 2.41, two-sided p = 0.016 (one-sided p = 0.008 would merit three stars), and 2.285* (1.253) in column (vii) has t = 1.82, two-sided p = 0.068 (one-sided p = 0.034 would merit two stars). Footnote 27, the conclusion caveats, and the rest of Section IV contain no one-tailed statement or star redefinition. The crisis cell in the same column, 38.434*** (10.183), t = 3.77, p = 0.0002, is correctly starred, so the error is localised and minor: it overstates only the strength of evidence that the sales-per-employee effect persists after the crisis, from the 10% level to the 5% level, while the main crisis finding stands.
  - **Anchor (Table VI, column (v) Sales per employee, CSR * Post-crisis row, `table`, `parsed/paper.md`):**
    > | CSR * Post-crisis | 0.282** (0.117) | 1.256*** (0.442) | 1.285*** (0.398) | 0.635 (1.815) | 19.586** (10.125) |
  - **Anchor (Table VI, CSR * Crisis row, showing the correctly starred crisis sales-per-employee cell in column (v), `table`, `parsed/paper.md`):**
    > | CSR * Crisis | 0.797*** (0.185) | 1.562*** (0.511) | 6.690*** (1.111) | -0.474 (0.962) | 38.434*** (10.183) |
  - **Anchor (Table VI, column (vii) Employee growth, CSR * 2008/2009 row, confirming the two-sided star convention in the same table, `table`, `parsed/paper.md`):**
    > | CSR * 2008/2009 | 1.999 (1.978) | 2.285* (1.253) |
  - **Anchor (Section IV, sales-per-employee discussion of Table VI column (v), `text`, `parsed/paper.md`):**
    > persists after the crisis, but at half the rate.27
  - **Anchor (Footnote 27 to Section IV, checked for any defence on star coding or one-tailed testing (none present), `footnote`, `parsed/paper.md`):**
    > 27 We have also estimated these models without the time dummies, but with dummies for the crisis and post-crisis periods.
  - **Verification Command (`analysis`):** `python3 -c "import math; coef=19.586; se=10.125; t=coef/se; p=math.erfc(abs(t)/math.sqrt(2)); print(f't={t:.4f} p={p:.4f} p<0.05={p<0.05}')"` (exit `0` — t=1.9344 p=0.0531 p<0.05=False, from an independent recomputation with the values hardcoded from Table VI column (v))

### [MEDIUM] Post-crisis internal and external CSR coefficients carry unjustified significance stars (`tkt_8835a814e1af`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `statcheck_decision_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Table IV Panel D, the internal-stakeholder post-crisis abnormal-return coefficient of 0.0049 is marked with two stars, which by the paper's own star rule means significant at 5%, but its coefficient divided by its standard error (0.0049/0.0029) gives a two-sided p-value of about 0.09, enough only for one star. The external-stakeholder post-crisis raw-return coefficient of 0.0057 is marked with one star (10%), but 0.0057/0.0040 gives p of about 0.15, which merits no stars. Allowing for rounding of the printed numbers cannot rescue either marker. The crisis-period internal and external coefficients themselves have correct stars, so the finding that both components mattered during the crisis is unchanged; only the post-crisis persistence reading for these two cells is overstated.

**Evidence Anchors:**
- **Location:** Table IV Panel D (`table`, file `parsed/paper.md`)
> | Int. Stakeholder CSR * Post-crisis | 0.0002 | 0.0049** |
- **Location:** Table IV Panel D (`table`, file `parsed/paper.md`)
> |  | (0.0027) | (0.0029) |
- **Location:** Table IV Panel D (`table`, file `parsed/paper.md`)
> | Ext. Stakeholder CSR * Post-crisis | 0.0057* | -0.0048 |
- **Location:** Table IV Panel D (`table`, file `parsed/paper.md`)
> |  | (0.0040) | (0.0044) |

**Math / Logic Trace:**

Star rule used in the paper: *** 1%, ** 5%, * 10%, two-sided. Internal-stakeholder post-crisis abnormal return: t=0.0049/0.0029=1.69, p=0.091, which merits only *; even allowing for rounding of the coefficient and standard error to four decimals, the smallest possible p-value is 0.082, still above 0.05, so ** is impossible. External-stakeholder post-crisis raw return: t=0.0057/0.0040=1.43, p=0.154, which merits no stars; the smallest p-value compatible with rounding is 0.146, still above 0.10, so even * is impossible. The crisis-period coefficients in the same panel check out correctly, so this error affects only the post-crisis reading, not the crisis finding.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Table IV Panel D, the internal-stakeholder post-crisis abnormal-return coefficient of 0.0049 is marked with two stars, which by the paper's own star rule means significant at 5%, but its coefficient divided by its standard error (0.0049/0.0029) gives a two-sided p-value of about 0.09, enough only for one star. The external-stakeholder post-crisis raw-return coefficient of 0.0057 is marked with one star (10%), but 0.0057/0.0040 gives p of about 0.15, which merits no stars. Allowing for rounding of the printed numbers cannot rescue either marker. The crisis-period internal and external coefficients themselves have correct stars, so the finding that both components mattered during the crisis is unchanged; only the post-crisis persistence reading for these two cells is overstated.
  - **Anchor (Table IV Panel D, `table`, `parsed/paper.md`):**
    > | Int. Stakeholder CSR * Post-crisis | 0.0002 | 0.0049** |
  - **Anchor (Table IV Panel D, `table`, `parsed/paper.md`):**
    > |  | (0.0027) | (0.0029) |
  - **Anchor (Table IV Panel D, `table`, `parsed/paper.md`):**
    > | Ext. Stakeholder CSR * Post-crisis | 0.0057* | -0.0048 |
  - **Anchor (Table IV Panel D, `table`, `parsed/paper.md`):**
    > |  | (0.0040) | (0.0044) |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed. The Table IV/V notes define stars by whether the estimate is significantly different from zero at the 1%, 5% or 10% level (two-sided), verified against the source PDF table notes. Int. Stakeholder CSR x Post-crisis (abnormal): t=0.0049/0.0029=1.69, p~0.091, merits one star, and even the smallest p-value compatible with four-decimal rounding is 0.082 > 0.05, so '**' is impossible. Ext. Stakeholder CSR x Post-crisis (raw): t=0.0057/0.0040=1.43, p~0.154, merits no stars; smallest rounding-compatible p~0.146 > 0.10. A one-sided rescue is rejected: the notes say 'different from zero', and other positive post-crisis cells in the same tables with t~1.4-1.5 (Table V CSR2008 post-crisis 0.0030 (0.0021) and 0.0036 (0.0024)) correctly carry no stars. The crisis-period coefficients in Panel D have correct stars, so only the post-crisis persistence reading of these two cells is overstated (minor).
  - **Anchor (Table IV Panel D, `table`, `parsed/paper.md`):**
    > | Int. Stakeholder CSR * Post-crisis | 0.0002 | 0.0049** |
  - **Anchor (Table IV Panel D, `table`, `parsed/paper.md`):**
    > |  | (0.0027) | (0.0029) |
  - **Anchor (Table IV Panel D, `table`, `parsed/paper.md`):**
    > | Ext. Stakeholder CSR * Post-crisis | 0.0057* | -0.0048 |
  - **Anchor (Table IV Panel D, `table`, `parsed/paper.md`):**
    > |  | (0.0040) | (0.0044) |
  - **Anchor (Table V, `table`, `parsed/paper.md`):**
    > | CSR * Post-crisis | 0.0022 | 0.0023 | 0.0023 0.0034 | 0.0030 | 0.0036 | 0.0021 | 0.0025 |
  - **Anchor (Table V, `table`, `parsed/paper.md`):**
    > | CSR * (Crisis – Post-crisis) | 0.0127 | 0.0076 | 0.0158 0.0088 | 0.0150 | 0.0093 | 0.0185 | 0.0138 |

### [MEDIUM] CSR measured at year-end 2008 cannot validate a pre-crisis effect because most of the crisis window precedes the measurement (`tkt_4ce16dd03f80`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table V columns (v) and (vi) are presented as a robustness check showing that results persist when CSR is measured at year-end 2008, deep inside the crisis. However, the crisis window runs from August 2008 to March 2009, so five of its eight months had already ended by the December 2008 measurement date. Returns in those months cannot reflect a CSR score recorded afterwards, and the 2008 score may itself have been shaped by how firms were faring during the crisis. This check therefore shows only that mid-crisis CSR is associated with full-window crisis returns; it cannot validate the predetermined-CSR logic of the main 2006 analysis. The checks using CSR measured in 2005 and 2007, both before the crisis, are unaffected.

**Evidence Anchors:**
- **Location:** Section II.A Sample Construction (`text`, file `parsed/paper.md`)
> As in Lins, Volpin, and Wagner (2013) we define the financial crisis as the period from August 2008 to
- **Location:** Section II.A Sample Construction (`text`, file `parsed/paper.md`)
> March 2009. August of 2008 preceded the September 2008 Lehman Brothers bankruptcy, while March of 2009
- **Location:** Section III.G Further robustness tests (`text`, file `parsed/paper.md`)
> straightforward way of checking this is to see whether our results still hold when CSR is measured at year-end
- **Location:** Section III.G Further robustness tests (`text`, file `parsed/paper.md`)
> 2008 when these excesses would arguably have already been cut. This is what we do in models (v) and (vi) of
- **Location:** Section III.G Further robustness tests (`text`, file `parsed/paper.md`)
> Table V. Our findings persist: high CSR levels measured in the depth of the crisis are still associated with
- **Location:** Section III.G Further robustness tests (`text`, file `parsed/paper.md`)
> higher crisis period returns.

**Math / Logic Trace:**

Crisis window = August 2008 to March 2009 inclusive = 8 months. CSR in Table V columns (v)-(vi) is measured at year-end 2008, i.e. December 2008. Five of the eight crisis months (August-December 2008) end before that measurement date and only three (January-March 2009) follow it. Monthly stock returns in August-December 2008 therefore cannot have been caused by a CSR score recorded at the end of December 2008, and that score may itself reflect firms' crisis experiences and adjustments during those months. The column can document an association between mid-crisis CSR and full-window crisis returns, but it cannot corroborate the predetermined-CSR interpretation (based on CSR measured in 2006, before the crisis) that the surrounding text relies on. The 2005 and 2007 CSR columns, measured before August 2008, are not affected by this overlap.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table V columns (v) and (vi) are presented as a robustness check showing that results persist when CSR is measured at year-end 2008, deep inside the crisis. However, the crisis window runs from August 2008 to March 2009, so five of its eight months had already ended by the December 2008 measurement date. Returns in those months cannot reflect a CSR score recorded afterwards, and the 2008 score may itself have been shaped by how firms were faring during the crisis. This check therefore shows only that mid-crisis CSR is associated with full-window crisis returns; it cannot validate the predetermined-CSR logic of the main 2006 analysis. The checks using CSR measured in 2005 and 2007, both before the crisis, are unaffected.
  - **Anchor (Section II.A Sample Construction, `text`, `parsed/paper.md`):**
    > As in Lins, Volpin, and Wagner (2013) we define the financial crisis as the period from August 2008 to
  - **Anchor (Section II.A Sample Construction, `text`, `parsed/paper.md`):**
    > March 2009. August of 2008 preceded the September 2008 Lehman Brothers bankruptcy, while March of 2009
  - **Anchor (Section III.G Further robustness tests, `text`, `parsed/paper.md`):**
    > straightforward way of checking this is to see whether our results still hold when CSR is measured at year-end
  - **Anchor (Section III.G Further robustness tests, `text`, `parsed/paper.md`):**
    > 2008 when these excesses would arguably have already been cut. This is what we do in models (v) and (vi) of
  - **Anchor (Section III.G Further robustness tests, `text`, `parsed/paper.md`):**
    > Table V. Our findings persist: high CSR levels measured in the depth of the crisis are still associated with
  - **Anchor (Section III.G Further robustness tests, `text`, `parsed/paper.md`):**
    > higher crisis period returns.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed, with one nuance noted. The authors' immediate rationale for year-end 2008 CSR was to check the cut-excess-investment alternative, and they use the word 'associated'; a year-end score also summarises activities over 2008 rather than a December event. Nevertheless, Table V columns (v)-(vi) are grouped under timing robustness ('results are not sensitive to the time period in which CSR investments are measured'), and five of the eight crisis months (August-December 2008) precede the year-end measurement. Those columns therefore cannot corroborate the predetermined-CSR interpretation of the 2006 design, and the 2008 score may itself embody crisis-period cuts, retention or performance; a clean version would restrict outcomes to January-March 2009 or model the change in CSR. The pre-crisis 2005 and 2007 checks are unaffected, so the impact is minor and confined to this robustness column.
  - **Anchor (Section II.A Sample Construction, `text`, `parsed/paper.md`):**
    > As in Lins, Volpin, and Wagner (2013) we define the financial crisis as the period from August 2008 to
  - **Anchor (Section II.A Sample Construction, `text`, `parsed/paper.md`):**
    > March 2009. August of 2008 preceded the September 2008 Lehman Brothers bankruptcy, while March of 2009
  - **Anchor (Section III.G Further robustness tests, `text`, `parsed/paper.md`):**
    > straightforward way of checking this is to see whether our results still hold when CSR is measured at year-end
  - **Anchor (Section III.G Further robustness tests, `text`, `parsed/paper.md`):**
    > 2008 when these excesses would arguably have already been cut. This is what we do in models (v) and (vi) of
  - **Anchor (Section III.G Further robustness tests, `text`, `parsed/paper.md`):**
    > Table V. Our findings persist: high CSR levels measured in the depth of the crisis are still associated with
  - **Anchor (Section III.G Further robustness tests, `text`, `parsed/paper.md`):**
    > higher crisis period returns.
  - **Anchor (Section III.G Further robustness tests, `text`, `parsed/paper.md`):**
    > Overall, our results are not sensitive to the time period in which CSR investments are measured.

### [LOW] Crisis-minus-post-crisis difference rows do not match the printed coefficients they subtract (`tkt_40a3aad7e025`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Table IV Panel A, the abnormal-return crisis-minus-post-crisis difference is printed as 0.0124, yet the two printed coefficients it subtracts are 0.0153 (crisis) and 0.0020 (post-crisis), whose difference is 0.0133. In Table V, using CSR measured in 2005, the abnormal-return difference is printed as 0.0076, yet 0.0097 minus 0.0023 is 0.0074. These gaps are larger than rounding of four-decimal numbers can explain, while the other difference rows in Tables IV and V match within rounding. One number in each affected pair must be misstated. Because the crisis coefficient is strongly significant and the post-crisis coefficient is not, the qualitative crisis-only conclusion is unlikely to change, but the printed size of the crisis-versus-after gap is internally inconsistent.

**Evidence Anchors:**
- **Location:** Table IV Panel A (`table`, file `parsed/paper.md`)
> | CSR * Crisis | 0.0201*** | 0.0153*** |
- **Location:** Table IV Panel A (`table`, file `parsed/paper.md`)
> | CSR * Post-crisis | 0.0018 | 0.0020 |
- **Location:** Table IV Panel A (`table`, file `parsed/paper.md`)
> | CSR * (Crisis – Post-crisis) | 0.0183 | 0.0124 |
- **Location:** Table V (`table`, file `parsed/paper.md`)
> | CSR * Crisis | 0.0149*** | 0.0097** | 0.0181*** 0.0122*** | 0.0180*** | 0.0129*** | 0.0206*** | 0.0163*** |
- **Location:** Table V (`table`, file `parsed/paper.md`)
> | CSR * Post-crisis | 0.0022 | 0.0023 | 0.0023 0.0034 | 0.0030 | 0.0036 | 0.0021 | 0.0025 |
- **Location:** Table V (`table`, file `parsed/paper.md`)
> | CSR * (Crisis – Post-crisis) | 0.0127 | 0.0076 | 0.0158 0.0088 | 0.0150 | 0.0093 | 0.0185 | 0.0138 |

**Math / Logic Trace:**

A difference between two coefficients in the same regression must equal their subtraction. Table IV Panel A, abnormal returns: 0.0153-0.0020=0.0133, but the reported crisis-minus-post-crisis difference is 0.0124, a gap of 0.0009. Table V with CSR measured in 2005, abnormal returns: 0.0097-0.0023=0.0074, but the reported difference is 0.0076, a gap of 0.0002. Coefficients are printed to four decimals, so rounding alone can explain a gap of at most 0.00015; both gaps exceed that (the Panel A abnormal gap exceeds it sixfold, and the rounding-compatible range for the true Panel A difference, 0.0132 to 0.0134, does not overlap the reported range 0.01235 to 0.01245). The other checked difference rows match within rounding. One of the three printed numbers in each affected pair is therefore misstated; the crisis coefficient itself is strongly significant and the post-crisis coefficient insignificant, so the direction of the crisis-only finding is not overturned, but the printed difference magnitude cannot be exactly correct as shown.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Table IV Panel A, the abnormal-return crisis-minus-post-crisis difference is printed as 0.0124, yet the two printed coefficients it subtracts are 0.0153 (crisis) and 0.0020 (post-crisis), whose difference is 0.0133. In Table V, using CSR measured in 2005, the abnormal-return difference is printed as 0.0076, yet 0.0097 minus 0.0023 is 0.0074. These gaps are larger than rounding of four-decimal numbers can explain, while the other difference rows in Tables IV and V match within rounding. One number in each affected pair must be misstated. Because the crisis coefficient is strongly significant and the post-crisis coefficient is not, the qualitative crisis-only conclusion is unlikely to change, but the printed size of the crisis-versus-after gap is internally inconsistent.
  - **Anchor (Table IV Panel A, `table`, `parsed/paper.md`):**
    > | CSR * Crisis | 0.0201*** | 0.0153*** |
  - **Anchor (Table IV Panel A, `table`, `parsed/paper.md`):**
    > | CSR * Post-crisis | 0.0018 | 0.0020 |
  - **Anchor (Table IV Panel A, `table`, `parsed/paper.md`):**
    > | CSR * (Crisis – Post-crisis) | 0.0183 | 0.0124 |
  - **Anchor (Table V, `table`, `parsed/paper.md`):**
    > | CSR * Crisis | 0.0149*** | 0.0097** | 0.0181*** 0.0122*** | 0.0180*** | 0.0129*** | 0.0206*** | 0.0163*** |
  - **Anchor (Table V, `table`, `parsed/paper.md`):**
    > | CSR * Post-crisis | 0.0022 | 0.0023 | 0.0023 0.0034 | 0.0030 | 0.0036 | 0.0021 | 0.0025 |
  - **Anchor (Table V, `table`, `parsed/paper.md`):**
    > | CSR * (Crisis – Post-crisis) | 0.0127 | 0.0076 | 0.0158 0.0088 | 0.0150 | 0.0093 | 0.0185 | 0.0138 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed in both the parsed tables and the source PDF. A reported Crisis-minus-Post-crisis linear combination from a given regression must equal the subtraction of the two same-column coefficients. Auditing every difference row in Tables IV Panels A-D and Table V, all match within four-decimal rounding except the two flagged abnormal-return cells: Table IV Panel A reports 0.0124 whereas 0.0153-0.0020=0.0133 (rounding-compatible range 0.0132-0.0134, disjoint from 0.0124); Table V (CSR 2005) reports 0.0076 whereas 0.0097-0.0023=0.0074 (compatible range 0.0073-0.0075, disjoint from 0.0076). One printed number in each trio is therefore misstated. Because the crisis coefficients are strongly significant and post-crisis coefficients are not, the qualitative crisis-only conclusion (C2) is unchanged; the flaw is minor and confined to the printed gap magnitude.
  - **Anchor (Table IV Panel A, `table`, `parsed/paper.md`):**
    > | CSR * Crisis | 0.0201*** | 0.0153*** |
  - **Anchor (Table IV Panel A, `table`, `parsed/paper.md`):**
    > | CSR * Post-crisis | 0.0018 | 0.0020 |
  - **Anchor (Table IV Panel A, `table`, `parsed/paper.md`):**
    > | CSR * (Crisis – Post-crisis) | 0.0183 | 0.0124 |
  - **Anchor (Table V, `table`, `parsed/paper.md`):**
    > | CSR * Crisis | 0.0149*** | 0.0097** | 0.0181*** 0.0122*** | 0.0180*** | 0.0129*** | 0.0206*** | 0.0163*** |
  - **Anchor (Table V, `table`, `parsed/paper.md`):**
    > | CSR * Post-crisis | 0.0022 | 0.0023 | 0.0023 0.0034 | 0.0030 | 0.0036 | 0.0021 | 0.0025 |
  - **Anchor (Table V, `table`, `parsed/paper.md`):**
    > | CSR * (Crisis – Post-crisis) | 0.0127 | 0.0076 | 0.0158 0.0088 | 0.0150 | 0.0093 | 0.0185 | 0.0138 |


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (3)

### [HIGH] Enron-period replication rests on replacing the primary CSR measure after it fails (`tkt_5538a10b82a7`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `outcome_switching`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Table III the paper's own primary measure (continuous CSR) shows no detectable relation with Enron-period returns: 0.026 (standard error 0.044) for raw returns and 0.060 (0.053) for abnormal returns. The stated conclusion that high-CSR firms 'again earned excess returns' rests entirely on switching to a cruder yes/no split (CSR above zero), which gives 0.073 (0.039) for raw returns, significant only at the 10% level, and 0.095 (0.044) for abnormal returns. That switch is made in a sample of only 412 firms, about a quarter of the size of the main 2008-2009 sample. The Enron episode therefore does not independently replicate the baseline result on the primary measure; it offers, at most, weak supporting evidence from a secondary specification. This weakens claim C4 (the cross-episode replication), though it does not by itself overturn the main 2008-2009 baseline result.

**Evidence Anchors:**
- **Location:** Section III.B, discussion of Table III models (i)-(ii) (`text`, file `parsed/paper.md`)
> use our primary measure of CSR (the difference between scaled CSR strengths and weaknesses) as the
- **Location:** Section III.B, paragraph reporting Table III (`text`, file `parsed/paper.md`)
> is not significantly different from zero. The indicator variable for high-CSR firms, which is employed as an
- **Location:** Table III, linear CSR row (models i-ii) (`table`, file `parsed/paper.md`)
> | CSR | 0.026 | 0.060 |  |  |
- **Location:** Table III, CSR>0 indicator row (models iii-iv) (`table`, file `parsed/paper.md`)
> | CSR > 0 indicator | (0.044) | (0.053) | 0.073* | 0.095** |
- **Location:** Section III.B, sample description for Enron period (`text`, file `parsed/paper.md`)
> yielding a sample of only 412 companies.
- **Location:** Section III.B, conclusion drawn from Table III (`text`, file `parsed/paper.md`)
> scandals revealed in 2001/2002, high-CSR firms again earned excess returns relative to low-CSR companies.

**Math / Logic Trace:**

From Table III: linear CSR raw t=0.026/0.044=0.59, two-sided normal p=0.555; linear CSR abnormal t=0.060/0.053=1.13, p=0.258. Both are indistinguishable from zero, as the text itself states. The replacement CSR>0 dummy gives raw t=0.073/0.039=1.87, p=0.061 (only the 10% level) and abnormal t=0.095/0.044=2.16, p=0.031. Across the four headline Table III tests (2 measures x 2 outcomes), Bonferroni-adjusted p-values for the dummy are 0.245 (raw) and 0.123 (abnormal), so neither survives a 5% familywise threshold. The paper's stated reason for the switch (nonlinearities in Table II Panel B and the small sample) does not test the specific zero threshold in the Enron sample, and the same section's blanket robustness claim over alternative start/end windows (reported only at the 10% level for abnormal returns, with no table) adds further undisclosed researcher choices. 412/1673=24.6% of the main sample size.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Table III the paper's own primary measure (continuous CSR) shows no detectable relation with Enron-period returns: 0.026 (standard error 0.044) for raw returns and 0.060 (0.053) for abnormal returns. The stated conclusion that high-CSR firms 'again earned excess returns' rests entirely on switching to a cruder yes/no split (CSR above zero), which gives 0.073 (0.039) for raw returns, significant only at the 10% level, and 0.095 (0.044) for abnormal returns. That switch is made in a sample of only 412 firms, about a quarter of the size of the main 2008-2009 sample. The Enron episode therefore does not independently replicate the baseline result on the primary measure; it offers, at most, weak supporting evidence from a secondary specification. This weakens claim C4 (the cross-episode replication), though it does not by itself overturn the main 2008-2009 baseline result.
  - **Anchor (Section III.B, discussion of Table III models (i)-(ii), `text`, `parsed/paper.md`):**
    > use our primary measure of CSR (the difference between scaled CSR strengths and weaknesses) as the
  - **Anchor (Section III.B, paragraph reporting Table III, `text`, `parsed/paper.md`):**
    > is not significantly different from zero. The indicator variable for high-CSR firms, which is employed as an
  - **Anchor (Table III, linear CSR row (models i-ii), `table`, `parsed/paper.md`):**
    > | CSR | 0.026 | 0.060 |  |  |
  - **Anchor (Table III, CSR>0 indicator row (models iii-iv), `table`, `parsed/paper.md`):**
    > | CSR > 0 indicator | (0.044) | (0.053) | 0.073* | 0.095** |
  - **Anchor (Section III.B, sample description for Enron period, `text`, `parsed/paper.md`):**
    > yielding a sample of only 412 companies.
  - **Anchor (Section III.B, conclusion drawn from Table III, `text`, `parsed/paper.md`):**
    > scandals revealed in 2001/2002, high-CSR firms again earned excess returns relative to low-CSR companies.

### [MEDIUM] Several significance stars in Table II do not match the reported estimates (`tkt_76e6b0ec3c0d`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `statcheck_decision_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Five cells in Table II carry stars that do not match their own estimates and standard errors, using the usual convention (*** 1%, ** 5%, * 10%). Long-term debt is shown as -0.112*** (0.046) in Panel A and -0.113*** (0.046) in Panel B, but both imply p-values of about 0.015 and 0.014, which merit ** rather than ***. The Panel A constant in model (i), -0.588*** (0.260), implies p=0.024, again ** not ***. Conversely, momentum in the abnormal-return models is shown with no stars at all (-0.285 with standard error 0.044 in Panel A; -0.288 with 0.044 in Panel B) even though both are significant far beyond the 1% level. Rounding of the printed numbers cannot explain any of these five cases. The CSR coefficients and their stars are correct, and long-term debt remains significant at 5%, so the headline crisis result is unaffected; the errors overstate the precision of two control-variable entries and understate another.

**Evidence Anchors:**
- **Location:** Table II Panel A, long-term debt row, model (iii) (`table`, file `parsed/paper.md`)
> | Long-term debt |  |  | -0.112*** | -0.102 |
- **Location:** Table II Panel A, standard errors below long-term debt row (`table`, file `parsed/paper.md`)
> |  |  |  | (0.046) | (0.086) |
- **Location:** Table II Panel A, momentum row, model (iv) (`table`, file `parsed/paper.md`)
> | Momentum |  |  | -0.030 | -0.285 |
- **Location:** Table II Panel A, standard errors below momentum row (`table`, file `parsed/paper.md`)
> |  |  |  | (0.024) | (0.044) |
- **Location:** Table II Panel A, constant row, model (i) (`table`, file `parsed/paper.md`)
> | Constant | -0.588*** | -0.781*** | -0.528*** | 0.0867*** |
- **Location:** Table II Panel A, standard errors below constant row (`table`, file `parsed/paper.md`)
> |  | (0.260) | (0.035) | (0.059) | (0.032) |
- **Location:** Table II Panel B, long-term debt row, model (iii) (`table`, file `parsed/paper.md`)
> | Long-term debt |  |  | -0.113*** | -0.103 |
- **Location:** Table II Panel B, standard errors below long-term debt row (`table`, file `parsed/paper.md`)
> |  |  |  | (0.046) | (0.087) |
- **Location:** Table II Panel B, momentum row, model (iv) (`table`, file `parsed/paper.md`)
> | Momentum |  |  | -0.031 | -0.288 |
- **Location:** Table II Panel B, standard errors below momentum row (`table`, file `parsed/paper.md`)
> |  |  |  | (0.024) | (0.044) |

**Math / Logic Trace:**

Panel A long-term debt: |t|=0.112/0.046=2.43, p=0.0149; even taking the most favourable unrounded values consistent with three-decimal reporting (0.1125/0.0455) gives p=0.0134, still above 0.01. Panel B long-term debt: |t|=2.46, p=0.0140, most favourable p=0.0126 > 0.01. Panel A constant model (i): |t|=0.588/0.260=2.26, p=0.0237, most favourable p=0.0233 > 0.01. Momentum abnormal: Panel A |t|=0.285/0.044=6.48, p<0.0001; Panel B |t|=6.55, p<0.0001; both merit *** but show none. All five are therefore definite star misstatements, while every CSR and CSR-quartile star in Panels A-B recomputes correctly.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Five cells in Table II carry stars that do not match their own estimates and standard errors, using the usual convention (*** 1%, ** 5%, * 10%). Long-term debt is shown as -0.112*** (0.046) in Panel A and -0.113*** (0.046) in Panel B, but both imply p-values of about 0.015 and 0.014, which merit ** rather than ***. The Panel A constant in model (i), -0.588*** (0.260), implies p=0.024, again ** not ***. Conversely, momentum in the abnormal-return models is shown with no stars at all (-0.285 with standard error 0.044 in Panel A; -0.288 with 0.044 in Panel B) even though both are significant far beyond the 1% level. Rounding of the printed numbers cannot explain any of these five cases. The CSR coefficients and their stars are correct, and long-term debt remains significant at 5%, so the headline crisis result is unaffected; the errors overstate the precision of two control-variable entries and understate another.
  - **Anchor (Table II Panel A, long-term debt row, model (iii), `table`, `parsed/paper.md`):**
    > | Long-term debt |  |  | -0.112*** | -0.102 |
  - **Anchor (Table II Panel A, standard errors below long-term debt row, `table`, `parsed/paper.md`):**
    > |  |  |  | (0.046) | (0.086) |
  - **Anchor (Table II Panel A, momentum row, model (iv), `table`, `parsed/paper.md`):**
    > | Momentum |  |  | -0.030 | -0.285 |
  - **Anchor (Table II Panel A, standard errors below momentum row, `table`, `parsed/paper.md`):**
    > |  |  |  | (0.024) | (0.044) |
  - **Anchor (Table II Panel A, constant row, model (i), `table`, `parsed/paper.md`):**
    > | Constant | -0.588*** | -0.781*** | -0.528*** | 0.0867*** |
  - **Anchor (Table II Panel A, standard errors below constant row, `table`, `parsed/paper.md`):**
    > |  | (0.260) | (0.035) | (0.059) | (0.032) |
  - **Anchor (Table II Panel B, long-term debt row, model (iii), `table`, `parsed/paper.md`):**
    > | Long-term debt |  |  | -0.113*** | -0.103 |
  - **Anchor (Table II Panel B, standard errors below long-term debt row, `table`, `parsed/paper.md`):**
    > |  |  |  | (0.046) | (0.087) |
  - **Anchor (Table II Panel B, momentum row, model (iv), `table`, `parsed/paper.md`):**
    > | Momentum |  |  | -0.031 | -0.288 |
  - **Anchor (Table II Panel B, standard errors below momentum row, `table`, `parsed/paper.md`):**
    > |  |  |  | (0.024) | (0.044) |

### [LOW] Quartile-by-quartile step pattern is narrated without tests of the steps (`tkt_dbb0f8231149`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table II Panel B supports a top-versus-bottom quartile gap (CSR4 = 0.0727, standard error 0.0362, for abnormal returns with full controls), but the text goes further and describes specific steps between neighbouring quartiles in model (iv): about 4.8 percentage points from the lowest to the second quartile, a modest rise to the third, then a 'more significant' 1.65-point rise to the fourth. The second- and third-quartile coefficients in that model (0.0480 with standard error 0.0341, and 0.0562 with 0.0361) are not statistically distinguishable from the bottom quartile, and no test of any neighbouring-quartile difference is reported (such a test would need the covariance between the quartile coefficients, which the paper does not give). The step-by-step interpretation (investors most concerned at low levels, most reassured at high levels) is therefore not established by the reported evidence, even though the overall top-versus-bottom contrast stands.

**Evidence Anchors:**
- **Location:** Section III.A, Panel B discussion of model (iv) (`text`, file `parsed/paper.md`)
> abnormal returns improve about 4.8 percentage points when moving
- **Location:** Section III.A, Panel B discussion of model (iv) (`text`, file `parsed/paper.md`)
> the 3rd quartile, while a move from the 3rd to the 4th quartile has a more significant improvement in returns of
- **Location:** Table II Panel B, CSR2 row (`table`, file `parsed/paper.md`)
> | CSR2 | 0.0303 | 0.0560 | 0.0296 | 0.0480 |
- **Location:** Table II Panel B, CSR3 row (`table`, file `parsed/paper.md`)
> | CSR3 | 0.0365* | 0.0649* | 0.0405** | 0.0562 |
- **Location:** Table II Panel B, CSR4 row (`table`, file `parsed/paper.md`)
> | CSR4 | 0.0552*** | 0.0985*** | 0.0453** | 0.0727** |

**Math / Logic Trace:**

Model (iv) abnormal returns, Table II Panel B: CSR2 t=0.0480/0.0341=1.41, p=0.159; CSR3 t=0.0562/0.0361=1.56, p=0.120; CSR4 t=0.0727/0.0362=2.01, p=0.045. Adjacent point-estimate steps are 4.80, 0.82 and 1.65 percentage points, matching the text's arithmetic, but the first two steps build on coefficients that do not differ significantly from the baseline quartile, and the standard errors of the adjacent differences cannot be recovered from the published table because the coefficient covariances are not reported. Calling the 1.65-point Q3-to-Q4 step 'more significant' is thus unsupported, and the nonlinearity narrative that is later invoked to justify the Enron-period dummy switch rests on untested steps.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table II Panel B supports a top-versus-bottom quartile gap (CSR4 = 0.0727, standard error 0.0362, for abnormal returns with full controls), but the text goes further and describes specific steps between neighbouring quartiles in model (iv): about 4.8 percentage points from the lowest to the second quartile, a modest rise to the third, then a 'more significant' 1.65-point rise to the fourth. The second- and third-quartile coefficients in that model (0.0480 with standard error 0.0341, and 0.0562 with 0.0361) are not statistically distinguishable from the bottom quartile, and no test of any neighbouring-quartile difference is reported (such a test would need the covariance between the quartile coefficients, which the paper does not give). The step-by-step interpretation (investors most concerned at low levels, most reassured at high levels) is therefore not established by the reported evidence, even though the overall top-versus-bottom contrast stands.
  - **Anchor (Section III.A, Panel B discussion of model (iv), `text`, `parsed/paper.md`):**
    > abnormal returns improve about 4.8 percentage points when moving
  - **Anchor (Section III.A, Panel B discussion of model (iv), `text`, `parsed/paper.md`):**
    > the 3rd quartile, while a move from the 3rd to the 4th quartile has a more significant improvement in returns of
  - **Anchor (Table II Panel B, CSR2 row, `table`, `parsed/paper.md`):**
    > | CSR2 | 0.0303 | 0.0560 | 0.0296 | 0.0480 |
  - **Anchor (Table II Panel B, CSR3 row, `table`, `parsed/paper.md`):**
    > | CSR3 | 0.0365* | 0.0649* | 0.0405** | 0.0562 |
  - **Anchor (Table II Panel B, CSR4 row, `table`, `parsed/paper.md`):**
    > | CSR4 | 0.0552*** | 0.0985*** | 0.0453** | 0.0727** |


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
