# Audit Report: Two-Way Fixed Effects Estimators with Heterogeneous Treatment Effects

## Executive Summary

- **Paper ID:** `10_1257_aer_20181169_2fe1867c36`
- **Status:** `completed`
- **Authors:** Clément de Chaisemartin, Xavier D’Haultfœuille
- **Year:** 2020
- **Venue:** American Economic Review
- **DOI:** `10.1257/aer.20181169`
- **Paper Type:** `methodological`
- **Identification Strategy:** Theoretical decomposition of Two-Way Fixed Effects (TWFE) and First-Difference (FD) OLS estimators under common trends, combined with a heterogeneity-robust difference-in-differences estimator for switching cells (DID_M) and placebo pre-trend tests, applied to a literature survey (AER 2010-2012) and two empirical re-analyses (Gentzkow et al. 2011; Vella and Verbeek 1998).
- **Generated At:** 2026-11-28 23:18:56 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-hydrogen-medium`
- **`reviewer`:** `gemini-4-neon-high`
- **`meta_reviewer`:** `gemini-4-neon-high`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 2 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 2 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 1 (Introduction, pp. 1-3) and Section 3 (Two-way fixed effects regressions, pp. 6-13)]: Under common trends, two-way fixed effects (beta_fe) and first-difference (beta_fd) regressions identify weighted sums of cell-level ATEs whose weights sum to 1 but may be negative, so beta_fe can have the opposite sign of all cell-level ATEs when treatment effects are heterogeneous.
  > The negative weights are an issue when the ATEs are heterogeneous across groups or periods. Then, one could have that βfe is negative while all the ATEs are positive.
- **`C2`** [Section 6.1 (Applicability, pp. 19-21), Table 1, Table 2] (Tables: table_1, table_2): In a survey of all 337 papers published in the American Economic Review between 2010 and 2012, 33 papers (9.8% of all papers; 19.1% of empirical papers excluding lab experiments) use two-way fixed effects or closely related regressions, and 26 of those 33 (12 yes, 14 presumably yes) satisfy the stable-groups condition.
  > Over these three years, the AER published 337 papers. Out of these 337 papers, 33 or 9.8% of them estimate the FE or FD Regression, or other regressions resembling closely those regressions.
- **`C3`** [Section 4 (An alternative estimator, pp. 13-17) and Conclusion (p. 25)]: The proposed DID_M estimator unbiasedly and asymptotically normally estimates the average treatment effect across all switching (g,t) cells (delta_S) under common trends on both potential outcomes without relying on treatment effect homogeneity.
  > This estimator estimates the treatment eﬀect in the groups that switch treatment, at the time when they switch. It does not rely on any treatment eﬀect homogeneity condition.
- **`C4`** [Section 6.2 (Application to Gentzkow et al. 2011, pp. 21-23), Table 3] (Tables: table_3): Revisiting Gentzkow et al. (2011) on newspapers and voter turnout, 40% of nonzero TWFE weights (4,161 of 10,373, summing to -0.53) and 46% of nonzero FD weights (4,605 of 10,077, summing to -1.43) are negative; DID_M = 0.0043 (SE = 0.0015, N = 16,872) is 66% larger than beta_fd = 0.0026 (SE = 0.0009, t = 1.69) and opposite in sign to beta_fe = -0.0011 (SE = 0.0011), with an insignificant placebo DID_M^pl = -0.0009 (SE = 0.0016).
  > DIDM is 66% larger than bβfd, and the two estimators are signiﬁcantly diﬀerent at the 10% level (t-stat=1.69). DIDM is also of a diﬀerent sign than bβfe.
- **`C5`** [Section 6.3 (The effect of union membership on wages, pp. 23-25), Table 4] (Tables: table_4): Revisiting Vella and Verbeek (1998) on the union wage premium, DID_M = 0.041 (SE = 0.034, N = 3,815) is significantly smaller than beta_fe = 0.107 (SE = 0.030, t = 2.60) and beta_fd = 0.060 (SE = 0.032, t = 2.36), and a significant one-period placebo DID_M^pl = 0.094 (SE = 0.038, t = 2.49) suggests even DID_M may overestimate the union premium due to pre-trends.
  > Table 4 shows that it is equal to 0.041 (s.e.= 0.034). DIDM is signiﬁcantly diﬀerent from bβfe (t-stat=2.60) and bβfd (t-stat=2.36).

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [HIGH] Sign errors in Theorem S6 variance estimator (psi_hat_g / psi_g) invalidate asymptotic confidence intervals when groups leave treatment (`tkt_0ef9d0c8947d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `gemini-4-neon-high`

