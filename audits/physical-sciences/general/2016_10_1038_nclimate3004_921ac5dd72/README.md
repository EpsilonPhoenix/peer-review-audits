# Audit Report: Greening of the Earth and its drivers

## Executive Summary

- **Paper ID:** `10_1038_nclimate3004_921ac5dd72`
- **Status:** `in_review`
- **Authors:** Zaichun Zhu, Shilong L. Piao, Ranga B. Myneni, Mengtian Huang, Zhenzhong Zeng, Josep G. Canadell, Philippe Ciais, Stephen A. Sitch, Pierre Friedlingstein, Almut Arneth, Chunxiang Cao, Lei Cheng, Etsushi Kato, Charles D. Koven, Yue Li, Xu Lian, Yongwen Liu, Ronggao Liu, Jiafu Mao, Yaozhong Pan, Shushi Peng, Josep Peñuelas, Benjamin Poulter, Thomas A. M. Pugh, Benjamin David Stocker, Nicolas Viovy, Xuhui Wang, Ying‐Ping Wang, Zhiqiang Xiao, Hui Yang, Sönke Zaehle, Ning Zeng
- **Year:** 2016
- **Venue:** Nature Climate Change
- **Discipline:** Physical Sciences
- **DOI:** `10.1038/nclimate3004`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Observational satellite trend analysis (Mann-Kendall tests on three LAI products for 1982-2009) combined with 10 global ecosystem-model factorial simulations (S1: CO2 only; S2: CO2+climate; S3: CO2+climate+N deposition; S4: CO2+climate+LCC) and optimal-fingerprint regression of observed global LAI on single-driver model responses; no randomized or quasi-experimental intervention
- **Generated At:** 2026-12-18 02:15:21 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 6 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 4 |
| Total Tickets | 10 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Main Text, paragraph beginning 'Trends from the 3 long-term satellite LAI data sets consistently show positive values'; Figure 1] (Tables: Figure 1): From 1982 to 2009, growing-season-integrated leaf area index (LAI) increased persistently and widespreadly: statistically significant greening covered over 50% of vegetated land in GLASS, 43% in GLOBMAP and 25% in GIMMS LAI3g, greening occurred over 25-50% of the global vegetated area, less than 4% showed browning (decreasing LAI, mainly Northwest North America and Central South America), and the three-dataset global greening trend was 0.068 +/- 0.045 m2 m-2 yr-1.
  > greening trend estimated from the three data sets is 0.068±0.045 m2m-2yr-1.
- **`C2`** [Abstract; Main Text, paragraph beginning 'Globally, the model factorial simulations suggest that CO2 fertilization explains'; Figure 2c; Methods (S1, S2-S1, S3-S2, S4-S2 definitions)] (Tables: Figure 2c, Figure 3c-d, Table S1 (cited, not in parsed workspace)): Factorial simulations with the 10-model ensemble attribute most of the observed 1982-2009 global LAI greening trend to CO2 fertilization (70.1 +/- 29.4%, 0.048 +/- 0.020 m2 m-2 yr-1), followed by nitrogen deposition (8.8 +/- 11.8%), climate change (8.1 +/- 20.6%) and land-cover change (3.7 +/- 14.7%); restricting to the 5 models with nitrogen limitations gives a slightly smaller CO2 share (66.2 +/- 13.2% versus 75.0 +/- 42.6% without).
  > that CO2 fertilization effects explain 70% of the observed greening trend, followed
- **`C3`** [Main Text, paragraphs beginning 'We compare satellite-based LAI anomalies' and 'We used an optimal fingerprint detection method'; Figure 2a-b; Methods (optimal fingerprint equations)] (Tables: Figure 2a, Figure 2b, Figure 3a-b): Optimal fingerprinting detects the modeled CO2-fertilization and climate-change signals in observed global LAI and finds them suitable for attribution (95% intervals above zero and spanning 1), whereas nitrogen-deposition and land-cover-change fingerprints remain confounded with internal variability and cannot be clearly detected; with all drivers, the multi-model ensemble mean generally reproduces satellite anomalies (r=0.85, p<0.01) and trend (0.062 m2 m-2 yr-1).
  > estimates of scaling factor β = 1.03, 95% confidence interval [0.84,1.23]) and climate
- **`C4`** [Abstract; Main Text paragraphs on CO2 spatial uniformity, climate change, and LCC; Figure 3c-d and Figures S10-S13 (cited)] (Tables: Figure 3c, Figure 3d, Figures S10, S11b, S11d, S12, S13 (cited, not in parsed workspace)): Regionally, CO2 fertilization explains most tropical greening, climate change drives greening at high northern latitudes and on the Tibetan Plateau (and Sahel/South Africa via precipitation, but negative effects in South America), and land-cover change contributes most in Southeast China and the Eastern United States; climate is the dominant driver over 28.4% of vegetated area and LCC over only 9.6%.
  > while climate change resulted in greening of the high latitudes and the Tibetan
- **`C5`** [Abstract (closing sentence); Main Text paragraph beginning 'At the global scale, the observed LAI trend can be largely accounted for'; Figure 3c-d] (Tables: Figure 3c, Figure 3d): At regional scales, residual 'other factors' (OF) not explicitly modeled - estimated by subtracting simulated trends from observed local LAI trends - are the largest contributor over 25.0% of vegetated area for increases and 5.3% for decreases, tentatively linked to forest/cropland management, grazing, irrigation, disturbances and missing processes (e.g. phosphorus limitation, permafrost nutrient release, peatlands/wetlands), so the next generation of models must address these mechanisms.
  > contributes the most to the observed LAI trend over 25.0% (increase) and 5.3%

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 6)

### [HIGH] Residual 'other factors' are ranked as if they were a measured driver (`tkt_50e05140c891`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Figure 3 ranks 'other factors' (OF) alongside carbon dioxide fertilization, climate change, nitrogen deposition and land-cover change, and the text reports that OF is the largest contributor over 25.0% of vegetated area for increases and 5.3% for decreases. OF is not simulated or measured directly; it is whatever remains after subtracting the modeled trend from the observed trend. The same paragraph states that model structure and parameterization errors and satellite-data biases can also create a mismatch, so this remainder bundles any real unmodeled effects (management, irrigation, grazing, disturbances and missing processes) together with model error, satellite bias and interaction terms. Ranking that bundle against modeled drivers, and then mapping its positive part tentatively to intensive management and its negative part to missing northern peatlands and wetlands, treats an unexplained remainder as an identified cause. The 25.0% and 5.3% shares are therefore shares where the residual mismatch is largest, not identified shares caused by other factors.

**Evidence Anchors:**
- **Location:** Main Text, paragraph beginning 'At the global scale, the observed LAI trend' ('other factors' paragraph) (`text`)
> of the effect of other factors were estimated as a residual, by subtracting the simulated
- **Location:** Main Text, paragraph beginning 'At the global scale, the observed LAI trend' ('other factors' paragraph) (`text`)
> trend caused by factors explicitly modeled from the observed local LAI trend. OF
- **Location:** Main Text, 'other factors' paragraph, following sentence on residual definition (`text`)
> contributes the most to the observed LAI trend over 25.0% (increase) and 5.3%
- **Location:** Main Text, 'other factors' paragraph, sentence beginning 'Further, uncertainties' (`text`)
> and structure (Section S7) and biases from the remote sensing data sets (Section S6)
- **Location:** Main Text, 'other factors' paragraph, sentence on causes of mismatch (`text`)
> can cause a mismatch between simulated and observed LAI trends. Interestingly,
- **Location:** Figure 3 legend, panel (c) definition of dominant driving factors (`text`)
> deposition (NDE), land cover change (LCC) and other factors (OF), the latter being

**Math / Logic Trace:**

