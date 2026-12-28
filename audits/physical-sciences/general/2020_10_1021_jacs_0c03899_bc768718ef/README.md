# Audit Report: Highly Distorted Chiral Two-Dimensional Tin Iodide Perovskites for Spin Polarized Charge Transport

## Executive Summary

- **Paper ID:** `10_1021_jacs_0c03899_bc768718ef`
- **Status:** `completed`
- **Authors:** Haipeng Lu, Chuanxiao Xiao, Ruyi Song, Tianyang Li, Annalise E. Maughan, Andrew J. Levin, Roman Brunecky, Joseph Jonathan Berry, David B. Mitzi, Volker Blüm, Matthew C. Beard
- **Year:** 2020
- **Venue:** Journal of the American Chemical Society
- **Discipline:** Physical Sciences
- **DOI:** `10.1021/jacs.0c03899`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** Experimental synthesis, single-crystal/powder XRD, UV-vis/CD spectroscopy, mCP-AFM spin-dependent transport measurements, and DFT-HSE06+SOC electronic structure calculations
- **Generated At:** 2026-12-28 22:15:59 UTC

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

- **`C1`** [Crystal Structure section & Table 1] (Tables: Table 1): Chiral (R-/S-MBA)2SnI4 crystallize in the orthorhombic chiral space group P212121 and racemic (rac-MBA)2SnI4 in centrosymmetric Pnma, with Z=4, volumes ~2396/2396/2381 Å3, and calculated densities 2.414/2.413/2.429 g/cm3.
  > All three compounds crystallize in the orthorhombic system. The incorporation of the chiral MBA molecules results in a chiral space group P212121 for (R-/S-MBA)2SnI4, while the racemic phase (rac-MBA)2SnI4 crystallizes in the centrosymmetric space group Pnma.
- **`C2`** [Crystal Structure section (Figure 3 discussion)]: (R-/S-/rac-MBA)2SnI4 exhibit bond length distortion indices D of 0.079, 0.079, and 0.076 and bond angle variances σ2 of 10.37, 10.35, and 13.04 deg2, reported as the largest distortion among layered Sn-I perovskites.
  > (R-MBA)2SnI4, (S-MBA)2SnI4 and (rac MBA)2SnI4 show a distortion index of 0.079, 0.079 and 0.076 and bond angle variances of 10.37, 10.35, and 13.04 deg2, respectively
- **`C3`** [Tunable Optoelectronic Properties section]: Alloyed (R-MBA)2Pb1-xSnxI4 exhibits optical bandgap bowing with minima at input x = 0.2 (exciton) and x = 0.5 (bandgap), qualitatively supported by DFT-HSE06+SOC fundamental gaps (2.17 eV for x=0 vs. 2.02 eV for x=1).
  > Instead, there is a significant bandgap bowing effect in (R-MBA)2Pb1‒xSnxI4, with the minimum value found at an input x = 0.2 (exciton) and x = 0.5 (bandgap) (Figure 5b).
- **`C4`** [Abstract; Chiral Induced Spin Selectivity (CISS) section]: Vertical charge transport via mCP-AFM at -1 V shows spin polarization P = +94% for (R-MBA)2SnI4 and P = -93% for (S-MBA)2SnI4 thin films (~50-60 nm thick).
  > We obtained a highly spin-polarized current, P of +94%, in the (R-MBA)2SnI4 film, which is slightly higher than what we previously reported in an analogous (R-MBA)2PbI4 film. In contrast, the (S-MBA)2SnI4 film yields a spin polarization of ‒93%.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
