# Audit Report: Environmental, Social and Governance (ESG) Scores and Financial Performance of Multilatinas: Moderating Effects of Geographic International Diversification and Financial Slack

## Executive Summary

- **Paper ID:** `10_1007_s10551_019_04177_w_c9d4f4fd02`
- **Status:** `completed`
- **Authors:** Eduardo Alexander Duque Grisales, Javier Aguilera‐Caracuel
- **Year:** 2019
- **Venue:** Journal of Business Ethics
- **Discipline:** Social Sciences
- **DOI:** `10.1007/s10551-019-04177-w`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Observational panel-data regression: Hausman-selected random-effects models (104 firms, 520 firm-years, 2011-2015) of ROA on ESG/E/S/G scores with industry, country, size (LogSales), leverage and GDP controls, plus multiplicative moderation terms for financial slack and geographic international diversification; no instrumental-variable, quasi-experimental or randomised identification
- **Generated At:** 2026-12-18 02:54:18 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 4 total (4 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 4 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 4 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Results section, 'ESG Performance and FP', Model I (H1), Table 2] (Tables: Table 2): Higher overall ESG score is negatively associated with financial performance (ROA) for Latin American multinationals, 2011-2015 (H1 supported).
  > Our results show that achieving a high ESG
score leads to worse FP (β = − 0.001; p < 0.05), supporting
Hypothesis H1.
- **`C2`** [Results section, 'ESG Performance and FP', Models II-IV (H1a/H1b/H1c), Table 2] (Tables: Table 2): Each ESG sub-dimension is separately negatively associated with financial performance (ROA): environmental (H1a), social (H1b, strongest coefficient) and governance (H1c).
  > Our results show that the relationship between the E scores and FP of the multilatinas in our
sample is negative and statistically signiicant (β = − 0.001;
p < 0.05), supporting Hypothesis H1a.
- **`C3`** [Results section, 'Moderating Role of FS and FP', Models V-VIII (H2/H2a/H2b/H2c), Table 3, Figs. 2-5] (Tables: Table 3): Financial slack moderates (weakens and reverses) the negative ESG-performance relationship, and similarly for the E, S and G sub-dimensions (H2, H2a, H2b, H2c supported).
  > observed linkages between irms’ ESG
scores and FP become positive (β = 0.001; p < 0.05). This
result suggests that high levels of FS in multilatinas allow
them to adopt advanced ESG practices, improving their FP
(see Fig. 2). Hypothesis H2 is thus accepted.
- **`C4`** [Results section, 'Diversification and FP', Models IX, X and XII (H3/H3a/H3c), Table 4, Figs. 6, 7 and 9] (Tables: Table 4): Geographic international diversification moderates (weakens/reverses) the negative ESG-performance relationship overall and for the environmental and governance dimensions (H3, H3a, H3c supported).
  > In Model IX, we see the moderating efect of GID on
the relationship of ESG scores to FP (β = 0.001; p < 0.05).
This result allows us to accept Hypothesis H3.
- **`C5`** [Results section, 'Diversification and FP', Model XI (H3b), Table 4, Fig. 8] (Tables: Table 4): Geographic international diversification does not moderate the relationship between the social (S) score and financial performance (H3b not supported) - a null result distinct from the other dimensions.
  > does not provide enough statistical
support for Hypothesis H3b. That is, a irm’s GID does not
moderate the relationship between its S score and FP for our
sample of irms, as Fig. 8 shows.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 4)

### [HIGH] Table 2 coefficients are inconsistent with Table 1 means and the stated sample size (`tkt_85e64ffe51c9`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 2 reports regressions estimated on 520 firm-years whose average return on assets (ROA) is 0.069 in Table 1. Any regression with an intercept fitted to that sample must reproduce 0.069 when the printed coefficients are evaluated at the Table 1 sample means. Model II does so (0.070), but Model I gives 0.435, Model III gives -0.089 and Model IV gives 0.253. The gaps are far larger than can be explained by rounding of the printed three-decimal coefficients and means. At least one printed number in each of Models I, III and IV is therefore wrong - for example the unusually precise constant in Model I or the sign-flipped Brazil (C1) coefficient in Model IV - so the size and reliability of the headline ESG effects in those models cannot be verified from the table as printed.

**Evidence Anchors:**
- **Location:** Table 2, Model I constant (`table`, file `parsed/paper.md`)
> 0.120 (0.051)*
- **Location:** Table 2, Model I ESG score row (`table`, file `parsed/paper.md`)
> − 0.001 (0.000)**
- **Location:** Table 2, Model II constant (the model that does reproduce the mean) (`table`, file `parsed/paper.md`)
> − 0.261 (0.184)
- **Location:** Table 2, Model III S score row (`table`, file `parsed/paper.md`)
> − 0.004 (0.000)**
- **Location:** Table 2, Model IV C1 row, printed with a positive sign unlike Models I-III (`table`, file `parsed/paper.md`)
> 0.152 (0.094)*
- **Location:** Table 2, Model IV G score row (`table`, file `parsed/paper.md`)
> − 0.000 (0.000)*
- **Location:** Table 2 footnote (`table`, file `parsed/paper.md`)
> Number of observations (n) = 520; number of groups (multilatinas) = 104
- **Location:** Table 1, ROA mean (`table`, file `parsed/paper.md`)
> 0.069

**Math / Logic Trace:**

