# Audit Report: On event studies and distributed‐lags in two‐way fixed effects models: Identification, equivalence, and generalization

## Executive Summary

- **Paper ID:** `10_1002_jae_2971_d87639e97e`
- **Status:** `completed`
- **Authors:** Kurt Schmidheiny, Sebastian Siegloch
- **Year:** 2023
- **Venue:** Journal of Applied Econometrics
- **Discipline:** Physical Sciences
- **DOI:** `10.1002/jae.2971`
- **Paper Type:** `methodological`
- **Identification Strategy:** Formal algebraic proof of identification via endpoint binning and numerical equivalence between binned event-study (ES) and distributed-lag (DL) two-way fixed effects panel models, generalized to multiple heterogeneous events and demonstrated via a replication of Baker and Fradkin (2017).
- **Generated At:** 2026-12-28 21:57:23 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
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

- **`C1`** [Abstract; Introduction; Section 2] (Tables: table_1, table_2): Binning the endpoints of finite event-study effect windows enables identification of dynamic treatment effects and secular time trends even without never-treated units.
  > binning of effect window endpoints is a practical
- **`C2`** [Abstract; Introduction; Section 3] (Tables: table_1, table_2): Event-study models with binned endpoints and distributed-lag models are numerically identical reparametrizations of one another.
  > event study designs with binned endpoints and distributed-lag (DL)
- **`C3`** [Section 2.1, Remark 1 (line 248)]: In Remark 1, normalizing the pre-event reference period β_{-1} = 0 in y_it = Σ β_j d_{i,t-j} + μ_i + θ_t + ε_it is described as dropping d_{i,t-1}.
  > typically di,t−1.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Remark 1 index-sign typo: normalizing β_{-1} = 0 drops d_{i,t+1}, not d_{i,t-1} (`tkt_cec5187fc65d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Equation (1), y_{it} = Σ_j β_j d_{i,t-j} + μ_i + θ_t + ε_{it}, the parameter β_j multiplies d_{i,t-j}. Remark 1 states that normalizing the pre-event reference period β_{-1} = 0 is implemented by dropping d_{i,t-1}. However, substituting j = -1 into d_{i,t-j} yields d_{i,t-(-1)} = d_{i,t+1} (one period prior to the event), whereas d_{i,t-1} corresponds to j = +1 (one period after the event).

**Evidence Anchors:**
- **Location:** Section 2.1, Remark 1 (line 247) (`text`)
> example one period prior to the event. The corresponding coefficient is normalized to zero,
- **Location:** Section 2.1, Remark 1 (line 248) (`text`)
> e.g. β−1 = 0. In practice, the normalization is implemented by dropping the event indicator
- **Location:** Section 2.1, Remark 1 (line 248) (`text`)
> typically di,t−1.

**Math / Logic Trace:**

In Eq. (1), the regressor for index j is d_{i, t-j} = 1[e_i = t - j]. For j = -1 (one period before event, t = e_i - 1): e_i = t + 1, so the regressor is d_{i, t+1}. Dropping d_{i, t-1} instead sets e_i = t - 1 (j = +1, one period after the event), normalizing β_{+1} = 0.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Equation (1), y_{it} = Σ_j β_j d_{i,t-j} + μ_i + θ_t + ε_{it}, the parameter β_j multiplies d_{i,t-j}. Remark 1 states that normalizing the pre-event reference period β_{-1} = 0 is implemented by dropping d_{i,t-1}. However, substituting j = -1 into d_{i,t-j} yields d_{i,t-(-1)} = d_{i,t+1} (one period prior to the event), whereas d_{i,t-1} corresponds to j = +1 (one period after the event).
  - **Anchor (Section 2.1, Remark 1 (line 247), `text`):**
    > example one period prior to the event. The corresponding coefficient is normalized to zero,
  - **Anchor (Section 2.1, Remark 1 (line 248), `text`):**
    > e.g. β−1 = 0. In practice, the normalization is implemented by dropping the event indicator
  - **Anchor (Section 2.1, Remark 1 (line 248), `text`):**
    > typically di,t−1.
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified from Equation (1): substituting j = -1 into d_{i,t-j} gives d_{i,t+1} (one period before event), not d_{i,t-1} (which is j = +1, one period after event). Confirmed as a genuine minor notation/index-sign typo in Remark 1.
  - **Anchor (Section 2.1, Remark 1 (line 248), `text`):**
    > typically di,t−1.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
