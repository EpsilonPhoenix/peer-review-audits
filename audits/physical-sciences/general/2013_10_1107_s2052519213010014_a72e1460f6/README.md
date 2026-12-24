# Audit Report: Use of intensity quotients and differences in absolute structure refinement

## Executive Summary

- **Paper ID:** `10_1107_s2052519213010014_a72e1460f6`
- **Status:** `completed`
- **Authors:** Simon Parsons, Howard D. Flack, Trixie Wagner
- **Year:** 2013
- **Venue:** Acta Crystallographica Section B Structural Science, Crystal Engineering and Materials
- **Discipline:** Physical Sciences
- **DOI:** `10.1107/s2052519213010014`
- **PMCID:** `PMC3661305`
- **Paper Type:** `methodological`
- **Identification Strategy:** Method comparison and validation on benchmark non-centrosymmetric crystal datasets (23 light-atom structures, Friedifstat 9-36) comparing conventional Flack-parameter twin refinement with post-refinement and restraint-based quotient/difference approaches.
- **Generated At:** 2026-12-24 00:41:51 UTC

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

- **`C1`** [Section 4.1-4.4 and Table 1; Section 5 (Concluding remarks)] (Tables: Table 1): For light-atom crystal structures with Friedifstat values between 9 and 36 (Cu Kalpha), quotient- and difference-based absolute-structure refinement methods yield Flack parameter estimates that are accurate but much more precise and more realistic than conventional twin refinement.
  > Accurate values of the Flack parameter and its standard uncertainty were obtained, but with a precision higher and more realistic than conventional refinement.
- **`C2`** [Section 4.1 (Conventional refinement of the Flack parameter)] (Tables: Table 1): Conventional least-squares refinement of the Flack parameter produces overly pessimistic standard uncertainties: Flack values cluster near zero much more tightly than expected, implying the uncertainties are overestimated by about a factor of 5.5.
  > The reduced χ2 calculated from the data in the x(twin) column (assuming the true value of x is zero in each case) is only 0.031, suggesting that the uncertainties are overestimated by a factor of 5.5, meaning that more information about absolute structure is present in the data than implied by the uncertainties calculated by least squares.
- **`C3`** [Section 4.2-4.4 and Section 5 (Concluding remarks); Table 1] (Tables: Table 1, Table 2): Quotient- and difference-based methods (post-refinement and restraint-based in TOPAS/CRYSTALS/SHELXL/PLATON) give essentially the same Flack parameter results, and the lack of correlation between the Flack parameter and other structural parameters is not significant for light-atom absolute-structure determinations.
  > We conclude that the potential problems discussed in §1 associated with a lack of correlation between the Flack parameter and the other structural parameters are not significant in absolute structure determinations of light-atom compounds. This justifies the use of post-refinement algorithms for absolute structure determination provided a complete set of Friedel pair intensity measurements is available.
- **`C4`** [Section 4.5 (The extent of error cancellation on taking quotients); Table 3] (Tables: Table 3): For area-detector data, formulating absolute-structure refinement in terms of intensity quotients provides little practical cancellation of systematic errors relative to differences; both approaches produce realistic weights and near-unity reduced chi^2 values.
  > The R-factor and normal probability calculations indicate that cancellation of systematic errors can occur on taking quotients of intensities collected with area detectors, but the improvement, if present, is usually small and the results of using either method essentially the same.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
