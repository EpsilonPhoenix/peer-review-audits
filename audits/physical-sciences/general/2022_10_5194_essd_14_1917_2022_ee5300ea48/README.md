# Audit Report: Global Carbon Budget 2021

## Executive Summary

- **Paper ID:** `10_5194_essd_14_1917_2022_ee5300ea48`
- **Status:** `in_review`
- **Authors:** Pierre Friedlingstein, Matthew W. Jones, Michael O’Sullivan, Robbie M. Andrew, Dorothée C. E. Bakker, Judith Hauck, Corinne Le Quéré, Glen P. Peters, Wouter Peters, Julia Pongratz, Stephen A. Sitch, Josep G. Canadell, Philippe Ciais, Robert B. Jackson, Simone R. Alin, Peter M. Anthoni, Nicholas Robert Bates, Meike Becker, Nicolas Bellouin, Laurent Bopp, Thi Tuyet Trang Chau, Frédéric Chevallier, Louise Parsons Chini, Margot Cronin, Kim Currie, Bertrand Decharme, Laique Djeutchouang, Xinyu Dou, Wiley Evans, Richard A. Feely, Liang Feng, Thomas Gasser, Dennis Gilfillan, Thanos Gkritzalis, Giacomo Grassi, Luke Gregor, Nicolas Gruber, Özgür Gürses, Ian Charles Harris, R. A. Houghton, George C. Hurtt, Yosuke Iida, Tatiana Ilyina, Ingrid T. Luijkx, Atul Kumar Jain, Steve D. Jones, Etsushi Kato, Daniel Kennedy, Kees Klein Goldewijk, Jürgen Knauer, Jan Ivar Korsbakken, Arne Körtzinger, Peter Landschützer, Siv Kari Lauvset, Nathalie Lefèvre, Sebastian Lienert, Junjie Liu, Gregg H. Marland, Patrick Charles McGuire, Joe R. Melton, David R. Munro, Julia E. M. S. Nabel, Shin‐Ichiro Nakaoka, Yosuke Niwa, Tsuneo Ono, Denis Pierrot, Benjamin Poulter, Gregor Rehder, Laure Resplandy, Eddy Robertson, Christian Rödenbeck, Thais Michele Rosan, Jörg Schwinger, Clemens Schwingshackl, Roland Séférian, Adrienne J. Sutton, Colm Sweeney, Toste Tanhua, Pieter P. Tans, Hanqin Tian, Bronte Tilbrook, Francesco Nicola Tubiello, Guido R. van der Werf, Nicolas Vuichard, Chisato Wada, Rik H. Wanninkhof, Andrew James Watson, David Willis, Andrew J. Wiltshire, Wenping Yuan, Chao Yue, Xu Yue, Sönke Zaehle, Jiye Zeng
- **Year:** 2022
- **Venue:** Earth system science data
- **Discipline:** Physical Sciences
- **DOI:** `10.5194/essd-14-1917-2022`
- **Paper Type:** `methodological`
- **Identification Strategy:** No causal identification strategy; observational global carbon-budget accounting and multi-model ensemble synthesis combining energy-statistics-based fossil emissions, bookkeeping models for land-use change, direct atmospheric CO2 measurements, ocean biogeochemistry models and fCO2 data products, dynamic global vegetation models, and atmospheric inversions, with uncertainties reported as +/-1 sigma
- **Generated At:** 2026-12-18 00:56:49 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 8 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 1 |
| Total Tickets | 9 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Results Sec. 3.1.3, 3.4.3, 3.5.3 and 3.6.3; Table 6] (Tables: Table 6, Table 5): In 2020 fossil CO2 emissions fell 5.4% relative to 2019 to 9.5 +/- 0.5 GtC/yr (9.3 +/- 0.5 GtC/yr including the cement carbonation sink), land-use change emissions were 0.9 +/- 0.7 GtC/yr, and total anthropogenic CO2 emissions were 10.2 +/- 0.8 GtC/yr; the 2020 atmospheric growth was 5.0 +/- 0.2 GtC/yr, the ocean sink 3.0 +/- 0.4 GtC/yr, the land sink 2.9 +/- 1 GtC/yr, the budget imbalance -0.8 GtC/yr, and mean atmospheric CO2 reached 412.45 +/- 0.1 ppm.
  > For the year 2020, EFOS declined by 5.4 % relative to 2019, with fossil emissions at 9.5 ± 0.5 GtC yr−1 (9.3 ± 0.5 GtC yr−1 when the cement carbonation sink is included), and ELUC was 0.9 ± 0.7 GtC yr−1, for a total anthropogenic CO2 emission of 10.2 ± 0.8 GtC yr−1 (37.4 ± 2.9 GtCO2). Also, for 2020, GATM was 5.0 ± 0.2 GtC yr−1 (2.4 ± 0.1 ppm yr−1), SOCEAN was 3.0 ± 0.4 GtC yr−1, and SLAND was 2.9 ± 1 GtC yr−1, with a BIM of −0.8 GtC yr−1.
- **`C2`** [Abstract; Executive summary; Results Sec. 3.1.4; Table 6 (2021 projection) and Table 7] (Tables: Table 6, Table 7): Preliminary estimates suggest global fossil CO2 emissions rebounded by 4.8% (range 4.2% to 5.4%) in 2021 to 9.9 GtC/yr, returning to about the 2019 level of 10.0 +/- 0.5 GtC/yr.
  > Preliminary estimates based on data available in March 2022 suggest fossil CO2 emissions rebounded 4.8 % in 2021 (4.2 % to 5.4 %), bringing emissions to 9.9 GtC yr−1 (36.4 GtCO2 yr−1), back to about the same level as in 2019 (10.0 ± 0.5 GtC yr−1, 36.7 ± 1.8 GtCO2 yr−1).
- **`C3`** [Results Sec. 3.3 and Sec. 3.8.1; Table 8] (Tables: Table 8, Table 6): Cumulative anthropogenic CO2 emissions for 1850-2020 totalled 660 +/- 65 GtC (455 +/- 25 GtC fossil including cement carbonation and 200 +/- 65 GtC from land-use change), partitioned among the atmosphere (270 +/- 5 GtC; 41%), the ocean (170 +/- 35 GtC; 26%) and the land (195 +/- 45 GtC; 30%), leaving a cumulative budget imbalance of 25 GtC (4%) and making global land nearly neutral over 1850-2020 because the cumulative land sink almost equals cumulative land-use emissions.
  > Emissions during the period 1850–2020 amounted to 660 ± 65 GtC and were partitioned among the atmosphere (270 ± 5 GtC; 41 %), ocean (170 ± 35 GtC; 26 %), and the land (195 ± 45 GtC; 30 %). The cumulative land sink is almost equal to the cumulative land-use emissions (200 ± 65 GtC), making the global land nearly neutral over the whole 1850–2020 period.
- **`C4`** [Executive summary; Discussion Sec. 4 (Tracking progress towards mitigation targets)] (Tables: Table 6): Updating the IPCC AR6 remaining carbon budget for 2020 and estimated 2021 emissions, the remaining carbon budget from January 2022 for a 50% likelihood of limiting warming to 1.5, 1.7 and 2 degrees C is estimated at 120, 210 and 350 GtC respectively (420, 770, 1270 GtCO2), corresponding to about 11, 20 and 32 years at the 2021 level of total CO2 emissions; reaching net-zero CO2 emissions by 2050 entails cutting total anthropogenic CO2 emissions by about 0.4 GtC each year on average.
  > We update the remaining carbon budget assessed by the IPCC AR6 (Canadell et al., 2022), accounting for the 2020 and estimated 2021 emissions from fossil fuel combustion (EFOS) and land-use changes (ELUC). From January 2022, the remaining carbon (50 % likelihood) for limiting global warming to 1.5, 1.7, and 2 ◦C is estimated to amount to 120, 210, and 350 GtC (420, 770, 1270 GtCO2). These numbers include an uncertainty based on model spread (as in IPCC AR6), which is reflected through the percent likelihood of exceeding the given temperature threshold. These remaining amounts correspond respectively to about 11, 20, and 32 years from the beginning of 2022, at the 2021 level of total CO2 emissions. Reaching net-zero CO2 emissions by 2050 entails cutting total anthropogenic CO2 emissions by about 0.4 GtC (1.4 GtCO2) each year on average, comparable to the decrease during 2020.
- **`C5`** [Abstract; Results Sec. 3.5.2, Sec. 3.7 and Sec. 3.8.2; Discussion] (Tables: Table 5, Table 6, Table 9): Although the mean and trend of the global carbon budget components are consistently estimated over 1959-2020, discrepancies of up to 1 GtC/yr persist for annual to semi-decadal variability, with (1) persistent large uncertainty in land-use change emissions, (2) low agreement between methods on the land CO2 flux in the northern extra-tropics, and (3) a discrepancy between methods on the strength of the ocean sink over the last decade.
  > Overall, the mean and trend in the components of the global carbon budget are consistently estimated over the period 1959–2020, but discrepancies of up to 1 GtC yr−1 persist for the representation of annual to semi-decadal variability in CO2 fluxes. Comparison of estimates from multiple approaches and observations shows (1) a persistent large uncertainty in the estimate of land-use changes emissions, (2) a low agreement between the different methods on the magnitude of the land CO2 flux in the northern extra-tropics, and (3) a discrepancy between the different methods on the strength of the ocean sink over the last decade.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 8)

