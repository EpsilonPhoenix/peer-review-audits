# Audit Report: Current developments in Coot for macromolecular model building of Electron Cryo‐microscopy and Crystallographic Data

## Executive Summary

- **Paper ID:** `10_1002_pro_3791_abeb93e5ca`
- **Status:** `completed`
- **Authors:** Ana Casañal, Bernhard Lohkamp, Paul Emsley
- **Year:** 2020
- **Venue:** Protein Science
- **Discipline:** Life Sciences
- **DOI:** `10.1002/pro.3791`
- **PMCID:** `PMC7096722`
- **Paper Type:** `methodological`
- **Identification Strategy:** Descriptive software overview and feature report documenting updates to Coot for cryo-EM and crystallographic model building, refinement, ligand handling, and validation. Contains no empirical tables, hypothesis tests, or quantitative benchmark comparisons.
- **Generated At:** 2026-12-28 21:56:34 UTC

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

- **`C1`** [Section 1.4 (Local distance restraint generation)]: Coot introduces self-local distance restraints using the Geman-McClure (GM) robust estimator, enabling longer restraint distances (6 or 7 A, compared to Nicholls et al.'s typical 4.2 A) using multiple CPUs.
  > Nicholls et al.11 typically use a distance of 4.2 Å, but as Coot refinement has been improved to use multiple CPUs, now one can use longer distances (and hence use more restraints). Therefore, one might use distances of 6 or 7 Å in the local distance restraints generation (Figure 1d).
- **`C2`** [Section 1.9 (Backrub rotamers)]: The Backrub Rotamers algorithm fits side chains into low-resolution maps by rotating the central residue and flanking peptide atoms around the C-alpha(i-1) to C-alpha(i+1) vector, typically introducing a tau (N-CA-C) angle change of less than 2 degrees.
  > The backrub motion introduces a change in τ (the N‐CA‐C angle) typically less than 2°, so while this change may be of some (negative) consequence, it is highly likely to be less than the beneficial changes in φ, ψ, or χs of the fitted residue and the φ and ψ of the neighboring residues.
- **`C3`** [Section 1.11 (Asparagine-linked carbohydrate fitting)]: The N-linked carbohydrate fitting tool addresses Asn-linked glycosylation (reported as 5.5% of the PDB as of 2013 citing Agirre 2017) and typically generates glycans within a minute with little user intervention.
  > Agirre reports that the fraction of Asn‐linked glycosylation in the PDB as of 2013 is 5.5% (and increasing).27
- **`C4`** [Section 1.21 (Ramachandran plot)]: Coot's updated Ramachandran plots are built on the MolProbity Top 8,000 reference library via Clipper, covering six residue categories (all, general-case 16 amino acids, Ile/Val, Gly, Pro, pre-Pro).
  > The new plots are based on the top 8,000 library8 build into the Clipper library41 which differentiates between the following residues: all residues, general‐case (16 amino acids), isoleucine/valine (Ile/Val), Gly, Pro, and pre‐Proline (pre‐Pro) (Figure 3c).

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
