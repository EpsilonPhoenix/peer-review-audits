# Audit Report: A short history of SHELX

## Executive Summary

- **Paper ID:** `10_1107_s0108767307043930_ee62cb0b3e`
- **Status:** `completed`
- **Authors:** George M. Sheldrick
- **Year:** 2007
- **Venue:** Acta Crystallographica Section A Foundations of Crystallography
- **Discipline:** Life Sciences
- **DOI:** `10.1107/s0108767307043930`
- **Paper Type:** `methodological`
- **Identification Strategy:** None - narrative/historical review of software development; no causal identification strategy (no RCT, quasi-experiment, or observational causal design). Descriptive account of SHELX programs from SHELX-76 to present.
- **Generated At:** 2026-12-16 05:35:08 UTC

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

- **`C1`** [Abstract]: SHELXL is the most widely used program for small-molecule refinement, and SHELXS/SHELXD are often used for structure solution despite the availability of objectively superior programs.
  > for so long. SHELXL is the most widely used program for small-molecule
refinement and SHELXS and SHELXD are often employed for structure
solution despite the availability of objectively superior programs.
- **`C2`** [Abstract]: SHELXC, SHELXD and SHELXE are proving useful for experimental phasing of macromolecules because they are fast and robust and are often employed in high-throughput phasing pipelines.
  > SHELXC, SHELXD and SHELXE are proving useful for the experimental
phasing of macromolecules, especially because they are fast and robust and so
are often employed in pipelines for high-throughput phasing.
- **`C3`** [Section 2.3. Direct and Patterson methods for small molecules: SHELXS and SHELXD]: The SHELXD random omit algorithm (choosing 1.3N peaks and leaving 30% out at random) improves the success rate by about an order of magnitude.
  > A further SHELXD innovation in the dual space applies to
the real-space part of the cycle. Instead of taking the top N
unique peaks, 1.3N can be chosen and 30% of them left out at
random. It was discovered by accident that this can improve
the success rate by about an order of magnitude; by analogy
with the use of omit maps in protein crystallography, it is
called the random omit algorithm (Sheldrick et al., 2001).
- **`C4`** [Section 2.3, discussion of Table 1] (Tables: Table 1): The largest unknown equal-atom (no atom heavier than oxygen) structure solved with SHELXD so far is probably feglymycin, with 1026 unique non-H atoms.
  > is much less rigid. For example, the largest unknown equalatom (i.e. no atom heavier than O) structure solved using
SHELXD so far is probably feglymycin (Bunko ́czi et al., 2005)
with 1026 unique non-H atoms.
- **`C5`** [Section 2.4. Experimental phasing for macromolecules: SHELXC, SHELXD and SHELXE]: The largest substructure solved so far with SHELXD is probably PDB 2pnk, with 197 correct and no incorrect sites out of 205; about 1.6 million trials were needed with Patterson seeding, but many good solutions were obtained with Patterson seeding switched off.
  > Fig. 3 shows typical occupancy distributions, plotted using the
hkl2map graphical user interface (GUI) (Pape & Schneider,
2004). The largest substructure solved so far with SHELXD is
probably PDB code 2pnk, solved by Qingping Xu of the Joint
Center for Structural Genomics (JCSG), with 197 correct and
no incorrect sites out of 205. About 1.6 million SHELXD trials
were needed to obtain one correct solution when Patterson
seeding was employed but, with the Patterson seeding
switched off, many good solutions were obtained.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
