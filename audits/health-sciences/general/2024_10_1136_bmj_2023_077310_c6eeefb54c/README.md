# Audit Report: Ultra-processed food exposure and adverse health outcomes: umbrella review of epidemiological meta-analyses

## Executive Summary

- **Paper ID:** `10_1136_bmj_2023_077310_c6eeefb54c`
- **Status:** `completed`
- **Authors:** Melissa M. Lane, Elizabeth Gamage, Shutong Du, Deborah N Ashtree, Amelia J. McGuinness, Sarah Gauci, Phillip Baker, Mark Andrew Lawrence, Casey M. Rebholz, Bernard Srour, Mathilde Touvier, Felice N. Jacka, Adrienne E O'Neil, Toby Segasby, Wolfgang Marx
- **Year:** 2024
- **Venue:** BMJ
- **Discipline:** Health Sciences
- **DOI:** `10.1136/bmj-2023-077310`
- **PMCID:** `PMC10899807`
- **Paper Type:** `meta_analysis`
- **Identification Strategy:** Umbrella review and re-analysis of observational meta-analyses (prospective cohort, case-control and cross-sectional studies; no RCT meta-analyses found in pilot search). Original-study estimates were re-pooled with random-effects models; credibility was graded with pre-specified evidence classes I-V, quality with GRADE, and included reviews with AMSTAR 2. No experimental or quasi-experimental identification strategy is used.
- **Generated At:** 2026-12-17 23:13:52 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 4 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 4 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract, Results; Results of syntheses (sec:sec28)] (Tables: Figure 2, Figure 3, Supplementary table G): Across 45 unique pooled analyses (13 dose-response and 32 non-dose-response, n=9,888,373 summed across analyses), greater ultra-processed food exposure showed direct associations with 32 (71%) health parameters spanning mortality, cancer, and mental, respiratory, cardiovascular, gastrointestinal and metabolic outcomes.
  > The search identified 45 unique pooled analyses, including 13 dose-response associations and 32 non-dose-response associations (n=9 888 373). Overall, direct associations were found between exposure to ultra-processed foods and 32 (71%) health parameters spanning mortality, cancer, and mental, respiratory, cardiovascular, gastrointestinal, and metabolic health outcomes.
- **`C2`** [Abstract, Results; Mortality (sec:sec30), Mental health (sec:sec32) and Metabolic health (sec:sec36)] (Tables: Figure 2, Figure 3, Figure 4, Supplementary tables D and G): Convincing (class I) evidence linked greater ultra-processed food exposure to higher incident cardiovascular disease-related mortality, higher type 2 diabetes risk in dose-response analysis, higher prevalent anxiety, and higher combined common mental disorder outcomes.
  > convincing evidence (class I) supported direct associations between greater ultra-processed food exposure and higher risks of incident cardiovascular disease related mortality (risk ratio 1.50, 95% confidence interval 1.37 to 1.63; GRADE=very low) and type 2 diabetes (dose-response risk ratio 1.12, 1.11 to 1.13; moderate), as well as higher risks of prevalent anxiety outcomes (odds ratio 1.48, 1.37 to 1.59; low) and combined common mental disorder outcomes (odds ratio 1.53, 1.43 to 1.63; low).
- **`C3`** [Abstract, Results; Mortality (sec:sec30), Mental health (sec:sec32), Respiratory health (sec:sec33) and Metabolic health (sec:sec36)] (Tables: Figure 2, Figure 4, Supplementary tables D and G): Highly suggestive (class II) evidence linked greater exposure to higher all-cause mortality, heart disease-related mortality, type 2 diabetes (non-dose-response), depressive outcomes, adverse sleep outcomes, wheezing, and obesity.
  > Highly suggestive (class II) evidence indicated that greater exposure to ultra-processed foods was directly associated with higher risks of incident all cause mortality (risk ratio 1.21, 1.15 to 1.27; low), heart disease related mortality (hazard ratio 1.66, 1.51 to 1.84; low), type 2 diabetes (odds ratio 1.40, 1.23 to 1.59; very low), and depressive outcomes (hazard ratio 1.22, 1.16 to 1.28; low), together with higher risks of prevalent adverse sleep related outcomes (odds ratio 1.41, 1.24 to 1.61; low), wheezing (risk ratio 1.40, 1.27 to 1.55; low), and obesity (odds ratio 1.55, 1.36 to 1.77; low).