1) Paper identity: OF = observed local trend - simulated trend from explicitly modeled factors (Main Text OF paragraph; Figure 3 legend calls OF the non-modeled fraction). Hence OF = true unmodeled effect + (modeled-driver error) + (satellite trend bias/error) + (interaction and internal-variability mismatch) by construction. 2) The paper itself states that model parameterization/structure uncertainties and remote-sensing biases can cause a simulated-versus-observed mismatch, so those error terms are admitted components of OF, with no separation or uncertainty propagation reported before OF is ranked in Figure 3c-d. 3) Standalone counterexample (script 1, hundredths of a trend unit): true CO2=6, true climate=4, true OF=0, observed=10; models give CO2=3, climate=1, simulated=4; paper OF=10-4=6, which ranks above both modeled drivers despite true OF being zero. Output: observed=10, simulated=4, OF_residual=6, OF_is_largest=True. 4) Therefore a nonzero, even dominant, OF is fully consistent with zero true other-factor effect; the 25.0% (increase) / 5.3% (decrease) area shares and the management-versus-peatland/wetland regional readings are not identified as causal other-factor shares without an explicit error/bias budget. The word 'tentatively' for positive OF does not fix the Figure 3 ranking or the precise area shares.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Figure 3 ranks 'other factors' (OF) alongside carbon dioxide fertilization, climate change, nitrogen deposition and land-cover change, and the text reports that OF is the largest contributor over 25.0% of vegetated area for increases and 5.3% for decreases. OF is not simulated or measured directly; it is whatever remains after subtracting the modeled trend from the observed trend. The same paragraph states that model structure and parameterization errors and satellite-data biases can also create a mismatch, so this remainder bundles any real unmodeled effects (management, irrigation, grazing, disturbances and missing processes) together with model error, satellite bias and interaction terms. Ranking that bundle against modeled drivers, and then mapping its positive part tentatively to intensive management and its negative part to missing northern peatlands and wetlands, treats an unexplained remainder as an identified cause. The 25.0% and 5.3% shares are therefore shares where the residual mismatch is largest, not identified shares caused by other factors.
  - **Anchor (Main Text, paragraph beginning 'At the global scale, the observed LAI trend' ('other factors' paragraph), `text`):**
    > of the effect of other factors were estimated as a residual, by subtracting the simulated
  - **Anchor (Main Text, paragraph beginning 'At the global scale, the observed LAI trend' ('other factors' paragraph), `text`):**
    > trend caused by factors explicitly modeled from the observed local LAI trend. OF
  - **Anchor (Main Text, 'other factors' paragraph, following sentence on residual definition, `text`):**
    > contributes the most to the observed LAI trend over 25.0% (increase) and 5.3%
  - **Anchor (Main Text, 'other factors' paragraph, sentence beginning 'Further, uncertainties', `text`):**
    > and structure (Section S7) and biases from the remote sensing data sets (Section S6)
  - **Anchor (Main Text, 'other factors' paragraph, sentence on causes of mismatch, `text`):**
    > can cause a mismatch between simulated and observed LAI trends. Interestingly,
  - **Anchor (Figure 3 legend, panel (c) definition of dominant driving factors, `text`):**
    > deposition (NDE), land cover change (LCC) and other factors (OF), the latter being
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified in the full text: 'other factors' (OF) is defined only as observed minus simulated trend, the same paragraph admits model parameterization/structure uncertainties and remote-sensing biases can cause such a mismatch, yet Figure 3 ranks OF against modeled drivers and the text reports precise causal-sounding shares (25.0% increase, 5.3% decrease) and regional attributions. Disclosure and the word 'tentatively' for positive OF do not separate a true unmodeled effect from model error, satellite bias or interaction mismatch, and no error budget is given. The reviewer counterexample is arithmetically correct (observed 10, simulated 4, residual OF 6 largest despite true OF 0), so a dominant OF is fully consistent with no true other-factor effect. The precise shares are therefore shares where the residual mismatch is largest, not identified causal shares.
  - **Anchor (Main Text, paragraph beginning 'At the global scale, the observed LAI trend' ('other factors' paragraph), `text`):**
    > of the effect of other factors were estimated as a residual, by subtracting the simulated
  - **Anchor (Main Text, paragraph beginning 'At the global scale, the observed LAI trend' ('other factors' paragraph), `text`):**
    > trend caused by factors explicitly modeled from the observed local LAI trend. OF
  - **Anchor (Main Text, 'other factors' paragraph, following sentence on residual definition, `text`):**
    > contributes the most to the observed LAI trend over 25.0% (increase) and 5.3%
  - **Anchor (Main Text, 'other factors' paragraph, sentence beginning 'Further, uncertainties', `text`):**
    > and structure (Section S7) and biases from the remote sensing data sets (Section S6)
  - **Anchor (Main Text, 'other factors' paragraph, sentence on causes of mismatch, `text`):**
    > can cause a mismatch between simulated and observed LAI trends. Interestingly,
  - **Anchor (Figure 3 legend, panel (c) definition of dominant driving factors, `text`):**
    > deposition (NDE), land cover change (LCC) and other factors (OF), the latter being

### [HIGH] Dominant-driver shares cover all vegetated land, not only detected change (`tkt_37789bb3690d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Figure 3c defines the dominant factor as the one contributing most in each vegetated cell, with no stated minimum size, statistical-significance, or model-agreement requirement for that label; in the legend, significance dots are described for the trend panels (a and b), not for the dominant-factor panel (c). The text then interprets the resulting area shares as shares of greening: climate change 28.4%, land-cover change 9.6%, and other factors 25.0% for increases. Those three positive-dominant shares alone sum to 63.0% of all vegetated area, while clearly detected greening is dataset-dependent (25% in GIMMS LAI3g, 43% in GLOBMAP, over 50% in GLASS) and browning is stated as under 4%, yet other factors alone are called dominant for decreases over 5.3% of vegetated area. A largest-of-five label can therefore win in cells whose change is tiny, statistically undetected, or disagreed on by the models — the paper itself notes climate effects may be opposite across models and land-cover effects can differ in sign. The 28.4%, 9.6% and 25.0% figures are shares of all vegetated land assigned the largest ensemble increment, not shares of detected greening explained.

**Evidence Anchors:**
- **Location:** Figure 3 legend, panels (a)-(c) (`text`)
> at 5% significance level. (c) The dominant driving factor is defined as the driving factor
- **Location:** Figure 3 legend, panel (c) dominant-factor definition (`text`)
> that contributes the most to the increase (or decrease) in LAI in each vegetated grid-
- **Location:** Main Text, paragraph beginning 'Climate change explains about 8.1%' (`text`)
> climate change has dominant contributions to the greening trend over 28.4% of the
- **Location:** Main Text, paragraph beginning 'LCC is a dominant driver' (`text`)
> LCC is a dominant driver of LAI greening only over 9.6% of the global vegetated area,
- **Location:** Main Text, paragraph beginning 'Trends from the 3 long-term satellite LAI data sets' (`text`)
> (25%). All 3 LAI data sets also consistently show a decreasing LAI trend (browning)
- **Location:** Main Text, paragraph beginning 'Trends from the 3 long-term satellite LAI data sets' (`text`)
> over less than 4% of global vegetated land – these are observed in Northwest North
- **Location:** Main Text, 'Climate change explains about 8.1%' paragraph (`text`)
> between models, and may even be opposite in individual model simulations. Overall,
- **Location:** Main Text, 'LCC is a dominant driver' paragraph (`text`)
> sometimes also in sign. This could be due to differences in model assumptions relating

**Math / Logic Trace:**