For an intercept model estimated by ordinary least squares, pooled estimation or balanced-panel random-effects GLS on the stated sample, the intercept first-order condition implies that residuals sum to zero, so the fitted value at the sample means of all regressors equals the sample mean of ROA, 0.069. Evaluating the printed Table 2 coefficients at the printed Table 1 means gives Model I 0.4348, Model II 0.0704, Model III -0.0887 and Model IV 0.2531. Allowing every coefficient and mean its full three-decimal rounding interval (+-0.0005 each) gives intervals of roughly [0.40, 0.47], [0.04, 0.10], [-0.13, -0.05] and [0.21, 0.29] respectively. Only Model II (and, in extended checks, Model XI) contains 0.069; Models I, III and IV exclude it by 0.33, 0.12 and 0.14 or more. The printed coefficient sets for I, III and IV therefore cannot jointly be the estimates from the stated 520-observation sample, regardless of which individual entry was mistranscribed.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 2 reports regressions estimated on 520 firm-years whose average return on assets (ROA) is 0.069 in Table 1. Any regression with an intercept fitted to that sample must reproduce 0.069 when the printed coefficients are evaluated at the Table 1 sample means. Model II does so (0.070), but Model I gives 0.435, Model III gives -0.089 and Model IV gives 0.253. The gaps are far larger than can be explained by rounding of the printed three-decimal coefficients and means. At least one printed number in each of Models I, III and IV is therefore wrong - for example the unusually precise constant in Model I or the sign-flipped Brazil (C1) coefficient in Model IV - so the size and reliability of the headline ESG effects in those models cannot be verified from the table as printed.
  - **Anchor (Table 2, Model I constant, `table`, `parsed/paper.md`):**
    > 0.120 (0.051)*
  - **Anchor (Table 2, Model I ESG score row, `table`, `parsed/paper.md`):**
    > − 0.001 (0.000)**
  - **Anchor (Table 2, Model II constant (the model that does reproduce the mean), `table`, `parsed/paper.md`):**
    > − 0.261 (0.184)
  - **Anchor (Table 2, Model III S score row, `table`, `parsed/paper.md`):**
    > − 0.004 (0.000)**
  - **Anchor (Table 2, Model IV C1 row, printed with a positive sign unlike Models I-III, `table`, `parsed/paper.md`):**
    > 0.152 (0.094)*
  - **Anchor (Table 2, Model IV G score row, `table`, `parsed/paper.md`):**
    > − 0.000 (0.000)*
  - **Anchor (Table 2 footnote, `table`, `parsed/paper.md`):**
    > Number of observations (n) = 520; number of groups (multilatinas) = 104
  - **Anchor (Table 1, ROA mean, `table`, `parsed/paper.md`):**
    > 0.069
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed by independent recomputation and a full-text search for a defence. Table 2 is explicitly a random-effects regression on a balanced panel (104 groups x 5 years = 520 firm-years, 2011-2015). For balanced random-effects GLS the quasi-demeaned intercept condition implies the original residuals sum to zero, so the fitted value at the Table 1 sample means must equal the ROA mean 0.069. Evaluating the printed coefficients at the printed means gives Model I 0.4348 with rounding interval [0.398, 0.472], Model II 0.0704 [0.037, 0.104], Model III -0.0887 [-0.126, -0.051] and Model IV 0.2531 [0.213, 0.293]; only Model II contains 0.069. No footnote, the Discussion or the Limitations mentions centring, rescaling or a different estimation sample, and Model II matching almost exactly on the raw variable scale rules out a rescaling defence. Substituting the text sector shares (S22 15.38%, S48 6.73%) for the misprinted Table 1 sector means moves the four predictions by at most 0.002 and changes nothing. At least one printed entry in each of Models I, III and IV is therefore wrong, so those headline ESG effects cannot be verified from the table as printed.
  - **Anchor (Table 2, Model I constant, `table`, `parsed/paper.md`):**
    > 0.120 (0.051)*
  - **Anchor (Table 2, Model I ESG score row, `table`, `parsed/paper.md`):**
    > − 0.001 (0.000)**
  - **Anchor (Table 2, Model II constant (the model that does reproduce the mean), `table`, `parsed/paper.md`):**
    > − 0.261 (0.184)
  - **Anchor (Table 2, Model III S score row, `table`, `parsed/paper.md`):**
    > − 0.004 (0.000)**
  - **Anchor (Table 2, Model IV C1 row, printed with a positive sign unlike Models I-III, `table`, `parsed/paper.md`):**
    > 0.152 (0.094)*
  - **Anchor (Table 2, Model IV G score row, `table`, `parsed/paper.md`):**
    > − 0.000 (0.000)*
  - **Anchor (Table 2 footnote, `table`, `parsed/paper.md`):**
    > Number of observations (n) = 520; number of groups (multilatinas) = 104
  - **Anchor (Table 1, ROA mean, `table`, `parsed/paper.md`):**
    > 0.069
  - **Anchor (Results text introducing Table 2 as random-effects regressions, `table`, `parsed/paper.md`):**
    > Table 2 shows the results of the random efects regression

### [HIGH] Table 1 sector correlation rows duplicate country rows, and country correlations violate the mutually-exclusive dummy formula (`tkt_12de4d736860`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Table 1, the five sector rows for S23, S31, S44, S48 and S52 repeat the correlations of the C3, C4, C5, S21 and S22 rows exactly for the first ten variables (50 identical values), even though the sector and country variables have different means and measure different things. Sector-sector correlations in the continuation of Table 1 match the values mathematically forced for mutually exclusive sector dummies, so the duplicated first block cannot be correct for both row sets. The country rows are also impossible as printed: the five country shares sum to 0.999 and each firm has one headquarters country, which forces correlations such as -0.432 for Brazil-Chile and -0.475 for Brazil-Mexico, whereas Table 1 prints -0.118 and -0.174. The printed sector means also sum to only 0.942 and contradict the text, which gives utilities (S22) as 15.38% and transportation (S48) as 6.73% rather than the table's 11.5% and 4.8%. The descriptive statistics and the claim that correlations are low enough to rule out collinearity therefore cannot be relied on as printed.