- **`C4`** [Abstract, Results; Credibility and GRADE quality assessments (sec:sec29-sec:sec36)] (Tables: Figure 4, Supplementary table D, Supplementary table G): Most pooled analyses did not reach convincing/highly suggestive credibility or high GRADE quality: of the remaining 34 analyses, 21 were class III-IV and 13 class V (no evidence); by GRADE, 22 were low, 19 very low and only four moderate quality.
  > Of the remaining 34 pooled analyses, 21 were graded as suggestive or weak strength (class III-IV) and 13 were graded as no evidence (class V). Overall, using the GRADE framework, 22 pooled analyses were rated as low quality, with 19 rated as very low quality and four rated as moderate quality.
- **`C5`** [Results of syntheses (sec:sec28); Methods: I2 statistic, prediction intervals, excess significance and small-study effects (sec:sec13-sec:sec16)] (Tables: Supplementary table G): Heterogeneity and bias limit the headline associations: moderate heterogeneity in 13 (29%) and high in 8 (18%) of 45 analyses; among 28 analyses with >=3 original studies, 95% prediction intervals were significant for only 7 (25%), excess significance bias was found in 9 (32%) and small-study effects in 5 (18%).
  > We found evidence of moderate (I2=50-74.9%) to high (I2≥75%) heterogeneity in 13 (29%) and eight (18%) of the 45 discrete pooled analyses, respectively (supplementary table G).

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_34650cef46f6` | `sample_drift` | `HIGH` | sec:sec39 | max_N=207291 | min_analysis_N=373 (-206918, -99.8%) | Unexplained sample size drop from 207291 (sec:ref_list1_sec2) to 373 (sec:sec39): drop of 206918 observations (99.8%) with no nearby exclusion/attrition explanation. (`207,291 Participants (sec:ref_list1_sec2) -> 373 participants (sec:sec39)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 4)

### [HIGH] Two convincing mental-health ratings rest only on cross-sectional prevalence data (`tkt_f50e794a8a9e`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Two of the four analyses rated as convincing, the highest credibility grade, are for prevalent anxiety and prevalent combined common mental disorder outcomes. Both are based exclusively on cross-sectional studies: anxiety on two to four cross-sectional designs and combined common mental disorder on six cross-sectional designs. In cross-sectional data exposure and outcome are measured at the same time, so the timing of ultra-processed food intake relative to symptoms is unknown and reverse causation cannot be ruled out. Presenting these prevalence associations alongside cohort-based mortality and diabetes findings as convincing evidence, and carrying common mental disorder outcomes into the conclusions as among the strongest evidence, overstates what this design can support.

**Evidence Anchors:**
- **Location:** Results, Mental health (`text`)
> Examining data from two to four cross sectional designs, we found evidence supporting direct associations between greater exposure to ultra-processed foods and a higher risk of the prevalence of adverse sleep related outcomes (odds ratio 1.41, 1.24 to 1.61; class II; low),49 as well as anxiety outcomes (odds ratio 1.48, 1.37 to 1.59; class I; low).50
- **Location:** Results, Mental health (`text`)
> We observed similar associations in separate assessments of prevalent combined common mental disorder outcomes across six cross sectional designs (odds ratio 1.53, 1.43 to 1.63; class I; low)50
- **Location:** Abstract, Results (`text`)
> convincing evidence (class I) supported direct associations between greater ultra-processed food exposure and higher risks of incident cardiovascular disease related mortality (risk ratio 1.50, 95% confidence interval 1.37 to 1.63; GRADE=very low) and type 2 diabetes (dose-response risk ratio 1.12, 1.11 to 1.13; moderate), as well as higher risks of prevalent anxiety outcomes (odds ratio 1.48, 1.37 to 1.59; low) and combined common mental disorder outcomes (odds ratio 1.53, 1.43 to 1.63; low).

