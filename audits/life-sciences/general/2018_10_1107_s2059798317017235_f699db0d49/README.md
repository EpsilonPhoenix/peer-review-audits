# Audit Report: DIALS: implementation and evaluation of a new integration package

## Executive Summary

- **Paper ID:** `10_1107_s2059798317017235_f699db0d49`
- **Status:** `completed`
- **Authors:** Graeme Winter, David Geoffrey Waterman, James M. Parkhurst, Aaron S. Brewster, Richard J. Gildea, Markus Gerstel, Luis Fuentes‐Montero, Melanie Vollmar, Tara Michels-Clark, I.D. Young, Nicholas K. Sauter, Gwyndaf Evans
- **Year:** 2018
- **Venue:** Acta Crystallographica Section D Structural Biology
- **Discipline:** Life Sciences
- **DOI:** `10.1107/s2059798317017235`
- **PMCID:** `PMC5947772`
- **Paper Type:** `methodological`
- **Identification Strategy:** Software architecture description and empirical evaluation on three real synchrotron X-ray diffraction datasets (LRR protein SAD phasing, weak high-multiplicity thermolysin molecular replacement with paired refinement, and small-molecule L-cysteine chemical crystallography).
- **Generated At:** 2026-12-28 21:55:17 UTC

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

- **`C1`** [Section 4.1 & Table 1] (Tables: Table 1): DIALS processes LRR protein SAD data (1,027 images, 1.45 A resolution, CC1/2 = 0.669 in outer shell) to enable phasing via SHELXC/D/E (8 sites, original-hand CC 44.73% vs 8.83% inverse) and refinement to R_work = 0.152, R_free = 0.187 (Table 1).
  > SHELXE was able to trace the backbone of the protein successfully in the original hand, with a CC of 44.73% (versus 8.83% for the inverse), clearly identifying the true solution.
- **`C2`** [Section 4.2 & Table 1] (Tables: Table 1): On very weak, high-multiplicity thermolysin data (7,200 images, multiplicity 73.3, outer-shell <I/sigma(I)> = 0.1 and CC1/2 = 0.258 at 1.50 A), DIALS achieves R_work = 0.157 and R_free = 0.205 (Table 1), with paired refinement showing no harm beyond 1.56 A.
  > Final R-value statistics of R work = 15.7% and R free = 20.5% were obtained, with the values for the highest resolution shell being 35.2% and 36.8%, respectively.
- **`C3`** [Section 4.3 & Table 2] (Tables: Table 2): For chemical crystallography (L-cysteine, space group P212121, 0.58 A resolution, 4 sweeps), DIALS yields merging R_merge = 0.033, R_meas = 0.035, CC1/2 = 1.000 (0.992 outer shell), and OLEX2 refinement to R1 = 0.0304 (Table 2).
  > Structure solution with SHELXT (Sheldrick, 2015 ▸) was straightforward and refinement with OLEX2 (Dolomanov et al., 2009 ▸) gave a final R 1 of 3.04% (details are given in Table 2 ▸).
- **`C4`** [Table 1] (Tables: Table 1): Table 1 reports refinement reflection counts for LRR (Total 75,880; Working 72,061; Free 3,722) and Thermolysin (Total 50,699; Working 48,191; Free 2,500).
  > Working set | 72061 (4986) | 48191 (2932)
- **`C5`** [Section 6 (Conclusions)]: As of 17 September 2017, DIALS has been cited in 92 PDB depositions and is distributed with CCP4 and PHENIX.
  > To date (17 September 2017) the software has been cited in 92 PDB depositions.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Table 1 overall Working + Free reflection counts do not sum to printed Total for LRR (-97) or Thermolysin (-8) (`tkt_053b74d6a2fb`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Table 1 (Refinement section), the outer-shell reflection counts sum exactly to their printed Totals for both datasets (LRR: 4986 + 269 = 5255; Thermolysin: 2932 + 132 = 3064). However, the overall counts fall short of the printed Totals: LRR gives 72,061 + 3,722 = 75,783 vs 75,880 (-97 reflections), and Thermolysin gives 48,191 + 2,500 = 50,691 vs 50,699 (-8 reflections). This is a minor localized accounting discrepancy (consistent with unflagged or excluded low-resolution reflections in refinement) that does not affect the structural or R-factor conclusions.

**Evidence Anchors:**
- **Location:** Table 1 (Refinement, No. of reflections) (`table`, file `parsed/paper.md`)
> Total | 75880 (5255) | 50699 (3064)
- **Location:** Table 1 (Refinement, No. of reflections) (`table`, file `parsed/paper.md`)
> Working set | 72061 (4986) | 48191 (2932)
- **Location:** Table 1 (Refinement, No. of reflections) (`table`, file `parsed/paper.md`)
> Free set | 3722 (269) | 2500 (132)

**Math / Logic Trace:**

LRR overall: 72,061 + 3,722 = 75,783 != 75,880 (diff = -97). LRR outer shell: 4,986 + 269 = 5,255 (exact). Thermolysin overall: 48,191 + 2,500 = 50,691 != 50,699 (diff = -8). Thermolysin outer shell: 2,932 + 132 = 3,064 (exact).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 /tmp/verify_dials_table1_table2.py
```
- **Observed Summary:** Confirmed LRR overall Working+Free=75,783 vs Total=75,880 (-97) and Thermolysin overall Working+Free=50,691 vs Total=50,699 (-8); both outer shells sum exactly.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 1 (Refinement section), the outer-shell reflection counts sum exactly to their printed Totals for both datasets (LRR: 4986 + 269 = 5255; Thermolysin: 2932 + 132 = 3064). However, the overall counts fall short of the printed Totals: LRR gives 72,061 + 3,722 = 75,783 vs 75,880 (-97 reflections), and Thermolysin gives 48,191 + 2,500 = 50,691 vs 50,699 (-8 reflections). This is a minor localized accounting discrepancy (consistent with unflagged or excluded low-resolution reflections in refinement) that does not affect the structural or R-factor conclusions.
  - **Anchor (Table 1 (Refinement, No. of reflections), `table`, `parsed/paper.md`):**
    > Total | 75880 (5255) | 50699 (3064)
  - **Anchor (Table 1 (Refinement, No. of reflections), `table`, `parsed/paper.md`):**
    > Working set | 72061 (4986) | 48191 (2932)
  - **Anchor (Table 1 (Refinement, No. of reflections), `table`, `parsed/paper.md`):**
    > Free set | 3722 (269) | 2500 (132)
  - **Verification Command (`analysis`):** `python3 /tmp/verify_dials_table1_table2.py` (exit `0` — Confirmed LRR overall Working+Free=75,783 vs Total=75,880 (-97) and Thermolysin overall Working+Free=50,691 vs Total=50,699 (-8); both outer shells sum exactly.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified Table 1 overall reflection counts: LRR Working (72,061) + Free (3,722) = 75,783 vs Total (75,880, diff -97); Thermolysin Working (48,191) + Free (2,500) = 50,691 vs Total (50,699, diff -8). Both outer shells sum exactly (5,255 and 3,064). No footnote explains the missing 97 and 8 overall reflections, so this stands as a confirmed minor localized table-accounting discrepancy.
  - **Anchor (Table 1 (Refinement, No. of reflections), `table`, `parsed/paper.md`):**
    > Total | 75880 (5255) | 50699 (3064)
  - **Verification Command (`analysis`):** `python3 /tmp/verify_dials_table1_table2.py` (exit `0` — Confirmed Working+Free shortfalls of -97 (LRR) and -8 (Thermolysin) overall, with exact outer-shell sums.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