### [MEDIUM] Growing river carbon flow omitted from ocean and land models is larger than the river allowance in the error budget (`tkt_432f07dc5801`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The ocean sink is made comparable across methods by subtracting a constant pre-industrial river source of about 0.61 GtC/yr, with a 0.2 GtC/yr systematic allowance. Appendix D of the paper quantifies a human-caused increase in land-to-ocean carbon export of 1.0 +/- 0.5 GtC/yr since pre-industrial times and a combined storage increase of 0.65 +/- 0.35 GtC/yr, and states that this perturbation should affect the land and ocean sinks but is not represented in the models used. That omitted term is about three times the 0.2 GtC/yr river allowance and exceeds the paper's own 0.3 GtC/yr threshold for a major uncertainty source, so the stated ocean-sink uncertainty does not cover a known, quantified river effect that the paper itself invokes to explain why methods differ.

**Evidence Anchors:**
- **Location:** Section 2.4 (`text`)
> average of 0.45 ± 0.18 GtC yr−1 by Jacobson et al., 2007,
- **Location:** Section 2.4 (`text`)
> and 0.78 ± 0.41 GtC yr−1 by Resplandy et al., 2018), to satisfy our definition of SOCEAN (Hauck et al., 2020). The river
- **Location:** Appendix C3.3 (`appendix`)
> Fay et al., 2021), river flux adjustment (0.2 GtC yr−1, Jacobson et al., 2007; Resplandy et al., 2018), and f CO2
- **Location:** Section 2.7 (`text`)
> contribution of anthropogenic changes in river fluxes is conceptually included in Eq. (1) in SOCEAN and in SLAND, but
- **Location:** Section 2.7 (`text`)
> it is not represented in the process models used to quantify
- **Location:** Appendix D3 (`appendix`)
> 1.0 ±0.5 GtC yr−1 since pre-industrial times, mainly owing to enhanced carbon export from soils. Second, this exported anthropogenic carbon is partly respired through the
- **Location:** Appendix D3 (`appendix`)
> by Regnier et al. (2013) at 0.65 ± 0.35 GtC yr−1. The inclusion of LOAC-related anthropogenic CO2 fluxes should affect estimates of SLAND and SOCEAN in Eq. (1) but does not
- **Location:** Appendix D3 (`appendix`)
> perturbation of LOAC CO2 fluxes is, however, not included
- **Location:** Table 9 caption (Section 3.8) (`text`)
> a demonstrated effect of at least ±0.3 GtC yr−1.

**Math / Logic Trace:**

Pre-industrial river mean = (0.45+0.78)/2 = 0.615 GtC/yr; sigma of the mean if independent = 0.5*sqrt(0.18^2+0.41^2)=0.224 GtC/yr, consistent with the assigned 0.2 allowance for that constant term alone. Appendix D3 quantifies the anthropogenic change since pre-industrial times as export +1.0 +/- 0.5 GtC/yr (1.63 times the 0.615 pre-industrial mean) and storage +0.65 +/- 0.35 GtC/yr. Storage/existence allowance ratio = 0.65/0.2 = 3.25, and 0.65 > 0.3 (Table 9 major-source threshold). Export minus storage = 0.35 +/- sqrt(0.5^2+0.35^2)=0.61 GtC/yr. Section 2.7 and Appendix D3 state the perturbation belongs in SOCEAN/SLAND (Eq. 1) but is not represented in the GOBMs/DGVMs, so a quantified term larger than the river allowance is missing from both the central model sink and the +/-0.4 GtC/yr combined uncertainty, which contains only the 0.2 constant-adjustment term.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The ocean sink is made comparable across methods by subtracting a constant pre-industrial river source of about 0.61 GtC/yr, with a 0.2 GtC/yr systematic allowance. Appendix D of the paper quantifies a human-caused increase in land-to-ocean carbon export of 1.0 +/- 0.5 GtC/yr since pre-industrial times and a combined storage increase of 0.65 +/- 0.35 GtC/yr, and states that this perturbation should affect the land and ocean sinks but is not represented in the models used. That omitted term is about three times the 0.2 GtC/yr river allowance and exceeds the paper's own 0.3 GtC/yr threshold for a major uncertainty source, so the stated ocean-sink uncertainty does not cover a known, quantified river effect that the paper itself invokes to explain why methods differ.
  - **Anchor (Section 2.4, `text`):**
    > average of 0.45 ± 0.18 GtC yr−1 by Jacobson et al., 2007,
  - **Anchor (Section 2.4, `text`):**
    > and 0.78 ± 0.41 GtC yr−1 by Resplandy et al., 2018), to satisfy our definition of SOCEAN (Hauck et al., 2020). The river
  - **Anchor (Appendix C3.3, `appendix`):**
    > Fay et al., 2021), river flux adjustment (0.2 GtC yr−1, Jacobson et al., 2007; Resplandy et al., 2018), and f CO2
  - **Anchor (Section 2.7, `text`):**
    > contribution of anthropogenic changes in river fluxes is conceptually included in Eq. (1) in SOCEAN and in SLAND, but
  - **Anchor (Section 2.7, `text`):**
    > it is not represented in the process models used to quantify
  - **Anchor (Appendix D3, `appendix`):**
    > 1.0 ±0.5 GtC yr−1 since pre-industrial times, mainly owing to enhanced carbon export from soils. Second, this exported anthropogenic carbon is partly respired through the
  - **Anchor (Appendix D3, `appendix`):**
    > by Regnier et al. (2013) at 0.65 ± 0.35 GtC yr−1. The inclusion of LOAC-related anthropogenic CO2 fluxes should affect estimates of SLAND and SOCEAN in Eq. (1) but does not
  - **Anchor (Appendix D3, `appendix`):**
    > perturbation of LOAC CO2 fluxes is, however, not included
  - **Anchor (Table 9 caption (Section 3.8), `text`):**
    > a demonstrated effect of at least ±0.3 GtC yr−1.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. Appendix C3.3 assigns only 0.2 GtC/yr for the constant pre-industrial river-flux adjustment, while Section 2.7 and Appendix D3 state that the anthropogenic change in river/LOAC fluxes belongs conceptually in SOCEAN and SLAND (Eq. 1) but is not represented in the GOBMs/DGVMs, quantifying the export increase at 1.0 +/- 0.5 GtC/yr and the combined storage increase at 0.65 +/- 0.35 GtC/yr since pre-industrial times. The storage term is 3.25 times the 0.2 river allowance and exceeds the paper's own 0.3 GtC/yr threshold for a major uncertainty source in Table 9, and Section 3.7.3 itself cautions that the riverine term is substantial and separates the methods. No text shows this quantified perturbation incorporated into the +/-0.4 GtC/yr combined ocean-sink uncertainty; merely labelling it 'not included' in Appendix D does not quantify or incorporate it. The core claim stands, even though the exact land/ocean split of the storage term is uncertain.
  - **Anchor (Section 2.4, `text`):**
    > average of 0.45 ± 0.18 GtC yr−1 by Jacobson et al., 2007,
  - **Anchor (Section 2.4, `text`):**
    > and 0.78 ± 0.41 GtC yr−1 by Resplandy et al., 2018), to satisfy our definition of SOCEAN (Hauck et al., 2020). The river
  - **Anchor (Appendix C3.3, `appendix`):**
    > Fay et al., 2021), river flux adjustment (0.2 GtC yr−1, Jacobson et al., 2007; Resplandy et al., 2018), and f CO2
  - **Anchor (Section 2.7, `text`):**
    > contribution of anthropogenic changes in river fluxes is conceptually included in Eq. (1) in SOCEAN and in SLAND, but
  - **Anchor (Section 2.7, `text`):**
    > it is not represented in the process models used to quantify
  - **Anchor (Appendix D3, `appendix`):**
    > 1.0 ±0.5 GtC yr−1 since pre-industrial times, mainly owing to enhanced carbon export from soils. Second, this exported anthropogenic carbon is partly respired through the
  - **Anchor (Appendix D3, `appendix`):**
    > by Regnier et al. (2013) at 0.65 ± 0.35 GtC yr−1. The inclusion of LOAC-related anthropogenic CO2 fluxes should affect estimates of SLAND and SOCEAN in Eq. (1) but does not
  - **Anchor (Appendix D3, `appendix`):**
    > perturbation of LOAC CO2 fluxes is, however, not included
  - **Anchor (Table 9 caption (Section 3.8), `text`):**
    > a demonstrated effect of at least ±0.3 GtC yr−1.