**Math / Logic Trace:**

The four class I analyses are: cardiovascular disease related mortality (non-dose-response, cohorts), type 2 diabetes dose-response (cohorts), prevalent anxiety (cross-sectional only, in the two-to-four cross-sectional group in Mental health), and prevalent combined common mental disorder (explicitly across six cross-sectional designs). That is 2 of 4 class I analyses with no prospective or incident-outcome data. Cross-sectional prevalence odds ratios therefore cannot establish that exposure preceded the outcome, unlike the cohort analyses grouped with them under the same convincing label.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Two of the four analyses rated as convincing, the highest credibility grade, are for prevalent anxiety and prevalent combined common mental disorder outcomes. Both are based exclusively on cross-sectional studies: anxiety on two to four cross-sectional designs and combined common mental disorder on six cross-sectional designs. In cross-sectional data exposure and outcome are measured at the same time, so the timing of ultra-processed food intake relative to symptoms is unknown and reverse causation cannot be ruled out. Presenting these prevalence associations alongside cohort-based mortality and diabetes findings as convincing evidence, and carrying common mental disorder outcomes into the conclusions as among the strongest evidence, overstates what this design can support.
  - **Anchor (Results, Mental health, `text`):**
    > Examining data from two to four cross sectional designs, we found evidence supporting direct associations between greater exposure to ultra-processed foods and a higher risk of the prevalence of adverse sleep related outcomes (odds ratio 1.41, 1.24 to 1.61; class II; low),49 as well as anxiety outcomes (odds ratio 1.48, 1.37 to 1.59; class I; low).50
  - **Anchor (Results, Mental health, `text`):**
    > We observed similar associations in separate assessments of prevalent combined common mental disorder outcomes across six cross sectional designs (odds ratio 1.53, 1.43 to 1.63; class I; low)50
  - **Anchor (Abstract, Results, `text`):**
    > convincing evidence (class I) supported direct associations between greater ultra-processed food exposure and higher risks of incident cardiovascular disease related mortality (risk ratio 1.50, 95% confidence interval 1.37 to 1.63; GRADE=very low) and type 2 diabetes (dose-response risk ratio 1.12, 1.11 to 1.13; moderate), as well as higher risks of prevalent anxiety outcomes (odds ratio 1.48, 1.37 to 1.59; low) and combined common mental disorder outcomes (odds ratio 1.53, 1.43 to 1.63; low).
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independent verification confirms two of the four class I (convincing) analyses are prevalent mental-health outcomes based only on cross-sectional designs (anxiety in the two-to-four cross-sectional group and combined common mental disorder across six cross-sectional designs), grouped in the Abstract with incident cohort-based cardiovascular mortality and type 2 diabetes findings. The Methods themselves note prospective studies guarantee temporality and strongly limit reverse causality, yet the Discussion/Limitations give only generic residual-confounding and measurement caveats with no specific temporality or reverse-causation caveat for these prevalent outcomes, and the Conclusions list common mental disorder outcomes among the strongest evidence. Disclosing prevalent outcomes and GRADE low separately does not remove the overstated convincing/strongest-evidence framing.
  - **Anchor (Results, Mental health, `text`):**
    > Examining data from two to four cross sectional designs, we found evidence supporting direct associations between greater exposure to ultra-processed foods and a higher risk of the prevalence of adverse sleep related outcomes (odds ratio 1.41, 1.24 to 1.61; class II; low),49 as well as anxiety outcomes (odds ratio 1.48, 1.37 to 1.59; class I; low).50
  - **Anchor (Results, Mental health, `text`):**
    > We observed similar associations in separate assessments of prevalent combined common mental disorder outcomes across six cross sectional designs (odds ratio 1.53, 1.43 to 1.63; class I; low)50
  - **Anchor (Abstract, Results, `text`):**
    > convincing evidence (class I) supported direct associations between greater ultra-processed food exposure and higher risks of incident cardiovascular disease related mortality (risk ratio 1.50, 95% confidence interval 1.37 to 1.63; GRADE=very low) and type 2 diabetes (dose-response risk ratio 1.12, 1.11 to 1.13; moderate), as well as higher risks of prevalent anxiety outcomes (odds ratio 1.48, 1.37 to 1.59; low) and combined common mental disorder outcomes (odds ratio 1.53, 1.43 to 1.63; low).