**Evidence Anchors:**
- **Location:** Table 1, row 13 C3, first correlations (`table`, file `parsed/paper.md`)
> 13. C3 0.115 0.320 − 0.054 0.082 0.063 0.057 0.087* − 0.090* 0.011 − 0.055 − 0.053
- **Location:** Table 1, row 18 S23, first correlations repeating row 13 (`table`, file `parsed/paper.md`)
> 18. S23 0.058 0.233 − 0.054 0.082 0.063 0.057 0.087* − 0.090* 0.011 − 0.055 − 0.053
- **Location:** Table 1, row 12 C2 correlation with C1 (printed -0.118, forced value -0.432) (`table`, file `parsed/paper.md`)
> − 0.118**
- **Location:** Methods text defining the country dummy variables (`table`, file `parsed/paper.md`)
> when a company is located in a speciic country and as 0 for
- **Location:** Text giving sector shares, contradicting Table 1 mean 0.115 for S22 (`table`, file `parsed/paper.md`)
> 15.38% utilities (S22)
- **Location:** Text giving sector shares, contradicting Table 1 mean 0.048 for S48 (`table`, file `parsed/paper.md`)
> 6.73% transportation (S48)
- **Location:** Table 1 caption (`table`, file `parsed/paper.md`)
> Table 1 Correlation matrix and summary statistics

**Math / Logic Trace:**

Step 1 (duplication): comparing printed rows 13-17 with rows 18-22 for variables 1-10 gives 10/10 identical entries for every pair (C3=S23, C4=S31, C5=S44, S21=S48, S22=S52), 50/50 in total, despite different printed means (e.g. C3 mean 0.115 vs S23 mean 0.058). Two different binary variables cannot share all ten correlations to three decimals; one block is a copy of the other. Step 2 (forced dummy correlations): for mutually exclusive binary variables with shares p and q, the correlation is exactly -sqrt(pq/((1-p)(1-q))). The five country shares (0.471, 0.173, 0.115, 0.202, 0.038) sum to 0.999, so this formula applies. It predicts C1-C2 -0.432 (printed -0.118, discrepancy 0.314), C1-C4 -0.475 (printed -0.174, discrepancy 0.301) and C4-C5 -0.100 (printed -0.276); the largest discrepancy across the ten country pairs is 0.314. By contrast all 21 sector-sector pairs match the same formula to rounding, confirming both the formula and that the country block is wrong. Step 3 (shares): printed sector means sum to 0.942, not 1.000, and S22/S48 means (0.115/0.048) contradict the text shares (15.38%/6.73%).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 1, the five sector rows for S23, S31, S44, S48 and S52 repeat the correlations of the C3, C4, C5, S21 and S22 rows exactly for the first ten variables (50 identical values), even though the sector and country variables have different means and measure different things. Sector-sector correlations in the continuation of Table 1 match the values mathematically forced for mutually exclusive sector dummies, so the duplicated first block cannot be correct for both row sets. The country rows are also impossible as printed: the five country shares sum to 0.999 and each firm has one headquarters country, which forces correlations such as -0.432 for Brazil-Chile and -0.475 for Brazil-Mexico, whereas Table 1 prints -0.118 and -0.174. The printed sector means also sum to only 0.942 and contradict the text, which gives utilities (S22) as 15.38% and transportation (S48) as 6.73% rather than the table's 11.5% and 4.8%. The descriptive statistics and the claim that correlations are low enough to rule out collinearity therefore cannot be relied on as printed.
  - **Anchor (Table 1, row 13 C3, first correlations, `table`, `parsed/paper.md`):**
    > 13. C3 0.115 0.320 − 0.054 0.082 0.063 0.057 0.087* − 0.090* 0.011 − 0.055 − 0.053
  - **Anchor (Table 1, row 18 S23, first correlations repeating row 13, `table`, `parsed/paper.md`):**
    > 18. S23 0.058 0.233 − 0.054 0.082 0.063 0.057 0.087* − 0.090* 0.011 − 0.055 − 0.053
  - **Anchor (Table 1, row 12 C2 correlation with C1 (printed -0.118, forced value -0.432), `table`, `parsed/paper.md`):**
    > − 0.118**
  - **Anchor (Methods text defining the country dummy variables, `table`, `parsed/paper.md`):**
    > when a company is located in a speciic country and as 0 for
  - **Anchor (Text giving sector shares, contradicting Table 1 mean 0.115 for S22, `table`, `parsed/paper.md`):**
    > 15.38% utilities (S22)
  - **Anchor (Text giving sector shares, contradicting Table 1 mean 0.048 for S48, `table`, `parsed/paper.md`):**
    > 6.73% transportation (S48)
  - **Anchor (Table 1 caption, `table`, `parsed/paper.md`):**
    > Table 1 Correlation matrix and summary statistics
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed. In Table 1 the five sector rows S23, S31, S44, S48 and S52 repeat the correlations of the C3, C4, C5, S21 and S22 rows exactly for the first ten variables (50 of 50 identical values) despite different means and different meanings; two distinct binary variables cannot share all ten correlations to three decimals, so one block is a copy of the other. The sector-sector correlations in the continuation of Table 1 do match the values forced for mutually exclusive dummies using the printed sector means (for example S31-S21 -0.174 and S23-S22 -0.089), whereas the country-country values do not: the five country means sum to 0.999 for headquarters countries, which forces C1-C2 to -0.432 (printed -0.118) and C1-C4 to -0.475 (printed -0.174). The printed sector means also sum to only 0.942 and contradict the text shares (utilities S22 15.38% in the text versus 0.115 in the table; transportation S48 6.73% versus 0.048). No footnote, appendix, Discussion or Limitations passage explains any of this; the text claim that the correlations are low enough to rule out collinearity therefore rests on a matrix that cannot be correct as printed.
  - **Anchor (Table 1, row 13 C3, first correlations, `table`, `parsed/paper.md`):**
    > 13. C3 0.115 0.320 − 0.054 0.082 0.063 0.057 0.087* − 0.090* 0.011 − 0.055 − 0.053
  - **Anchor (Table 1, row 18 S23, first correlations repeating row 13, `table`, `parsed/paper.md`):**
    > 18. S23 0.058 0.233 − 0.054 0.082 0.063 0.057 0.087* − 0.090* 0.011 − 0.055 − 0.053
  - **Anchor (Table 1, row 12 C2 correlation with C1 (printed -0.118, forced value -0.432), `table`, `parsed/paper.md`):**
    > − 0.118**
  - **Anchor (Methods text defining the country dummy variables, `text`, `parsed/paper.md`):**
    > when a company is located in a speciic country and as 0 for
  - **Anchor (Text giving sector shares, contradicting Table 1 mean 0.115 for S22, `text`, `parsed/paper.md`):**
    > 15.38% utilities (S22)
  - **Anchor (Text giving sector shares, contradicting Table 1 mean 0.048 for S48, `text`, `parsed/paper.md`):**
    > 6.73% transportation (S48)
  - **Anchor (Table 1 caption, `table`, `parsed/paper.md`):**
    > Table 1 Correlation matrix and summary statistics
  - **Anchor (Text giving sector shares, `text`, `parsed/paper.md`):**
    > 22.1% manufacturing (S31)

