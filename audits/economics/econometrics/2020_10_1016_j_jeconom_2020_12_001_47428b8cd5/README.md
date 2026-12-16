# Audit Report: Difference-in-Differences with multiple time periods

## Executive Summary

- **Paper ID:** `10_1016_j_jeconom_2020_12_001_47428b8cd5`
- **Status:** `completed`
- **Authors:** Brantly Callaway, Pedro H. C. Sant’Anna
- **Year:** 2020
- **Venue:** Journal of Econometrics
- **DOI:** `10.1016/j.jeconom.2020.12.001`
- **Paper Type:** `methodological`
- **Identification Strategy:** Staggered Difference-in-Differences (DiD) with multiple time periods and conditional parallel trends
- **Generated At:** 2026-11-28 23:23:59 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-hydrogen-medium`
- **`reviewer`:** `gemini-4-neon-high`
- **`meta_reviewer`:** `gemini-4-neon-high`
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

- **`C1`** [Section 1 (Introduction, pp. 2-3) & Section 2 (Identifying Assumptions & Nonparametric Identification, pp. 5-14)]: In staggered Difference-in-Differences setups with multiple time periods and variation in treatment timing, group-time average treatment effects ATT(g, t) are nonparametrically point-identified under limited treatment anticipation and conditional parallel trends (using never-treated or not-yet-treated comparison groups) via outcome regression, inverse probability weighting, or doubly-robust estimands.
  > We provide suﬃcient conditions related to treatment anticipation behavior and conditional parallel trends under which these group-time average treatment eﬀects are nonparametrically point-identiﬁed.
- **`C2`** [Section 3 (Summarizing Group-Time Average Treatment Effects, pp. 14-18) & Section 4 (Estimation and Inference, pp. 18-26); Table 1] (Tables: table_1): Group-time average treatment effects ATT(g, t) can be aggregated into interpretable partial summary parameters (event-study by length of exposure, group-specific, and calendar-time effects) and overall treatment effect parameters, with asymptotically valid simultaneous inference conducted via a multiplier bootstrap procedure.
  > We provide ways to aggregate the potentially large number of group-time average treatment eﬀects into a variety of intuitive summary parameters and discuss speciﬁc aggregation schemes that can be used to highlight diﬀerent sources of treatment eﬀect heterogeneity across groups and time periods.
- **`C3`** [Section 5 (The Effect of Minimum Wage Policy on Teen Employment & Results, pp. 26-30); Table 2 & Table 3 Panel (a)] (Tables: table_2, table_3): Under the unconditional parallel trends assumption, state minimum wage increases between 2001 and 2007 are estimated to reduce county-level teen employment across 2,284 counties in 29 states: the simple weighted average ATT is -5.2% (SE 0.006), the group-specific overall ATT is -3.9% (SE 0.007), and dynamic event-study effects grow from -2.7% on impact (e=0) to -13.6% three years post-treatment (e=3), broadly consistent with the unconditional TWFE estimate of -3.7% (SE 0.006).
  > A two-way ﬁxed eﬀects model with a post treatment dummy variable also provides similar results, indicating 3.7% lower teen employment due to increasing the minimum wage.
- **`C4`** [Section 5 (Results, pp. 30-31); Table 3 Panel (b)] (Tables: table_3): Under the conditional parallel trends assumption (conditioning on county region, population, median income, fraction white, high school graduates, and poverty rate via the doubly-robust estimator), minimum wage increases still significantly reduce teen employment (simple weighted average -3.3%, SE 0.007; group-specific overall -3.1%, SE 0.007; event study -2.4% at e=0 to -7.1% at e=3), whereas the TWFE regression with region-year fixed effects yields a small, statistically insignificant estimate of -0.8% (SE 0.006).
  > Interestingly, we ﬁnd quite diﬀerent results using our approach than are suggested by the two-way ﬁxed eﬀects regression approach. In particular, we continue to ﬁnd evidence that increasing the minimum wage tended to reduce teen employment. The estimated group-time average treatment eﬀects range from 0.9% lower teen employment (not statistically diﬀerent from 0) in 2006 for the group of states ﬁrst treated in 2006 to 7.1% lower teen employment in 2007 for states ﬁrst treated in 2004. Now, 3 of 7 group-time average treatment eﬀects are statistically signiﬁcant.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 4)

### [HIGH] Table 3 Panel (b) Calendar Time Effects violate Eq. (3.8)/Table 1 and contradict the other rows of Table 3 Panel (b) and Figure 1 (`tkt_923265b9d14b`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-neon-high`

**Summary:** In Table 3 Panel (b) (Conditional Parallel Trends, p. 30), the reported Calendar Time Effects for t=2006 (-0.030, SE 0.009), t=2007 (-0.049, SE 0.007), and the Calendar Time Single Parameter (-0.033, SE 0.012) are mathematically incompatible with the paper's own group-size-weighted definition in Eq. (3.8) and Table 1 (theta_c(t) = sum_g 1{t>=g} P(G=g|G<=t) ATT(g,t)) and directly contradict the other rows of Table 3 Panel (b). Using the exact group weights (p_2004, p_2006, p_2007) = (0.110, 0.245, 0.645) that match all 18 entries of Table 3 Panel (a) and all 15 remaining entries of Table 3 Panel (b) to within 0.0005, Panel (b) Calendar Time Effects must be t=2006: -0.022 (exact -0.02190, reported -0.030, error -0.00810), t=2007: -0.038 (exact -0.03834, reported -0.049, error -0.01066, >1.5 SE), and Single Parameter: -0.029 (exact -0.02880, reported -0.033, error -0.00420). The reported values (-0.030, -0.049, -0.033) instead match unweighted averages across treated cohorts (-0.02956, -0.04928, -0.03345).

**Evidence Anchors:**
- **Location:** Section 5, Table 3 Panel (b), p. 30 (`table`, file `parsed/paper.md`)
> Group-Speciﬁc Eﬀects
> g=2004
> g=2006
> g=2007
> -0.044
> -0.029
> -0.029
> -0.031
> (0.020)
> (0.008)
> (0.008)
> (0.007)
> Event Study
> e=0
> e=1
> e=2
> e=3
> -0.024
> -0.041
> -0.050
> -0.071
> -0.046
> (0.006)
> (0.009)
> (0.022)
> (0.026)
> (0.013)
> Calendar Time Eﬀects
> t=2004
> t=2005
> t=2006
> t=2007
> -0.030
> -0.025
> -0.030
> -0.049
> -0.033
> (0.022)
> (0.021)
> (0.009)
> (0.007)
> (0.012)
> Event Study
> e=0
> e=1
> w/ Balanced Groups
> -0.016
> -0.041
> -0.028
> (0.010)
> (0.009)
> (0.008)
- **Location:** Section 3.1.3, Eq. (3.8), p. 17 (`text`, file `parsed/paper.md`)
> θc(˜t) =
> X
> g∈G
> 1{˜t ≥g}P(G = g|G ≤˜t)ATT(g, t)
> (3.8)
- **Location:** Section 5, p. 30 (`text`, file `parsed/paper.md`)
> tended to reduce teen employment. The estimated group-time average treatment eﬀects range from 0.9%
> lower teen employment (not statistically diﬀerent from 0) in 2006 for the group of states ﬁrst treated
> in 2006 to 7.1% lower teen employment in 2007 for states ﬁrst treated in 2004. Now, 3 of 7 group-time
> average treatment eﬀects are statistically signiﬁcant. The average eﬀect of increasing the minimum wage