### [LOW] Appendix Table A2 ocean areas for two models are impossible as printed (`tkt_fb50ef4648f0`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Table A2, the CNRM model is listed with a total ocean area of 3.6270E+14 km2, one million times the 3.6270E+08 km2 listed for a model using the same ocean grid and about a million times the 361.9 million km2 ocean area given in the text; its regional values are likewise on the square-metre scale while the column is labelled km2. For PlankTOM12, the southern-band ocean area is listed as 187.66 million km2, which exceeds the entire Earth surface south of 30 degrees S (about 127.5 million km2), while its tropical area is only 110.51 million km2: the two values appear swapped relative to the other models, which list roughly 190 million km2 in the tropics and 108 million km2 in the south. These are metadata errors in the table and do not by themselves change the ensemble fluxes, which are computed on each model's own grid.

**Evidence Anchors:**
- **Location:** Table A2 (`table`)
> 3.6270E+14 | 6.3971E+13 | 1.9025E+14 | 1.0848E+14
- **Location:** Table A2 (`table`)
> | NEMO-PISCES (IPSL) | 1◦longitude, 0.3 to 1◦latitude | 75 levels, 1 m at the surface | 3.6270E+08 |
- **Location:** Table A2 (`table`)
> Ocean area on native 1.1051E+08 grid (km2) – tropics
- **Location:** Table A2 (`table`)
> Ocean area on native 1.8766E+08 grid (km2) – south
- **Location:** Appendix C3.1 (`appendix`)
> (361.9×106 km2) from ETOPO1
- **Location:** Figure 12 caption (Section 3.7.4) (`text`)
> south (<30◦S)

**Math / Logic Trace:**

CNRM total as printed = 3.6270e14 km2. Ratio to ETOPO ocean area 361.9e6 km2 = 1,002,211; ratio to the IPSL total 3.6270e8 for the same grid family = 1,000,000 exactly, the km2-to-m2 factor, and CNRM's three regional values sum to its total (6.3971e13+1.9025e14+1.0848e14=3.6270e14), confirming a unit mix-up rather than a different quantity. PlankTOM12 regional values sum to its total (360.8 million km2) but allocate 187.66 million km2 to south of 30S. Total Earth surface south of 30S = 2*pi*6371^2*|sin(-30)-sin(-90)| = 127.5 million km2, so the listed ocean area there is 1.47 times the entire surface (land plus ocean) of that band, which is impossible. Other GOBMs in the same table list tropics 190.3-192.5 million km2 and south 107.7-109.9 million km2, matching PlankTOM12's two values with labels swapped.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Table A2, the CNRM model is listed with a total ocean area of 3.6270E+14 km2, one million times the 3.6270E+08 km2 listed for a model using the same ocean grid and about a million times the 361.9 million km2 ocean area given in the text; its regional values are likewise on the square-metre scale while the column is labelled km2. For PlankTOM12, the southern-band ocean area is listed as 187.66 million km2, which exceeds the entire Earth surface south of 30 degrees S (about 127.5 million km2), while its tropical area is only 110.51 million km2: the two values appear swapped relative to the other models, which list roughly 190 million km2 in the tropics and 108 million km2 in the south. These are metadata errors in the table and do not by themselves change the ensemble fluxes, which are computed on each model's own grid.
  - **Anchor (Table A2, `table`):**
    > 3.6270E+14 | 6.3971E+13 | 1.9025E+14 | 1.0848E+14
  - **Anchor (Table A2, `table`):**
    > | NEMO-PISCES (IPSL) | 1◦longitude, 0.3 to 1◦latitude | 75 levels, 1 m at the surface | 3.6270E+08 |
  - **Anchor (Table A2, `table`):**
    > Ocean area on native 1.1051E+08 grid (km2) – tropics
  - **Anchor (Table A2, `table`):**
    > Ocean area on native 1.8766E+08 grid (km2) – south
  - **Anchor (Appendix C3.1, `appendix`):**
    > (361.9×106 km2) from ETOPO1
  - **Anchor (Figure 12 caption (Section 3.7.4), `text`):**
    > south (<30◦S)
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified as a minor metadata error with no defence in the text. Table A2 lists CNRM total ocean area as 3.6270E+14 in a column whose other entries are ~3.6E+08 km2 (e.g. IPSL on the same grid family at 3.6270E+08) and whose text value is 361.9x10^6 km2, an exact 10^6 (m2/km2) factor; its regional values sum on the square-metre scale. For PlankTOM12 the southern-band area is listed as 1.8766E+08 km2, exceeding the entire Earth surface south of 30S (~127.5 million km2), while its tropical area is only 1.1051E+08 km2, the reverse of the ~190 million km2 tropics / ~108 million km2 south pattern of MPIOM-HAMOCC6, MICOM-HAMOCC and CNRM (rescaled). The two PlankTOM values are evidently swapped. As the ticket concedes, this does not by itself change ensemble fluxes computed on native grids.
  - **Anchor (Table A2, `table`):**
    > 3.6270E+14 | 6.3971E+13 | 1.9025E+14 | 1.0848E+14
  - **Anchor (Table A2, `table`):**
    > | NEMO-PISCES (IPSL) | 1◦longitude, 0.3 to 1◦latitude | 75 levels, 1 m at the surface | 3.6270E+08 |
  - **Anchor (Table A2, `table`):**
    > Ocean area on native 1.1051E+08 grid (km2) – tropics
  - **Anchor (Table A2, `table`):**
    > Ocean area on native 1.8766E+08 grid (km2) – south
  - **Anchor (Appendix C3.1, `appendix`):**
    > (361.9×106 km2) from ETOPO1
  - **Anchor (Figure 12 caption (Section 3.7.4), `text`):**
    > south (<30◦S)

### [LOW] Figure 8 long-term ocean share (24%) contradicts text (~25%) and cumulative totals (25.3%) (`tkt_4f47de51bbe6`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Figure 8's caption lists long-term shares of 44% (air), 28% (land) and 24% (ocean) for 1959-2020, summing to only 96%. The accompanying text says the ocean share is around 25% on average, and the cumulative 1960-2020 totals in Table 8 (ocean 115 GtC out of total emissions 455 GtC, with a zero cumulative budget imbalance) give 25.3% for the ocean and shares summing to 100%. Averaging the decadal Table 6 ratios instead gives 24.9% for the ocean. No averaging or denominator definition in the paper reconciles the caption's 24% with these values, so readers are left with inconsistent headline fractions, although the qualitative conclusion that the ocean removes roughly a quarter of emissions is unchanged.

**Evidence Anchors:**
- **Location:** Figure 8 caption (Section 3.5.2) (`text`)
> long-term average of the airborne (44 %), land-borne (28 %), and
- **Location:** Figure 8 caption (Section 3.5.2) (`text`)
> ocean-borne (24 %) fractions during 1959–2020.
- **Location:** Section 3.5.2 (`text`)
> around 25 % on average (Fig. 8). Variations around this mean
- **Location:** Table 8 (`table`)
> | Total emissions | 690 ± 80 | 595 ± 65 | 660 ± 65 | 455 ± 45 | 670 ± 65 |
- **Location:** Table 8 (`table`)
> | Ocean sink (SOCEAN) | 180 ± 35 | 150 ± 30 | 170 ± 35 | 115 ± 25 | 170 ± 35 |
- **Location:** Table 8 (`table`)
> | Growth rate in atmospheric CO2 (GATM) | 290 ± 5 | 235 ± 5 | 270 ± 5 | 205 ± 5 | 275 ± 5 |
- **Location:** Table 8 (`table`)
> | Terrestrial sink (SLAND) | 215 ± 50 | 180 ± 40 | 195 ± 45 | 135 ± 25 | 200 ± 45 |

**Math / Logic Trace:**