### [HIGH] Tables 3 and 4 moderation coefficients also fail the sample-mean identity (`tkt_9ef761c6e293`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `meta_reviewer` / `muse-ember-1.1-max`

**Summary:** The same impossibility found in Table 2 extends to the financial-slack and geographic-diversification moderation models in Tables 3 and 4, which carry hypotheses H2-H2c and H3/H3a/H3c. Each table states n=520 and 104 groups, so on the balanced panel the printed coefficients evaluated at the sample means must reproduce the Table 1 ROA mean of 0.069; for interaction terms the mean of the product is mean(X)*mean(Z)+cov(X,Z), taken from Table 1 correlations and standard deviations. Under the model as described (raw multiplicative term; no centring is stated anywhere) the predictions are Model V 0.216, VI 0.261, VII 0.107 and VIII 0.176 in Table 3 and Models 9-12: 0.170, 0.153, 0.069 and 0.158 in Table 4. After allowing full rounding of every printed number, only Models VII and XI contain 0.069. Models VI and VIII (and Models 9, 10 and 12) still exclude 0.069 even under a centred-product variant that the paper never states. At least one printed coefficient in most moderation models is therefore wrong, and the headline moderation effects cannot be verified from Tables 3 and 4 as printed.

**Evidence Anchors:**
- **Location:** Table 3, Model V constant (`table`, file `parsed/paper.md`)
> − 0.178 (0.184)
- **Location:** Table 3, Model VI constant (`table`, file `parsed/paper.md`)
> − 0.161 (0.162)
- **Location:** Table 3, Model VI S21 row (`table`, file `parsed/paper.md`)
> 0.073 (0.019)***
- **Location:** Table 3, Model VIII constant (`table`, file `parsed/paper.md`)
> − 0.239 (0.182)
- **Location:** Table 3, Model VIII Slack row (`table`, file `parsed/paper.md`)
> 0.014 (0.003)***
- **Location:** Table 3, E score x slack row (`table`, file `parsed/paper.md`)
> 0.0005 (0.000)**
- **Location:** Table 3, G score x slack row (`table`, file `parsed/paper.md`)
> 0.0005 (0.00)***
- **Location:** Table 4, Model 9 constant (`table`, file `parsed/paper.md`)
> − 0.212 (0.186)
- **Location:** Table 4, Model 12 constant (`table`, file `parsed/paper.md`)
> − 0.288 (0.185)
- **Location:** Table 4, Model 10 GID row (`table`, file `parsed/paper.md`)
> 0.021 (0.012)*
- **Location:** Table 3 footnote (`table`, file `parsed/paper.md`)
> Number of observations (n) = 520; number of groups (Multilatinas) = 104
- **Location:** Table 1, ROA mean (`table`, file `parsed/paper.md`)
> 0.069

**Math / Logic Trace:**

Step 1 (identity): balanced panel (104 firms x 5 years = 520) random-effects GLS residuals sum to zero, so const + sum(beta_k * mean_k) + beta_interaction * E[focal*moderator] must equal mean ROA 0.069, with E[focal*moderator] = mean_focal*mean_moderator + corr*SD_focal*SD_moderator from Table 1 (for example E[ESG*Slack]=101.89, E[E*Slack]=92.85, E[G*Slack]=113.04, E[ESG*GID]=53.16, E[E*GID]=48.10, E[S*GID]=54.26, E[G*GID]=59.18). Step 2 (raw-product predictions with full rounding intervals): Table 3 V 0.2156 [0.1270,0.3041], VI 0.2613 [0.2463,0.2763], VII 0.1070 [0.0635,0.1506], VIII 0.1756 [0.1588,0.1924]; Table 4 Model 9 0.1698 [0.1061,0.2336], Model 10 0.1528 [0.1187,0.1868], Model 11 0.0687 [0.0280,0.1093], Model 12 0.1575 [0.1172,0.1978]. Only VII and XI contain 0.069. Step 3 (centring sensitivity): the paper never states centring, but replacing E[product] by cov(focal,moderator) (centred product, uncentred mains) gives VI 0.2143 [0.2039,0.2247], VIII 0.1177 [0.1065,0.1290], Model 9 0.1172 [0.0798,0.1546], Model 10 0.1054 [0.0950,0.1157] and Model 12 0.0991 [0.0880,0.1101], all still excluding 0.069, while VII and XI contain it under both readings. Model XI is the null S-by-GID model (H3b not supported), so the two models that reproduce the sample mean are exceptions, not the rule. The printed coefficient sets for the supported moderation models therefore cannot jointly be the estimates from the stated 520-observation sample.

