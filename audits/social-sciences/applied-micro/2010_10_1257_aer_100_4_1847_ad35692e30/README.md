# Audit Report: The Gender Wage Gap and Domestic Violence

## Executive Summary

- **Paper ID:** `10_1257_aer_100_4_1847_ad35692e30`
- **Status:** `completed`
- **Authors:** Anna Aizer
- **Year:** 2010
- **Venue:** American Economic Review
- **Discipline:** Social Sciences
- **DOI:** `10.1257/aer.100.4.1847`
- **PMCID:** `PMC4123456`
- **Paper Type:** `theoretical_formal`
- **Identification Strategy:** Incomplete PDF: contains Online Appendix I (asymmetric Nash bargaining model of domestic violence) and Online Appendix II (wage-change exogeneity regression test in Appendix Table 1, county/year FE with linear trends).
- **Generated At:** 2026-12-28 22:11:55 UTC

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
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Online Appendix I (Theorem 1, Lemmas 1-3)]: Online Appendix I (Theorem 1) proves that under strict concavity, differentiability, and homotheticity of utility functions, an increase in a woman's relative outside income (alpha) increases her Nash bargaining utility and reduces domestic violence (V).
  > The above simple model of household bargaining shows that under certain reasonable assumptions (namely strict concavity, differentiability and homotheticity of utility functions) an increase in a woman’s relative income leads to a decline in violence against her.
- **`C2`** [Online Appendix II; Appendix Table 1 (cols 1-4)] (Tables: table_1): Online Appendix II (Appendix Table 1, cols 1-4, N=1144) shows that labor-force composition covariates (college enrollment, non-intimate homicides, immigration, incarceration flows, pop 15-44) have no statistically significant impact on state-based female or male wage measures.
  > As is evident from the table, these variables appear to have no significant impact on either female or male wages as constructed according to equation (1). The point estimates are all small and imprecise.
- **`C3`** [Online Appendix II; Appendix Table 1 (cols 5-8)] (Tables: table_1): Online Appendix II (Appendix Table 1, cols 5-8, N=934) reports similar regressions using industry-structure wages, stating that college enrollment estimates for males are slightly larger and more precisely estimated though still insignificant.
  > While the results are somewhat similar to those in columns 1-4, the point estimates for education (college enrollment) are slightly larger and more precisely estimated for males, though still relatively small and insignificant.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
