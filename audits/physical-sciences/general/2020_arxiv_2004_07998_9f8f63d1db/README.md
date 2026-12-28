# Audit Report: arXiv:2004.07998

## Executive Summary

- **Paper ID:** `arxiv_2004_07998_9f8f63d1db`
- **Status:** `completed`
- **Authors:** Sam L. Bayliss, Daniel William Laorenza, Peter J. Mintun, Berk Kovos, Danna E. Freedman, D. D. Awschalom
- **Year:** 2020
- **Venue:** Science
- **Discipline:** Physical Sciences
- **DOI:** `10.1126/science.abb9352`
- **arXiv ID:** `2004.07998`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** Experimental optical and microwave spectroscopy (PL, PLE, Zeeman splitting at 9 T, cwESR at 77 K, hole-burning/recovery T1, cw-ODMR, pulsed ODMR, Rabi oscillations, and Hahn-echo T2) on three synthesized Cr4+ aryl molecular qubits (1-3) diluted in isostructural Sn4+ host single crystals at ~4-5 K
- **Generated At:** 2026-12-28 22:16:48 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 4 total (3 passed, 1 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 0 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 0 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Main Text, Fig. 1D-G]: The three synthesized Cr4+ compounds (1-3) exhibit sharp near-infrared zero-phonon lines (1009-1025 nm), optical lifetimes of 3.3-6.9 us, and ground-state zero-field splitting parameters D, E < 5 GHz.
  > ranging from 1009 – 1025 nm (Fig. 1D), along with longer-wavelength phonon sidebands.
- **`C2`** [Main Text, Fig. 2D-E]: All-optical spin polarization of compound 1 yields a lower bound on spin polarization of 14%, with spin-lattice relaxation time T1 = 0.22(1) ms, much longer than Topt = 3.3 us.
  > Measuring this emission at variable relaxation times yields T1=0.22(1) ms. Since T1 is significantly longer than the optical lifetime (Topt=3.3 μs, Fig. 1F), this confirms that many optical cycles can be used to accumulate ground-state spin polarization.
- **`C3`** [Main Text, Fig. 3A]: Zero-field cw-ODMR of compound 1 gives D = 3.63 GHz and g = 2.0, in agreement with X-band ESR measurements.
  > The zero-field cw-ODMR spectrum provides D=3.63 GHz, while the Zeeman splitting yields a g-factor of 2.0, in agreement with the ESR measurements (Fig. 1G).
- **`C4`** [Main Text, Fig. 3C, F]: Hahn-echo pulsed ODMR (B0 = 2 mT, wait time 10 us ~ 3*Topt) yields ground-state spin coherence time T2 = 640(60) ns for compound 1.
  > we measure the spin coherence time T2=640(60) ns (Fig. 3F, B0=2 mT).

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
