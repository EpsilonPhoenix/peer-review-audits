# Audit Report: Contributions to accelerating atmospheric CO 2 growth from economic activity, carbon intensity, and efficiency of natural sinks

## Executive Summary

- **Paper ID:** `10_1073_pnas_0702737104_4c7196ff2d`
- **Status:** `completed`
- **Authors:** Josep G. Canadell, Corinne Le Quéré, Michael Raupach, Christopher B. Field, Erik T. Buitenhuis, Philippe Ciais, Thomas J. Conway, Nathan P. Gillett, Richard A. Houghton, Gregg H. Marland
- **Year:** 2007
- **Venue:** Proceedings of the National Academy of Sciences
- **Discipline:** Physical Sciences
- **DOI:** `10.1073/pnas.0702737104`
- **PMCID:** `PMC2141868`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Observational time-series accounting, AR(1) trend estimation with 1,000-member Monte Carlo ensemble significance testing, and counterfactual trend extrapolation attribution decomposition
- **Generated At:** 2026-12-28 21:49:49 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 6 total (5 passed, 1 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 2 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 2 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Results and Discussion (CO2 Emissions), Table 1] (Tables: table_1): The proportional growth rate of fossil fuel and cement CO2 emissions (FFoss) accelerated from 1.3% y^-1 in 1990–1999 to 3.3% y^-1 in 2000–2006, with total anthropogenic emissions averaging 9.1 PgC y^-1 in 2000–2006.
  > comparing the 1990s with 2000–2006, the emissions growth rate increased
- **`C2`** [Results and Discussion (Carbon Intensity of the Global Economy); Methods (Attribution); Table 1] (Tables: table_1): Carbon intensity of global economic activity (FFoss/GWP) declined at ~1.3% per year during 1970–2000 (from 0.35 to 0.24 kgC/USD), but reversed to an increase of ~0.3% per year after 2000, producing an excess emission of 0.405 ± 0.143 PgC y^-1 relative to the extrapolated trend.
  > In the 3 decades before 2000, the carbon intensity of GWPl declined from 0.35 kilograms of carbon (kgC)/dollar in 1970 to 0.24 kgC/dollar in 2000.
- **`C3`** [Abstract; Results and Discussion (Natural Sinks and CO2 Airborne Fraction); Methods (Trend in AF); Table 1] (Tables: table_1): Over 1959–2006, the proportional trend in the airborne fraction (AF) of CO2 emissions was +0.25 ± 0.21% y^-1 (noise-reduced monthly series, P = 0.89 for trend > 0), compared to 0.24 ± 0.33% y^-1 (P = 0.76) for annual and 0.24 ± 0.34% y^-1 (P = 0.79) for un-filtered monthly series.
  > for the noise-reduced series.
- **`C4`** [Abstract; Results and Discussion (Attribution); Methods (Attribution)] (Tables: table_1): Of the observed 1.047 PgC y^-1 increase in atmospheric CO2 growth rate between 1970–1999 and 2000–2006, 65 ± 16% is attributed to global economic activity, 17 ± 6% to increasing carbon intensity of the global economy, and 18 ± 15% to the increase in airborne fraction (AF).
  > was due to the increase in the global economy (see Methods).
