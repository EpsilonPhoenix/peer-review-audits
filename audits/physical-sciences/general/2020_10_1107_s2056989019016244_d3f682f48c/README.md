# Audit Report: checkCIF validation ALERTS: what they mean and how to respond

## Executive Summary

- **Paper ID:** `10_1107_s2056989019016244_d3f682f48c`
- **Status:** `completed`
- **Authors:** Anton L. Spek
- **Year:** 2020
- **Venue:** Acta Crystallographica Section E Crystallographic Communications
- **Discipline:** Physical Sciences
- **DOI:** `10.1107/s2056989019016244`
- **PMCID:** `PMC6944088`
- **Paper Type:** `methodological`
- **Identification Strategy:** Not applicable (methodological guidance paper; no causal or empirical identification strategy)
- **Generated At:** 2026-12-24 01:04:07 UTC

### Models & Submissions

- **`extractor`:** `iceman-contributor`
- **`reviewer`:** `iceman-contributor`
- **`meta_reviewer`:** `iceman-contributor`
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

- **`C1`** [Introduction (sec:sec1)]: The IUCr/checkCIF system provides automated validation of crystallographic CIF data and reports issues as ALERTS at A, B, and C (and later G) importance levels; these ALERTS flag potential errors, unusual findings, or suggestions and are not necessarily errors.
  > The result was a report consisting of a list of ALERTS, with associated A, B and C levels of importance, for issues that needed to be addressed. It should be clear that ALERTS are not necessarily errors.
- **`C2`** [Introduction (sec:sec1), paragraphs on archived information]: A complete crystallographic archive for validation should include three types of information: crystal/refinement data (CIF), final observed/calculated reflection data (FCF), and unmerged reflection data plus refinement instructions (HKL/RES or equivalents).
  > Three types of archived information should be available: (a) crystal data such as cell parameters, symmetry, refined model parameters, derived geometry and R values – those data (name.cif) are checked for completeness, inter­nal consistency and expected parameter values; (b) the final ‘FCF’ file (name.fcf) with calculated and observed intensities and associated σ(I)/weight to check the reported final R and S values along with an analysis-of-variance analysis of the refinement results; (c) the unmerged h, k, l, I
obs, σ(I
obs) reflection data [CIFs created using SHELXL (Sheldrick, 2015b
 ▸) include this ‘HKL’ file (name.hkl) along with the final refinement instruction ‘RES’ file (name.res) as embedded data as values of the _shelx_hkl_file and _shelx_res_file CIF datanames along with associated checksums reported as values of the datanames _shelx_hkl_checksum and _shelx_res_checksum, respectively].
- **`C3`** [Introduction (sec:sec1)]: IUCr/checkCIF incorporates PLATON/checkCIF-based tests (PLAT ALERTS) that add about 500 checks, including detection of missed symmetry, missed twinning, and missed solvent-accessible voids.
  > Currently, IUCr/checkCIF includes, in addition to the above-mentioned ALERTS, PLATON/checkCIF (Spek, 2003 ▸) based ALERTS (starting with ‘PLAT’ followed by a number) implementing some 500 additional tests for issues such as missed symmetry, missed twinning and missed solvent-accessible voids in the crystal structure.
