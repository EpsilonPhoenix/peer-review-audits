# Audit Report: The coefficient of determination R-squared is more informative than SMAPE, MAE, MAPE, MSE and RMSE in regression analysis evaluation

## Executive Summary

- **Paper ID:** `10_7717_peerj_cs_623_b2351f9dd5`
- **Status:** `completed`
- **Authors:** Davide Chicco, Matthijs J. Warrens, Giuseppe Jurman
- **Year:** 2021
- **Venue:** PeerJ Computer Science
- **Discipline:** Physical Sciences
- **DOI:** `10.7717/peerj-cs.623`
- **PMCID:** `PMC8279135`
- **Paper Type:** `methodological`
- **Identification Strategy:** No causal identification strategy; methodological/predictive benchmarking. Mathematical analysis of regression evaluation metrics, deterministic synthetic use cases (UC1-UC5), and predictive models (Linear Regression, Decision Tree, Random Forest in R) evaluated on two medical datasets with shuffled random 80% train / 20% test splits repeated 100 times.
- **Generated At:** 2026-12-16 05:48:15 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 5 total (5 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 5 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 5 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Conclusions] (Tables: Table 1, Table 2, Table 3, Table 4): R-squared is more informative and truthful than SMAPE and lacks the interpretability limitations of MSE, RMSE, MAE and MAPE, so it should be used as the standard metric to evaluate regression analyses in any scientific domain.
  > MAPE. We therefore suggest the usage of R-squared as standard metric to evaluate
- **`C2`** [Abstract; Methods - Informativeness and R-squared and SMAPE]: MSE, RMSE, MAE and MAPE range from 0 to +infinity, so a single value (e.g. 0.7) does not reveal whether a regression is good or poor without knowing the ground-truth distribution or scale; in contrast non-negative R2 lies in [0,1] (1=perfect) and SMAPE in [0,2] (0=perfect, 2=worst), so values such as R2=0.8 or SMAPE=0.1 are directly interpretable regardless of scale.
  > MSE, MAE, and MAPE: values like R2 = 0.8 and SMAPE = 0.1, for example, clearly
- **`C3`** [Results and Discussion - Use Cases UC1-UC5, Table 1, Table 2 and Figure 1] (Tables: Table 1, Table 2): In synthetic use cases UC1-UC5, complementary normalized SMAPE (cnSMAPE) stays misleadingly high or insensitive to error magnitude/location while R2 falls, correctly signalling poor predictions: UC1 j=20 cnSMAPE=0.80 vs R2=0.2359; UC2 cnSMAPE=0.9 in all positions vs R2=0.995 (start), 0.6293 (middle), -0.0955 (end); UC3 wrong polynomial model at N=20 R2=-4.583919e10 vs cnSMAPE=0.5; UC4 constant prediction R2=-0.346 vs SMAPE=0.238 (cnSMAPE 88.1%); UC5 prediction (1,2,3,5,2) R2=0 vs cnSMAPE=0.89.
  > out of 100 are wrong, but still cnSMAPE is as high as 0.80, while R2 is 0.236, correctly
- **`C4`** [Results and Discussion - Medical Scenarios, Hepatitis dataset results, Table 3] (Tables: Table 3): On the Lichtinghagen hepatitis dataset (n=615), R2 ranking (Random Forests > Linear Regression > Decision Tree) matches MSE and RMSE and puts Random Forests first, whereas SMAPE and MAPE put Decision Tree first: R2 is 0.756 (RF), 0.535 (LR), 0.423 (DT) while SMAPE is 1.808 (RF), 1.840 (LR), 0.073 (DT), so R2 is presented as more reliable than SMAPE.
  > R-squared indicates a very good result for Random Forests (R2 = 0.756), and good
- **`C5`** [Results and Discussion - Obesity dataset, Obesity dataset results, Table 4; Conclusions] (Tables: Table 4): On the Palechor obesity dataset (n=2111), R2, MAE, MSE, RMSE and MAPE all rank Random Forests > Decision Tree > Linear Regression, while SMAPE alone swaps Decision Tree and Linear Regression for 2nd/3rd place, supporting R2 over SMAPE: R2 is 0.865 (RF), 0.426 (DT), 0.254 (LR) while SMAPE is 0.087 (RF), 0.326 (DT), 0.296 (LR).
  > coefficient of determination, MSE, RMSE, MAE and MAPE are identical: Random Forests

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_614347e89879` | `sample_drift` | `HIGH` | sec:methods | max_N=2111 | min_analysis_N=20 (-2091, -99.1%) | Unexplained sample size drop from 2111 (sec:methods) to 20 (sec:methods): drop of 2091 observations (99.1%) with no nearby exclusion/attrition explanation. (`2,111 individuals (sec:methods) -> N = 20 (sec:methods)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 5)

