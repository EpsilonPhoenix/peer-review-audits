# Audit Report: Knowledge, attitude, and practice regarding COVID-19 outbreak in Bangladesh: An online-based cross-sectional study

## Executive Summary

- **Paper ID:** `10_1371_journal_pone_0239254_d9eec05cb9`
- **Status:** `completed`
- **Authors:** Most. Zannatul Ferdous, Md. Saiful Islam, Md. Tajuddin Sikder, Abu Syed Md. Mosaddek, Jonathan Adrian Zegarra-Valdivia, David Gozal
- **Year:** 2020
- **Venue:** PLoS ONE
- **Discipline:** Social Sciences
- **DOI:** `10.1371/journal.pone.0239254`
- **PMCID:** `PMC7546509`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Cross-sectional online convenience survey (social media recruitment) with descriptive statistics, Pearson chi-square tests, and binary logistic regression reporting unadjusted odds ratios (no causal identification strategy).
- **Generated At:** 2026-12-28 22:11:12 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 4 total (3 passed, 1 failed)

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

- **`C1`** [Abstract; Results (sec:sec011, sec:sec012, sec:sec013)] (Tables: pone_0239254_t001, pone_0239254_t003, pone_0239254_t004, pone_0239254_t005, pone_0239254_t006): Of 2,017 Bangladeshi online survey participants, 48.3% had more accurate COVID-19 knowledge, 62.3% had more positive attitudes, and 55.1% (55.2% in Results) had more frequent preventive practices.
  > The survey revealed that 48.3% of participants had more accurate knowledge, 62.3% had more positive attitudes, and 55.1% had more frequent practices regarding COVID-19 prevention.
- **`C2`** [Results - Knowledge (sec:sec011); Table 6] (Tables: pone_0239254_t006): In logistic regression, more accurate COVID-19 knowledge was significantly associated with younger age (12-20 vs >30 years: OR = 1.538, 95% CI 1.098-2.155, p = .012; 21-30 vs >30: OR = 1.527, 95% CI 1.106-2.108, p = .010) and rural vs urban residence (OR = 1.295, 95% CI 1.07-1.57, p = .008).
  > The sociodemographic factors of more accurate knowledge were 12–29 years age group vs. >30 years (OR = 1.54; 95%CI = 1.10–2.16, p = .012), and rural vs. urban areas (OR = 1.295; 95CI% = 1.07–1.57, p = .008) (see Table 6).
- **`C3`** [Results - Attitude (sec:sec012); Table 6] (Tables: pone_0239254_t004, pone_0239254_t006): More positive attitudes toward COVID-19 prevention were associated with older age (>30 vs 12-20 years: OR = 0.467, 95% CI 0.325-0.671, p < .001), higher education, employment/occupation, joint family, higher monthly income (>30,000 BDT), and more frequent preventive practices.
  > Finally, regarding variables related to more positive attitudes against COVID-19, we found being younger (aged 12–20 years) vs. older (>30 years) significantly differed (OR = 0.47; 95% CI = 0.33-.67, p < .001).
- **`C4`** [Results - Practice (sec:sec013); Table 6] (Tables: pone_0239254_t005, pone_0239254_t006): More frequent preventive practices were significantly associated with female sex (male vs female OR = 0.764, p = .003), older age (12-20 vs >30 OR = 0.530, p < .001), higher education (secondary vs higher OR = 0.308, p = .014), higher income (<20k vs >30k OR = 0.71, p = .001), urban residence (rural vs urban OR = 0.63, p < .001), and more positive attitudes (OR = 1.43, p < .001).
  > The sociodemographic factors of more frequent practices were sex (males vs females: OR = 0.76; 95%CI = 0.64–0.92, p = .003), being younger (12–20 years) vs. older (>30 years)(OR = 0.53; 95%CI = 0.38–0.75, p < .001), having secondary (6th-10th grades) vs. higher education(above bachelor) (OR = 0.31; 95%CI = 0.12–0.79, p = .014), having monthly family income less than 20,000 vs. more than 30,000 BDT (OR = 0.71; 95%CI = 0.57–0.88, p = .001), rural vs. urban area (OR = 0.63; 95CI% = 0.52–0.76, p < .001), and having more vs. comparatively less positive attitudes (OR = 1.43; 95%CI = 1.19–1.71, p < .001) (see Table 6).