**Deliberation Transcript (R1–R4):**
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED_BY_META`
  - **Rationale:** The same impossibility found in Table 2 extends to the financial-slack and geographic-diversification moderation models in Tables 3 and 4, which carry hypotheses H2-H2c and H3/H3a/H3c. Each table states n=520 and 104 groups, so on the balanced panel the printed coefficients evaluated at the sample means must reproduce the Table 1 ROA mean of 0.069; for interaction terms the mean of the product is mean(X)*mean(Z)+cov(X,Z), taken from Table 1 correlations and standard deviations. Under the model as described (raw multiplicative term; no centring is stated anywhere) the predictions are Model V 0.216, VI 0.261, VII 0.107 and VIII 0.176 in Table 3 and Models 9-12: 0.170, 0.153, 0.069 and 0.158 in Table 4. After allowing full rounding of every printed number, only Models VII and XI contain 0.069. Models VI and VIII (and Models 9, 10 and 12) still exclude 0.069 even under a centred-product variant that the paper never states. At least one printed coefficient in most moderation models is therefore wrong, and the headline moderation effects cannot be verified from Tables 3 and 4 as printed.
  - **Anchor (Table 3, Model V constant, `table`, `parsed/paper.md`):**
    > − 0.178 (0.184)
  - **Anchor (Table 3, Model VI constant, `table`, `parsed/paper.md`):**
    > − 0.161 (0.162)
  - **Anchor (Table 3, Model VI S21 row, `table`, `parsed/paper.md`):**
    > 0.073 (0.019)***
  - **Anchor (Table 3, Model VIII constant, `table`, `parsed/paper.md`):**
    > − 0.239 (0.182)
  - **Anchor (Table 3, Model VIII Slack row, `table`, `parsed/paper.md`):**
    > 0.014 (0.003)***
  - **Anchor (Table 3, E score x slack row, `table`, `parsed/paper.md`):**
    > 0.0005 (0.000)**
  - **Anchor (Table 3, G score x slack row, `table`, `parsed/paper.md`):**
    > 0.0005 (0.00)***
  - **Anchor (Table 4, Model 9 constant, `table`, `parsed/paper.md`):**
    > − 0.212 (0.186)
  - **Anchor (Table 4, Model 12 constant, `table`, `parsed/paper.md`):**
    > − 0.288 (0.185)
  - **Anchor (Table 4, Model 10 GID row, `table`, `parsed/paper.md`):**
    > 0.021 (0.012)*
  - **Anchor (Table 3 footnote, `table`, `parsed/paper.md`):**
    > Number of observations (n) = 520; number of groups (Multilatinas) = 104
  - **Anchor (Table 1, ROA mean, `table`, `parsed/paper.md`):**
    > 0.069
- **R3 — `reviewer` (muse-ember-1.1-max):** `PROPOSED_BY_META` → `CONSENSUS_FLAW`
  - **Rationale:** Agree, after independent recomputation rather than relying on the meta-reviewer's script. Tables 3 and 4 are described as random-effects regressions on the balanced panel of 104 firms over 2011-2015 (520 firm-years), and the moderation is described only as a multiplicative term, with no centring stated anywhere. For a balanced random-effects model with an intercept the residuals still sum to zero, so evaluating the printed coefficients at the Table 1 sample means - using mean(focal x moderator) = mean(focal)*mean(moderator) + covariance from Table 1 for the interaction - must reproduce the Table 1 average return on assets of 0.069. It does not: with full rounding allowances the raw-product predictions are Model V 0.216 [0.127, 0.304], VI 0.261 [0.222, 0.301], VII 0.107 [0.064, 0.151], VIII 0.176 [0.159, 0.192] in Table 3 and Models 9-12: 0.170 [0.106, 0.234], 0.153 [0.119, 0.187], 0.069 [0.028, 0.109] and 0.158 [0.117, 0.198] in Table 4. Only Models VII and XI, the latter being the null social-score-by-diversification model, contain 0.069. I widened the meta-reviewer's rounding allowance for Model VI's environmental coefficient (printed -0.001) and added the (n-1)/n factor for the sample covariance; the conclusion is unchanged. Substituting the sector shares given in the text for the Table 1 sector means moves every prediction by at most 0.002. Even granting unstated centring, Models VI, VIII and 9, 10 and 12 still exclude 0.069 under a centred-product reading and under a fully centred-mains reading. At least one printed coefficient in each of those six supported moderation models is therefore wrong, so the headline slack and diversification moderation effects cannot be verified from Tables 3 and 4 as printed.
  - **Anchor (Table 3, Model V constant, `table`, `parsed/paper.md`):**
    > − 0.178 (0.184)
  - **Anchor (Table 3, Model VI constant, `table`, `parsed/paper.md`):**
    > − 0.161 (0.162)
  - **Anchor (Table 3, Model VI S21 row, `table`, `parsed/paper.md`):**
    > 0.073 (0.019)***
  - **Anchor (Table 3, Model VIII constant, `table`, `parsed/paper.md`):**
    > − 0.239 (0.182)
  - **Anchor (Table 3, Model VIII Slack row, `table`, `parsed/paper.md`):**
    > 0.014 (0.003)***
  - **Anchor (Table 3, E score x slack row, `table`, `parsed/paper.md`):**
    > 0.0005 (0.000)**
  - **Anchor (Table 3, G score x slack row, `table`, `parsed/paper.md`):**
    > 0.0005 (0.00)***
  - **Anchor (Table 4, Model 9 constant, `table`, `parsed/paper.md`):**
    > − 0.212 (0.186)
  - **Anchor (Table 4, Model 12 constant, `table`, `parsed/paper.md`):**
    > − 0.288 (0.185)
  - **Anchor (Table 4, Model 10 GID row, `table`, `parsed/paper.md`):**
    > 0.021 (0.012)*
  - **Anchor (Table 3 footnote, `table`, `parsed/paper.md`):**
    > Number of observations (n) = 520; number of groups (Multilatinas) = 104
  - **Anchor (Table 1, ROA mean, `table`, `parsed/paper.md`):**
    > 0.069
  - **Anchor (Results text introducing Table 3 as random-effects regressions, `text`, `parsed/paper.md`):**
    > Table 3 shows the results of the random efects regression
  - **Anchor (Results text introducing Table 4 as random-effects regressions, `text`, `parsed/paper.md`):**
    > Table 4 presents the results of the random efects regression
  - **Anchor (Methods text describing moderation as a multiplicative term with no centring stated, `text`, `parsed/paper.md`):**
    > introducing the moderating efect as a multiplicative variable
  - **Anchor (Text giving sector shares, used as an alternative to the Table 1 S22 mean in robustness check, `text`, `parsed/paper.md`):**
    > 15.38% utilities (S22)
  - **Anchor (Text giving sector shares, used as an alternative to the Table 1 S48 mean in robustness check, `text`, `parsed/paper.md`):**
    > 6.73% transportation (S48)
  - **Verification Command (`analysis`):** `python3 -c 'import math
