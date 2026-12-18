# Audit Report: A survey on missing data in machine learning

## Executive Summary

- **Paper ID:** `10_1186_s40537_021_00516_9_4438100f04`
- **Status:** `completed`
- **Authors:** Tlamelo Emmanuel, Thabiso Maupong, Dimane Mpoeleng, Thabo Semong, Banyatsang Mphago, Oteng Tabona
- **Year:** 2021
- **Venue:** Journal Of Big Data
- **Discipline:** Physical Sciences
- **DOI:** `10.1186/s40537-021-00516-9`
- **PMCID:** `PMC8549433`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Narrative literature survey with a supplementary induced-MCAR imputation benchmark comparing k-nearest neighbours (KNN) and random-forest missForest by RMSE; no causal identification strategy
- **Generated At:** 2026-12-18 02:20:53 UTC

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
| Withdrawn (`WITHDRAWN`) | 1 |
| Total Tickets | 9 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract] (Tables: Table 4, Table 5): Both missForest (random-forest iterative imputation) and k-nearest neighbour imputation can successfully handle missing values in the authors' experiment.
  > missForest and the k nearest neighbor can successfully handle missing values and offer
- **`C2`** [Experimental evaluation on machine learning methods, discussion of Table 4] (Tables: Table 4): On the Iris dataset, KNN imputation performed better than RF imputation at 10% and 15% missingness, while RF performed better than KNN at 5% missingness (lower RMSE is better).
  > performed better than the RF imputation on the Iris dataset at 10% and 15% missingness ratios. While the RF performed better than the KNN at 5% on the Iris dataset.
- **`C3`** [Experimental evaluation on machine learning methods, discussion of Table 5] (Tables: Table 5): On the novel ID fan (induced draft fan) dataset, RF imputation performed better than KNN at all tested missing-value percentages.
  > performed better than the KNN on the ID fan data sets at all missing value percentages.
- **`C4`** [Conclusion and future work] (Tables: Table 4, Table 5): There is no clear indication favouring one imputation method over the other; precision and accuracy of machine-learning imputation depend strongly on the type of data being analysed.
  > that there is no clear indication that favours one method over the other.
- **`C5`** [Experimental evaluation on machine learning methods] (Tables: Table 4, Table 5): The experiment induces MCAR missing values at 5%, 10% and 15% (sepal length and petal width for Iris; vibrations for ID fan) on datasets of 150 complete instances and evaluates imputed versus actual values by RMSE, with K=4 Euclidean KNN and missForest run for three iterations.
  > missing to 5%, 10% and 15% across all observations. RMSE performance measure was

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 8)

### [HIGH] Iris error falls sharply as more values are made missing (`tkt_87c19a0a7958`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Table 4, Iris error (lower is better) drops from 0.6693 at 5% missing to 0.1932 at 15% for the neighbouring-values method, a 71.13% fall, and from 0.6486 to 0.2578 for the random-forest method, a 60.25% fall. In Table 5 the neighbouring-values error also improves by 29.16% as missingness triples, while the random-forest error jumps 57.21% between 10% and 15%. The paper discusses only which method wins inside each row and never explains why harder tasks should look easier. That pattern points to each rate using a different set of hidden values, some easier or harder by chance, so the Iris winner flip between 5% and higher rates cannot safely be read as a real method effect.

**Evidence Anchors:**
- **Location:** Table 4 (`table`)
> Table 4 RMSE of KNN and RF imputation at different ratios on the Iris dataset
- **Location:** Table 5 (`table`)
> Table 5 RMSE of KNN and RF imputation at different ratios on the ID fan dataset
- **Location:** Experimental evaluation on machine learning methods, discussion of Table 4 (`text`)
> performed better than the RF imputation on the Iris dataset at 10% and 15% missingness ratios. While the RF performed better than the KNN at 5% on the Iris dataset.
- **Location:** Experimental evaluation on machine learning methods (`text`)
> missing to 5%, 10% and 15% across all observations. RMSE performance measure was

**Math / Logic Trace:**

