# Audit Report: 432

## Executive Summary

- **Paper ID:** `432_ab5449a8f1`
- **Status:** `in_review`
- **Authors:** Vinod B Nair, Geoffrey E. Hinton
- **Year:** 2010
- **Venue:** International Conference on Machine Learning
- **Discipline:** Physical Sciences
- **Paper Type:** `methodological`
- **Identification Strategy:** Controlled algorithmic benchmark experiments (no causal identification such as RCT, IV, DiD, or RDD): restricted Boltzmann machines are greedily pre-trained with Contrastive Divergence and discriminatively fine-tuned, comparing noisy rectified linear units (NReLUs) against stochastic binary hidden units on Jittered-Cluttered NORB object recognition (test error) and Labeled Faces in the Wild face verification (siamese architecture, cosine distance, accuracy).
- **Generated At:** 2026-12-16 05:45:46 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 2 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 3 |
| Total Tickets | 5 |
| Deterministic Forensics Flags | 4 |
| Flags by Severity | medium: 4 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Section 2 (Rectified linear units), Equation 7 and Figure 1]: An infinite number of copies of a binary unit sharing the same weights but with progressively more negative fixed bias offsets (-0.5, -1.5, -2.5, ...) behaves like a softplus, log(1+exp(x)), i.e. a noisy integer-valued rectified linear unit; this stepped-sigmoid unit can be efficiently approximated by a noisy rectified linear unit, max(0, x + N(0, sigma(x))), with the same learning and inference rules and no extra parameters over a binary unit.
  > They can be approximated efficiently by noisy, rectified linear units.
- **`C2`** [Section 5.2 (Classification Results), Table 1 in the paper (parsed as table_2)] (Tables: table_2): On Jittered-Cluttered NORB with a single hidden layer of 4000 units (32x32x2 images), NReLUs have lower test error than binary units both without and with pre-training, and NReLUs without pre-training (17.8%) beat binary units with pre-training (18.7%).
  > But NReLUs without pre-training are better than binary units with pre-training.
- **`C3`** [Section 5.2 (Classification Results), Table 2 in the paper (parsed as table_1)] (Tables: table_1): On Jittered-Cluttered NORB with two hidden layers (4000 units in layer 1, 2000 in layer 2), NReLUs outperform binary units under every pre-training regime; pre-training both layers further improves NReLUs (to 15.2%) but not binary units.
  > improvement for NReLUs but not for binary units.
- **`C4`** [Section 6.3 (Classification Results), Table 3 (parsed as table_3)] (Tables: table_3): On Labeled Faces in the Wild face verification (5-fold cross-validation merging the 10 pre-defined splits, 4000 hidden units, 32x32 colour images), models using NReLUs have higher mean accuracy than binary units with and without pre-training, but the authors state the standard deviations are too large to draw firm conclusions.
  > accurate, but the standard deviations are too large to