1) Figure 3 legend definition: dominant factor = contributor of most to increase/decrease 'in each vegetated grid-cell', i.e. a winner is assigned per vegetated cell; panel (c) states no magnitude, p-value, or inter-model agreement condition (the p<0.05 dot rule is stated for panels a/b trends). 2) Main-text interpretation then calls these winners drivers 'of the greening trend' (climate 28.4%, LCC 9.6%, OF increase 25.0%). 3) Standalone arithmetic (script 2): 28.4 + 9.6 + 25.0 = 63.0% of all vegetated area is already labeled positive-dominant by just three factors, before CO2 and nitrogen deposition are added; and OF decrease-dominant area 5.3% exceeds the paper's stated <4% browning bound by 1.3 percentage points (5.3-4.0=1.3), so decrease-dominant labels cannot be read as detected browning area. Script output: sum=63.0, excess=1.3, exceeds=True. 4) The paper further admits climate effects 'may even be opposite in individual model simulations' and LCC trends differ 'sometimes also in sign', yet no agreement filter is applied to the per-cell winner. Conclusion: shares mix cells with detected and undetected change and with sign-disagreed model increments; they overstate the area whose greening/browning is explained by the named driver. A significance-and-agreement-restricted denominator (or explicit relabeling as 'largest modeled increment, where present') is required.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Figure 3c defines the dominant factor as the one contributing most in each vegetated cell, with no stated minimum size, statistical-significance, or model-agreement requirement for that label; in the legend, significance dots are described for the trend panels (a and b), not for the dominant-factor panel (c). The text then interprets the resulting area shares as shares of greening: climate change 28.4%, land-cover change 9.6%, and other factors 25.0% for increases. Those three positive-dominant shares alone sum to 63.0% of all vegetated area, while clearly detected greening is dataset-dependent (25% in GIMMS LAI3g, 43% in GLOBMAP, over 50% in GLASS) and browning is stated as under 4%, yet other factors alone are called dominant for decreases over 5.3% of vegetated area. A largest-of-five label can therefore win in cells whose change is tiny, statistically undetected, or disagreed on by the models — the paper itself notes climate effects may be opposite across models and land-cover effects can differ in sign. The 28.4%, 9.6% and 25.0% figures are shares of all vegetated land assigned the largest ensemble increment, not shares of detected greening explained.
  - **Anchor (Figure 3 legend, panels (a)-(c), `text`):**
    > at 5% significance level. (c) The dominant driving factor is defined as the driving factor
  - **Anchor (Figure 3 legend, panel (c) dominant-factor definition, `text`):**
    > that contributes the most to the increase (or decrease) in LAI in each vegetated grid-
  - **Anchor (Main Text, paragraph beginning 'Climate change explains about 8.1%', `text`):**
    > climate change has dominant contributions to the greening trend over 28.4% of the
  - **Anchor (Main Text, paragraph beginning 'LCC is a dominant driver', `text`):**
    > LCC is a dominant driver of LAI greening only over 9.6% of the global vegetated area,
  - **Anchor (Main Text, paragraph beginning 'Trends from the 3 long-term satellite LAI data sets', `text`):**
    > (25%). All 3 LAI data sets also consistently show a decreasing LAI trend (browning)
  - **Anchor (Main Text, paragraph beginning 'Trends from the 3 long-term satellite LAI data sets', `text`):**
    > over less than 4% of global vegetated land – these are observed in Northwest North
  - **Anchor (Main Text, 'Climate change explains about 8.1%' paragraph, `text`):**
    > between models, and may even be opposite in individual model simulations. Overall,
  - **Anchor (Main Text, 'LCC is a dominant driver' paragraph, `text`):**
    > sometimes also in sign. This could be due to differences in model assumptions relating
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified: Figure 3c defines the dominant factor per vegetated grid-cell, and the legend states the 5% significance/dot rule for the trend panels (a)-(b), not a magnitude, significance or model-agreement condition for panel (c). The text nevertheless presents the winners as dominant contributions to the greening trend (climate 28.4%, LCC 9.6%, OF 25.0% for increases). The reviewer arithmetic is correct (28.4+9.6+25.0=63.0; OF decrease 5.3 exceeds the stated <4% browning bound by 1.3 points), showing these labels cannot be read as detected greening/browning area. The paper itself notes climate effects may be opposite across individual models and LCC effects sometimes differ in sign, with no agreement filter stated for the per-cell winner. The transparent '% of vegetated area' denominator does not cure calling undetected or sign-disagreed largest increments drivers of greening/browning; a significance/agreement-restricted denominator or explicit relabelling would be required.
  - **Anchor (Figure 3 legend, panels (a)-(c), `text`):**
    > at 5% significance level. (c) The dominant driving factor is defined as the driving factor
  - **Anchor (Figure 3 legend, panel (c) dominant-factor definition, `text`):**
    > that contributes the most to the increase (or decrease) in LAI in each vegetated grid-
  - **Anchor (Main Text, paragraph beginning 'Climate change explains about 8.1%', `text`):**
    > climate change has dominant contributions to the greening trend over 28.4% of the
  - **Anchor (Main Text, paragraph beginning 'LCC is a dominant driver', `text`):**
    > LCC is a dominant driver of LAI greening only over 9.6% of the global vegetated area,
  - **Anchor (Main Text, paragraph beginning 'Trends from the 3 long-term satellite LAI data sets', `text`):**
    > over less than 4% of global vegetated land – these are observed in Northwest North
  - **Anchor (Main Text, 'Climate change explains about 8.1%' paragraph, `text`):**
    > between models, and may even be opposite in individual model simulations. Overall,
  - **Anchor (Main Text, 'LCC is a dominant driver' paragraph, `text`):**
    > sometimes also in sign. This could be due to differences in model assumptions relating

### [HIGH] Sequential factorial increments assign interaction effects to the later-added driver (`tkt_5b69ecb957f6`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Methods define driver effects sequentially: carbon dioxide from S1, climate from S2-S1, nitrogen deposition from S3-S2, and land-cover change from S4-S2, where S3 and S4 are separate branches that both start from S2. The paper stresses that these drivers interact strongly, yet Figure 3 ranks the sequential increments as if they were independent contributions in each cell. Algebraically, S2-S1 contains the climate main effect plus the carbon-dioxide-by-climate interaction, the nitrogen and land-cover branch increments each contain interactions with drivers already added, and a nitrogen-by-land-cover interaction present in a joint all-driver run appears in neither branch increment. Reversing the addition order moves the interaction to the other driver and can flip which driver is labeled dominant. Without a joint factorial or order-sensitivity analysis, regional labels — especially climate dominance at high northern latitudes and on the Tibetan Plateau, reported over 28.4% of vegetated area — are order-dependent allocations rather than unique causal contributions.

**Evidence Anchors:**
- **Location:** Methods, factorial simulations paragraph (S1-S4 definitions) (`text`)
> change, to the global vegetation trends: (S1) varying CO2 only, (S2) varying CO2 and
- **Location:** Methods, factorial simulations paragraph (S1-S4 definitions) (`text`)
> climate and land cover change. S1, S2-S1, S3-S2 and S4-S2 were used to evaluate the
- **Location:** Main Text, paragraph beginning 'Vegetation leaf area changes result from interacting factors' (`text`)
> Vegetation leaf area changes result from interacting factors, but factorial simulations
- **Location:** Main Text, opening paragraph on interacting drivers (`text`)
> considered in isolation given their strong interactions with one another. Previously, a

**Math / Logic Trace:**

1) Methods definitions: S1 = CO2 only; S2 = CO2+climate; S3 = CO2+climate+N; S4 = CO2+climate+LCC; effects are S1, S2-S1, S3-S2, S4-S2. S3 and S4 are alternative branches off S2, so no Methods branch adds N and LCC jointly. 2) Paper premise: drivers have 'strong interactions' and leaf-area changes 'result from interacting factors'. Under any interaction, a sequential difference equals that driver's main effect PLUS its interactions with all previously added drivers; the interaction is credited entirely to the later-added driver. 3) Standalone algebra (script 3) with f = 5*CO2 + 4*climate + 1*N + 1*LCC + 6*CO2*climate + 3*N*LCC: paper order gives CO2 increment 5 and climate increment S2-S1 = 10 (dominant: climate); reversed order gives climate-first 4 and CO2-second 11 (dominant: CO2) — the winner flips. Branch increments S3-S2=1 and S4-S2=1 sum (with 5 and 10) to 17, while the joint all-driver effect is 20; the 3-unit gap is the N-by-LCC interaction credited to neither branch (and, under the paper's residual definition versus an all-driver run, absorbed into 'other factors'). Script output: paper dominant=climate, reversed dominant=CO2, sum_increments=17, joint=20, gap=3. 4) Hence Figure 3c-d dominant labels and shares are functions of the chosen S1->S2->S3/S4 ordering, not uniquely identified driver contributions, whenever interactions are material — which the paper's own premise asserts.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Methods define driver effects sequentially: carbon dioxide from S1, climate from S2-S1, nitrogen deposition from S3-S2, and land-cover change from S4-S2, where S3 and S4 are separate branches that both start from S2. The paper stresses that these drivers interact strongly, yet Figure 3 ranks the sequential increments as if they were independent contributions in each cell. Algebraically, S2-S1 contains the climate main effect plus the carbon-dioxide-by-climate interaction, the nitrogen and land-cover branch increments each contain interactions with drivers already added, and a nitrogen-by-land-cover interaction present in a joint all-driver run appears in neither branch increment. Reversing the addition order moves the interaction to the other driver and can flip which driver is labeled dominant. Without a joint factorial or order-sensitivity analysis, regional labels — especially climate dominance at high northern latitudes and on the Tibetan Plateau, reported over 28.4% of vegetated area — are order-dependent allocations rather than unique causal contributions.
  - **Anchor (Methods, factorial simulations paragraph (S1-S4 definitions), `text`):**
    > change, to the global vegetation trends: (S1) varying CO2 only, (S2) varying CO2 and
  - **Anchor (Methods, factorial simulations paragraph (S1-S4 definitions), `text`):**
    > climate and land cover change. S1, S2-S1, S3-S2 and S4-S2 were used to evaluate the
  - **Anchor (Main Text, paragraph beginning 'Vegetation leaf area changes result from interacting factors', `text`):**
    > Vegetation leaf area changes result from interacting factors, but factorial simulations
  - **Anchor (Main Text, opening paragraph on interacting drivers, `text`):**
    > considered in isolation given their strong interactions with one another. Previously, a
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified: Methods define effects sequentially (S1, S2-S1, S3-S2, S4-S2, with S3 and S4 as separate branches from S2), while the paper stresses strong interactions and then uses factorial simulations to label a dominant factor in each cell. Algebraically a sequential increment equals the later driver's main effect plus its interactions with drivers already added, so credit for an interaction depends on addition order; the reviewer's standalone algebra correctly flips the CO2/climate winner (paper order climate 10 vs CO2 5; reversed CO2 11 vs climate 4) and shows branch increments summing to 17 vs a joint effect of 20 when an N-by-LCC interaction is present. Defining the increments in Methods makes them conditional on that ordering, but the figure and regional claims present them as primary/dominant driver contributions without an order-sensitivity or joint-factorial analysis. They are therefore order-dependent allocations, not uniquely identified contributions, whenever interactions are material as the paper asserts.
  - **Anchor (Methods, factorial simulations paragraph (S1-S4 definitions), `text`):**
    > change, to the global vegetation trends: (S1) varying CO2 only, (S2) varying CO2 and
  - **Anchor (Methods, factorial simulations paragraph (S1-S4 definitions), `text`):**
    > climate and land cover change. S1, S2-S1, S3-S2 and S4-S2 were used to evaluate the
  - **Anchor (Main Text, paragraph beginning 'Vegetation leaf area changes result from interacting factors', `text`):**
    > Vegetation leaf area changes result from interacting factors, but factorial simulations
  - **Anchor (Main Text, opening paragraph on interacting drivers, `text`):**
    > considered in isolation given their strong interactions with one another. Previously, a