- **`C5`** [Methods - Knowledge, attitude, and practice (sec:sec006)]: The KAP questionnaire demonstrated acceptable internal consistency in pilot testing (n=30, overall Cronbach's alpha = 0.73) and lower reliability in field data (overall alpha = 0.60; knowledge = 0.60, attitude = 0.20, practice = 0.63).
  > For field data, the Cronbach’s alpha coefficient of the knowledge, attitude, and practice were 0.60, 0.20, and 0.63, respectively, and overall Cronbach’s alpha of KAP questions was 0.60.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_d9c379f5b83c` | `sample_drift` | `HIGH` | sec:sec006 | max_N=2017 | min_analysis_N=30 (-1987, -98.5%) | Unexplained sample size drop from 2017 (sec:sec003) to 30 (sec:sec006): drop of 1987 observations (98.5%) with no nearby exclusion/attrition explanation. (`2,017 respondents (sec:sec003) -> 30 individuals (sec:sec006)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [HIGH] Table 6 odds ratios are unadjusted crude 2×2 ratios, not multiple logistic regression (`tkt_6fae6ed4788c`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The Abstract and Discussion repeatedly claim that the reported associations come from 'multiple logistic regression analyses', implying multivariable adjustment for confounders. However, recomputing odds ratios directly from the raw 2×2 cell counts in Table 6 reproduces all 60 reported odds ratios and Wald 95% confidence intervals identically (max absolute difference <= 0.0005), proving that every model in Table 6 is an unadjusted bivariate logistic regression.

**Evidence Anchors:**
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> In multiple logistic regression analyses, COVID-19 more accurate knowledge was associated with age and residence.
- **Location:** Discussion (sec:sec014) (`text`, file `parsed/paper.md`)
> In the multiple logistic regression analyses, sociodemographic variables associated with more positive attitudes regarding COVID-19 were older age, having higher education, being employed, having joint family, having higher monthly family income, and implementing more frequent practices, overall recapitulating previous findings from China [17].

**Math / Logic Trace:**

For any binary exposure vs reference cell counts (a=More, b=Less) and (c=More_ref, d=Less_ref), the unadjusted crude odds ratio is OR = (a*d)/(b*c) with Wald 95% CI exp(ln(OR) +/- 1.96*sqrt(1/a+1/b+1/c+1/d)). Across all 60 non-reference rows in Table 6 (Knowledge, Attitudes, Practices), the reported OR equals the crude 2x2 OR to within 0.001, e.g.: Age 12-20 vs >30 (Knowledge) = (331*109)/(340*69) = 1.538 (reported 1.538, 95% CI 1.098-2.155); Male vs Female (Practice) = (634*331)/(572*480) = 0.764 (reported 0.764, 95% CI 0.638-0.915); Student vs Unemployed (Attitude) = (836*6)/(601*21) = 0.397 (reported 0.397, 95% CI 0.159-0.991). Also, the Abstract reports 55.1% more frequent practices whereas Table 6 gives (634+480)/2017 = 55.23% (55.2% in Results).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The Abstract and Discussion repeatedly claim that the reported associations come from 'multiple logistic regression analyses', implying multivariable adjustment for confounders. However, recomputing odds ratios directly from the raw 2×2 cell counts in Table 6 reproduces all 60 reported odds ratios and Wald 95% confidence intervals identically (max absolute difference <= 0.0005), proving that every model in Table 6 is an unadjusted bivariate logistic regression.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > In multiple logistic regression analyses, COVID-19 more accurate knowledge was associated with age and residence.
  - **Anchor (Discussion (sec:sec014), `text`, `parsed/paper.md`):**
    > In the multiple logistic regression analyses, sociodemographic variables associated with more positive attitudes regarding COVID-19 were older age, having higher education, being employed, having joint family, having higher monthly family income, and implementing more frequent practices, overall recapitulating previous findings from China [17].
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against all 60 non-reference rows of Table 6. Every single reported odds ratio matches the exact unadjusted crude 2x2 formula OR = (a*d)/(b*c) to within 0.001, and the Wald 95% CIs match identically. Methods (sec:sec007) only state 'Binary logistic regression' without specifying multivariable adjustment, and Limitations (sec:sec015) never discloses the absence of covariate adjustment, yet both Abstract and Discussion explicitly claim 'multiple logistic regression analyses'.
  - **Anchor (Methods - Statistical analysis (sec:sec007), `text`, `parsed/paper.md`):**
    > Binary logistic regression was performed with a 95% confidence interval to determine significant associations between categorical dependent and independent variables.

### [MEDIUM] Table 3 duplicates identical counts and chi-square statistics across two distinct knowledge items (`tkt_02d8bb45a118`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Table 3, the two distinct knowledge questions 'Does it transmit from humans to animals?' and 'Does it transmit from animals to humans?' report 100% identical response counts across Total, Male, and Female columns (Yes=1013 [612 M, 401 F]; No=578 [358 M, 220 F]; Don't know=426 [236 M, 190 F]) and identical chi-square statistics (chi2=4.690, df=2, p=0.096). This indicates a copy-paste or duplicate-item error affecting 1 of the 6 knowledge items.

**Evidence Anchors:**
- **Location:** Table 3 (`table`, file `parsed/tables/pone_0239254_t003.json`)
> Does it transmit from humans to animals?
- **Location:** Table 3 (`table`, file `parsed/tables/pone_0239254_t003.json`)
> Does it transmit from animals to humans?

**Math / Logic Trace:**

Comparing all 6 cells of the 2x3 contingency tables in Table 3: human_to_animal = [[612, 401], [358, 220], [236, 190]] and animal_to_human = [[612, 401], [358, 220], [236, 190]]. Both sum to [1013, 578, 426] (N=2017) and yield Pearson chi2 = 4.690, df = 2, p = 0.0959 (reported 0.096). Exact equality across all 6 cells for two distinct directional questions in N=2,017 respondents strongly indicates a copy-paste reporting error in Table 3 (leaving the true distribution for one of the six knowledge items unreported).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 3, the two distinct knowledge questions 'Does it transmit from humans to animals?' and 'Does it transmit from animals to humans?' report 100% identical response counts across Total, Male, and Female columns (Yes=1013 [612 M, 401 F]; No=578 [358 M, 220 F]; Don't know=426 [236 M, 190 F]) and identical chi-square statistics (chi2=4.690, df=2, p=0.096). This indicates a copy-paste or duplicate-item error affecting 1 of the 6 knowledge items.
  - **Anchor (Table 3, `table`, `parsed/tables/pone_0239254_t003.json`):**
    > Does it transmit from humans to animals?
  - **Anchor (Table 3, `table`, `parsed/tables/pone_0239254_t003.json`):**
    > Does it transmit from animals to humans?
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in Table 3: 'Does it transmit from humans to animals?' and 'Does it transmit from animals to humans?' share identical counts across all 6 Male/Female cells ([[612, 401], [358, 220], [236, 190]]) and identical test statistics (chi2=4.690, df=2, p=0.096). No explanation appears in the text or footnotes.
  - **Anchor (Table 3, `table`, `parsed/tables/pone_0239254_t003.json`):**
    > Does it transmit from humans to animals?
  - **Anchor (Table 3, `table`, `parsed/tables/pone_0239254_t003.json`):**
    > Does it transmit from animals to humans?

### [MEDIUM] Extremely low field Cronbach's alpha (0.20) for Attitude scale and Discussion/Results contradiction on employment (`tkt_b9d4787deed5`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Methods, the authors report that field data Cronbach's alpha for the 6-item Attitude subscale is 0.20 (pilot n=30 was 0.43; overall KAP field alpha = 0.60), far below conventional internal-consistency thresholds (typically 0.70), undermining the reliability of the dichotomized Attitude outcome (cutoff >=11/12) in Table 6. In addition, the Results state that 'being unemployed' was associated with more positive attitudes (matching Table 6 where Unemployed is Ref. at 77.8% vs Student 58.2%, OR=0.397), whereas the Discussion reverses this to 'being employed'.

**Evidence Anchors:**
- **Location:** Methods - Knowledge, attitude, and practice (sec:sec006) (`text`, file `parsed/paper.md`)
> For field data, the Cronbach’s alpha coefficient of the knowledge, attitude, and practice were 0.60, 0.20, and 0.63, respectively, and overall Cronbach’s alpha of KAP questions was 0.60.
- **Location:** Results - Attitude (sec:sec012) (`text`, file `parsed/paper.md`)
> Additional factors of more positive attitudes against COVID-19 were having higher education (above bachelor), being unemployed, having joint families, having monthly family income more than 30,000 BDT, and having more frequent practices (Table 6).
- **Location:** Discussion (sec:sec014) (`text`, file `parsed/paper.md`)
> In the multiple logistic regression analyses, sociodemographic variables associated with more positive attitudes regarding COVID-19 were older age, having higher education, being employed, having joint family, having higher monthly family income, and implementing more frequent practices, overall recapitulating previous findings from China [17].

**Math / Logic Trace:**

An internal consistency of alpha = 0.20 for a 6-item summated scale (Attitude, range 0-12) indicates that items share almost no common variance, invalidating the assumption of a unidimensional construct before dichotomizing at >=11. Separately, Table 6 reports Unemployed as the reference group (21/27 = 77.8% more positive attitude) vs Student (836/1437 = 58.2%, OR=0.397, p=0.048); Results correctly says 'being unemployed', while Discussion and Abstract state 'being employed'/'employment' without supporting odds ratios (Govt. OR=0.632, p=0.360; Non-govt. OR=0.812, p=0.664).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Methods, the authors report that field data Cronbach's alpha for the 6-item Attitude subscale is 0.20 (pilot n=30 was 0.43; overall KAP field alpha = 0.60), far below conventional internal-consistency thresholds (typically 0.70), undermining the reliability of the dichotomized Attitude outcome (cutoff >=11/12) in Table 6. In addition, the Results state that 'being unemployed' was associated with more positive attitudes (matching Table 6 where Unemployed is Ref. at 77.8% vs Student 58.2%, OR=0.397), whereas the Discussion reverses this to 'being employed'.
  - **Anchor (Methods - Knowledge, attitude, and practice (sec:sec006), `text`, `parsed/paper.md`):**
    > For field data, the Cronbach’s alpha coefficient of the knowledge, attitude, and practice were 0.60, 0.20, and 0.63, respectively, and overall Cronbach’s alpha of KAP questions was 0.60.
  - **Anchor (Results - Attitude (sec:sec012), `text`, `parsed/paper.md`):**
    > Additional factors of more positive attitudes against COVID-19 were having higher education (above bachelor), being unemployed, having joint families, having monthly family income more than 30,000 BDT, and having more frequent practices (Table 6).
  - **Anchor (Discussion (sec:sec014), `text`, `parsed/paper.md`):**
    > In the multiple logistic regression analyses, sociodemographic variables associated with more positive attitudes regarding COVID-19 were older age, having higher education, being employed, having joint family, having higher monthly family income, and implementing more frequent practices, overall recapitulating previous findings from China [17].
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified: Methods explicitly report field Cronbach's alpha = 0.20 for the 6-item Attitude scale (0.43 in pilot n=30), which is far below acceptable reliability thresholds for a summated scale dichotomized at >=11/12. Although Limitations briefly mentions 'unstandardized and inadequate assessment of attitudes and practices', it does not address the collapse in reliability to 0.20. Furthermore, Discussion directly contradicts Results and Table 6 by claiming 'being employed' rather than 'being unemployed' (Unemployed is Ref. at 77.8% vs Student 58.2%, OR=0.397, p=0.048).
  - **Anchor (Methods - Knowledge, attitude, and practice (sec:sec006), `text`, `parsed/paper.md`):**
    > For field data, the Cronbach’s alpha coefficient of the knowledge, attitude, and practice were 0.60, 0.20, and 0.63, respectively, and overall Cronbach’s alpha of KAP questions was 0.60.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