Percent change = (later - earlier) / earlier * 100, computed from the Table 4 and Table 5 values hard-coded in the script. Iris KNN: 5%->10% -64.41%, 10%->15% -18.89%, 5%->15% -71.13%. Iris RF: -55.91%, -9.86%, -60.25%. ID fan KNN: -24.68%, -5.95%, -29.16%. ID fan RF: -24.23%, +57.21%, +19.13%. Tripling the amount hidden should not systematically make the same filling-in task much easier; the script prints these exact changes so the reader can verify the trend without any paper files.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 4, Iris error (lower is better) drops from 0.6693 at 5% missing to 0.1932 at 15% for the neighbouring-values method, a 71.13% fall, and from 0.6486 to 0.2578 for the random-forest method, a 60.25% fall. In Table 5 the neighbouring-values error also improves by 29.16% as missingness triples, while the random-forest error jumps 57.21% between 10% and 15%. The paper discusses only which method wins inside each row and never explains why harder tasks should look easier. That pattern points to each rate using a different set of hidden values, some easier or harder by chance, so the Iris winner flip between 5% and higher rates cannot safely be read as a real method effect.
  - **Anchor (Table 4, `table`):**
    > Table 4 RMSE of KNN and RF imputation at different ratios on the Iris dataset
  - **Anchor (Table 5, `table`):**
    > Table 5 RMSE of KNN and RF imputation at different ratios on the ID fan dataset
  - **Anchor (Experimental evaluation on machine learning methods, discussion of Table 4, `text`):**
    > performed better than the RF imputation on the Iris dataset at 10% and 15% missingness ratios. While the RF performed better than the KNN at 5% on the Iris dataset.
  - **Anchor (Experimental evaluation on machine learning methods, `text`):**
    > missing to 5%, 10% and 15% across all observations. RMSE performance measure was
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Recomputed from Tables 4-5: Iris KNN falls 71.13% from 5% to 15% missing (0.6693 to 0.1932) and Iris RF falls 60.25% (0.6486 to 0.2578); ID fan KNN falls 29.16% while ID fan RF rises 57.21% from 10% to 15%. The discussion addresses only which method wins within each row, and neither discussion, conclusion nor table footnotes explain why tripling the hidden fraction should make the task appear much easier, nor state that the masked sets are linked across rates. The ticket does not claim impossibility; its appropriately hedged conclusion that the Iris winner flip cannot safely be read as a method effect from unexplained, apparently separate draws per rate stands.
  - **Anchor (Table 4, `table`):**
    > Table 4 RMSE of KNN and RF imputation at different ratios on the Iris dataset
  - **Anchor (Table 5, `table`):**
    > Table 5 RMSE of KNN and RF imputation at different ratios on the ID fan dataset
  - **Anchor (Experimental evaluation on machine learning methods, discussion of Table 4, `text`):**
    > performed better than the RF imputation on the Iris dataset at 10% and 15% missingness ratios. While the RF performed better than the KNN at 5% on the Iris dataset.
  - **Anchor (Experimental evaluation on machine learning methods, `text`):**
    > missing to 5%, 10% and 15% across all observations. RMSE performance measure was

### [HIGH] One result per setting, with no repeat spread, cannot support firm winner or dataset conclusions (`tkt_ed73cf41e30f`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Tables 4 and 5 give exactly one error score for each method, dataset and missing rate: 12 scores in total, with no repeated runs, spread, or statistical comparison. Both the choice of hidden values and the random-forest method involve randomness, yet no seed or repeated experiments are described. That matters most on Iris at 5%, where the random forest beats the neighbouring-values method by only 0.0207 (3.09%), based on about 15 hidden entries pooled across the two Iris columns at that rate. The authors then generalise to data dependence and no clear overall winner, but from single runs a flip like the Iris 5% one could easily be luck rather than a property of the methods or the data type.

**Evidence Anchors:**
- **Location:** Experimental evaluation on machine learning methods (`text`)
> 150 instances with no missing values.
- **Location:** Experimental evaluation on machine learning methods (`text`)
> The missForest ran for three iterations and stopped.
- **Location:** Experimental evaluation on machine learning methods, discussion of Table 4 (`text`)
> performed better than the RF imputation on the Iris dataset at 10% and 15% missingness ratios. While the RF performed better than the KNN at 5% on the Iris dataset.
- **Location:** Conclusion and future work (`text`)
> that there is no clear indication that favours one method over the other.

**Math / Logic Trace:**

From the hard-coded Table 4 and Table 5 values, winner advantages (winner error lower than loser, as percent of loser) are: Iris 5% RF by 3.09% (gap 0.0207), Iris 10% KNN by 16.71%, Iris 15% KNN by 25.06%, ID fan 5% RF by 73.84%, 10% RF by 73.69%, 15% RF by 56.02%; tally RF 4 of 6 cells, KNN 2 of 6. Expected hidden Iris entries pooled over 2 columns are 150*2*rate/100 = 15.0 at 5%, 30.0 at 10%, 45.0 at 15%. With only one reported score per method-dataset-rate cell (2*3*2 = 12 values) and no repeat spread, the 3.09% Iris 5% margin has no uncertainty yardstick against which to judge it.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Tables 4 and 5 give exactly one error score for each method, dataset and missing rate: 12 scores in total, with no repeated runs, spread, or statistical comparison. Both the choice of hidden values and the random-forest method involve randomness, yet no seed or repeated experiments are described. That matters most on Iris at 5%, where the random forest beats the neighbouring-values method by only 0.0207 (3.09%), based on about 15 hidden entries pooled across the two Iris columns at that rate. The authors then generalise to data dependence and no clear overall winner, but from single runs a flip like the Iris 5% one could easily be luck rather than a property of the methods or the data type.
  - **Anchor (Experimental evaluation on machine learning methods, `text`):**
    > 150 instances with no missing values.
  - **Anchor (Experimental evaluation on machine learning methods, `text`):**
    > The missForest ran for three iterations and stopped.
  - **Anchor (Experimental evaluation on machine learning methods, discussion of Table 4, `text`):**
    > performed better than the RF imputation on the Iris dataset at 10% and 15% missingness ratios. While the RF performed better than the KNN at 5% on the Iris dataset.
  - **Anchor (Conclusion and future work, `text`):**
    > that there is no clear indication that favours one method over the other.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Tables 4 and 5 positively report exactly one RMSE per method-dataset-rate cell (12 values total), and the experiment section describes no repeated runs, spread, statistical comparison or random seed despite both the MCAR masking draw and missForest being stochastic. The key margin reproduces exactly: Iris at 5% RF beats KNN by 0.0207, i.e. 3.09% of the KNN value, with an expected 150 x 2 x 5% = 15 masked Iris entries pooled across the two simulated columns. The conclusion's hedged phrase about no clear overall winner does not cure the unqualified per-cell winner claims or the strong claim that accuracy depends strongly on data type, both drawn from single runs; the ticket is correctly scoped to this weakness rather than to the much larger ID fan margins.
  - **Anchor (Experimental evaluation on machine learning methods, `text`):**
    > 150 instances with no missing values.
  - **Anchor (Experimental evaluation on machine learning methods, `text`):**
    > The missForest ran for three iterations and stopped.
  - **Anchor (Experimental evaluation on machine learning methods, discussion of Table 4, `text`):**
    > performed better than the RF imputation on the Iris dataset at 10% and 15% missingness ratios. While the RF performed better than the KNN at 5% on the Iris dataset.
  - **Anchor (Conclusion and future work, `text`):**
    > that there is no clear indication that favours one method over the other.