### [MEDIUM] Discussion understates share of analyses remaining at low GRADE quality (`tkt_d4c951d86742`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the Discussion the authors say about 29% of analyses remained unchanged after quality rating, meaning they stayed at the starting low rating for observational evidence. The Abstract and the outcome-by-outcome Results give the actual counts: 22 of 45 analyses were low quality, 19 very low and 4 moderate. Twenty-two out of 45 is 49%, not about 29%, so the Discussion summary misstates the quality distribution by about 20 percentage points even though the correct counts appear elsewhere in the paper.

**Evidence Anchors:**
- **Location:** Discussion, Principal findings (`text`)
> approximately 29% of the pooled analyses remained unchanged, indicating that no additional concerns were identified based on GRADE criteria, with a further 9% upgraded to a “moderate” rating owing to a dose-response gradient (fig 4).
- **Location:** Abstract, Results (`text`)
> 22 pooled analyses were rated as low quality, with 19 rated as very low quality and four rated as moderate quality.

**Math / Logic Trace:**

GRADE counts in the Abstract are 22 low + 19 very low + 4 moderate = 45 analyses, matching the total. The Discussion states observational studies initially assign low quality and that approximately 29% remained unchanged, i.e. remained low, while a further 9% (4/45 = 8.9%) were upgraded to moderate. The unchanged share implied by the counts is therefore 22/45 = 48.9%, not approximately 29%. The 29% figure would correspond to about 13 of 45 analyses. Independent enumeration of the GRADE label attached to each of the 45 analyses in the Mortality, Cancer, Mental health, Respiratory, Cardiovascular, Gastrointestinal and Metabolic health Results sections also gives 22 low, 19 very low and 4 moderate.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the Discussion the authors say about 29% of analyses remained unchanged after quality rating, meaning they stayed at the starting low rating for observational evidence. The Abstract and the outcome-by-outcome Results give the actual counts: 22 of 45 analyses were low quality, 19 very low and 4 moderate. Twenty-two out of 45 is 49%, not about 29%, so the Discussion summary misstates the quality distribution by about 20 percentage points even though the correct counts appear elsewhere in the paper.
  - **Anchor (Discussion, Principal findings, `text`):**
    > approximately 29% of the pooled analyses remained unchanged, indicating that no additional concerns were identified based on GRADE criteria, with a further 9% upgraded to a “moderate” rating owing to a dose-response gradient (fig 4).
  - **Anchor (Abstract, Results, `text`):**
    > 22 pooled analyses were rated as low quality, with 19 rated as very low quality and four rated as moderate quality.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independent verification confirms the flaw and no valid defense was found in the Discussion, Limitations, footnotes, or outcome sections. The Abstract GRADE counts are 22 low + 19 very low + 4 moderate = 45 analyses, and the Methods state observational studies initially are low quality, so 'remained unchanged' means remained low. That share is 22/45 = 48.9%, not approximately 29% (which would be about 13/45), while the further 9% upgraded to moderate matches 4/45. The correct counts elsewhere in the paper do not cure the Discussion misstatement.
  - **Anchor (Discussion, Principal findings, `text`):**
    > approximately 29% of the pooled analyses remained unchanged, indicating that no additional concerns were identified based on GRADE criteria, with a further 9% upgraded to a “moderate” rating owing to a dose-response gradient (fig 4).
  - **Anchor (Abstract, Results, `text`):**
    > 22 pooled analyses were rated as low quality, with 19 rated as very low quality and four rated as moderate quality.

