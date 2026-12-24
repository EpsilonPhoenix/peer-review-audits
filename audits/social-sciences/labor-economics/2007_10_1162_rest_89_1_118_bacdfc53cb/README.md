# Audit Report: Lousy and Lovely Jobs: The Rising Polarization of Work in Britain

## Executive Summary

- **Paper ID:** `10_1162_rest_89_1_118_bacdfc53cb`
- **Status:** `completed`
- **Authors:** Maarten Goos, Alan Manning
- **Year:** 2007
- **Venue:** The Review of Economics and Statistics
- **Discipline:** Social Sciences
- **DOI:** `10.1162/rest.89.1.118`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Descriptive occupational employment/wage polarization analysis: quadratic regressions of job employment growth on initial log median wages (LFS/NES, UK 1975-1999), supplemented by DOT task measures and counterfactual wage/skill decompositions
- **Generated At:** 2026-12-24 00:17:29 UTC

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
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Section III (Trends in the Quality of Jobs), Table IIa, Figures I-II] (Tables: table_2 (Table IIa)): UK employment polarized between 1975/79 and 1995/99: employment growth was higher in low-paid and high-paid jobs and lower in middling jobs, producing a U-shaped relationship between employment growth and initial job wages.
  > The linear term in (1) is negative and the quadratic term positive implying a U-shaped relationship between employment growth and the initial level of wages.
- **`C2`** [Section III (Regression estimates), Tables IIa-IIc, Table III] (Tables: table_2, table_3, table_4, table_5): The job polarization pattern is robust across data sources (LFS/NES), job definitions (3-digit occupation and occupation-by-industry), employment measures (bodies and hours), and holds for men and women separately (though more marked for men).
  > But, as Table IIb and Table IIc show, one observes similar patterns for male and female employment considered separately although the trends are more marked for men.
- **`C3`** [Section I (Routine Jobs, Non-routine Jobs and Technical Change) and Section III (Employment Growth by Occupation), Tables I, IV-VI] (Tables: table_1, table_6, table_7, table_8): The pattern of job growth is consistent with the Autor-Levy-Murnane routinization hypothesis: non-routine cognitive/interactive tasks are concentrated in high-wage jobs and non-routine manual tasks in low-wage jobs, while routine tasks are concentrated in middling jobs; growing jobs include high-paid professional/managerial roles and low-paid service jobs, while declining jobs are routine middling occupations.
  > Since non-routine jobs are concentrated in both tails of the wage distribution, the ALM hypothesis predicts an increasing polarization of the workforce into lousy and lovely jobs.
- **`C4`** [Section VIII (Can Supply Changes explain Relative Wage Changes?), Table XI, Figure IX] (Tables: table_13 (Table XI)): Changes in labor supply composition (increased female participation and changing age composition) can explain only a small part of the observed polarization/wage dispersion changes; job polarization is not primarily a supply-side composition effect.
  > Though the coefficients do have the appropriate signs to predict the J-shape and are mostly significant, a comparison shows that the supply changes can only explain a small part of the change in wage dispersion.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