### [MEDIUM] Table 2 reverses publisher and journal for seven articles (`tkt_8a7ece10fa8c`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Table 2, seven rows put a journal name in the Publisher column and a publishing house name in the Journal/conference/book column. References 153 and 139 list 'Applied Science' as Publisher and 'Multidisciplinary Digital Publishing Institute' as the journal; reference 154 lists 'Biometrical Journal' as Publisher and 'Wiley Online Library' as the journal; reference 155 lists 'Applied Artificial Intelligence' as Publisher and 'Taylor and Francis' as the journal; reference 172 lists 'Sensors' as Publisher and the Multidisciplinary Digital Publishing Institute as the journal; and reference 176 lists 'Sustainable and Resilient Infrastructure' as Publisher and 'Taylor and Francis' as the journal. Reference 158 is worse: it lists Elsevier as Publisher while its journal cell contains the Multidisciplinary Digital Publishing Institute. The reference list confirms these are journal names (for example Appl Sci, Biometr J, Appl Artif Intell, Sensors and Sustain Resilient Infrastruct), so a reader using Table 2 to find where a paper appeared or who published it is sent to the wrong place. This does not change the paper's own experiment, so the effect on the findings is limited, but it damages trust in the survey table.

**Evidence Anchors:**
- **Location:** Table 2, row for reference 153 (Publisher and Article columns) (`table`, file `parsed/paper.md`)
> [153]
> 2020
> Applied Science
> Missing value imputation in
- **Location:** Table 2, row for reference 154 (Publisher column) (`table`, file `parsed/paper.md`)
> [154]
> 2020
> Biometrical Journal
- **Location:** Table 2, row for reference 154 (Journal/conference/book column) (`table`, file `parsed/paper.md`)
> Wiley Online Library
- **Location:** Table 2, row for reference 155 (Publisher column) (`table`, file `parsed/paper.md`)
> [155]
> 2019
> Applied Artificial Intelligence
- **Location:** Table 2, row for reference 172 (Publisher column) (`table`, file `parsed/paper.md`)
> [172]
> 2020
> Sensors
- **Location:** Table 2, row for reference 176 (Publisher column) (`table`, file `parsed/paper.md`)
> [176]
> 2020
> Sustainable and Resilient
> Infrastructure
- **Location:** Table 2, row for reference 158 (Publisher column) (`table`, file `parsed/paper.md`)
> [158]
> 2021
> Elsevier
- **Location:** Table 2, row for reference 158 (Journal/conference/book column, followed by reference 159) (`table`, file `parsed/paper.md`)
> Multidisciplinary Digital Publishing Institute
> [159]

**Math / Logic Trace:**

