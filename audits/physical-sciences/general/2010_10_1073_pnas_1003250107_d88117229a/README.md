# Audit Report: Universal robotic gripper based on the jamming of granular material

## Executive Summary

- **Paper ID:** `10_1073_pnas_1003250107_d88117229a`
- **Status:** `completed`
- **Authors:** Eric Brown, Nicholas Rodenberg, John Amend, Annan Mozeika, E. Steltz, Mitchell R. Zakin, Hod Lipson, Heinrich M. Jaeger
- **Year:** 2010
- **Venue:** Proceedings of the National Academy of Sciences
- **Discipline:** Physical Sciences
- **DOI:** `10.1073/pnas.1003250107`
- **PMCID:** `PMC2973877`
- **arXiv ID:** `1009.4444`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** Experimental characterization of a vacuum-jammed granular robotic gripper using pick-and-place trials, Instron 5869 tensile pull-out tests on spheres across contact angles and surface types, triaxial compression/extension and 3-point bending tests, and rheometer torque tests, compared against analytical continuum/geometric models.
- **Generated At:** 2026-12-28 21:53:42 UTC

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

- **`C1`** [Abstract, Section I (Results and Discussion), Fig. 4B]: Minute volume contractions (|dV/V| < 0.5%; measured dV/V = -0.004 at Pjam = 80 kPa) drive a reversible jamming transition, achieving a 100% pick-up success rate across 10 trials each for a wide range of test objects.
  > We find that volume changes of less than 0.5% suffice to grip objects reliably and hold them with forces exceeding many times their weight.
- **`C2`** [Section I (Results and Discussion), Eq. 1, Eq. 2, Fig. 3, Fig. 4]: Simultaneous fits of the friction (Eq. 1) and friction+suction (Eq. 2) models to pull-out data (pi/4 < theta < pi/2, R = 19 mm, Pjam = 80 kPa) yield mu = 1.04 ± 0.06, sigma* = 50 ± 4 kPa, and d = 1.07 ± 0.07 mm, matching independent friction (1.10 ± 0.03), triaxial stress (50 kPa at linear strain 0.0013), and geometric O-ring width (d = 1.1 mm) estimates.
  > From simultaneous fits of Eqs. 1 and 2 to the data for the porous and solid spheres, respectively, we find μ = 1.04±0.06, σ∗= 50±4 kPa, and d = 1.07±0.07 mm (these fits extend over the range π/4 < θ < π/2 in Fig. 3).
- **`C3`** [Section I (Results and Discussion), Fig. 3A, Fig. 4A]: In the geometric interlocking regime (theta > pi/2), the bending modulus E = 7.4 MPa implies (pi/2)ER^2 = 4.2 kN (fit prefactor 1.6 ± 0.3 kN for 0.53pi < theta < 0.57pi), and plateau stress sigma_f = 0.29 MPa implies a saturation force Fi ~ 2*pi*R*t*sigma_f ≈ 170 N.
  > Taking σf = 0.29 MPa from the stress-strain curve for bending (Fig. 4A) and t = l leads to Fi ∼2πRtσf ≈170 N, about twice the upper limit found in Fig. 3A (dotted blue line)
- **`C4`** [Section I (Results and Discussion)]: Maximum holding force scales as Fh ~ Pjam * R^2, predicting a maximum liftable metal object size (rho ≈ 10^4 kg/m^3, Pjam ≈ 100 kPa) of Rmax ~ Pjam/(rho*g) ~ 1 m (~10^4 kg) with suction or interlocking, and ~10 cm with friction alone.
  > For a typical metal (ρ ≈104 kg/m3) and Pjam ≈100 kPa, this gives an upper limit Rmax ∼1 m (∼104 kg) with either suction or interlocking.
- **`C5`** [Section V (Supplementary Material), Fig. 5, Fig. 6]: Off-axis holding forces and torques are governed by friction on the same scale as on-axis friction (Th = Ff*R*sin(theta) on-axis; Th = 2*Ff*R/pi off-axis).
  > The holding torque for off-axis torques is then Th = FfR R 2π 0 |(cos φ)|dφ/(2π) = 2FfR/π.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
