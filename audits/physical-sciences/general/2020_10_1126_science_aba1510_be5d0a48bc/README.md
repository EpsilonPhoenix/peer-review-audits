# Audit Report: Global threat of arsenic in groundwater

## Executive Summary

- **Paper ID:** `10_1126_science_aba1510_be5d0a48bc`
- **Status:** `in_review`
- **Authors:** Joel E. Podgorski, Michael D. Vanden Berg
- **Year:** 2020
- **Venue:** Science
- **Discipline:** Physical Sciences
- **DOI:** `10.1126/science.aba1510`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Predictive random-forest machine-learning classification of groundwater arsenic exceeding 10 μg/L from 11 geospatial environmental predictors, with an 80/20 train-test split; population exposure is then estimated by combining modelled probabilities above thresholds of 0.57 and 0.72 with household groundwater-use statistics. No causal identification strategy is used.
- **Generated At:** 2026-12-18 02:33:45 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 3 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 1 |
| In Progress | 4 |
| Total Tickets | 8 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Results: Regions and populations at risk] (Tables: Table S4, Table S5, Figure 3, Figure 4): Approximately 94-220 million people worldwide are potentially exposed to high arsenic concentrations in groundwater from their domestic water supply, with the vast majority in Asia (94% in the abstract; 85-90% in South Asia in the Results text).
  > The resulting global arsenic risk assessment indicates that approximately 94-220 million
- **`C2`** [Results: Random forest modeling; Table 1] (Tables: Table 1): On the held-out 20% test dataset at a probability cutoff of 0.50, the random forest model predicts high (>10 μg/L) and low arsenic values well, with sensitivity 0.79, specificity 0.85, balanced accuracy 0.82, and AUC 0.89, despite a high-value prevalence of only 22%.
  > 0.79) and low values (specificity: 0.85) at a probability cutoff of 0.50. The average of these two
- **`C3`** [Results: Random forest modeling] (Tables: Table S2, Figure S1, Table 1): Reducing the predictor set from an initial 52 environmental variables to the final 11 variables (a reduction of nearly 80%) leaves model performance unchanged, with AUC 0.89 and Cohen's kappa 0.55 in both cases.
  > reduced by nearly 80%, both the Area Under the Curve (AUC, 0.89) and Cohen’s kappa
- **`C4`** [Results: Random forest modeling]: Applied without retraining to over 49,000 groundwater points from known depths greater than 100 m (average 562 m, SD 623 m), which were not used in training, the surface-predictor model still predicts deep groundwater arsenic reasonably well, with an AUC of 0.77.
  > The model was also tested on a dataset of over 49,000 arsenic data points originating from