Table 2 header is Citation | Year | Publisher | Article | Journal/conference/book chapter. For the seven rows in the script, the Journal cell contains a known publisher name (Multidisciplinary Digital Publishing Institute, Wiley Online Library, or Taylor and Francis) while the Publisher cell contains the journal title. Correct rows in the same table run the other way (for example reference 8: Elsevier / Journal of clinical epidemiology; reference 127: Elsevier / Pattern Recognition). The paper's reference list gives the seven venues as journals (Appl Sci, Biometr J, Appl Artif Intell, Sensors, Sustain Resilient Infrastruct, and Int J Environ Res Public Health for reference 158, whose row also pairs Elsevier with MDPI). Hence publisher and journal are reversed for six rows and both cells are wrong for reference 158.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 2, seven rows put a journal name in the Publisher column and a publishing house name in the Journal/conference/book column. References 153 and 139 list 'Applied Science' as Publisher and 'Multidisciplinary Digital Publishing Institute' as the journal; reference 154 lists 'Biometrical Journal' as Publisher and 'Wiley Online Library' as the journal; reference 155 lists 'Applied Artificial Intelligence' as Publisher and 'Taylor and Francis' as the journal; reference 172 lists 'Sensors' as Publisher and the Multidisciplinary Digital Publishing Institute as the journal; and reference 176 lists 'Sustainable and Resilient Infrastructure' as Publisher and 'Taylor and Francis' as the journal. Reference 158 is worse: it lists Elsevier as Publisher while its journal cell contains the Multidisciplinary Digital Publishing Institute. The reference list confirms these are journal names (for example Appl Sci, Biometr J, Appl Artif Intell, Sensors and Sustain Resilient Infrastruct), so a reader using Table 2 to find where a paper appeared or who published it is sent to the wrong place. This does not change the paper's own experiment, so the effect on the findings is limited, but it damages trust in the survey table.
  - **Anchor (Table 2, row for reference 153 (Publisher and Article columns), `table`, `parsed/paper.md`):**
    > [153]
    > 2020
    > Applied Science
    > Missing value imputation in
  - **Anchor (Table 2, row for reference 154 (Publisher column), `table`, `parsed/paper.md`):**
    > [154]
    > 2020
    > Biometrical Journal
  - **Anchor (Table 2, row for reference 154 (Journal/conference/book column), `table`, `parsed/paper.md`):**
    > Wiley Online Library
  - **Anchor (Table 2, row for reference 155 (Publisher column), `table`, `parsed/paper.md`):**
    > [155]
    > 2019
    > Applied Artificial Intelligence
  - **Anchor (Table 2, row for reference 172 (Publisher column), `table`, `parsed/paper.md`):**
    > [172]
    > 2020
    > Sensors
  - **Anchor (Table 2, row for reference 176 (Publisher column), `table`, `parsed/paper.md`):**
    > [176]
    > 2020
    > Sustainable and Resilient
    > Infrastructure
  - **Anchor (Table 2, row for reference 158 (Publisher column), `table`, `parsed/paper.md`):**
    > [158]
    > 2021
    > Elsevier
  - **Anchor (Table 2, row for reference 158 (Journal/conference/book column, followed by reference 159), `table`, `parsed/paper.md`):**
    > Multidisciplinary Digital Publishing Institute
    > [159]
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in Table 2 against the reference list. Six rows (153, 139, 154, 155, 172, 176) put a journal name in the Publisher column and a publishing-house name in the Journal/conference/book column, reversing the table's own header order shown by correct rows such as references 8 and 127. The seventh flagged row, reference 158, is also wrong: it pairs Publisher 'Elsevier' with the journal cell 'Multidisciplinary Digital Publishing Institute', while the bibliography gives its journal as International Journal of Environmental Research and Public Health, so both cells mislead for that row. No discussion, footnote, appendix or conclusion text explains or corrects the reversal. The effect is limited to the survey table and does not change the paper's own experiment, so this is a genuine minor flaw.
  - **Anchor (Table 2, row for reference 153 (Publisher and Article columns), `table`, `parsed/paper.md`):**
    > [153]
    > 2020
    > Applied Science
    > Missing value imputation in
  - **Anchor (Table 2, row for reference 154 (Publisher column), `table`, `parsed/paper.md`):**
    > [154]
    > 2020
    > Biometrical Journal
  - **Anchor (Table 2, row for reference 154 (Journal/conference/book column), `table`, `parsed/paper.md`):**
    > Wiley Online Library
  - **Anchor (Table 2, row for reference 155 (Publisher column), `table`, `parsed/paper.md`):**
    > [155]
    > 2019
    > Applied Artificial Intelligence
  - **Anchor (Table 2, row for reference 172 (Publisher column), `table`, `parsed/paper.md`):**
    > [172]
    > 2020
    > Sensors
  - **Anchor (Table 2, row for reference 176 (Publisher column), `table`, `parsed/paper.md`):**
    > [176]
    > 2020
    > Sustainable and Resilient
    > Infrastructure
  - **Anchor (Table 2, row for reference 158 (Publisher column), `table`, `parsed/paper.md`):**
    > [158]
    > 2021
    > Elsevier
  - **Anchor (Table 2, row for reference 158 (Journal/conference/book column, followed by reference 159), `table`, `parsed/paper.md`):**
    > Multidisciplinary Digital Publishing Institute
    > [159]

### [MEDIUM] Table 2 row for reference 170 merges two paper titles (`tkt_30c253ee212d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Table 2 row for reference 170 does not contain one article title. Its Article cell begins with the exact title of reference 163, 'Missing network data a comparison of different imputation methods', and then continues with the different title 'Neighborhoodaware autoencoder for missing value imputation', which belongs to reference 170. The reference list shows these are two separate papers by different authors in different venues. Because Table 3 codes reference 170 as using RMSE, a reader cannot tell from Table 2 whether that coding refers to the network-data paper, the autoencoder paper, or a mixture of both.

**Evidence Anchors:**
- **Location:** Table 2, row for reference 170 (Article column) (`table`, file `parsed/paper.md`)
> Missing network data a comparison of different imputation methods Neighborhoodaware autoencoder for
- **Location:** Table 2, row for reference 170 (Citation, Year and Publisher columns) (`table`, file `parsed/paper.md`)
> [170]
> 2021
> IEEE
- **Location:** Table 2, row for reference 163 (Article column) (`table`, file `parsed/paper.md`)
> Missing network data a
> comparison of different
> imputation methods

**Math / Logic Trace:**