- **`C5`** [Section 3 (Intensity equivariance); Section 6.1 (Network architecture)]: Noise-free rectified linear units with zero biases are intensity equivariant: scaling all input intensities by alpha > 0 leaves off units off and scales active units by alpha across layers, so cosine distance between last-layer feature vectors is intensity invariant; this property is used to make the LFW siamese face-verification model analytically invariant to positive rescaling of pixels.
  > intensity equivariant and the cosine is intensity invariant.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_31ca8fd3370b` | `table_math` | `MEDIUM` | table:table_2 | expected 100% | 41.70% | Percentage column 'Binary' in table_2 sums to 41.70% instead of 100% (tolerance ±0.10%). (`Column 'Binary' percentages (2 rows)`) |
| `flg_754906950245` | `table_math` | `MEDIUM` | table:table_1 | expected 100% | 49.30% | Percentage column 'NReLU' in table_1 sums to 49.30% instead of 100% (tolerance ±0.15%). (`Column 'NReLU' percentages (3 rows)`) |
| `flg_7a18c4e89b91` | `table_math` | `MEDIUM` | table:table_2 | expected 100% | 34.30% | Percentage column 'NReLU' in table_2 sums to 34.30% instead of 100% (tolerance ±0.10%). (`Column 'NReLU' percentages (2 rows)`) |
| `flg_ed7abec14f2b` | `table_math` | `MEDIUM` | table:table_1 | expected 100% | 61.20% | Percentage column 'Binary' in table_1 sums to 61.20% instead of 100% (tolerance ±0.15%). (`Column 'Binary' percentages (3 rows)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [HIGH] Noisy rectified substitute changes the mean activity it is meant to approximate (`tkt_90167d3af4f9`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 2 presents the noisy rectified unit max(0, x+N(0, sigmoid(x))) as a fast approximation to the infinite stepped-sigmoid unit, whose expected activity is accurately given by log(1+exp(x)) in Figure 1. The stepped sum itself is indeed close to that curve, but after Gaussian noise is added and negative values are cut off at zero, the expected activity is much lower: at x=0 it is 0.282 rather than about 0.693, at x=-1 it is 0.005 rather than about 0.313, and the gap reaches 0.419. The unqualified claim that the stepped units can be approximated efficiently by this substitute therefore lacks quantitative support for the mean activity. This weakens the theoretical link in claim C1; it does not by itself overturn the separately reported test errors, which used the deterministic rectified unit in discriminative training.

**Evidence Anchors:**
- **Location:** Section 2 (Rectified linear units), Equation 7 (`text`, file `parsed/paper.md`)
> σ(x −i + 0.5) ≈log(1 + ex),
- **Location:** Section 2 (Rectified linear units), variance claim for the stepped unit (`text`, file `parsed/paper.md`)
> level is σ(x)
- **Location:** Section 2 (Rectified linear units), definition of the noisy substitute (`text`, file `parsed/paper.md`)
> max(0, x+N(0, σ(x)) where N(0, V ) is Gaussian noise
- **Location:** Section 2, Figure 1 caption (red and blue curves) (`text`, file `parsed/paper.md`)
> curves are virtually indistinguishable.
- **Location:** Section 2 (Rectified linear units), paragraph introducing the fast approximation (`text`, file `parsed/paper.md`)
> is possible, however, to use a fast approximation in

**Math / Logic Trace:**

Let s(x)=sum_{i>=1} sigmoid(x-i+0.5) be the expected stepped activity in Equation 7 and let V(x)=sigmoid(x) be the claimed stepped-unit variance. Numerically on x in [-10,10], max|s(x)-log(1+exp(x))|=0.010578 and max|(sum_i p_i(1-p_i))-sigmoid(x)|=0.004132, so Equation 7 and the variance claim for the stepped unit are accurate. For the substitute Y=max(0,x+eps) with eps~N(0,V(x)), E[Y]=x*Phi(x/sqrt(V))+sqrt(V)*phi(x/sqrt(V)). At x=0 this gives E[Y]=0.282095 versus softplus 0.693147 (gap -0.411052) and stepped mean 0.682569. At x=-1 it gives 0.005325 versus softplus 0.313262. Over the grid the largest gap is 0.418678 at x=-0.21, about 40 times the Equation 7 error. Matching the pre-rectification variance therefore does not preserve the mean after cutting off negative values, so the fast substitute is not shown to approximate the stepped unit's expected activity.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 2 presents the noisy rectified unit max(0, x+N(0, sigmoid(x))) as a fast approximation to the infinite stepped-sigmoid unit, whose expected activity is accurately given by log(1+exp(x)) in Figure 1. The stepped sum itself is indeed close to that curve, but after Gaussian noise is added and negative values are cut off at zero, the expected activity is much lower: at x=0 it is 0.282 rather than about 0.693, at x=-1 it is 0.005 rather than about 0.313, and the gap reaches 0.419. The unqualified claim that the stepped units can be approximated efficiently by this substitute therefore lacks quantitative support for the mean activity. This weakens the theoretical link in claim C1; it does not by itself overturn the separately reported test errors, which used the deterministic rectified unit in discriminative training.
  - **Anchor (Section 2 (Rectified linear units), Equation 7, `text`, `parsed/paper.md`):**
    > σ(x −i + 0.5) ≈log(1 + ex),
  - **Anchor (Section 2 (Rectified linear units), variance claim for the stepped unit, `text`, `parsed/paper.md`):**
    > level is σ(x)
  - **Anchor (Section 2 (Rectified linear units), definition of the noisy substitute, `text`, `parsed/paper.md`):**
    > max(0, x+N(0, σ(x)) where N(0, V ) is Gaussian noise
  - **Anchor (Section 2, Figure 1 caption (red and blue curves), `text`, `parsed/paper.md`):**
    > curves are virtually indistinguishable.
  - **Anchor (Section 2 (Rectified linear units), paragraph introducing the fast approximation, `text`, `parsed/paper.md`):**
    > is possible, however, to use a fast approximation in
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently reproduced the reviewer's calculation (grid x in [-10,10], step 0.01). The stepped sum in Eq. 7 is accurate (max |stepped - log(1+exp(x))| = 0.010578) and the stepped-unit variance claim is accurate (max |sum_i p_i(1-p_i) - sigmoid(x)| = 0.004132), so those parts of Section 2 stand. But for the proposed substitute Y = max(0, x+eps) with eps ~ N(0, sigmoid(x)), E[Y] = x*Phi(x/sqrt(sigmoid(x))) + sqrt(sigmoid(x))*phi(x/sqrt(sigmoid(x))) gives 0.282095 at x=0 versus softplus 0.693147 (stepped mean 0.682569), and 0.005325 at x=-1 versus softplus 0.313262; the largest gap is 0.418678 at x=-0.21. No text rescues the unqualified fast-approximation claim: the Figure 1 caption asserts only that the red and blue curves are virtually indistinguishable and labels the green curve as the expected value of the noisy rectified unit without quantifying its deviation, and footnote 1 adds only the finite-copy correction log(1+exp(x-N)). Matching the pre-rectification variance therefore does not preserve the mean after rectification, so the substitute is not shown to approximate the stepped unit's expected activity. Scoped as the reviewer states: this weakens the C1 theoretical link and does not by itself overturn the separately reported test errors obtained with the deterministic rectified unit.
  - **Anchor (Section 2 (Rectified linear units), Equation 7, `text`, `parsed/paper.md`):**
    > σ(x −i + 0.5) ≈log(1 + ex),
  - **Anchor (Section 2 (Rectified linear units), variance claim for the stepped unit, `text`, `parsed/paper.md`):**
    > level is σ(x)
  - **Anchor (Section 2 (Rectified linear units), definition of the noisy substitute, `text`, `parsed/paper.md`):**
    > max(0, x+N(0, σ(x)) where N(0, V ) is Gaussian noise
  - **Anchor (Section 2, Figure 1 caption (red and blue curves), `text`, `parsed/paper.md`):**
    > curves are virtually indistinguishable.
  - **Anchor (Section 2 (Rectified linear units), paragraph introducing the fast approximation, `text`, `parsed/paper.md`):**
    > is possible, however, to use a fast approximation in

### [HIGH] Fixed zero-mean centring breaks exact pixel-rescaling invariance in the face model (`tkt_ce2b654be652`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The bare algebra in Section 3 is correct for a noise-free rectified unit with no bias when its input itself is scaled. Section 6.1 then claims the whole Labeled Faces in the Wild model is analytically invariant to rescaling pixels by a positive scalar, achieved by omitting hidden biases. But Sections 1.2, 5.1 and 6.2 describe zero-mean normalisation applied to face images before the network. With a fixed training-set centre mu, a hidden input is proportional to alpha*pixel-mu, not alpha*(pixel-mu), so a unit can switch on or off and a scaled feature need not be alpha times the original. In a concrete two-pixel identity-weight example (a permitted zero-bias case) in the verification script, two faces have cosine 0.447214 before scaling and 0.958386 after both raw faces are scaled by 2, whereas without centring the cosine stays 0.986016. Thus exact invariance holds for already-centred inputs, not for raw pixels in the described pipeline, and claim C5 is overstated. This does not invalidate the reported LFW accuracies, which do not test pure rescaling, but it removes the claimed exact analytic guarantee.

**Evidence Anchors:**
- **Location:** Section 3 (Intensity equivariance), conditions for equivariance (`text`, file `parsed/paper.md`)
> zero biases and are noise-free. Scaling up all of the intensities in an image by α > 0 cannot change whether
- **Location:** Section 6.1 (Network architecture), exact invariance claim (`text`, file `parsed/paper.md`)
> makes the entire model analytically invariant to
- **Location:** Section 6.1 (Network architecture), exact invariance claim (`text`, file `parsed/paper.md`)
> rescaling of the pixels by a positive scalar.
- **Location:** Section 6.1 (Network architecture), zero hidden biases (`text`, file `parsed/paper.md`)
> In order to make the feature extractor exactly equivariant, we do not use biases into
- **Location:** Section 1.2 (Gaussian units), per-component zero-mean normalisation (`text`, file `parsed/paper.md`)
> normalise each component of the data to have zero
- **Location:** Section 5.1 (Training), NORB image normalisation (`text`, file `parsed/paper.md`)
> They are normalized to be zero-mean
- **Location:** Section 6.2 (Training), LFW image normalisation (`text`, file `parsed/paper.md`)
> The same image normalization procedure used for Jittered-Cluttered NORB is

**Math / Logic Trace:**

Write the centred input as u=(r-mu)/s with fixed training centre mu and positive scalar divisor s (s=1 in the counterexample; any s>0 gives the same sign-pattern and cosine conclusion), and consider the allowed zero-hidden-bias identity-weight case f(r)=max(0,u) elementwise. For raw rescaling r'=alpha*r, u'=(alpha*r-mu)/s = alpha*u + (alpha-1)*mu/s, not alpha*u, so signs of coordinates of W*u' can change and f(alpha*r) need not equal alpha*f(r). Counterexample in script: mu=(10,10), faces A=(12,10) and B=(12,14). Before scaling features are (2,0) and (2,4), cosine 0.447214. After alpha=2 raw scaling features are (14,10) and (14,18) instead of the equivariant (4,0) and (4,8); cosine is 0.958386, a change of +0.511172. Without centring the same example has cosine 0.986016 before and after. Fixed centring is therefore an extra bias-like term that Section 6.1's hidden-bias removal does not eliminate.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The bare algebra in Section 3 is correct for a noise-free rectified unit with no bias when its input itself is scaled. Section 6.1 then claims the whole Labeled Faces in the Wild model is analytically invariant to rescaling pixels by a positive scalar, achieved by omitting hidden biases. But Sections 1.2, 5.1 and 6.2 describe zero-mean normalisation applied to face images before the network. With a fixed training-set centre mu, a hidden input is proportional to alpha*pixel-mu, not alpha*(pixel-mu), so a unit can switch on or off and a scaled feature need not be alpha times the original. In a concrete two-pixel identity-weight example (a permitted zero-bias case) in the verification script, two faces have cosine 0.447214 before scaling and 0.958386 after both raw faces are scaled by 2, whereas without centring the cosine stays 0.986016. Thus exact invariance holds for already-centred inputs, not for raw pixels in the described pipeline, and claim C5 is overstated. This does not invalidate the reported LFW accuracies, which do not test pure rescaling, but it removes the claimed exact analytic guarantee.
  - **Anchor (Section 3 (Intensity equivariance), conditions for equivariance, `text`, `parsed/paper.md`):**
    > zero biases and are noise-free. Scaling up all of the intensities in an image by α > 0 cannot change whether
  - **Anchor (Section 6.1 (Network architecture), exact invariance claim, `text`, `parsed/paper.md`):**
    > makes the entire model analytically invariant to
  - **Anchor (Section 6.1 (Network architecture), exact invariance claim, `text`, `parsed/paper.md`):**
    > rescaling of the pixels by a positive scalar.
  - **Anchor (Section 6.1 (Network architecture), zero hidden biases, `text`, `parsed/paper.md`):**
    > In order to make the feature extractor exactly equivariant, we do not use biases into
  - **Anchor (Section 1.2 (Gaussian units), per-component zero-mean normalisation, `text`, `parsed/paper.md`):**
    > normalise each component of the data to have zero
  - **Anchor (Section 5.1 (Training), NORB image normalisation, `text`, `parsed/paper.md`):**
    > They are normalized to be zero-mean
  - **Anchor (Section 6.2 (Training), LFW image normalisation, `text`, `parsed/paper.md`):**
    > The same image normalization procedure used for Jittered-Cluttered NORB is
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently reproduced the counterexample and checked the possible per-image defence in the full text. Section 1.2 describes normalising each component of the data to zero mean, Section 5.1 describes normalising NORB images to zero-mean divided by the average standard deviation of all pixels in all training images (fixed training-set statistics, not a centre recomputed from each rescaled test image), and Section 6.2 states the same procedure is applied to LFW, with no passage saying the centre is recomputed per scaled image. With fixed centre mu and divisor s, a raw rescaling gives u' = (alpha*r - mu)/s = alpha*u + (alpha-1)*mu/s, not alpha*u, so fixed centring acts as an extra bias-like term that omitting hidden biases does not remove. In the zero-hidden-bias identity-weight example (mu=(10,10), faces (12,10) and (12,14)), the cosine is 0.447214 before scaling and 0.958386 after both raw faces are scaled by alpha=2, whereas without centring it stays 0.986016 before and after. The bare Section 3 algebra and the Section 6.1 hidden-bias omission are correct for already-centred network inputs, but they do not establish the claimed invariance of the entire model to rescaling of the (raw) pixels, and no footnote or limitation rescues that exact claim. Scoped as the reviewer states: the reported LFW accuracies, which do not test pure rescaling, are not by themselves overturned.
  - **Anchor (Section 3 (Intensity equivariance), conditions for equivariance, `text`, `parsed/paper.md`):**
    > zero biases and are noise-free. Scaling up all of the intensities in an image by α > 0 cannot change whether
  - **Anchor (Section 6.1 (Network architecture), exact invariance claim, `text`, `parsed/paper.md`):**
    > makes the entire model analytically invariant to
  - **Anchor (Section 6.1 (Network architecture), exact invariance claim, `text`, `parsed/paper.md`):**
    > rescaling of the pixels by a positive scalar.
  - **Anchor (Section 6.1 (Network architecture), zero hidden biases, `text`, `parsed/paper.md`):**
    > In order to make the feature extractor exactly equivariant, we do not use biases into
  - **Anchor (Section 1.2 (Gaussian units), per-component zero-mean normalisation, `text`, `parsed/paper.md`):**
    > normalise each component of the data to have zero
  - **Anchor (Section 5.1 (Training), NORB image normalisation, `text`, `parsed/paper.md`):**
    > They are normalized to be zero-mean
  - **Anchor (Section 6.2 (Training), LFW image normalisation, `text`, `parsed/paper.md`):**
    > The same image normalization procedure used for Jittered-Cluttered NORB is


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (3)

### [HIGH] Zero-mean normalization breaks the claimed exact intensity invariance of the LFW cosine model (`tkt_438120d767d7`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 6.1 says that removing biases from the hidden units makes the face-verification model analytically unchanged when pixel values are multiplied by a positive number, because a cosine compares the directions of two feature vectors. But the faces fed to the model are first centered by subtracting their average pixel values. Subtracting a fixed average is not the same as multiplying: when an image is scaled up, the subtracted average is not scaled with it, so the shift behaves like an extra bias. Units can therefore switch on or off in a way the paper proof rules out, and the angle between two face features can change. This undermines the exact-invariance claim, although it does not by itself change the Table 3 accuracy comparison, because both unit types received the same preprocessing.

**Evidence Anchors:**
- **Location:** Section 6.1 (Network architecture) (`text`)
> makes the entire model analytically invariant to rescaling of the pixels by a positive scalar.
- **Location:** Section 6.1 (Network architecture) (`text`)
> In order to make the feature extractor exactly equivariant, we do not use biases into the hidden units.
- **Location:** Section 6.2 (Training) (`text`)
> The same image normalization procedure used for Jittered-Cluttered NORB is applied here as well.
- **Location:** Section 5.1 (Training) (`text`)
> They are normalized to be zero-mean and divided by the average standard deviation of all the pixels in all the training images.
- **Location:** Section 1.2 (Gaussian units) (`text`)
> normalise each component of the data to have zero mean and unit variance

**Math / Logic Trace:**

Let z = (x - mu)/s be the normalized input, with s > 0 and mu the nonzero per-component mean removed in the normalization described in Sections 1.2, 5.1 and 6.2. For a positive scale alpha, the scaled normalized input is (alpha*x - mu)/s, whereas positive homogeneity would require alpha*z = (alpha*x - alpha*mu)/s. For a zero-bias first layer this gives relu(W*(alpha*x - mu)/s) versus alpha*relu(W*(x - mu)/s) = relu(W*(alpha*x - alpha*mu)/s). The two differ by W*(alpha - 1)*mu/s inside the relu, which is generally nonzero, so the activity pattern and feature direction need not be preserved, and later layers and the cosine need not be invariant. The Section 3 proof assumes unshifted intensities enter zero-bias noise-free units; the implemented zero-mean shift violates that condition. The standalone script gives a concrete zero-bias relu counterexample: with the mean shift subtracted the cosine changes from 0.0000 to 0.2959 when both images are doubled, while without the shift it stays at 0.4830.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 6.1 says that removing biases from the hidden units makes the face-verification model analytically unchanged when pixel values are multiplied by a positive number, because a cosine compares the directions of two feature vectors. But the faces fed to the model are first centered by subtracting their average pixel values. Subtracting a fixed average is not the same as multiplying: when an image is scaled up, the subtracted average is not scaled with it, so the shift behaves like an extra bias. Units can therefore switch on or off in a way the paper proof rules out, and the angle between two face features can change. This undermines the exact-invariance claim, although it does not by itself change the Table 3 accuracy comparison, because both unit types received the same preprocessing.
  - **Anchor (Section 6.1 (Network architecture), `text`):**
    > makes the entire model analytically invariant to rescaling of the pixels by a positive scalar.
  - **Anchor (Section 6.1 (Network architecture), `text`):**
    > In order to make the feature extractor exactly equivariant, we do not use biases into the hidden units.
  - **Anchor (Section 6.2 (Training), `text`):**
    > The same image normalization procedure used for Jittered-Cluttered NORB is applied here as well.
  - **Anchor (Section 5.1 (Training), `text`):**
    > They are normalized to be zero-mean and divided by the average standard deviation of all the pixels in all the training images.
  - **Anchor (Section 1.2 (Gaussian units), `text`):**
    > normalise each component of the data to have zero mean and unit variance

### [HIGH] Abstract and summary overstate the uncertain LFW advantage (`tkt_819f9709fb4d`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Table 3 averages favor the new units, especially with pre-training, but Section 6.3 itself warns that the spreads are too large for firm conclusions and that part is dropped in the abstract and summary. Without pre-training the gap is only 0.0157 and a simple interval for the difference includes zero. The two model types were tested on the same splits, so the proper comparison would pair the results split by split; the paper reports only the overall averages and spreads, from which that paired comparison cannot be recovered. The pre-trained gap is larger and points the same way, so the direction is suggestive rather than disproved. The problem is presenting the face-verification advantage as established when the results section says it is not firmly established.

**Evidence Anchors:**
- **Location:** Abstract (`text`)
> better for object recognition on the NORB dataset and face verification on the Labeled Faces in the Wild dataset.
- **Location:** Section 8 (Summary) (`text`)
> and showed that they work better than binary hidden units for recognizing objects and comparing faces.
- **Location:** Section 6.3 (Classification Results) (`text`)
> Models using NReLUs seem to be more accurate, but the standard deviations are too large to draw firm conclusions.
- **Location:** Table 3, no pre-training row (`table`)
> No | 0.7925 ± 0.0173 | 0.7768 ± 0.0070
- **Location:** Table 3, pre-training row (`table`)
> Yes | 0.8073 ± 0.0134 | 0.7777 ± 0.0109

**Math / Logic Trace:**

From Table 3 (5 merged folds): no pre-training diff = 0.7925 - 0.7768 = 0.0157, illustrative Welch t = 1.881, df = 5.28, p = 0.1157, 95% CI (-0.0054, 0.0368) includes zero. With pre-training diff = 0.8073 - 0.7777 = 0.0296, Welch t = 3.832, df = 7.68, p = 0.0054, 95% CI (0.0117, 0.0475). The Welch calculation treats the two conditions as independent, but they use the same splits, so a paired fold-difference test is the relevant one. A paired SD depends on the unreported correlation between fold accuracies: SD_diff = sqrt(sd1^2 + sd2^2 - 2*rho*sd1*sd2). Over rho in [-1, 1] the paired t (df = 4) ranges from 1.445 to 3.408 without pre-training (p about 0.222 to 0.027), crossing the usual 0.05 line, so the reported marginal means and SDs alone cannot settle the paired comparison. This matches the authors own Section 6.3 caveat, which the abstract and summary omit.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Table 3 averages favor the new units, especially with pre-training, but Section 6.3 itself warns that the spreads are too large for firm conclusions and that part is dropped in the abstract and summary. Without pre-training the gap is only 0.0157 and a simple interval for the difference includes zero. The two model types were tested on the same splits, so the proper comparison would pair the results split by split; the paper reports only the overall averages and spreads, from which that paired comparison cannot be recovered. The pre-trained gap is larger and points the same way, so the direction is suggestive rather than disproved. The problem is presenting the face-verification advantage as established when the results section says it is not firmly established.
  - **Anchor (Abstract, `text`):**
    > better for object recognition on the NORB dataset and face verification on the Labeled Faces in the Wild dataset.
  - **Anchor (Section 8 (Summary), `text`):**
    > and showed that they work better than binary hidden units for recognizing objects and comparing faces.
  - **Anchor (Section 6.3 (Classification Results), `text`):**
    > Models using NReLUs seem to be more accurate, but the standard deviations are too large to draw firm conclusions.
  - **Anchor (Table 3, no pre-training row, `table`):**
    > No | 0.7925 ± 0.0173 | 0.7768 ± 0.0070
  - **Anchor (Table 3, pre-training row, `table`):**
    > Yes | 0.8073 ± 0.0134 | 0.7777 ± 0.0109

### [LOW] Five merged folds make the Table 3 spreads unlike the official ten-fold spreads (`tkt_6737cff0fe2e`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `sample_size_drift`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The official LFW rules require ten folds, each with 600 test pairs. The authors openly say they merged pairs of splits into five folds to speed up experiments, so each of their folds has 1200 test pairs. The average accuracy still covers the same test pairs, but a spread computed across five larger folds is a different kind of quantity from a spread across ten smaller official folds: ordinary sampling variation shrinks as a fold gets more test pairs, and a spread estimated from only five folds is itself less stable. The Table 3 plus-or-minus values should therefore not be read as the same kind of uncertainty as the official-protocol results quoted right afterwards. The authors disclose the merged protocol and also note other differences from those best results, and the accuracy gap to them is large, so this is a minor comparability problem rather than a challenge to the internal unit-type comparison.

**Evidence Anchors:**
- **Location:** Section 6.3 (Classification Results) (`text`)
> must be computed using ten-fold cross validation using the ten pre-specified splits of the dataset.
- **Location:** Section 6.3 (Classification Results) (`text`)
> To speed up experiments, we merge two splits into one and perform five-fold cross validation.
- **Location:** Section 6.2 (Training) (`text`)
> 10 splits of the dataset for 10-fold cross validation, each containing 5,400 training pairs and 600 test pairs.
- **Location:** Section 6.3 (Classification Results) (`text`)
> The two current best LFW results are 0.8683 ± 0.0034 (Wolf et al., 2009), and 0.8529±0.0123 (Kumar et al., 2009).

**Math / Logic Trace:**

Official protocol stated in Sections 6.2-6.3: 10 splits, 600 test pairs each. Authors protocol: merge two splits, giving 5 folds of 1200 test pairs each. For a fold accuracy near p = 0.80, the binomial sampling SD is sqrt(p*(1-p)/n): 0.0163 for n = 600 versus 0.0115 for n = 1200, a ratio of 0.707. Hence even the sampling component of a fold spread is expected to be about 29% smaller under the merged design, before any model differences, and it is estimated from 5 rather than 10 fold values. Table 3 spreads and quoted ten-fold benchmark spreads are therefore not like-for-like measures of spread, although the pooled mean accuracy over all test pairs remains comparable in coverage.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The official LFW rules require ten folds, each with 600 test pairs. The authors openly say they merged pairs of splits into five folds to speed up experiments, so each of their folds has 1200 test pairs. The average accuracy still covers the same test pairs, but a spread computed across five larger folds is a different kind of quantity from a spread across ten smaller official folds: ordinary sampling variation shrinks as a fold gets more test pairs, and a spread estimated from only five folds is itself less stable. The Table 3 plus-or-minus values should therefore not be read as the same kind of uncertainty as the official-protocol results quoted right afterwards. The authors disclose the merged protocol and also note other differences from those best results, and the accuracy gap to them is large, so this is a minor comparability problem rather than a challenge to the internal unit-type comparison.
  - **Anchor (Section 6.3 (Classification Results), `text`):**
    > must be computed using ten-fold cross validation using the ten pre-specified splits of the dataset.
  - **Anchor (Section 6.3 (Classification Results), `text`):**
    > To speed up experiments, we merge two splits into one and perform five-fold cross validation.
  - **Anchor (Section 6.2 (Training), `text`):**
    > 10 splits of the dataset for 10-fold cross validation, each containing 5,400 training pairs and 600 test pairs.
  - **Anchor (Section 6.3 (Classification Results), `text`):**
    > The two current best LFW results are 0.8683 ± 0.0034 (Wolf et al., 2009), and 0.8529±0.0123 (Kumar et al., 2009).


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