Cumulative 1960-2020 (Table 8, fourth data column): ocean 115 / total emissions 455 = 25.27%; air 205/455 = 45.05%; land 135/455 = 29.67%; sum = 100.00% (205+115+135=455, cumulative imbalance 0). Mean of the six decadal Table 6 ocean ratios (1.1/4.6, 1.3/5.9, 1.8/6.7, 2.0/7.7, 2.2/9.0, 2.8/10.6) = 24.94%, and similarly air 44.66% and land 29.14% (decadal-ratio sum 98.75%, the remainder being the mean decadal budget imbalance). The Figure 8 caption values 44/28/24 sum to 96% and sit 0.7-1.3 percentage points below both the cumulative and decadal-ratio calculations for every component, and the ocean caption value contradicts the Section 3.5.2 text value of around 25% with no stated definition change.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Figure 8's caption lists long-term shares of 44% (air), 28% (land) and 24% (ocean) for 1959-2020, summing to only 96%. The accompanying text says the ocean share is around 25% on average, and the cumulative 1960-2020 totals in Table 8 (ocean 115 GtC out of total emissions 455 GtC, with a zero cumulative budget imbalance) give 25.3% for the ocean and shares summing to 100%. Averaging the decadal Table 6 ratios instead gives 24.9% for the ocean. No averaging or denominator definition in the paper reconciles the caption's 24% with these values, so readers are left with inconsistent headline fractions, although the qualitative conclusion that the ocean removes roughly a quarter of emissions is unchanged.
  - **Anchor (Figure 8 caption (Section 3.5.2), `text`):**
    > long-term average of the airborne (44 %), land-borne (28 %), and
  - **Anchor (Figure 8 caption (Section 3.5.2), `text`):**
    > ocean-borne (24 %) fractions during 1959–2020.
  - **Anchor (Section 3.5.2, `text`):**
    > around 25 % on average (Fig. 8). Variations around this mean
  - **Anchor (Table 8, `table`):**
    > | Total emissions | 690 ± 80 | 595 ± 65 | 660 ± 65 | 455 ± 45 | 670 ± 65 |
  - **Anchor (Table 8, `table`):**
    > | Ocean sink (SOCEAN) | 180 ± 35 | 150 ± 30 | 170 ± 35 | 115 ± 25 | 170 ± 35 |
  - **Anchor (Table 8, `table`):**
    > | Growth rate in atmospheric CO2 (GATM) | 290 ± 5 | 235 ± 5 | 270 ± 5 | 205 ± 5 | 275 ± 5 |
  - **Anchor (Table 8, `table`):**
    > | Terrestrial sink (SLAND) | 215 ± 50 | 180 ± 40 | 195 ± 45 | 135 ± 25 | 200 ± 45 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified as a minor internal inconsistency. Figure 8's caption gives long-term shares of 44% (airborne), 28% (land-borne) and 24% (ocean-borne) for 1959-2020, summing to 96%, while the adjacent text refers to the same figure as 'around 25%' for the ocean. The cumulative 1960-2020 totals in Table 8 (ocean 115 GtC / total emissions 455 GtC, with zero cumulative imbalance) give 25.3% ocean, 45.0% air and 29.7% land, and averaging the decadal Table 6 ratios gives 24.9% ocean, 44.7% air and 29.1% land. The caption values sit systematically about 1 percentage point below both the cumulative and decadal-mean calculations for every component, and no averaging or denominator definition stated in the paper reconciles them. The qualitative conclusion that the ocean removes roughly a quarter of emissions is unchanged, so the impact is minor.
  - **Anchor (Figure 8 caption (Section 3.5.2), `text`):**
    > long-term average of the airborne (44 %), land-borne (28 %), and
  - **Anchor (Figure 8 caption (Section 3.5.2), `text`):**
    > ocean-borne (24 %) fractions during 1959–2020.
  - **Anchor (Section 3.5.2, `text`):**
    > around 25 % on average (Fig. 8). Variations around this mean
  - **Anchor (Table 8, `table`):**
    > | Total emissions | 690 ± 80 | 595 ± 65 | 660 ± 65 | 455 ± 45 | 670 ± 65 |
  - **Anchor (Table 8, `table`):**
    > | Ocean sink (SOCEAN) | 180 ± 35 | 150 ± 30 | 170 ± 35 | 115 ± 25 | 170 ± 35 |
  - **Anchor (Table 8, `table`):**
    > | Growth rate in atmospheric CO2 (GATM) | 290 ± 5 | 235 ± 5 | 270 ± 5 | 205 ± 5 | 275 ± 5 |
  - **Anchor (Table 8, `table`):**
    > | Terrestrial sink (SLAND) | 215 ± 50 | 180 ± 40 | 195 ± 45 | 135 ± 25 | 200 ± 45 |

### [LOW] Climate-effect formula for the land sink subtracts the control twice (`tkt_0bf4b74cc573`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Appendix C4 defines a control run (S0), a run with rising carbon dioxide and nitrogen only (S1), and a run with carbon dioxide, nitrogen and climate change (S2). The climate contribution is the extra change in S2 beyond S1, namely S2 minus S1. The appendix instead prints the climate contribution as S2 minus S1 minus S0. With the printed carbon-dioxide term (S1 minus S0), the two parts sum to S2 minus twice S0, not to the total land-sink anomaly S2 minus S0. The total land sink itself, taken from S2, is not changed by this, but the split between carbon-dioxide fertilisation and climate shown for the land sink is misstated as written, including the Section 3.6.2 statement that climate reduces the sink by about 0.45 GtC per year. The paper requires only a steady control after spin-up, not a control flux of exactly zero, so the extra term cannot be dropped as an identity.

**Evidence Anchors:**
- **Location:** Appendix C4, DGVM simulations (`appendix`, file `parsed/paper.md`)
> further separate SLAND into contributions from CO2 (= S1 −
- **Location:** Appendix C4, DGVM simulations (`appendix`, file `parsed/paper.md`)
> S0) and climate (= S2 −S1 −S0).
- **Location:** Appendix C4, DGVM simulations (`appendix`, file `parsed/paper.md`)
> (S1) differs from S0 by applying historical changes in atmospheric CO2 concentration and N inputs. Simulation 2 (S2)
- **Location:** Appendix C4, DGVM simulations (`appendix`, file `parsed/paper.md`)
> S2 is used to estimate the land sink component of the

**Math / Logic Trace:**

Let total anomaly T = S2 - S0. Printed CO2 term = S1 - S0. Printed climate term = S2 - S1 - S0. Printed sum = S2 - 2*S0 = T - S0, so it falls short of the total by exactly S0. The correct climate increment is S2 - S1, and correct climate minus printed climate = S0. The script verifies this symbolically and illustrates it with a non-zero control (S0 = 0.20) together with the paper totals (land sink 3.1 GtC/yr and climate effect -0.45 GtC/yr from Section 3.6.2): correct parts 3.55 and -0.45 sum to 3.10, printed parts sum to 2.90.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Appendix C4 defines a control run (S0), a run with rising carbon dioxide and nitrogen only (S1), and a run with carbon dioxide, nitrogen and climate change (S2). The climate contribution is the extra change in S2 beyond S1, namely S2 minus S1. The appendix instead prints the climate contribution as S2 minus S1 minus S0. With the printed carbon-dioxide term (S1 minus S0), the two parts sum to S2 minus twice S0, not to the total land-sink anomaly S2 minus S0. The total land sink itself, taken from S2, is not changed by this, but the split between carbon-dioxide fertilisation and climate shown for the land sink is misstated as written, including the Section 3.6.2 statement that climate reduces the sink by about 0.45 GtC per year. The paper requires only a steady control after spin-up, not a control flux of exactly zero, so the extra term cannot be dropped as an identity.
  - **Anchor (Appendix C4, DGVM simulations, `appendix`, `parsed/paper.md`):**
    > further separate SLAND into contributions from CO2 (= S1 −
  - **Anchor (Appendix C4, DGVM simulations, `appendix`, `parsed/paper.md`):**
    > S0) and climate (= S2 −S1 −S0).
  - **Anchor (Appendix C4, DGVM simulations, `appendix`, `parsed/paper.md`):**
    > (S1) differs from S0 by applying historical changes in atmospheric CO2 concentration and N inputs. Simulation 2 (S2)
  - **Anchor (Appendix C4, DGVM simulations, `appendix`, `parsed/paper.md`):**
    > S2 is used to estimate the land sink component of the
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** CONFIRMED as written (minor). Appendix C4 defines S0 as the control, S1 as S0 plus historical CO2/N changes, and S2 as S1 plus climate change, with S2 used for SLAND. The printed CO2 term is S1-S0 and the printed climate term is S2-S1-S0; their sum is S2-2*S0, which falls short of the total anomaly S2-S0 by exactly S0, whereas the correct climate increment is S2-S1. I checked the surrounding appendix and Section 2.5/3.6.2 context: the paper requires only a steady state after spin-up as a model-screening criterion, never a control flux of exactly zero, and gives no alternative definition that would remove the extra -S0. The total SLAND from S2 is unaffected, so this is a genuine but minor formula/attribution misstatement, including for the stated -0.45 GtC/yr climate effect.
  - **Anchor (Appendix C4, DGVM simulations, `appendix`, `parsed/paper.md`):**
    > further separate SLAND into contributions from CO2 (= S1 −
  - **Anchor (Appendix C4, DGVM simulations, `appendix`, `parsed/paper.md`):**
    > S0) and climate (= S2 −S1 −S0).
  - **Anchor (Appendix C4, DGVM simulations, `appendix`, `parsed/paper.md`):**
    > (S1) differs from S0 by applying historical changes in atmospheric CO2 concentration and N inputs. Simulation 2 (S2)
  - **Anchor (Appendix C4, DGVM simulations, `appendix`, `parsed/paper.md`):**
    > S2 is used to estimate the land sink component of the

### [LOW] Two inversions share one transport model although the text says each uses a different one (`tkt_ac95561968ba`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `code_table_mismatch`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Appendix C5 states that each inversion system uses a different transport model, and notes that the transport model drives differences in the latitudinal flux split. Table A4 lists six systems but only five distinct transport models: the UoE system and CMS-Flux are both listed as GEOS-CHEM. The six-way spread used for the north, tropics and south comparisons therefore contains one duplicated transport choice, so those two systems are less independent in transport than the text implies. The paper elsewhere notes shared prior fluxes and reports the inversion range rather than a mean, so the headline budget values are unchanged; this is a localized misstatement about independence.