The script hardcodes the reference 163 title and the full Article cell printed for reference 170. The reference 163 title is a prefix substring of the reference 170 cell, and the remainder after removing it is the distinct reference 170 title. Two different bibliography entries therefore share one Table 2 row, while reference 163 also has its own row earlier in the same table.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Table 2 row for reference 170 does not contain one article title. Its Article cell begins with the exact title of reference 163, 'Missing network data a comparison of different imputation methods', and then continues with the different title 'Neighborhoodaware autoencoder for missing value imputation', which belongs to reference 170. The reference list shows these are two separate papers by different authors in different venues. Because Table 3 codes reference 170 as using RMSE, a reader cannot tell from Table 2 whether that coding refers to the network-data paper, the autoencoder paper, or a mixture of both.
  - **Anchor (Table 2, row for reference 170 (Article column), `table`, `parsed/paper.md`):**
    > Missing network data a comparison of different imputation methods Neighborhoodaware autoencoder for
  - **Anchor (Table 2, row for reference 170 (Citation, Year and Publisher columns), `table`, `parsed/paper.md`):**
    > [170]
    > 2021
    > IEEE
  - **Anchor (Table 2, row for reference 163 (Article column), `table`, `parsed/paper.md`):**
    > Missing network data a
    > comparison of different
    > imputation methods
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. The Article cell for reference 170 in Table 2 begins with the exact title of reference 163, 'Missing network data a comparison of different imputation methods', and then continues with the separate title 'Neighborhoodaware autoencoder for missing value imputation'. The bibliography confirms these are two different papers (reference 163 is the 2018 network-data comparison; reference 170 is the neighbourhood-aware autoencoder paper in the 2020 European Signal Processing Conference), and reference 163 also has its own separate Table 2 row. No text elsewhere in the paper corrects or explains the merged cell. This is a genuine minor citation flaw.
  - **Anchor (Table 2, row for reference 170 (Article column), `table`, `parsed/paper.md`):**
    > Missing network data a comparison of different imputation methods Neighborhoodaware autoencoder for
  - **Anchor (Table 2, row for reference 170 (Citation, Year and Publisher columns), `table`, `parsed/paper.md`):**
    > [170]
    > 2021
    > IEEE
  - **Anchor (Table 2, row for reference 163 (Article column), `table`, `parsed/paper.md`):**
    > Missing network data a
    > comparison of different
    > imputation methods

### [MEDIUM] Definition of mean squared error contradicts its own equation (`tkt_ad496cb07e03`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The sentence introducing the mean squared error equation says it 'is equal to the sum of variance and squared predicted missing value'. That is not mean squared error. The equation itself, and a later sentence in the same section, correctly define it as the average of squared differences between actual and predicted values. A small numeric example proves the worded version is wrong: with actual values 2 and 4 and predicted values 1 and 1, mean squared error is 5, while 'variance plus squared predicted value' gives 2. The correct breakdown of mean squared error uses the variance of the errors plus the squared average error, not the squared prediction. Readers following the words rather than the equation would compute the wrong quantity, although the paper's own experiment uses RMSE and is not affected.

**Evidence Anchors:**
- **Location:** Performance metrics for missing data imputation, Mean Squared Error subsection, sentence introducing Equation 19 (`text`, file `parsed/paper.md`)
> While MSE is equal to the sum of variance and squared predicted missing value as in the
- **Location:** Performance metrics for missing data imputation, paragraph after Equations 18-20 (`text`, file `parsed/paper.md`)
> MSE measures the average squared difference between the predicted missing values

**Math / Logic Trace:**

Equation 19 defines MSE as (1/m) sum (yi - predicted_i)^2. For y=(2,4), yhat=(1,1) this equals ((2-1)^2+(4-1)^2)/2 = 5. The literal worded definition, variance of y (population value 1) plus mean squared prediction (1), equals 2. Substituting variance of errors (1) for variance of y still gives 2 with squared predictions. The identity that does hold is MSE = Var(errors) + (mean error)^2 = 1 + 2^2 = 5, which uses the squared average error, not the squared predicted value. The sentence therefore contradicts both Equation 19 and the later correct sentence in the same section.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The sentence introducing the mean squared error equation says it 'is equal to the sum of variance and squared predicted missing value'. That is not mean squared error. The equation itself, and a later sentence in the same section, correctly define it as the average of squared differences between actual and predicted values. A small numeric example proves the worded version is wrong: with actual values 2 and 4 and predicted values 1 and 1, mean squared error is 5, while 'variance plus squared predicted value' gives 2. The correct breakdown of mean squared error uses the variance of the errors plus the squared average error, not the squared prediction. Readers following the words rather than the equation would compute the wrong quantity, although the paper's own experiment uses RMSE and is not affected.
  - **Anchor (Performance metrics for missing data imputation, Mean Squared Error subsection, sentence introducing Equation 19, `text`, `parsed/paper.md`):**
    > While MSE is equal to the sum of variance and squared predicted missing value as in the
  - **Anchor (Performance metrics for missing data imputation, paragraph after Equations 18-20, `text`, `parsed/paper.md`):**
    > MSE measures the average squared difference between the predicted missing values
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified, including by recomputation. The sentence introducing Equation 19 says mean squared error 'is equal to the sum of variance and squared predicted missing value', but Equation 19 itself and a later sentence in the same section correctly define it as the average squared difference between actual and predicted values. With actual values 2 and 4 and predicted values 1 and 1, the equation gives 5, while the worded version gives 2 under either reading of variance; the correct breakdown is variance of the errors plus the squared average error (1 + 4 = 5), not squared predictions. The later correct sentence contradicts the earlier one rather than curing it, and no footnote or appendix defends the wording. The paper's own experiment uses root mean squared error, so the impact is minor.
  - **Anchor (Performance metrics for missing data imputation, Mean Squared Error subsection, sentence introducing Equation 19, `text`, `parsed/paper.md`):**
    > While MSE is equal to the sum of variance and squared predicted missing value as in the
  - **Anchor (Performance metrics for missing data imputation, paragraph after Equations 18-20, `text`, `parsed/paper.md`):**
    > MSE measures the average squared difference between the predicted missing values

### [MEDIUM] Abstract claims testing up to 20% missing data, but no 20% test appears (`tkt_620908ba5bb2`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The abstract says evaluation used induced missing values at rates from 5% to 20%. The experiment text and both results tables only report 5%, 10% and 15%. There is no 20% row or result anywhere in Tables 4 or 5, so a reader cannot check performance at the highest rate the abstract advertises. This does not change the 5-15% comparisons, but it overstates what was actually tested.

