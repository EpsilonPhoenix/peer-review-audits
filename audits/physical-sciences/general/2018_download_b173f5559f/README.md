# Audit Report: download

## Executive Summary

- **Paper ID:** `download_b173f5559f`
- **Status:** `in_review`
- **Authors:** Fu‐Sheng Guo, Benjamin M. Day, Yan‐Cong Chen, Ming‐Liang Tong, Akseli Mansikkamäki, Richard A. Layfield
- **Year:** 2018
- **Venue:** Science
- **Discipline:** Physical Sciences
- **DOI:** `10.1126/science.aav0652`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** No econometric causal identification strategy; laboratory experimental comparison - synthesis of compounds 1-3, X-ray crystallography, DC/AC SQUID magnetometry with relaxation-time fitting (Orbach + Raman + quantum tunnelling model), temperature- and sweep-rate-dependent hysteresis measurements, comparison with precursor compounds 1-2 and prior [(Cpttt)2Dy]+, plus ab initio XMS-CASPT2//SA-CASSCF/RASSI calculations
- **Generated At:** 2026-12-18 02:50:48 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 0 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 2 |
| Total Tickets | 2 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Main Text hysteresis discussion and Fig. 3D] (Tables: Fig. 3, Fig. 3D, table S9, table S10): The dysprosium metallocene cation in compound 3, [(CpiPr5)Dy(Cp*)]+, shows magnetic hysteresis above liquid-nitrogen temperature, with a magnetic blocking temperature TB = 80 K.
  > magnetic hysteresis above liquid-nitrogen temperatures. An effective energy barrier to reversal of
- **`C2`** [Main Text, dynamic magnetic properties discussion (Fig. 2B)] (Tables: Fig. 2, tables S5-S8): Compound 3 has an effective energy barrier to magnetization reversal Ueff = 1,541(11) cm-1 from Orbach+Raman+quantum-tunnelling fitting (R2 = 0.99958), approximately 20% above the 1,277 cm-1 value for [(Cpttt)2Dy][B(C6F5)4].
  > for 3 exceeds the value of 1,277 cm–1 determined for [(Cpttt)2Dy][B(C6F5)4] by approximately 20%
- **`C3`** [Main Text, synthesis and crystallography discussion (Fig. 1)] (Tables: Fig. 1, tables S1, S4): Compound 3 was designed with shorter Dy-Cp centroid distances and a wider Cp-Dy-Cp angle than [(Cpttt)2Dy]+, giving a stronger, more axial crystal field as the proposed structural basis for improved SMM performance.
  > is 162.507(1)°, and hence almost 9.7° wider than the angle of 152.845(2)° found in [(Cpttt)2Dy]+.
- **`C4`** [Main Text, comparison of compound 3 with precursors 1 and 2] (Tables: figs S13-S23): Precursor compounds 1 and 2, which introduce equatorial crystal fields absent in 3, have much smaller barriers (241(7) cm-1 for 1 and negligible 7(1) cm-1 for 2) and no coercivity in 2 K hysteresis loops, supporting the axial-field mechanism.
  > barrier a negligible 7(1) cm–1 (figs S19-S22). In both 1 and 2, the M(H) hysteresis loops collected
- **`C5`** [Main Text, ab initio calculations discussion (Fig. 4, tables S11-S14)] (Tables: Fig. 4, table S11, table S12, table S13, table S14): Ab initio calculations predict relaxation crossing at the fourth excited Kramers doublet with Ueff = 1,524 cm-1, in excellent agreement with the experimental 1,541(11) cm-1, and a perfectly axial ground-doublet g-tensor (gx = gy = 0.000, gz = 20.000).
  > at the fourth excited doublet, corresponding to a Ueff value of 1,524 cm–1 for the Orbach process,

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (2)

### [HIGH] Blocking temperature depends on sweep rate and criterion, but is quoted as a single 80 K value (`tkt_3cfebf0306ba`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper defines the blocking temperature as the highest temperature at which magnetic hysteresis (the lag between increasing and decreasing field) can still be seen, and explicitly says this depends on how fast the field is swept. It then reports hysteresis still open at 85 K when the field is swept at the faster rate, yet designates 80 K as the blocking temperature based on the slower sweep, and quotes that single 80 K value in the title and abstract without the sweep rate. Two other yardsticks in the same text give different temperatures again: the field-cooled and zero-field-cooled signals diverge at 78 K, and the temperature at which the magnetization takes 100 seconds to relax is 66 K. The compound does show hysteresis above 77 K under the stated fast-sweep conditions, so the qualitative result stands, but the precise headline number 80 K is a property of the chosen measurement speed and criterion, not of the material alone, and it is not directly comparable with other materials' values unless the same protocol is used.