- **`C5`** [Abstract; Results and Discussion (Natural Sinks and CO2 Airborne Fraction)]: Over 1959–2006, 9 of 11 coupled climate-carbon cycle models (C4MIP, SRES A2) estimate a decreasing AF with mean proportional trend -0.27 ± 0.36% y^-1, suggesting observed carbon-cycle feedbacks are occurring faster than modeled.
  > over the 1959–2006 time period, 9 of the 11 models estimate a decrease in AF

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [MEDIUM] Non-significant airborne fraction trend (two-sided p = 0.234; one-sided P = 0.89) used as a headline causal driver (`tkt_3f752c9f0538`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The paper reports P = 0.89 for the noise-reduced 1959–2006 airborne fraction (AF) proportional trend of +0.25 ± 0.21% y^-1. Under the paper's notation, P is the one-sided probability P(trend > 0) = Φ(z) rather than a conventional two-sided p-value: z = 0.25/0.21 = 1.19 gives one-sided P(>0) = 0.883 and two-sided p = 0.234 (95% CI: [-0.16, +0.66]% y^-1). The annual (z = 0.73, two-sided p = 0.467) and unfiltered monthly (z = 0.71, two-sided p = 0.480) series are even weaker. Although the authors transparently disclose that P = 0.89 falls below the conventional 0.95 threshold and report the wide 18 ± 15% attribution uncertainty (95% CI: [-11.4%, +47.4%]), the Abstract and Conclusions emphasize a 'decline in the efficiency of CO2 sinks' and 'stronger-than-expected and sooner-than-expected climate forcing' based on this statistically non-significant trend selected as the highest-significance series of three.

**Evidence Anchors:**
- **Location:** Methods (Trend in AF), p. 18869 (`text`)
> for the noise-reduced series.
- **Location:** Results and Discussion (Natural Sinks and CO2 Airborne Fraction), p. 18868 (`text`)
> Although the significance of this trend is

**Math / Logic Trace:**

Normal approximation z = estimate / SD from reported AR(1) Monte Carlo estimates: (1) annual: 0.24 / 0.33 = 0.727, P(trend>0) = 0.766 (reported 0.76), two-sided p = 0.467; (2) monthly: 0.24 / 0.34 = 0.706, P(trend>0) = 0.760 (reported 0.79), two-sided p = 0.480; (3) noise-reduced: 0.25 / 0.21 = 1.190, P(trend>0) = 0.883 (reported 0.89), two-sided p = 0.234, 95% CI [-0.16, +0.66]% y^-1. Propagating into the attribution share (18 ± 15%) gives a 95% CI of [18 - 1.96*15, 18 + 1.96*15] = [-11.4%, +47.4%], which includes zero. Furthermore, comparing the observed 1959–2006 AF trend (+0.25 ± 0.21% y^-1) against the 11-model C4MIP mean (-0.27 ± 0.36% y^-1) yields z = 0.52 / sqrt(0.21^2 + 0.36^2) = 1.25 (two-sided p = 0.21).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The paper reports P = 0.89 for the noise-reduced 1959–2006 airborne fraction (AF) proportional trend of +0.25 ± 0.21% y^-1. Under the paper's notation, P is the one-sided probability P(trend > 0) = Φ(z) rather than a conventional two-sided p-value: z = 0.25/0.21 = 1.19 gives one-sided P(>0) = 0.883 and two-sided p = 0.234 (95% CI: [-0.16, +0.66]% y^-1). The annual (z = 0.73, two-sided p = 0.467) and unfiltered monthly (z = 0.71, two-sided p = 0.480) series are even weaker. Although the authors transparently disclose that P = 0.89 falls below the conventional 0.95 threshold and report the wide 18 ± 15% attribution uncertainty (95% CI: [-11.4%, +47.4%]), the Abstract and Conclusions emphasize a 'decline in the efficiency of CO2 sinks' and 'stronger-than-expected and sooner-than-expected climate forcing' based on this statistically non-significant trend selected as the highest-significance series of three.
  - **Anchor (Methods (Trend in AF), p. 18869, `text`):**
    > for the noise-reduced series.
  - **Anchor (Results and Discussion (Natural Sinks and CO2 Airborne Fraction), p. 18868, `text`):**
    > Although the significance of this trend is
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** The statistical calculation (z = 1.19, one-sided P = 0.883 vs two-sided p = 0.234; 95% attribution CI [-11.4%, +47.4%]) is mathematically accurate and worth noting as a limitation, but framing it as a major 'non_significant_spin' violation overstates the flaw. The authors transparently report all three time series (annual P = 0.76, monthly P = 0.79, noise-reduced P = 0.89), explicitly state that P = 0.89 falls below the conventional 0.95 criterion, and place the wide uncertainty (±15%) directly next to the 18% attribution in the Abstract. Furthermore, removing known ENSO and volcanic variability before trend estimation is standard practice in carbon-cycle time-series analysis rather than arbitrary p-hacking, and the three point estimates are nearly identical (0.24, 0.24, and 0.25% y^-1).
  - **Anchor (Results and Discussion (Natural Sinks and CO2 Airborne Fraction), p. 18868, `text`):**
    > Although the significance of this trend is
  - **Anchor (Methods (Trend in AF), p. 18869, `text`):**
    > the removal of natural variability, which does not
- **R3 — `reviewer` (gemini-4-helium-medium):** `CHALLENGED` → `DEFENDED`
  - **Rationale:** While the Meta-Reviewer correctly notes that removing ENSO/volcanic noise is standard practice and that Results discloses P = 0.89 < 0.95, two NEW evidentiary facts confirm that the statistical strength of the AF trend is overstated in the paper's framing: (1) In the Abstract, the authors invoke 'stronger-than-expected and sooner-than-expected climate forcing' while presenting 'P = 0.89' without clarifying that P denotes a one-sided probability P(trend > 0) rather than a conventional p-value, and without noting that it falls below the 0.95 threshold (that caveat appears only on p. 18868). (2) In Methods (Data Uncertainty), the paper asserts that the trend in annual AF exceeds the 9% annual uncertainty after 36 years within a 48-year record, treating the cumulative linear signal as exceeding single-year uncertainty even though the annual AR(1) trend estimate itself is 0.24 ± 0.33% y^-1 (two-sided p = 0.467) and the model-vs-observation gap is only z = 1.25 (two-sided p = 0.21). The core empirical point stands—this is a real statistical overstatement worth flagging at minor/medium severity rather than dismissing.
  - **Anchor (Abstract, p. 18866, `text`):**
    > All of these changes characterize a carbon cycle that is generating
  - **Anchor (Methods (Data Uncertainty), p. 18869, `text`):**
    > exceeds the uncertainty in the annual AF after 36 years
- **R4 — `meta_reviewer` (gemini-4-helium-medium):** `DEFENDED` → `CONSENSUS_FLAW`
  - **Rationale:** The statistical calculations are undisputed across both rounds: the noise-reduced 1959–2006 airborne fraction trend (+0.25 ± 0.21% y^-1) has z = 1.19, corresponding to one-sided P(>0) = 0.883 (reported 0.89) and two-sided p = 0.234, with an attribution 95% CI spanning [-11.4%, +47.4%], while the observed-minus-C4MIP difference is z = 1.25 (two-sided p = 0.21). Although the authors deserve credit for disclosing P = 0.89 < 0.95 inside Results and reporting the wide ±15% uncertainty, the Abstract presents 'P = 0.89' without clarifying its one-sided definition alongside headline claims of 'stronger-than-expected and sooner-than-expected climate forcing', and Methods compares the cumulative trend against single-year 9% uncertainty despite the non-significant annual AR(1) trend (0.24 ± 0.33% y^-1, two-sided p = 0.467). Confirmed as a substantive statistical-framing flaw (medium/minor severity; does not overturn the emissions-growth findings).
  - **Anchor (Abstract, p. 18866, `text`):**
    > All of these changes characterize a carbon cycle that is generating
  - **Anchor (Methods (Data Uncertainty), p. 18869, `text`):**
    > exceeds the uncertainty in the annual AF after 36 years

### [LOW] Omitted airborne fraction (AF ≈ 0.45) factor in Methods prose formula for AF attribution (`tkt_849dc83a80d2`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In the Methods attribution section, the paper states that the excess atmospheric CO2 growth rate from the rising airborne fraction (0.19 ± 0.16 PgC y^-1, or 18 ± 15% of 1.047 PgC y^-1) is obtained by multiplying the proportional trend in AF (0.25 ± 0.21% y^-1) by 18.5 years and by total emissions (9.1 PgC y^-1). Performing that literal multiplication yields 0.4209 PgC y^-1 (40.2%), more than double the reported value. The reported result (0.1894 ± 0.1591 PgC y^-1) is numerically correct only because the authors implicitly included the mean airborne fraction factor (AF = 0.45) needed to convert a proportional AF trend [(1/AF) dAF/dt] into an absolute change in AF.

**Evidence Anchors:**
- **Location:** Methods (Attribution of Factors Driving the Atmospheric CO2 Growth Rate), p. 18870 (`text`)
> between 1970–1999 and 2000–2006 (18.5 years) and then by the total
- **Location:** Methods (Attribution of Factors Driving the Atmospheric CO2 Growth Rate), p. 18870 (`text`)
> excess CO2 growth rate due to the increase in AF.

**Math / Logic Trace:**

Literal prose formula: 0.0025 y^-1 * 18.5 y * 9.1 PgC y^-1 = 0.420875 PgC y^-1 (40.2% of 1.047 PgC y^-1). Because Table 1 defines the trend as the proportional trend (1/AF) dAF/dt, the absolute change is dAF = AF * [(1/AF) dAF/dt] * dt. Multiplying by mean AF = 0.45 yields 0.0025 * 18.5 * 9.1 * 0.45 = 0.1894 PgC y^-1 (SD = 0.0021 * 18.5 * 9.1 * 0.45 = 0.1591 PgC y^-1), matching the reported 0.19 ± 0.16 PgC y^-1 (18.1 ± 15.2%, reported 18 ± 15%).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In the Methods attribution section, the paper states that the excess atmospheric CO2 growth rate from the rising airborne fraction (0.19 ± 0.16 PgC y^-1, or 18 ± 15% of 1.047 PgC y^-1) is obtained by multiplying the proportional trend in AF (0.25 ± 0.21% y^-1) by 18.5 years and by total emissions (9.1 PgC y^-1). Performing that literal multiplication yields 0.4209 PgC y^-1 (40.2%), more than double the reported value. The reported result (0.1894 ± 0.1591 PgC y^-1) is numerically correct only because the authors implicitly included the mean airborne fraction factor (AF = 0.45) needed to convert a proportional AF trend [(1/AF) dAF/dt] into an absolute change in AF.
  - **Anchor (Methods (Attribution of Factors Driving the Atmospheric CO2 Growth Rate), p. 18870, `text`):**
    > between 1970–1999 and 2000–2006 (18.5 years) and then by the total
  - **Anchor (Methods (Attribution of Factors Driving the Atmospheric CO2 Growth Rate), p. 18870, `text`):**
    > excess CO2 growth rate due to the increase in AF.
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against the Methods prose and Table 1. Multiplying the proportional AF trend (0.0025 y^-1) by the midpoint interval (18.5 y) and total emissions (9.1 PgC y^-1) gives 0.4209 PgC y^-1 (40.2% of 1.047 PgC y^-1), not the reported 0.19 ± 0.16 PgC y^-1 (18 ± 15%). The reported value matches only when multiplied by the 2000–2006 mean AF (0.45): 0.0025 * 18.5 * 9.1 * 0.45 = 0.1894 ± 0.1591 PgC y^-1. This is a genuine minor prose omission of the AF factor; the numerical result itself is correct.
  - **Anchor (Methods (Attribution), p. 18870, `text`):**
    > between 1970–1999 and 2000–2006 (18.5 years) and then by the total


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
