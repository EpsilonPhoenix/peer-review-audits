# Audit Report: Ab initio structure solution by charge flipping

## Executive Summary

- **Paper ID:** `10_1107_s0108767303027569_20e2308774`
- **Status:** `completed`
- **Authors:** Gábor Oszlányi, András Sütö
- **Year:** 2004
- **Venue:** Acta Crystallographica Section A Foundations of Crystallography
- **Discipline:** Physical Sciences
- **DOI:** `10.1107/s0108767303027569`
- **arXiv ID:** `cond-mat/0308129`
- **Paper Type:** `methodological`
- **Identification Strategy:** Algorithmic proposal (charge flipping dual-space Fourier recycling in P1), evaluated via synthetic 0.8 A diffraction data across 10 CSD crystal structures (100 random starts each, max 5,000 cycles) plus mathematical analysis of the iteration map.
- **Generated At:** 2026-12-28 22:19:21 UTC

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

- **`C1`** [Section 4, Tables 1 and 2] (Tables: Table 1, Table 2): All 10 test crystal structures (156 to 326 non-hydrogen atoms in P-1 and P1) are solved ab initio by charge flipping with 95% to 100% success rates within 5,000 iterations (100 random starts each).
  > All ten example structures were successfully solved using the charge flipping algorithm.
- **`C2`** [Section 5, Equations (8)-(11)]: The real-space sign-flip step is local, non-invertible, and norm-preserving (sum g^2 = sum rho^2), while the reciprocal-space modulus replacement does not preserve norm before convergence.
  > Together with (8) this implies |g(n)(rj)| = |ρ(n−1)(rj)|.
- **`C3`** [Section 5, Equations (12)-(13)]: Upon convergence, charge flipping reaches a period-2 limit cycle rather than a fixed point, and total charge F(0) doubles in the first step: G(1)(0) = F(1)(0) = 2 F(0)_1(0).
  > We emphasize that in the present algorithm convergence means reaching a limit cycle and not a fixed point, in the sense that |G(n)(k)| becomes independent of n, but φ(n)(k) alternates between two values according to the parity of n.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