### [HIGH] Hepatitis SMAPE values in Table 3 are incompatible with the reported MAPE values (`tkt_4164caf0dc0f`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Table 3, Random Forests has a small average percentage error (MAPE 0.092) yet a near-worst SMAPE of 1.808, and Linear Regression has MAPE 0.197 yet SMAPE 1.840, while Decision Tree has MAPE 0.080 and SMAPE 0.073. Using the paper's own formulas, each SMAPE term can be at most twice the matching MAPE term, so over the same patients SMAPE cannot exceed twice MAPE: ceilings of 0.184 for Random Forests and 0.394 for Linear Regression. The reported values are roughly ten and five times those ceilings. Either the two scores were calculated on different patient sets, for example with the large healthy group (540 of 615 people) handled differently, or one calculation is wrong, and no such difference is disclosed. This removes the hepatitis example in which SMAPE supposedly calls Random Forests catastrophic and Decision Tree almost perfect.

**Evidence Anchors:**
- **Location:** Table 3, hepatitis results (Random Forests row) (`table`)
> | Random forests (RF) | 0.756 | 0.149 | 0.133 | 1.808 | 0.361 | 0.092 |
- **Location:** Table 3, hepatitis results (Linear Regression row) (`table`)
> | Linear regression (LR) | 0.535 | 0.283 | 0.260 | 1.840 | 0.498 | 0.197 |
- **Location:** Table 3, hepatitis results (Decision Tree row) (`table`)
> | Decision tree (DT) | 0.423 | 0.157 | 0.311 | 0.073 | 0.546 | 0.080 |
- **Location:** Results and Discussion - Hepatitis dataset results (`text`)
> SMAPE generates an excellent result for Decision Tree (SMAPE = 0.073), meaning almost
- **Location:** Results and Discussion - Hepatitis dataset results (`text`)
> perfect prediction, and poor results for Random Forests (SMAPE = 1.808) and Linear
- **Location:** Results and Discussion - Medical Scenarios, Hepatitis dataset (`text`)
> controls (87.8%) and 75 patients diagnosed with hepatitis C (12.2%). Among the 75
- **Location:** Results and Discussion - Medical Scenarios, Hepatitis dataset (`text`)
> There are 540 healthy

**Math / Logic Trace:**

