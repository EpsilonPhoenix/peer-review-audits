# Audit Report: Beyond confidence: Development of a measure assessing the 5C psychological antecedents of vaccination

## Executive Summary

- **Paper ID:** `10_1371_journal_pone_0208601_bcd38d0e85`
- **Status:** `completed`
- **Authors:** Cornelia Betsch, Philipp Schmid, Dorothee Heinemeier, Lars Korn, Cindy Holtmann, Robert Böhm
- **Year:** 2018
- **Venue:** PLoS ONE
- **Discipline:** Social Sciences
- **DOI:** `10.1371/journal.pone.0208601`
- **PMCID:** `PMC6285469`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Three cross-sectional survey studies using exploratory common factor analysis (Varimax rotation), internal consistency (Cronbach's alpha), convergent/discriminant Pearson correlations with validated psychological constructs, and stepwise/binary logistic regressions predicting self-reported vaccination behavior.
- **Generated At:** 2026-12-28 21:51:09 UTC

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

- **`C1`** [Abstract; Section Study 1 > Results (sec:sec018, sec:sec019)] (Tables: pone_0208601_t002): Study 1 (N = 1,445 across two German convenience samples) develops an initial 15-item, 4-factor scale explaining 65% of total variance with Cronbach's alphas of .88 (confidence), .77 (constraints), .67 (complacency), and .75 (calculation), all correlating significantly with vaccination behavior and intention (r between -.14 and .84, all ps < .01).
  > In a final factor analysis (S3 Table, right) the four factors explained 65% of the total variance.
- **`C2`** [Abstract; Section Study 2 > Results (sec:sec032, sec:sec034); Table 3 (pone_0208601_t003)] (Tables: pone_0208601_t003): Study 2 (N = 1,003 German sample representative of age, gender, and parenthood) refines confidence (alpha = .80), constraints (.81), complacency (.75), and calculation (.80) into 3-item sub-scales, finds collective responsibility unreliable (alpha = .47, reduced to 1 item), and validates a 5-item short scale yielding similar regression R^2 (.15) as the long scale.
  > R2 for the full models were also similar (corrected R2 = .15 for the long and .15 for the short scale).
- **`C3`** [Section Study 2 > Predicting vaccination behavior: General vs. specific measurement of the 5Cs (sec:sec036); Table 4 (pone_0208601_t004)] (Tables: pone_0208601_t004): In Study 2, general vs. vaccine-specific 5C wording yields comparable predictive power for MMR (Nagelkerke R^2 = .309 vs. .305, n = 144), HPV (.169 vs. .224, n = 154), and influenza (.352 vs. .579, n = 543) vaccinations.
  > Overall, there was no general advantage for the specific scale. The amount of explained variance increased in two of the three cases (HPV, flu) when measured specifically but remained similar in the third case (MMR).
- **`C4`** [Section Study 3 > Item analysis and validation (sec:sec048); Table 5 (pone_0208601_t005)] (Tables: pone_0208601_t005): Study 3 (N = 350 US parents on MTurk) finalizes the 15-item English/German 5C scale with five 3-item sub-scales achieving Cronbach's alphas of .85 (confidence), .76 (complacency), .85 (constraints), .78 (calculation), and .71 (collective responsibility).
  > The sub-scale’s Cronbach’s α was .71; its correlation with communal orientation was r = -.17, p < .001; for downplaying negative qualities (social desirability) r = -.32, p < .001, and .09, ns, for emphasizing positive qualities.
- **`C5`** [Abstract; Section Study 3 > Comparison with existing measures (sec:sec049); Table 6 (pone_0208601_t006); Table 7 (pone_0208601_t007)] (Tables: pone_0208601_t006, pone_0208601_t007): Across seven vaccine-hesitancy/acceptance measures in Study 3, the 5C scale consistently explains nearly the highest variance (Nagelkerke R^2) in binary logistic regressions predicting flu (21% vs max 22% for VCI), MMR (40% vs max 42% for VAS), and HPV (35% vs max 40% for VCI) vaccination uptake.
  > In all cases the 5C scale consistently explained nearly as much variance (21% for flu, 40% for MMR and 35% for HPV).

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_c012585f700e` | `sample_drift` | `HIGH` | sec:sec049 | max_N=1445 | min_analysis_N=97 (-1348, -93.3%) | Unexplained sample size drop from 1445 (sec:abstract) to 97 (sec:sec049): drop of 1348 observations (93.3%) with no nearby exclusion/attrition explanation. (`N = 1,445 (sec:abstract) -> n = 97 (sec:sec049)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [MEDIUM] Table 7 header vaccination percentages mismatch their own fractions by 5.0–5.7 pp, and 5C HPV Complacency OR mismatches exp(B) (`tkt_cbd066fd42c6`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Table 7 (Study 3 logistic regressions), all three column headers report vaccination percentages that disagree with the parenthetical fraction printed immediately beside them by 5.0 to 5.7 percentage points: Flu reports 48.0% (168 out of 317 = 53.00%; 168/350 = 48.00%), MMR reports 83.0% (268 out of 302 = 88.74%; 268/320 = 83.75%), and HPV reports 53.6% (52 out of 88 = 59.09%; 52/97 = 53.61%). Separately, in the 5C HPV regression row, Complacency reports B = 0.171 and OR = 1.231, but exp(0.171) = 1.186; the value 1.231 is identical to exp(0.208) = 1.231 in the Constraints row directly above it.

**Evidence Anchors:**
- **Location:** Table 7 header, Flu column (`table`, file `parsed/tables/pone_0208601_t007.json`)
> Own flu vaccinationn = 316 in the regression48.0% vaccinated (168 out of 317) / B
- **Location:** Table 7 header, MMR column (`table`, file `parsed/tables/pone_0208601_t007.json`)
> Child’s MMR vaccination(child ≥ 2 yrs) n = 301 in the regression83.0% vaccinated (268 out of 302) / B
- **Location:** Table 7 header, HPV column (`table`, file `parsed/tables/pone_0208601_t007.json`)
> Child’s HPV vaccination(child ≥ 11 yrs) n = 97,53.6% vaccinated (52 out of 88) / B
- **Location:** Table 7, 5C Complacency row (`table`, file `parsed/paper.md`)
> | Complacency | 0.155 | 0.12 | 1.167 |  | -0.343 | 0.211 | 0.710 |  | 0.171 | 0.280 | 1.231 |  |

**Math / Logic Trace:**

Flu: 168/317 = 53.00% vs reported 48.0% (168/350 = 48.00%, diff -5.00 pp). MMR: 268/302 = 88.74% vs reported 83.0% (268/320 = 83.75%, diff -5.74 pp). HPV: 52/88 = 59.09% vs reported 53.6% (52/97 = 53.61%, diff -5.49 pp). Odds ratio check: for 5C HPV Constraints, B = 0.208 -> exp(0.208) = 1.231 (matches reported 1.231). For 5C HPV Complacency, B = 0.171 -> exp(0.171) = 1.186, not 1.231 (diff +0.045).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 -c "import math; print(round(168/317*100,2), round(268/302*100,2), round(52/88*100,2), round(math.exp(0.171),3), round(math.exp(0.208),3))"
```
- **Observed Summary:** Outputs '53.0 88.74 59.09 1.186 1.231', contradicting Table 7's 48.0%, 83.0%, 53.6%, and Complacency OR 1.231.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 7 (Study 3 logistic regressions), all three column headers report vaccination percentages that disagree with the parenthetical fraction printed immediately beside them by 5.0 to 5.7 percentage points: Flu reports 48.0% (168 out of 317 = 53.00%; 168/350 = 48.00%), MMR reports 83.0% (268 out of 302 = 88.74%; 268/320 = 83.75%), and HPV reports 53.6% (52 out of 88 = 59.09%; 52/97 = 53.61%). Separately, in the 5C HPV regression row, Complacency reports B = 0.171 and OR = 1.231, but exp(0.171) = 1.186; the value 1.231 is identical to exp(0.208) = 1.231 in the Constraints row directly above it.
  - **Anchor (Table 7 header, Flu column, `table`, `parsed/tables/pone_0208601_t007.json`):**
    > Own flu vaccinationn = 316 in the regression48.0% vaccinated (168 out of 317) / B
  - **Anchor (Table 7 header, MMR column, `table`, `parsed/tables/pone_0208601_t007.json`):**
    > Child’s MMR vaccination(child ≥ 2 yrs) n = 301 in the regression83.0% vaccinated (268 out of 302) / B
  - **Anchor (Table 7 header, HPV column, `table`, `parsed/tables/pone_0208601_t007.json`):**
    > Child’s HPV vaccination(child ≥ 11 yrs) n = 97,53.6% vaccinated (52 out of 88) / B
  - **Anchor (Table 7, 5C Complacency row, `table`, `parsed/paper.md`):**
    > | Complacency | 0.155 | 0.12 | 1.167 |  | -0.343 | 0.211 | 0.710 |  | 0.171 | 0.280 | 1.231 |  |
  - **Verification Command (`analysis`):** `python3 -c "import math; print(round(168/317*100,2), round(268/302*100,2), round(52/88*100,2), round(math.exp(0.171),3), round(math.exp(0.208),3))"` (exit `0` — Outputs '53.0 88.74 59.09 1.186 1.231', contradicting Table 7's 48.0%, 83.0%, 53.6%, and Complacency OR 1.231.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 7 headers and rows. All three parenthetical fractions contradict the adjacent reported vaccination percentages by 5.0-5.7 pp (168/317 = 53.00% vs 48.0%; 268/302 = 88.74% vs 83.0%; 52/88 = 59.09% vs 53.6%), likely due to dividing by total/eligible subgroup counts rather than valid-response denominators. In addition, 5C HPV Complacency reports B = 0.171 with OR = 1.231, whereas exp(0.171) = 1.186 (1.231 matches exp(0.208) from the Constraints row directly above it). No footnote explains these discrepancies.
  - **Anchor (Table 7 header, Flu column, `table`, `parsed/tables/pone_0208601_t007.json`):**
    > Own flu vaccinationn = 316 in the regression48.0% vaccinated (168 out of 317) / B
  - **Verification Command (`analysis`):** `python3 -c "import math; print(round(168/317*100,2), round(268/302*100,2), round(52/88*100,2), round(math.exp(0.171),3))"` (exit `0` — Outputs '53.0 88.74 59.09 1.186', confirming all four errors in Table 7.)

### [MEDIUM] Table 7 omits Bonferroni significance asterisks on all six single-score flu regressions despite Wald p <= 5.6e-6 (`tkt_d22f92912b38`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `statcheck_decision_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Table 7 marks coefficients surviving Bonferroni correction with '* significant at < 0.001 which is the Bonferroni-corrected level of significance' (while the Discussion text cites 0.0015). In the Flu column, all six total-score comparator models (PACV, VCS, GVCI, VHS, VAS, VCI) lack the '*' marker even though their Wald statistics |B/SE| range from 4.54 to 5.98, corresponding to two-sided p-values between 2.17e-9 and 5.62e-6—all far below 0.001. Meanwhile, the 5C Confidence row and the same comparators' MMR/HPV rows carry '*' markers.

**Evidence Anchors:**
- **Location:** Table 7 footnote (`footnote`, file `parsed/paper.md`)
> * significant at < 0.001 which is the Bonferroni-corrected level of significance.
- **Location:** Table 7, PACV total-score row (`table`, file `parsed/paper.md`)
> | PACV | -0.079 | 0.017 | 0.924 | 0.13 | -0.133 | 0.028 | 0.876* | 0.27 | -0.086 | 0.031 | 0.918 | 0.18 |
- **Location:** Table 7, VCI total-score row (`table`, file `parsed/paper.md`)
> | VCI | 0.778 | 0.130 | 2.178 | 0.21 | 0.857 | 0.168 | 2.356* | 0.28 | 0.961 | 0.253 | 2.615* | 0.34 |

**Math / Logic Trace:**

Under the Wald test z = B/SE (two-sided): PACV (-0.079/0.017 = -4.647, p = 3.37e-6), VCS (0.308/0.062 = 4.968, p = 6.77e-7), GVCI (0.731/0.161 = 4.540, p = 5.62e-6), VHS (0.827/0.155 = 5.335, p = 9.53e-8), VAS (-0.485/0.096 = -5.052, p = 4.37e-7), VCI (0.778/0.130 = 5.985, p = 2.17e-9). Every single one is < 0.001 (and < 0.0015), yet none carries the '*' marker in Table 7.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 -c "import math; [print(m, round(b/se,3), f'{math.erfc(abs(b/se)/math.sqrt(2)):.2e}') for m,b,se in [('PACV',-0.079,0.017),('VCS',0.308,0.062),('GVCI',0.731,0.161),('VHS',0.827,0.155),('VAS',-0.485,0.096),('VCI',0.778,0.130)]]"
```
- **Observed Summary:** All six flu total-score Wald tests have two-sided p between 2.17e-9 and 5.62e-6, yet Table 7 omits the Bonferroni '*' marker on all six.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Table 7 marks coefficients surviving Bonferroni correction with '* significant at < 0.001 which is the Bonferroni-corrected level of significance' (while the Discussion text cites 0.0015). In the Flu column, all six total-score comparator models (PACV, VCS, GVCI, VHS, VAS, VCI) lack the '*' marker even though their Wald statistics |B/SE| range from 4.54 to 5.98, corresponding to two-sided p-values between 2.17e-9 and 5.62e-6—all far below 0.001. Meanwhile, the 5C Confidence row and the same comparators' MMR/HPV rows carry '*' markers.
  - **Anchor (Table 7 footnote, `footnote`, `parsed/paper.md`):**
    > * significant at < 0.001 which is the Bonferroni-corrected level of significance.
  - **Anchor (Table 7, PACV total-score row, `table`, `parsed/paper.md`):**
    > | PACV | -0.079 | 0.017 | 0.924 | 0.13 | -0.133 | 0.028 | 0.876* | 0.27 | -0.086 | 0.031 | 0.918 | 0.18 |
  - **Anchor (Table 7, VCI total-score row, `table`, `parsed/paper.md`):**
    > | VCI | 0.778 | 0.130 | 2.178 | 0.21 | 0.857 | 0.168 | 2.356* | 0.28 | 0.961 | 0.253 | 2.615* | 0.34 |
  - **Verification Command (`analysis`):** `python3 -c "import math; [print(m, round(b/se,3), f'{math.erfc(abs(b/se)/math.sqrt(2)):.2e}') for m,b,se in [('PACV',-0.079,0.017),('VCS',0.308,0.062),('GVCI',0.731,0.161),('VHS',0.827,0.155),('VAS',-0.485,0.096),('VCI',0.778,0.130)]]"` (exit `0` — All six flu total-score Wald tests have two-sided p between 2.17e-9 and 5.62e-6, yet Table 7 omits the Bonferroni '*' marker on all six.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 7 and its footnote. All six single-score comparator models for Flu (PACV, VCS, GVCI, VHS, VAS, VCI) have Wald |B/SE| between 4.54 and 5.98 (two-sided p <= 5.62e-6), far below both the footnote's '< 0.001' threshold and the text's '.0015' threshold, yet none carries the Bonferroni asterisk '*'.
  - **Anchor (Table 7 footnote, `footnote`, `parsed/paper.md`):**
    > * significant at < 0.001 which is the Bonferroni-corrected level of significance.
  - **Verification Command (`analysis`):** `python3 -c "import math; [print(m, f'{math.erfc(abs(b/se)/math.sqrt(2)):.2e}') for m,b,se in [('PACV',-0.079,0.017),('VCS',0.308,0.062),('GVCI',0.731,0.161),('VHS',0.827,0.155),('VAS',-0.485,0.096),('VCI',0.778,0.130)]]"` (exit `0` — All six flu total-score Wald tests have two-sided p <= 5.62e-6 yet omit '*' in Table 7.)

### [MEDIUM] Study 3 collective responsibility vs. communal orientation reports r = -.17, p < .001 (exact p = .0014) and reverses the predicted and Study 2 positive sign (`tkt_f585a65902e3`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `statcheck_decision_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Study 3 (N = 350), the authors validate the newly finalized 3-item collective responsibility sub-scale by reporting 'its correlation with communal orientation was r = -.17, p < .001'. With N = 350 (df = 348), r = -0.17 yields t = -3.2182 and two-sided p = 0.00141, which exceeds 0.001. Moreover, the negative sign contradicts both Table 2's hypothesis ('communal orientation (+)') and Study 2's reported correlation (r = 0.35, Table 3) without explanation—potentially reflecting a coding/directionality error or a weak reversed construct.

**Evidence Anchors:**
- **Location:** Section Study 3 > Results > Item analysis and validation (`text`, file `parsed/paper.md`)
> The sub-scale’s Cronbach’s α was .71; its correlation with communal orientation was r = -.17, p < .001; for downplaying negative qualities (social desirability) r = -.32, p < .001, and .09, ns, for emphasizing positive qualities.
- **Location:** Table 3 (Study 2), Collective responsibility row (`table`, file `parsed/paper.md`)
> | When everyone is vaccinated, I don’t have to get vaccinated, too. | communal orientation | n.a. | 0.35 |

**Math / Logic Trace:**

For Pearson correlation r = -0.17 with N = 350 (df = 348), t = r * sqrt((N - 2) / (1 - r^2)) = -0.17 * sqrt(348 / 0.9711) = -3.2182. The two-sided p-value is 0.00141 > 0.001 (so p < .001 is incorrect). Substantively, Table 2 hypothesizes a positive correlation with communal orientation and Study 2 reports r = +0.35, whereas Study 3 reports r = -0.17 with no discussion of the sign reversal.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
/home/agent/auto-peer-review/.venv/bin/python -c "import math; from scipy import stats; r,n=-0.17,350; t=r*math.sqrt((n-2)/(1-r**2)); print(round(t,4), round(2*stats.t.sf(abs(t),n-2),5))"
```
- **Observed Summary:** Outputs '-3.2182 0.00141', refuting the reported p < .001.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Study 3 (N = 350), the authors validate the newly finalized 3-item collective responsibility sub-scale by reporting 'its correlation with communal orientation was r = -.17, p < .001'. With N = 350 (df = 348), r = -0.17 yields t = -3.2182 and two-sided p = 0.00141, which exceeds 0.001. Moreover, the negative sign contradicts both Table 2's hypothesis ('communal orientation (+)') and Study 2's reported correlation (r = 0.35, Table 3) without explanation—potentially reflecting a coding/directionality error or a weak reversed construct.
  - **Anchor (Section Study 3 > Results > Item analysis and validation, `text`, `parsed/paper.md`):**
    > The sub-scale’s Cronbach’s α was .71; its correlation with communal orientation was r = -.17, p < .001; for downplaying negative qualities (social desirability) r = -.32, p < .001, and .09, ns, for emphasizing positive qualities.
  - **Anchor (Table 3 (Study 2), Collective responsibility row, `table`, `parsed/paper.md`):**
    > | When everyone is vaccinated, I don’t have to get vaccinated, too. | communal orientation | n.a. | 0.35 |
  - **Verification Command (`analysis`):** `/home/agent/auto-peer-review/.venv/bin/python -c "import math; from scipy import stats; r,n=-0.17,350; t=r*math.sqrt((n-2)/(1-r**2)); print(round(t,4), round(2*stats.t.sf(abs(t),n-2),5))"` (exit `0` — Outputs '-3.2182 0.00141', refuting the reported p < .001.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. For r = -0.17 with N = 350 (df = 348), the exact two-sided t-test yields t = -3.2182 and p = 0.00141, exceeding the reported threshold of p < .001. Moreover, the negative sign contradicts both Table 2's hypothesis ('communal orientation (+)') and Study 2 Table 3's positive correlation (r = 0.35), with no explanation in the text, footnotes, or discussion. This directly weakens the Study 3 validation of the newly finalized collective responsibility sub-scale.
  - **Anchor (Section Study 3 > Results > Item analysis and validation, `text`, `parsed/paper.md`):**
    > The sub-scale’s Cronbach’s α was .71; its correlation with communal orientation was r = -.17, p < .001; for downplaying negative qualities (social desirability) r = -.32, p < .001, and .09, ns, for emphasizing positive qualities.
  - **Verification Command (`analysis`):** `/home/agent/auto-peer-review/.venv/bin/python -c "import math; from scipy import stats; r,n=-0.17,350; t=r*math.sqrt((n-2)/(1-r**2)); print(round(t,4), round(2*stats.t.sf(abs(t),n-2),5))"` (exit `0` — Outputs '-3.2182 0.00141', confirming exact p > 0.001.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
