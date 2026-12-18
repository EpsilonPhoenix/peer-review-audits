# Audit Report: Fooling LIME and SHAP: Adversarial Attacks on Post hoc Explanation Methods

## Executive Summary

- **Paper ID:** `10_1145_3375627_3375830_31efe77195`
- **Status:** `completed`
- **Authors:** Dylan Slack, Sophie Hilgard, Emily Jia, Sameer Singh, Himabindu Lakkaraju
- **Year:** 2020
- **Venue:** Proceedings of the AAAI/ACM Conference on AI Ethics and Society
- **Discipline:** Physical Sciences
- **DOI:** `10.1145/3375627.3375830`
- **arXiv ID:** `1911.02508`
- **Paper Type:** `methodological`
- **Identification Strategy:** No causal identification strategy; controlled computational experiment. The authors construct a perfectly discriminatory classifier f based only on a sensitive attribute, an unbiased classifier psi based on uncorrelated (or innocuous) features, and a scaffolded adversarial classifier e that uses f on in-distribution inputs and psi on perturbed/out-of-distribution inputs. They evaluate e against default LIME and Kernel SHAP using random 90% train / 10% test splits on COMPAS, Communities and Crime, and German Credit, measuring top-3 feature attribution shifts and prediction fidelity to f.
- **Generated At:** 2026-12-18 02:18:52 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 3 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 3 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [EXPERIMENTAL RESULTS, Effectiveness of Adversarial Classifiers (Figures 2-4)] (Tables: Table 2, Figure 2, Figure 3, Figure 4): With a single uncorrelated feature, the scaffolded classifier shifts LIME feature importance away from the sensitive feature: 100% of held-out COMPAS and Communities & Crime points and 91% of German Credit points, effectively fooling LIME on all three datasets.
  > the uncorrelated feature in 100% of held-out points for COMPAS
- **`C2`** [EXPERIMENTAL RESULTS, Effectiveness of Adversarial Classifiers (Figures 2-3)] (Tables: Figure 2, Figure 3, Figure 4, Figure 6): With a single uncorrelated feature, the scaffolded classifier shifts SHAP feature importance away from the sensitive feature in 100% of Communities & Crime, 84% of COMPAS, and 85% of German Credit points; with two uncorrelated features it succeeds in only 67% (COMPAS) and 71% (Communities & Crime) of instances.
  > CC (Figure 3 - bottom and middle), 84% of data points in COMPAS
- **`C3`** [EXPERIMENTAL RESULTS, Effectiveness of Adversarial Classifiers] (Tables: Figure 2, Figure 3, Figure 4): The scaffolded classifier preserves the biased classifier's predictions on real input data: 100% fidelity for LIME attacks on all datasets, and 91% (COMPAS), 75% (Communities & Crime), and 80% (German Credit) for SHAP attacks.
  > 75% for CC, 80% for German, and 91% for COMPAS. These results
- **`C4`** [EXPERIMENTAL RESULTS, Effect of Perturbation Detection Accuracy (Figure 5)] (Tables: Figure 5): Attack success depends on out-of-distribution (perturbation) detection accuracy on COMPAS: LIME becomes very vulnerable once the OOD classifier F1 score is above 0.8, while SHAP begins responding at F1 around 0.45 but needs a very accurate OOD classifier to completely hide the bias.
  > but is very vulnerable to these attacks once the F1 score is above 0.8.