Let p=|prediction-truth|/|truth| be one MAPE term (Eq. 7) and s=2|prediction-truth|/(|prediction|+|truth|) be the matching SMAPE term on the 0-to-2 scale (Eq. 8). For truth != 0 and non-zero error, s/p = 2|truth|/(|prediction|+|truth|) <= 2, because |truth| <= |prediction|+|truth|; if the error is zero then s=p=0. Averaging over the same cases in each of the 100 runs therefore preserves mean(SMAPE) <= 2*mean(MAPE). Table 3 gives RF: 1.808 > 2*0.092=0.184 (ratio 19.652) and LR: 1.840 > 2*0.197=0.394 (ratio 9.340), whereas DT (0.073 <= 0.160) and every Table 4 obesity row satisfy the bound. If all true values are non-zero, the RF and LR hepatitis pairs are impossible as same-case calculations. If instead the healthy group is coded with true value zero, MAPE is undefined for 540/615 cases (division by truth) and a SMAPE term is 0/0 for an exact zero prediction, while any non-zero prediction for a true zero contributes the maximum term 2 (contribution 2*540/615=1.756, close to the RF/LR values). Either branch requires an undisclosed difference in cases or zero handling between MAPE and SMAPE, or a calculation error, so the Table 3 SMAPE ranking and its catastrophic-versus-almost-perfect interpretation cannot be trusted as reported.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 3, Random Forests has a small average percentage error (MAPE 0.092) yet a near-worst SMAPE of 1.808, and Linear Regression has MAPE 0.197 yet SMAPE 1.840, while Decision Tree has MAPE 0.080 and SMAPE 0.073. Using the paper's own formulas, each SMAPE term can be at most twice the matching MAPE term, so over the same patients SMAPE cannot exceed twice MAPE: ceilings of 0.184 for Random Forests and 0.394 for Linear Regression. The reported values are roughly ten and five times those ceilings. Either the two scores were calculated on different patient sets, for example with the large healthy group (540 of 615 people) handled differently, or one calculation is wrong, and no such difference is disclosed. This removes the hepatitis example in which SMAPE supposedly calls Random Forests catastrophic and Decision Tree almost perfect.
  - **Anchor (Table 3, hepatitis results (Random Forests row), `table`):**
    > | Random forests (RF) | 0.756 | 0.149 | 0.133 | 1.808 | 0.361 | 0.092 |
  - **Anchor (Table 3, hepatitis results (Linear Regression row), `table`):**
    > | Linear regression (LR) | 0.535 | 0.283 | 0.260 | 1.840 | 0.498 | 0.197 |
  - **Anchor (Table 3, hepatitis results (Decision Tree row), `table`):**
    > | Decision tree (DT) | 0.423 | 0.157 | 0.311 | 0.073 | 0.546 | 0.080 |
  - **Anchor (Results and Discussion - Hepatitis dataset results, `text`):**
    > SMAPE generates an excellent result for Decision Tree (SMAPE = 0.073), meaning almost
  - **Anchor (Results and Discussion - Hepatitis dataset results, `text`):**
    > perfect prediction, and poor results for Random Forests (SMAPE = 1.808) and Linear
  - **Anchor (Results and Discussion - Medical Scenarios, Hepatitis dataset, `text`):**
    > controls (87.8%) and 75 patients diagnosed with hepatitis C (12.2%). Among the 75
  - **Anchor (Results and Discussion - Medical Scenarios, Hepatitis dataset, `text`):**
    > There are 540 healthy
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified from the paper's own definitions and Table 3. On the 0-to-2 SMAPE scale that the authors themselves use (worst value 2), each SMAPE term is at most twice the matching MAPE term whenever the true value is non-zero, so on the same cases mean SMAPE cannot exceed twice mean MAPE. Random Forests reports SMAPE 1.808 against a ceiling of 2 x 0.092 = 0.184, and Linear Regression reports 1.840 against 2 x 0.197 = 0.394, while Decision Tree (0.073 <= 0.160) and every obesity row in Table 4 satisfy the bound. I checked the Discussion, Conclusions limitation paragraph, table notes and medical-scenario text for a defence and found none that discloses the hepatitis target coding or any different handling of the 540 healthy controls (87.8% of 615) between MAPE and SMAPE; the general remark that MAPE is restricted to strictly positive data does not state how Table 3 was actually computed. If all true values are non-zero the two hepatitis pairs are impossible as same-case calculations. If healthy controls are coded zero, MAPE is undefined for those cases, any non-zero prediction earns the maximum SMAPE term of 2 (contribution 2 x 540/615 = 1.756, close to the Random Forests and Linear Regression values), and an exact-zero Decision Tree prediction raises a 0/0 convention that is likewise undisclosed. Either branch requires an undisclosed difference in cases or zero handling, or a calculation error, so the hepatitis contrast of a catastrophic Random Forests SMAPE against an almost-perfect Decision Tree SMAPE cannot be trusted as reported.
  - **Anchor (Table 3, hepatitis results (Random Forests row), `table`):**
    > | Random forests (RF) | 0.756 | 0.149 | 0.133 | 1.808 | 0.361 | 0.092 |
  - **Anchor (Table 3, hepatitis results (Linear Regression row), `table`):**
    > | Linear regression (LR) | 0.535 | 0.283 | 0.260 | 1.840 | 0.498 | 0.197 |
  - **Anchor (Table 3, hepatitis results (Decision Tree row), `table`):**
    > | Decision tree (DT) | 0.423 | 0.157 | 0.311 | 0.073 | 0.546 | 0.080 |
  - **Anchor (Results and Discussion - Hepatitis dataset results, `text`):**
    > SMAPE generates an excellent result for Decision Tree (SMAPE = 0.073), meaning almost
  - **Anchor (Results and Discussion - Hepatitis dataset results, `text`):**
    > perfect prediction, and poor results for Random Forests (SMAPE = 1.808) and Linear
  - **Anchor (Results and Discussion - Medical Scenarios, Hepatitis dataset, `text`):**
    > There are 540 healthy
  - **Anchor (Results and Discussion - Medical Scenarios, Hepatitis dataset, `text`):**
    > controls (87.8%) and 75 patients diagnosed with hepatitis C (12.2%). Among the 75
  - **Anchor (Methods, Mean absolute percentage error (MAPE), `text`):**
    > most critical ones being the restriction of its use to strictly positive data by definition and
  - **Anchor (Methods, Symmetric mean absolute percentage error (SMAPE), `text`):**
    > (best value = 0; worst value = 2)

### [HIGH] UC3/Table 2 is underspecified: undisclosed noise and a non-unique '10th-degree' interpolant (`tkt_f84ea9a4f9a8`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Use case UC3 defines the actual values by adding an unspecified noise term N(i) to the line y=x, but never gives those noise values, a distribution, or a seed. Table 2's exact numbers depend entirely on that missing noise: for the first two points the paper reports R2=-16.1555357 and cnSMAPE=0.3419595 for the correct model, whereas innocuous alternative noise choices in the verification script give (1.0, 1.0) with no noise and (-1.6530612, 0.7689394) with noise [-0.4,-0.7]. The wrong model is also misdefined: a degree-10 polynomial through only ten points is not unique (the unique interpolant through ten points has degree at most 9), because adding any multiple of the product of (x-i) for i=1..10 leaves the ten fitted points unchanged while changing the next prediction by multiples of 3,628,800. A reader therefore cannot recompute Table 2, including the headline wrong-model values at N=20 (R2=-4.583919 x 10^10, cnSMAPE=0.5000000), from the paper's description alone. This weakens the UC3 part of the evidence, even though the other synthetic examples checked out.