- **`C5`** [Results: Random forest modeling; Figure 1; Table S1] (Tables: Table S1, Figure 1): The authors compiled nearly 80 studies (n>200,000 measurements), averaged into 1 km2 pixels to give more than 55,000 arsenic data points for modelling shallow groundwater (samples not known to originate from greater than 100 m depth).
  > resulted in more than 55,000 arsenic data points for use in modeling based on groundwater

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [HIGH] Risk cut-offs tuned on the full data cannot be reproduced on held-out data (`tkt_c362aacdd2a6`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper chooses probability cut-offs of 0.57 and 0.72 from the full combined training-and-test data, and Figure 4 describes 0.57 as the point where sensitivity and specificity are equal on that full data. On the held-out test data in Table 1, however, sensitivity at a 0.50 cut-off is 0.786 while specificity is 0.847. Raising a cut-off can only lower sensitivity and raise specificity, so at 0.57 on held-out data sensitivity must be at most 0.786 and specificity at least 0.847: the two cannot be equal there. Thresholds fitted to measurements the model has already seen therefore do not describe held-out performance, and the 94-220 million population figures built on those thresholds inherit that problem.

**Evidence Anchors:**
- **Location:** Results: Regions and populations at risk (`text`, file `parsed/paper.md`)
> Probability threshold values of 0.57 from the sensitivity-specificity comparison and 0.72 from
- **Location:** Results: Regions and populations at risk (`text`, file `parsed/paper.md`)
> the PPV-NPV comparison were found using the full dataset (combined training and test
- **Location:** Figure 4 caption (`text`, file `parsed/paper.md`)
> >10 μg/L using probability cutoffs of (a) 0.57, at which sensitivity and specificity are equal
- **Location:** Figure 4 caption (`text`, file `parsed/paper.md`)
> (inset) as applied to the full (training and test) dataset, and (g) 0.72, at which PPV and NPV are
- **Location:** Results: Random forest modeling (`text`, file `parsed/paper.md`)
> 0.79) and low values (specificity: 0.85) at a probability cutoff of 0.50.
- **Location:** Table 1 (`table`, file `parsed/paper.md`)
> Sensitivity: 0.79
- **Location:** Table 1 (`table`, file `parsed/paper.md`)
> Specificity: 0.85

**Math / Logic Trace:**

Table 1 held-out counts (TN=7710, FP=1394, FN=555, TP=2037) give sensitivity = 2037/2592 = 0.785880 and specificity = 7710/9104 = 0.846880 at cutoff 0.50, a gap of 0.061001 with specificity higher. For any higher cutoff the predicted-positive set shrinks, so true positives cannot increase (sensitivity cannot rise above 0.785880) and false positives cannot increase (specificity cannot fall below 0.846880). Hence at cutoff 0.57 sensitivity <= 0.785880 < 0.846880 <= specificity on held-out data: equality is impossible above 0.50. The stated equality at 0.57 was obtained on the full training-plus-test data, where most points were already seen in training, so it is an in-sample artefact that need not (and by this bound, does not) hold out of sample. Both population endpoints are defined by these in-sample cut-offs.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper chooses probability cut-offs of 0.57 and 0.72 from the full combined training-and-test data, and Figure 4 describes 0.57 as the point where sensitivity and specificity are equal on that full data. On the held-out test data in Table 1, however, sensitivity at a 0.50 cut-off is 0.786 while specificity is 0.847. Raising a cut-off can only lower sensitivity and raise specificity, so at 0.57 on held-out data sensitivity must be at most 0.786 and specificity at least 0.847: the two cannot be equal there. Thresholds fitted to measurements the model has already seen therefore do not describe held-out performance, and the 94-220 million population figures built on those thresholds inherit that problem.
  - **Anchor (Results: Regions and populations at risk, `text`, `parsed/paper.md`):**
    > Probability threshold values of 0.57 from the sensitivity-specificity comparison and 0.72 from
  - **Anchor (Results: Regions and populations at risk, `text`, `parsed/paper.md`):**
    > the PPV-NPV comparison were found using the full dataset (combined training and test
  - **Anchor (Figure 4 caption, `text`, `parsed/paper.md`):**
    > >10 μg/L using probability cutoffs of (a) 0.57, at which sensitivity and specificity are equal
  - **Anchor (Figure 4 caption, `text`, `parsed/paper.md`):**
    > (inset) as applied to the full (training and test) dataset, and (g) 0.72, at which PPV and NPV are
  - **Anchor (Results: Random forest modeling, `text`, `parsed/paper.md`):**
    > 0.79) and low values (specificity: 0.85) at a probability cutoff of 0.50.
  - **Anchor (Table 1, `table`, `parsed/paper.md`):**
    > Sensitivity: 0.79
  - **Anchor (Table 1, `table`, `parsed/paper.md`):**
    > Specificity: 0.85
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. Table 1 held-out counts give sensitivity 2037/2592=0.785880 and specificity 7710/9104=0.846880 at cutoff 0.50. Raising any cutoff can only shrink the predicted-positive set, so sensitivity cannot rise above 0.785880 and specificity cannot fall below 0.846880; equality at 0.57 is therefore impossible on held-out data, with a gap of at least 0.061001. The paper itself states both thresholds were found using the full combined training and test dataset and Figure 4 scopes the equality to that full dataset. That disclosure is an admission of in-sample tuning, not a defense: the global map applies these cutoffs to cells the model did not train on, and no Discussion, footnote, appendix or table text re-derives the cutoffs out of sample. Both endpoints of the 94-220 million range are defined by these in-sample cutoffs.
  - **Anchor (Results: Regions and populations at risk, `text`, `parsed/paper.md`):**
    > Probability threshold values of 0.57 from the sensitivity-specificity comparison and 0.72 from
  - **Anchor (Results: Regions and populations at risk, `text`, `parsed/paper.md`):**
    > the PPV-NPV comparison were found using the full dataset (combined training and test
  - **Anchor (Figure 4 caption, `text`, `parsed/paper.md`):**
    > >10 μg/L using probability cutoffs of (a) 0.57, at which sensitivity and specificity are equal
  - **Anchor (Figure 4 caption, `text`, `parsed/paper.md`):**
    > (inset) as applied to the full (training and test) dataset, and (g) 0.72, at which PPV and NPV are
  - **Anchor (Results: Random forest modeling, `text`, `parsed/paper.md`):**
    > 0.79) and low values (specificity: 0.85) at a probability cutoff of 0.50.
  - **Anchor (Table 1, `table`, `parsed/paper.md`):**
    > Sensitivity: 0.79
  - **Anchor (Table 1, `table`, `parsed/paper.md`):**
    > Specificity: 0.85

### [HIGH] Truncating then probability-weighting double-discounts the population count (`tkt_73bfdf06a0ba`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** For each 1-square-kilometre cell the authors first discard every cell at or below the 0.57 or 0.72 cut-off, then multiply the population of each remaining cell by that cell's modelled probability (and by the household groundwater-use share). The result is neither the number of groundwater-using people living in cells above the cut-off, which would count those cells in full, nor the expected exposed population summed over all cells, which would keep the probability weighting but drop the cut-off. From the paper's own endpoints, the unweighted population in the kept cells could be as high as 94/0.72 = 130.6 million at the strict cut-off and 220/0.57 = 386.0 million at the looser cut-off, even before adding discarded cells just below a cut-off. The procedure also equates the share of trees voting 'high' for a cell with the fraction of the aquifer inside that cell that is contaminated, two different quantities.

**Evidence Anchors:**
- **Location:** Results: Random forest modeling (`text`, file `parsed/paper.md`)
> the probability of the concentration of arsenic in groundwater in a given 1 km2 cell exceeding
- **Location:** Results: Random forest modeling (`text`, file `parsed/paper.md`)
> are simply the average of the votes or predictions of high or low values of each of the 10,001
- **Location:** Results: Regions and populations at risk (`text`, file `parsed/paper.md`)
> probability as a first-order approximation of the proportion of an aquifer in that cell
- **Location:** Results: Regions and populations at risk (`text`, file `parsed/paper.md`)
> containing high arsenic concentrations. Only cells exceeding the probability threshold (i.e.
- **Location:** Results: Regions and populations at risk (`text`, file `parsed/paper.md`)
> 0.57 or 0.72) were considered. The global estimate of 94-220 million people potentially
- **Location:** Figure 4 caption (`text`, file `parsed/paper.md`)
> Figure 4: Population in risk areas potentially containing aquifers with arsenic concentrations

**Math / Logic Trace:**

Let G be a cell's groundwater-using population and p its modelled probability. The described estimator is sum over cells with p>threshold of G*p. Estimand (a), people in risk-area cells, is sum over p>threshold of G, which is larger by factor 1/(mean p among kept cells), with mean p in [threshold,1]; hence unweighted totals lie in [reported, reported/threshold]: [94, 130.56] million at 0.72 and [220, 385.96] million at 0.57. Estimand (b), expected exposed people over all cells, is sum over all cells of G*p, which exceeds the estimator by the discarded contributions from cells with 0<p<=threshold (e.g. a 100-person cell at p=0.56 contributes 56 in expectation but 0 here, while a cell at p=0.57 contributes 57 instead of its 100 residents). The estimator therefore understates both natural estimands. Separately, p is defined in the text both as the probability that a cell's concentration exceeds 10 micrograms per litre and as the average vote of 10,001 trees given that cell's predictors; neither definition is a measured within-cell fraction of aquifer volume.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** For each 1-square-kilometre cell the authors first discard every cell at or below the 0.57 or 0.72 cut-off, then multiply the population of each remaining cell by that cell's modelled probability (and by the household groundwater-use share). The result is neither the number of groundwater-using people living in cells above the cut-off, which would count those cells in full, nor the expected exposed population summed over all cells, which would keep the probability weighting but drop the cut-off. From the paper's own endpoints, the unweighted population in the kept cells could be as high as 94/0.72 = 130.6 million at the strict cut-off and 220/0.57 = 386.0 million at the looser cut-off, even before adding discarded cells just below a cut-off. The procedure also equates the share of trees voting 'high' for a cell with the fraction of the aquifer inside that cell that is contaminated, two different quantities.
  - **Anchor (Results: Random forest modeling, `text`, `parsed/paper.md`):**
    > the probability of the concentration of arsenic in groundwater in a given 1 km2 cell exceeding
  - **Anchor (Results: Random forest modeling, `text`, `parsed/paper.md`):**
    > are simply the average of the votes or predictions of high or low values of each of the 10,001
  - **Anchor (Results: Regions and populations at risk, `text`, `parsed/paper.md`):**
    > probability as a first-order approximation of the proportion of an aquifer in that cell
  - **Anchor (Results: Regions and populations at risk, `text`, `parsed/paper.md`):**
    > containing high arsenic concentrations. Only cells exceeding the probability threshold (i.e.
  - **Anchor (Results: Regions and populations at risk, `text`, `parsed/paper.md`):**
    > 0.57 or 0.72) were considered. The global estimate of 94-220 million people potentially
  - **Anchor (Figure 4 caption, `text`, `parsed/paper.md`):**
    > Figure 4: Population in risk areas potentially containing aquifers with arsenic concentrations
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** The ticket overstates a disclosed, intentional definition as a derivation error and omits the authors' estimand. The authors state the cell population was reduced because arsenic heterogeneity is finer than the 1-km2 cells, explicitly take modelled probability as a first-order approximation of the proportion of the aquifer in the cell containing high arsenic, consider only cells exceeding the threshold, and warn in the Discussion that the approach is relatively discerning and/or conservative so estimates may be lower than earlier studies. Probability-weighted population within threshold-defined risk areas, sum over p>threshold of G*p, is therefore the authors' defined quantity (expected/proportion-weighted exposed population inside the risk areas), not a mistaken attempt at either of the reviewer's two estimands. The reviewer's 130.6 and 386.0 million figures are only extreme bounds obtained by assuming the population-weighted mean probability among kept cells equals the threshold; they do not show an arithmetic error, and the aquifer-proportion step is presented openly as a first-order approximation, not hidden as a measured fraction. Truncation conservatism is likewise already addressed by the authors.
  - **Anchor (Results: Regions and populations at risk, `text`, `parsed/paper.md`):**
    > probability as a first-order approximation of the proportion of an aquifer in that cell
  - **Anchor (Results: Regions and populations at risk, `text`, `parsed/paper.md`):**
    > containing high arsenic concentrations. Only cells exceeding the probability threshold (i.e.
  - **Anchor (Results: Regions and populations at risk, `text`, `parsed/paper.md`):**
    > 0.57 or 0.72) were considered. The global estimate of 94-220 million people potentially
  - **Anchor (Discussion, `text`, `parsed/paper.md`):**
    > Our approach in the risk assessment of potentially affected population is relatively discerning
  - **Anchor (Discussion, `text`, `parsed/paper.md`):**
    > and/or conservative. As such, the resulting population estimates may in some cases be lower
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `DEFENDED`
  - **Rationale:** Defended on narrower grounds than the R1 arithmetic bounds. The R2 point goes to disclosure of a formula, but three statements in the paper itself show the formula was then mislabelled and mis-identified. First, the text calls the score model uncertainty inherent in the vote probabilities, says each tree votes yes/no for the whole cell from that cell's predictors, and says the cell population was reduced by that uncertainty; the only bridge to a within-cell contaminated share is finer-scale heterogeneity and the words 'we can take', with no calibration of tree-vote share against sub-cell sampling. Disclosure of an uncalibrated bridge does not make vote share a measured aquifer fraction, and it conflicts with the plain labels 'potentially exposed' people and population in risk areas. Second, the 0.57/0.72 gates are not aquifer-share criteria at all: the paper places them where sensitivity equals specificity, or PPV equals NPV, on the full point dataset, so a classification-balancing rule for sampled points is reused as an eligibility rule for residents. Third, the USA illustration in the Discussion gives the gate's paper-internal scale: retaining 0.2-2% of national area gives at most 0.21 million versus a 2.1 million whole-country predecessor. The new script likewise shows a material weighted/unweighted gap for every mean kept probability below 1, not only at the endpoint bound. The flaw is therefore the estimand/identification mismatch, not a multiplication slip.
  - **Anchor (Results: Random forest modeling, `text`, `parsed/paper.md`):**
    > The uncertainty of the model is inherent in the probabilities themselves, since they
  - **Anchor (Results: Random forest modeling, `text`, `parsed/paper.md`):**
    > trees grown. That is, each tree casts a vote of 0 or 1 (‘no’ or ‘yes’ to As >10 μg/L) for each cell
  - **Anchor (Results: Regions and populations at risk, `text`, `parsed/paper.md`):**
    > cell was reduced by the uncertainty of the cell’s prediction, which is justified based on the
  - **Anchor (Results: Regions and populations at risk, `text`, `parsed/paper.md`):**
    > much finer scale than that of the 1-km2 resolution of the arsenic hazard map. Since the arsenic
  - **Anchor (Results: Regions and populations at risk, `text`, `parsed/paper.md`):**
    > prediction for a cell represents the average outcome for that cell, we can take the modeled
  - **Anchor (Results: Regions and populations at risk, `text`, `parsed/paper.md`):**
    > Probability threshold values of 0.57 from the sensitivity-specificity comparison and 0.72 from
  - **Anchor (Results: Regions and populations at risk, `text`, `parsed/paper.md`):**
    > the PPV-NPV comparison were found using the full dataset (combined training and test
  - **Anchor (Figure 4 caption, `text`, `parsed/paper.md`):**
    > >10 μg/L using probability cutoffs of (a) 0.57, at which sensitivity and specificity are equal
  - **Anchor (Discussion, `text`, `parsed/paper.md`):**
    > criterion left only 0.2-2% of the area of the country over which to sum the potentially affected
  - **Anchor (Discussion, `text`, `parsed/paper.md`):**
    > population (≤0.21 million, this study). In a previous arsenic risk assessment of the USA(31), the
  - **Anchor (Discussion, `text`, `parsed/paper.md`):**
    > entire country was used to estimate affected population (2.1 million), that is, not only the
  - **Verification Command (`analysis`):** `python3 - << 'PY'
# Hardcoded numbers printed in the paper: USA illustration in Discussion
# (at most 0.21 million retained-area estimate vs 2.1 million whole-country
# predecessor; retained area 0.2-2%) and totals 94 / 220 million.
usa_this = 0.21
usa_previous = 2.1
print(f"USA example: retained area 0.2-2% of country; this-study population <= {usa_this} million vs previous whole-country {usa_previous} million; ratio = {usa_this/usa_previous:.4f} (at most {(usa_this/usa_previous)*100:.1f}% of previous figure, at least {usa_previous/usa_this:.1f}x lower)")
for mean_p in [0.6, 0.7, 0.8, 0.9]:
    print(f"mean kept probability {mean_p:.1f}: unweighted/weighted = {1/mean_p:.4f} (+{(1/mean_p-1)*100:.1f}%); loose-endpoint (220M) unweighted equivalent = {220/mean_p:.2f} million; strict-endpoint (94M) equivalent = {94/mean_p:.2f} million")
print(f"gate discontinuity: 10000 groundwater users in one cell jump from counted 0 at p=0.569 to counted {10000*0.571:.0f} at p=0.571")
PY` (exit `0` — USA ratio 0.2100/2.1000 = 0.1000 (at most 10.0%, at least 10.0x lower); mean-kept-probability uplifts +66.7% at 0.6, +42.9% at 0.7, +25.0% at 0.8, +11.1% at 0.9 (loose equivalents 366.67, 314.29, 275.00, 244.44 million); gate jump 0 to 5710 counted for 10000 users moving p=0.569 to 0.571.)
- **R4 — `meta_reviewer` (muse-ember-1.1-max):** `DEFENDED` → `CONSENSUS_FLAW`
  - **Rationale:** Terminal decision: CONSENSUS_FLAW on the narrowed, defended grounds, not on a simple multiplication slip. The Round 2 challenge correctly notes that the authors disclose a probability-weighted, threshold-gated formula and call it conservative, but disclosure does not cure the identification and labelling mismatch documented in the paper itself. (1) The score is defined as model uncertainty: the average of 0/1 votes from 10,001 trees for the whole cell given its predictors, and the cell population was 'reduced by the uncertainty of the cell's prediction'. The only bridge to treating that vote share as the proportion of the aquifer inside the cell containing high arsenic is finer-scale heterogeneity plus 'we can take' modelled probability as a first-order approximation, with no calibration of vote share against sub-cell sampling. Vote share across trees and within-cell contaminated aquifer fraction are different quantities. (2) The 0.57 and 0.72 gates are not aquifer-share or exposure criteria: they are placed where sensitivity equals specificity, or PPV equals NPV, on the full sampled-point dataset, then reused as eligibility rules for residents, creating a discontinuity at the gate and discarding all just-below-threshold cells. (3) The resulting quantity sum over p>threshold of G*p is therefore neither the number of groundwater-using people in risk-area cells (which would count kept cells in full) nor the expected exposed population summed over all cells (which would keep weighting but drop the gate), yet it is labelled as people potentially exposed / population in risk areas and as the most accurate global estimate. The standalone script confirms materiality for every mean kept probability below 1 (unweighted equivalents exceed reported by 11.1% at mean p=0.9 up to 66.7% at p=0.6; endpoint bounds 130.56m at 0.72 and 385.96m at 0.57), and the paper's own USA illustration shows the gate's scale (at most 0.21m on 0.2-2% of area versus 2.1m whole-country predecessor). A disclosed, conservative intention explains the direction the authors expected; it does not establish that the gated, uncertainty-weighted count measures the labelled exposed population. Hence the flaw is conclusively established; neither WITHDRAWN nor DEADLOCKED is warranted.
  - **Anchor (Results: Random forest modeling, `text`, `parsed/paper.md`):**
    > The uncertainty of the model is inherent in the probabilities themselves, since they
  - **Anchor (Results: Random forest modeling, `text`, `parsed/paper.md`):**
    > are simply the average of the votes or predictions of high or low values of each of the 10,001
  - **Anchor (Results: Random forest modeling, `text`, `parsed/paper.md`):**
    > trees grown. That is, each tree casts a vote of 0 or 1 (‘no’ or ‘yes’ to As >10 μg/L) for each cell
  - **Anchor (Results: Regions and populations at risk, `text`, `parsed/paper.md`):**
    > cell was reduced by the uncertainty of the cell’s prediction, which is justified based on the
  - **Anchor (Results: Regions and populations at risk, `text`, `parsed/paper.md`):**
    > prediction for a cell represents the average outcome for that cell, we can take the modeled
  - **Anchor (Results: Regions and populations at risk, `text`, `parsed/paper.md`):**
    > probability as a first-order approximation of the proportion of an aquifer in that cell
  - **Anchor (Results: Regions and populations at risk, `text`, `parsed/paper.md`):**
    > containing high arsenic concentrations. Only cells exceeding the probability threshold (i.e.
  - **Anchor (Results: Regions and populations at risk, `text`, `parsed/paper.md`):**
    > 0.57 or 0.72) were considered. The global estimate of 94-220 million people potentially
  - **Anchor (Results: Regions and populations at risk, `text`, `parsed/paper.md`):**
    > Probability threshold values of 0.57 from the sensitivity-specificity comparison and 0.72 from
  - **Anchor (Results: Regions and populations at risk, `text`, `parsed/paper.md`):**
    > the PPV-NPV comparison were found using the full dataset (combined training and test
  - **Anchor (Figure 4 caption, `text`, `parsed/paper.md`):**
    > Figure 4: Population in risk areas potentially containing aquifers with arsenic concentrations
  - **Anchor (Discussion, `text`, `parsed/paper.md`):**
    > Our approach in the risk assessment of potentially affected population is relatively discerning
  - **Anchor (Discussion, `text`, `parsed/paper.md`):**
    > criterion left only 0.2-2% of the area of the country over which to sum the potentially affected
  - **Anchor (Discussion, `text`, `parsed/paper.md`):**
    > population (≤0.21 million, this study). In a previous arsenic risk assessment of the USA(31), the
  - **Anchor (Discussion, `text`, `parsed/paper.md`):**
    > entire country was used to estimate affected population (2.1 million), that is, not only the
  - **Verification Command (`analysis`):** `python3 - << 'PY'
usa_this = 0.21
usa_previous = 2.1
print(f"USA example: retained area 0.2-2% of country; this-study population <= {usa_this} million vs previous whole-country {usa_previous} million; ratio = {usa_this/usa_previous:.4f} (at most {(usa_this/usa_previous)*100:.1f}% of previous figure, at least {usa_previous/usa_this:.1f}x lower)")
for reported_million, cutoff in [(94, 0.72), (220, 0.57)]:
    print(f"reported={reported_million} million at cutoff {cutoff}: unweighted risk-area population is between {reported_million} and {reported_million/cutoff:.2f} million")
for mean_p in [0.6, 0.7, 0.8, 0.9]:
    print(f"mean kept probability {mean_p:.1f}: unweighted/weighted = {1/mean_p:.4f} (+{(1/mean_p-1)*100:.1f}%); loose-endpoint (220M) unweighted equivalent = {220/mean_p:.2f} million; strict-endpoint (94M) equivalent = {94/mean_p:.2f} million")
print(f"gate discontinuity: 10000 groundwater users in one cell jump from counted 0 at p=0.569 to counted {10000*0.571:.0f} at p=0.571")
PY` (exit `0` — USA ratio 0.2100/2.1000 = 0.1000 (at most 10.0% of previous figure, at least 10.0x lower); unweighted risk-area population between 94 and 130.56 million at cutoff 0.72 and between 220 and 385.96 million at cutoff 0.57; mean kept probability uplifts +66.7% at 0.6 (366.67m loose / 156.67m strict), +42.9% at 0.7 (314.29m / 134.29m), +25.0% at 0.8 (275.00m / 117.50m), +11.1% at 0.9 (244.44m / 104.44m); gate jump 0 to 5710 counted for 10000 users moving p=0.569 to 0.571.)

### [HIGH] The 0.72 cut-off rests on a prevalence-specific equality that does not transfer to the global map (`tkt_44e28832b077`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The 0.72 cut-off was selected as the point where the positive predictive value (of cells predicted high, the share truly high) equals the negative predictive value (of cells predicted low, the share truly low) in the compiled dataset. Both quantities depend strongly on prevalence, the share of truly high cells: at the dataset prevalence of about 22% and the Table 1 sensitivity and specificity, the values are 0.59 and 0.93 at a 0.50 cut-off, but if prevalence were 10% they would be about 0.36 and 0.97, and at 5% about 0.21 and 0.99, even with the model's sensitivity and specificity unchanged. The compiled measurements come from studies of known and suspected areas rather than a representative sample of global land cells, so an equality tuned to that sample prevalence gives no reason to expect equality, or a meaningful risk boundary, when the cut-off is applied to every 1-square-kilometre cell on Earth. The lower endpoint of the headline range, 94 million, is defined by this cut-off.

**Evidence Anchors:**
- **Location:** Results: Random forest modeling (`text`, file `parsed/paper.md`)
> of only 22% in the dataset, the model performs well in predicting both high values (sensitivity:
- **Location:** Results: Regions and populations at risk (`text`, file `parsed/paper.md`)
> Probability threshold values of 0.57 from the sensitivity-specificity comparison and 0.72 from
- **Location:** Results: Regions and populations at risk (`text`, file `parsed/paper.md`)
> the PPV-NPV comparison were found using the full dataset (combined training and test
- **Location:** Figure 4 caption (`text`, file `parsed/paper.md`)
> (inset) as applied to the full (training and test) dataset, and (g) 0.72, at which PPV and NPV are
- **Location:** Table 1 (`table`, file `parsed/paper.md`)
> Positive Predictive Value: 0.59
- **Location:** Table 1 (`table`, file `parsed/paper.md`)
> Negative Predictive Value: 0.93
- **Location:** Table 1 (`table`, file `parsed/paper.md`)
> Prevalence: 0.22

**Math / Logic Trace:**

With sensitivity Se=0.785880 and specificity Sp=0.846880 from Table 1, Bayes' rule gives PPV = Se*pi/[Se*pi+(1-Sp)(1-pi)] and NPV = Sp(1-pi)/[Sp(1-pi)+(1-Se)pi] as functions of prevalence pi. At the exact sample prevalence pi=2592/11696=0.221614 this reproduces Table 1 (PPV=0.5937, NPV=0.9328). Holding Se and Sp fixed, pi=0.10 gives PPV=0.3632, NPV=0.9727; pi=0.05 gives 0.2127 and 0.9869; pi=0.037 gives 0.1647 and 0.9904. The PPV-NPV gap therefore widens dramatically as prevalence falls, and the cut-off at which PPV=NPV shifts with pi. The 0.72 value was found on the full compiled dataset (sample prevalence about 0.22), so its defining equality is a property of that sample mix, not of global cells, whose high-arsenic prevalence the study-sample mix does not estimate.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The 0.72 cut-off was selected as the point where the positive predictive value (of cells predicted high, the share truly high) equals the negative predictive value (of cells predicted low, the share truly low) in the compiled dataset. Both quantities depend strongly on prevalence, the share of truly high cells: at the dataset prevalence of about 22% and the Table 1 sensitivity and specificity, the values are 0.59 and 0.93 at a 0.50 cut-off, but if prevalence were 10% they would be about 0.36 and 0.97, and at 5% about 0.21 and 0.99, even with the model's sensitivity and specificity unchanged. The compiled measurements come from studies of known and suspected areas rather than a representative sample of global land cells, so an equality tuned to that sample prevalence gives no reason to expect equality, or a meaningful risk boundary, when the cut-off is applied to every 1-square-kilometre cell on Earth. The lower endpoint of the headline range, 94 million, is defined by this cut-off.
  - **Anchor (Results: Random forest modeling, `text`, `parsed/paper.md`):**
    > of only 22% in the dataset, the model performs well in predicting both high values (sensitivity:
  - **Anchor (Results: Regions and populations at risk, `text`, `parsed/paper.md`):**
    > Probability threshold values of 0.57 from the sensitivity-specificity comparison and 0.72 from
  - **Anchor (Results: Regions and populations at risk, `text`, `parsed/paper.md`):**
    > the PPV-NPV comparison were found using the full dataset (combined training and test
  - **Anchor (Figure 4 caption, `text`, `parsed/paper.md`):**
    > (inset) as applied to the full (training and test) dataset, and (g) 0.72, at which PPV and NPV are
  - **Anchor (Table 1, `table`, `parsed/paper.md`):**
    > Positive Predictive Value: 0.59
  - **Anchor (Table 1, `table`, `parsed/paper.md`):**
    > Negative Predictive Value: 0.93
  - **Anchor (Table 1, `table`, `parsed/paper.md`):**
    > Prevalence: 0.22
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. With Table 1 sensitivity 0.785880 and specificity 0.846880, Bayes' rule reproduces PPV 0.5937 and NPV 0.9328 at the exact sample prevalence 2592/11696=0.221614, but holding sensitivity and specificity fixed gives PPV 0.3632 and NPV 0.9727 at prevalence 0.10 and PPV 0.2127 and NPV 0.9869 at prevalence 0.05. The PPV-NPV equality defining the 0.72 cutoff is therefore a prevalence-specific property of the compiled full dataset (about 22% high), not a transferable global boundary. The paper scopes the equality to the full dataset yet applies 0.72 to every global 1-km2 cell as a statistically determined cutoff defining the 94 million lower endpoint, and neither the Discussion nor any footnote or table addresses prevalence transfer or establishes that the study-compiled sample prevalence represents global land cells. No valid defense was found.
  - **Anchor (Results: Random forest modeling, `text`, `parsed/paper.md`):**
    > of only 22% in the dataset, the model performs well in predicting both high values (sensitivity:
  - **Anchor (Results: Regions and populations at risk, `text`, `parsed/paper.md`):**
    > Probability threshold values of 0.57 from the sensitivity-specificity comparison and 0.72 from
  - **Anchor (Results: Regions and populations at risk, `text`, `parsed/paper.md`):**
    > the PPV-NPV comparison were found using the full dataset (combined training and test
  - **Anchor (Figure 4 caption, `text`, `parsed/paper.md`):**
    > (inset) as applied to the full (training and test) dataset, and (g) 0.72, at which PPV and NPV are
  - **Anchor (Table 1, `table`, `parsed/paper.md`):**
    > Positive Predictive Value: 0.59
  - **Anchor (Table 1, `table`, `parsed/paper.md`):**
    > Negative Predictive Value: 0.93
  - **Anchor (Table 1, `table`, `parsed/paper.md`):**
    > Prevalence: 0.22
  - **Anchor (Results: Random forest modeling, `text`, `parsed/paper.md`):**
    > We aggregated data from nearly 80 studies of arsenic in groundwater (see Table S1 for


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (4)

### [HIGH] Random test split measures prediction inside sampled areas, not in unsampled areas (`tkt_8eccf39c1a2e`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper reports held-out performance in Table 1 (AUC 0.89, sensitivity 0.79, specificity 0.85 at a 0.50 cutoff) from a test set described as 20% of the data randomly selected while maintaining the relative distribution of high and low values. The training and test units are 1 km2 pixels averaged from the same compiled studies, so test pixels commonly lie in the same study areas and aquifers as nearby training pixels and share very similar soil, climate and terrain values. That design checks interpolation inside already-sampled areas. It does not check extrapolation to the data-poor areas the global map is used for - the paper itself names elevated-hazard areas where little concentration data exist, such as parts of Central Asia, the Sahel and the Arctic. No geographically blocked or leave-one-study/region-out validation is reported in the main text, so the Table 1 accuracy figures are expected to overstate accuracy in unsampled regions. This weakens the claim that the model predicts high and low arsenic well across the globe; it does not by itself overturn the map.

**Evidence Anchors:**
- **Location:** Results: Random forest modeling (`text`, file `parsed/paper.md`)
> The performance of the random forest model on the test dataset (20% of the data, which was
- **Location:** Results: Random forest modeling (`text`, file `parsed/paper.md`)
> randomly selected while maintaining the relative distribution of high and low values) is
- **Location:** Results: Random forest modeling (`text`, file `parsed/paper.md`)
> resulted in more than 55,000 arsenic data points for use in modeling based on groundwater
- **Location:** Results: Regions and populations at risk (`text`, file `parsed/paper.md`)
> hazard where little concentration data exist include parts of Central Asia, particularly
- **Location:** Table 1 (`table`, file `parsed/paper.md`)
> AUC: 0.89

**Math / Logic Trace:**

1) The modelling units are 1 km2 pixels averaged from nearly 80 studies (more than 55,000 points; Table 1's test total of 11,696 is exactly 20% of an implied 58,480 aggregated points). 2) The split is stated to be random selection maintaining the high/low distribution - i.e. pixels are assigned to train/test irrespective of location or source study. 3) Neighbouring pixels from the same study area share aquifer conditions and almost identical values of the smooth climate, soil and terrain predictors, so train and test pixels are not independent samples of new territory. 4) The resulting map is applied globally, including to areas the paper flags as having little concentration data. A random split therefore estimates accuracy for filling gaps inside sampled areas, which is an easier task than predicting in unsampled areas; the Table 1 figures (sensitivity 0.79, specificity 0.85, AUC 0.89) cannot be read as validated accuracy for those data-poor areas. The size of the optimism cannot be computed from the workspace files (no pixel coordinates or replication data are present), which is why this is classified major rather than critical.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper reports held-out performance in Table 1 (AUC 0.89, sensitivity 0.79, specificity 0.85 at a 0.50 cutoff) from a test set described as 20% of the data randomly selected while maintaining the relative distribution of high and low values. The training and test units are 1 km2 pixels averaged from the same compiled studies, so test pixels commonly lie in the same study areas and aquifers as nearby training pixels and share very similar soil, climate and terrain values. That design checks interpolation inside already-sampled areas. It does not check extrapolation to the data-poor areas the global map is used for - the paper itself names elevated-hazard areas where little concentration data exist, such as parts of Central Asia, the Sahel and the Arctic. No geographically blocked or leave-one-study/region-out validation is reported in the main text, so the Table 1 accuracy figures are expected to overstate accuracy in unsampled regions. This weakens the claim that the model predicts high and low arsenic well across the globe; it does not by itself overturn the map.
  - **Anchor (Results: Random forest modeling, `text`, `parsed/paper.md`):**
    > The performance of the random forest model on the test dataset (20% of the data, which was
  - **Anchor (Results: Random forest modeling, `text`, `parsed/paper.md`):**
    > randomly selected while maintaining the relative distribution of high and low values) is
  - **Anchor (Results: Random forest modeling, `text`, `parsed/paper.md`):**
    > resulted in more than 55,000 arsenic data points for use in modeling based on groundwater
  - **Anchor (Results: Regions and populations at risk, `text`, `parsed/paper.md`):**
    > hazard where little concentration data exist include parts of Central Asia, particularly
  - **Anchor (Table 1, `table`, `parsed/paper.md`):**
    > AUC: 0.89

### [HIGH] Deep-water check is not shown to be free of deep training measurements (`tkt_46ec3b48b3c7`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** For modelling, the authors used groundwater samples 'not known to originate from greater than 100 m depth' - that screen removes samples known to be deep but keeps samples whose depth is unknown, and the Discussion notes that depth information is often not available. The deep-water check is then described as a model that 'was not trained on any measurements from these depths' applied to over 49,000 points from known depths greater than 100 m (average 562 m, standard deviation 623 m), performing 'quite well' with a single pooled AUC of 0.77. Unknown-depth training samples cannot be certified shallow, so the check is not a clean test of predicting a wholly unseen depth regime. In addition, one pooled ranking score over depths ranging from just over 100 m to kilometres, with no depth-band results reported in the Results text, does not by itself show that performance holds across deep ranges. This weakens the support for the deep-water claim (C4); the share of unknown-depth samples is not given in the main text, so the size of any contamination cannot be quantified here.

**Evidence Anchors:**
- **Location:** Results: Random forest modeling; Figure 1 caption (`text`, file `parsed/paper.md`)
> samples not known to originate from greater than 100 m depth (Figure 1).
- **Location:** Results: Random forest modeling (`text`, file `parsed/paper.md`)
> known depths greater than 100 m (average 562 m, standard deviation 623 m). Although the
- **Location:** Results: Random forest modeling (`text`, file `parsed/paper.md`)
> model was not trained on any measurements from these depths and the fact that only surface
- **Location:** Results: Random forest modeling (`text`, file `parsed/paper.md`)
> AUC of 0.77.
- **Location:** Discussion (`text`, file `parsed/paper.md`)
> is often not available. As such, we have relied on a statistical analysis of model performance

**Math / Logic Trace:**

Training inclusion rule as stated: include a sample unless it is known to come from >100 m, i.e. included set = {known depth <=100 m} union {depth unknown}. The deep-validation set is {known depth >100 m}. The statement 'not trained on any measurements from these depths' requires the second component {depth unknown} to contain no truly deep (>100 m) samples. Nothing in the main text establishes that: the Discussion states depth information is often not available, and no count of unknown-depth training samples is given. Excluding known-deep samples therefore does not logically imply excluding all deep samples, so the deep test is not shown to be depth-clean. Separately, the only deep-performance figure reported in Results is one pooled AUC (0.77) over a very wide depth range (mean 562 m, SD 623 m); AUC is a ranking measure and a pooled value can mask poor performance in a depth sub-range, and no sensitivity, specificity or depth-stratified figures are given in the Results text to rule that out.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** For modelling, the authors used groundwater samples 'not known to originate from greater than 100 m depth' - that screen removes samples known to be deep but keeps samples whose depth is unknown, and the Discussion notes that depth information is often not available. The deep-water check is then described as a model that 'was not trained on any measurements from these depths' applied to over 49,000 points from known depths greater than 100 m (average 562 m, standard deviation 623 m), performing 'quite well' with a single pooled AUC of 0.77. Unknown-depth training samples cannot be certified shallow, so the check is not a clean test of predicting a wholly unseen depth regime. In addition, one pooled ranking score over depths ranging from just over 100 m to kilometres, with no depth-band results reported in the Results text, does not by itself show that performance holds across deep ranges. This weakens the support for the deep-water claim (C4); the share of unknown-depth samples is not given in the main text, so the size of any contamination cannot be quantified here.
  - **Anchor (Results: Random forest modeling; Figure 1 caption, `text`, `parsed/paper.md`):**
    > samples not known to originate from greater than 100 m depth (Figure 1).
  - **Anchor (Results: Random forest modeling, `text`, `parsed/paper.md`):**
    > known depths greater than 100 m (average 562 m, standard deviation 623 m). Although the
  - **Anchor (Results: Random forest modeling, `text`, `parsed/paper.md`):**
    > model was not trained on any measurements from these depths and the fact that only surface
  - **Anchor (Results: Random forest modeling, `text`, `parsed/paper.md`):**
    > AUC of 0.77.
  - **Anchor (Discussion, `text`, `parsed/paper.md`):**
    > is often not available. As such, we have relied on a statistical analysis of model performance

### [MEDIUM] Tree vote shares are presented as probabilities without a calibration check (`tkt_e5afc98938e2`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Figure 2 is described as indicating the probability of arsenic exceeding 10 ug/L in a given 1 km2 cell, and the text explains that these probabilities are simply the average of the votes of 10,001 trees. A vote share is a model score; whether it matches the real-world frequency of high arsenic requires a calibration check comparing predicted scores with observed frequencies across the score range. The validations reported in the main text - AUC 0.89, which measures ranking, and sensitivity/specificity at a single 0.50 cutoff in Table 1 - do not provide that check: neither constrains whether a cell scored 0.80 is actually high about 80% of the time. No calibration or reliability assessment is reported in the main text. The map values are therefore validated, at most, as relative scores for ranking and classification, not as verified probabilities as labelled; this distorts the stated meaning of the hazard map even if its ranking remains useful.

**Evidence Anchors:**
- **Location:** Results: Random forest modeling (Figure 2 description) (`text`, file `parsed/paper.md`)
> the probability of the concentration of arsenic in groundwater in a given 1 km2 cell exceeding
- **Location:** Results: Random forest modeling (`text`, file `parsed/paper.md`)
> are simply the average of the votes or predictions of high or low values of each of the 10,001
- **Location:** Results: Random forest modeling (`text`, file `parsed/paper.md`)
> trees grown. That is, each tree casts a vote of 0 or 1 (‘no’ or ‘yes’ to As >10 μg/L) for each cell
- **Location:** Table 1 (`table`, file `parsed/paper.md`)
> AUC: 0.89
- **Location:** Table 1 (`table`, file `parsed/paper.md`)
> Sensitivity: 0.79

**Math / Logic Trace:**

By the paper's own definition the mapped 'probability' is the fraction of 10,001 trees voting 1 (As >10 ug/L). Treating that fraction as an empirical probability requires calibration: for cells given score s, the observed fraction high should be approximately s, for all s. AUC depends only on the ordering of scores and is unchanged by any monotone re-scaling of the scores, so AUC=0.89 places no constraint on calibration. Sensitivity 0.79 and specificity 0.85 at the single 0.50 cutoff in Table 1 likewise only count cells above/below 0.50. Hence the reported validation cannot establish that the vote shares equal real-world frequencies, and no reliability-bin/calibration comparison is reported in the main text. The derivation 'vote share = probability of exceedance in the cell' is therefore unvalidated as stated.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Figure 2 is described as indicating the probability of arsenic exceeding 10 ug/L in a given 1 km2 cell, and the text explains that these probabilities are simply the average of the votes of 10,001 trees. A vote share is a model score; whether it matches the real-world frequency of high arsenic requires a calibration check comparing predicted scores with observed frequencies across the score range. The validations reported in the main text - AUC 0.89, which measures ranking, and sensitivity/specificity at a single 0.50 cutoff in Table 1 - do not provide that check: neither constrains whether a cell scored 0.80 is actually high about 80% of the time. No calibration or reliability assessment is reported in the main text. The map values are therefore validated, at most, as relative scores for ranking and classification, not as verified probabilities as labelled; this distorts the stated meaning of the hazard map even if its ranking remains useful.
  - **Anchor (Results: Random forest modeling (Figure 2 description), `text`, `parsed/paper.md`):**
    > the probability of the concentration of arsenic in groundwater in a given 1 km2 cell exceeding
  - **Anchor (Results: Random forest modeling, `text`, `parsed/paper.md`):**
    > are simply the average of the votes or predictions of high or low values of each of the 10,001
  - **Anchor (Results: Random forest modeling, `text`, `parsed/paper.md`):**
    > trees grown. That is, each tree casts a vote of 0 or 1 (‘no’ or ‘yes’ to As >10 μg/L) for each cell
  - **Anchor (Table 1, `table`, `parsed/paper.md`):**
    > AUC: 0.89
  - **Anchor (Table 1, `table`, `parsed/paper.md`):**
    > Sensitivity: 0.79

### [LOW] Table 1 Cohen's kappa does not match the counts in Table 1 (`tkt_09d86dc598b6`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Recomputing every Table 1 statistic from the confusion-matrix counts (true negatives 7710, false positives 1394, false negatives 555, true positives 2037) reproduces all reported values at two decimal places: sensitivity 0.786 rounds to 0.79, specificity 0.847 to 0.85, prevalence 0.222 to 0.22, balanced accuracy 0.816 to 0.82, positive predictive value 0.594 to 0.59 and negative predictive value 0.933 to 0.93. Cohen's kappa, however, is 0.567109, which rounds to 0.57, not the reported 0.55 - a gap of 0.017, larger than the maximum 0.005 that rounding to two decimal places can explain. The same 0.55 figure is repeated in the text for the claim that reducing the predictors from 52 to 11 left kappa unchanged, so that part of the claim is also misstated for the final model. The error slightly understates agreement and does not by itself change any conclusion.

**Evidence Anchors:**
- **Location:** Table 1 (`table`, file `parsed/paper.md`)
> | Predicted As ≤ 10 μg/L | 7710 |  | 555 |
- **Location:** Table 1 (`table`, file `parsed/paper.md`)
> | Predicted As > 10 μg/L | 1394 |  | 2037 |
- **Location:** Table 1 (`table`, file `parsed/paper.md`)
> Cohen’s kappa: 0.55
- **Location:** Results: Random forest modeling (`text`, file `parsed/paper.md`)
> statistic (0.55) remained unchanged.

**Math / Logic Trace:**

From Table 1 counts TN=7710, FP=1394, FN=555, TP=2037 (N=11696): sensitivity=2037/2592=0.785880, specificity=7710/9104=0.846880, prevalence=2592/11696=0.221614, balanced accuracy=(0.785880+0.846880)/2=0.816380, PPV=2037/3431=0.593704, NPV=7710/8265=0.932849 - all round to the reported values. For kappa, observed agreement p_o=(7710+2037)/11696=9747/11696=0.833362; expected agreement p_e=((2592*3431)+(9104*8265))/11696^2=84137712/136796416=0.615058; kappa=(p_o-p_e)/(1-p_e)=0.567109, i.e. 0.57 at two decimal places, not 0.55. The reported 0.55 is also repeated in the Results text ('statistic (0.55) remained unchanged') for the 52-to-11 variable comparison, so both occurrences are inconsistent with Table 1's own counts.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Recomputing every Table 1 statistic from the confusion-matrix counts (true negatives 7710, false positives 1394, false negatives 555, true positives 2037) reproduces all reported values at two decimal places: sensitivity 0.786 rounds to 0.79, specificity 0.847 to 0.85, prevalence 0.222 to 0.22, balanced accuracy 0.816 to 0.82, positive predictive value 0.594 to 0.59 and negative predictive value 0.933 to 0.93. Cohen's kappa, however, is 0.567109, which rounds to 0.57, not the reported 0.55 - a gap of 0.017, larger than the maximum 0.005 that rounding to two decimal places can explain. The same 0.55 figure is repeated in the text for the claim that reducing the predictors from 52 to 11 left kappa unchanged, so that part of the claim is also misstated for the final model. The error slightly understates agreement and does not by itself change any conclusion.
  - **Anchor (Table 1, `table`, `parsed/paper.md`):**
    > | Predicted As ≤ 10 μg/L | 7710 |  | 555 |
  - **Anchor (Table 1, `table`, `parsed/paper.md`):**
    > | Predicted As > 10 μg/L | 1394 |  | 2037 |
  - **Anchor (Table 1, `table`, `parsed/paper.md`):**
    > Cohen’s kappa: 0.55
  - **Anchor (Results: Random forest modeling, `text`, `parsed/paper.md`):**
    > statistic (0.55) remained unchanged.


## Withdrawn Appendix (`WITHDRAWN` — 1)

Preserved for precision auditing, false-positive analysis, and prompt tuning.

<details>
<summary>Expand 1 withdrawn ticket(s)</summary>

### [LOW] Regional shares (94% Asia vs 85-90% South Asia plus China) are inconsistent at face value (`tkt_2c309225fa66`)

- **Verdict:** `WITHDRAWN`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The abstract states that 94% of the potentially exposed population is in Asia, the Results text states that 85-90% is in South Asia, and the Discussion gives China alone at 4.3-12.1 million people. China is in Asia but not in South Asia, so Asia's share must be at least South Asia plus China. In whichever cut-off scenario South Asia accounts for 90% of the total, South Asia plus China alone reaches at least 94.6% of the 94 million strict-cut-off total (China 4.3 million) or 95.5% of the 220 million loose-cut-off total (China 12.1 million), already above the stated 94% for all of Asia before counting Southeast or Central Asia. At least one of the regional percentages therefore needs correction, although this does not by itself change the global total.

**Evidence Anchors:**
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> concentrations in groundwater, the vast majority being in Asia (94%). Since groundwater is
- **Location:** Results: Regions and populations at risk (`text`, file `parsed/paper.md`)
> The resulting global arsenic risk assessment indicates that approximately 94-220 million
- **Location:** Results: Regions and populations at risk (`text`, file `parsed/paper.md`)
> people around the world (of which 85-90% are in South Asia) are potentially exposed to high
- **Location:** Discussion (`text`, file `parsed/paper.md`)
> case, for example, in a previous study of China that estimated 19.6 million people being
- **Location:** Discussion (`text`, file `parsed/paper.md`)
> affected in the country(21), whereas our estimate is considerably lower at 4.3-12.1 million.

**Math / Logic Trace:**

China figures pair monotonically with global totals: the stricter 0.72 cut-off keeps a subset of cells, so its scenario is the 94 million total with the smaller China figure 4.3 million, and the looser 0.57 scenario is 220 million with China 12.1 million. South Asia is a subset of Asia and China is disjoint from South Asia, so for a scenario with South Asia share s, Asia share >= s + China/total. At s=0.90: strict scenario >= 0.90 + 4.3/94 = 0.9457 (94.57%); loose scenario >= 0.90 + 12.1/220 = 0.9550 (95.50%). Both exceed the abstract's 94% Asia share, and any Southeast/Central Asian population only increases the Asia share further. (At s=0.85 the corresponding minima are 89.57% and 90.50%, shown in the script output for completeness.)

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The abstract states that 94% of the potentially exposed population is in Asia, the Results text states that 85-90% is in South Asia, and the Discussion gives China alone at 4.3-12.1 million people. China is in Asia but not in South Asia, so Asia's share must be at least South Asia plus China. In whichever cut-off scenario South Asia accounts for 90% of the total, South Asia plus China alone reaches at least 94.6% of the 94 million strict-cut-off total (China 4.3 million) or 95.5% of the 220 million loose-cut-off total (China 12.1 million), already above the stated 94% for all of Asia before counting Southeast or Central Asia. At least one of the regional percentages therefore needs correction, although this does not by itself change the global total.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > concentrations in groundwater, the vast majority being in Asia (94%). Since groundwater is
  - **Anchor (Results: Regions and populations at risk, `text`, `parsed/paper.md`):**
    > The resulting global arsenic risk assessment indicates that approximately 94-220 million
  - **Anchor (Results: Regions and populations at risk, `text`, `parsed/paper.md`):**
    > people around the world (of which 85-90% are in South Asia) are potentially exposed to high
  - **Anchor (Discussion, `text`, `parsed/paper.md`):**
    > case, for example, in a previous study of China that estimated 19.6 million people being
  - **Anchor (Discussion, `text`, `parsed/paper.md`):**
    > affected in the country(21), whereas our estimate is considerably lower at 4.3-12.1 million.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** The ticket does not prove an inconsistency from the printed figures. All inputs are rounded or coarse: the global total is given as approximately 94-220 million, Asia as an integer 94 percent, South Asia as a coarse 85-90 percent range, and China as 4.3-12.1 million without the text pairing each China figure to a specific threshold scenario or stating that the abstract 94 percent applies identically to both scenarios. The exact country/continent breakdowns in Tables S4 and S5 are not present in the workspace, so the scenario attaining the 90 percent endpoint cannot be verified. Treating the rounded 90 percent range endpoint as an exact scenario value (rather than, for example, a value near 89.5 percent rounding to a 90 percent range endpoint, which with China at about 4.6 percent of the strict total gives about 94.1 percent) and assuming the abstract percentage must hold scenario-by-scenario overstates the arithmetic. At most the wording is ambiguous and needs clarification; a verified numerical inconsistency is not established.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > concentrations in groundwater, the vast majority being in Asia (94%). Since groundwater is
  - **Anchor (Results: Regions and populations at risk, `text`, `parsed/paper.md`):**
    > The resulting global arsenic risk assessment indicates that approximately 94-220 million
  - **Anchor (Results: Regions and populations at risk, `text`, `parsed/paper.md`):**
    > people around the world (of which 85-90% are in South Asia) are potentially exposed to high
  - **Anchor (Discussion, `text`, `parsed/paper.md`):**
    > affected in the country(21), whereas our estimate is considerably lower at 4.3-12.1 million.
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `WITHDRAWN`
  - **Rationale:** Withdrawn because the R1 proof treated rounded range endpoints as exact scenario values. The invalidating evidence is the paper's own wording plus the new feasibility calculation in the VerificationCommand: the global figure is introduced as approximately 94-220 million, Asia is given only as an integer 94%, South Asia only as an 85-90% range, and China as 4.3-12.1 million, with Tables S4/S5 absent from the workspace and no sentence in the text pairing each endpoint to a threshold scenario or stating the 94% must hold exactly in both. Answering R2's rounding objection, the script constructs assignments consistent with every printed rounded value: strict scenario 89.5% South Asia + 4.5745% China + 0.3% other Asia = 94.3745% Asia (rounds to 94%), and loose scenario 85.0% + 5.5% + 3.5% other Asia = 94.0% Asia; the paper's Central and Southeast Asian hazard areas make a nonzero other-Asia term in the looser scenario numerically and geographically possible, though Tables S4/S5 would be needed to know the true values. That feasible assignment removes the claimed forced contradiction, so the R1 statement that at least one percentage must be wrong is not established from the printed figures alone. This withdrawal is limited to the proven-inconsistency claim, not a claim that the regional breakdown is verified.
  - **Anchor (Results: Regions and populations at risk, `text`, `parsed/paper.md`):**
    > The resulting global arsenic risk assessment indicates that approximately 94-220 million
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > concentrations in groundwater, the vast majority being in Asia (94%). Since groundwater is
  - **Anchor (Results: Regions and populations at risk, `text`, `parsed/paper.md`):**
    > people around the world (of which 85-90% are in South Asia) are potentially exposed to high
  - **Anchor (Discussion, `text`, `parsed/paper.md`):**
    > affected in the country(21), whereas our estimate is considerably lower at 4.3-12.1 million.
  - **Anchor (Results: Regions and populations at risk, `text`, `parsed/paper.md`):**
    > with most being located in Central, South and Southeast Asia, parts of Africa and North and
  - **Anchor (Results: Regions and populations at risk, `text`, `parsed/paper.md`):**
    > Of these, the Central Asian hazard areas are better constrained as evidenced by higher
  - **Verification Command (`analysis`):** `python3 - << 'PY'
# Hardcoded printed rounded inputs: totals 94 / 220 million, China 4.3 / 12.1 million,
# South Asia 85-90%, Asia 94%.
strict_total, strict_china = 94.0, 4.3
loose_total, loose_china = 220.0, 12.1
strict_asia = 89.5 + 100*strict_china/strict_total + 0.3
loose_asia = 85.0 + 100*loose_china/loose_total + 3.5
print(f"strict scenario: 89.5 + {100*strict_china/strict_total:.4f} + 0.3 = {strict_asia:.4f}% Asia, rounds to {round(strict_asia)}%")
print(f"loose scenario: 85.0 + {100*loose_china/loose_total:.4f} + 3.5 = {loose_asia:.4f}% Asia, rounds to {round(loose_asia)}%")
print(f"exact-endpoint minima for contrast: strict {90+100*strict_china/strict_total:.4f}%, loose {90+100*loose_china/loose_total:.4f}%")
print("Both printed rounded Asia values (94%) are attainable; treating 90% and 94% as exact scenario values was the invalidating assumption.")
PY` (exit `0` — Strict feasible assignment 89.5 + 4.5745 + 0.3 = 94.3745% Asia rounds to 94%; loose feasible assignment 85.0 + 5.5000 + 3.5 = 94.0000% Asia rounds to 94%; exact-endpoint minima for contrast are 94.5745% and 95.5000%.)

</details>
