# Audit Report: Burnout Assessment Tool (BAT)—Development, Validity, and Reliability

## Executive Summary

- **Paper ID:** `10_3390_ijerph17249495_c4cd19692c`
- **Status:** `completed`
- **Authors:** Wilmar B. Schaufeli, Steffie Desart, Hans De Witte
- **Year:** 2020
- **Venue:** International Journal of Environmental Research and Public Health
- **Discipline:** Social Sciences
- **DOI:** `10.3390/ijerph17249495`
- **PMCID:** `PMC7766078`
- **Paper Type:** `methodological`
- **Identification Strategy:** Psychometric scale development and validation (qualitative item generation; EFA/CFA on split representative sample; MTMM and AVE-based construct validity)
- **Generated At:** 2026-12-24 00:55:02 UTC

### Models & Submissions

- **`extractor`:** `iceman-contributor`
- **`reviewer`:** `iceman-contributor`
- **`meta_reviewer`:** `iceman-contributor`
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

- **`C1`** [Section 3.1.4 Results (Factorial Validity: Confirming the Factor Structure); Table 1] (Tables: ijerph_17_09495_t001): The Burnout Assessment Tool core (BAT-C) shows a four-factor structure (exhaustion, mental distance, cognitive impairment, emotional impairment) that fits the data well, and a second-order model representing an overall burnout syndrome fits comparably well.
  > For the core symptoms, Model 1 did not fit the data, whilst Models 2 and 3 showed a much better and similar fit to the data.
- **`C2`** [Section 3.1.5 Reliability]: The BAT demonstrates high internal consistency reliability for both the core scale and its subscales, as well as for the secondary symptom scale.
  > Overall, the internal consistencies of the BAT-C and its four subscales were well above 0.70. Cronbach’s alpha ranged from 0.90 to 0.92 for the subscales (i.e., exhaustion: 0.92, mental distance: 0.91, cognitive impairment: 0.92, and emotional impairment: 0.90) and was 0.95 for the total BAT-C.
- **`C3`** [Section 3.1.6 Construct Validity (Convergent and Discriminant Validity with Other Burnout Measures); Table 2; Figure 1] (Tables: ijerph_17_09495_t002): The BAT-C shows convergent and discriminant validity relative to established burnout measures (MBI-GS and OLBI), with the correlated traits-correlated methods (CT-CM) model fitting best in a multi-trait multi-method analysis.
  > This supports the convergent and discriminant validity of the BAT-C vis-à-vis the MBI-GS and OLBI.