**Summary:** In Web Appendix Section 5 (p. 12) and the Proof of Theorem S6 (p. 31), both the influence-function variance estimator b_sigma^2 = sum_g b_psi_g^2 / G and its population counterpart psi_g omit the (-1)^d sign factor from Eq. (36) on all d=1 (leaver and stable-treated) terms. As a result, the proof identities J_f(U^inf) * lambda_g = psi_g and b_psi_g = J_f(U) * lambda_g are algebraically false whenever treatment exits occur (outside staggered adoption). Consequently, b_sigma^2 is neither consistent nor asymptotically conservative for the true asymptotic variance sigma^2 of DID_M: under a simple T=3 i.i.d. white-noise DGP satisfying all Assumptions 1-5, 9-10, and S9-S10, b_sigma^2 converges to 0.5 * sigma^2 (50% downward bias) and the nominal 95% CI achieves only 83.4% asymptotic coverage, directly falsifying Theorem S6 (both the stated lim sup and intended lim inf bounds).

**Evidence Anchors:**
- **Location:** Web Appendix Section 5, p. 12 (parsed/paper.md lines 2517-2529) (`appendix`, file `parsed/paper.md`)
> Then, let bσ2 = P
> g bψ2
> g/G, with
> bψg = G
> NS
> X
> t>1
> Ng,t
> h
> 1{Dg,t̸ = Dg,t−1}(Yg,t −Yg,t−1 −DIDM) −bψB
> g,t
> i
> ,
- **Location:** Web Appendix Proof of Theorem S6, Part 2, p. 31 (parsed/paper.md lines 3857-3858) (`appendix`, file `parsed/paper.md`)
> g=1 λg/G. Some
> tedious algebra show that Jf(U ∞) × λg = ψg, with
- **Location:** Web Appendix Proof of Theorem S6, Part 2, p. 31 (parsed/paper.md lines 3901-3909) (`appendix`, file `parsed/paper.md`)
> Hence, in view of (37)-(38), σ2 = limG
> P
> g V (ψg)/G. Next, we show that P
> g bψ2
> g/G is asymptoti-
> cally larger than σ2. For that purpose, let σ2
> G = P
> g E(ψ2
> g)/G and remark that bψg = Jf(U)×λg.

**Math / Logic Trace:**

1. In Eq. (36) (Web Appendix p. 28), DID_M = f(U) is defined with (-1)^d weighting: f(p,q) = [sum_{t in T_0} (q_{1,0,t} - (p_{1,0,t}/p_{0,0,t})*q_{0,0,t}) - sum_{t in T_1} (q_{0,1,t} - (p_{0,1,t}/p_{1,1,t})*q_{1,1,t})] / P_S, where P_S = sum_t (p_{1,0,t} + p_{0,1,t}).
2. Computing the exact Jacobian product J_f(U) * lambda_g symbolically (SymPy) gives:
   J_f(U)*lambda_g = (1/P_S) * sum_{t>1} N_{g,t} [ (D_{g,t} - D_{g,t-1})*(Y_{g,t} - Y_{g,t-1}) - 1{D_{g,t} != D_{g,t-1}}*f(U) - psi^{B,true}_{g,t} ],
   where psi^{B,true}_{g,t} = (1/P_{0,0,t})[1{D_{g,t}>D_{g,t-1}}Q_{0,0,t} + P_{1,0,t}1{D_{g,t}=D_{g,t-1}=0}(dY_{g,t} - Q_{0,0,t}/P_{0,0,t})] - (1/P_{1,1,t})[1{D_{g,t}<D_{g,t-1}}Q_{1,1,t} + P_{0,1,t}1{D_{g,t}=D_{g,t-1}=1}(dY_{g,t} - Q_{1,1,t}/P_{1,1,t})].