**Evidence Anchors:**
- **Location:** Abstract (`text`)
> data with induced missing values at missingness rate of 5% to 20%.
- **Location:** Experimental evaluation on machine learning methods (`text`)
> missing to 5%, 10% and 15% across all observations.
- **Location:** Table 4 (`table`)
> Table 4 RMSE of KNN and RF imputation at different ratios on the Iris dataset
- **Location:** Table 5 (`table`)
> Table 5 RMSE of KNN and RF imputation at different ratios on the ID fan dataset

**Math / Logic Trace:**

Abstract range is 5% to 20%. The tested rows transcribed from Table 4 (Iris) and Table 5 (ID fan) are {5, 10, 15} in both tables, and the experimental text states the same three rates. Max tested = 15%, and 20 is not in the tested set. The standalone script hard-codes the abstract range and the table rates and prints the missing rate as [20].

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The abstract says evaluation used induced missing values at rates from 5% to 20%. The experiment text and both results tables only report 5%, 10% and 15%. There is no 20% row or result anywhere in Tables 4 or 5, so a reader cannot check performance at the highest rate the abstract advertises. This does not change the 5-15% comparisons, but it overstates what was actually tested.
  - **Anchor (Abstract, `text`):**
    > data with induced missing values at missingness rate of 5% to 20%.
  - **Anchor (Experimental evaluation on machine learning methods, `text`):**
    > missing to 5%, 10% and 15% across all observations.
  - **Anchor (Table 4, `table`):**
    > Table 4 RMSE of KNN and RF imputation at different ratios on the Iris dataset
  - **Anchor (Table 5, `table`):**
    > Table 5 RMSE of KNN and RF imputation at different ratios on the ID fan dataset
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in the full text: the abstract states induced missingness of 5% to 20%, that wording is the only 20% rate anywhere in the paper, and the experiment text plus Tables 4 and 5 report only 5%, 10% and 15% rows with empty table footnotes. No 20% result is presented in the discussion, conclusion or tables, so the abstract overstates the tested range exactly as the ticket claims. Minor tier is proportionate because the reported 5-15% comparisons themselves are unaffected.
  - **Anchor (Abstract, `text`):**
    > data with induced missing values at missingness rate of 5% to 20%.
  - **Anchor (Experimental evaluation on machine learning methods, `text`):**
    > missing to 5%, 10% and 15% across all observations.
  - **Anchor (Table 4, `table`):**
    > Table 4 RMSE of KNN and RF imputation at different ratios on the Iris dataset
  - **Anchor (Table 5, `table`):**
    > Table 5 RMSE of KNN and RF imputation at different ratios on the ID fan dataset

### [MEDIUM] Neighbour count was picked for best accuracy in the same experiment that judges it (`tkt_de9f9f96e2ea`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `multiple_comparisons`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The neighbouring-values method was tried with 1 through 5 neighbours, the most accurate value (4 neighbours) was kept, and that chosen setting is the entry reported in Tables 4 and 5. The text does not describe choosing the neighbour count on separate data, and no results for the five tried values are shown for either dataset or rate. As described, the same hidden values used to judge accuracy also appear to have been used to pick this method's setting, giving it an advantage the random-forest method was not given in the same way. This mainly weakens the Iris comparisons where the neighbouring-values method wins at 10% and 15%; it does not explain away the random forest's large wins on the ID fan data.

**Evidence Anchors:**
- **Location:** Experimental evaluation on machine learning methods (`text`)
> The value of K was chosen based on experimental results starting with K = 1 and stopped at K = 5
- **Location:** Experimental evaluation on machine learning methods (`text`)
> used for the experiment which was K = 4. The Euclidean distance measure was used on
- **Location:** Experimental evaluation on machine learning methods (`text`)
> RMSE performance measure was then used to help quantify the accuracy of the estimated values compared to the actual

**Math / Logic Trace:**

Candidates tried = {1,2,3,4,5}; chosen K = 4, which is in the candidate set. Tables 4 and 5 each show only one neighbouring-values result column (at the chosen K), i.e. 0 per-K error values are reported for K=1..5 for any dataset or rate, and the script prints this count together with the absence of any separately described tuning data. Selecting the best of 5 settings on the judged values and then reporting that setting's score on the same values is a selection bias that the reported tables cannot reveal or correct.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The neighbouring-values method was tried with 1 through 5 neighbours, the most accurate value (4 neighbours) was kept, and that chosen setting is the entry reported in Tables 4 and 5. The text does not describe choosing the neighbour count on separate data, and no results for the five tried values are shown for either dataset or rate. As described, the same hidden values used to judge accuracy also appear to have been used to pick this method's setting, giving it an advantage the random-forest method was not given in the same way. This mainly weakens the Iris comparisons where the neighbouring-values method wins at 10% and 15%; it does not explain away the random forest's large wins on the ID fan data.
  - **Anchor (Experimental evaluation on machine learning methods, `text`):**
    > The value of K was chosen based on experimental results starting with K = 1 and stopped at K = 5
  - **Anchor (Experimental evaluation on machine learning methods, `text`):**
    > used for the experiment which was K = 4. The Euclidean distance measure was used on
  - **Anchor (Experimental evaluation on machine learning methods, `text`):**
    > RMSE performance measure was then used to help quantify the accuracy of the estimated values compared to the actual
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** The experiment text gives a positive sequence, not merely an omission: K was tried from 1 to 5, the best-accurate value K=4 was then used for the experiment, accuracy was quantified by RMSE in the same experiment section, no per-K results are shown in Tables 4-5, and no separate tuning data or protocol is described anywhere in the paper. The ticket's hedged wording ('as described' / 'appear to have been used') is therefore proportionate: on the paper as written, selection bias favouring KNN cannot be excluded, mainly for the Iris 10% and 15% cells where KNN wins, while the ticket correctly notes this does not explain away the large RF wins on ID fan.
  - **Anchor (Experimental evaluation on machine learning methods, `text`):**
    > The value of K was chosen based on experimental results starting with K = 1 and stopped at K = 5
  - **Anchor (Experimental evaluation on machine learning methods, `text`):**
    > used for the experiment which was K = 4. The Euclidean distance measure was used on
  - **Anchor (Experimental evaluation on machine learning methods, `text`):**
    > RMSE performance measure was then used to help quantify the accuracy of the estimated values compared to the actual