### [MEDIUM] Headline participant total sums overlapping analyses and is presented as a total population (`tkt_23f4a140f505`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper presents 9,888,373 as the total population encompassed by the review. In the Results this figure is correctly described as a sum across the 45 pooled analyses, and those analyses overlap: for example the same six cohorts contribute to both the dose-response and non-dose-response cardiovascular disease events analyses, and the same seven cohorts contribute to both type 2 diabetes analyses. Adding participant numbers across overlapping analyses counts the same people repeatedly, so 9,888,373 is not the number of distinct participants in the review and overstates the size of the underlying population.

**Evidence Anchors:**
- **Location:** Discussion, Principal findings (`text`)
> encompassing a total population of 9 888 373 participants and spanning seven health parameters
- **Location:** Results, Study characteristics (`text`)
> The sum total number of participants included across the pooled analyses was 9 888 373
- **Location:** Results, Cardiovascular health (`text`)
> Pooled analyses from six cohorts showed direct associations between greater ultra-processed food exposure and higher risks of incident cardiovascular disease events such as morbidity and mortality (dose-response risk ratio 1.04, 1.02 to 1.06; class III; low and non-dose-response risk ratio 1.35, 1.18 to 1.54; class III; very low),43
- **Location:** Results, Metabolic health (`text`)
> The combined analysis of seven cohorts showed direct associations between greater exposure to ultra-processed foods and higher risk of incident type 2 diabetes (dose-response risk ratio 1.12, 1.11 to 1.13; class I; moderate and non-dose-response odds ratio 1.40, 1.23 to 1.59; class II; very low).47

**Math / Logic Trace:**

Results, Study characteristics describes 9,888,373 as the sum total across pooled analyses. Discussion, Principal findings re-presents the same figure as encompassing a total population of 9,888,373 participants. Overlap is documented within the paper: cardiovascular disease events dose-response and non-dose-response estimates both come from the same six cohorts, and type 2 diabetes dose-response and non-dose-response estimates both come from the same seven cohorts. A sum that adds both analyses therefore counts those participants at least twice; the same issue applies to other paired dose-response/non-dose-response outcomes and to overlapping combined and component outcomes (for example cardiovascular disease events, morbidity and mortality). Hence the summed figure cannot be interpreted as a count of distinct participants.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper presents 9,888,373 as the total population encompassed by the review. In the Results this figure is correctly described as a sum across the 45 pooled analyses, and those analyses overlap: for example the same six cohorts contribute to both the dose-response and non-dose-response cardiovascular disease events analyses, and the same seven cohorts contribute to both type 2 diabetes analyses. Adding participant numbers across overlapping analyses counts the same people repeatedly, so 9,888,373 is not the number of distinct participants in the review and overstates the size of the underlying population.
  - **Anchor (Discussion, Principal findings, `text`):**
    > encompassing a total population of 9 888 373 participants and spanning seven health parameters
  - **Anchor (Results, Study characteristics, `text`):**
    > The sum total number of participants included across the pooled analyses was 9 888 373
  - **Anchor (Results, Cardiovascular health, `text`):**
    > Pooled analyses from six cohorts showed direct associations between greater ultra-processed food exposure and higher risks of incident cardiovascular disease events such as morbidity and mortality (dose-response risk ratio 1.04, 1.02 to 1.06; class III; low and non-dose-response risk ratio 1.35, 1.18 to 1.54; class III; very low),43
  - **Anchor (Results, Metabolic health, `text`):**
    > The combined analysis of seven cohorts showed direct associations between greater exposure to ultra-processed foods and higher risk of incident type 2 diabetes (dose-response risk ratio 1.12, 1.11 to 1.13; class I; moderate and non-dose-response odds ratio 1.40, 1.23 to 1.59; class II; very low).47
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independent verification confirms the flaw. Results correctly call 9,888,373 the sum total across the pooled analyses, but the Discussion re-presents it as encompassing a total population of that many participants, dropping the sum qualifier. Overlap is documented in the paper itself: the same six cohorts contribute to both cardiovascular disease events analyses and the same seven cohorts to both type 2 diabetes analyses, so a sum across analyses counts those participants more than once and cannot be a count of distinct participants. No deduplication explanation appears in the text.
  - **Anchor (Discussion, Principal findings, `text`):**
    > encompassing a total population of 9 888 373 participants and spanning seven health parameters
  - **Anchor (Results, Study characteristics, `text`):**
    > The sum total number of participants included across the pooled analyses was 9 888 373
  - **Anchor (Results, Cardiovascular health, `text`):**
    > Pooled analyses from six cohorts showed direct associations between greater ultra-processed food exposure and higher risks of incident cardiovascular disease events such as morbidity and mortality (dose-response risk ratio 1.04, 1.02 to 1.06; class III; low and non-dose-response risk ratio 1.35, 1.18 to 1.54; class III; very low),43
  - **Anchor (Results, Metabolic health, `text`):**
    > The combined analysis of seven cohorts showed direct associations between greater exposure to ultra-processed foods and higher risk of incident type 2 diabetes (dose-response risk ratio 1.12, 1.11 to 1.13; class I; moderate and non-dose-response odds ratio 1.40, 1.23 to 1.59; class II; very low).47