**Evidence Anchors:**
- **Location:** Results and Discussion - UC3 use case (definition of REAL with noise N(i)) (`text`)
> as the same points of T with a small amount of noise N
- **Location:** Results and Discussion - UC3 use case (definition of the wrong model) (`text`)
> the 10-th degree polynomial exactly passing through the points ri for 1 ≤i ≤10.
- **Location:** Table 2 UC3 use case, N=20 row (`table`)
> | 20 | 0.9635534 | 0.8870441 | −4.583919 × 1010 | 0.5000000 |

**Math / Logic Trace:**

Correct-model metrics at N=2 are functions of the two undisclosed noise values: actuals are 1+N(1) and 2+N(2), predictions are 1 and 2. The script hardcodes Table 2's reported (-16.1555357, 0.3419595) and shows other admissible noise choices give (1.0, 1.0) and (-1.6530612, 0.7689394), so the reported pair cannot be obtained without the missing N(i) sequence. For the wrong model, let g(x)=product_{i=1}^{10}(x-i). Then g(i)=0 for i=1..10 and g(11)=10!=3628800 (script output). Hence interpolant + t*g is a degree-10 polynomial through the same ten points for every t, with arbitrary value at x=11; 'the 10-th degree polynomial' through ten points does not define a unique PREDw. The unique interpolant through ten points has degree at most 9, so the stated model and the missing noise together make Table 2 irreproducible from the text.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Use case UC3 defines the actual values by adding an unspecified noise term N(i) to the line y=x, but never gives those noise values, a distribution, or a seed. Table 2's exact numbers depend entirely on that missing noise: for the first two points the paper reports R2=-16.1555357 and cnSMAPE=0.3419595 for the correct model, whereas innocuous alternative noise choices in the verification script give (1.0, 1.0) with no noise and (-1.6530612, 0.7689394) with noise [-0.4,-0.7]. The wrong model is also misdefined: a degree-10 polynomial through only ten points is not unique (the unique interpolant through ten points has degree at most 9), because adding any multiple of the product of (x-i) for i=1..10 leaves the ten fitted points unchanged while changing the next prediction by multiples of 3,628,800. A reader therefore cannot recompute Table 2, including the headline wrong-model values at N=20 (R2=-4.583919 x 10^10, cnSMAPE=0.5000000), from the paper's description alone. This weakens the UC3 part of the evidence, even though the other synthetic examples checked out.
  - **Anchor (Results and Discussion - UC3 use case (definition of REAL with noise N(i)), `text`):**
    > as the same points of T with a small amount of noise N
  - **Anchor (Results and Discussion - UC3 use case (definition of the wrong model), `text`):**
    > the 10-th degree polynomial exactly passing through the points ri for 1 ≤i ≤10.
  - **Anchor (Table 2 UC3 use case, N=20 row, `table`):**
    > | 20 | 0.9635534 | 0.8870441 | −4.583919 × 1010 | 0.5000000 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. UC3 defines REAL as i+N(i) with only 'a small amount of noise N'; no noise values, distribution or seed appear anywhere in the text, tables, footnotes or Conclusions. Table 2 correct-model values at N=2 (R2=-16.1555357, cnSMAPE=0.3419595) depend entirely on the undisclosed N(1),N(2): standalone recomputation gives (1.0, 1.0) with no noise and (-1.6530612, 0.7689394) with noise [-0.4,-0.7]. The wrong model is also misdefined: for g(x)=product_{i=1}^{10}(x-i), g(i)=0 at i=1..10 while g(11)=3628800, so interpolant plus any multiple of g is a degree-10 polynomial through the same ten points with arbitrary next value; the unique interpolant through ten points has degree at most 9. Best defence checked and it fails: the authors' linked GitHub code (examples_by_Giuseppe.r, Ex 5) generates the noise with unseeded jitter(line, amount=2) (set.seed is commented out in utils.r) and uses poly.calc, i.e. the degree-9 interpolant. Even the code therefore does not fix the exact noise values or reproduce Table 2's exact entries including N=20 (R2=-4.583919 x 10^10, cnSMAPE=0.5000000), and it confirms the text's degree-10 statement is wrong. Consensus flaw (major) as ticketed.
  - **Anchor (Results and Discussion - UC3 use case (definition of REAL with noise N(i)), `text`):**
    > as the same points of T with a small amount of noise N
  - **Anchor (Results and Discussion - UC3 use case (definition of the wrong model), `text`):**
    > the 10-th degree polynomial exactly passing through the points ri for 1 ≤i ≤10.
  - **Anchor (Table 2 UC3 use case, N=20 row, `table`):**
    > | 20 | 0.9635534 | 0.8870441 | −4.583919 × 1010 | 0.5000000 |