**Evidence Anchors:**
- **Location:** Main Text, introduction (definition of TB) (`text`)
> magnetic blocking temperature, TB, one description of which refers the maximum temperature at
- **Location:** Main Text, introduction (definition of TB) (`text`)
> which it is possible to observe hysteresis in the field-dependence of the magnetization, subject to
- **Location:** Main Text, introduction (definition of TB) (`text`)
> the field sweep rate. The blocking temperature provides a means of comparing different SMMs
- **Location:** Abstract (`text`)
> = 80 K for this cation overcomes an essential barrier towards the development of nanomagnet
- **Location:** Main Text, hysteresis discussion (Fig. 3) (`text`)
> using a relatively fast field sweep rate of 200 Oe s–1 revealed M(H) hysteresis from 2 K up to 85
- **Location:** Main Text, hysteresis discussion (Fig. 3D) (`text`)
> At 80 K and 25 Oe s–1, a coercive field of 63
- **Location:** Main Text, hysteresis discussion (Fig. 3D) (`text`)
> Oe was measured (Fig. 3D), and the loops were completely closed at higher temperatures.
- **Location:** Main Text, hysteresis discussion (`text`)
> diverged at 78 K (fig. S51). By analogy with the development of high-TC superconductors, we
- **Location:** Main Text, dynamic magnetic properties (Fig. 2) (`text`)
> 50-second time period at 77 K, increasing to approximately 500 minutes at 15 K. The temperature
- **Location:** Main Text, dynamic magnetic properties (Fig. 2) (`text`)
> = 100 s is 66 K.

**Math / Logic Trace:**

Paper's own definition: TB = maximum temperature at which hysteresis is observable, subject to sweep rate. Under that definition the reported open loop at 85 K (200 Oe/s, Fig. 3B, coercive field 210 Oe) implies TB(200 Oe/s) >= 85 K, whereas the designated TB = 80 K comes from the slower 25 Oe/s protocol (63 Oe coercive field at 80 K, closed above). Difference = 85 - 80 = 5 K from sweep rate alone. Same text, different operational criteria: FC/ZFC divergence at 78 K (80 - 78 = 2 K below headline) and tau = 100 s at 66 K (80 - 66 = 14 K below headline); overall spread across criteria = 85 - 66 = 19 K. The verification script recomputes these differences and shows from the paper's own relaxation fit that tau is finite and falls steeply across 66-85 K (about 104 s at 66 K to about 0.88 s at 85 K), so a hysteresis-closure temperature must move with sweep rate/timescale. The title/abstract value of 80 K omits the 25 Oe/s condition that defines it in the text.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper defines the blocking temperature as the highest temperature at which magnetic hysteresis (the lag between increasing and decreasing field) can still be seen, and explicitly says this depends on how fast the field is swept. It then reports hysteresis still open at 85 K when the field is swept at the faster rate, yet designates 80 K as the blocking temperature based on the slower sweep, and quotes that single 80 K value in the title and abstract without the sweep rate. Two other yardsticks in the same text give different temperatures again: the field-cooled and zero-field-cooled signals diverge at 78 K, and the temperature at which the magnetization takes 100 seconds to relax is 66 K. The compound does show hysteresis above 77 K under the stated fast-sweep conditions, so the qualitative result stands, but the precise headline number 80 K is a property of the chosen measurement speed and criterion, not of the material alone, and it is not directly comparable with other materials' values unless the same protocol is used.
  - **Anchor (Main Text, introduction (definition of TB), `text`):**
    > magnetic blocking temperature, TB, one description of which refers the maximum temperature at
  - **Anchor (Main Text, introduction (definition of TB), `text`):**
    > which it is possible to observe hysteresis in the field-dependence of the magnetization, subject to
  - **Anchor (Main Text, introduction (definition of TB), `text`):**
    > the field sweep rate. The blocking temperature provides a means of comparing different SMMs
  - **Anchor (Abstract, `text`):**
    > = 80 K for this cation overcomes an essential barrier towards the development of nanomagnet
  - **Anchor (Main Text, hysteresis discussion (Fig. 3), `text`):**
    > using a relatively fast field sweep rate of 200 Oe s–1 revealed M(H) hysteresis from 2 K up to 85
  - **Anchor (Main Text, hysteresis discussion (Fig. 3D), `text`):**
    > At 80 K and 25 Oe s–1, a coercive field of 63
  - **Anchor (Main Text, hysteresis discussion (Fig. 3D), `text`):**
    > Oe was measured (Fig. 3D), and the loops were completely closed at higher temperatures.
  - **Anchor (Main Text, hysteresis discussion, `text`):**
    > diverged at 78 K (fig. S51). By analogy with the development of high-TC superconductors, we
  - **Anchor (Main Text, dynamic magnetic properties (Fig. 2), `text`):**
    > 50-second time period at 77 K, increasing to approximately 500 minutes at 15 K. The temperature
  - **Anchor (Main Text, dynamic magnetic properties (Fig. 2), `text`):**
    > = 100 s is 66 K.

