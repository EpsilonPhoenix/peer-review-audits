# Audit Report: Structure validation in chemical crystallography

## Executive Summary

- **Paper ID:** `10_1107_s090744490804362x_f76a709c06`
- **Status:** `completed`
- **Authors:** Anton L. Spek
- **Year:** 2009
- **Venue:** Acta Crystallographica Section D Biological Crystallography
- **Discipline:** Physical Sciences
- **DOI:** `10.1107/s090744490804362x`
- **PMCID:** `PMC2631630`
- **Paper Type:** `methodological`
- **Identification Strategy:** None - descriptive methodological review of the checkCIF/PLATON validation software with illustrative published case examples; no experimental, quasi-experimental, or causal identification strategy. The only quantitative analysis is the descriptive alert tally for CSD entries in Section 5.
- **Generated At:** 2026-12-16 05:41:53 UTC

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

- **`C1`** [Abstract (Main Text); Section 7. Concluding remarks]: Automated structure validation has largely eliminated obvious problems such as refinement in a space group of too low symmetry in IUCr journals, as stated in the abstract and conclusion (Sections B, C and E of Acta Crystallographica).
  > Structure validation has largely eliminated
obvious problems with structure reports published in IUCr
journals, such as refinement in a space group of too low
symmetry.
- **`C2`** [Section 5. Evaluation and discussion]: An analysis of alerts generated for 35,760 entries added to the Cambridge Structural Database (CSD) from 2006 and early 2007 indicated 384 space-group changes and frequent problems with unaccounted-for solvent-accessible voids and H atoms, indicating validation and responses to alerts still have room for improvement.
  > An analysis of the ALERTS generated for the 35 760 entries
added to the CSD from 2006 and early 2007 indicates that
validation and the provision of adequate responses to the
issues raised still has room for improvement. 384 space-group
changes were indicated. Other frequently reported problems
are unaccounted-for solvent-accessible voids and numerous
problems with H atoms.
- **`C3`** [Section 2. Structure validation]: The checkCIF/PLATON validation software implements about 400 validation tests and assigns one of four severity levels (A, B, C and G) to reported issues.
  > The validation software assigns one of four severity levels
(A, B, C and G) to reported issues. Level A ALERTS usually
indicate that corrective action is imperative or there has to be
a scientifically acceptable explanation for the case at hand.
Level G ALERTS concern issues that may be correct but
should be checked. They can still point to serious problems
that could not be analyzed in detail on the basis of the
available data. Currently, about 400 validation tests have been
implemented.
- **`C4`** [Section 3. Validation of the diffraction data]: Some problems, such as missed or ignored twinning, may only show up in an analysis of reflection data; submission of reflection data as a structure-factor file (Fo/Fc data in CIF format) is required for a structural publication in Acta Crystallographica, allowing automatic checking for missed twinning.
  > Some problems, such as missed or ignored twinning as an
explanation for an unsatisfactory refinement result, may only
show up in an analysis of the reflection data. The submission of
reflection data as a structure-factor file (Fo/Fc data in CIF
format) is required for a structural publication in Acta Crystallographica. This allows automatic checking for missed
twinning.
- **`C5`** [Section 4. Examples; Sections 4.1-4.3]: Section 4 reviews published structure reports that have been shown to be erroneous and for which a formal correction has appeared in the literature, covering missed symmetry (Section 4.1), missing or incorrectly placed H atoms (Section 4.2), and incorrect atom-type assignments (Section 4.3).
  > This section reviews a number of published structure reports
that have been shown to be erroneous and for which a formal
correction has appeared in the literature.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