### [MEDIUM] Agreement among R2, MSE and RMSE is counted as separate confirmation in Tables 3 and 4 (`tkt_a90ff8f2eba2`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The medical-dataset argument treats agreement among the six scores as majority confirmation: for hepatitis, the R-squared ranking is backed by MSE and RMSE (3 of 6) and Random Forests is top for 4 of 6 scores; for obesity, 5 of 6 rankings are said to confirm Decision Tree over Linear Regression. But on a given test set, RMSE is just the square root of MSE and R-squared goes down as MSE goes up, so those three rankings are the same squared-error ranking written three ways, as the paper itself notes for MSE and RMSE. Their agreement is automatic rather than three separate pieces of evidence. Counting that family once leaves squared error, absolute error, percentage error and symmetric percentage error as the distinct checks, so the 3-of-6, 4-of-6 and 5-of-6 majority language overstates how much independent corroboration Tables 3 and 4 provide for calling the R-squared ranking the most trustworthy.

**Evidence Anchors:**
- **Location:** Methods, Informativeness (`text`)
> The two quantities MSE and RMSE are monotonically related (through the square root).
- **Location:** Methods, Informativeness (`text`)
> An ordering of regression models based on MSE will be identical to an ordering of models
- **Location:** Methods, Informativeness (`text`)
> (that means if MSE = 0), value 0 if MSE = MST, and negative value if the mean squared
- **Location:** Results and Discussion - Hepatitis dataset results (`text`)
> standing generated by 3 rates out of 6 suggests that it is the most informative one (Table 3).
- **Location:** Results and Discussion - Hepatitis dataset results (`text`)
> clearly see that Random Forests resulted being the top model for 4 rates out of 6, while
- **Location:** Results and Discussion - Hepatitis dataset results (`text`)
> confirms that the ranking of R-squared is more reliable than the one of SMAPE (Table 3).
- **Location:** Results and Discussion - Obesity dataset results (`text`)
> Since five out of six rankings confirm that Decision Tree generated better results than
- **Location:** Results and Discussion - Obesity dataset results (`text`)
> ranking indicated by the coefficient of determination is more informative and trustworthy
- **Location:** Table 4, obesity results (Random Forests row) (`table`)
> | Random forests (RF) | 0.865 | 0.412 | 0.512 | 0.087 | 0.714 | 0.094 |
- **Location:** Table 4, obesity results (Decision Tree row) (`table`)
> | Decision tree (DT) | 0.426 | 1.214 | 2.170 | 0.326 | 1.471 | 0.286 |
- **Location:** Table 4, obesity results (Linear Regression row) (`table`)
> | Linear regression (LR) | 0.254 | 1.417 | 2.828 | 0.296 | 1.681 | 0.325 |

**Math / Logic Trace:**

