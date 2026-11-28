# Audit Report: SHELXT – Integrated space-group and crystal-structure determination

## Executive Summary

- **Paper ID:** `10_1107_s2053273314026370_b6f1afcf67`
- **Status:** `completed`
- **Authors:** George M. Sheldrick
- **Year:** 2015
- **Venue:** Acta Crystallographica Section A Foundations and Advances
- **DOI:** `10.1107/s2053273314026370`
- **Paper Type:** `methodological`
- **Identification Strategy:** Methodological software development and algorithmic validation via a ~650-structure test databank, 3-year multi-user beta testing (>200 beta-testers across several thousand structures), and four illustrative single-crystal X-ray diffraction case studies.
- **Generated At:** 2026-11-28 23:03:35 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-hydrogen-medium`
- **`reviewer`:** `gemini-4-neon-high`
- **`meta_reviewer`:** `gemini-4-neon-high`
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

- **`C1`** [Section 8 (Program development and distribution), pp. 6–7]: Across a ~650-structure development databank and a 3-year beta test by over 200 testers solving several thousand structures, SHELXT identified the correct space group in about 97% of cases and located and assigned every atom to the correct element in about half of the structures.
  > It is difﬁcult to generalize, but the correct space group was identiﬁed in about 97% of cases, and for about half of the structures every atom was located and assigned to the correct element.
- **`C2`** [Section 1 (Introduction), p. 3; Section 3, p. 4]: Expanding single-crystal X-ray diffraction data to P1, solving the phase problem via dual-space recycling (Patterson superposition minimum function, hybrid difference Fourier synthesis, and random omit), and testing all space groups in the specified Laue group against the P1 phases provides a robust general method for space-group and structure determination.
  > After solving the phase problem in P1, the space group can be determined using the P1 phases (Burla et al., 2000; Palatinus & van der Lee, 2008) and this turns out to be a very robust general approach.
- **`C3`** [Section 5 (Isotropic refinement and absolute structure determination), p. 5]: For non-centrosymmetric space groups, isotropic conjugate-gradient least-squares (CGLS) refinement followed by Flack parameter calculation via the quotient method and structure inversion when Flack > 0.5 reliably yields the correct absolute structure, with no counterexamples reported.
  > It is thus very likely that the structure determined by SHELXT will correspond to the correct absolute structure (so far no examples to the contrary have been reported).
- **`C4`** [Section 7 (Examples), pp. 5–7]: Case studies demonstrate that SHELXT resolves space-group ambiguities with identical systematic absences (such as two orientations of Pmn21 and Pmmn) and pseudo-centrosymmetric diastereoisomer mixtures (P1 vs. P-1), though element misassignment (e.g., Mn assigned as Ca in P63/mmc) can distort R1-based space-group selection.
  > Since two orientations of Pmn21 have the same systematic absences, both (and possibly also the centrosymmetric Pmmn) would have had to be tried for a conventional structure solution. SHELXT ﬁnds only one solution and all atoms are correct (Fig. 4).
- **`C5`** [Abstract, p. 3; Section 1, p. 3; Section 2.2, pp. 3–4]: SHELXT is unsuitable for severely disordered, modulated, and twinned structures, as well as neutron diffraction data, because its algorithms assume an atomistic crystal structure.
  > It is, however, unsuitable for severely disordered and twinned structures because it is based on the assumption that the structure consists of atoms.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