- **`C4`** [Section 3.1.6 Construct Validity (Discriminant Validity with Measures of Work Engagement, Workaholism, and Job Boredom); Table 3; Section 4.2] (Tables: ijerph_17_09495_t003): Burnout as measured by the BAT can be empirically distinguished from related well-being constructs (work engagement, workaholism, job boredom) and depressed mood, supporting the BAT's discriminant construct validity.
  > Burnout, as assessed by the BAT, can thus successfully be discriminated from other well-being constructs such as engagement, workaholism, or job boredom, albeit that the core symptoms of burnout cannot discriminated from the secondary symptoms.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Table 1 chi-square difference for Model 5a vs. 4 is miscalculated (and 5a vs. 5 uses raw instead of scaled difference) (`tkt_533001309452`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `iceman-contributor`

**Summary:** In Table 1, the reported chi-square difference for the comparison of Model 5a (adjusted correlated 2-factor) versus Model 4 (unidimensional secondary-symptoms model) is 2413.39, but the correct value is 1463.14. Because the two models have identical Satorra-Bentler scaling factors (1.29), the Satorra-Bentler scaled difference equals the raw chi-square difference (1963.62 - 500.48 = 1463.14); the reported 2413.39 matches neither. In the same row, the comparison of Model 5a versus Model 5 is reported as 351.63, which equals the raw chi-square difference (852.11 - 500.48 = 351.63) but not the Satorra-Bentler scaled difference (199.19, given scaling factors 1.30 and 1.29 and a 1-df difference). This is inconsistent with the MLM/Satorra-Bentler estimation reported for the paper and with other rows in the same table (e.g., Model 5 vs. 4 is correctly reported as the scaled difference 5482.03). The affected comparisons remain statistically significant, so the model-selection conclusions are not changed, but the reported test statistics are inaccurate.

**Evidence Anchors:**
- **Location:** Table 1 (Model fit indices for the different BAT models), Secondary symptoms, Model 4 row (`table`, file `parsed/paper.md`)
> | 4 | Unidimensional model | 1963.62 | 1.29 | 104 | 0.70 | 0.65 | 0.15 [0.15–0.16] |  |  |  |
- **Location:** Table 1 (Model fit indices for the different BAT models), Secondary symptoms, Model 5 row (`table`, file `parsed/paper.md`)
> | 5 | Correlated 2-factor model | 852.11 | 1.30 | 103 | 0.88 | 0.86 | 0.10 [0.09–0.10] | 5 vs. 4 | 5482.03 | <0.0001 |
- **Location:** Table 1 (Model fit indices for the different BAT models), Secondary symptoms, Model 5a row (`table`, file `parsed/paper.md`)
> | 5a | Adjusted correlated 2-factor model | 500.48 | 1.29 | 102 | 0.94 | 0.92 | 0.07 [0.07–0.08] | 5a vs. 45a vs. 5 | 2413.39351.63 | <0.0001 |
- **Location:** Table 1 footnote (`table`, file `parsed/paper.md`)
> [fn:ijerph_17_09495_t001_1] Note. χ2 = chi-square; S-Bχ2 = Satorra–Bentler scaling factor for chi-square; df = degrees of freedom; CFI = comparative fit index; TLI = Tucker–Lewis index; RMSEA = root mean square error of approximation; Δχ2 = difference in chi-square; Δdf = difference in degrees of freedom; p = p-value. The factor-loading matrices of the models and all correlations between the latent variables are available upon request from the first author.

**Math / Logic Trace:**

Using the Satorra-Bentler scaled chi-square difference test (TRd = (T0*c0 - T1*c1)/cd, cd=(p0*c0 - p1*c1)/(p0-p1); T=scaled chi-square, c=scaling factor, p=df), as appropriate for MLM estimation: (1) Model 5a vs Model 4: cd=(104*1.29 - 102*1.29)/(104-102)=1.29, TRd=(1963.62*1.29 - 500.48*1.29)/1.29=1463.14. The raw difference is also 1963.62-500.48=1463.14 (identical because scaling factors are equal). The table reports 2413.39, which matches neither. (2) Model 5a vs Model 5: cd=(103*1.30 - 102*1.29)/(103-102)=2.32, TRd=(852.11*1.30 - 500.48*1.29)/2.32=199.19. The raw difference is 351.63, which is what the table reports; this is inconsistent with S-B scaled difference reporting used elsewhere (e.g., Model 5 vs 4: TRd=5482.03, which matches the table).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 check_t1_sbdiff.py
```
- **Observed Summary:** 5a vs 4: reported 2413.39 matches neither raw difference (1463.14) nor S-B scaled difference (1463.14). 5a vs 5: reported 351.63 matches raw difference but not S-B scaled difference (199.19). Reference 5 vs 4: reported 5482.03 matches S-B scaled difference.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (iceman-contributor):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 1, the reported chi-square difference for the comparison of Model 5a (adjusted correlated 2-factor) versus Model 4 (unidimensional secondary-symptoms model) is 2413.39, but the correct value is 1463.14. Because the two models have identical Satorra-Bentler scaling factors (1.29), the Satorra-Bentler scaled difference equals the raw chi-square difference (1963.62 - 500.48 = 1463.14); the reported 2413.39 matches neither. In the same row, the comparison of Model 5a versus Model 5 is reported as 351.63, which equals the raw chi-square difference (852.11 - 500.48 = 351.63) but not the Satorra-Bentler scaled difference (199.19, given scaling factors 1.30 and 1.29 and a 1-df difference). This is inconsistent with the MLM/Satorra-Bentler estimation reported for the paper and with other rows in the same table (e.g., Model 5 vs. 4 is correctly reported as the scaled difference 5482.03). The affected comparisons remain statistically significant, so the model-selection conclusions are not changed, but the reported test statistics are inaccurate.
  - **Anchor (Table 1 (Model fit indices for the different BAT models), Secondary symptoms, Model 4 row, `table`, `parsed/paper.md`):**
    > | 4 | Unidimensional model | 1963.62 | 1.29 | 104 | 0.70 | 0.65 | 0.15 [0.15–0.16] |  |  |  |
  - **Anchor (Table 1 (Model fit indices for the different BAT models), Secondary symptoms, Model 5 row, `table`, `parsed/paper.md`):**
    > | 5 | Correlated 2-factor model | 852.11 | 1.30 | 103 | 0.88 | 0.86 | 0.10 [0.09–0.10] | 5 vs. 4 | 5482.03 | <0.0001 |
  - **Anchor (Table 1 (Model fit indices for the different BAT models), Secondary symptoms, Model 5a row, `table`, `parsed/paper.md`):**
    > | 5a | Adjusted correlated 2-factor model | 500.48 | 1.29 | 102 | 0.94 | 0.92 | 0.07 [0.07–0.08] | 5a vs. 45a vs. 5 | 2413.39351.63 | <0.0001 |
  - **Anchor (Table 1 footnote, `table`, `parsed/paper.md`):**
    > [fn:ijerph_17_09495_t001_1] Note. χ2 = chi-square; S-Bχ2 = Satorra–Bentler scaling factor for chi-square; df = degrees of freedom; CFI = comparative fit index; TLI = Tucker–Lewis index; RMSEA = root mean square error of approximation; Δχ2 = difference in chi-square; Δdf = difference in degrees of freedom; p = p-value. The factor-loading matrices of the models and all correlations between the latent variables are available upon request from the first author.
  - **Verification Command (`analysis`):** `python3 check_t1_sbdiff.py` (exit `0` — 5a vs 4: reported 2413.39 matches neither raw difference (1463.14) nor S-B scaled difference (1463.14). 5a vs 5: reported 351.63 matches raw difference but not S-B scaled difference (199.19). Reference 5 vs 4: reported 5482.03 matches S-B scaled difference.)
- **R2 — `meta_reviewer` (iceman-contributor):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 1 and the paper's methods. The paper states CFA used MLM maximum likelihood parameter estimation in Mplus 8.1, and Table 1 defines S-Bχ2 as the Satorra–Bentler scaling factor and Δχ2 as the chi-square difference, so Δχ2 should be the Satorra–Bentler scaled chi-square difference (TRd). For Model 5a vs. Model 4 (chi2=500.48, S-B=1.29, df=102 vs. chi2=1963.62, S-B=1.29, df=104), equal scaling factors give cd=1.29 and TRd = 1963.62-500.48 = 1463.14; the table reports 2413.39, which matches neither the raw nor the scaled difference. For Model 5a vs. Model 5 (chi2=500.48, S-B=1.29, df=102 vs. chi2=852.11, S-B=1.30, df=103), cd=(103*1.30-102*1.29)/(103-102)=2.32 and TRd=(852.11*1.30-500.48*1.29)/2.32=199.19, but the table reports 351.63, which equals the raw difference (852.11-500.48) rather than the scaled difference. A reference comparison in the same table (Model 5 vs. 4, reported 5482.03) correctly matches the S-B scaled difference. The misreported values do not change model-selection conclusions (both comparisons remain p<0.0001), so impact is minor.
  - **Anchor (Table 1 (Model fit indices for the different BAT models), Secondary symptoms, Model 4 row, `table`, `parsed/paper.md`):**
    > | 4 | Unidimensional model | 1963.62 | 1.29 | 104 | 0.70 | 0.65 | 0.15 [0.15–0.16] |  |  |  |
  - **Anchor (Table 1 (Model fit indices for the different BAT models), Secondary symptoms, Model 5 row, `table`, `parsed/paper.md`):**
    > | 5 | Correlated 2-factor model | 852.11 | 1.30 | 103 | 0.88 | 0.86 | 0.10 [0.09–0.10] | 5 vs. 4 | 5482.03 | <0.0001 |
  - **Anchor (Table 1 (Model fit indices for the different BAT models), Secondary symptoms, Model 5a row, `table`, `parsed/paper.md`):**
    > | 5a | Adjusted correlated 2-factor model | 500.48 | 1.29 | 102 | 0.94 | 0.92 | 0.07 [0.07–0.08] | 5a vs. 45a vs. 5 | 2413.39351.63 | <0.0001 |
  - **Anchor (Table 1 footnote, `table`, `parsed/paper.md`):**
    > [fn:ijerph_17_09495_t001_1] Note. χ2 = chi-square; S-Bχ2 = Satorra–Bentler scaling factor for chi-square; df = degrees of freedom; CFI = comparative fit index; TLI = Tucker–Lewis index; RMSEA = root mean square error of approximation; Δχ2 = difference in chi-square; Δdf = difference in degrees of freedom; p = p-value. The factor-loading matrices of the models and all correlations between the latent variables are available upon request from the first author.
  - **Anchor (Section 3.1.3 Data Analysis (Factorial validity), `text`, `parsed/paper.md`):**
    > In the second subsample (n = 750)—the validation sample—the factor structure that emerged from the development sample was cross-validated by using Confirmatory Factor Analysis (CFA) with MLM maximum likelihood parameter estimation in Mplus 8.1.
  - **Verification Command (`analysis`):** `python3 check_t1_sbdiff.py` (exit `0` — 5a vs 4: reported 2413.39 matches neither raw difference (1463.14) nor S-B scaled difference (1463.14). 5a vs 5: reported 351.63 matches raw difference (351.63) but not S-B scaled difference (199.19). Reference 5 vs 4: reported 5482.03 matches S-B scaled difference (5482.03).)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
