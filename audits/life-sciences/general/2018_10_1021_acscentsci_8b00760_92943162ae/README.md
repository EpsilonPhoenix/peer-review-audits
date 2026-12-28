# Audit Report: The CryoEM Method MicroED as a Powerful Tool for Small Molecule Structure Determination

## Executive Summary

- **Paper ID:** `10_1021_acscentsci_8b00760_92943162ae`
- **Status:** `completed`
- **Authors:** Christopher G. Jones, Michael W. Martynowycz, Johan Hattne, Tyler J. Fulton, Brian M. Stoltz, José A. Rodríguez, Hosea M. Nelson, Tamir Gonen
- **Year:** 2018
- **Venue:** ACS Central Science
- **Discipline:** Life Sciences
- **DOI:** `10.1021/acscentsci.8b00760`
- **PMCID:** `PMC6276044`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** Experimental demonstration of microcrystal electron diffraction (MicroED) for atomic-resolution (<1 Å) structure determination of small organic molecules from powders, chromatographic residues, and heterogeneous mixtures.
- **Generated At:** 2026-12-28 22:17:26 UTC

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

- **`C1`** [sec:abstract / sec:sec10]: MicroED resolves atomic-resolution (<1 Å) structures of small organic molecules from nanocrystals (~100 nm) with minimal sample preparation in minutes.
  > From simple powders, with minimal sample preparation, we could collect high-quality MicroED data from nanocrystals (∼100 nm, ∼10–15 g) resulting in atomic resolution (<1 Å) crystal structures in minutes.
- **`C2`** [sec:sec10]: The paper reports examining 11 commercial bioactives, all 11 yielding processable MicroED data (10 solved by direct methods and 1 by molecular replacement).
  > Of the 11 different commercial bioactives examined, all 11 yielded processable MicroED data. Of those 11 compounds, 10 were amenable to rapid structure determination by direct methods,14 while one was determined by molecular replacement.15
- **`C3`** [sec:sec10]: Of 4 compounds purified by flash column chromatography without crystallization, 2 yielded atomic-resolution structures at or below 1 Å (compounds 10 and 11; 50% success rate).
  > Here, two of four compounds diffracted, yielding atomic resolution structures at or below 1 Å (10 and 11, Figure 2A,B).
- **`C4`** [sec:sec10]: MicroED identified and solved all 4 compounds (4, 6, 8, and 9) from a heterogeneous crushed mixture within the same grid square.
  > After compound identification, atomic resolution structures could be rapidly determined for all small molecules present in the mixture (Figure 3).

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Text conflates 9 commercial bioactives with 11 total solved compounds (`tkt_dce1978b1d76`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The Results and Discussion section enumerates 9 commercial bioactives (1 progesterone, 2 acetaminophen, 3 ibuprofen, 4 carbamazepine, 5 thiostrepton, 6 biotin, 7 ethisterone, 8 cinchonine, 9 brucine), yet immediately states 'Of the 11 different commercial bioactives examined, all 11 yielded processable MicroED data. Of those 11 compounds, 10 were amenable to rapid structure determination by direct methods, while one was determined by molecular replacement.' The next paragraph introduces 2 chromatographically purified compounds numbered 10 and 11, and Accession Codes list exactly 11 deposited structures (1 PDB + 10 CCDC). Thus '11 commercial bioactives' overstates the commercial subset by 2 by conflating it with the total of 11 solved structures.

**Evidence Anchors:**
- **Location:** sec:sec10 (`text`)
> Of the 11 different commercial bioactives examined, all 11 yielded processable MicroED data. Of those 11 compounds, 10 were amenable to rapid structure determination by direct methods,14 while one was determined by molecular replacement.15
- **Location:** sec:notes_7 (`text`)
> MicroED density maps have been deposited to the PDB (thiostrepton, 6MXF), EMDB (EMD-9282, EMD-9284, EMD-9285, EMD-9286, EMD-9287, EMD-9288, EMD-9289, EMD-9290, EMD-9291, EMD-9292), and CCDC (1876036, 1876037, 1876038, 1876039, 1876040, 1876041, 1876042, 1876043, 1876044, 1876045).

**Math / Logic Trace:**

Named commercial bioactives: 1–9 (count = 9). Chromatographically purified solved compounds: 10–11 (count = 2). Total solved = 9 + 2 = 11, matching deposited structures (1 PDB + 10 CCDC = 11). Taking '11 commercial bioactives' literally would imply 11 + 2 = 13 solved structures, contradicting both the numbering and the accession codes.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_microed_counts.py
```
- **Observed Summary:** 9 named commercial + 2 column-purified = 11 total solved, matching 1 PDB + 10 CCDC = 11 deposited structures (vs 13 implied by '11 commercial').

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The Results and Discussion section enumerates 9 commercial bioactives (1 progesterone, 2 acetaminophen, 3 ibuprofen, 4 carbamazepine, 5 thiostrepton, 6 biotin, 7 ethisterone, 8 cinchonine, 9 brucine), yet immediately states 'Of the 11 different commercial bioactives examined, all 11 yielded processable MicroED data. Of those 11 compounds, 10 were amenable to rapid structure determination by direct methods, while one was determined by molecular replacement.' The next paragraph introduces 2 chromatographically purified compounds numbered 10 and 11, and Accession Codes list exactly 11 deposited structures (1 PDB + 10 CCDC). Thus '11 commercial bioactives' overstates the commercial subset by 2 by conflating it with the total of 11 solved structures.
  - **Anchor (sec:sec10, `text`):**
    > Of the 11 different commercial bioactives examined, all 11 yielded processable MicroED data. Of those 11 compounds, 10 were amenable to rapid structure determination by direct methods,14 while one was determined by molecular replacement.15
  - **Anchor (sec:notes_7, `text`):**
    > MicroED density maps have been deposited to the PDB (thiostrepton, 6MXF), EMDB (EMD-9282, EMD-9284, EMD-9285, EMD-9286, EMD-9287, EMD-9288, EMD-9289, EMD-9290, EMD-9291, EMD-9292), and CCDC (1876036, 1876037, 1876038, 1876039, 1876040, 1876041, 1876042, 1876043, 1876044, 1876045).
  - **Verification Command (`analysis`):** `python3 verify_microed_counts.py` (exit `0` — 9 named commercial + 2 column-purified = 11 total solved, matching 1 PDB + 10 CCDC = 11 deposited structures (vs 13 implied by '11 commercial').)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against the full manuscript and Accession Codes: the text names 9 commercial bioactives (compounds 1–9) and 2 chromatographically purified solved compounds (10–11), matching the 11 total deposited structures (1 PDB + 10 CCDC). Stating 'Of the 11 different commercial bioactives examined, all 11 yielded processable MicroED data' conflates the 9 commercial compounds with the 11 total solved compounds. Confirmed as a minor internal counting discrepancy that does not affect the scientific validity of the MicroED structures.
  - **Anchor (sec:sec10, `text`):**
    > Of the 11 different commercial bioactives examined, all 11 yielded processable MicroED data.
  - **Verification Command (`analysis`):** `python3 verify_microed_counts.py` (exit `0` — Confirmed 9 named commercial + 2 column-purified = 11 total = 1 PDB + 10 CCDC deposited structures.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