**Evidence Anchors:**
- **Location:** Appendix C5, Methodology atmospheric inversions (`appendix`, file `parsed/paper.md`)
> Each system uses a different transport model, which was demonstrated to be a driving factor
- **Location:** Table A4, inversion setups (`table`, file `parsed/paper.md`)
> |  | CarbonTracker | Jena CarboScope | Copernicus | UoE | CMS-Flux | NISMON-CO2 |
- **Location:** Table A4, inversion setups (`table`, file `parsed/paper.md`)
> | Transport model | TM5 | TM3 | LMDZ v6 | GEOS-CHEM | GEOS-CHEM | NICAM-TM |

**Math / Logic Trace:**

Table A4 transport-model row, in column order CarbonTracker Europe, Jena CarboScope, Copernicus Atmosphere, UoE, CMS-Flux, NISMON-CO2, is TM5, TM3, LMDZ v6, GEOS-CHEM, GEOS-CHEM, NICAM-TM. That is 5 distinct models for 6 systems, with GEOS-CHEM appearing twice, contradicting the Appendix C5 statement that each system uses a different transport model. The script counts the hardcoded Table A4 entries directly.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Appendix C5 states that each inversion system uses a different transport model, and notes that the transport model drives differences in the latitudinal flux split. Table A4 lists six systems but only five distinct transport models: the UoE system and CMS-Flux are both listed as GEOS-CHEM. The six-way spread used for the north, tropics and south comparisons therefore contains one duplicated transport choice, so those two systems are less independent in transport than the text implies. The paper elsewhere notes shared prior fluxes and reports the inversion range rather than a mean, so the headline budget values are unchanged; this is a localized misstatement about independence.
  - **Anchor (Appendix C5, Methodology atmospheric inversions, `appendix`, `parsed/paper.md`):**
    > Each system uses a different transport model, which was demonstrated to be a driving factor
  - **Anchor (Table A4, inversion setups, `table`, `parsed/paper.md`):**
    > |  | CarbonTracker | Jena CarboScope | Copernicus | UoE | CMS-Flux | NISMON-CO2 |
  - **Anchor (Table A4, inversion setups, `table`, `parsed/paper.md`):**
    > | Transport model | TM5 | TM3 | LMDZ v6 | GEOS-CHEM | GEOS-CHEM | NICAM-TM |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** CONFIRMED (minor). Appendix C5 states each inversion system uses a different transport model and that transport drives latitudinal-band differences. Table A4 lists six systems (CarbonTracker, Jena CarboScope, Copernicus, UoE, CMS-Flux, NISMON-CO2) with transport models TM5, TM3, LMDZ v6, GEOS-CHEM, GEOS-CHEM, NICAM-TM: five distinct models for six systems, with GEOS-CHEM duplicated for UoE and CMS-Flux. Section 2.6 more cautiously says only a variety of transport models, and the paper notes other shared inputs/priors and uses ranges, so headline fluxes are unchanged; but the Appendix C5 sentence as written is contradicted by the paper's own Table A4. No footnote distinguishes two different GEOS-CHEM transport models.
  - **Anchor (Appendix C5, Methodology atmospheric inversions, `appendix`, `parsed/paper.md`):**
    > Each system uses a different transport model, which was demonstrated to be a driving factor
  - **Anchor (Table A4, inversion setups, `table`, `parsed/paper.md`):**
    > |  | CarbonTracker | Jena CarboScope | Copernicus | UoE | CMS-Flux | NISMON-CO2 |
  - **Anchor (Table A4, inversion setups, `table`, `parsed/paper.md`):**
    > | Transport model | TM5 | TM3 | LMDZ v6 | GEOS-CHEM | GEOS-CHEM | NICAM-TM |

### [LOW] Text and Table 5 disagree on the uncertainty of the budget-constraint land flux (`tkt_a55c19e4f494`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Section 3.7.2 the budget constraint for total atmosphere-to-land flux over 2011-2020 is quoted as 1.7 plus or minus 0.8 GtC per year, citing Table 5. Table 5 itself gives the same budget-constraint quantity as 1.7 plus or minus 0.6 GtC per year. Combining the Table 6 uncertainties for fossil emissions (9.5 plus or minus 0.5), atmospheric growth (5.1 plus or minus 0.02) and the ocean sink (2.8 plus or minus 0.4) in quadrature gives 0.64, which rounds to the table value 0.6, not 0.8. The central value and the conclusion that the estimates agree are unchanged, and the text value is the more conservative one, so this is a localized reporting inconsistency.

**Evidence Anchors:**
- **Location:** Section 3.7.2, Total atmosphere-to-land fluxes (`text`, file `parsed/paper.md`)
> constraint (EFOS −GATM −SOCEAN, 1.7 ± 0.8 GtC yr−1 Table 5)
- **Location:** Table 5, Budget constraint row, 2011-2020 column (`table`, file `parsed/paper.md`)
> | Budget constraint (2a-1a) | 0.2 ± 0.4 | 0.6 ± 0.5 | 0.3 ± 0.5 1.2 ± 0.5 | 1.5 ± 0.6 | 1.7 ± 0.6 | 1.3 ± 0.6 |
- **Location:** Table 6, Fossil CO2 emissions row, 2011-2020 column (`table`, file `parsed/paper.md`)
> Fossil CO2 emissions (EFOS)∗ | 3.0 ± 0.2 | 4.7 ± 0.2 | 5.5 ± 0.3 | 6.3 ± 0.3 7.7 ± 0.4 | 9.5 ± 0.5 | 9.3 ± 0.5 | 9.9 ± 0.5 |
- **Location:** Table 6, Atmospheric growth row, 2011-2020 column (`table`, file `parsed/paper.md`)
> | Growth rate in atmospheric CO2 (GATM) | 1.7 ± 0.07 | 2.8 ± 0.07 | 3.4 ± 0.02 | 3.1 ± 0.02 4.0 ± 0.02 | 5.1 ± 0.02 | 5.0 ± 0.2 | 5.3 ± 0.1 |
- **Location:** Table 6, Ocean sink row, 2011-2020 column (`table`, file `parsed/paper.md`)
> | Ocean sink (SOCEAN) | 1.1 ± 0.4 | 1.3 ± 0.4 | 1.8 ± 0.4 | 2.0 ± 0.4 2.2 ± 0.4 | 2.8 ± 0.4 | 3.0 ± 0.4 | 2.9 ± 0.4 |

**Math / Logic Trace:**