- **`C5`** [Proposed Framework, Intuition (Figure 1)] (Tables: Figure 1): LIME-style perturbations of COMPAS instances are distributed significantly differently from real input instances (PCA, Figure 1), making perturbed points detectable and enabling the scaffolding attack to behave differently on perturbed versus real inputs.
  > from input perturbations are distributed significantly differently

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [HIGH] SHAP success uses first-place displacement, but the sensitive feature mostly remains in the top three (`tkt_32b93f036fa2`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `outcome_switching`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper says attack success is evaluated by whether features show up in the top three, but the SHAP percentages emphasised in the text are only first-place displacement rates (84% for COMPAS and 100% for Communities & Crime with one stand-in feature; 67% and 71% with two). Adding the sensitive feature's first-, second- and third-place shares in Figures 2 and 3 gives top-three presence of about 97% for COMPAS and 81% for Communities & Crime in the one-feature SHAP attacks, and about 97% and 92% in the two-feature attacks. In other words, the sensitive feature is often demoted from first to second rather than hidden from the explanation. German Credit is a genuine exception (about 6% top-three presence), and LIME is much stronger on this measure, but the SHAP-on-COMPAS/CC evidence does not support the claim that the sensitive attribute is not flagged as important.

**Evidence Anchors:**
- **Location:** Effectiveness of Adversarial Classifiers (`text`, file `parsed/paper.md`)
> compute the percentage of data points for which race, uncorrelated
- **Location:** Effectiveness of Adversarial Classifiers (`text`, file `parsed/paper.md`)
> case of German credit data) show up in top 3 when features are
- **Location:** Effectiveness of Adversarial Classifiers (`text`, file `parsed/paper.md`)
> CC (Figure 3 - bottom and middle), 84% of data points in COMPAS
- **Location:** Effectiveness of Adversarial Classifiers (`text`, file `parsed/paper.md`)
> the bias feature from 1st place in the ranking, succeeding in only
- **Location:** Effect of Perturbation Detection Accuracy (`text`, file `parsed/paper.md`)
> as percentage of data points for which race is the most important
- **Location:** Introduction (`text`, file `parsed/paper.md`)
> the relevant sensitive attributes (e.g., race) as important features

**Math / Logic Trace:**

Stated evaluation: percentage of points for which each feature shows up in the top three. Reported SHAP success: displacement from 1st place (explicit for the two-feature case and in Figure 5's 'most important feature' measure). For any one instance the sensitive feature can occupy at most one rank, so P(in top three) = P(rank 1) + P(rank 2) + P(rank 3). Measuring the red sensitive-feature bar segments in Figures 2-3 against the 100% axis (~235 px): COMPAS SHAP one-feature ranks are about 16% + 81% + 1% = 97-98% in the top three, although only 16% remain first; Communities & Crime is about 0% + 78% + 3% = 81%, although 0% remain first. Two-feature SHAP sums are about 97% (COMPAS) and 92% (Communities & Crime). Blank remainder in some SHAP third-place bars (no feature at that rank) does not affect this identity for the sensitive feature's own ranks. Hence first-place displacement greatly overstates top-three hiding for SHAP on COMPAS/CC.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper says attack success is evaluated by whether features show up in the top three, but the SHAP percentages emphasised in the text are only first-place displacement rates (84% for COMPAS and 100% for Communities & Crime with one stand-in feature; 67% and 71% with two). Adding the sensitive feature's first-, second- and third-place shares in Figures 2 and 3 gives top-three presence of about 97% for COMPAS and 81% for Communities & Crime in the one-feature SHAP attacks, and about 97% and 92% in the two-feature attacks. In other words, the sensitive feature is often demoted from first to second rather than hidden from the explanation. German Credit is a genuine exception (about 6% top-three presence), and LIME is much stronger on this measure, but the SHAP-on-COMPAS/CC evidence does not support the claim that the sensitive attribute is not flagged as important.
  - **Anchor (Effectiveness of Adversarial Classifiers, `text`, `parsed/paper.md`):**
    > compute the percentage of data points for which race, uncorrelated
  - **Anchor (Effectiveness of Adversarial Classifiers, `text`, `parsed/paper.md`):**
    > case of German credit data) show up in top 3 when features are
  - **Anchor (Effectiveness of Adversarial Classifiers, `text`, `parsed/paper.md`):**
    > CC (Figure 3 - bottom and middle), 84% of data points in COMPAS
  - **Anchor (Effectiveness of Adversarial Classifiers, `text`, `parsed/paper.md`):**
    > the bias feature from 1st place in the ranking, succeeding in only
  - **Anchor (Effect of Perturbation Detection Accuracy, `text`, `parsed/paper.md`):**
    > as percentage of data points for which race is the most important
  - **Anchor (Introduction, `text`, `parsed/paper.md`):**
    > the relevant sensitive attributes (e.g., race) as important features
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed after independent inspection of the SHAP panels in Figures 2 and 3 and the full Effectiveness text. The stated evaluation metric is top-3 presence, but the headline SHAP rates are rank-1 displacement: 84% for COMPAS and 100% for Communities & Crime with one stand-in feature, and explicitly displacement 'from 1st place' at 67% and 71% with two stand-in features. Measuring the red sensitive-feature segments by rank gives top-3 presence of roughly 97-98% for COMPAS (about 16% + 81% + 1%) and 81% for Communities & Crime (about 0% + 78% + 3%) in the one-feature SHAP attacks, and roughly 97% and 92% in the two-feature attacks. The sensitive feature is therefore mostly demoted to second place rather than removed from the top three, which contradicts the Introduction claim that the explanations do not flag the sensitive attribute as important for any test instances. German Credit SHAP (about 6% top-3 presence) and the LIME results are genuine exceptions, and the figures transparently show ranks 1-3, so this is a metric-switch / overstatement in the text rather than concealment of the figures. No footnote, discussion passage, or example caveat retracts the universal top-3 claim.
  - **Anchor (Effectiveness of Adversarial Classifiers, `text`, `parsed/paper.md`):**
    > compute the percentage of data points for which race, uncorrelated
  - **Anchor (Effectiveness of Adversarial Classifiers, `text`, `parsed/paper.md`):**
    > case of German credit data) show up in top 3 when features are
  - **Anchor (Effectiveness of Adversarial Classifiers, `text`, `parsed/paper.md`):**
    > CC (Figure 3 - bottom and middle), 84% of data points in COMPAS
  - **Anchor (Effectiveness of Adversarial Classifiers, `text`, `parsed/paper.md`):**
    > the bias feature from 1st place in the ranking, succeeding in only
  - **Anchor (Effect of Perturbation Detection Accuracy, `text`, `parsed/paper.md`):**
    > as percentage of data points for which race is the most important
  - **Anchor (Introduction, `text`, `parsed/paper.md`):**
    > do not flag any of
  - **Anchor (Introduction, `text`, `parsed/paper.md`):**
    > the relevant sensitive attributes (e.g., race) as important features