### [LOW] Discussion understates combined moderate-to-high heterogeneity share (`tkt_158566d81eb1`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Results report moderate heterogeneity in 13 analyses and high heterogeneity in 8 analyses out of 45. Added together that is 21 of 45 analyses, or about 47%. The Discussion instead summarises this as heterogeneity across 45% of analyses, which would be about 20 analyses and does not match the counts given in the Results.

**Evidence Anchors:**
- **Location:** Discussion, Principal findings (`text`)
> As previously noted, moderate to high levels of heterogeneity were observed across 45% of pooled analyses.
- **Location:** Results, Results of syntheses (`text`)
> We found evidence of moderate (I2=50-74.9%) to high (I2≥75%) heterogeneity in 13 (29%) and eight (18%) of the 45 discrete pooled analyses, respectively (supplementary table G).

**Math / Logic Trace:**

Results, Results of syntheses: moderate heterogeneity 13 (29%) and high heterogeneity 8 (18%) of 45 discrete pooled analyses. Combined count = 13 + 8 = 21. Combined share = 21/45 = 46.7%, which rounds to 47%, not 45%. The individual percentages 29% and 18% are themselves correct (13/45 = 28.9% and 8/45 = 17.8%), so the error is only in the combined Discussion summary.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Results report moderate heterogeneity in 13 analyses and high heterogeneity in 8 analyses out of 45. Added together that is 21 of 45 analyses, or about 47%. The Discussion instead summarises this as heterogeneity across 45% of analyses, which would be about 20 analyses and does not match the counts given in the Results.
  - **Anchor (Discussion, Principal findings, `text`):**
    > As previously noted, moderate to high levels of heterogeneity were observed across 45% of pooled analyses.
  - **Anchor (Results, Results of syntheses, `text`):**
    > We found evidence of moderate (I2=50-74.9%) to high (I2≥75%) heterogeneity in 13 (29%) and eight (18%) of the 45 discrete pooled analyses, respectively (supplementary table G).
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independent verification confirms a small arithmetic inconsistency and no alternative denominator or approximate qualifier is given in the text. Results report moderate heterogeneity in 13 analyses and high heterogeneity in 8 of 45; combined that is 21/45 = 46.7%, rounding to 47%, not the Discussion's 45%. The individual Results percentages (29% and 18%) are correct, so the error is confined to the combined Discussion summary. The magnitude is minor, but the stated 45% does not follow from the paper's own counts.
  - **Anchor (Discussion, Principal findings, `text`):**
    > As previously noted, moderate to high levels of heterogeneity were observed across 45% of pooled analyses.
  - **Anchor (Results, Results of syntheses, `text`):**
    > We found evidence of moderate (I2=50-74.9%) to high (I2≥75%) heterogeneity in 13 (29%) and eight (18%) of the 45 discrete pooled analyses, respectively (supplementary table G).


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