### [LOW] AUC paragraph misnames the false-positive rate (`tkt_d88a24e5c0dc`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the Area under the curve subsection, the paper correctly introduces the true positive rate and the false positive rate, but then defines the second one with the wrong name: it says 'the TPR is the proportion of all negatives that are wrongly imputed as positives'. The proportion of negatives wrongly called positive is the false positive rate, exactly as the paper's own next equation (Equation 22, FPR = FP/(FP+TN)) states. The same paragraph also expands ROC as 'Root Receiver Operator Characteristic', whereas ROC stands for Receiver Operating Characteristic. A reader learning these terms from this survey would swap two basic rates, although the paper's experiment does not use AUC, so its results are unaffected.

**Evidence Anchors:**
- **Location:** Performance metrics for missing data imputation, Area under the curve subsection (`text`, file `parsed/paper.md`)
> summary of the Root Receiver Operator Characteristic (ROC) curve
- **Location:** Performance metrics for missing data imputation, Area under the curve subsection (`text`, file `parsed/paper.md`)
> and the TPR is the proportion
> of all negatives that are wrongly imputed as positives [144]. The true positive rate and
- **Location:** Performance metrics for missing data imputation, Equation 22 (`text`, file `parsed/paper.md`)
> FPR =
> FP
> FP + TN

**Math / Logic Trace:**

With TP=8, FN=2, FP=1, TN=9: TPR = TP/(TP+FN) = 8/10 = 0.8 (Equation 21), while the proportion of all negatives wrongly called positive is FP/(FP+TN) = 1/10 = 0.1, which is FPR by Equation 22, not TPR. The script verifies both equalities. The sentence therefore contradicts the paper's own Equations 21 and 22.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the Area under the curve subsection, the paper correctly introduces the true positive rate and the false positive rate, but then defines the second one with the wrong name: it says 'the TPR is the proportion of all negatives that are wrongly imputed as positives'. The proportion of negatives wrongly called positive is the false positive rate, exactly as the paper's own next equation (Equation 22, FPR = FP/(FP+TN)) states. The same paragraph also expands ROC as 'Root Receiver Operator Characteristic', whereas ROC stands for Receiver Operating Characteristic. A reader learning these terms from this survey would swap two basic rates, although the paper's experiment does not use AUC, so its results are unaffected.
  - **Anchor (Performance metrics for missing data imputation, Area under the curve subsection, `text`, `parsed/paper.md`):**
    > summary of the Root Receiver Operator Characteristic (ROC) curve
  - **Anchor (Performance metrics for missing data imputation, Area under the curve subsection, `text`, `parsed/paper.md`):**
    > and the TPR is the proportion
    > of all negatives that are wrongly imputed as positives [144]. The true positive rate and
  - **Anchor (Performance metrics for missing data imputation, Equation 22, `text`, `parsed/paper.md`):**
    > FPR =
    > FP
    > FP + TN
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified, including by recomputation. The Area under the curve subsection first defines the true positive rate correctly, then calls 'the proportion of all negatives that are wrongly imputed as positives' the TPR. That proportion is the false positive rate, as the paper's own Equation 22 (FPR = FP/(FP+TN)) states; for example with TP=8, FN=2, FP=1, TN=9 the true positive rate is 0.8 while the proportion of negatives wrongly called positive is 0.1. The same paragraph also expands ROC incorrectly as 'Root Receiver Operator Characteristic'. No footnote, discussion or appendix corrects these names. Area under the curve is not used in the paper's own experiment, so this is a genuine minor flaw.
  - **Anchor (Performance metrics for missing data imputation, Area under the curve subsection, `text`, `parsed/paper.md`):**
    > summary of the Root Receiver Operator Characteristic (ROC) curve
  - **Anchor (Performance metrics for missing data imputation, Area under the curve subsection, `text`, `parsed/paper.md`):**
    > and the TPR is the proportion
    > of all negatives that are wrongly imputed as positives [144]. The true positive rate and
  - **Anchor (Performance metrics for missing data imputation, Equation 22, `text`, `parsed/paper.md`):**
    > FPR =
    > FP
    > FP + TN


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 1)

Preserved for precision auditing, false-positive analysis, and prompt tuning.

<details>
<summary>Expand 1 withdrawn ticket(s)</summary>

### [LOW] Most papers coded in Table 3 are absent from Table 2 (`tkt_ad0fc0f110ef`)

