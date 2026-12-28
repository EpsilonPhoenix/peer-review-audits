# Audit Report: Mind the gap: The interplay between external and internal actions in the case of corporate social responsibility

## Executive Summary

- **Paper ID:** `10_1002_smj_2464_e46470d357`
- **Status:** `completed`
- **Authors:** Olga Voronina Hawn, Ioannis Ioannou
- **Year:** 2016
- **Venue:** Strategic Management Journal
- **Discipline:** Social Sciences
- **DOI:** `10.1002/smj.2464`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Two-way fixed effects panel regression (firm and year fixed effects, robust standard errors) of Log(Tobin's q) on asset-weighted internal/external CSR action sum and gap (2002-2008, 1,492 firms, 33 countries, N=5,958).
- **Generated At:** 2026-12-28 22:12:49 UTC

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

- **`C1`** [sec:results / Table 2 (Models 5, 7)] (Tables: table_2): The sum of lagged internal and current external CSR actions (weighted by assets) is positively associated with Log(Tobin's q) (Table 2 Model 5: b=0.115, SE=0.035, p<0.01; Model 7: b=0.755, SE=0.342, p<0.05).
  > Model 5 estimates equation (5) by introducing the sum of lagged internal and current external actions weighted by assets (as derived through the market-value equation): as predicted, the coefficient is positive and significant (β = 0.115, p < 0.01), providing support for H1.
- **`C2`** [sec:results / Table 2 (Models 6, 7)] (Tables: table_2): The absolute value of the gap between current external and lagged internal CSR actions (weighted by assets) is negatively associated with Log(Tobin's q) (Table 2 Model 6: b=-1.15, SE=0.38, p<0.01; Model 7: b=-0.927, SE=0.40, p<0.05).
  > Model 6 estimates equation (6) by adding the weighted (absolute value) gap between current external and lagged internal actions; as predicted, the sign on the coefficient is negative and significant (β = −1.151, p < 0.01), suggesting that the wider the gap between a firm’s external and internal actions, the lower the firm’s market value.
- **`C3`** [sec:results & Discussion / Table 2 (Model 8)] (Tables: table_1, table_2): Using the signed gap (External - Internal)/Assets in Model 8 (b=1.23***, SE=0.355), the authors report economic significance where moving from mean gap (-0.04) to -1 SD (-0.06) reduces Tobin's q from 2.45 to 2.30, to -5 SD lowers q to 1.84, to min (-0.22) lowers q to 1.47 (-40% vs mean), and raising gap to 0 or +0.02 raises q by +11% and +18% vs mean.
  > When the gap takes its mean value, Tobin’s q is 22.5 percent higher than the average (2.45 vs. 2). An increase in the gap by one standard deviation is associated with a Tobin’s q that is 28.5 percent higher than the average (2.57 vs. 2). On the other hand, a decrease in the gap by one standard deviation is associated with a Tobin’s q 15 percent higher than the average (2.3 vs. 2); by two standard deviations, it is 9.5 percent higher; by three, it is 3 percent higher. The breaking point happens when we decrease the gap by four standard deviations: Tobin’s q is 3 percent lower than the average (1.94 vs. 2); by five, it is 8 percent lower (1.84 vs. 2). At the minimum value of the gap (when internal actions completely outweigh external ones), Tobin’s q is 26.5 percent lower than the average (1.47 vs. 2).
- **`C4`** [sec:results / Table 3 (Models 12-14)] (Tables: table_3): The negative association of the absolute CSR gap with Log(Tobin's q) is concentrated in natural resources and extractive industries (Table 3 Model 12 interaction: -2.376***, SE=0.881; Model 13 subsample: -2.264**, SE=0.966, N=942 vs Model 14 rest: -0.568, SE=0.437, N=5,016).
  > Table 3 shows the results, supporting our hypothesis that the gap is particularly costly in these industries (Models 12 and 13). In fact, the split-sample analysis shows that in the rest of the industries, the coefficient on the gap is not significant, even though it remains directionally consistent (Model 14).
- **`C5`** [sec:results / Table 4 (Models 15-17)] (Tables: table_4): The negative association of the absolute CSR gap with Log(Tobin's q) is concentrated in CSR-intensive industries (Table 4 Model 15 interaction: -1.900***, SE=0.706; Model 16 subsample: -1.497***, SE=0.507, N=2,966 vs Model 17 rest: -0.078, SE=0.623, N=2,992).
  > Models 16 and 17 present a split-sample analysis confirming a negative and highly significant effect on the absolute gap for firms in CSR-intensive industries and a directionally consistent but insignificant coefficient for the rest of the industries.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [HIGH] Economic significance calculations for Model 8 overstate the CSR gap effect by ~2.3x (`tkt_136b2e2b2a07`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In both the Results and Discussion sections, the authors report economic significance numbers calculated from Table 2 Model 8 (DV: Log Tobin's q; Gap/Assets = 1.23***, SE = 0.355) while holding all other variables at their sample means (Table 1: Gap/Assets mean = -0.04, SD = 0.02, min = -0.22). Across every reported evaluation point, the implied change in Log(Tobin's q) per unit change in Gap/Assets is 2.39 to 3.16 (roughly 2.3x larger than 1.23, and 3.3 to 5.4 standard errors above it). Because holding controls and fixed effects constant cancels them out in ratios, this discrepancy holds regardless of the baseline intercept or fixed-effect level, and it also fails under the nonlinear log(1 + θ1 * Gap) functional form from Equations (5)-(6). For example, moving from the mean gap (-0.04) to the minimum (-0.22) reduces predicted Tobin's q by -19.9% (linear in logs) or -23.3% (nonlinear form), not the reported -40% (1.47 vs. 2.45). The qualitative finding (a statistically significant positive association between the signed gap and Log Tobin's q) remains intact, so this is a major magnitude distortion rather than a critical reversal.

**Evidence Anchors:**
- **Location:** Results (Economic significance of Model 8) (`text`)
> When the gap takes its mean value, Tobin’s q is 22.5 percent higher than the average (2.45 vs. 2). An increase in the gap by one standard deviation is associated with a Tobin’s q that is 28.5 percent higher than the average (2.57 vs. 2). On the other hand, a decrease in the gap by one standard deviation is associated with a Tobin’s q 15 percent higher than the average (2.3 vs. 2); by two standard deviations, it is 9.5 percent higher; by three, it is 3 percent higher. The breaking point happens when we decrease the gap by four standard deviations: Tobin’s q is 3 percent lower than the average (1.94 vs. 2); by five, it is 8 percent lower (1.84 vs. 2). At the minimum value of the gap (when internal actions completely outweigh external ones), Tobin’s q is 26.5 percent lower than the average (1.47 vs. 2).
- **Location:** Discussion and Conclusions (`text`)
> What is important is that the greatest gap between internal and external actions (i.e., at the minimum value of the gap) is associated with a market value 26.5 percent lower than the average (40% lower than the market value at the mean value of the gap). On the other hand, when the gap is equal to zero, the market value is 36.5 percent higher than the average (11% higher than the market value at the mean value of the gap), and in very few cases when external actions outweigh internal ones (i.e., gap value at 0.02 or plus three standard deviations above the mean), the market value is 45 percent higher than the average (18% higher than the market value at the mean value of the gap).
- **Location:** Table 2, Model (8) (`table`)
> Gap/Assets |  |  |  |  |  | (0.38) | (0.4) | 1.23***
> (0.355) | 0.997***
> (0.38)

**Math / Logic Trace:**

In Table 2 Model 8, the dependent variable is Log(Tobin's q) and the coefficient on Gap/Assets is b = 1.23 (SE = 0.355). Holding all controls and firm/year fixed effects constant, changing Gap/Assets from its mean (-0.04) to g gives q(g)/q(-0.04) = exp(1.23 * (g - (-0.04))). For g = -0.22 (min, delta = -0.18), exp(-0.2214) = 0.801 (-19.9%, q = 1.96 vs. reported 1.47, -40.0%). Inverting the paper's reported ratio yields b_implied = ln(1.47/2.45) / (-0.18) = 2.838 (+4.53 SE above 1.23). For g = 0 (delta = +0.04), exp(0.0492) = 1.050 (+5.0% vs. reported +11%, b_implied = 2.705, +4.16 SE). For g = 0.02 (+3 SD, delta = +0.06), exp(0.0738) = 1.077 (+7.7% vs. reported +18%, b_implied = 2.810, +4.45 SE). Checking the nonlinear form log(1 + 1.23 * g) from Eqs. (5)-(6) still yields -23.3% at min, +5.2% at zero, and +7.8% at +3 SD — all roughly half the reported effects. Note that Table 1 also confirms SD(Gap/Assets) = 0.02 (and Discussion explicitly uses 0.02 - (-0.04) = 3 SD).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_model8_econ_sig.py
```
- **Observed Summary:** All 9 reported economic significance points imply slopes of 2.391 to 3.159 (+3.27 to +5.43 SE above Model 8 b = 1.23, SE = 0.355); both linear-in-log and nonlinear log(1+b*g) formulas produce roughly half the reported percentage changes.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In both the Results and Discussion sections, the authors report economic significance numbers calculated from Table 2 Model 8 (DV: Log Tobin's q; Gap/Assets = 1.23***, SE = 0.355) while holding all other variables at their sample means (Table 1: Gap/Assets mean = -0.04, SD = 0.02, min = -0.22). Across every reported evaluation point, the implied change in Log(Tobin's q) per unit change in Gap/Assets is 2.39 to 3.16 (roughly 2.3x larger than 1.23, and 3.3 to 5.4 standard errors above it). Because holding controls and fixed effects constant cancels them out in ratios, this discrepancy holds regardless of the baseline intercept or fixed-effect level, and it also fails under the nonlinear log(1 + θ1 * Gap) functional form from Equations (5)-(6). For example, moving from the mean gap (-0.04) to the minimum (-0.22) reduces predicted Tobin's q by -19.9% (linear in logs) or -23.3% (nonlinear form), not the reported -40% (1.47 vs. 2.45). The qualitative finding (a statistically significant positive association between the signed gap and Log Tobin's q) remains intact, so this is a major magnitude distortion rather than a critical reversal.
  - **Anchor (Results (Economic significance of Model 8), `text`):**
    > When the gap takes its mean value, Tobin’s q is 22.5 percent higher than the average (2.45 vs. 2). An increase in the gap by one standard deviation is associated with a Tobin’s q that is 28.5 percent higher than the average (2.57 vs. 2). On the other hand, a decrease in the gap by one standard deviation is associated with a Tobin’s q 15 percent higher than the average (2.3 vs. 2); by two standard deviations, it is 9.5 percent higher; by three, it is 3 percent higher. The breaking point happens when we decrease the gap by four standard deviations: Tobin’s q is 3 percent lower than the average (1.94 vs. 2); by five, it is 8 percent lower (1.84 vs. 2). At the minimum value of the gap (when internal actions completely outweigh external ones), Tobin’s q is 26.5 percent lower than the average (1.47 vs. 2).
  - **Anchor (Discussion and Conclusions, `text`):**
    > What is important is that the greatest gap between internal and external actions (i.e., at the minimum value of the gap) is associated with a market value 26.5 percent lower than the average (40% lower than the market value at the mean value of the gap). On the other hand, when the gap is equal to zero, the market value is 36.5 percent higher than the average (11% higher than the market value at the mean value of the gap), and in very few cases when external actions outweigh internal ones (i.e., gap value at 0.02 or plus three standard deviations above the mean), the market value is 45 percent higher than the average (18% higher than the market value at the mean value of the gap).
  - **Anchor (Table 2, Model (8), `table`):**
    > Gap/Assets |  |  |  |  |  | (0.38) | (0.4) | 1.23***
    > (0.355) | 0.997***
    > (0.38)
  - **Verification Command (`analysis`):** `python3 verify_model8_econ_sig.py` (exit `0` — All 9 reported economic significance points imply slopes of 2.391 to 3.159 (+3.27 to +5.43 SE above Model 8 b = 1.23, SE = 0.355); both linear-in-log and nonlinear log(1+b*g) formulas produce roughly half the reported percentage changes.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently confirmed — and reverse-engineered the exact root cause! The dependent variable in Table 2 is natural log Tobin's q (confirmed by the paper stating 'mean of its log is 0.55', consistent with E[ln Q] ≈ ln(2) - 0.5*ln(1+(1.32/2)^2) = 0.512, whereas log10(2) = 0.301). When back-transforming Model 8's predictions to Tobin's q levels, the authors mistakenly used base-10 exponentiation 10^(ŷ) instead of natural exponentiation exp(ŷ): 10^(1.23 * ΔGap) = exp(2.832 * ΔGap), inflating every reported effect by a factor of ln(10) ≈ 2.30. Applying 10^(1.23 * (g - (-0.04))) * 2.45 reproduces every single reported figure to within 0.01–0.02 (min: 1.47 vs 1.47; -5 SD: 1.85 vs 1.84; -4 SD: 1.95 vs 1.94; -3 SD: 2.07 vs 2.06; -2 SD: 2.19 vs 2.19; -1 SD: 2.32 vs 2.30; +1 SD: 2.59 vs 2.57; 0: 2.74 vs 2.73; +3 SD: 2.90 vs 2.90). Moreover, evaluating Table 2 Model 8's linear predictor at Table 1 sample means gives ŷ = 0.3921, where 10^0.3921 = 2.47 (matching the paper's 2.45) rather than exp(0.3921) = 1.48. This is an unmistakable, reproducible major magnitude error; the qualitative sign and statistical significance of Model 8's coefficient remain unchanged.
  - **Anchor (Results (descriptive statistics), `text`):**
    > The average Tobin’s q is 2 with a standard deviation of 1.32 (the mean of its log is 0.55).


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