Budget constraint = EFOS - GATM - SOCEAN for 2011-2020. From Table 6: 9.5 - 5.1 - 2.8 = 1.6 from rounded inputs (Table 5 reports 1.7 from unrounded inputs, consistent within rounding). Uncertainty by quadrature: sqrt(0.5^2 + 0.02^2 + 0.4^2) = sqrt(0.4104) = 0.641, rounding to 0.6 as in Table 5. The Section 3.7.2 text value 0.8 is 0.159 above the quadrature result and does not match the cited table.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Section 3.7.2 the budget constraint for total atmosphere-to-land flux over 2011-2020 is quoted as 1.7 plus or minus 0.8 GtC per year, citing Table 5. Table 5 itself gives the same budget-constraint quantity as 1.7 plus or minus 0.6 GtC per year. Combining the Table 6 uncertainties for fossil emissions (9.5 plus or minus 0.5), atmospheric growth (5.1 plus or minus 0.02) and the ocean sink (2.8 plus or minus 0.4) in quadrature gives 0.64, which rounds to the table value 0.6, not 0.8. The central value and the conclusion that the estimates agree are unchanged, and the text value is the more conservative one, so this is a localized reporting inconsistency.
  - **Anchor (Section 3.7.2, Total atmosphere-to-land fluxes, `text`, `parsed/paper.md`):**
    > constraint (EFOS −GATM −SOCEAN, 1.7 ± 0.8 GtC yr−1 Table 5)
  - **Anchor (Table 5, Budget constraint row, 2011-2020 column, `table`, `parsed/paper.md`):**
    > | Budget constraint (2a-1a) | 0.2 ± 0.4 | 0.6 ± 0.5 | 0.3 ± 0.5 1.2 ± 0.5 | 1.5 ± 0.6 | 1.7 ± 0.6 | 1.3 ± 0.6 |
  - **Anchor (Table 6, Fossil CO2 emissions row, 2011-2020 column, `table`, `parsed/paper.md`):**
    > Fossil CO2 emissions (EFOS)∗ | 3.0 ± 0.2 | 4.7 ± 0.2 | 5.5 ± 0.3 | 6.3 ± 0.3 7.7 ± 0.4 | 9.5 ± 0.5 | 9.3 ± 0.5 | 9.9 ± 0.5 |
  - **Anchor (Table 6, Atmospheric growth row, 2011-2020 column, `table`, `parsed/paper.md`):**
    > | Growth rate in atmospheric CO2 (GATM) | 1.7 ± 0.07 | 2.8 ± 0.07 | 3.4 ± 0.02 | 3.1 ± 0.02 4.0 ± 0.02 | 5.1 ± 0.02 | 5.0 ± 0.2 | 5.3 ± 0.1 |
  - **Anchor (Table 6, Ocean sink row, 2011-2020 column, `table`, `parsed/paper.md`):**
    > | Ocean sink (SOCEAN) | 1.1 ± 0.4 | 1.3 ± 0.4 | 1.8 ± 0.4 | 2.0 ± 0.4 2.2 ± 0.4 | 2.8 ± 0.4 | 3.0 ± 0.4 | 2.9 ± 0.4 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** CONFIRMED (minor reporting inconsistency). Section 3.7.2 quotes the 2011-2020 budget constraint EFOS-GATM-SOCEAN as 1.7 +/- 0.8 GtC/yr citing Table 5, while Table 5 gives the same 2011-2020 budget-constraint quantity as 1.7 +/- 0.6. Quadrature from Table 6 (EFOS 9.5 +/- 0.5, GATM 5.1 +/- 0.02, SOCEAN 2.8 +/- 0.4) is sqrt(0.25+0.0004+0.16)=0.641, rounding to the table's 0.6, not 0.8. No defining footnote in Table 5/6 or Section 3.7.2 explains a different 0.8 propagation for the cited quantity. Central value and agreement conclusion are unchanged, and 0.8 is conservative, so impact is minor.
  - **Anchor (Section 3.7.2, Total atmosphere-to-land fluxes, `text`, `parsed/paper.md`):**
    > constraint (EFOS −GATM −SOCEAN, 1.7 ± 0.8 GtC yr−1 Table 5)
  - **Anchor (Table 5, Budget constraint row, 2011-2020 column, `table`, `parsed/paper.md`):**
    > | Budget constraint (2a-1a) | 0.2 ± 0.4 | 0.6 ± 0.5 | 0.3 ± 0.5 1.2 ± 0.5 | 1.5 ± 0.6 | 1.7 ± 0.6 | 1.3 ± 0.6 |
  - **Anchor (Table 6, Fossil CO2 emissions row, 2011-2020 column, `table`, `parsed/paper.md`):**
    > Fossil CO2 emissions (EFOS)∗ | 3.0 ± 0.2 | 4.7 ± 0.2 | 5.5 ± 0.3 | 6.3 ± 0.3 7.7 ± 0.4 | 9.5 ± 0.5 | 9.3 ± 0.5 | 9.9 ± 0.5 |
  - **Anchor (Table 6, Atmospheric growth row, 2011-2020 column, `table`, `parsed/paper.md`):**
    > | Growth rate in atmospheric CO2 (GATM) | 1.7 ± 0.07 | 2.8 ± 0.07 | 3.4 ± 0.02 | 3.1 ± 0.02 4.0 ± 0.02 | 5.1 ± 0.02 | 5.0 ± 0.2 | 5.3 ± 0.1 |
  - **Anchor (Table 6, Ocean sink row, 2011-2020 column, `table`, `parsed/paper.md`):**
    > | Ocean sink (SOCEAN) | 1.1 ± 0.4 | 1.3 ± 0.4 | 1.8 ± 0.4 | 2.0 ± 0.4 2.2 ± 0.4 | 2.8 ± 0.4 | 3.0 ± 0.4 | 2.9 ± 0.4 |

### [LOW] Wrong decade label for the 3.1 GtC per year land sink in Section 3.6.2 (`tkt_938083287b5a`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.6.2 describes the land sink rising to 3.1 plus or minus 0.6 GtC per year during 2010-2019. The same value, 3.1 plus or minus 0.6, is labelled 2011-2020 in Table 6, in Table 5, and in the executive summary sentence giving the land sink during the 2011-2020 decade. The number itself matches the 2011-2020 table column, so the value is right and only the period label in Section 3.6.2 (repeated in the next sentence) is shifted by one year. Readers comparing the text with the tables are given two different periods for one decadal mean.

**Evidence Anchors:**
- **Location:** Section 3.6.2, Recent period 1960-2020 (`text`, file `parsed/paper.md`)
> in the 1960s to 3.1 ± 0.6 GtC yr−1 during 2010–2019, with
- **Location:** Executive summary, land CO2 sink paragraph (`text`, file `parsed/paper.md`)
> sink was 3.1 ± 0.6 GtC yr−1 during the 2011–2020 decade
- **Location:** Table 6, Terrestrial sink row, 2011-2020 column (`table`, file `parsed/paper.md`)
> | Terrestrial sink (SLAND) | 1.2 ± 0.5 | 2.0 ± 0.5 | 1.8 ± 0.5 | 2.3 ± 0.4 2.6 ± 0.5 | 3.1 ± 0.6 | 2.9 ± 1.0 | 3.3 ± 1.0 |

**Math / Logic Trace:**

Section 3.6.2 assigns (3.1, 0.6) to 2010-2019. Table 6 and the executive summary assign the identical (3.1, 0.6) to 2011-2020. Start years differ by 1 (2011-2010) and end years differ by 1 (2020-2019), while value and uncertainty are identical. The script prints both assignments from the hardcoded paper values.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.6.2 describes the land sink rising to 3.1 plus or minus 0.6 GtC per year during 2010-2019. The same value, 3.1 plus or minus 0.6, is labelled 2011-2020 in Table 6, in Table 5, and in the executive summary sentence giving the land sink during the 2011-2020 decade. The number itself matches the 2011-2020 table column, so the value is right and only the period label in Section 3.6.2 (repeated in the next sentence) is shifted by one year. Readers comparing the text with the tables are given two different periods for one decadal mean.
  - **Anchor (Section 3.6.2, Recent period 1960-2020, `text`, `parsed/paper.md`):**
    > in the 1960s to 3.1 ± 0.6 GtC yr−1 during 2010–2019, with
  - **Anchor (Executive summary, land CO2 sink paragraph, `text`, `parsed/paper.md`):**
    > sink was 3.1 ± 0.6 GtC yr−1 during the 2011–2020 decade
  - **Anchor (Table 6, Terrestrial sink row, 2011-2020 column, `table`, `parsed/paper.md`):**
    > | Terrestrial sink (SLAND) | 1.2 ± 0.5 | 2.0 ± 0.5 | 1.8 ± 0.5 | 2.3 ± 0.4 2.6 ± 0.5 | 3.1 ± 0.6 | 2.9 ± 1.0 | 3.3 ± 1.0 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** CONFIRMED (minor label inconsistency). Section 3.6.2 assigns 3.1 +/- 0.6 GtC/yr to 2010-2019 (repeated in the next sentence), while the executive summary and Table 6 assign the identical 3.1 +/- 0.6 to the 2011-2020 decade/column, and Table 5 also uses 2011-2020 for 3.1 +/- 0.6. Every other decadal statement in the land-sink and partitioning sections uses 2011-2020, and the paper presents no separate 2010-2019 estimate that would justify two period labels for one value. The decadal value itself is unchanged; only the Section 3.6.2 period label is shifted by one year.
  - **Anchor (Section 3.6.2, Recent period 1960-2020, `text`, `parsed/paper.md`):**
    > in the 1960s to 3.1 ± 0.6 GtC yr−1 during 2010–2019, with
  - **Anchor (Executive summary, land CO2 sink paragraph, `text`, `parsed/paper.md`):**
    > sink was 3.1 ± 0.6 GtC yr−1 during the 2011–2020 decade
  - **Anchor (Table 6, Terrestrial sink row, 2011-2020 column, `table`, `parsed/paper.md`):**
    > | Terrestrial sink (SLAND) | 1.2 ± 0.5 | 2.0 ± 0.5 | 1.8 ± 0.5 | 2.3 ± 0.4 2.6 ± 0.5 | 3.1 ± 0.6 | 2.9 ± 1.0 | 3.3 ± 1.0 |

### [LOW] 2020 land-sink difference described as significant despite overlapping uncertainties (`tkt_6a8dbd355a87`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.6.3 calls the 2020 vegetation-model land sink of 2.9 plus or minus 1.0 GtC per year significantly larger than the budget-residual estimate of 2.1 plus or minus 0.9 GtC per year. The difference is 0.8 GtC per year, smaller than either uncertainty alone and much smaller than their combined uncertainty of about 1.35 GtC per year for two independent estimates. The one-standard-deviation ranges overlap from 1.9 to 3.0 GtC per year. So the 2020 gap is well within the stated uncertainties, as the appendix itself notes for residual versus model estimates in general, and describing it as significant overstates the disagreement for that single year. The headline 2020 land-sink estimate is unchanged.