- **Verdict:** `WITHDRAWN`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Comparisons section introduces Table 2 as details of the selected articles, then says articles were selected for Table 3 based on whether they cover the most popular evaluation methods. In fact the two selections barely overlap: Table 2 lists 44 articles and Table 3 codes 23 publications, but only 10 of the 23 Table 3 publications appear in Table 2. The other 13 (references 125, 129, 74, 131, 133, 135, 130, 128, 15, 142, 38, 13 and 141) are coded for their metrics in Table 3 without any publication details in Table 2, and the text never explains why the two selected sets differ so much. A reader therefore cannot check most of Table 3's metric coding against the publication information the survey itself provides in Table 2.

**Evidence Anchors:**
- **Location:** Comparisons section, Evaluation metrics introduction to Tables 2 and 3 (`text`, file `parsed/paper.md`)
> Table 2 shows details of different selected articles that were researched on missing data
> handling using different techniques and the journals, books, conference they were published on. We selected articles in Table 3 for metrics used to evaluate different missing values handling approaches. The selection is based on whether the article covers the

**Math / Logic Trace:**

Counting citation numbers transcribed from the two tables: Table 2 has 44 rows, Table 3 has 23 rows, their intersection has 10 entries, so 23 - 10 = 13 Table 3 entries (56.5%) have no Table 2 row. The script lists both sets and the difference. No sentence in the Comparisons section states a reason for the two selections to differ.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Comparisons section introduces Table 2 as details of the selected articles, then says articles were selected for Table 3 based on whether they cover the most popular evaluation methods. In fact the two selections barely overlap: Table 2 lists 44 articles and Table 3 codes 23 publications, but only 10 of the 23 Table 3 publications appear in Table 2. The other 13 (references 125, 129, 74, 131, 133, 135, 130, 128, 15, 142, 38, 13 and 141) are coded for their metrics in Table 3 without any publication details in Table 2, and the text never explains why the two selected sets differ so much. A reader therefore cannot check most of Table 3's metric coding against the publication information the survey itself provides in Table 2.
  - **Anchor (Comparisons section, Evaluation metrics introduction to Tables 2 and 3, `text`, `parsed/paper.md`):**
    > Table 2 shows details of different selected articles that were researched on missing data
    > handling using different techniques and the journals, books, conference they were published on. We selected articles in Table 3 for metrics used to evaluate different missing values handling approaches. The selection is based on whether the article covers the
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** The counts are correct (Table 2 lists 44 articles, Table 3 codes 23 publications, 10 overlap and 13 do not), but the flaw interpretation is overstated and already addressed by the authors. The text states different selection bases for the two tables: Table 2 gives details of selected articles researched on missing-data handling using different techniques, while articles for Table 3 were selected based on whether they cover the most popular evaluation methods. The paper never claims Table 3 is a subset of Table 2, and all 23 Table 3 publications remain identifiable through the numbered reference list. Different-scope selections therefore do not by themselves show incorrect or internally inconsistent content, so this ticket should not stand as a flaw.
  - **Anchor (Comparisons section, Evaluation metrics introduction to Tables 2 and 3, `text`, `parsed/paper.md`):**
    > Table 2 shows details of different selected articles that were researched on missing data
    > handling using different techniques and the journals, books, conference they were published on. We selected articles in Table 3 for metrics used to evaluate different missing values handling approaches. The selection is based on whether the article covers the
  - **Anchor (Comparisons section, Evaluation metrics introduction to Tables 2 and 3, `text`, `parsed/paper.md`):**
    > We selected articles in Table 3 for metrics used to evaluate different missing values handling approaches.
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `WITHDRAWN`
  - **Rationale:** Withdrawn because the Meta-Reviewer's cited EvidenceAnchors genuinely invalidate the central interpretation of my R1 ticket. The counts (44 rows in Table 2, 23 rows in Table 3, 10 overlapping and 13 Table 3 publications absent from Table 2) are not in dispute, but my headline claimed this was 'with no explanation' and my summary claimed the text never explains why the two selections differ. Re-reading the full passage at lines 1122-1124 of parsed/paper.md (including the continuation 'most popular evaluation methods' that my R1 quote truncated) shows the authors state distinct selection bases in the same paragraph: Table 2 lists selected missing-data articles by technique and venue, whereas Table 3 articles were selected for the evaluation metrics they cover. The paper never claims Table 3 is a subset of Table 2, so non-overlap between two differently-scoped selections does not by itself show incorrect or internally inconsistent content. The invalidating evidence is therefore the Meta-Reviewer's anchors 'Table 2 shows details of different selected articles...' and 'We selected articles in Table 3 for metrics used to evaluate different missing values handling approaches.', which I now accept.
  - **Anchor (Comparisons section, Evaluation metrics introduction to Tables 2 and 3, `text`, `parsed/paper.md`):**
    > Table 2 shows details of different selected articles that were researched on missing data
    > handling using different techniques and the journals, books, conference they were published on. We selected articles in Table 3 for metrics used to evaluate different missing values handling approaches. The selection is based on whether the article covers the
    > most popular evaluation methods.
  - **Anchor (Comparisons section, Evaluation metrics introduction to Tables 2 and 3, `text`, `parsed/paper.md`):**
    > We selected articles in Table 3 for metrics used to evaluate different missing values handling approaches.
  - **Anchor (Comparisons section, Evaluation metrics introduction to Tables 2 and 3, `text`, `parsed/paper.md`):**
    > The selection is based on whether the article covers the
    > most popular evaluation methods.

</details>