# Independent recomputation for meta ticket tkt_9ef761c6e293 (Tables 3-4).
# Hardcoded Table 1 means/SDs/correlations and Tables 3-4 coefficients.
# Generous rounding: -0.001 (3dp) gets 0.0005 half-width even in Model VI.
n=520
factor=(n-1)/n
means={"ESG":59.624,"E":53.688,"S":61.158,"G":66.189,"Lev":3.937,"LogSales":3.449,"GDP":3.017,"C1":0.471,"C2":0.173,"C3":0.115,"C4":0.202,"S21":0.096,"S22":0.115,"S23":0.058,"S31":0.221,"S44":0.212,"S48":0.048,"Slack":1.750,"GID":0.883}
# text sector shares as alternative to Table 1 sector means
alt_means=dict(means)
alt_means.update({"S21":0.0962,"S22":0.1538,"S23":0.0577,"S31":0.221,"S44":0.2115,"S48":0.0673})
sds={"ESG":10.323,"E":14.047,"S":10.688,"G":13.177,"Slack":1.826,"GID":0.479}
corr={("ESG","Slack"):-0.130,("E","Slack"):-0.043,("S","Slack"):-0.184,("G","Slack"):-0.116,("ESG","GID"):0.103,("E","GID"):0.103,("S","GID"):0.050,("G","GID"):0.117}
def cov(a,b): return factor*corr[(a,b)]*sds[a]*sds[b]
def cov_half(a,b): return 0.0005*sds[a]*sds[b]+abs(corr[(a,b)])*0.0005*(sds[a]+sds[b])
def eprod(a,b): return means[a]*means[b]+cov(a,b)
def eprod_half(a,b): return cov_half(a,b)+0.0005*abs(means[a])+0.0005*abs(means[b])
models=[
 ("Table3_V",-0.178,{"S21":0.011,"S22":-0.023,"S23":-0.061,"S31":-0.085,"S44":-0.028,"S48":-0.023,"C1":-0.115,"C2":-0.014,"C3":-0.035,"C4":-0.059,"LogSales":0.041,"Lev":-0.009,"GDP":0.122,"Slack":-0.011,"ESG":-0.001},0.001,0.0005,"ESG","Slack",{}),
 ("Table3_VI",-0.161,{"S21":0.073,"S22":0.017,"S23":-0.001,"S31":-0.004,"S44":0.028,"S48":0.008,"C1":-0.071,"C2":-0.001,"C3":-0.012,"C4":-0.027,"LogSales":0.039,"Lev":-0.009,"GDP":0.124,"Slack":-0.010,"E":-0.001},0.0005,0.00005,"E","Slack",{}),
 ("Table3_VII",-0.189,{"S21":-0.004,"S22":-0.026,"S23":-0.066,"S31":-0.094,"S44":-0.037,"S48":-0.034,"C1":-0.128,"C2":-0.020,"C3":-0.044,"C4":-0.073,"LogSales":0.041,"Lev":-0.009,"GDP":0.124,"Slack":-0.007,"S":-0.001},0.0001,0.00005,"S","Slack",{}),
 ("Table3_VIII",-0.239,{"S21":0.018,"S22":-0.026,"S23":-0.065,"S31":-0.077,"S44":-0.027,"S48":-0.030,"C1":-0.143,"C2":-0.020,"C3":-0.047,"C4":-0.077,"LogSales":0.032,"Lev":-0.009,"GDP":0.139,"Slack":0.014,"G":-0.0006},0.0005,0.00005,"G","Slack",{"G":0.00005}),
 ("Table4_9",-0.212,{"S21":-0.004,"S22":-0.029,"S23":-0.029,"S31":-0.081,"S44":-0.021,"S48":-0.016,"C1":-0.129,"C2":-0.021,"C3":-0.039,"C4":-0.072,"LogSales":0.043,"Lev":-0.009,"GDP":0.124,"GID":0.015,"ESG":-0.001},0.001,0.0005,"ESG","GID",{}),
 ("Table4_10",-0.254,{"S21":0.0,"S22":-0.030,"S23":-0.030,"S31":-0.070,"S44":-0.018,"S48":-0.015,"C1":-0.134,"C2":-0.025,"C3":-0.045,"C4":-0.076,"LogSales":0.045,"Lev":-0.009,"GDP":0.123,"GID":0.021,"E":-0.0007},0.001,0.0005,"E","GID",{"E":0.00005}),
 ("Table4_11",-0.208,{"S21":-0.008,"S22":-0.026,"S23":-0.045,"S31":-0.080,"S44":-0.026,"S48":-0.019,"C1":-0.139,"C2":-0.027,"C3":-0.047,"C4":-0.082,"LogSales":0.046,"Lev":-0.009,"GDP":0.120,"GID":-0.022,"S":-0.001},-0.0001,0.00005,"S","GID",{}),
 ("Table4_12",-0.288,{"S21":-0.006,"S22":-0.037,"S23":-0.027,"S31":-0.077,"S44":-0.024,"S48":-0.021,"C1":-0.168,"C2":-0.031,"C3":-0.057,"C4":-0.101,"LogSales":0.040,"Lev":-0.009,"GDP":0.144,"GID":0.019,"G":-0.0004},0.001,0.0005,"G","GID",{"G":0.00005}),
]
for label,const,coefs,inter,inter_hw,f,m,special in models:
    base=const+sum(c*means[k] for k,c in coefs.items())
    alt_base=const+sum(c*alt_means[k] for k,c in coefs.items())
    half0=0.0005+sum(special.get(k,0.0005)*abs(means[k])+abs(c)*0.0005 for k,c in coefs.items())
    ep=eprod(f,m); cv=cov(f,m)
    raw=base+inter*ep; half_raw=half0+inter_hw*abs(ep)+abs(inter)*eprod_half(f,m)
    cent=base+inter*cv; half_cent=half0+inter_hw*abs(cv)+abs(inter)*cov_half(f,m)
    full_cent=base-coefs[f]*means[f]-coefs[m]*means[m]+inter*cv
    raw_contains=(raw-half_raw<=0.0695) and (raw+half_raw>=0.0685)
    cent_contains=(cent-half_cent<=0.0695) and (cent+half_cent>=0.0685)
    full_contains=(full_cent-half_cent<=0.0695) and (full_cent+half_cent>=0.0685)
    alt_raw=alt_base+inter*ep
    print(f"{label}: raw_pred={raw:.4f} raw_interval=[{raw-half_raw:.4f},{raw+half_raw:.4f}] contains={raw_contains} centred_hybrid_pred={cent:.4f} interval=[{cent-half_cent:.4f},{cent+half_cent:.4f}] contains={cent_contains} fully_centred_mains_pred={full_cent:.4f} contains={full_contains} alt_sector_raw_pred={alt_raw:.4f}")'` (exit `0` — Standalone recomputation (numbers hardcoded from Tables 1, 3 and 4; generous rounding; (n-1)/n covariance factor; text sector shares and centred variants also printed) gave: Table3_V: raw_pred=0.2156 raw_interval=[0.1270,0.3041] contains=False centred_hybrid_pred=0.1112 interval=[0.0725,0.1500] contains=False fully_centred_mains_pred=0.1901 contains=False alt_sector_raw_pred=0.2143 | Table3_VI: raw_pred=0.2613 raw_interval=[0.2222,0.3005] contains=False centred_hybrid_pred=0.2143 interval=[0.1798,0.2489] contains=False fully_centred_mains_pred=0.2855 contains=False alt_sector_raw_pred=0.2621 | Table3_VII: raw_pred=0.1070 raw_interval=[0.0635,0.1506] contains=True centred_hybrid_pred=0.0963 interval=[0.0578,0.1349] contains=True fully_centred_mains_pred=0.1697 contains=False alt_sector_raw_pred=0.1054 | Table3_VIII: raw_pred=0.1756 raw_interval=[0.1588,0.1924] contains=False centred_hybrid_pred=0.1177 interval=[0.1065,0.1290] contains=False fully_centred_mains_pred=0.1329 contains=False alt_sector_raw_pred=0.1741 | Table4_9: raw_pred=0.1698 raw_interval=[0.1061,0.2336] contains=False centred_hybrid_pred=0.1172 interval=[0.0798,0.1546] contains=False fully_centred_mains_pred=0.1635 contains=False alt_sector_raw_pred=0.1684 | Table4_10: raw_pred=0.1528 raw_interval=[0.1187,0.1868] contains=False centred_hybrid_pred=0.1054 interval=[0.0950,0.1157] contains=False fully_centred_mains_pred=0.1244 contains=False alt_sector_raw_pred=0.1513 | Table4_11: raw_pred=0.0687 raw_interval=[0.0280,0.1093] contains=True centred_hybrid_pred=0.0741 interval=[0.0361,0.1120] contains=True fully_centred_mains_pred=0.1547 contains=False alt_sector_raw_pred=0.0673 | Table4_12: raw_pred=0.1575 raw_interval=[0.1172,0.1978] contains=False centred_hybrid_pred=0.0991 interval=[0.0880,0.1101] contains=False fully_centred_mains_pred=0.1088 contains=False alt_sector_raw_pred=0.1557)