**Math / Logic Trace:**

1. Pure Table 3 Panel (b) proof (no external data or Figure 1 required): In the empirical application there are three treated cohorts g in {2004, 2006, 2007} with group shares (p4, p6, p7) summing to 1 and conditional share w4 = p4/(p4+p6). Because g=2004 is the sole cohort treated in 2004-2005 and the sole cohort with exposure e=2,3, Table 3 Panel (b) directly gives ATT(2004,2004) = theta_c(2004) = -0.030, ATT(2004,2005) = theta_c(2005) = -0.025, ATT(2004,2006) = theta_es(2) = -0.050, ATT(2004,2007) = theta_es(3) = -0.071, theta_sel(2004) = -0.044, theta_sel(2006) = -0.029, and ATT(2007,2007) = theta_sel(2007) = -0.029. 2. By Table 1 / Eqs. (3.4), (3.7), (3.8), (3.11), the exact identity theta_es(0) + theta_c(2007) - 2*theta_sel^O == p4 * [ATT(2004,2004) + ATT(2004,2007) - 2*theta_sel(2004)] holds for all (p4, p6, p7) (all g=2006 and g=2007 terms cancel identically). Plugging Table 3 Panel (b) values (-0.024 + (-0.049) - 2*(-0.031) = -0.011; -0.030 - 0.071 - 2*(-0.044) = -0.013) gives p4 = 0.8462, and across the entire +/-0.0005 rounding hypercube forces p4 in [0.6429, 1.0000]. 3. Yet the Group-Specific row alone (theta_sel^O = p4*(-0.044) + (1-p4)*(-0.029) = -0.031) forces p4 in [0.0667, 0.2000] (midpoint 0.1333) across the entire +/-0.0005 rounding hypercube—strictly disjoint from [0.6429, 1.0000]. 4. Similarly, the exact identity theta_c(2006) - theta_es^bal(0,1) == w4 * [ATT(2004,2006) - ATT(2004,2004)] (where ATT(2006,2006) cancels identically) yields w4 = (-0.030 - (-0.016))/(-0.050 - (-0.030)) = 0.7000, forcing w4 in [0.6190, 0.7895] under +/-0.0005 rounding, contradicting w4 in [0.2857, 0.3810] (midpoint 0.3333) implied by theta_es^bal(0,1) = -0.016 and the text's ATT(2006,2006) = -0.009 (p. 30). 5. Extracting the exact vector-graphic coordinates of all 14 post-treatment ATT(g,t) estimates from Figure 1 (p. 29) confirms that (p4, p6, p7) = (0.110, 0.245, 0.645) reproduces all 18 entries of Table 3 Panel (a) (max error 0.00046) and all 15 non-discrepant entries of Panel (b) (max error 0.00050), whereas Panel (b) weighted Calendar Time Effects are t=2006: -0.02190 (vs -0.030), t=2007: -0.03834 (vs -0.049), and Single Parameter: -0.02880 (vs -0.033). Unweighted cohort means yield -0.02956 (-0.030), -0.04928 (-0.049), and -0.03345 (-0.033), matching all three reported cells.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
uv run python verify_table3_calendar.py
```
- **Observed Summary:** Confirmed symbolic identities (residual 0) and exact +/-0.0005 rounding-hypercube contradiction in Table 3 Panel (b): p4 in [0.0667, 0.2000] vs [0.6429, 1.0000]; w4 in [0.2857, 0.3810] vs [0.6190, 0.7895]. Figure 1 vector check confirms p=(0.110,0.245,0.645) fits all 18 Panel (a) and 15 other Panel (b) cells within 0.0005, while Panel (b) t=2006 (-0.02190 vs -0.030), t=2007 (-0.03834 vs -0.049), and Single (-0.02880 vs -0.033) deviate by 0.0042-0.0107.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-neon-high):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 3 Panel (b) (Conditional Parallel Trends, p. 30), the reported Calendar Time Effects for t=2006 (-0.030, SE 0.009), t=2007 (-0.049, SE 0.007), and the Calendar Time Single Parameter (-0.033, SE 0.012) are mathematically incompatible with the paper's own group-size-weighted definition in Eq. (3.8) and Table 1 (theta_c(t) = sum_g 1{t>=g} P(G=g|G<=t) ATT(g,t)) and directly contradict the other rows of Table 3 Panel (b). Using the exact group weights (p_2004, p_2006, p_2007) = (0.110, 0.245, 0.645) that match all 18 entries of Table 3 Panel (a) and all 15 remaining entries of Table 3 Panel (b) to within 0.0005, Panel (b) Calendar Time Effects must be t=2006: -0.022 (exact -0.02190, reported -0.030, error -0.00810), t=2007: -0.038 (exact -0.03834, reported -0.049, error -0.01066, >1.5 SE), and Single Parameter: -0.029 (exact -0.02880, reported -0.033, error -0.00420). The reported values (-0.030, -0.049, -0.033) instead match unweighted averages across treated cohorts (-0.02956, -0.04928, -0.03345).
  - **Anchor (Section 5, Table 3 Panel (b), p. 30, `table`, `parsed/paper.md`):**
    > Group-Speciﬁc Eﬀects
    > g=2004
    > g=2006
    > g=2007
    > -0.044
    > -0.029
    > -0.029
    > -0.031
    > (0.020)
    > (0.008)
    > (0.008)
    > (0.007)
    > Event Study
    > e=0
    > e=1
    > e=2
    > e=3
    > -0.024
    > -0.041
    > -0.050
    > -0.071
    > -0.046
    > (0.006)
    > (0.009)
    > (0.022)
    > (0.026)
    > (0.013)
    > Calendar Time Eﬀects
    > t=2004
    > t=2005
    > t=2006
    > t=2007
    > -0.030
    > -0.025
    > -0.030
    > -0.049
    > -0.033
    > (0.022)
    > (0.021)
    > (0.009)
    > (0.007)
    > (0.012)
    > Event Study
    > e=0
    > e=1
    > w/ Balanced Groups
    > -0.016
    > -0.041
    > -0.028
    > (0.010)
    > (0.009)
    > (0.008)
  - **Anchor (Section 3.1.3, Eq. (3.8), p. 17, `text`, `parsed/paper.md`):**
    > θc(˜t) =
    > X
    > g∈G
    > 1{˜t ≥g}P(G = g|G ≤˜t)ATT(g, t)
    > (3.8)
  - **Anchor (Section 5, p. 30, `text`, `parsed/paper.md`):**
    > tended to reduce teen employment. The estimated group-time average treatment eﬀects range from 0.9%
    > lower teen employment (not statistically diﬀerent from 0) in 2006 for the group of states ﬁrst treated
    > in 2006 to 7.1% lower teen employment in 2007 for states ﬁrst treated in 2004. Now, 3 of 7 group-time
    > average treatment eﬀects are statistically signiﬁcant. The average eﬀect of increasing the minimum wage
  - **Verification Command (`analysis`):** `uv run python verify_table3_calendar.py` (exit `0` — Confirmed symbolic identities (residual 0) and exact +/-0.0005 rounding-hypercube contradiction in Table 3 Panel (b): p4 in [0.0667, 0.2000] vs [0.6429, 1.0000]; w4 in [0.2857, 0.3810] vs [0.6190, 0.7895]. Figure 1 vector check confirms p=(0.110,0.245,0.645) fits all 18 Panel (a) and 15 other Panel (b) cells within 0.0005, while Panel (b) t=2006 (-0.02190 vs -0.030), t=2007 (-0.03834 vs -0.049), and Single (-0.02880 vs -0.033) deviate by 0.0042-0.0107.)
- **R2 — `meta_reviewer` (gemini-4-neon-high):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified and confirmed via both pure Table 3 Panel (b) algebra and direct vector-graphics extraction of Figure 1 from raw/paper.pdf, after inspecting all footnotes, Table 3 notes, and Section 5 text. No footnote or note indicates any switch from Eq. (3.8)/Table 1 group-size weighting to unweighted cohort means in Panel (b) Calendar Time Effects. Purely within Panel (b) (allowing completely arbitrary cohort weights (p4, p6, p7) independent of Panel (a)), the exact identities theta_es(0) + theta_c(2007) - 2*theta_sel^O = p4*[ATT(2004,2004) + ATT(2004,2007) - 2*theta_sel(2004)] and theta_sel^O = p4*(-0.044) + (1-p4)*(-0.029) force disjoint rounding-hypercube intervals p4 in [0.6429, 1.0000] vs [0.0667, 0.2000], proving internal contradiction regardless of sample composition. Independent vector extraction of all 14 post-treatment ATT(g,t) coordinates from Figure 1 (p. 29) confirms that (p4, p6, p7) = (0.110, 0.245, 0.645) matches all 18 entries of Panel (a) (including group-weighted Calendar Time Effects, max |diff| = 0.00047) and all 15 non-discrepant entries of Panel (b) (max |diff| = 0.00050), whereas Panel (b) Calendar Time Effects must be t=2006: -0.02190 (reported -0.030, diff +0.00810), t=2007: -0.03834 (reported -0.049, diff +0.01067, >1.5 SE), and Single Parameter: -0.02880 (reported -0.033, diff +0.00420). The reported Panel (b) values match unweighted cohort means (-0.02955, -0.04927, -0.03344).
  - **Anchor (Section 5, Table 3 Notes, p. 30, `table`, `parsed/paper.md`):**
    > average treatment eﬀects by the timing of the minimum wage increase; here, g indexes the year that a county is ﬁrst treated. The
    > row ‘Event Study’ reports average treatment eﬀects by the length of exposure to the minimum wage increase; here, e indexes the
    > length of exposure to the treatment. The row ‘Calendar Time Eﬀects’ reports average treatment eﬀects by year; here, t indexes
    > the year. The row ‘Event Study w/ Balanced Groups’ reports average treatment eﬀects by length of exposure using a ﬁxed set
    > of groups at all lengths of exposure; here, e indexes the length of exposure and the sample consists of counties that have at least
    > two years of exposure to minimum wage increases. The column ‘Single Parameters’ represents a further aggregation of each type
    > of parameter, as discussed in the text. The estimates in Panel (b) use the the doubly robust estimator discussed in the text.
  - **Anchor (Section 5, Table 3 Panel (b) Calendar Time Effects, p. 30, `table`, `parsed/paper.md`):**
    > Calendar Time Eﬀects
    > t=2004
    > t=2005
    > t=2006
    > t=2007
    > -0.030
    > -0.025
    > -0.030
    > -0.049
    > -0.033
    > (0.022)
    > (0.021)
    > (0.009)
    > (0.007)
    > (0.012)
  - **Verification Command (`analysis`):** `uv run python meta_verify_r1_tickets.py` (exit `0` — Independently confirmed disjoint rounding hypercubes in Panel (b) (p4 in [0.0667, 0.2000] vs [0.6429, 1.0000]) and Figure 1 vector extraction showing Panel (b) weighted calendar effects (-0.02190, -0.03834, -0.02880) vs reported (-0.030, -0.049, -0.033) which match unweighted cohort means (-0.02955, -0.04927, -0.03344).)

### [HIGH] Incorrect quotient-rule term in influence function M^{dr,nev,2}_{g,t,delta} (p. 22) and bootstrap analogue (p. 37) invalidates Theorems 2-3 under outcome-regression misspecification (`tkt_6bda6b6c427c`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `gemini-4-neon-high`

**Summary:** In Section 4.1 (p. 22, defining the influence function psi^{dr,nev}_{g,t,delta} for Theorem 2) and identically in Appendix A (p. 37, defining the sample analogue M_hat^{dr,nev,2}_{g,t,delta} for the multiplier bootstrap in Theorem 3), the second term of M^{dr,nev,2}_{g,t,delta} is erroneously written as a single expectation -E[alpha^{ps,nev}_g(pi_g) * w^{comp}_g(pi_g) * Delta * dot_p_g(pi_g)] rather than the product of two expectations -E[w^{comp}_g(pi_g) * Delta] * E[alpha^{ps,nev}_g(pi_g) * dot_p_g(pi_g)] required by the quotient rule. Under Claim (4.5) when the propensity score is correctly specified and the outcome regression is misspecified, this invalidates Theorem 2's asymptotic covariance matrix Sigma and Theorem 3's multiplier bootstrap variance, violates exact shift-invariance of the Hajek DR estimator, and produces severely miscalibrated standard errors.

**Evidence Anchors:**
- **Location:** Section 4.1, definition of M^{dr,nev,2}_{g,t,delta}, p. 22 (`text`, file `parsed/paper.md`)
> αps,nev
> g
> (πg) · wcomp
> g
> (πg) ·
- **Location:** Appendix A, Proof of Theorem 3, definition of M_hat^{dr,nev,2}_{g,t,delta}, p. 37 (`appendix`, file `parsed/paper.md`)
> −En
> h
> bαps,nev
> g
> (bπg) · bwcomp,nev
> g
> (bπg) ·
- **Location:** Section 4.1, Claim (4.5) and Theorem 2, p. 22 (`text`, file `parsed/paper.md`)
> Claim (4.5) says that either the working parametric model for the generalized propensity score is correctly
> speciﬁed, or the working outcome regression model for the comparison group is correctly speciﬁed.
> The next theorem establishes the joint limiting distribution of [
> ATT
> dr,nev
> t≥(g−δ).
> Theorem 2. Under Assumptions 1-4, 6-8, for each g and t such that g ∈Gδ, t ∈{2, . . . T −δ} and
> t ≥g −δ, provided that (4.5) is true,

**Math / Logic Trace:**

1. Let A(pi) = p_g(X; pi)*C / (1 - p_g(X; pi)) and Delta(beta) = Y_t - Y_{g-delta-1} - m^{nev}_{g,t,delta}(X; beta), so w^{comp}_g(pi) = A(pi)/E[A(pi)] and dot_A(pi)/E[A(pi)] = alpha^{ps,nev}_g(pi) * dot_p_g(pi). 2. In Eq. (4.1), the comparison term is -E_n[A(pi_hat)*Delta(beta_hat)] / E_n[A(pi_hat)]. Differentiating E[A(pi)*Delta]/E[A(pi)] with respect to pi by the quotient rule yields: M^{dr,nev,2,true} = E[dot_A(pi)*Delta]/E[A(pi)] - (E[A(pi)*Delta]/E[A(pi)]) * (E[dot_A(pi)]/E[A(pi)]) = E[alpha^{ps,nev}_g(pi)*Delta*dot_p_g(pi)] - E[w^{comp}_g(pi)*Delta] * E[alpha^{ps,nev}_g(pi)*dot_p_g(pi)]. (Note the paper itself correctly factors out M_hat^{comp} = E_n[w_hat^{comp}*Delta] when differentiating w_hat^{comp} on p. 38 in I_hat^{5,comp}, contradicting its own formula on pp. 22 and 37.) 3. The paper's single-expectation second term -E[alpha^{ps,nev}_g(pi) * w^{comp}_g(pi) * Delta * dot_p_g(pi)] has incorrect scaling O(1/P(G_g=1)^2) instead of O(1/P(G_g=1)) and violates exact shift-invariance: adding a constant c to Delta leaves ATT_hat^{nev}_{dr} identically unchanged (since E_n[w_hat^{treat} - w_hat^{comp}] = 0), so d(M^{dr,nev,2})/dc must be 0. For M^{dr,nev,2,true}, the shift cancels via E[w^{comp}_g]=1, whereas for the paper's formula (even with no covariates and P(C=1)=q<1), M^{dr,nev,2,paper} = c * dot_p * (1 - q) / (p * q * (p - 1)) != 0. 4. In a bounded-X Monte Carlo experiment strictly satisfying Assumptions 1-4, 6-8 and Claim (4.5) (correctly specified logit PS, misspecified linear OLS OR; n=3000, R=800), empirical n*Var(ATT_hat) = 8.05 and Var(psi_true) = 7.71 (with exact 0 intercept entry in M2_true), whereas the paper's formula yields Var(psi_paper) = 21.28 (2.64x variance inflation) and wrong-sign M2_paper = [-0.660, -0.724] vs [0.000, +0.202].

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
uv run python verify_influence_function.py
```
- **Observed Summary:** SymPy confirmed exact quotient-rule formula M2_true and d(M2_true)/dc=0 while M2_paper(Delta=c) = c*dp*(1-q)/(p*q*(p-1)) != 0. Bounded-X Monte Carlo (n=3000, R=800; correct logit PS, misspecified linear OR) yielded empirical n*Var(ATT_hat)=8.0522, Var(psi_true)=7.7116, vs Var(psi_paper)=21.2846 (2.64x too large), with M2_true=[0.000, +0.202] vs M2_paper=[-0.660, -0.724].

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-neon-high):** `NEW` → `PROPOSED`
  - **Rationale:** In Section 4.1 (p. 22, defining the influence function psi^{dr,nev}_{g,t,delta} for Theorem 2) and identically in Appendix A (p. 37, defining the sample analogue M_hat^{dr,nev,2}_{g,t,delta} for the multiplier bootstrap in Theorem 3), the second term of M^{dr,nev,2}_{g,t,delta} is erroneously written as a single expectation -E[alpha^{ps,nev}_g(pi_g) * w^{comp}_g(pi_g) * Delta * dot_p_g(pi_g)] rather than the product of two expectations -E[w^{comp}_g(pi_g) * Delta] * E[alpha^{ps,nev}_g(pi_g) * dot_p_g(pi_g)] required by the quotient rule. Under Claim (4.5) when the propensity score is correctly specified and the outcome regression is misspecified, this invalidates Theorem 2's asymptotic covariance matrix Sigma and Theorem 3's multiplier bootstrap variance, violates exact shift-invariance of the Hajek DR estimator, and produces severely miscalibrated standard errors.
  - **Anchor (Section 4.1, definition of M^{dr,nev,2}_{g,t,delta}, p. 22, `text`, `parsed/paper.md`):**
    > αps,nev
    > g
    > (πg) · wcomp
    > g
    > (πg) ·
  - **Anchor (Appendix A, Proof of Theorem 3, definition of M_hat^{dr,nev,2}_{g,t,delta}, p. 37, `appendix`, `parsed/paper.md`):**
    > −En
    > h
    > bαps,nev
    > g
    > (bπg) · bwcomp,nev
    > g
    > (bπg) ·
  - **Anchor (Section 4.1, Claim (4.5) and Theorem 2, p. 22, `text`, `parsed/paper.md`):**
    > Claim (4.5) says that either the working parametric model for the generalized propensity score is correctly
    > speciﬁed, or the working outcome regression model for the comparison group is correctly speciﬁed.
    > The next theorem establishes the joint limiting distribution of [
    > ATT
    > dr,nev
    > t≥(g−δ).
    > Theorem 2. Under Assumptions 1-4, 6-8, for each g and t such that g ∈Gδ, t ∈{2, . . . T −δ} and
    > t ≥g −δ, provided that (4.5) is true,
  - **Verification Command (`analysis`):** `uv run python verify_influence_function.py` (exit `0` — SymPy confirmed exact quotient-rule formula M2_true and d(M2_true)/dc=0 while M2_paper(Delta=c) = c*dp*(1-q)/(p*q*(p-1)) != 0. Bounded-X Monte Carlo (n=3000, R=800; correct logit PS, misspecified linear OR) yielded empirical n*Var(ATT_hat)=8.0522, Var(psi_true)=7.7116, vs Var(psi_paper)=21.2846 (2.64x too large), with M2_true=[0.000, +0.202] vs M2_paper=[-0.660, -0.724].)
- **R2 — `meta_reviewer` (gemini-4-neon-high):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified by visual inspection of raw/paper.pdf pp. 22, 37, and 38, analytical quotient-rule derivation, and an independent bounded-X Monte Carlo experiment strictly satisfying Assumptions 1-4, 6-8 and Claim (4.5). Differentiating E[A(pi)*Delta]/E[A(pi)] with respect to pi yields E[alpha^{ps,nev}_g(pi)*Delta*dot_p_g(pi)] - E[w^{comp}_g(pi)*Delta] * E[alpha^{ps,nev}_g(pi)*dot_p_g(pi)], yet both Section 4.1 (p. 22) and Appendix A (p. 37) erroneously place w^{comp}_g(pi) inside a single expectation -E[alpha^{ps,nev}_g(pi)*w^{comp}_g(pi)*Delta*dot_p_g(pi)]. No erratum or correction exists in the text or appendices; indeed, p. 38 correctly factors out M_hat^{comp} outside the sum in I_hat^{5,comp}, contradicting pp. 22 and 37. While both expressions vanish when the outcome regression is correctly specified, under the other branch of Claim (4.5) (correctly specified PS, misspecified OR), the paper formula violates shift-invariance and produces severely biased asymptotic and bootstrap variances (1.83x empirical n*Var(ATT_hat) in our independent Monte Carlo with n=2000, R=600, vs 1.03x for the true quotient-rule influence function; wrong-sign M2_paper = [-0.392, -0.467] vs M2_true = [0.000, +0.197]). This invalidates Theorems 2 and 3 as stated under Claim (4.5).
  - **Anchor (Section 4.1, definition of M^{dr,nev,2}_{g,t,delta}, p. 22, `text`, `parsed/paper.md`):**
    > αps,nev
    > g
    > (πg) · wcomp
    > g
    > (πg) ·
  - **Anchor (Appendix A, Proof of Theorem 3, definition of M_hat^{dr,nev,2}_{g,t,delta}, p. 37, `appendix`, `parsed/paper.md`):**
    > −En
    > h
    > bαps,nev
    > g
    > (bπg) · bwcomp,nev
    > g
    > (bπg) ·
  - **Verification Command (`analysis`):** `uv run python meta_verify_r1_tickets.py` (exit `0` — Independent bounded-X Monte Carlo (n=2000, R=600; correct logit PS, misspecified linear OLS OR) confirmed empirical n*Var(ATT_hat)=9.9287 vs True IF Var=10.2642 (1.034x) and Paper IF Var=18.1504 (1.828x), with M2_true=[0.000, +0.197] vs M2_paper=[-0.392, -0.467].)

### [MEDIUM] Appendix B repeated-cross-section weight w^{comp}_{ny}(a,b,s) uses (1-D_b) instead of (1-D_s) and Theorem B.1(ii) omits t < g_bar - delta (`tkt_18f2144464a7`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `gemini-4-neon-high`

**Summary:** In Appendix B (p. 40), the not-yet-treated repeated-cross-section comparison weight w^{comp}_{ny}(a, b, s) is defined with (1 - D_b) instead of (1 - D_s) in both its numerator and denominator. When evaluated at b = g - delta - 1 and s = t + delta inside ATT^{ny}_{ipw,rc}(g, t; delta) and ATT^{ny}_{dr,rc}(g, t; delta) (p. 41), (1 - D_{g-delta-1})(1 - G_g) selects units untreated at the pre-treatment baseline rather than units not yet treated by t + delta, breaking identification for both IPW and DR estimands even when delta = 0, there are no covariates, and all nuisance functions are exact. Additionally, Theorem B.1(ii) (p. 41) omits the upper bound t < g_bar - delta (present in Theorem 1(ii)), falsely claiming identification for t >= g_bar - delta when no not-yet-treated units exist (denominator 0).

**Evidence Anchors:**
- **Location:** Appendix B, definition of w^{comp}_{ny}(a,b,s), p. 40 (`appendix`, file `parsed/paper.md`)
> wcomp
> ny
> (a, b, s) = Tb · pa,s (X) (1 −Db) (1 −Ga)
> 1 −pa,s (X)
- **Location:** Appendix B, Theorem B.1(ii), p. 41 (`appendix`, file `parsed/paper.md`)
> (ii) If Assumption 5 in the main text holds, then, for all g and t such that g ∈Gδ, t ∈{2, . . . T −δ} and
> t ≥g −δ,
> ATT (g, t) = ATT ny
> ipw,rc (g, t; δ) = ATT ny
> or,rc (g, t; δ) = ATT ny
> dr,rc (g, t; δ) .

**Math / Logic Trace:**

1. Consider a 3-period staggered repeated-cross-section design (T=3, delta=0, no covariates X) satisfying Assumptions 1, 3, 5, 6, and B.1, with equal group shares P(G=2)=P(G=3)=P(G=inf)=1/3, constant untreated potential outcome means E[Y_t(0)|G=g] = mu_g (so parallel trends holds), and true ATT(2, 3) = tau. 2. Under Appendix B's stated definition of w^{comp}_{ny}(a,b,s) using (1 - D_b): at (a=2, b=3, s=3), (1 - D_3)(1 - G_2) = 1{G = inf}, giving E_M[w^{comp}_{ny}(2,3,3)*Y] = mu_inf. However, at (a=2, b=1, s=3), Assumption 1 gives D_1 = 0 a.s., so (1 - D_1)(1 - G_2) = 1{G in {3, inf}}, giving E_M[w^{comp}_{ny}(2,1,3)*Y] = (mu_3 + mu_inf)/2 instead of mu_inf. 3. Consequently, ATT^{ny}_{ipw,rc}(2, 3; 0) = tau + (mu_3 - mu_inf)/2 != tau whenever mu_3 != mu_inf. Even for ATT^{ny}_{dr,rc}(2, 3; 0) using the exact outcome regressions m^{rc,ny}_{3,1} = m^{rc,ny}_{3,3} = mu_inf, the pre-treatment residual term +E_M[w^{comp}_{ny}(2,1,3)*(Y - mu_inf)] = (mu_3 - mu_inf)/2 fails to vanish, so ATT^{ny}_{dr,rc}(2, 3; 0) = tau + (mu_3 - mu_inf)/2 != tau (e.g., for mu_2=0, mu_3=10, mu_inf=0, tau=1, both IPW_rc and DR_rc equal 6 instead of 1). Replacing (1 - D_b) with (1 - D_s) fixes both estimands. 4. Independently, when there is no never-treated group (G in {2, 3}, g_bar = 3, delta = 0), g=2 in G_0 and t=3 satisfy all stated hypotheses of Theorem B.1(ii) (g in G_delta, t in {2,...,T-delta}, t >= g - delta), yet D_3 = 1 a.s., so {D_3=0, G_2=0} has probability 0 and all three not-yet-treated estimands are undefined (0/0). Theorem B.1(ii) requires the missing condition t < g_bar - delta (as in Theorem 1(ii)).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
uv run python verify_appendix_b_rc.py
```
- **Observed Summary:** SymPy verified that for G in {2,3,inf} (T=3, delta=0, no covariates), Appendix B's stated w^{comp}_{ny}(a,b,s) yields bias (mu_3 - mu_inf)/2 for both ATT^{ny}_{ipw,rc}(2,3;0) and ATT^{ny}_{dr,rc}(2,3;0) (both equal 6 vs true ATT=1 when mu_3=10, mu_inf=0), while replacing (1-D_b) with (1-D_s) recovers tau exactly; also verified 0/0 degeneracy at t=g_bar=3 when no never-treated group exists.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-neon-high):** `NEW` → `PROPOSED`
  - **Rationale:** In Appendix B (p. 40), the not-yet-treated repeated-cross-section comparison weight w^{comp}_{ny}(a, b, s) is defined with (1 - D_b) instead of (1 - D_s) in both its numerator and denominator. When evaluated at b = g - delta - 1 and s = t + delta inside ATT^{ny}_{ipw,rc}(g, t; delta) and ATT^{ny}_{dr,rc}(g, t; delta) (p. 41), (1 - D_{g-delta-1})(1 - G_g) selects units untreated at the pre-treatment baseline rather than units not yet treated by t + delta, breaking identification for both IPW and DR estimands even when delta = 0, there are no covariates, and all nuisance functions are exact. Additionally, Theorem B.1(ii) (p. 41) omits the upper bound t < g_bar - delta (present in Theorem 1(ii)), falsely claiming identification for t >= g_bar - delta when no not-yet-treated units exist (denominator 0).
  - **Anchor (Appendix B, definition of w^{comp}_{ny}(a,b,s), p. 40, `appendix`, `parsed/paper.md`):**
    > wcomp
    > ny
    > (a, b, s) = Tb · pa,s (X) (1 −Db) (1 −Ga)
    > 1 −pa,s (X)
  - **Anchor (Appendix B, Theorem B.1(ii), p. 41, `appendix`, `parsed/paper.md`):**
    > (ii) If Assumption 5 in the main text holds, then, for all g and t such that g ∈Gδ, t ∈{2, . . . T −δ} and
    > t ≥g −δ,
    > ATT (g, t) = ATT ny
    > ipw,rc (g, t; δ) = ATT ny
    > or,rc (g, t; δ) = ATT ny
    > dr,rc (g, t; δ) .
  - **Verification Command (`analysis`):** `uv run python verify_appendix_b_rc.py` (exit `0` — SymPy verified that for G in {2,3,inf} (T=3, delta=0, no covariates), Appendix B's stated w^{comp}_{ny}(a,b,s) yields bias (mu_3 - mu_inf)/2 for both ATT^{ny}_{ipw,rc}(2,3;0) and ATT^{ny}_{dr,rc}(2,3;0) (both equal 6 vs true ATT=1 when mu_3=10, mu_inf=0), while replacing (1-D_b) with (1-D_s) recovers tau exactly; also verified 0/0 degeneracy at t=g_bar=3 when no never-treated group exists.)
- **R2 — `meta_reviewer` (gemini-4-neon-high):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified by visual inspection of raw/paper.pdf pp. 40-41 and symbolic verification in SymPy. On p. 40, w^{comp}_{ny}(a, b, s) is explicitly defined with (1 - D_b)(1 - G_a) instead of (1 - D_s)(1 - G_a) in both numerator and denominator. When plugged into ATT^{ny}_{ipw,rc}(g, t; delta) and ATT^{ny}_{dr,rc}(g, t; delta) at b = g - delta - 1 and s = t + delta (p. 41), (1 - D_{g-delta-1})(1 - G_g) averages over units untreated at the baseline rather than units not yet treated by t + delta. Even in a 3-period design WITH a never-treated group (G in {2, 3, inf}, delta = 0, no covariates, strictly satisfying Assumptions 1, 3, 5, 6, and B.1), both ATT^{ny}_{ipw,rc}(2,3;0) and ATT^{ny}_{dr,rc}(2,3;0) suffer exact bias (mu_3 - mu_inf)/2, falsifying Theorem B.1(ii) as stated. Replacing (1 - D_b) with (1 - D_s) eliminates the bias. Regarding the ticket secondary point (omission of t < g_bar - delta in Theorem B.1(ii)), we confirm the omission relative to Theorem 1(ii) and note as a subtle technical caveat that Assumption 6 (p. 9) itself literally states p_{g,t}(X) < 1 - eps for all t in {2,...,T} rather than t < g_bar, which would formally fail at t = T when no never-treated group exists (contradicting Remark 2 and Theorem 1(ii)); under the authors intended scope allowing g_bar <= T, omitting t < g_bar - delta in Theorem B.1(ii) is also an error (mirroring the omitted -delta in Lemma A.2 on p. 33).
  - **Anchor (Appendix B, definition of w^{comp}_{ny}(a,b,s), p. 40, `appendix`, `parsed/paper.md`):**
    > wcomp
    > ny
    > (a, b, s) = Tb · pa,s (X) (1 −Db) (1 −Ga)
    > 1 −pa,s (X)
  - **Anchor (Appendix B, Theorem B.1, p. 41, `appendix`, `parsed/paper.md`):**
    > Theorem B.1. Let Assumptions 1, 3, 6, and B.1 hold.
    > (i) If Assumption 4 in the main text holds, then, for all g and t such that g ∈Gδ, t ∈{2, . . . T −δ} and t ≥g−δ,
    > ATT (g, t) = ATT nev
    > ipw,rc (g, t; δ) = ATT nev
    > or,rc (g, t; δ) = ATT nev
    > dr,rc (g, t; δ) .
    > (ii) If Assumption 5 in the main text holds, then, for all g and t such that g ∈Gδ, t ∈{2, . . . T −δ} and
    > t ≥g −δ,
    > ATT (g, t) = ATT ny
    > ipw,rc (g, t; δ) = ATT ny
    > or,rc (g, t; δ) = ATT ny
    > dr,rc (g, t; δ) .
    > We defer the proof of Theorem B.1 to the Supplementary Appendix. The identiﬁcation results in Theorem B.1
  - **Anchor (Section 2.3, Assumption 6 (Overlap), p. 9, `text`, `parsed/paper.md`):**
    > Assumption 6 (Overlap). For each t ∈{2, . . . , T }, g ∈G, there exist some ε > 0 such that P (Gg = 1) >
    > ε and pg,t(X) < 1 −ε a.s..
  - **Verification Command (`analysis`):** `uv run python meta_verify_r1_tickets.py` (exit `0` — SymPy independently verified exact bias (mu_3 - mu_inf)/2 for both ATT^{ny}_{ipw,rc}(2,3;0) and ATT^{ny}_{dr,rc}(2,3;0) under G in {2,3,inf} (where all stated assumptions including Assumption 6 hold), and zero bias once (1 - D_b) is replaced by (1 - D_s).)

### [MEDIUM] Algorithm 1 Step 6 uses Sigma_hat(g,t)^{-1/2} instead of Sigma_hat(g,t)^{1/2} in simultaneous confidence band, invalidating Corollary 1 for all Sigma(g,t) != 1 (and Corollary 1 omits -delta) (`tkt_c4730d1621de`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `meta_reviewer` / `gemini-4-neon-high`

**Summary:** In Section 4.1 (p. 24), Algorithm 1 Step 6 defines the bootstrapped simultaneous confidence band for ATT(g,t) as C_hat(g,t) = [ATT_hat^{nev}_{dr}(g,t;delta) +/- c_hat_{1-alpha} * Sigma_hat(g,t)^{-1/2} / sqrt(n)], multiplying by the inverse standard deviation Sigma_hat(g,t)^{-1/2} (used to studentize in Step 5) instead of the standard deviation Sigma_hat(g,t)^{1/2}. This formula is dimensionally inconsistent (outcome units Y vs Y^{-1}), violates scale equivariance by a factor of s^{-2} under Y -> s*Y, and renders Corollary 1 (p. 24) false whenever Sigma(g,t) != 1 (e.g., for K=2 cells at alpha=0.05, Monte Carlo simultaneous coverage collapses to 17.8% at Sigma=4 and inflates to 100.0% at Sigma=0.25, whereas the corrected Sigma_hat^{1/2} achieves 94.3%-95.5%). In addition, Corollary 1 states simultaneous coverage over all t in {2, ..., T} rather than t in {2, ..., T - delta}, exceeding the domain of Theorems 1 and 2 when delta > 0.

**Evidence Anchors:**
- **Location:** Section 4.1, Algorithm 1 Steps 4-6, p. 24 (`text`, file `parsed/paper.md`)
> 3) Repeat steps 1-2 B times. 4) Compute a bootstrap estimator of the main diagonal of Σ1/2 such as
> the bootstrap interquartile range normalized by the interquartile range of the standard normal distribu-
> tion, bΣ1/2 (g, t) = (q0.75 (g, t) −q0.25 (g, t)) / (z0.75 −z0.25) , where qp (g, t) is the pth sample quantile of the
> ˆR∗(g, t) in the B draws, and zp is the pth quantile of the standard normal distribution. 5) For each boot-
> strap draw, compute t−testt≥(g−δ) = max(g,t)
> ˆR∗(g, t)
> bΣ (g, t)−1/2 . 5) Construct bc1−α as the empirical
> (1 −a)-quantile of the B bootstrap draws of t−testt≥(g−δ). 6) Construct the bootstrapped simultaneous
> conﬁdence band for ATT (g, t), t ≥(g −δ) , as bC (g, t) = [ [
> ATT
> nev
> dr (g, t; δ) ± bc1−αbΣ (g, t)−1/2 /√n].
- **Location:** Section 4.1, Corollary 1 header, p. 24 (`text`, file `parsed/paper.md`)
> The next corollary to Theorem 3 states that the simultaneous conﬁdence band for ATT (g, t) described
> in Algorithm 1 has correct asymptotic coverage.
> Corollary 1. Under the assumptions of Theorem 2, for any 0 < α < 1, as n →∞,
- **Location:** Section 4.1, Corollary 1 coverage index range, p. 24 (`text`, file `parsed/paper.md`)
> ATT (g, t) ∈bC (g, t)
> ∀t ∈{2, . . . , T } , g ∈Gδ : t ≥g −δ
- **Location:** Section 4.1, Theorem 2 time domain t in {2,...,T-delta}, p. 22 (`text`, file `parsed/paper.md`)
> Theorem 2. Under Assumptions 1-4, 6-8, for each g and t such that g ∈Gδ, t ∈{2, . . . T −δ} and
> t ≥g −δ, provided that (4.5) is true,
> √n( [

**Math / Logic Trace:**

1. By Theorem 2 (p. 22) and Theorem 3 (p. 24), R_hat^*(g,t) = sqrt(n)*(ATT_hat^*(g,t) - ATT_hat(g,t)) converges weakly in probability to N(0, Sigma) with marginal variance Sigma(g,t) = sigma_{g,t}^2. Algorithm 1 Step 4 defines Sigma_hat^{1/2}(g,t) = (q_{0.75}(g,t) - q_{0.25}(g,t))/(z_{0.75} - z_{0.25}) ->_p sigma_{g,t}. 2. Step 5 computes the studentized max statistic t-test = max_{(g,t)} |R_hat^*(g,t)| * Sigma_hat(g,t)^{-1/2} = max_{(g,t)} |R_hat^*(g,t)| / sigma_hat_{g,t}, and takes its empirical (1-alpha)-quantile c_hat_{1-alpha} ->_p c_{1-alpha}, where P(max_{(g,t)} |Z_{g,t}| <= c_{1-alpha}) = 1 - alpha for Z_{g,t} = N_{g,t}/sigma_{g,t} ~ N(0,1). 3. Inverting |sqrt(n)*(ATT_hat(g,t) - ATT(g,t))| / sigma_hat_{g,t} <= c_hat_{1-alpha} requires the half-width c_hat_{1-alpha} * Sigma_hat(g,t)^{+1/2} / sqrt(n). Instead, Step 6 writes C_hat(g,t) = [ATT_hat^{nev}_{dr}(g,t;delta) +/- c_hat_{1-alpha} * Sigma_hat(g,t)^{-1/2} / sqrt(n)], whose half-width is c_hat_{1-alpha} / (sigma_hat_{g,t} * sqrt(n)). 4. Under Y -> s*Y (s > 0), ATT_hat and sigma_hat scale by s while the stated half-width scales by s^{-1} (ratio s^{-2} relative to required scale equivariance). Asymptotically, P(ATT(g,t) in C_hat(g,t) for all g,t) converges to P(max_{(g,t)} |Z_{g,t}| * Sigma(g,t) <= c_{1-alpha}), which equals 1 - alpha only when Sigma(g,t) == 1 (for K=1, alpha=0.05: coverage is 0.3759 at Sigma=4, 0.0156 at Sigma=100, and 1.0000 at Sigma=0.25). 5. Additionally, Corollary 1 quantifies over t in {2, ..., T} instead of {2, ..., T - delta}; under Assumptions 1-4 and 6-8 with delta > 0, Theorem 1 (p. 11) and Theorem 2 (p. 22) only identify and establish asymptotic normality for t <= T - delta (as explicitly noted in Remark 6, p. 12).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
uv run python verify_algorithm1_corollary1.py
```
- **Observed Summary:** SymPy confirmed scale-equivariance ratio s^{-2} (vs 1 for corrected Sigma_hat^{1/2}) and exact K=1 asymptotic coverage 0.3759 (Sigma=4), 0.0156 (Sigma=100), 1.0000 (Sigma=0.25) at nominal 0.95. Monte Carlo of Algorithm 1 (K=2, n=500, B=400, R=1000, alpha=0.05) gave verbatim coverage 0.1780 (Sigma=4), 0.9460 (Sigma=1), 1.0000 (Sigma=0.25) vs corrected coverage 0.9430, 0.9550, 0.9490.

**Deliberation Transcript (R1–R4):**
- **R2 — `meta_reviewer` (gemini-4-neon-high):** `NEW` → `PROPOSED_BY_META`
  - **Rationale:** In Section 4.1 (p. 24), Algorithm 1 Step 6 defines the bootstrapped simultaneous confidence band for ATT(g,t) as C_hat(g,t) = [ATT_hat^{nev}_{dr}(g,t;delta) +/- c_hat_{1-alpha} * Sigma_hat(g,t)^{-1/2} / sqrt(n)], multiplying by the inverse standard deviation Sigma_hat(g,t)^{-1/2} (used to studentize in Step 5) instead of the standard deviation Sigma_hat(g,t)^{1/2}. This formula is dimensionally inconsistent (outcome units Y vs Y^{-1}), violates scale equivariance by a factor of s^{-2} under Y -> s*Y, and renders Corollary 1 (p. 24) false whenever Sigma(g,t) != 1 (e.g., for K=2 cells at alpha=0.05, Monte Carlo simultaneous coverage collapses to 17.8% at Sigma=4 and inflates to 100.0% at Sigma=0.25, whereas the corrected Sigma_hat^{1/2} achieves 94.3%-95.5%). In addition, Corollary 1 states simultaneous coverage over all t in {2, ..., T} rather than t in {2, ..., T - delta}, exceeding the domain of Theorems 1 and 2 when delta > 0.
  - **Anchor (Section 4.1, Algorithm 1 Steps 4-6, p. 24, `text`, `parsed/paper.md`):**
    > 3) Repeat steps 1-2 B times. 4) Compute a bootstrap estimator of the main diagonal of Σ1/2 such as
    > the bootstrap interquartile range normalized by the interquartile range of the standard normal distribu-
    > tion, bΣ1/2 (g, t) = (q0.75 (g, t) −q0.25 (g, t)) / (z0.75 −z0.25) , where qp (g, t) is the pth sample quantile of the
    > ˆR∗(g, t) in the B draws, and zp is the pth quantile of the standard normal distribution. 5) For each boot-
    > strap draw, compute t−testt≥(g−δ) = max(g,t)
    > ˆR∗(g, t)
    > bΣ (g, t)−1/2 . 5) Construct bc1−α as the empirical
    > (1 −a)-quantile of the B bootstrap draws of t−testt≥(g−δ). 6) Construct the bootstrapped simultaneous
    > conﬁdence band for ATT (g, t), t ≥(g −δ) , as bC (g, t) = [ [
    > ATT
    > nev
    > dr (g, t; δ) ± bc1−αbΣ (g, t)−1/2 /√n].
  - **Anchor (Section 4.1, Corollary 1 header, p. 24, `text`, `parsed/paper.md`):**
    > The next corollary to Theorem 3 states that the simultaneous conﬁdence band for ATT (g, t) described
    > in Algorithm 1 has correct asymptotic coverage.
    > Corollary 1. Under the assumptions of Theorem 2, for any 0 < α < 1, as n →∞,
  - **Anchor (Section 4.1, Corollary 1 coverage index range, p. 24, `text`, `parsed/paper.md`):**
    > ATT (g, t) ∈bC (g, t)
    > ∀t ∈{2, . . . , T } , g ∈Gδ : t ≥g −δ
  - **Anchor (Section 4.1, Theorem 2 time domain t in {2,...,T-delta}, p. 22, `text`, `parsed/paper.md`):**
    > Theorem 2. Under Assumptions 1-4, 6-8, for each g and t such that g ∈Gδ, t ∈{2, . . . T −δ} and
    > t ≥g −δ, provided that (4.5) is true,
    > √n( [
  - **Verification Command (`analysis`):** `uv run python verify_algorithm1_corollary1.py` (exit `0` — SymPy confirmed scale-equivariance ratio s^{-2} (vs 1 for corrected Sigma_hat^{1/2}) and exact K=1 asymptotic coverage 0.3759 (Sigma=4), 0.0156 (Sigma=100), 1.0000 (Sigma=0.25) at nominal 0.95. Monte Carlo of Algorithm 1 (K=2, n=500, B=400, R=1000, alpha=0.05) gave verbatim coverage 0.1780 (Sigma=4), 0.9460 (Sigma=1), 1.0000 (Sigma=0.25) vs corrected coverage 0.9430, 0.9550, 0.9490.)
- **R3 — `reviewer` (gemini-4-neon-high):** `PROPOSED_BY_META` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified directly against both raw/paper.pdf (visual inspection and raw PDF extraction of printed pp. 11, 12, 23, 24, 25, and 36) and parsed/paper.md, as well as via independent SymPy and exact asymptotic coverage calculations. Both parts of the Meta-Reviewer's finding hold unequivocally and are not OCR/parsing artifacts: (1) On printed p. 24 of raw/paper.pdf, Algorithm 1 Step 4 defines Sigma_hat^{1/2}(g,t) = (q_{0.75}(g,t) - q_{0.25}(g,t))/(z_{0.75} - z_{0.25}) as a bootstrap estimator of the main diagonal of Sigma^{1/2} (standard deviation, units of Y), Step 5 studentizes via |R_hat^*(g,t)| * Sigma_hat(g,t)^{-1/2}, and Step 6 literally prints C_hat(g,t) = [ATT_hat^{nev}_{dr}(g,t;delta) +/- c_hat_{1-alpha} * Sigma_hat(g,t)^{-1/2} / sqrt(n)] rather than Sigma_hat(g,t)^{1/2}. Inverting the Step 5 sup-t statistic requires half-width c_hat_{1-alpha} * Sigma_hat(g,t)^{1/2} / sqrt(n); the printed Step 6 half-width differs by a factor of Sigma(g,t)^{-1}, equals the correct half-width if and only if Sigma(g,t) = 1 (which explains why Remark 11's constant-width special case Sigma_hat(g,t) = 1 survives), inverts relative interval widths across heterogeneous cells (for Sigma = diag(4.0, 0.25), printed hw_1/hw_2 = 0.250 vs true 4.000, reducing exact K=2 independent asymptotic simultaneous coverage at alpha=0.05 from 0.9500 to 0.4239), and at the paper's own Table 3 empirical variance scale (n = 2284, SE = 0.006 => Sigma ~ 0.0822) inflates the half-width by 12.16x (1.0000 asymptotic coverage). No erratum or Appendix proof of Corollary 1 corrects this in the manuscript. (2) Corollary 1 (p. 24) quantifies simultaneous coverage over all t in {2, ..., T} under the assumptions of Theorem 2, whereas Theorem 1(i) (p. 11), Remark 6 (p. 12), Assumption 8 (p. 22), Theorem 2 (printed p. 23; note a minor 1-page footer offset in the Meta-Reviewer's citation of p. 22, which does not affect the substance), and the Proof of Theorem 3 (Appendix A, p. 36) all restrict the identified and asymptotically normal domain to t in {2, ..., T - delta} whenever delta > 0. Re-running the Meta-Reviewer's verify_algorithm1_corollary1.py also reproduced all reported symbolic and Monte Carlo figures verbatim.
  - **Anchor (Section 4.1, Algorithm 1 Step 6, p. 24 (confirmed in raw/paper.pdf p. 24), `text`, `parsed/paper.md`):**
    > (1 −a)-quantile of the B bootstrap draws of t−testt≥(g−δ). 6) Construct the bootstrapped simultaneous
    > conﬁdence band for ATT (g, t), t ≥(g −δ) , as bC (g, t) = [ [
    > ATT
    > nev
    > dr (g, t; δ) ± bc1−αbΣ (g, t)−1/2 /√n].
  - **Anchor (Section 4.1, Remark 11, p. 25, `text`, `parsed/paper.md`):**
    > Remark 11. In Algorithm 1 we have required an estimator for the main diagonal of Σ. However, we
    > note that if one takes bΣ (g, t) = 1 for all (g, t), the result in Corollary 1 continues to hold. However, the
    > resulting “constant width” simultaneous conﬁdence band may be of larger length; see, e.g., Montiel Olea
    > and Plagborg-Møller (2018) and Freyberger and Rai (2018).
  - **Anchor (Section 2.2, Remark 6, p. 12, `text`, `parsed/paper.md`):**
    > Remark 6. Theorem 1 suggests that we can identify ATT(g, t) only for groups in Gδ ⊆G which can
    > involve dropping some “early treated” groups due to anticipation eﬀects. When δ = 0, i.e. when there is
    > no anticipation, Gδ = G. Theorem 1 also suggests that we can identify ATT (g, t) only until t = T −δ
    > because of potential treatment anticipation behavior. In applications where some units are known to never
    > participate in the treatment (including periods after time period T ), however, we can identify ATT(g, t)
    > up to t = T by using these units as a valid comparison group for all time periods t = T −δ + 1, . . . , T ,
    > provided that an appropriate parallel trends assumption is satisﬁed.
  - **Anchor (Appendix A, Proof of Theorem 3, p. 36, `appendix`, `parsed/paper.md`):**
    > it suﬃces to show that, for all g and t such that g ∈Gδ, t ∈{2, . . . T −δ} and t ≥g −δ,
  - **Verification Command (`analysis`):** `uv run python r3_audit_tkt_c4730d1621de.py` (exit `0` — Direct raw/paper.pdf extraction confirmed printed -1/2 exponent in Algorithm 1 Step 6 (p. 24) and t in {2,...,T} in Corollary 1 (p. 24) vs t <= T - delta in Theorem 1 (p. 11), Remark 6 (p. 12), and Theorem 2 (p. 23). Independent SymPy check proved printed/true half-width ratio = sigma_1^{-2} (equals 1 iff sigma=1) and inverted cross-cell width ratio hw_1/hw_2 = sigma_2/sigma_1; for heterogeneous K=2 independent cells Sigma=diag(4.0, 0.25), exact asymptotic simultaneous coverage drops from 0.950000 to 0.423920 with width ratio 0.250 vs 4.000; at Table 3 empirical scale (n=2284, SE=0.006, Sigma=0.0822), Step 6 half-width is 12.16x too wide (coverage 1.000000).)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