### [HIGH] Secondary-driver ranking (nitrogen > climate > land-cover) is not supported: nitrogen rests on two models, all three minor-driver averages are indistinguishable from zero (`tkt_a1257a0f4b52`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The abstract ranks the smaller drivers as nitrogen deposition (9%) first, then climate change (8%), then land-cover change (4%), and the main text gives precise shares of 8.8%, 8.1% and 3.7%. That ranking is not supported by the paper's own numbers. The nitrogen share is based on only the two models that ran the comparison with and without nitrogen deposition, its spread across models (11.8 points) is larger than its average (8.8 points), and the fingerprint test could not detect nitrogen or land-cover effects at all. Even if climate and land-cover were given all ten models, their averages are not reliably above zero (climate spread 20.6 points on an 8.1% average; land-cover spread 14.7 points on 3.7%). Only the carbon dioxide share (70.1%) is reliably above zero. So the ordering of the three smaller drivers should not be presented as a finding, although the main carbon dioxide conclusion stands and the paper does add cautions in the main text.

**Evidence Anchors:**
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> that CO2 fertilization effects explain 70% of the observed greening trend, followed
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> by nitrogen deposition (9%), climate change (8%) and land cover change (LCC)
- **Location:** Main Text, paragraph beginning 'Globally, the model factorial simulations suggest' (`text`, file `parsed/paper.md`)
> followed by nitrogen deposition (8.8±11.8%, 0.006±0.008 m2m-2yr-1), climate
- **Location:** Main Text, paragraph beginning 'Globally, the model factorial simulations suggest' (`text`, file `parsed/paper.md`)
> change (8.1±20.6%, 0.006±0.014 m2m-2yr-1) and LCC (3.7±14.7%, 0.003±0.010 m2m-
- **Location:** Main Text, nitrogen deposition paragraph (`text`, file `parsed/paper.md`)
> of the LAI trend at the global scale. However, this result is uncertain because only two
- **Location:** Main Text, nitrogen deposition paragraph (`text`, file `parsed/paper.md`)
> models in the ensemble specifically performed factorial simulations with and without
- **Location:** Main Text, paragraph beginning 'We used an optimal fingerprint detection method' (`text`, file `parsed/paper.md`)
> effects on the trend of LAI remain confounded with internal variability and cannot be
- **Location:** Main Text, paragraph beginning 'We used an optimal fingerprint detection method' (`text`, file `parsed/paper.md`)
> clearly detected (not shown).
- **Location:** Figure 2 legend (`text`, file `parsed/paper.md`)
> Error bars show the standard deviation of

**Math / Logic Trace:**

Figure 2 legend states error bars are standard deviations across models, so the reported +- values are treated as SDs. For a mean over n models, SE = SD/sqrt(n) and t = mean/SE (df=n-1) tests mean=0. CO2: 70.1/(29.4/sqrt(10))=7.54, p<0.001. Nitrogen with the paper-stated n=2 factorial models: SE=11.8/sqrt(2)=8.34, t=1.05, df=1, p=0.48; mean+-SD=[-3.0,20.6] and trend 0.006+-0.008=[-0.002,0.014] both cross zero; even n=5 gives p=0.17 and only the contradicted n=10 gives p=0.043. Climate with generous n=10: t=8.1/(20.6/sqrt(10))=1.24, p=0.25. Land-cover with generous n=10: t=3.7/(14.7/sqrt(10))=0.80, p=0.45. Ranking gaps are 0.7 points (nitrogen-climate) and 4.4 points (climate-land-cover), far smaller than the SDs of 11.8-20.6 points. This matches the paper's own statements that only two models ran the nitrogen factorial and that nitrogen and land-cover fingerprints cannot be clearly detected.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The abstract ranks the smaller drivers as nitrogen deposition (9%) first, then climate change (8%), then land-cover change (4%), and the main text gives precise shares of 8.8%, 8.1% and 3.7%. That ranking is not supported by the paper's own numbers. The nitrogen share is based on only the two models that ran the comparison with and without nitrogen deposition, its spread across models (11.8 points) is larger than its average (8.8 points), and the fingerprint test could not detect nitrogen or land-cover effects at all. Even if climate and land-cover were given all ten models, their averages are not reliably above zero (climate spread 20.6 points on an 8.1% average; land-cover spread 14.7 points on 3.7%). Only the carbon dioxide share (70.1%) is reliably above zero. So the ordering of the three smaller drivers should not be presented as a finding, although the main carbon dioxide conclusion stands and the paper does add cautions in the main text.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > that CO2 fertilization effects explain 70% of the observed greening trend, followed
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > by nitrogen deposition (9%), climate change (8%) and land cover change (LCC)
  - **Anchor (Main Text, paragraph beginning 'Globally, the model factorial simulations suggest', `text`, `parsed/paper.md`):**
    > followed by nitrogen deposition (8.8±11.8%, 0.006±0.008 m2m-2yr-1), climate
  - **Anchor (Main Text, paragraph beginning 'Globally, the model factorial simulations suggest', `text`, `parsed/paper.md`):**
    > change (8.1±20.6%, 0.006±0.014 m2m-2yr-1) and LCC (3.7±14.7%, 0.003±0.010 m2m-
  - **Anchor (Main Text, nitrogen deposition paragraph, `text`, `parsed/paper.md`):**
    > of the LAI trend at the global scale. However, this result is uncertain because only two
  - **Anchor (Main Text, nitrogen deposition paragraph, `text`, `parsed/paper.md`):**
    > models in the ensemble specifically performed factorial simulations with and without
  - **Anchor (Main Text, paragraph beginning 'We used an optimal fingerprint detection method', `text`, `parsed/paper.md`):**
    > effects on the trend of LAI remain confounded with internal variability and cannot be
  - **Anchor (Main Text, paragraph beginning 'We used an optimal fingerprint detection method', `text`, `parsed/paper.md`):**
    > clearly detected (not shown).
  - **Anchor (Figure 2 legend, `text`, `parsed/paper.md`):**
    > Error bars show the standard deviation of
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independent check confirms the core ranking flaw. The abstract and main text present the smaller drivers in descending order (nitrogen 9%, climate 8%, land-cover 4%; 8.8%, 8.1% and 3.7% in the text), but the paper itself states that only two models ran the nitrogen-deposition factorial, calls that result uncertain, and states that nitrogen and land-cover fingerprints cannot be clearly detected. The gaps are far smaller than the reported spreads: nitrogen minus climate is only 0.7 percentage points against spreads of 11.8 and 20.6 points, and with n=2 for nitrogen the mean is not distinguishable from zero (t=1.05, p=0.48; 8.8-11.8=-3.0). The main-text cautions confirm this uncertainty rather than defend the abstract ordering, and detecting the climate fingerprint does not establish that undetected nitrogen from two models exceeds climate. The main carbon dioxide conclusion stands, but the quantitative ordering of the three minor drivers is not supported.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > that CO2 fertilization effects explain 70% of the observed greening trend, followed
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > by nitrogen deposition (9%), climate change (8%) and land cover change (LCC)
  - **Anchor (Main Text, paragraph beginning 'Globally, the model factorial simulations suggest', `text`, `parsed/paper.md`):**
    > followed by nitrogen deposition (8.8±11.8%, 0.006±0.008 m2m-2yr-1), climate
  - **Anchor (Main Text, paragraph beginning 'Globally, the model factorial simulations suggest', `text`, `parsed/paper.md`):**
    > change (8.1±20.6%, 0.006±0.014 m2m-2yr-1) and LCC (3.7±14.7%, 0.003±0.010 m2m-
  - **Anchor (Main Text, nitrogen deposition paragraph, `text`, `parsed/paper.md`):**
    > of the LAI trend at the global scale. However, this result is uncertain because only two
  - **Anchor (Main Text, nitrogen deposition paragraph, `text`, `parsed/paper.md`):**
    > models in the ensemble specifically performed factorial simulations with and without
  - **Anchor (Main Text, paragraph beginning 'We used an optimal fingerprint detection method', `text`, `parsed/paper.md`):**
    > effects on the trend of LAI remain confounded with internal variability and cannot be
  - **Anchor (Main Text, paragraph beginning 'We used an optimal fingerprint detection method', `text`, `parsed/paper.md`):**
    > clearly detected (not shown).
  - **Anchor (Figure 2 legend, `text`, `parsed/paper.md`):**
    > Error bars show the standard deviation of
  - **Anchor (Main Text, paragraph beginning 'Globally, the model factorial simulations suggest', `text`, `parsed/paper.md`):**
    > according to the optimal fingerprint analysis, while the effects of LCC and nitrogen

### [LOW] Fingerprint uncertainty ranges are called 95% confidence intervals in the text and Methods but a 5-95% range (90%) in the Figure 2 legend (`tkt_a18054419af2`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The main text and Methods describe the fingerprint results as 95% confidence intervals and use a 95% interval as the test for detection. The Figure 2 caption describes the same uncertainty ranges as 5-95%, which is a 90% range (from the 5th to the 95th percentile), not 95%. One of the two labels is wrong. Widening the reported intervals to a true 95% range (using a normal approximation) still leaves both carbon dioxide and climate above zero and still includes 1, so the paper's detection conclusion does not change; this is a reporting inconsistency, not a reversal of the result.

**Evidence Anchors:**
- **Location:** Main Text, paragraph beginning 'We used an optimal fingerprint detection method' (`text`, file `parsed/paper.md`)
> The 95% confidence intervals of the scaling factors of CO2 fertilization (best
- **Location:** Main Text, paragraph beginning 'We used an optimal fingerprint detection method' (`text`, file `parsed/paper.md`)
> estimates of scaling factor β = 1.03, 95% confidence interval [0.84,1.23]) and climate
- **Location:** Main Text, paragraph beginning 'We used an optimal fingerprint detection method' (`text`, file `parsed/paper.md`)
> change (β = 1.06, [0.55,1.64]) are not only above zero but also span unity, which
- **Location:** Figure 2 legend (`text`, file `parsed/paper.md`)
> change effects and simulated LAI under the four scenarios and their 5-95% uncertainty
- **Location:** Methods, optimal fingerprint paragraph (`text`, file `parsed/paper.md`)
> 95% significance level. If the 95% confidence interval of the estimated scaling factor
- **Location:** Methods, optimal fingerprint paragraph (`text`, file `parsed/paper.md`)
> model simulations are suitable for attribution if the 95% confidence interval contains 1.

**Math / Logic Trace:**

A 5th-to-95th percentile range covers 95-5=90% of the distribution, not 95%. Reported intervals: CO2 beta=1.03 [0.84,1.23], climate beta=1.06 [0.55,1.64]. If these are really 5-95% ranges, SE = width/(2*1.6449): CO2 SE=0.119 gives widened 95% interval [0.80,1.26]; climate SE=0.331 gives [0.41,1.71]. Both widened intervals remain above zero and contain 1, satisfying the paper's own detection/attribution criterion in Methods. Hence the labelling error is real but does not overturn claim C3.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The main text and Methods describe the fingerprint results as 95% confidence intervals and use a 95% interval as the test for detection. The Figure 2 caption describes the same uncertainty ranges as 5-95%, which is a 90% range (from the 5th to the 95th percentile), not 95%. One of the two labels is wrong. Widening the reported intervals to a true 95% range (using a normal approximation) still leaves both carbon dioxide and climate above zero and still includes 1, so the paper's detection conclusion does not change; this is a reporting inconsistency, not a reversal of the result.
  - **Anchor (Main Text, paragraph beginning 'We used an optimal fingerprint detection method', `text`, `parsed/paper.md`):**
    > The 95% confidence intervals of the scaling factors of CO2 fertilization (best
  - **Anchor (Main Text, paragraph beginning 'We used an optimal fingerprint detection method', `text`, `parsed/paper.md`):**
    > estimates of scaling factor β = 1.03, 95% confidence interval [0.84,1.23]) and climate
  - **Anchor (Main Text, paragraph beginning 'We used an optimal fingerprint detection method', `text`, `parsed/paper.md`):**
    > change (β = 1.06, [0.55,1.64]) are not only above zero but also span unity, which
  - **Anchor (Figure 2 legend, `text`, `parsed/paper.md`):**
    > change effects and simulated LAI under the four scenarios and their 5-95% uncertainty
  - **Anchor (Methods, optimal fingerprint paragraph, `text`, `parsed/paper.md`):**
    > 95% significance level. If the 95% confidence interval of the estimated scaling factor
  - **Anchor (Methods, optimal fingerprint paragraph, `text`, `parsed/paper.md`):**
    > model simulations are suitable for attribution if the 95% confidence interval contains 1.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified in the main text, Methods and Figure 2. The text calls the carbon dioxide interval [0.84,1.23] and the climate interval [0.55,1.64] 95% confidence intervals, and Methods defines detection and attribution using the 95% interval. The Figure 2 legend instead calls the panel uncertainty a 5-95% range, which is the 5th to 95th percentile, i.e. 90% coverage, not 95%. The whiskers in Figure 2b match the quoted intervals, so the same quantities carry two incompatible labels. Widening a 5-95% range to a true 95% range gives approximately [0.80,1.26] for carbon dioxide and [0.41,1.71] for climate, both still above zero and containing 1, so this is a minor labelling inconsistency and does not overturn detection.
  - **Anchor (Main Text, paragraph beginning 'We used an optimal fingerprint detection method', `text`, `parsed/paper.md`):**
    > The 95% confidence intervals of the scaling factors of CO2 fertilization (best
  - **Anchor (Main Text, paragraph beginning 'We used an optimal fingerprint detection method', `text`, `parsed/paper.md`):**
    > estimates of scaling factor β = 1.03, 95% confidence interval [0.84,1.23]) and climate
  - **Anchor (Main Text, paragraph beginning 'We used an optimal fingerprint detection method', `text`, `parsed/paper.md`):**
    > change (β = 1.06, [0.55,1.64]) are not only above zero but also span unity, which
  - **Anchor (Figure 2 legend, `text`, `parsed/paper.md`):**
    > change effects and simulated LAI under the four scenarios and their 5-95% uncertainty
  - **Anchor (Methods, optimal fingerprint paragraph, `text`, `parsed/paper.md`):**
    > 95% significance level. If the 95% confidence interval of the estimated scaling factor
  - **Anchor (Methods, optimal fingerprint paragraph, `text`, `parsed/paper.md`):**
    > model simulations are suitable for attribution if the 95% confidence interval contains 1.

### [LOW] Reported CO2-share subgroup percentages and spreads do not pool to the reported overall values, and the climate spread is printed as both 20.6% and 20.1% (`tkt_9deb11e24a45`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper splits the ten models into five models with nitrogen limitations, whose carbon dioxide share is 66.2% with a spread of 13.2 points, and five other models, whose share is 75.0% with a spread of 42.6 points. Those two groups should average to the overall ten-model share of 70.1% (spread 29.4 points), but they average to 70.6% and their spreads pool to about 30.1 points, not 29.4. Separately, the climate share of 8.1% is given a spread of 20.6 points in one paragraph and 20.1 points in another. These are small discrepancies compared with the roughly 30-point spread, so they do not change the main carbon dioxide finding, but at least one reported figure (or its definition) is inconsistent and cannot be reproduced from the others.

**Evidence Anchors:**
- **Location:** Main Text, paragraph beginning 'Globally, the model factorial simulations suggest' (`text`, file `parsed/paper.md`)
> largest contribution to the satellite observed LAI trend (70.1±29.4%, 0.048±0.020 m2m-
- **Location:** Main Text, paragraph beginning 'Globally, the model factorial simulations suggest' (`text`, file `parsed/paper.md`)
> (66.2±13.2%, 0.045±0.009 m2m-2yr-1) than when using models that ignore nitrogen
- **Location:** Main Text, paragraph beginning 'Globally, the model factorial simulations suggest' (`text`, file `parsed/paper.md`)
> processes (75.0 ± 42.6%, 0.051 ± 0.029 m2m-2yr-1). This suggests that although
- **Location:** Main Text, paragraph beginning 'Globally, the model factorial simulations suggest' (`text`, file `parsed/paper.md`)
> change (8.1±20.6%, 0.006±0.014 m2m-2yr-1) and LCC (3.7±14.7%, 0.003±0.010 m2m-
- **Location:** Main Text, paragraph beginning 'Climate change explains about' (`text`, file `parsed/paper.md`)
> Climate change explains about 8.1±20.1% of the observed positive LAI trend, but

**Math / Logic Trace:**

Equal groups n1=n2=5: pooled mean=(66.2+75.0)/2=70.6%, yet reported overall is 70.1%; rounding intervals also disjoint (subgroup average must lie in [70.55,70.65), overall 70.1% to 1dp implies [70.05,70.15)). Pooled sample SD = sqrt(((n1-1)*13.2^2+(n2-1)*42.6^2+n1*(66.2-70.6)^2+n2*(75.0-70.6)^2)/(n1+n2-1)) = sqrt(8149.6/9) = 30.09%, vs reported 29.4% (difference 0.69 points, seven times the 0.1-point rounding unit; minimum feasible pooled SD over the rounding intervals is still about 30.0%). The underlying trend means do pool correctly ((0.045+0.051)/2=0.048), so the inconsistency is specific to the percentage figures. Climate: |20.6-20.1|=0.5 points for the same 8.1% estimate.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper splits the ten models into five models with nitrogen limitations, whose carbon dioxide share is 66.2% with a spread of 13.2 points, and five other models, whose share is 75.0% with a spread of 42.6 points. Those two groups should average to the overall ten-model share of 70.1% (spread 29.4 points), but they average to 70.6% and their spreads pool to about 30.1 points, not 29.4. Separately, the climate share of 8.1% is given a spread of 20.6 points in one paragraph and 20.1 points in another. These are small discrepancies compared with the roughly 30-point spread, so they do not change the main carbon dioxide finding, but at least one reported figure (or its definition) is inconsistent and cannot be reproduced from the others.
  - **Anchor (Main Text, paragraph beginning 'Globally, the model factorial simulations suggest', `text`, `parsed/paper.md`):**
    > largest contribution to the satellite observed LAI trend (70.1±29.4%, 0.048±0.020 m2m-
  - **Anchor (Main Text, paragraph beginning 'Globally, the model factorial simulations suggest', `text`, `parsed/paper.md`):**
    > (66.2±13.2%, 0.045±0.009 m2m-2yr-1) than when using models that ignore nitrogen
  - **Anchor (Main Text, paragraph beginning 'Globally, the model factorial simulations suggest', `text`, `parsed/paper.md`):**
    > processes (75.0 ± 42.6%, 0.051 ± 0.029 m2m-2yr-1). This suggests that although
  - **Anchor (Main Text, paragraph beginning 'Globally, the model factorial simulations suggest', `text`, `parsed/paper.md`):**
    > change (8.1±20.6%, 0.006±0.014 m2m-2yr-1) and LCC (3.7±14.7%, 0.003±0.010 m2m-
  - **Anchor (Main Text, paragraph beginning 'Climate change explains about', `text`, `parsed/paper.md`):**
    > Climate change explains about 8.1±20.1% of the observed positive LAI trend, but
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified arithmetic from the reported equal-sized subgroups. Five nitrogen-limiting models at 66.2+/-13.2% and five other models at 75.0+/-42.6% must pool to (66.2+75.0)/2=70.6%, not the reported overall 70.1%, and the 0.1-point rounding intervals are disjoint. Their pooled sample standard deviation is sqrt(((4*13.2^2+4*42.6^2+5*(66.2-70.6)^2+5*(75.0-70.6)^2)/9))=30.1%, not the reported 29.4%. The climate share is also printed as both 8.1+/-20.6% and 8.1+/-20.1%. No footnote, appendix or stated definition in the workspace explains different definitions for the subgroup and overall figures or the two climate spreads. The discrepancies are small relative to the roughly 30-point spread, so the impact is minor and the main carbon dioxide finding is unaffected.
  - **Anchor (Main Text, paragraph beginning 'Globally, the model factorial simulations suggest', `text`, `parsed/paper.md`):**
    > largest contribution to the satellite observed LAI trend (70.1±29.4%, 0.048±0.020 m2m-
  - **Anchor (Main Text, paragraph beginning 'Globally, the model factorial simulations suggest', `text`, `parsed/paper.md`):**
    > (66.2±13.2%, 0.045±0.009 m2m-2yr-1) than when using models that ignore nitrogen
  - **Anchor (Main Text, paragraph beginning 'Globally, the model factorial simulations suggest', `text`, `parsed/paper.md`):**
    > processes (75.0 ± 42.6%, 0.051 ± 0.029 m2m-2yr-1). This suggests that although
  - **Anchor (Main Text, paragraph beginning 'Globally, the model factorial simulations suggest', `text`, `parsed/paper.md`):**
    > change (8.1±20.6%, 0.006±0.014 m2m-2yr-1) and LCC (3.7±14.7%, 0.003±0.010 m2m-
  - **Anchor (Main Text, paragraph beginning 'Climate change explains about', `text`, `parsed/paper.md`):**
    > Climate change explains about 8.1±20.1% of the observed positive LAI trend, but


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (4)

### [HIGH] Cross-dataset spread in greening area and global trend is as large as the headline signal (`tkt_d8e1c6db6c05`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** GLASS flags over 50% of vegetated land as significantly greening, GLOBMAP 43% and GIMMS LAI3g only 25%, yet the paper introduces the three records as consistent and the abstract compresses this spread into '25 to 50%'. The global trend is given as 0.068 ±0.045, a spread equal to two-thirds of the mean, and the sentence never defines what '±' means; the only definition offered for satellite trend error bars, in the Figure 2 legend, is a standard deviation across datasets. With only three datasets, that spread does not pin down the exact rate or extent: the sign is positive in all three records, but how much land is greening and how fast are uncertain by about a factor of two, which 'consistent' and 'widespread' wording obscures.

**Evidence Anchors:**
- **Location:** Main Text, paragraph beginning 'Trends from the 3 long-term satellite LAI data sets' (`text`, file `parsed/paper.md`)
> Trends from the 3 long-term satellite LAI data sets consistently show positive values
- **Location:** Main Text, satellite LAI trends paragraph (`text`, file `parsed/paper.md`)
> over 50% of vegetated lands, followed by GLOBMAP LAI (43%) and GIMMS LAI3g
- **Location:** Main Text, satellite LAI trends paragraph (`text`, file `parsed/paper.md`)
> (25%). All 3 LAI data sets also consistently show a decreasing LAI trend (browning)
- **Location:** Main Text, satellite LAI trends paragraph (`text`, file `parsed/paper.md`)
> greening trend estimated from the three data sets is 0.068±0.045 m2m-2yr-1.
- **Location:** Figure 2 legend, panel (c) (`text`, file `parsed/paper.md`)
> Error bars show the standard deviation of
- **Location:** Figure 2 legend, panel (c) (`text`, file `parsed/paper.md`)
> trends derived from satellite data and model simulations. Two asterisks indicate that the
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> increase of growing season integrated LAI (greening) over 25 to 50% of the global

**Math / Logic Trace:**

Significant-greening shares are >50% (GLASS), 43% (GLOBMAP) and 25% (GIMMS): max/min >= 50/25 = 2.0 and the range is >=25 percentage points, as large as the smallest estimate itself. Global trend: spread/mean = 0.045/0.068 = 0.662 (66%). Interpreting 0.045 as the standard deviation across the n=3 dataset trends (the Figure 2c error-bar definition), SE = 0.045/sqrt(3) = 0.0260, t = 0.068/0.0260 = 2.62 on 2 degrees of freedom, two-sided p = 0.120, and the 95% interval 0.068 ± 4.303x0.0260 = [-0.044, 0.180] includes zero. The main text does not define '±' for the headline trend, so a reader cannot tell a standard deviation from a standard error or an interval. All three records point upward, so the direction of greening survives; the precision of the rate and of the greening-area share does not. The abstract's '25 to 50%' is exactly this dataset range presented as the finding, without foregrounding that the spread is the disagreement between the records.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** GLASS flags over 50% of vegetated land as significantly greening, GLOBMAP 43% and GIMMS LAI3g only 25%, yet the paper introduces the three records as consistent and the abstract compresses this spread into '25 to 50%'. The global trend is given as 0.068 ±0.045, a spread equal to two-thirds of the mean, and the sentence never defines what '±' means; the only definition offered for satellite trend error bars, in the Figure 2 legend, is a standard deviation across datasets. With only three datasets, that spread does not pin down the exact rate or extent: the sign is positive in all three records, but how much land is greening and how fast are uncertain by about a factor of two, which 'consistent' and 'widespread' wording obscures.
  - **Anchor (Main Text, paragraph beginning 'Trends from the 3 long-term satellite LAI data sets', `text`, `parsed/paper.md`):**
    > Trends from the 3 long-term satellite LAI data sets consistently show positive values
  - **Anchor (Main Text, satellite LAI trends paragraph, `text`, `parsed/paper.md`):**
    > over 50% of vegetated lands, followed by GLOBMAP LAI (43%) and GIMMS LAI3g
  - **Anchor (Main Text, satellite LAI trends paragraph, `text`, `parsed/paper.md`):**
    > (25%). All 3 LAI data sets also consistently show a decreasing LAI trend (browning)
  - **Anchor (Main Text, satellite LAI trends paragraph, `text`, `parsed/paper.md`):**
    > greening trend estimated from the three data sets is 0.068±0.045 m2m-2yr-1.
  - **Anchor (Figure 2 legend, panel (c), `text`, `parsed/paper.md`):**
    > Error bars show the standard deviation of
  - **Anchor (Figure 2 legend, panel (c), `text`, `parsed/paper.md`):**
    > trends derived from satellite data and model simulations. Two asterisks indicate that the
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > increase of growing season integrated LAI (greening) over 25 to 50% of the global

### [HIGH] Pixelwise Mann-Kendall tests at p<0.05 with no multiple-testing or field-significance control (`tkt_45f92be729ef`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `multiple_comparisons`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper tests the trend in every 0.5-degree cell at the 95% level and then counts the share of land that is significant, mapping significant cells with dots. The Methods describe no adjustment for performing this test across a whole global grid, and no allowance for nearby cells moving together or for year-to-year carry-over in a cell's series. Under no real trend, about 2.5% of the area would be flagged as greening and 2.5% as browning by chance alone at a two-sided 5% test, so the reported browning of less than 4% sits close to the chance level and individual dotted cells cannot be trusted one by one. Greening at 25% to over 50% is far above the chance level, so the overall upward direction survives, but the exact significant-area percentages and the local significance map are overstated.

**Evidence Anchors:**
- **Location:** Main Text, satellite LAI trends paragraph (`text`, file `parsed/paper.md`)
> shows the most extensive statistically significant greening (Mann-Kendal test, p<0.05)
- **Location:** Figure 1 legend (`text`, file `parsed/paper.md`)
> trends that are statistically significant (Mann-Kendal test, p<0.05). (d) Probability
- **Location:** Methods, Mann-Kendall trend tests paragraph (`text`, file `parsed/paper.md`)
> products at the 95% significance level. We analyzed trends in LAI at pixel level, global
- **Location:** Main Text, satellite LAI trends paragraph (`text`, file `parsed/paper.md`)
> over 50% of vegetated lands, followed by GLOBMAP LAI (43%) and GIMMS LAI3g
- **Location:** Main Text, satellite LAI trends paragraph (`text`, file `parsed/paper.md`)
> over less than 4% of global vegetated land

**Math / Logic Trace:**

At a conventional two-sided alpha=0.05, each tail is 0.025, so even with no true trend the expected chance-significant share is 2.5% greening and 2.5% browning. Reported browning (<4%) exceeds chance by <1.5 percentage points (ratio <1.6), so most of the mapped browning area could be chance labels, spatially clustered by correlated weather. By contrast greening exceeds chance by 22.5 points for GIMMS (25%, ratio 10.0) and by >47.5 points for GLASS (>50%, ratio >20), so the global greening direction is not explained away. The family-wise picture is starker: P(at least one false positive) = 1-0.95^m is 0.994 for m=100 tests and effectively 1 for m=1000, and a global 0.5-degree grid has 720x360=259,200 cells before any vegetated mask. A one-sided-per-direction reading would raise the chance level to 5% per direction and strengthen the browning point. No false-discovery, family-wise or field-significance procedure, and no serial-correlation correction for the Mann-Kendall test, is described in the Methods provided.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper tests the trend in every 0.5-degree cell at the 95% level and then counts the share of land that is significant, mapping significant cells with dots. The Methods describe no adjustment for performing this test across a whole global grid, and no allowance for nearby cells moving together or for year-to-year carry-over in a cell's series. Under no real trend, about 2.5% of the area would be flagged as greening and 2.5% as browning by chance alone at a two-sided 5% test, so the reported browning of less than 4% sits close to the chance level and individual dotted cells cannot be trusted one by one. Greening at 25% to over 50% is far above the chance level, so the overall upward direction survives, but the exact significant-area percentages and the local significance map are overstated.
  - **Anchor (Main Text, satellite LAI trends paragraph, `text`, `parsed/paper.md`):**
    > shows the most extensive statistically significant greening (Mann-Kendal test, p<0.05)
  - **Anchor (Figure 1 legend, `text`, `parsed/paper.md`):**
    > trends that are statistically significant (Mann-Kendal test, p<0.05). (d) Probability
  - **Anchor (Methods, Mann-Kendall trend tests paragraph, `text`, `parsed/paper.md`):**
    > products at the 95% significance level. We analyzed trends in LAI at pixel level, global
  - **Anchor (Main Text, satellite LAI trends paragraph, `text`, `parsed/paper.md`):**
    > over 50% of vegetated lands, followed by GLOBMAP LAI (43%) and GIMMS LAI3g
  - **Anchor (Main Text, satellite LAI trends paragraph, `text`, `parsed/paper.md`):**
    > over less than 4% of global vegetated land

### [MEDIUM] Sensor-change and volcanic artifacts labeled in Figure 2a are not separated from a gradual trend (`tkt_7408951026d0`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Figure 2a explicitly labels AVHRR sensor-changing times and the El Chichon and Pinatubo eruptions on the global LAI anomaly chart, because such events are known to disturb satellite greenness readings. The main analysis, however, fits a single Mann-Kendall trend over the whole 1982-2009 period (which begins in the El Chichon eruption year) and the Methods describe the smoothing filter only as a tool for finding the growing season. No exclusion of eruption-affected years, no test for jumps at sensor changes, and no split of the period by sensor segment is reported in the main text or Methods provided, so a reader cannot tell how much of the rise is gradual greening within each sensor's lifetime and how much is a step between sensors or a depressed volcanic start. The source products may contain corrections documented in the supplement, but that separation is not demonstrated in the reported analysis; this ticket does not claim the trend is purely artifact.

**Evidence Anchors:**
- **Location:** Figure 2 legend, panel (a) (`text`, file `parsed/paper.md`)
> black dash lines label the sensor changing time of the AVHRR satellite series. Two
- **Location:** Figure 2 legend, panel (a) (`text`, file `parsed/paper.md`)
> volcanic eruptions (El Chichón eruption and Pinatubo eruption) were labeled in brown
- **Location:** Figure 1 legend (`text`, file `parsed/paper.md`)
> All data sets cover the period 1982 to 2009. Regions labeled by black dots indicate
- **Location:** Methods, growing-season definition paragraph (`text`, file `parsed/paper.md`)
> growing season was first determined from the GIMMS LAI3g data set30 using Savitzky-
- **Location:** Methods, Mann-Kendall trend tests paragraph (`text`, file `parsed/paper.md`)
> products at the 95% significance level. We analyzed trends in LAI at pixel level, global

**Math / Logic Trace:**

Mechanism check (illustrative, not a reanalysis of satellite data): for the 28 annual values of 1982-2009, a series that is flat at 0 for 14 years then flat at 1 for 14 years has zero trend within each half, yet Mann-Kendall S=196, tie-corrected Z=4.48, p=7.5e-06 and Sen slope=+0.042/yr because every later value exceeds every earlier value across the step. A whole-period rank test therefore calls a pure step a highly significant gradual trend. The paper's own Figure 2a labels exactly the events that can produce such steps (AVHRR sensor changes) or a depressed start (volcano in the first year, 1982), but reports a single whole-period trend with no segment, break or exclusion sensitivity in the text provided. Significance over 1982-2009 alone thus cannot separate persistent gradual greening from sensor/volcano steps.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Figure 2a explicitly labels AVHRR sensor-changing times and the El Chichon and Pinatubo eruptions on the global LAI anomaly chart, because such events are known to disturb satellite greenness readings. The main analysis, however, fits a single Mann-Kendall trend over the whole 1982-2009 period (which begins in the El Chichon eruption year) and the Methods describe the smoothing filter only as a tool for finding the growing season. No exclusion of eruption-affected years, no test for jumps at sensor changes, and no split of the period by sensor segment is reported in the main text or Methods provided, so a reader cannot tell how much of the rise is gradual greening within each sensor's lifetime and how much is a step between sensors or a depressed volcanic start. The source products may contain corrections documented in the supplement, but that separation is not demonstrated in the reported analysis; this ticket does not claim the trend is purely artifact.
  - **Anchor (Figure 2 legend, panel (a), `text`, `parsed/paper.md`):**
    > black dash lines label the sensor changing time of the AVHRR satellite series. Two
  - **Anchor (Figure 2 legend, panel (a), `text`, `parsed/paper.md`):**
    > volcanic eruptions (El Chichón eruption and Pinatubo eruption) were labeled in brown
  - **Anchor (Figure 1 legend, `text`, `parsed/paper.md`):**
    > All data sets cover the period 1982 to 2009. Regions labeled by black dots indicate
  - **Anchor (Methods, growing-season definition paragraph, `text`, `parsed/paper.md`):**
    > growing season was first determined from the GIMMS LAI3g data set30 using Savitzky-
  - **Anchor (Methods, Mann-Kendall trend tests paragraph, `text`, `parsed/paper.md`):**
    > products at the 95% significance level. We analyzed trends in LAI at pixel level, global

### [MEDIUM] Growing-season window derived solely from GIMMS LAI3g and applied to all products, with no window sensitivity (`tkt_f44a070e41cb`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** To build 'growing-season integrated' LAI, the paper first finds each cell's growing season from the GIMMS LAI3g record alone (smoothed, then trimmed where the ground is frozen; evergreen broadleaf forest is simply given all 12 months), and then sums every satellite product and every model inside that same GIMMS window. Agreement among the three satellite records therefore cannot validate the window itself, because the window is a shared input taken from one of the three. The Methods also never state clearly whether one fixed window per cell is used for all 28 years or the window moves from year to year, and the main text reports no sensitivity to the window rule (the separate maximum-LAI check uses a different summary but never varies the window). This matters because the paper itself invokes a lengthening growing season as a high-latitude greening mechanism: a fixed window would exclude leaves appearing outside it, while a moving GIMMS-derived window would mix season shifts with within-season growth in a single trend.

**Evidence Anchors:**
- **Location:** Methods, growing-season definition paragraph (`text`, file `parsed/paper.md`)
> vegetated area utilizing GIMMS LAI3g data sets and freeze/thaw data sets. The
- **Location:** Methods, growing-season definition paragraph (`text`, file `parsed/paper.md`)
> growing season was first determined from the GIMMS LAI3g data set30 using Savitzky-
- **Location:** Methods, growing-season definition paragraph (`text`, file `parsed/paper.md`)
> Golay filter and then refined by excluding the ground-freeze period identified by the
- **Location:** Methods, growing-season definition paragraph (`text`, file `parsed/paper.md`)
> evergreen broadleaf forests was set to 12 months and starts in January. All the satellite
- **Location:** Methods, growing-season definition paragraph (`text`, file `parsed/paper.md`)
> observed leaf area products and leaf area index outputs of ecosystem models were first
- **Location:** Methods, growing-season definition paragraph (`text`, file `parsed/paper.md`)
> aggregated to 0.5° × 0.5° spatial resolution and then composited to annual growing
- **Location:** Main Text, climate-change paragraph (`text`, file `parsed/paper.md`)
> enhances photosynthesis and lengthens the growing season5, whereas the greening of

**Math / Logic Trace:**

Annual integrated LAI is a sum of monthly LAI over a chosen window W(cell). Here W is a function of GIMMS only: a Savitzky-Golay-smoothed GIMMS season minus the freeze/thaw period, with W fixed at all 12 months for evergreen broadleaf forest. Hence the GLASS, GLOBMAP and model integrals are sums over the same W; their agreement tests the monthly values inside W, not W itself, so it cannot corroborate the window choice. Illustrative arithmetic (reviewer-chosen monthly profile, not satellite data) makes the stakes concrete: if the season gains one shoulder month with LAI=1 while peak months are unchanged, a fixed Apr-Sep window integral is unchanged (12 -> 12, change 0), a moving Mar-Sep window rises 12 -> 13, and a 12-month window rises 12 -> 13. So under a fixed window, season lengthening outside W is invisible even though the paper cites lengthening as a mechanism; under a year-moving window, window change and within-season change are summed inseparably. Because the paper does not state which case applies or vary the smoothing/freeze/12-month rules in the main text, the integrated-trend magnitudes carry an untested definitional component.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** To build 'growing-season integrated' LAI, the paper first finds each cell's growing season from the GIMMS LAI3g record alone (smoothed, then trimmed where the ground is frozen; evergreen broadleaf forest is simply given all 12 months), and then sums every satellite product and every model inside that same GIMMS window. Agreement among the three satellite records therefore cannot validate the window itself, because the window is a shared input taken from one of the three. The Methods also never state clearly whether one fixed window per cell is used for all 28 years or the window moves from year to year, and the main text reports no sensitivity to the window rule (the separate maximum-LAI check uses a different summary but never varies the window). This matters because the paper itself invokes a lengthening growing season as a high-latitude greening mechanism: a fixed window would exclude leaves appearing outside it, while a moving GIMMS-derived window would mix season shifts with within-season growth in a single trend.
  - **Anchor (Methods, growing-season definition paragraph, `text`, `parsed/paper.md`):**
    > vegetated area utilizing GIMMS LAI3g data sets and freeze/thaw data sets. The
  - **Anchor (Methods, growing-season definition paragraph, `text`, `parsed/paper.md`):**
    > growing season was first determined from the GIMMS LAI3g data set30 using Savitzky-
  - **Anchor (Methods, growing-season definition paragraph, `text`, `parsed/paper.md`):**
    > Golay filter and then refined by excluding the ground-freeze period identified by the
  - **Anchor (Methods, growing-season definition paragraph, `text`, `parsed/paper.md`):**
    > evergreen broadleaf forests was set to 12 months and starts in January. All the satellite
  - **Anchor (Methods, growing-season definition paragraph, `text`, `parsed/paper.md`):**
    > observed leaf area products and leaf area index outputs of ecosystem models were first
  - **Anchor (Methods, growing-season definition paragraph, `text`, `parsed/paper.md`):**
    > aggregated to 0.5° × 0.5° spatial resolution and then composited to annual growing
  - **Anchor (Main Text, climate-change paragraph, `text`, `parsed/paper.md`):**
    > enhances photosynthesis and lengthens the growing season5, whereas the greening of


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