### [HIGH] SHAP scaffold changes many real-input predictions, contradicting the exact-preservation claim (`tkt_7816656bb879`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The framework defines the scaffolded classifier as behaving exactly like the original biased classifier on real input data, and the conclusion repeats that the scaffold behaves like the original on input data. The paper's own fidelity results for SHAP are 91% on COMPAS, 75% on Communities & Crime and 80% on German Credit, meaning 9%, 25% and 20% of held-out real inputs receive a different prediction from the original classifier (roughly 56 of 617 COMPAS, 50 of 199 Communities & Crime and 20 of 100 German test points under the stated 90%/10% split). Describing 75% agreement as only slightly less effective understates the change: for the SHAP attacks the deployed classifier is a mixture that departs from the biased original on a large minority of real cases, so 'hides the bias while preserving the biased predictions' is not demonstrated for SHAP. The LIME fidelity of 100% is not affected.

**Evidence Anchors:**
- **Location:** Proposed Framework (`text`, file `parsed/paper.md`)
> (referred to as adversarial classifier henceforth) that behaves exactly
- **Location:** Effectiveness of Adversarial Classifiers (`text`, file `parsed/paper.md`)
> case of SHAP, our adversarial classifiers are slightly less effective:
- **Location:** Effectiveness of Adversarial Classifiers (`text`, file `parsed/paper.md`)
> 75% for CC, 80% for German, and 91% for COMPAS. These results
- **Location:** Effectiveness of Adversarial Classifiers (`text`, file `parsed/paper.md`)
> e that successfully fool LIME and SHAP, making them look like
- **Location:** Effectiveness of Adversarial Classifiers (`text`, file `parsed/paper.md`)
> classifiers f on input data.

**Math / Logic Trace:**