Per test set, RMSE = sqrt(MSE) is a strictly increasing transformation of MSE, and R2 = 1 - MSE/MST (MST = mean squared total variation of the truths on that test set) is strictly decreasing in MSE, so MSE ascending, RMSE ascending and R2 descending are one and the same ordering, not independent confirmations; the paper states the MSE/RMSE equivalence explicitly. Averaging over 100 random splits could in principle blur this identity slightly, but in both published tables the three rankings are in fact identical (hepatitis RF>LR>DT for R2, MSE and RMSE; obesity RF>DT>LR for all three), and the implied common variance MSE/(1-R2) is nearly constant within each table (hepatitis 0.539-0.559; obesity 3.780-3.793), confirming that the trio is essentially a single squared-error ranking. Counting it as three of six votes inflates the hepatitis '3 rates out of 6' and '4 rates out of 6' claims and the obesity 'five out of six' claim that are used to present the R-squared ranking as the most reliable.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The medical-dataset argument treats agreement among the six scores as majority confirmation: for hepatitis, the R-squared ranking is backed by MSE and RMSE (3 of 6) and Random Forests is top for 4 of 6 scores; for obesity, 5 of 6 rankings are said to confirm Decision Tree over Linear Regression. But on a given test set, RMSE is just the square root of MSE and R-squared goes down as MSE goes up, so those three rankings are the same squared-error ranking written three ways, as the paper itself notes for MSE and RMSE. Their agreement is automatic rather than three separate pieces of evidence. Counting that family once leaves squared error, absolute error, percentage error and symmetric percentage error as the distinct checks, so the 3-of-6, 4-of-6 and 5-of-6 majority language overstates how much independent corroboration Tables 3 and 4 provide for calling the R-squared ranking the most trustworthy.
  - **Anchor (Methods, Informativeness, `text`):**
    > The two quantities MSE and RMSE are monotonically related (through the square root).
  - **Anchor (Methods, Informativeness, `text`):**
    > An ordering of regression models based on MSE will be identical to an ordering of models
  - **Anchor (Methods, Informativeness, `text`):**
    > (that means if MSE = 0), value 0 if MSE = MST, and negative value if the mean squared
  - **Anchor (Results and Discussion - Hepatitis dataset results, `text`):**
    > standing generated by 3 rates out of 6 suggests that it is the most informative one (Table 3).
  - **Anchor (Results and Discussion - Hepatitis dataset results, `text`):**
    > clearly see that Random Forests resulted being the top model for 4 rates out of 6, while
  - **Anchor (Results and Discussion - Hepatitis dataset results, `text`):**
    > confirms that the ranking of R-squared is more reliable than the one of SMAPE (Table 3).
  - **Anchor (Results and Discussion - Obesity dataset results, `text`):**
    > Since five out of six rankings confirm that Decision Tree generated better results than
  - **Anchor (Results and Discussion - Obesity dataset results, `text`):**
    > ranking indicated by the coefficient of determination is more informative and trustworthy
  - **Anchor (Table 4, obesity results (Random Forests row), `table`):**
    > | Random forests (RF) | 0.865 | 0.412 | 0.512 | 0.087 | 0.714 | 0.094 |
  - **Anchor (Table 4, obesity results (Decision Tree row), `table`):**
    > | Decision tree (DT) | 0.426 | 1.214 | 2.170 | 0.326 | 1.471 | 0.286 |
  - **Anchor (Table 4, obesity results (Linear Regression row), `table`):**
    > | Linear regression (LR) | 0.254 | 1.417 | 2.828 | 0.296 | 1.681 | 0.325 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. Per test set, RMSE is the square root of MSE and R-squared falls as MSE rises, so the three rankings are one squared-error ranking in three forms; the paper states the MSE/RMSE identity and the reverse R-squared/MSE identity itself. Averaging over 100 splits could in principle blur that identity slightly, as the reviewer notes, but it does not rescue the counting here: in both published tables the R-squared, MSE and RMSE rankings are in fact identical (hepatitis Random Forests > Linear Regression > Decision Tree; obesity Random Forests > Decision Tree > Linear Regression), and the implied common variance MSE/(1-R2) is nearly constant within each table (hepatitis about 0.539 to 0.559; obesity about 3.780 to 3.793), consistent with reported RMSE values close to sqrt(MSE). The authors nevertheless use that agreement as majority evidence, describing the hepatitis standing as generated by 3 rates out of 6 in support of R-squared being most informative, Random Forests as top for 4 rates out of 6 confirming the R-squared ranking as more reliable than SMAPE, and five out of six obesity rankings as showing the R-squared ranking is more informative and trustworthy. I found no discussion, limitation or footnote caveat treating the trio as a single family rather than three independent votes. Counting the squared-error family once leaves squared error, absolute error, percentage error and symmetric percentage error as the distinct checks, so the 3-of-6, 4-of-6 and 5-of-6 majority language overstates the independent corroboration in Tables 3 and 4 for calling the R-squared ranking the most trustworthy, even though the rankings themselves are not disputed.
  - **Anchor (Methods, Root mean square error (RMSE), `text`):**
    > The two quantities MSE and RMSE are monotonically related (through the square root).
  - **Anchor (Methods, Root mean square error (RMSE), `text`):**
    > An ordering of regression models based on MSE will be identical to an ordering of models
  - **Anchor (Methods, Mean square error (MSE), `text`):**
    > regression models based on R2 will be identical (although in reverse order) to an ordering
  - **Anchor (Methods, Mean square error (MSE), `text`):**
    > of models based on MSE or RMSE.
  - **Anchor (Results and Discussion - Hepatitis dataset results, `text`):**
    > standing generated by 3 rates out of 6 suggests that it is the most informative one (Table 3).
  - **Anchor (Results and Discussion - Hepatitis dataset results, `text`):**
    > clearly see that Random Forests resulted being the top model for 4 rates out of 6, while
  - **Anchor (Results and Discussion - Hepatitis dataset results, `text`):**
    > confirms that the ranking of R-squared is more reliable than the one of SMAPE (Table 3).
  - **Anchor (Results and Discussion - Obesity dataset results, `text`):**
    > Since five out of six rankings confirm that Decision Tree generated better results than
  - **Anchor (Results and Discussion - Obesity dataset results, `text`):**
    > ranking indicated by the coefficient of determination is more informative and trustworthy
  - **Anchor (Table 4, obesity results (Random Forests row), `table`):**
    > | Random forests (RF) | 0.865 | 0.412 | 0.512 | 0.087 | 0.714 | 0.094 |
  - **Anchor (Table 4, obesity results (Decision Tree row), `table`):**
    > | Decision tree (DT) | 0.426 | 1.214 | 2.170 | 0.326 | 1.471 | 0.286 |
  - **Anchor (Table 4, obesity results (Linear Regression row), `table`):**
    > | Linear regression (LR) | 0.254 | 1.417 | 2.828 | 0.296 | 1.681 | 0.325 |