3. The paper's b_psi_g (p. 12) and psi_g (p. 31) instead write 1{D_{g,t} != D_{g,t-1}}*(Y_{g,t} - Y_{g,t-1} - DID_M) and ADD (+ instead of -) the 1/P_{1,1,t} bracket in b_psi^B_{g,t}. This flips the sign on both leavers (1->0) and stable-treated (1->1) cells: J_f(U)*lambda_g - psi_paper = 2*N_g*P_{0,1}*(P_{1,1}*dY_g - Q_{1,1})/(P_{1,1}^2*P_S) != 0 for 1->1 cells, and 2*N_g*(-P_{1,1}*dY_g + Q_{1,1})/(P_{1,1}*P_S) != 0 for 1->0 cells.
4. Counterexample to Theorem S6: Let T=3, N_{g,t}=1, Y_{g,t}(0) = Y_{g,t}(1) = eta_{g,t} ~ i.i.d. N(0,1) (so delta^S = 0 and all trends are 0; Assumptions 1-5, 9-10, and S9-S10 hold strictly). Let i.i.d. groups follow paths (0,0,0) w.p. 0.4, (1,1,1) w.p. 0.4, and (1,0,1) w.p. 0.2. Then P_S^inf = 0.4. For path (1,0,1) (leaver at t=2, joiner at t=3), the true influence term is (-(eta_2 - eta_1) + (eta_3 - eta_2))/0.4 = (eta_1 - 2*eta_2 + eta_3)/0.4 with variance 6/0.16, whereas the paper's formula yields ((eta_2 - eta_1) + (eta_3 - eta_2))/0.4 = (eta_3 - eta_1)/0.4 with variance 2/0.16. Summing across all three paths gives true asymptotic variance sigma^2 = (0.4*0.5 + 0.4*0.5 + 0.2*6)/0.16 = 10.0, while b_sigma^2 -> (0.4*0.5 + 0.4*0.5 + 0.2*2)/0.16 = 5.0 = 0.5 * sigma^2. Thus the nominal 95% CI coverage converges to 2*Phi(z_{0.975}*sqrt(0.5)) - 1 = 83.42% < 95% (falsifying even Theorem S6's lim sup >= 1 - alpha statement; note also that Theorem S6 states lim sup rather than lim inf for asymptotic coverage). Monte Carlo (G=1000, 4000 reps) confirms mean b_sigma^2 = 5.07 vs empirical G*Var(DID_M) = 9.81, empirical coverage 83.72% vs 95.55% for the corrected Jacobian.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
uv run python verify_ticket1_theorem_s6.py
```
- **Observed Summary:** SymPy confirms exact Jacobian J_f(U)*lambda_g differs from paper psi_g on 1->1 and 1->0 cells; T=3 i.i.d. Monte Carlo (G=1000, 4000 reps) yields paper b_sigma^2=5.0671 vs true 10.0 (empirical 9.8065) and 95% CI coverage 83.72% vs 95.55% corrected.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-neon-high):** `NEW` → `PROPOSED`
  - **Rationale:** In Web Appendix Section 5 (p. 12) and the Proof of Theorem S6 (p. 31), both the influence-function variance estimator b_sigma^2 = sum_g b_psi_g^2 / G and its population counterpart psi_g omit the (-1)^d sign factor from Eq. (36) on all d=1 (leaver and stable-treated) terms. As a result, the proof identities J_f(U^inf) * lambda_g = psi_g and b_psi_g = J_f(U) * lambda_g are algebraically false whenever treatment exits occur (outside staggered adoption). Consequently, b_sigma^2 is neither consistent nor asymptotically conservative for the true asymptotic variance sigma^2 of DID_M: under a simple T=3 i.i.d. white-noise DGP satisfying all Assumptions 1-5, 9-10, and S9-S10, b_sigma^2 converges to 0.5 * sigma^2 (50% downward bias) and the nominal 95% CI achieves only 83.4% asymptotic coverage, directly falsifying Theorem S6 (both the stated lim sup and intended lim inf bounds).
  - **Anchor (Web Appendix Section 5, p. 12 (parsed/paper.md lines 2517-2529), `appendix`, `parsed/paper.md`):**
    > Then, let bσ2 = P
    > g bψ2
    > g/G, with
    > bψg = G
    > NS
    > X
    > t>1
    > Ng,t
    > h
    > 1{Dg,t̸ = Dg,t−1}(Yg,t −Yg,t−1 −DIDM) −bψB
    > g,t
    > i
    > ,
  - **Anchor (Web Appendix Proof of Theorem S6, Part 2, p. 31 (parsed/paper.md lines 3857-3858), `appendix`, `parsed/paper.md`):**
    > g=1 λg/G. Some
    > tedious algebra show that Jf(U ∞) × λg = ψg, with
  - **Anchor (Web Appendix Proof of Theorem S6, Part 2, p. 31 (parsed/paper.md lines 3901-3909), `appendix`, `parsed/paper.md`):**
    > Hence, in view of (37)-(38), σ2 = limG
    > P
    > g V (ψg)/G. Next, we show that P
    > g bψ2
    > g/G is asymptoti-
    > cally larger than σ2. For that purpose, let σ2
    > G = P
    > g E(ψ2
    > g)/G and remark that bψg = Jf(U)×λg.
  - **Verification Command (`analysis`):** `uv run python verify_ticket1_theorem_s6.py` (exit `0` — SymPy confirms exact Jacobian J_f(U)*lambda_g differs from paper psi_g on 1->1 and 1->0 cells; T=3 i.i.d. Monte Carlo (G=1000, 4000 reps) yields paper b_sigma^2=5.0671 vs true 10.0 (empirical 9.8065) and 95% CI coverage 83.72% vs 95.55% corrected.)
- **R2 — `meta_reviewer` (gemini-4-neon-high):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified directly on raw/paper.pdf (Web Appendix p. 12 [PDF p. 48], p. 13 [PDF p. 49], p. 28 [PDF p. 64], p. 31 [PDF p. 67], and p. 32 [PDF p. 68]) to rule out any PDF text-extraction artifact: both the feasible variance estimator b_sigma^2 = sum_g b_psi_g^2 / G (p. 12) and the population influence function psi_g in Proof of Theorem S6 Part 2 (p. 31) genuinely omit the (-1)^d sign factor from Eq. (36) (p. 28) on all d=1 (leaver and stable-treated) terms. Specifically, they write 1{D_{g,t} != D_{g,t-1}} * (Y_{g,t} - Y_{g,t-1} - DID_M) instead of (D_{g,t} - D_{g,t-1})(Y_{g,t} - Y_{g,t-1}) - 1{D_{g,t} != D_{g,t-1}}*DID_M, and add (+1/P_{1,1,t}[...]) rather than subtract (-1/P_{1,1,t}[...]) the d=1 bracket inside b_psi^B_{g,t} / psi^B_{g,t}. There is no valid defense in the paper: Theorem S6 does not assume staggered adoption (Assumption 6) and explicitly targets designs with treatment exits (as in both empirical applications in Sections 6.2 and 6.3). Independently verified via SymPy for multi-period T=3 panels that J_f(U)*lambda_g != psi_g and b_psi_g != J_f(U)*lambda_g on all d=1 cells, including single-switch paths such as (0,1,1) (joiner at t=2, stable treated at t=3). In addition to confirming R1's T=3 i.i.d. white-noise counterexample (b_sigma^2 -> 5.0 vs true sigma^2 = 10.0, 83.7% empirical / 83.4% analytical 95% CI coverage), an independent single-switch-only counterexample (paths (0,0,0), (1,1,1), (0,1,1), (1,1,0) with random slope Y_{g,t}(0)=Y_{g,t}(1)=alpha_g*t, alpha_g ~ i.i.d. N(0,1), strictly satisfying Assumptions 1-5, 9-10, and S9-S10) yields paper b_sigma^2 = 2.52 vs true sigma^2 = 4.50 (empirical G*Var(DID_M) = 4.63) and 85.1% empirical (85.6% analytical) 95% CI coverage versus 94.9% for the corrected Jacobian. Thus Part 2 of Theorem S6 (validity/conservativeness of CI_{1-alpha}(delta^S), under both the stated lim sup and intended lim inf) is mathematically false, whereas Part 1 (asymptotic normality) was independently checked and holds.
  - **Anchor (Web Appendix Section 5, p. 12 / PDF p. 48 (parsed/paper.md lines 2517-2529), `appendix`, `parsed/paper.md`):**
    > Then, let bσ2 = P
    > g bψ2
    > g/G, with
    > bψg = G
    > NS
    > X
    > t>1
    > Ng,t
    > h
    > 1{Dg,t̸ = Dg,t−1}(Yg,t −Yg,t−1 −DIDM) −bψB
    > g,t
    > i
    > ,
  - **Anchor (Web Appendix Proof of Theorem S6 Part 2, p. 31 / PDF p. 67 (parsed/paper.md lines 3856-3858), `appendix`, `parsed/paper.md`):**
    > d,d′,t = limG→∞E[Qd,d′,t] and λg be the column vector such that U = PG
    > g=1 λg/G. Some
    > tedious algebra show that Jf(U ∞) × λg = ψg, with
  - **Anchor (Web Appendix Proof of Theorem S6 Part 2, p. 31 / PDF p. 67 (parsed/paper.md lines 3901-3909), `appendix`, `parsed/paper.md`):**
    > Hence, in view of (37)-(38), σ2 = limG
    > P
    > g V (ψg)/G. Next, we show that P
    > g bψ2
    > g/G is asymptoti-
    > cally larger than σ2. For that purpose, let σ2
    > G = P
    > g E(ψ2
    > g)/G and remark that bψg = Jf(U)×λg.
  - **Verification Command (`analysis`):** `uv run python meta_audit_independent.py` (exit `0` — Independent SymPy T=3 Jacobian check confirms J_f(U)*lambda_g != psi_paper even on single-switch path (0,1,1); single-switch-only Monte Carlo (G=1000, 3000 reps) yields paper b_sigma^2=2.5201 vs true 4.5000 (empirical 4.6260) and 95% CI coverage 85.10% (analytical 85.59%) vs 94.90% for the corrected Jacobian.)

### [MEDIUM] Coarsening multi-valued treatments to D_tilde = h(D) in DID_{d,d',t} breaks Theorem S5 and introduces contamination bias (`tkt_cd66ff8eba90`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `gemini-4-neon-high`

**Summary:** In Web Appendix Section 4 (p. 11), the paper claims that when Assumption S8 fails for a multi-valued treatment D_{g,t}, one can define a coarsened treatment D_tilde_{g,t} = h(D_{g,t}) (exemplified by D_tilde_{g,t} = min(D_{g,t}, 2) when a group switches from 2 to 3 and another stays at 3) and that Theorem S5 still holds for delta^{SCR} after replacing D_{g,t} by D_tilde_{g,t} in DID_{d,d',t} provided E(Y_{g,t}(d) - Y_{g,t-1}(d)) depends only on t and h(d). This claim is mathematically false even on the authors' own example and under constant linear treatment effects with identical trends across all d: (1) coarsening D_{g,t} to min(D_{g,t}, 2) erases 2->3 switchers (making D_tilde_{1,1}=D_tilde_{1,2}=2), dropping them from the switcher sum (leaving zero switchers in the 2-group example); and (2) worse, it classifies those 2->3 switchers as 'stable at D_tilde = 2' controls, contaminating the counterfactual trend with their treatment effect Y(3)-Y(2) and biasing DID_M by +50% in a 3-group example (7.5 vs true 5.0). Identification instead requires keeping uncoarsened D_{g,t} for switchers and restricting controls to truly stable groups (D_{g',t} = D_{g',t-1} AND h(D_{g',t}) = h(d)).

**Evidence Anchors:**
- **Location:** Web Appendix Section 4, p. 11 (parsed/paper.md lines 2459-2467) (`appendix`, file `parsed/paper.md`)
> When the treatment takes a large number of values, Assumption S8 may be violated. A solution,
> then, is to consider a modiﬁed treatment variable eDg,t = h(Dg,t) that groups together several
> values of Dg,t, to ensure that Assumption S8 holds for eDg,t. For instance, if the treatment can
> be equal to 0, 1, 2, or 3, and there is a group whose treatment switches from 2 to 3 between
> periods 1 and 2, but no group whose treatment remains equal to 2 between those two dates, one
> may deﬁne eDg,t = min(Dg,t, 2) if there is a group whose treatment is equal to 3 at periods 1 and
> 2. Then, Theorem S5 below still holds, after replacing Dg,t by eDg,t in the DIDd,d′,t estimators
> deﬁned below, and if Assumption S7 is replaced by the requirement that E(Yg,t(d) −Yg,t−1(d))
> only depends on t and h(d).

**Math / Logic Trace:**

1. Consider the paper's exact setup on Web Appendix p. 11: D_{g,t} in {0,1,2,3}, T=2, N_{g,t}=1, coarsening h(d) = min(d, 2), and potential outcomes Y_{g,t}(d) = tau*d + lam_t with tau = 5, lam_1 = 0, lam_2 = 1. Here E[Y_{g,t}(d) - Y_{g,t-1}(d)] = 1 for all (g, d), trivially satisfying the weakened Assumption S7 that trends depend only on t and h(d).
2. Case A (paper's 2-group example: g=1 switches 2->3, g=2 stays 3->3): True delta^{SCR} = [Y_{1,2}(3) - Y_{1,2}(2)]/|3-2| = 5.0. Under D_tilde_{g,t} = min(D_{g,t}, 2), we obtain D_tilde = [[2,2], [2,2]]: both groups appear stable at 2, leaving zero switchers (N_{D_tilde,S} = 0, DID_M undefined). Even if D is kept for switchers and D_tilde is substituted only in the control condition D_tilde_{g',t} = D_tilde_{g',t-1} = h(2) = 2, group 1 (2->3, dY_1 = 6) enters its own control group alongside group 2 (3->3, dY_2 = 1), giving DID_{2,3,2} = 6 - (6+1)/2 = 2.5 != 5.0 (-50% bias).
3. Case B (add g=3 switching 2->1, dY_3 = -4): True delta^{SCR} = (5 + 5)/(1 + 1) = 5.0. Replacing D_{g,t} by D_tilde_{g,t} = min(D_{g,t}, 2) in DID_{d,d',t} yields D_tilde = [[2,2], [2,2], [2,1]]. Group 1 (2->3) is dropped as a switcher and included in the stable D_tilde=2 control group for group 3 (2->1). Thus DID_M(D_tilde) = DID_{2,1,2} = -1 * [dY_3 - (dY_1 + dY_2)/2] = -1 * [-4 - 3.5] = 7.5 != 5.0 (+50% bias despite homogeneous linear treatment effects and identical trends across all d).
4. Unbiasedness of Theorem S5 for delta^{SCR} is restored only if switchers are defined by uncoarsened D_{g,t} != D_{g,t-1} and controls are restricted to groups satisfying BOTH D_{g',t} = D_{g',t-1} (no within-bin switch) AND h(D_{g',t}) = h(d), which yields DID_M = 5.0 exactly in both cases.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
uv run python verify_ticket2_theorem_s5_coarsening.py
```
- **Observed Summary:** Confirmed on paper's D_tilde=min(D,2) example (tau=5, common trend=1): Case A yields 0 switchers (or 2.5 vs 5.0 under controls-only D_tilde); Case B yields DID_M(D_tilde)=7.5 vs true delta^SCR=5.0 (+50% bias); truly-stable controls recover 5.0.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-neon-high):** `NEW` → `PROPOSED`
  - **Rationale:** In Web Appendix Section 4 (p. 11), the paper claims that when Assumption S8 fails for a multi-valued treatment D_{g,t}, one can define a coarsened treatment D_tilde_{g,t} = h(D_{g,t}) (exemplified by D_tilde_{g,t} = min(D_{g,t}, 2) when a group switches from 2 to 3 and another stays at 3) and that Theorem S5 still holds for delta^{SCR} after replacing D_{g,t} by D_tilde_{g,t} in DID_{d,d',t} provided E(Y_{g,t}(d) - Y_{g,t-1}(d)) depends only on t and h(d). This claim is mathematically false even on the authors' own example and under constant linear treatment effects with identical trends across all d: (1) coarsening D_{g,t} to min(D_{g,t}, 2) erases 2->3 switchers (making D_tilde_{1,1}=D_tilde_{1,2}=2), dropping them from the switcher sum (leaving zero switchers in the 2-group example); and (2) worse, it classifies those 2->3 switchers as 'stable at D_tilde = 2' controls, contaminating the counterfactual trend with their treatment effect Y(3)-Y(2) and biasing DID_M by +50% in a 3-group example (7.5 vs true 5.0). Identification instead requires keeping uncoarsened D_{g,t} for switchers and restricting controls to truly stable groups (D_{g',t} = D_{g',t-1} AND h(D_{g',t}) = h(d)).
  - **Anchor (Web Appendix Section 4, p. 11 (parsed/paper.md lines 2459-2467), `appendix`, `parsed/paper.md`):**
    > When the treatment takes a large number of values, Assumption S8 may be violated. A solution,
    > then, is to consider a modiﬁed treatment variable eDg,t = h(Dg,t) that groups together several
    > values of Dg,t, to ensure that Assumption S8 holds for eDg,t. For instance, if the treatment can
    > be equal to 0, 1, 2, or 3, and there is a group whose treatment switches from 2 to 3 between
    > periods 1 and 2, but no group whose treatment remains equal to 2 between those two dates, one
    > may deﬁne eDg,t = min(Dg,t, 2) if there is a group whose treatment is equal to 3 at periods 1 and
    > 2. Then, Theorem S5 below still holds, after replacing Dg,t by eDg,t in the DIDd,d′,t estimators
    > deﬁned below, and if Assumption S7 is replaced by the requirement that E(Yg,t(d) −Yg,t−1(d))
    > only depends on t and h(d).
  - **Verification Command (`analysis`):** `uv run python verify_ticket2_theorem_s5_coarsening.py` (exit `0` — Confirmed on paper's D_tilde=min(D,2) example (tau=5, common trend=1): Case A yields 0 switchers (or 2.5 vs 5.0 under controls-only D_tilde); Case B yields DID_M(D_tilde)=7.5 vs true delta^SCR=5.0 (+50% bias); truly-stable controls recover 5.0.)
- **R2 — `meta_reviewer` (gemini-4-neon-high):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified directly on raw/paper.pdf (Web Appendix Section 4, p. 11 [PDF p. 47], and Proof of Theorem S5, p. 27 [PDF p. 63]). The paragraph on p. 11 explicitly claims that when Assumption S8 fails for a multi-valued treatment D_{g,t}, one may define D_tilde_{g,t} = h(D_{g,t}) (specifically exemplifying D_tilde_{g,t} = min(D_{g,t}, 2) when a group switches 2->3 and another remains at 3->3) and that Theorem S5 still holds for delta^{SCR} after replacing D_{g,t} by D_tilde_{g,t} in DID_{d,d',t} and requiring E(Y_{g,t}(d) - Y_{g,t-1}(d)) to depend only on t and h(d). Cross-examining every possible charitable reading confirms there is no valid defense in the paper: (1) Under the literal instruction (replacing D by D_tilde in DID_{d,d',t}), the authors' own 2->3 switcher has D_tilde_{1,1} = D_tilde_{1,2} = 2, erasing it from the switcher set (leaving 0 switchers in the 2-group example) and classifying it as a stable D_tilde=2 control for any 2->1 switcher, introducing +50% contamination bias (7.5 vs 5.0) even with homogeneous linear effects and identical trends across all d. (2) Under a charitable controls-only reading (keeping uncoarsened D for switchers and using D_tilde only for controls), the 2->3 switcher enters its own control group (-50% bias: 2.5 vs 5.0). (3) Even under the most charitable reading that also excludes the switcher itself (g' != g) from controls, as soon as two groups switch 2->3 alongside one stable 3->3 group, each 2->3 switcher still contaminates the other's control group, again producing -50% bias (2.5 vs 5.0). Notably, Table 3 Notes (main text p. 23) indicate that a coarsening of newspapers into 0, 1, 2, and >=3 was actually applied in the Gentzkow et al. (2011) empirical section, making this theoretical guidance directly consequential (though without replication code we make no claim about how fuzzydid implemented the control filter). Unbiasedness of Theorem S5 requires keeping uncoarsened D_{g,t} for switchers and restricting controls to truly stable groups satisfying BOTH D_{g',t} = D_{g',t-1} AND h(D_{g',t}) = h(d).
  - **Anchor (Web Appendix Section 4, p. 11 / PDF p. 47 (parsed/paper.md lines 2459-2467), `appendix`, `parsed/paper.md`):**
    > When the treatment takes a large number of values, Assumption S8 may be violated. A solution,
    > then, is to consider a modiﬁed treatment variable eDg,t = h(Dg,t) that groups together several
    > values of Dg,t, to ensure that Assumption S8 holds for eDg,t. For instance, if the treatment can
    > be equal to 0, 1, 2, or 3, and there is a group whose treatment switches from 2 to 3 between
    > periods 1 and 2, but no group whose treatment remains equal to 2 between those two dates, one
    > may deﬁne eDg,t = min(Dg,t, 2) if there is a group whose treatment is equal to 3 at periods 1 and
    > 2. Then, Theorem S5 below still holds, after replacing Dg,t by eDg,t in the DIDd,d′,t estimators
    > deﬁned below, and if Assumption S7 is replaced by the requirement that E(Yg,t(d) −Yg,t−1(d))
    > only depends on t and h(d).
  - **Anchor (Main Text Table 3 Notes, p. 23 / PDF p. 23 (parsed/paper.md lines 1092-1093), `table`, `parsed/paper.md`):**
    > Gentzkow et al. (2011), with state-year ﬁxed eﬀects as controls. Standard errors are clustered by county. To
    > compute the DIDM estimators, the number of newspapers is grouped into 4 categories: 0, 1, 2, and more than 3.
  - **Verification Command (`analysis`):** `uv run python meta_audit_independent.py` (exit `0` — Confirmed that even under the most charitable exclude-self controls-only D_tilde reading (two 2->3 switchers and one 3->3 stayer, tau=5, common trend=1), DID_M = 2.5000 vs true delta^{SCR} = 5.0000 (-50% bias); together with R1's literal (+50% bias / 0 switchers) and controls-only (-50% bias) failures, all readings fail.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