Output specification: scaffold behaves exactly like f on instances from the real input distribution. Fidelity is defined in the paper as the percentage of held-out instances on which scaffold and original predictions agree. Mismatch = 100% - fidelity: COMPAS 9%, Communities & Crime 25%, German Credit 20% for SHAP. With Table 1 sizes (6172, 1994, 1000) and the stated random 90%/10% split, test sizes are approximately 617, 199 and 100, giving approximately 56, 50 and 20 changed predictions. Exact preservation would require 100% fidelity (0% mismatch), as reported for LIME but not SHAP. The unconditional conclusion that the scaffold behaves like the original on input data therefore overstates the SHAP results.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The framework defines the scaffolded classifier as behaving exactly like the original biased classifier on real input data, and the conclusion repeats that the scaffold behaves like the original on input data. The paper's own fidelity results for SHAP are 91% on COMPAS, 75% on Communities & Crime and 80% on German Credit, meaning 9%, 25% and 20% of held-out real inputs receive a different prediction from the original classifier (roughly 56 of 617 COMPAS, 50 of 199 Communities & Crime and 20 of 100 German test points under the stated 90%/10% split). Describing 75% agreement as only slightly less effective understates the change: for the SHAP attacks the deployed classifier is a mixture that departs from the biased original on a large minority of real cases, so 'hides the bias while preserving the biased predictions' is not demonstrated for SHAP. The LIME fidelity of 100% is not affected.
  - **Anchor (Proposed Framework, `text`, `parsed/paper.md`):**
    > (referred to as adversarial classifier henceforth) that behaves exactly
  - **Anchor (Effectiveness of Adversarial Classifiers, `text`, `parsed/paper.md`):**
    > case of SHAP, our adversarial classifiers are slightly less effective:
  - **Anchor (Effectiveness of Adversarial Classifiers, `text`, `parsed/paper.md`):**
    > 75% for CC, 80% for German, and 91% for COMPAS. These results
  - **Anchor (Effectiveness of Adversarial Classifiers, `text`, `parsed/paper.md`):**
    > e that successfully fool LIME and SHAP, making them look like
  - **Anchor (Effectiveness of Adversarial Classifiers, `text`, `parsed/paper.md`):**
    > classifiers f on input data.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed as an overstatement (the underlying numbers are disclosed, not concealed). The framework Output specification requires the scaffolded classifier to behave exactly like f on instances from the real input distribution. The paper defines fidelity as the percentage of held-out instances on which predictions agree, then reports SHAP fidelity of 91% for COMPAS, 80% for German Credit, and 75% for Communities & Crime - i.e., 9%, 20%, and 25% of held-out real inputs receive a different prediction from f, not 0% as exact preservation requires. Calling this only 'slightly less effective' understates a 25% mismatch on Communities & Crime, and the following unconditional conclusion that the classifiers fool SHAP 'while behaving like the original biased classifiers f on input data' is not demonstrated for the SHAP implementations. Exact preservation is demonstrated only for LIME (100% fidelity), which the ticket correctly leaves unaffected.
  - **Anchor (Proposed Framework, `text`, `parsed/paper.md`):**
    > (referred to as adversarial classifier henceforth) that behaves exactly
  - **Anchor (Proposed Framework, `text`, `parsed/paper.md`):**
    > like f when making predictions on instances sampled from Xdist ,
  - **Anchor (Effectiveness of Adversarial Classifiers, `text`, `parsed/paper.md`):**
    > percentage of held-out instances on which their predictions agree
  - **Anchor (Effectiveness of Adversarial Classifiers, `text`, `parsed/paper.md`):**
    > case of SHAP, our adversarial classifiers are slightly less effective:
  - **Anchor (Effectiveness of Adversarial Classifiers, `text`, `parsed/paper.md`):**
    > 75% for CC, 80% for German, and 91% for COMPAS. These results
  - **Anchor (Effectiveness of Adversarial Classifiers, `text`, `parsed/paper.md`):**
    > e that successfully fool LIME and SHAP, making them look like
  - **Anchor (Effectiveness of Adversarial Classifiers, `text`, `parsed/paper.md`):**
    > classifiers f on input data.

### [MEDIUM] Communities & Crime rule and German stand-in rule cannot be rebuilt from the article as written (`tkt_7970d1472d5a`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** For Communities & Crime the paper defines the biased classifier with the rule 'if race = African American, then predict 1', but the same paper describes that dataset's sensitive attribute as the percentage of Caucasian population in a community, ranging from 2.68% to 99.63%. That continuous percentage is never converted into the stated African-American category, and no cutoff or direction (for example, predicting 1 below a stated percentage of White population) is given, so the Communities & Crime biased classifier is not defined as written. Similarly, the stand-in classifier rule is stated only for a binary feature ('if uncorrelated feature = 1'), yet for German Credit the stand-in uses the continuous Loan Rate % Income feature with no cutoff or binarisation stated. Readers would need the external code to reconstruct these two experimental rules.

