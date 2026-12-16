# Audit Report: Crystal structure refinement with SHELXL

## Executive Summary

- **Paper ID:** `10_1107_s2053229614024218_605901927d`
- **Status:** `completed`
- **Authors:** George M. Sheldrick
- **Year:** 2015
- **Venue:** Acta Crystallographica Section C Structural Chemistry
- **Discipline:** Physical Sciences
- **DOI:** `10.1107/s2053229614024218`
- **PMCID:** `PMC4294323`
- **Paper Type:** `methodological`
- **Identification Strategy:** Not applicable - methodological software description of SHELXL crystallographic least-squares refinement; no causal identification strategy
- **Generated At:** 2026-12-16 05:03:28 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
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

- **`C1`** [Abstract / Main Text and Section 2.2 Archiving crystallographic data]: A single CIF containing embedded reflection data and SHELXL instructions is now sufficient for a complete structure archive, and SHREDCIF can extract the .hkl and .ins files needed for further refinement with SHELXL.
  > An important simplification is that now only
one file in CIF format (for convenience, referred to simply as
‘a CIF’) containing embedded reflection data and SHELXL
instructions is needed for a complete structure archive; the
program SHREDCIF can be used to extract the .hkl and
.ins files required for further refinement with SHELXL.
- **`C2`** [Section 3.2 Anisotropic refinement of H and D atoms against neutron data, Figure 1]: For anisotropic refinement of H atoms against neutron data (9 K example, N-acetyl-4-hydroxy-l-proline monohydrate from Lubben et al. 2014), RIGU-restrained and unrestrained refinements give very similar ellipsoid orientations and R1 values, justifying RIGU use, with R1 slightly higher under tight RIGU restraints (0.0342 rather than 0.0304).
  > As a result, the R1 value is slightly higher for
the RIGU-restrained refinement (0.0342 rather than 0.0304).
- **`C3`** [Section 4 Absolute structure determination]: For small-molecule refinements SHELXL uses unmerged Friedel data to estimate the Flack parameter by the Parsons quotient post-refinement method for all noncentrosymmetric structures, and this approach works well even for twinned structures.
  > estimate the Flack parameter using the Parsons quotient
method for all noncentrosymmetric structures. This approach
works well even for twinned structures.
- **`C4`** [Section 5 Estimates of standard uncertainties]: SHELXL estimates standard uncertainties using the number of unique reflections defined by the Laue group rather than the number of observations, avoiding the spurious factor of nearly 2^(1/2) reduction from counting nearly doubled Friedel/scaled equivalents as independent.
  > 21/2. SHELXL now uses the number of unique reflections as
defined by the Laue group, rather than the number of observations, in the formula used to estimate the standard uncertainties (Spek, 2012).
- **`C5`** [Section 6 Input of partial structure factors]: Partial structure factors via the ABIN instruction should always be used in preference to modifying the input .hkl file (e.g. for SQUEEZE), because modifying .hkl made it impossible to remodel the disordered density later.
  > Partial structure factors
and ABIN should always be used in preference to the old
procedure of modifying the input .hkl file, which made it
impossible to remodel the disordered density should a better
method become available.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