### [MEDIUM] Hottest-temperature relaxation times are extracted where the response peak lies outside the measured frequency window (`tkt_e1e7a7e8dc9a`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** For compound 3 the alternating-current magnetic response was measured between 0.1 and 1488 Hz from 82 K to 138 K, and the paper itself says clear response peaks are only seen up to 130 K. Nevertheless, Cole-Cole plots (a standard way of extracting the magnetic relaxation time at each temperature) are reported all the way to 138 K, and those extracted times feed into the combined fit that gives the energy barrier. Using the paper's own fitted relaxation equation, the peak of the response at 132-138 K is predicted at roughly 1900-4000 Hz, above the highest measured frequency of 1488 Hz (at 130 K it sits essentially at the edge of the window, and at 82 K just below the lowest measured frequency). The relaxation times at those extreme temperatures therefore come from fitting only one side of a peak that was not actually observed, which makes them much less secure than the mid-range values. This does not overturn the barrier value, because the temperatures where peaks are genuinely observed (roughly 85-130 K) already follow the same trend, but the extreme points should not be presented on the same footing as directly observed peaks.

**Evidence Anchors:**
- **Location:** Main Text, dynamic magnetic properties (Fig. 2) (`text`)
> isotherms show well-defined maxima up to 130 K (Fig. 2). The
- **Location:** Main Text, dynamic magnetic properties (Fig. 2) (`text`)
> range 82 to 138 K in intervals of 2 K, with each plot adopting a parabolic shape (figs S26-S28,).
- **Location:** Fig. 2 caption, panel A (`text`)
> = 0.1 to 1488
- **Location:** Fig. 2 caption, panel A (`text`)
> Hz from 82 K (green trace) to 138 K (purple trace) in 2 K intervals. Solid lines represent fits to the
- **Location:** Main Text, dynamic magnetic properties (Fig. 2B) (`text`)
> excellent fit (R2 = 0.99958) of the data was obtained with
- **Location:** Main Text, dynamic magnetic properties (Fig. 2B) (`text`)
> Ueff = 1,541(11)

**Math / Logic Trace:**

Measured window (Fig. 2 caption): 0.1-1488 Hz at 82-138 K in 2 K steps (29 isotherms). For a single relaxation time tau the out-of-phase response peaks at nu_peak = 1/(2*pi*tau). Inserting the paper's combined-fit parameters (tau0 = 4.2e-12 s, Ueff = 1541 cm-1 = 2217 K, C = 3.1e-8, n = 3.0, tauQTM = 2.5e4 s) into tau(T)^-1 = tau0^-1 exp(-Ueff/kBT) + C T^n + tauQTM^-1 gives nu_peak = 0.0713 Hz at 82 K (below 0.1 Hz), 1485 Hz at 130 K (at the edge), and 1923, 2470, 3151 and 3991 Hz at 132, 134, 136 and 138 K (all above 1488 Hz). The script lists 5 of 29 isotherms outside the window. This matches the text's own statement that well-defined maxima are only seen up to 130 K and the visible Figure 2A traces at the highest temperatures still rising at 1488 Hz, yet Cole-Cole extraction is reported to 138 K. Impact is minor rather than major because the Arrhenius slope over the genuinely interior range (about 85-130 K) already corresponds to the stated 1541 cm-1 barrier.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** For compound 3 the alternating-current magnetic response was measured between 0.1 and 1488 Hz from 82 K to 138 K, and the paper itself says clear response peaks are only seen up to 130 K. Nevertheless, Cole-Cole plots (a standard way of extracting the magnetic relaxation time at each temperature) are reported all the way to 138 K, and those extracted times feed into the combined fit that gives the energy barrier. Using the paper's own fitted relaxation equation, the peak of the response at 132-138 K is predicted at roughly 1900-4000 Hz, above the highest measured frequency of 1488 Hz (at 130 K it sits essentially at the edge of the window, and at 82 K just below the lowest measured frequency). The relaxation times at those extreme temperatures therefore come from fitting only one side of a peak that was not actually observed, which makes them much less secure than the mid-range values. This does not overturn the barrier value, because the temperatures where peaks are genuinely observed (roughly 85-130 K) already follow the same trend, but the extreme points should not be presented on the same footing as directly observed peaks.
  - **Anchor (Main Text, dynamic magnetic properties (Fig. 2), `text`):**
    > isotherms show well-defined maxima up to 130 K (Fig. 2). The
  - **Anchor (Main Text, dynamic magnetic properties (Fig. 2), `text`):**
    > range 82 to 138 K in intervals of 2 K, with each plot adopting a parabolic shape (figs S26-S28,).
  - **Anchor (Fig. 2 caption, panel A, `text`):**
    > = 0.1 to 1488
  - **Anchor (Fig. 2 caption, panel A, `text`):**
    > Hz from 82 K (green trace) to 138 K (purple trace) in 2 K intervals. Solid lines represent fits to the
  - **Anchor (Main Text, dynamic magnetic properties (Fig. 2B), `text`):**
    > excellent fit (R2 = 0.99958) of the data was obtained with
  - **Anchor (Main Text, dynamic magnetic properties (Fig. 2B), `text`):**
    > Ueff = 1,541(11)


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
