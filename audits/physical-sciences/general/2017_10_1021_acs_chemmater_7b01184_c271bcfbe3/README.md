# Audit Report: Strong Electron–Phonon Coupling and Self-Trapped Excitons in the Defect Halide Perovskites A 3 M 2 I 9 (A = Cs, Rb; M = Bi, Sb)

## Executive Summary

- **Paper ID:** `10_1021_acs_chemmater_7b01184_c271bcfbe3`
- **Status:** `completed`
- **Authors:** Kyle M. McCall, Constantinos C. Stoumpos, Svetlana S. Kostina, Mercouri G. Kanatzidis, Bruce W. Wessels
- **Year:** 2017
- **Venue:** Chemistry of Materials
- **Discipline:** Physical Sciences
- **DOI:** `10.1021/acs.chemmater.7b01184`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** Experimental synthesis and characterization of Bridgman-grown A3M2I9 (A=Cs, Rb; M=Bi, Sb) single crystals via SC-XRD, in situ synchrotron PXRD, Raman spectroscopy, UV-vis reflectance, temperature-/power-dependent photoluminescence (Huang-Rhys Toyozawa fits), and photoconductivity.
- **Generated At:** 2026-12-28 22:14:03 UTC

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

- **`C1`** [sec:3_1_crystal_structure_thermal_characterization]: Rb3Sb2I9 crystallizes in the monoclinic space group P21/n (a=14.591 A, b=8.1879 A, c=20.584 A, beta=90.36 deg, V=2459.1 A^3, Z=4), isostructural to Rb3Bi2I9.
  > The crystal structure of Rb3Sb2I9 is monoclinic in the space group P21/n (unit cell: a = 14.591(3) Å, b = 8.1879(16) Å, c = 20.584(4) Å, β = 90.36(3)°, V = 2459.1(8) Å3, Z = 4)
- **`C2`** [sec:3_2_optical_electronic_properties; Table 3] (Tables: table_3): Optical bandgaps determined by UV-vis diffuse reflectance are 1.89 eV (Cs3Sb2I9), 1.93 eV (Rb3Bi2I9), 2.03 eV (Rb3Sb2I9), and 2.06 eV (Cs3Bi2I9).
  > The measured band gaps are 1.89 eV, 1.93 eV, 2.03 eV, and 2.06 eV for Cs3Sb2I9, Rb3Bi2I9, Rb3Sb2I9 and Cs3Bi2I9, respectively.
- **`C3`** [sec:3_2_optical_electronic_properties; Table 1; Table 2; Table 3] (Tables: table_1, table_2, table_3): Low-temperature PL exhibits strong electron-phonon coupling modeled by the Toyozawa relation, yielding Huang-Rhys factors S=79.5 (Cs3Bi2I9), S=42.7 (Cs3Sb2I9), and S1=50.4 / S2=21.2 (Rb3Sb2I9), with effective phonon energies agreeing with Raman peaks.
  > A plot of FWHM (eV) vs. temperature (Figure 10b) was analyzed according to Eqn. 3, yielding S = 42.7 ± 3.2 and a phonon energy of Eph = 7.0 ± 0.8 meV.
- **`C4`** [sec:3_2_optical_electronic_properties]: Thermal quenching of Cs3Sb2I9 PL follows an Arrhenius-like model with activation energy 14 ± 1 meV (corresponding to kBT at 163 K).
  > The Arrhenius plot was analyzed according to Eqn. 4 (Figure 10c), yielding an activation energy of 14 ± 1 meV.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