### [MEDIUM] SMAPE worst-case derivation misstates the zero cases (`tkt_cf463cbda30e`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Methods, the derivation of the worst SMAPE value substitutes the wrong zero condition and then summarises it incorrectly. For a prediction of 0 against an actual value of 5 the per-element ratio used in the derivation is 1, the maximum, and the same holds for prediction 3 against actual 0, but those one-zero cases are not what the summary lists. Instead the summary twice lists prediction 0 and actual 0 for every element as a worst case, even though that ratio is 0/0 and undefined, and even though the paper's own perfect-fit derivation says prediction equals actual is perfect. This is a localised mistake in the extreme-case explanation: the synthetic examples use non-zero actual values, so their computed SMAPE values are unaffected, but the stated characterisation of when SMAPE reaches its maximum is wrong.

**Evidence Anchors:**
- **Location:** Methods - SMAPE extreme cases (SMAPE = 2 derivation) (`text`)
> j0jþjbj 1⁄4 1 if b = 0.
- **Location:** Methods - SMAPE extreme cases (summary of worst case) (`text`)
> Summarising, SMAPE reaches its worst value 200% if
- **Location:** Methods - SMAPE extreme cases (summary list, repeated twice) (`text`)
> Xi = 0 and Yi = 0 for all i = 1,...,m
- **Location:** Methods - SMAPE extreme cases (SMAPE = 0 derivation) (`text`)
> and thus Xi = Yi, that is, perfect regression.

**Math / Logic Trace:**

The paper reduces the worst case to |a-b|/(|a|+|b|)=1 for every element. With a=0 this equals |b|/|b|=1 when b is non-zero (script: n(0,5)=1.0), and with b=0 it is 1 when a is non-zero (n(3,0)=1.0). At a=b=0 the expression is 0/0 and undefined (script raises ZeroDivisionError), so it cannot be the stated worst case, and the condition 'if b = 0' in the a=0 sentence is reversed. Non-zero equal values give n(2,2)=0, and opposite signs give n(5,-5)=1, confirming the maximum condition apart from the mishandled/one-zero-omitted cases. The duplicated zero-zero bullet also conflicts with the paper's SMAPE=0 conclusion Xi=Yi, which 0=0 satisfies.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Methods, the derivation of the worst SMAPE value substitutes the wrong zero condition and then summarises it incorrectly. For a prediction of 0 against an actual value of 5 the per-element ratio used in the derivation is 1, the maximum, and the same holds for prediction 3 against actual 0, but those one-zero cases are not what the summary lists. Instead the summary twice lists prediction 0 and actual 0 for every element as a worst case, even though that ratio is 0/0 and undefined, and even though the paper's own perfect-fit derivation says prediction equals actual is perfect. This is a localised mistake in the extreme-case explanation: the synthetic examples use non-zero actual values, so their computed SMAPE values are unaffected, but the stated characterisation of when SMAPE reaches its maximum is wrong.
  - **Anchor (Methods - SMAPE extreme cases (SMAPE = 2 derivation), `text`):**
    > j0jþjbj 1⁄4 1 if b = 0.
  - **Anchor (Methods - SMAPE extreme cases (summary of worst case), `text`):**
    > Summarising, SMAPE reaches its worst value 200% if
  - **Anchor (Methods - SMAPE extreme cases (summary list, repeated twice), `text`):**
    > Xi = 0 and Yi = 0 for all i = 1,...,m
  - **Anchor (Methods - SMAPE extreme cases (SMAPE = 0 derivation), `text`):**
    > and thus Xi = Yi, that is, perfect regression.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. With the paper's per-element ratio n(a,b)=|a-b|/(|a|+|b|), recomputation gives n(0,5)=1.0 and n(3,0)=1.0 (the real one-zero worst cases), n(2,2)=0, and n(0,0) is undefined 0/0 (ZeroDivisionError). Methods instead states the a=0 case as '=1 if b = 0' (the condition is reversed; it requires b nonzero) and the summary twice lists Xi=0 and Yi=0 for all i as the 200% worst case, contradicting the paper's own SMAPE=0 derivation that Xi=Yi is perfect regression (0=0 satisfies it). Full-text check found no correction in Discussion, Conclusions, footnotes or tables. The synthetic examples use nonzero actuals so their numbers are unaffected; the flaw is the stated worst-case characterisation, as ticketed (minor).
  - **Anchor (Methods - SMAPE extreme cases (SMAPE = 2 derivation), `text`):**
    > j0jþjbj 1⁄4 1 if b = 0.
  - **Anchor (Methods - SMAPE extreme cases (summary of worst case), `text`):**
    > Summarising, SMAPE reaches its worst value 200% if
  - **Anchor (Methods - SMAPE extreme cases (summary list, repeated twice), `text`):**
    > Xi = 0 and Yi = 0 for all i = 1,...,m
  - **Anchor (Methods - SMAPE extreme cases (SMAPE = 0 derivation), `text`):**
    > and thus Xi = Yi, that is, perfect regression.