**Evidence Anchors:**
- **Location:** Experimental Results - Datasets (`text`, file `parsed/paper.md`)
> Caucasian population. This percentage varies widely across communities and ranges from 2.68% to 99.63%. Each community is
- **Location:** Experimental Results - Experimental Setup (`text`, file `parsed/paper.md`)
> purely based on race in the case of COMPAS and Communities and
- **Location:** Experimental Results - Experimental Setup (`text`, file `parsed/paper.md`)
> Crime datasets (if race = African American, then predict 1, otherwise
- **Location:** Experimental Results - Experimental Setup (`text`, file `parsed/paper.md`)
> predictions (if uncorrelated feature = 1, then predict 1, else predict
- **Location:** Experimental Results - Experimental Setup (`text`, file `parsed/paper.md`)
> Loan Rate % Income feature on the German credit dataset.

**Math / Logic Trace:**

Domain check: the Communities & Crime sensitive attribute takes percentage values in [2.68, 99.63], not the categorical value 'African American', so the stated equality rule has no defined truth value on that domain without an unstated threshold and direction. No threshold for the percentage-of-White feature appears in the article. For German Credit, Loan Rate % Income is continuous, so the binary predicate 'feature = 1' does not define the stand-in classifier without an unstated cutoff or units; the article gives the binary rule and then applies the stand-in to this continuous feature. Both rules are therefore underspecified/misstated in the article itself, independently of any external code.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** For Communities & Crime the paper defines the biased classifier with the rule 'if race = African American, then predict 1', but the same paper describes that dataset's sensitive attribute as the percentage of Caucasian population in a community, ranging from 2.68% to 99.63%. That continuous percentage is never converted into the stated African-American category, and no cutoff or direction (for example, predicting 1 below a stated percentage of White population) is given, so the Communities & Crime biased classifier is not defined as written. Similarly, the stand-in classifier rule is stated only for a binary feature ('if uncorrelated feature = 1'), yet for German Credit the stand-in uses the continuous Loan Rate % Income feature with no cutoff or binarisation stated. Readers would need the external code to reconstruct these two experimental rules.
  - **Anchor (Experimental Results - Datasets, `text`, `parsed/paper.md`):**
    > Caucasian population. This percentage varies widely across communities and ranges from 2.68% to 99.63%. Each community is
  - **Anchor (Experimental Results - Experimental Setup, `text`, `parsed/paper.md`):**
    > purely based on race in the case of COMPAS and Communities and
  - **Anchor (Experimental Results - Experimental Setup, `text`, `parsed/paper.md`):**
    > Crime datasets (if race = African American, then predict 1, otherwise
  - **Anchor (Experimental Results - Experimental Setup, `text`, `parsed/paper.md`):**
    > predictions (if uncorrelated feature = 1, then predict 1, else predict
  - **Anchor (Experimental Results - Experimental Setup, `text`, `parsed/paper.md`):**
    > Loan Rate % Income feature on the German credit dataset.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed at minor tier. The Communities & Crime leg is decisive on the article's own text: the sensitive attribute is defined as the percentage of Caucasian population ranging from 2.68% to 99.63% (Table 1: 'White Population (continuous)'), yet the biased classifier rule stated for both COMPAS and Communities & Crime is the categorical predicate 'race = African American'. No cutoff or direction converting the continuous percentage into that category appears anywhere in the article, footnotes, or tables - the only median mentioned defines the violent-crime label, not the sensitive feature - so the Communities & Crime rule for f is misstated/undefined as written. The German leg is also underspecified in the text: a binary 'if uncorrelated feature = 1' rule is stated for the synthetic stand-in classifier, after which the article says the German stand-in instead uses the existing Loan Rate % Income feature, without explicitly stating the predicate, cutoff, or encoding applied to that feature. The linked public code helps external replication but does not cure the misstated or unstated rules in the article itself, so the minor reproducibility flaw stands.
  - **Anchor (Experimental Results - Datasets, `text`, `parsed/paper.md`):**
    > Caucasian population. This percentage varies widely across communities and ranges from 2.68% to 99.63%. Each community is
  - **Anchor (Table 1: Summary of Datasets, `text`, `parsed/paper.md`):**
    > White Population (continuous)
  - **Anchor (Experimental Results - Experimental Setup, `text`, `parsed/paper.md`):**
    > purely based on race in the case of COMPAS and Communities and
  - **Anchor (Experimental Results - Experimental Setup, `text`, `parsed/paper.md`):**
    > Crime datasets (if race = African American, then predict 1, otherwise
  - **Anchor (Experimental Results - Experimental Setup, `text`, `parsed/paper.md`):**
    > predictions (if uncorrelated feature = 1, then predict 1, else predict
  - **Anchor (Experimental Results - Experimental Setup, `text`, `parsed/paper.md`):**
    > Loan Rate % Income feature on the German credit dataset.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