### [MEDIUM] Significance stars in Tables 2-4 contradict coefficient to standard-error ratios (`tkt_13ef16217d2a`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `statcheck_decision_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The tables state that one star means p<0.05, two stars p<0.01 and three stars p<0.001. At least nine starred entries fail that test even after allowing for rounding of the printed coefficients and standard errors: for example the mining dummy in Table 2 Model I is marked ** (p<0.01) although its coefficient is only about one fifth of its standard error, the manufacturing dummy in Table 3 Model VI is marked *** although its coefficient is -0.004 with a standard error of 0.014, leverage in Table 4 Model 9 is marked *** although the ratio is 1.5, and geographic diversification in Table 4 Model 10 is marked * (and described in the text as significant at p<0.05) although the ratio is 1.75. Because mis-starred entries appear in all three regression tables, the significance labels in the paper cannot be taken at face value, including the highlighted positive diversification effect in Model 10.

**Evidence Anchors:**
- **Location:** Table 2, Model I S21 row (`table`, file `parsed/paper.md`)
> − 0.006 (0.029)**
- **Location:** Table 2, Model II S21 row (`table`, file `parsed/paper.md`)
> − 0.002 (0.029)*
- **Location:** Table 2, Model IV C1 row (`table`, file `parsed/paper.md`)
> 0.152 (0.094)*
- **Location:** Table 3, Model VI S31 row (`table`, file `parsed/paper.md`)
> − 0.004 (0.014)***
- **Location:** Table 3, Model VI S48 row (`table`, file `parsed/paper.md`)
> 0.008 (0.024)*
- **Location:** Table 3, Model VII LogSales row (`table`, file `parsed/paper.md`)
> 0.041 (0.014)***
- **Location:** Table 4, Model 9 Lev row (`table`, file `parsed/paper.md`)
> − 0.009 (0.006)***
- **Location:** Table 4, Model 12 LogSales row (`table`, file `parsed/paper.md`)
> 0.040 (0.013)***
- **Location:** Table 4, Model 10 GID row (`table`, file `parsed/paper.md`)
> 0.021 (0.012)*
- **Location:** Table 2 star legend (same thresholds in Tables 3 and 4) (`table`, file `parsed/paper.md`)
> ***p < 0.001; **p < 0.01; *p < 0.05