**Evidence Anchors:**
- **Location:** Section 3.6.3, Final year 2020 (`text`, file `parsed/paper.md`)
> The terrestrial CO2 sink from the DGVM ensemble was
- **Location:** Section 3.6.3, Final year 2020 (`text`, file `parsed/paper.md`)
> DGVM estimate for 2020 is significantly larger than the
- **Location:** Section 3.6.3, Final year 2020 (`text`, file `parsed/paper.md`)
> 2.1 ± 0.9 GtC yr−1 estimate from the residual sink from the
- **Location:** Table 5, Residual sink row, 2020 column (`table`, file `parsed/paper.md`)
> | Residual sink from global budget (EFOS + ELUC− | 1.8 ± 0.8 | 1.9 ± 0.8 | 1.6 ± 0.9 2.5 ± 0.9 | 2.7 ± 0.9 | 2.8 ± 0.9 | 2.1 ± 0.9 |
- **Location:** Table 6, Terrestrial sink row, 2020 column (`table`, file `parsed/paper.md`)
> | Terrestrial sink (SLAND) | 1.2 ± 0.5 | 2.0 ± 0.5 | 1.8 ± 0.5 | 2.3 ± 0.4 2.6 ± 0.5 | 3.1 ± 0.6 | 2.9 ± 1.0 | 3.3 ± 1.0 |

**Math / Logic Trace:**

Difference = 2.9 - 2.1 = 0.8. Combined sigma for independent estimates = sqrt(1.0^2 + 0.9^2) = 1.345. z = 0.8 / 1.345 = 0.59, two-sided p = 0.552. One-sigma intervals are [1.9, 3.9] and [1.2, 3.0], overlapping over [1.9, 3.0]. A sub-one-sigma difference is not statistically significant at any conventional level. The script recomputes all of these from the hardcoded Table 5 and Table 6 values.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.6.3 calls the 2020 vegetation-model land sink of 2.9 plus or minus 1.0 GtC per year significantly larger than the budget-residual estimate of 2.1 plus or minus 0.9 GtC per year. The difference is 0.8 GtC per year, smaller than either uncertainty alone and much smaller than their combined uncertainty of about 1.35 GtC per year for two independent estimates. The one-standard-deviation ranges overlap from 1.9 to 3.0 GtC per year. So the 2020 gap is well within the stated uncertainties, as the appendix itself notes for residual versus model estimates in general, and describing it as significant overstates the disagreement for that single year. The headline 2020 land-sink estimate is unchanged.
  - **Anchor (Section 3.6.3, Final year 2020, `text`, `parsed/paper.md`):**
    > The terrestrial CO2 sink from the DGVM ensemble was
  - **Anchor (Section 3.6.3, Final year 2020, `text`, `parsed/paper.md`):**
    > DGVM estimate for 2020 is significantly larger than the
  - **Anchor (Section 3.6.3, Final year 2020, `text`, `parsed/paper.md`):**
    > 2.1 ± 0.9 GtC yr−1 estimate from the residual sink from the
  - **Anchor (Table 5, Residual sink row, 2020 column, `table`, `parsed/paper.md`):**
    > | Residual sink from global budget (EFOS + ELUC− | 1.8 ± 0.8 | 1.9 ± 0.8 | 1.6 ± 0.9 2.5 ± 0.9 | 2.7 ± 0.9 | 2.8 ± 0.9 | 2.1 ± 0.9 |
  - **Anchor (Table 6, Terrestrial sink row, 2020 column, `table`, `parsed/paper.md`):**
    > | Terrestrial sink (SLAND) | 1.2 ± 0.5 | 2.0 ± 0.5 | 1.8 ± 0.5 | 2.3 ± 0.4 2.6 ± 0.5 | 3.1 ± 0.6 | 2.9 ± 1.0 | 3.3 ± 1.0 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** CONFIRMED (minor spin). Section 3.6.3 calls the 2020 DGVM land sink 2.9 +/- 1.0 GtC/yr significantly larger than the budget-residual 2.1 +/- 0.9 GtC/yr. The difference is 0.8, the combined 1-sigma for two independent estimates is sqrt(1.0^2+0.9^2)=1.35, z=0.59 (two-sided p about 0.55), and the 1-sigma ranges [1.9,3.9] and [1.2,3.0] overlap over [1.9,3.0]. Appendix C4.2 itself says residual and averaged-DGVM estimates match well within their respective uncertainties, and the paper uses 'significantly' statistically elsewhere (e.g. at 95% confidence). No covariance or test in the text rescues a significant difference for 2020 alone; headline SLAND is unchanged.
  - **Anchor (Section 3.6.3, Final year 2020, `text`, `parsed/paper.md`):**
    > The terrestrial CO2 sink from the DGVM ensemble was
  - **Anchor (Section 3.6.3, Final year 2020, `text`, `parsed/paper.md`):**
    > DGVM estimate for 2020 is significantly larger than the
  - **Anchor (Section 3.6.3, Final year 2020, `text`, `parsed/paper.md`):**
    > 2.1 ± 0.9 GtC yr−1 estimate from the residual sink from the
  - **Anchor (Table 5, Residual sink row, 2020 column, `table`, `parsed/paper.md`):**
    > | Residual sink from global budget (EFOS + ELUC− | 1.8 ± 0.8 | 1.9 ± 0.8 | 1.6 ± 0.9 2.5 ± 0.9 | 2.7 ± 0.9 | 2.8 ± 0.9 | 2.1 ± 0.9 |
  - **Anchor (Table 6, Terrestrial sink row, 2020 column, `table`, `parsed/paper.md`):**
    > | Terrestrial sink (SLAND) | 1.2 ± 0.5 | 2.0 ± 0.5 | 1.8 ± 0.5 | 2.3 ± 0.4 2.6 ± 0.5 | 3.1 ± 0.6 | 2.9 ± 1.0 | 3.3 ± 1.0 |


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (1)

### [HIGH] Possible 0.9 GtC/yr skin correction to ocean data products is absent from sink estimate and uncertainty (`tkt_9b0e75e67c07`)

- **Verdict:** `DEFENDED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The headline ocean sink averages the model ensemble (2.5 +/- 0.6 GtC/yr for 2011-2020) with the observation-based data products (3.1 +/- 0.5 GtC/yr). The paper states that a surface-skin temperature adjustment in one excluded product would raise all data products by up to 0.9 GtC/yr if correct. Leaving that possible common correction out of the data-product error budget understates the uncertainty: applying it moves the average sink from 2.8 to 3.25 GtC/yr, a shift of 0.45 GtC/yr that exceeds the stated +/-0.4 GtC/yr error bar, and adding it in quadrature raises the combined error bar from about 0.4 to about 0.6 GtC/yr. The authors note the correction rests on a single line of evidence, which justifies caution about adopting it as the central value, but not omitting it from the uncertainty.

**Evidence Anchors:**
- **Location:** Section 3.7.3 (`text`)
> For the 2011–2020 period, the GOBMs (2.5 ± 0.6 GtC yr−1)
- **Location:** Section 3.7.3 (`text`)
> based data products (3.1 ± 0.5 GtC yr−1), which shows up
- **Location:** Appendix C3.1 (`appendix`)
> carbon sink, up to 0.9 GtC yr−1, that, if correct, should be
- **Location:** Appendix C3.1 (`appendix`)
> applied to all f CO2-based flux estimates.
- **Location:** Appendix C3.1 (`appendix`)
> included in the ensemble mean of the f CO2-based flux estimates. This choice will be re-evaluated in upcoming budgets
- **Location:** Appendix C3.3 (`appendix`)
> mapping (0.2 GtC yr−1, Landschützer et al., 2014). Combining these uncertainties as their squared sums, we assign an uncertainty of ±0.6 GtC yr−1 to the GOBMs ensemble mean and an uncertainty of ±0.5 GtC yr−1 to the dataproduct ensemble mean.
- **Location:** Appendix C3.3 (`appendix`)
> result in an ±0.4 GtC yr−1 uncertainty around the best estimate of SOCEAN.
- **Location:** Table 9 (`table`)
> | Near-surface temperature mean on all timescales | global see Sect. 3.8.2 | Watson et al. (2020) |
- **Location:** Table 9 caption (Section 3.8) (`text`)
> a demonstrated effect of at least ±0.3 GtC yr−1.

**Math / Logic Trace:**

Reported best estimate = (2.5 + 3.1)/2 = 2.80 GtC/yr, with combined sigma sqrt((0.6^2+0.5^2)/4)=0.39, reported as 0.4. The paper states the skin adjustment is up to +0.9 GtC/yr and, if correct, applies to all data products (a common-mode term, so it does not average away across the seven products). Applying it: (2.5+3.1+0.9)/2 = 3.25 GtC/yr, shift = +0.45 GtC/yr > 0.4. Adding 0.9 in quadrature to the data-product sigma: sqrt(0.5^2+0.9^2)=1.03; combined sigma = sqrt((0.6^2+1.03^2)/4)=0.60 GtC/yr. The Appendix C3.3 budget lists five data-product systematics (0.2, 0.2, 0.1, 0.2, 0.2) with no skin-temperature term, although Table 9 lists near-surface temperature as a major source (threshold at least 0.3 GtC/yr).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The headline ocean sink averages the model ensemble (2.5 +/- 0.6 GtC/yr for 2011-2020) with the observation-based data products (3.1 +/- 0.5 GtC/yr). The paper states that a surface-skin temperature adjustment in one excluded product would raise all data products by up to 0.9 GtC/yr if correct. Leaving that possible common correction out of the data-product error budget understates the uncertainty: applying it moves the average sink from 2.8 to 3.25 GtC/yr, a shift of 0.45 GtC/yr that exceeds the stated +/-0.4 GtC/yr error bar, and adding it in quadrature raises the combined error bar from about 0.4 to about 0.6 GtC/yr. The authors note the correction rests on a single line of evidence, which justifies caution about adopting it as the central value, but not omitting it from the uncertainty.
  - **Anchor (Section 3.7.3, `text`):**
    > For the 2011–2020 period, the GOBMs (2.5 ± 0.6 GtC yr−1)
  - **Anchor (Section 3.7.3, `text`):**
    > based data products (3.1 ± 0.5 GtC yr−1), which shows up
  - **Anchor (Appendix C3.1, `appendix`):**
    > carbon sink, up to 0.9 GtC yr−1, that, if correct, should be
  - **Anchor (Appendix C3.1, `appendix`):**
    > applied to all f CO2-based flux estimates.
  - **Anchor (Appendix C3.1, `appendix`):**
    > included in the ensemble mean of the f CO2-based flux estimates. This choice will be re-evaluated in upcoming budgets
  - **Anchor (Appendix C3.3, `appendix`):**
    > mapping (0.2 GtC yr−1, Landschützer et al., 2014). Combining these uncertainties as their squared sums, we assign an uncertainty of ±0.6 GtC yr−1 to the GOBMs ensemble mean and an uncertainty of ±0.5 GtC yr−1 to the dataproduct ensemble mean.
  - **Anchor (Appendix C3.3, `appendix`):**
    > result in an ±0.4 GtC yr−1 uncertainty around the best estimate of SOCEAN.
  - **Anchor (Table 9, `table`):**
    > | Near-surface temperature mean on all timescales | global see Sect. 3.8.2 | Watson et al. (2020) |
  - **Anchor (Table 9 caption (Section 3.8), `text`):**
    > a demonstrated effect of at least ±0.3 GtC yr−1.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** Overstated as a verified major flaw. The 0.9 GtC/yr figure is a conditional upper bound ('if correct') from a single line of evidence that the authors explicitly flag as low confidence, exclude from the ensemble mean, and revisit in Section 3.8.2 and Table 9. There they quantify the scenario: applying the adjustment to all data products would give a 2011-2020 ocean sink of nearly 4 GtC/yr, outside the atmospheric-inversion range and requiring a budget imbalance below -1 GtC/yr for closure. Treating the maximum possible correction as a 1-sigma term and adding it in quadrature (raising sigma from 0.4 to 0.6) therefore misreads an upper bound as a standard deviation and ignores the contradicting inversion/closure evidence the authors present. Excluding a low-confidence, contradicted one-sided scenario from the formal symmetric sigma while flagging it in Appendix C3.1, Section 3.8.2 and Table 9 is a defensible judgement; the ticket's core numerical claim does not survive the full-context check.
  - **Anchor (Appendix C3.1, `appendix`):**
    > carbon sink, up to 0.9 GtC yr−1, that, if correct, should be
  - **Anchor (Appendix C3.1, `appendix`):**
    > So far, this adjustment is based on a single line of evidence and hence associated with low confidence until further evidence is available.
  - **Anchor (Appendix C3.1, `appendix`):**
    > included in the ensemble mean of the f CO2-based flux estimates. This choice will be re-evaluated in upcoming budgets
  - **Anchor (Section 3.8.2, `text`):**
    > a 2011–2020 SOCEAN of nearly 4 GtC yr−1, outside of the
  - **Anchor (Section 3.8.2, `text`):**
    > range supported by the atmospheric inversions, with a negative BIM of more than 1 GtC yr−1 indicating that a closure of
  - **Anchor (Table 9, `table`):**
    > | Near-surface temperature mean on all timescales | global see Sect. 3.8.2 | Watson et al. (2020) |
  - **Anchor (Appendix C3.3, `appendix`):**
    > result in an ±0.4 GtC yr−1 uncertainty around the best estimate of SOCEAN.
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `DEFENDED`
  - **Rationale:** DEFENDED, narrowed to the estimator the ticket actually faults. The Meta-Reviewer closure objection relies on the nearly 4 GtC/yr, outside of the clause in Section 3.8.2, but the condition attached to that clause is dropped in the challenge: the sentence begins with the data-products-alone condition quoted in the anchors, including the Watson et al. (2020) adjustment. That is a data-products-only estimator, not the reported best estimate (the mean of the model ensemble and the data-product ensemble) that carries the formal 0.4 GtC/yr error bar. The new hardcoded check separates the two endpoints. Data-products alone plus the up-to-0.9 endpoint gives 4.00 GtC/yr, 0.90 above the top of the 2.6 to 3.1 GtC/yr inversion range in Section 3.7.3, and shifts the reported 2011-2020 BIM of -0.3 GtC/yr to -1.50 GtC/yr. The same endpoint applied to the averaged best estimate gives 3.25 GtC/yr, only 0.15 above that inversion top, and an implied BIM of -0.75 GtC/yr, within the stated decadal BIM uncertainty of 1.1 GtC/yr. Section 3.8.2 also states in its own voice that a larger ocean uptake is also possible given the higher estimates and the suggested correction, so the passage does not rule out the averaged scenario. I accept one statistical correction from the challenge: an up-to bound is not by itself a Gaussian one-sigma term, so the Round-1 quadrature number should be read as a scenario sensitivity rather than a refitted sigma. Removing that presentation overstatement does not justify a zero allowance: the averaged endpoint (3.25) still sits just above the reported upper one-sigma bound (3.20), yet is not far outside the inversion or budget-closure constraints the challenge invoked. The core omission therefore survives the full-context check.
  - **Anchor (Section 3.8.2, `text`):**
    > based on data products alone, with all data products including the Watson et al. (2020) adjustment, this would result in
  - **Anchor (Section 3.7.3, `text`):**
    > Atmospheric inversions (2.6 to 3.1 GtC yr−1) also suggest
  - **Anchor (Section 3.8.2, `text`):**
    > the BIM uncertainty is large (1.1 GtC yr−1 over the decade).
  - **Anchor (Section 3.8.2, `text`):**
    > a larger SOCEAN is also possible given the higher estimates
  - **Anchor (Section 3.8.2, `text`):**
    > (−0.3 GtC yr−1) on average over 2011–2020, although
  - **Anchor (Section 3.8.2, `text`):**
    > range supported by the atmospheric inversions, with a negative BIM of more than 1 GtC yr−1 indicating that a closure of
  - **Anchor (Appendix C3.1, `appendix`):**
    > carbon sink, up to 0.9 GtC yr−1, that, if correct, should be
  - **Anchor (Appendix C3.1, `appendix`):**
    > applied to all f CO2-based flux estimates.
  - **Anchor (Appendix C3.3, `appendix`):**
    > result in an ±0.4 GtC yr−1 uncertainty around the best estimate of SOCEAN.
  - **Verification Command (`analysis`):** `python3 -c 'gobm = 2.5
dp = 3.1
skin_max = 0.9
reported_best = (gobm + dp) / 2
reported_sigma = 0.4
inv_high = 3.1
bim_reported = -0.3
bim_uncertainty = 1.1
avg_endpoint = (gobm + dp + skin_max) / 2
bim_avg = bim_reported - (avg_endpoint - reported_best)
dp_alone_endpoint = dp + skin_max
bim_dp_alone = bim_reported - (dp_alone_endpoint - reported_best)
print("reported best estimate = (2.5 + 3.1) / 2 = %.2f GtC/yr" % reported_best)
print("A averaged endpoint = (2.5 + 3.1 + 0.9) / 2 = %.2f GtC/yr" % avg_endpoint)
print("A excess over inversion top 3.1 = %.2f GtC/yr" % (avg_endpoint - inv_high))
print("A excess over reported +1sigma bound 3.2 = %.2f GtC/yr" % (avg_endpoint - (reported_best + reported_sigma)))
print("A implied BIM = %.2f GtC/yr; abs(BIM) < 1.1 uncertainty: %s" % (bim_avg, abs(bim_avg) < bim_uncertainty))
print("B data-products-alone endpoint = 3.1 + 0.9 = %.2f GtC/yr" % dp_alone_endpoint)
print("B excess over inversion top 3.1 = %.2f GtC/yr" % (dp_alone_endpoint - inv_high))
print("B implied BIM = %.2f GtC/yr; abs(BIM) > 1.0: %s" % (bim_dp_alone, abs(bim_dp_alone) > 1.0))
'` (exit `0` — reported best estimate = 2.80 GtC/yr; A averaged endpoint = 3.25 GtC/yr (0.15 above inversion top 3.1; implied BIM -0.75, within 1.1 uncertainty); B data-products-alone endpoint = 4.00 GtC/yr (implied BIM -1.50))


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