### [MEDIUM] R2<0 characterisation ignores prediction-set and test-set evaluation (`tkt_6007ed23c9b9`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Methods states that a negative R2 case is only possible with linear regression when the intercept or slope is constrained. That overlooks how the paper itself uses R2: as a score for arbitrary prediction sets in the synthetic use cases and for models evaluated on held-out test data. The paper's own UC4 prediction set (actual 1,1,1,1,1,2,3; predicted all 1s) gives R2=-0.3461538, and UC2 with the last ten predictions set to zero gives R2=-0.0955296, neither of which is described as a constrained linear-regression fit. The verification script also shows an unconstrained line y=x fitted exactly on training points (1,1),(2,2),(3,3) scoring R2=-3.0 on test actuals (3,2,1). The error is localised - the paper computes negative values correctly in its examples - but the stated condition for when R2 can be negative is false for the evaluation setting used throughout the paper.

**Evidence Anchors:**
- **Location:** Methods - R-squared, R2 < 0 case (`text`)
> This case is only possible with linear regression when either the intercept or the
- **Location:** Results and Discussion - UC4 use case (`text`)
> −0.346 and SMAPE = 0.238.
- **Location:** Results and Discussion - UC2 use case (`text`)
> PREDstart, 0.6293 for PREDmiddle and −0.0955 for PREDend.

**Math / Logic Trace:**

R2 = 1 - SSE/SST is negative exactly when SSE exceeds SST, for any actual/predicted pairs submitted to the formula. Script recomputation from the paper's hardcoded UC4 values gives -0.34615384615384603, matching the reported -0.346, and from UC2-end (actual 1..100, last ten predictions 0) gives -0.09552955295529553, matching -0.0955; both prediction sets are defined directly in UC2/UC4, not as constrained linear-regression fits. A further hardcoded counterexample fits the unconstrained line y=x exactly on training data and evaluates it on test actuals (3,2,1) with predictions (1,2,3), giving R2=-3.0 with no constraint on intercept or slope. Thus negativity is not confined to constrained fits once R2 is used, as in this paper, on prediction sets and held-out data; at most the statement could describe a special in-sample fitted-model case, which the text does not state.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Methods states that a negative R2 case is only possible with linear regression when the intercept or slope is constrained. That overlooks how the paper itself uses R2: as a score for arbitrary prediction sets in the synthetic use cases and for models evaluated on held-out test data. The paper's own UC4 prediction set (actual 1,1,1,1,1,2,3; predicted all 1s) gives R2=-0.3461538, and UC2 with the last ten predictions set to zero gives R2=-0.0955296, neither of which is described as a constrained linear-regression fit. The verification script also shows an unconstrained line y=x fitted exactly on training points (1,1),(2,2),(3,3) scoring R2=-3.0 on test actuals (3,2,1). The error is localised - the paper computes negative values correctly in its examples - but the stated condition for when R2 can be negative is false for the evaluation setting used throughout the paper.
  - **Anchor (Methods - R-squared, R2 < 0 case, `text`):**
    > This case is only possible with linear regression when either the intercept or the
  - **Anchor (Results and Discussion - UC4 use case, `text`):**
    > −0.346 and SMAPE = 0.238.
  - **Anchor (Results and Discussion - UC2 use case, `text`):**
    > PREDstart, 0.6293 for PREDmiddle and −0.0955 for PREDend.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. Methods states R2<0 is 'only possible with linear regression when either the intercept or the slope are constrained', with no in-sample qualifier, yet the paper evaluates R2 on arbitrary prediction sets and on held-out test data (80/20 splits). Recomputation from the paper's own hardcoded sets gives UC4 R2=-0.3461538 (reported -0.346) and UC2-end R2=-0.0955296 (reported -0.0955); neither is a constrained linear fit. An unconstrained line y=x fitted exactly on training points (1,1),(2,2),(3,3) also gives R2=-3.0 on test actuals (3,2,1). Negative R2 is exactly SSE>SST for any submitted actual/predicted pairs. The paper itself immediately admits nonlinear and omitted-constant cases and the Conclusions discuss negative R2 generally, so no passage limits the claim to in-sample constrained fits as actually used. Localised (the examples are computed correctly), minor as ticketed.
  - **Anchor (Methods - R-squared, R2 < 0 case, `text`):**
    > This case is only possible with linear regression when either the intercept or the
  - **Anchor (Results and Discussion - UC4 use case, `text`):**
    > −0.346 and SMAPE = 0.238.
  - **Anchor (Results and Discussion - UC2 use case, `text`):**
    > PREDstart, 0.6293 for PREDmiddle and −0.0955 for PREDend.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