**Math / Logic Trace:**

For each entry the implied t-ratio is coefficient divided by standard error. The script recomputes t and also t_max, the largest t obtainable after rounding the printed values in the direction most favourable to the claim, (|coef|+0.0005)/(se-0.0005). Two-sided thresholds for n=520 are approximately 1.960 (*), 2.576 (**) and 3.291 (***). Results: Table 2 Model I S21 t=0.207, t_max=0.228 < 2.576; Model II S21 t_max=0.088 < 1.960; Model IV C1 t_max=1.631 < 1.960; Table 3 Model VI S31 t_max=0.333 < 3.291 and S48 t_max=0.362 < 1.960; Model VII LogSales t_max=3.074 < 3.291; Table 4 Model 9 Lev t_max=1.727 < 3.291, Model 12 LogSales t_max=3.240 < 3.291 and Model 10 GID t_max=1.870 < 1.960. Each claimed star level is therefore impossible for every set of unrounded values consistent with the printed table, not merely unlikely at the point estimates.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The tables state that one star means p<0.05, two stars p<0.01 and three stars p<0.001. At least nine starred entries fail that test even after allowing for rounding of the printed coefficients and standard errors: for example the mining dummy in Table 2 Model I is marked ** (p<0.01) although its coefficient is only about one fifth of its standard error, the manufacturing dummy in Table 3 Model VI is marked *** although its coefficient is -0.004 with a standard error of 0.014, leverage in Table 4 Model 9 is marked *** although the ratio is 1.5, and geographic diversification in Table 4 Model 10 is marked * (and described in the text as significant at p<0.05) although the ratio is 1.75. Because mis-starred entries appear in all three regression tables, the significance labels in the paper cannot be taken at face value, including the highlighted positive diversification effect in Model 10.
  - **Anchor (Table 2, Model I S21 row, `table`, `parsed/paper.md`):**
    > − 0.006 (0.029)**
  - **Anchor (Table 2, Model II S21 row, `table`, `parsed/paper.md`):**
    > − 0.002 (0.029)*
  - **Anchor (Table 2, Model IV C1 row, `table`, `parsed/paper.md`):**
    > 0.152 (0.094)*
  - **Anchor (Table 3, Model VI S31 row, `table`, `parsed/paper.md`):**
    > − 0.004 (0.014)***
  - **Anchor (Table 3, Model VI S48 row, `table`, `parsed/paper.md`):**
    > 0.008 (0.024)*
  - **Anchor (Table 3, Model VII LogSales row, `table`, `parsed/paper.md`):**
    > 0.041 (0.014)***
  - **Anchor (Table 4, Model 9 Lev row, `table`, `parsed/paper.md`):**
    > − 0.009 (0.006)***
  - **Anchor (Table 4, Model 12 LogSales row, `table`, `parsed/paper.md`):**
    > 0.040 (0.013)***
  - **Anchor (Table 4, Model 10 GID row, `table`, `parsed/paper.md`):**
    > 0.021 (0.012)*
  - **Anchor (Table 2 star legend (same thresholds in Tables 3 and 4), `table`, `parsed/paper.md`):**
    > ***p < 0.001; **p < 0.01; *p < 0.05
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed under the tables' own star legends. Nothing in the text, footnotes or Discussion states one-tailed testing; Tables 2 and 3 define ***p<0.001, **p<0.01, *p<0.05 and Table 4 states that the parentheses are robust standard errors, so the implied test is coefficient divided by standard error against the usual two-sided thresholds (about 1.96, 2.58 and 3.29 at n=520). Allowing the full rounding allowance in the claimant's favour, the largest attainable ratios are still far below the claimed thresholds for the listed entries (for example Table 2 Model I S21 reaches only 0.23 against 2.58 for **, Table 3 Model VI S31 reaches 0.33 against 3.29 for ***, and Table 4 Model 10 GID reaches 1.87 against 1.96 for *). The core flaw survives even the strongest alternative defence: granting one-tailed thresholds (1.65, 2.33, 3.09) still leaves entries such as S21 in Table 2 Model I and S31 in Table 3 Model VI impossible by an order of magnitude. Mis-starred entries appear in all three regression tables, including the highlighted positive diversification effect in Model 10, so the significance labels cannot be taken at face value.
  - **Anchor (Table 2, Model I S21 row, `table`, `parsed/paper.md`):**
    > − 0.006 (0.029)**
  - **Anchor (Table 2, Model II S21 row, `table`, `parsed/paper.md`):**
    > − 0.002 (0.029)*
  - **Anchor (Table 2, Model IV C1 row, `table`, `parsed/paper.md`):**
    > 0.152 (0.094)*
  - **Anchor (Table 3, Model VI S31 row, `table`, `parsed/paper.md`):**
    > − 0.004 (0.014)***
  - **Anchor (Table 3, Model VI S48 row, `table`, `parsed/paper.md`):**
    > 0.008 (0.024)*
  - **Anchor (Table 3, Model VII LogSales row, `table`, `parsed/paper.md`):**
    > 0.041 (0.014)***
  - **Anchor (Table 4, Model 9 Lev row, `table`, `parsed/paper.md`):**
    > − 0.009 (0.006)***
  - **Anchor (Table 4, Model 12 LogSales row, `table`, `parsed/paper.md`):**
    > 0.040 (0.013)***
  - **Anchor (Table 4, Model 10 GID row, `table`, `parsed/paper.md`):**
    > 0.021 (0.012)*
  - **Anchor (Table 2 star legend (same thresholds in Tables 3 and 4), `table`, `parsed/paper.md`):**
    > ***p < 0.001; **p < 0.01; *p < 0.05
  - **Anchor (Table 4 footnote stating parentheses are robust standard errors, `table`, `parsed/paper.md`):**
    > are robust standard errors
  - **Anchor (Table 4 star legend, `table`, `parsed/paper.md`):**
    > ***p < 0.001, **p < 0.01, *p < 0.05


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