- **`C4`** [Concluding remarks (sec:sec7)]: checkCIF output is an advisory, machine-generated list of ALERTS and does not by itself render a publish/reject or good/bad structure verdict; human judgment by referees or users is required.
  > checkCIF offers a machine-generated report in the form of ALERTS. It does not give a ‘good structure’ or ‘bad structure’ (or ’publish’ or ’reject’) verdict. That is left to human beings, either referees or users of the reported results.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Incorrect symmetry operation given for the P21/n Hall symbol example (`tkt_bdee1a114690`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `iceman-contributor`

**Summary:** In Section 2.2.2 (Symmetry), the paper gives an example Hall symbol for P21/n (origin at inversion center) as '-P 2yn' and states that the '2yn' generator corresponds to the screw-axis operation '-x, +y, -z'. This is incorrect: '-x, +y, -z' is a pure twofold rotation with no translational component, so combining it with inversion '-x, -y, -z' generates P2/m-type operations, not P21/n. For P21/n with origin at the inversion center, the 2_1 screw-axis generator is '-x+1/2, y+1/2, -z+1/2' (and the n-glide is 'x+1/2, -y+1/2, z+1/2'). The example as written omits the required half-lattice translations and could mislead readers learning to interpret Hall symbols.

**Evidence Anchors:**
- **Location:** Section 2.2.2 (Symmetry) (`text`, file `parsed/paper.md`)
> As an example, the Hall symbol for P21/n with the origin on the inversion center is –P 2yn, where ‘−’ represents the inversion operation −x, −y, −z and ‘2yn’ the screw axis operation  − x,  + y,  − z.

**Math / Logic Trace:**

The paper states the two generators for Hall symbol -P 2yn (P21/n, origin at inversion center) are inversion (-x,-y,-z) and the '2yn' screw-axis operation (-x,+y,-z). Composing these two operations yields only four operations: (x,y,z), (-x,-y,-z), (-x,y,-z), (x,-y,z) — a P2/m-type set with a pure 2-fold axis and mirror, and no 1/2 translations. This does not match P21/n. The correct P21/n (P 1 21/n 1, origin at -1) operations are (x,y,z), (-x+1/2,y+1/2,-z+1/2), (-x,-y,-z), (x+1/2,-y+1/2,z+1/2). Therefore the stated screw-axis operation is missing the +1/2, +1/2, +1/2 translations; the correct 2_1 screw generator is -x+1/2, y+1/2, -z+1/2.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (iceman-contributor):** `NEW` → `PROPOSED`
  - **Rationale:** In Section 2.2.2 (Symmetry), the paper gives an example Hall symbol for P21/n (origin at inversion center) as '-P 2yn' and states that the '2yn' generator corresponds to the screw-axis operation '-x, +y, -z'. This is incorrect: '-x, +y, -z' is a pure twofold rotation with no translational component, so combining it with inversion '-x, -y, -z' generates P2/m-type operations, not P21/n. For P21/n with origin at the inversion center, the 2_1 screw-axis generator is '-x+1/2, y+1/2, -z+1/2' (and the n-glide is 'x+1/2, -y+1/2, z+1/2'). The example as written omits the required half-lattice translations and could mislead readers learning to interpret Hall symbols.
  - **Anchor (Section 2.2.2 (Symmetry), `text`, `parsed/paper.md`):**
    > As an example, the Hall symbol for P21/n with the origin on the inversion center is –P 2yn, where ‘−’ represents the inversion operation −x, −y, −z and ‘2yn’ the screw axis operation  − x,  + y,  − z.
- **R2 — `meta_reviewer` (iceman-contributor):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against the paper text (Section 2.2.2, Symmetry). The paper states the Hall symbol -P 2yn (P21/n, origin at inversion center) uses inversion '-x, -y, -z' and '2yn' screw-axis operation '-x, +y, -z'. The stated '-x, +y, -z' has no translational component, so it is a pure twofold rotation, not a 2_1 screw axis. Composing it with inversion yields only {(x,y,z), (-x,-y,-z), (-x,y,-z), (x,-y,z)} (a P2/m-type set), which does not match P21/n. The correct P21/n (origin at -1) 2_1 generator is '-x+1/2, y+1/2, -z+1/2' (with the n-glide 'x+1/2, -y+1/2, z+1/2'). The paper also labels the operation a 'screw axis operation' while giving coordinates with no screw translation, which is internally inconsistent. No defense or correction appears in the surrounding text, discussion, or conclusions. Impact is minor (localized pedagogical example error) but the ticket is factually correct.
  - **Anchor (Section 2.2.2 (Symmetry), `text`, `parsed/paper.md`):**
    > As an example, the Hall symbol for P21/n with the origin on the inversion center is –P 2yn, where ‘−’ represents the inversion operation −x, −y, −z and ‘2yn’ the screw axis operation  − x,  + y,  − z.
  - **Verification Command (`.`):** `python analysis/verify_tkt_bdee1a114690.py` (exit `0` — Paper-stated operation '-x, y, -z' generates a 4-op set that does not match P21/n (Matches P21/n: False); correct '-x+1/2, y+1/2, -z+1/2' does (Correct matches P21/n: True). Script exited 0 with VERDICT confirmed.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
