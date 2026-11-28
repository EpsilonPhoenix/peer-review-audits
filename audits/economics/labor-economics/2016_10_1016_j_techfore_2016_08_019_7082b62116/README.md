# Audit Report: The future of employment: How susceptible are jobs to computerisation?

## Executive Summary

- **Paper ID:** `10_1016_j_techfore_2016_08_019_7082b62116`
- **Status:** `completed`
- **Authors:** Carl Benedikt Frey, Michael A. Osborne
- **Year:** 2016
- **Venue:** Technological Forecasting and Social Change
- **DOI:** `10.1016/j.techfore.2016.08.019`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Predictive and descriptive occupational classification using a Gaussian process (GP) classifier with exponentiated quadratic covariance (trained on 70 hand-labelled occupations with 9 O*NET bottleneck variables) extrapolated to 702 6-digit SOC occupations linked to 2010 BLS employment, wage, and educational attainment data; no causal identification strategy (forward-looking technological susceptibility estimation).
- **Generated At:** 2026-11-28 23:19:15 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-hydrogen-medium`
- **`reviewer`:** `gemini-4-neon-high`
- **`meta_reviewer`:** `gemini-4-neon-high`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 2 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 2 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Section 5 (Employment in the twenty-first century), pp. 39-41, Figure 3; Conclusions, p. 48] (Tables: table_4, table_5, table_6, table_7, table_8, table_9, table_10, table_11, table_12, table_13, table_14, table_15, table_16, table_17, table_18, table_19, table_20): 47 percent of total US employment (covering 138.44 million jobs across 702 detailed 6-digit SOC occupations in 2010 BLS data) falls in the high-risk category (probability of computerisation >= 0.7), with 19 percent in medium risk (0.3-0.7) and 33 percent in low risk (< 0.3).
  > According to our estimate, 47 percent of total us employ-
ment is in the high risk category, meaning that associated occupations are
potentially automatable over some unspeciﬁed number of years, perhaps
a decade or two.
- **`C2`** [Abstract; Section 5 (Employment in the twenty-first century), pp. 44-45, Figure 4; Conclusions, p. 48] (Tables: table_4, table_5, table_6, table_7, table_8, table_9, table_10, table_11, table_12, table_13, table_14, table_15, table_16, table_17, table_18, table_19, table_20): Median occupational wages and educational attainment (share of workers with a bachelor's degree or higher) exhibit a strong negative relationship with an occupation's probability of computerisation, implying a truncation of recent labour market polarisation as computerisation substitutes primarily for low-skill and low-wage jobs.
  > Figure
4 reveals that both wages and educational attainment exhibit a strong neg-
ative relationship with the probability of computerisation. We note that
this prediction implies a truncation in the current trend towards labour
market polarization, with growing employment in high and low-wage oc-
cupations, accompanied by a hollowing-out of middle-income jobs.
- **`C3`** [Section 4.2 (Classification method), pp. 36-38, Table 2] (Tables: table_2): The Gaussian process classifier with an exponentiated quadratic covariance kernel accurately reproduces expert hand-labels on held-out occupations (AUC = 0.894, log-likelihood = -163.3) averaged over 100 random 50/50 train-test splits of the 70 hand-labelled occupations, outperforming rational quadratic (AUC = 0.893) and linear logit regression (AUC = 0.827).
  > The
exponentiated quadratic model returns (narrowly) the best performance
of the three (clearly outperforming the linear model corresponding to lo-
gistic regression), and was hence selected for the remainder of our testing.
Note that its auc score of nearly 0.9 represents accurate classiﬁcation:
- **`C4`** [Section 4.1 & Section 5, pp. 35, 42-44, Table 1 and Table 3] (Tables: table_1, table_3): Occupational computerisation risk is structured by three engineering bottleneck dimensions captured by 9 O*NET variables: low-risk occupations score substantially higher on creative and social intelligence (e.g., Originality 51±6.5 vs. 32±5.6; Social perceptiveness 51±7.9 vs. 37±5.5; Persuasion 48±7.1 vs. 32±7.8), whereas medium-risk occupations exhibit relatively high perception and manipulation requirements (e.g., Cramped work space 37±26 vs. 19±15 in low risk).
  > More speciﬁcally, the com-
puterisation of occupations in the medium risk category will mainly depend
on perception and manipulation challenges. This is evident from Table
III, showing that the “manual dexterity”, “ﬁnger dexterity” and “cramped
work space” variables exhibit relatively high values in the medium risk
category.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [MEDIUM] Equations (5)–(7) state noiseless GP regression predictive equations instead of GP classification (`tkt_28165b899489`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `gemini-4-neon-high`

**Summary:** In Section 4.2, the paper specifies binary labels y in {0, 1} linked to a latent Gaussian process f via the non-Gaussian logistic likelihood Eq. (3), yet states in Eqs. (5)–(7) that p(f_* | x_*, D) is exact Gaussian with noiseless GP regression mean K(x_*, X) K(X, X)^{-1} y and variance K(x_*, x_*) - K(x_*, X) K(X, X)^{-1} K(X, x_*). With a logistic likelihood, p(f_* | x_*, D) is strictly non-Gaussian, and Eqs. (6)–(7) are neither exact nor the Expectation Propagation (EP) approximation (which replaces y and K^{-1} with iteratively fitted site parameters mu_tilde and (K + Sigma_tilde)^{-1}). Evaluated at any training occupation, Eqs. (5)–(7) collapse to a Dirac delta at f_* = y_i, forcing P(y_*=1) = 0.5000 for all y_i = 0 training occupations and 0.7311 for all y_i = 1 training occupations—directly contradicting the paper's Appendix probabilities (spanning 0.0042 to 0.99 on the 70 training occupations, including 0.94 for y=0 Waiters and Waitresses).

**Evidence Anchors:**
- **Location:** Section 4.2 (Classification method), p. 35, Eq. (3) (`text`, file `parsed/paper.md`)
> Given the value of the
> discriminant f∗at a test point x
> ∗, we assume that the probability for the
> class label is given by the logistic
> (3)
> P(y∗= 1 | f∗) =
> 1
> 1 + exp(−f∗),
> and P(y∗= 0 | f∗) = 1 −P(y∗= 1 | f∗).
- **Location:** Section 4.2 (Classification method), p. 36, Eqs. (6)-(7) (`text`, file `parsed/paper.md`)
> where
> m(f∗| x
> ∗, D) = K(x
> ∗, X)K(X, X)−1y
> (6)
> V (f∗| x
> ∗, D) = K(x
> ∗, x∗) −K(x
> ∗, X)K(X, X)−1K(X, x
> ∗) .
> (7)
> Inferring the label posterior p(y∗| x
> ∗, D) is complicated by the non-
> Gaussian form of the logistic (3).
> In order to eﬀect inference, we use
> the approximate Expectation Propagation algorithm (Minka, 2001).
- **Location:** Appendix Table 4, Rank 15 (p. 62) (`appendix`, file `parsed/tables/table_4.json`)
> 15. | 0.0042 0 | 29-1060 | Physicians and Surgeons
- **Location:** Appendix Table 17, Rank 592 (p. 75) (`appendix`, file `parsed/tables/table_17.json`)
> 592. | 0.94 0 | 35-3031 | Waiters and Waitresses

**Math / Logic Trace:**

1. Non-Gaussianity of posterior: Under the zero-mean GP prior p(f|K) = N(0, K) (Eq. 4) and logistic likelihood P(y_i=1|f_i) = 1/(1+exp(-f_i)) (Eq. 3), for n=1 with y=1, log p(f|y=1,K) = -f^2/(2k) - log(1+exp(-f)) + const. Its third derivative is d^3/df^3 log p(f|y=1,K) = exp(f)*(exp(f)-1)/(1+exp(f))^3, which equals 0.090858 != 0 at f=1. Because the third derivative does not vanish identically, p(f|D) and hence p(f_*|x_*,D) are strictly non-Gaussian, contradicting Eq. (5).
2. Conflation with noiseless GP regression: Eqs. (6)–(7) are the exact predictive mean and variance of noiseless GP regression y = f(x) (Rasmussen & Williams 2006, Eq. 2.19), not GP classification. Under Expectation Propagation (Rasmussen & Williams 2006, Sec. 3.6, Eqs. 3.51–3.61), the Gaussian approximation q(f_*|x_*,D) has mean K(x_*,X)(K+Sigma_tilde)^{-1} mu_tilde and variance K(x_*,x_*) - K(x_*,X)(K+Sigma_tilde)^{-1} K(X,x_*), where diagonal site variance Sigma_tilde > 0 and site mean mu_tilde in R^{70} are fitted iteratively.
3. Contradiction at training points: For any training occupation x_* = x_i in X, K(x_i, X) = e_i^T K(X,X), so Eqs. (6)–(7) yield m(f_*|x_i,D) = e_i^T K K^{-1} y = y_i and V(f_*|x_i,D) = K_ii - K_ii = 0. Substituting f_* = y_i into Eq. (3) or Eq. (8) forces P(y_*=1|x_i,D) = 1/(1+exp(0)) = 0.5000 for all 33 hand-labelled y_i=0 occupations and 1/(1+exp(-1)) = 0.7311 for all 37 hand-labelled y_i=1 occupations. In contrast, Appendix Tables 4–20 report probabilities spanning [0.0042, 0.94] for y_i=0 (e.g., Physicians and Surgeons 0.0042, Waiters and Waitresses 0.94) and [0.38, 0.99] for y_i=1 (e.g., Insurance Underwriters 0.99). While the GPML toolbox (infEP) likely implemented EP correctly in computation, no code is supplied and the paper's stated classification equations are mathematically invalid.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
uv run python verify_gp_equations.py
```
- **Observed Summary:** SymPy confirms d^3/df^3 log p(f|y=1,K) = 0.090858 != 0 at f=1 (non-Gaussian), Eqs. (6)-(7) give m=y_i and V=0 at training points (forcing P=0.5000 for y=0 and P=0.7311 for y=1), contradicting the 70 Appendix training probabilities spanning [0.0042, 0.94] for y=0 and [0.38, 0.99] for y=1.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-neon-high):** `NEW` → `PROPOSED`
  - **Rationale:** In Section 4.2, the paper specifies binary labels y in {0, 1} linked to a latent Gaussian process f via the non-Gaussian logistic likelihood Eq. (3), yet states in Eqs. (5)–(7) that p(f_* | x_*, D) is exact Gaussian with noiseless GP regression mean K(x_*, X) K(X, X)^{-1} y and variance K(x_*, x_*) - K(x_*, X) K(X, X)^{-1} K(X, x_*). With a logistic likelihood, p(f_* | x_*, D) is strictly non-Gaussian, and Eqs. (6)–(7) are neither exact nor the Expectation Propagation (EP) approximation (which replaces y and K^{-1} with iteratively fitted site parameters mu_tilde and (K + Sigma_tilde)^{-1}). Evaluated at any training occupation, Eqs. (5)–(7) collapse to a Dirac delta at f_* = y_i, forcing P(y_*=1) = 0.5000 for all y_i = 0 training occupations and 0.7311 for all y_i = 1 training occupations—directly contradicting the paper's Appendix probabilities (spanning 0.0042 to 0.99 on the 70 training occupations, including 0.94 for y=0 Waiters and Waitresses).
  - **Anchor (Section 4.2 (Classification method), p. 35, Eq. (3), `text`, `parsed/paper.md`):**
    > Given the value of the
    > discriminant f∗at a test point x
    > ∗, we assume that the probability for the
    > class label is given by the logistic
    > (3)
    > P(y∗= 1 | f∗) =
    > 1
    > 1 + exp(−f∗),
    > and P(y∗= 0 | f∗) = 1 −P(y∗= 1 | f∗).
  - **Anchor (Section 4.2 (Classification method), p. 36, Eqs. (6)-(7), `text`, `parsed/paper.md`):**
    > where
    > m(f∗| x
    > ∗, D) = K(x
    > ∗, X)K(X, X)−1y
    > (6)
    > V (f∗| x
    > ∗, D) = K(x
    > ∗, x∗) −K(x
    > ∗, X)K(X, X)−1K(X, x
    > ∗) .
    > (7)
    > Inferring the label posterior p(y∗| x
    > ∗, D) is complicated by the non-
    > Gaussian form of the logistic (3).
    > In order to eﬀect inference, we use
    > the approximate Expectation Propagation algorithm (Minka, 2001).
  - **Anchor (Appendix Table 4, Rank 15 (p. 62), `appendix`, `parsed/tables/table_4.json`):**
    > 15. | 0.0042 0 | 29-1060 | Physicians and Surgeons
  - **Anchor (Appendix Table 17, Rank 592 (p. 75), `appendix`, `parsed/tables/table_17.json`):**
    > 592. | 0.94 0 | 35-3031 | Waiters and Waitresses
  - **Verification Command (`analysis`):** `uv run python verify_gp_equations.py` (exit `0` — SymPy confirms d^3/df^3 log p(f|y=1,K) = 0.090858 != 0 at f=1 (non-Gaussian), Eqs. (6)-(7) give m=y_i and V=0 at training points (forcing P=0.5000 for y=0 and P=0.7311 for y=1), contradicting the 70 Appendix training probabilities spanning [0.0042, 0.94] for y=0 and [0.38, 0.99] for y=1.)
- **R2 — `meta_reviewer` (gemini-4-neon-high):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against both parsed/paper.md and visual inspection of raw/paper.pdf (printed pp. 35–37, PDF pp. 36–38; Appendix pp. 61 & 74, PDF pp. 62 & 75), with no clarifying footnote, limitation, or appendix qualification anywhere in the paper. Immediately after defining D = (X, y) with binary labels y in {0, 1}^70 and the non-Gaussian logistic likelihood Eq. (3), the paper asserts exact Gaussian predictive equations p(f_* | x_*, D) = N(f_*; m, V) in Eq. (5) with noiseless GP regression mean m = K(x_*, X) K(X, X)^{-1} y (Eq. 6) and variance V = K(x_*, x_*) - K(x_*, X) K(X, X)^{-1} K(X, x_*) (Eq. 7). Even reading the following sentence on Expectation Propagation charitably as governing the actual GPML computation, Eqs. (5)–(7) remain mathematically incorrect as stated: (1) under a zero-mean GP prior Eq. (4) and logistic likelihood Eq. (3), p(f | D) and p(f_* | x_*, D) are strictly non-Gaussian (d^3/df^3 log p(f | y=1, K) = 0.090858 != 0 at f=1); (2) Eqs. (6)–(7) are neither the exact posterior nor the EP Gaussian approximation q(f_* | x_*, D), which replaces y and K(X, X)^{-1} with iteratively fitted site parameters mu_tilde and (K(X, X) + Sigma_tilde)^{-1}; and (3) symbolic evaluation on a general 3x3 covariance matrix confirms that at any training point x_i in X, Eqs. (6)–(7) collapse to m = y_i and V = 0, forcing P(y_* = 1 | x_i, D) = 0.5000 for all y_i = 0 training occupations and 0.7311 for all y_i = 1 training occupations—contradicting both p. 35 ('For f_* > 0, y_* = 1 is more probable') and the 70 Appendix training occupations (33 y=0 spanning [0.0042, 0.94], including Physicians and Surgeons at 0.0042 and Waiters and Waitresses at 0.94; 37 y=1 spanning [0.38, 0.99]). The Reviewer's 'medium' severity and explicit caveat that GPML infEP likely executed EP properly in code are accurate and well-calibrated.
  - **Anchor (Section 4.2 (Classification method), printed p. 36 (PDF p. 37), Eqs. (6)-(7), `text`, `parsed/paper.md`):**
    > where
    > m(f∗| x
    > ∗, D) = K(x
    > ∗, X)K(X, X)−1y
    > (6)
    > V (f∗| x
    > ∗, D) = K(x
    > ∗, x∗) −K(x
    > ∗, X)K(X, X)−1K(X, x
    > ∗) .
    > (7)
    > Inferring the label posterior p(y∗| x
    > ∗, D) is complicated by the non-
    > Gaussian form of the logistic (3).
    > In order to eﬀect inference, we use
    > the approximate Expectation Propagation algorithm (Minka, 2001).
  - **Anchor (Appendix Table 17, Rank 592 (PDF p. 75), `appendix`, `parsed/tables/table_17.json`):**
    > 592. | 0.94 0 | 35-3031 | Waiters and Waitresses
  - **Verification Command (`analysis`):** `uv run python meta_verify_r2.py` (exit `0` — Symbolic 3x3 SymPy check confirmed Eqs. (6)-(7) collapse to m=y_i, V=0 at every training point (forcing P=0.5000 for y=0 and 0.7311 for y=1) and d^3/df^3 log p(f|y=1,K) = 0.090858 != 0 at f=1; all 702 Appendix occupations and 70 training labels verified (y=0 in [0.0042, 0.94], y=1 in [0.38, 0.99]).)

### [MEDIUM] Table 2 test log-likelihoods (−163.3 to −205.0) are irreconcilable with the stated 50/50 validation splits of N = 70 (`tkt_91c7d3fcd72d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `gemini-4-neon-high`

**Summary:** Section 4.2 states that the three classifiers were validated across 100 random 50/50 train-test splits of the N = 70 hand-labelled dataset (n_test = 35 per split), with the average AUC and test log-likelihood tabulated in Table 2. However, Table 2 reports log-likelihoods of −163.3 (exponentiated quadratic, AUC 0.894), −163.7 (rational quadratic, AUC 0.893), and −205.0 (linear logit, AUC 0.827). Interpreted literally as averages over n_test = 35, these correspond to −4.67 to −5.86 nats per test occupation (geometric mean probability 0.29%–0.94% on the true class—6.7x to 8.5x worse than a 50/50 coin flip at −24.26, and worse than predicting 0.99 on the wrong class for all 35 points at −161.18). Conversely, interpreting Table 2 as the sum across all 100 splits (3,500 test evaluations) is mathematically impossible under natural log (or log2) given the reported AUCs, violating the distribution-free Jensen lower bound on negative log-likelihood. Dividing Table 2's values by 10 (−16.33, −16.37, −20.50) aligns tightly with calibrated classifiers at those AUCs on n_test = 35, indicating an undocumented factor-of-10 scaling or aggregation error.

**Evidence Anchors:**
- **Location:** Section 4.2 (Classification method), p. 35 (`text`, file `parsed/paper.md`)
> Our training data is D = (X, y
> ),
> where X ∈R70×9 is a matrix of variables and y
> ∈{0, 1}70 gives the as-
> sociated labels.
- **Location:** Section 4.2 (Classification method), p. 36 (`text`, file `parsed/paper.md`)
> To validate these classiﬁers, we randomly selected a reduced
> training set of half the available data D; the remaining data formed a test
> set. On this test set, we evaluated how closely the algorithm’s classiﬁca-
> tions matched the hand labels according to two metrics (see e.g. Mur-
> phy (2012)): the area under the receiver operating characteristic curve
> (auc), which is equal to one for a perfect classiﬁer, and one half for a
- **Location:** Section 4.2 (Classification method), p. 37 (`text`, file `parsed/paper.md`)
> completely random classiﬁer, and the log-likelihood, which should ideally
> be high. This experiment was repeated for one hundred random selec-
> tions of training set, and the average results tabulated in Table 2.
- **Location:** Table 2, p. 37 (PDF p. 38) (`table`, file `parsed/paper.md`)
> | classifier model | auc | log-likelihood |
> | --- | --- | --- |
> | exponentiated quadratic | 0.894 | −163.3 |
> | rational quadratic | 0.893 | −163.7 |
> | linear (logit regression) | 0.827 | −205.0 |

**Math / Logic Trace:**

1. Sample size and label counts: Section 4.2 defines N = 70 hand-labelled occupations (confirmed in Appendix Tables 4–20: exactly 70 labelled occupations, with 37 labelled 1 and 33 labelled 0; pi_1 = 37/70, H(pi_1) = 0.69151 nats). Each 50/50 split yields n_test = 35 test occupations.
2. Literal average over 100 splits (n_test = 35): A random coin flip (p = 0.5) achieves LL = 35 * ln(0.5) = -24.26 nats (-35.0 in log2; -10.54 in log10). Table 2's -163.3, -163.7, and -205.0 imply -4.666, -4.677, and -5.857 nats/obs (geometric mean true-class probabilities of 0.0094, 0.0093, and 0.0029)—6.73x, 6.75x, and 8.45x worse than random guessing. By comparison, the paper's full GP predictions across all 702 Appendix occupations span [0.0028, 0.99], with in-sample total LL = -17.16 across all 70 labelled occupations (-0.245/obs, AUC = 0.9636). Even predicting 0.99 on the wrong class for all 35 test occupations yields 35 * ln(0.01) = -161.18, still less negative than every entry in Table 2.
3. Sum over 100 splits (N = 3,500 test evaluations) is mathematically impossible: For any binary classifier with class prevalence pi_1 = 37/70 and mean AUC A_bar, the lower convex envelope of minimum average negative log-likelihood is f**(A) = (1 - A) * H(pi_1), so by Jensen's inequality across arbitrary splits LL_sum <= -3500 * (1 - A_bar) * H(pi_1). This gives strict upper bounds of -256.55 nats for AUC = 0.894 (uniform-AUC bound -595.46; log2 bound -370.13), -258.97 nats for AUC = 0.893 (uniform-AUC -599.49), and -418.71 nats for AUC = 0.827 (uniform-AUC -839.89). All three Table 2 values (-163.3, -163.7, -205.0) strictly violate these mathematical bounds.
4. Factor-of-10 signature: Dividing Table 2's log-likelihoods by 10 gives -16.33, -16.37, and -20.50 (-0.467, -0.468, -0.586 nats/obs on n_test = 35), matching Bayes-optimal calibrated binormal classifiers at AUCs 0.894, 0.893, and 0.827 (-14.36, -14.42, -17.86 on n_test = 35) at a consistent ratio of 1.135–1.148 across all three models.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
uv run python verify_table2_ll.py
```
- **Observed Summary:** Verified 702 Appendix occupations (prob range [0.0028, 0.99]) and 70 hand-labels (37 ones, 33 zeros; in-sample LL=-17.16, AUC=0.9636). On n_test=35, Table 2 LL (-163.3 to -205.0) is 6.73x-8.45x worse than coin flip (-24.26) and worse than 35 errors at p=0.99 (-161.18); on n=3500, all three violate exact Jensen upper bounds (-256.55, -258.97, -418.71). Divided by 10, ratios to Bayes-optimal binormal n=35 LL are 1.138, 1.135, 1.148.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-neon-high):** `NEW` → `PROPOSED`
  - **Rationale:** Section 4.2 states that the three classifiers were validated across 100 random 50/50 train-test splits of the N = 70 hand-labelled dataset (n_test = 35 per split), with the average AUC and test log-likelihood tabulated in Table 2. However, Table 2 reports log-likelihoods of −163.3 (exponentiated quadratic, AUC 0.894), −163.7 (rational quadratic, AUC 0.893), and −205.0 (linear logit, AUC 0.827). Interpreted literally as averages over n_test = 35, these correspond to −4.67 to −5.86 nats per test occupation (geometric mean probability 0.29%–0.94% on the true class—6.7x to 8.5x worse than a 50/50 coin flip at −24.26, and worse than predicting 0.99 on the wrong class for all 35 points at −161.18). Conversely, interpreting Table 2 as the sum across all 100 splits (3,500 test evaluations) is mathematically impossible under natural log (or log2) given the reported AUCs, violating the distribution-free Jensen lower bound on negative log-likelihood. Dividing Table 2's values by 10 (−16.33, −16.37, −20.50) aligns tightly with calibrated classifiers at those AUCs on n_test = 35, indicating an undocumented factor-of-10 scaling or aggregation error.
  - **Anchor (Section 4.2 (Classification method), p. 35, `text`, `parsed/paper.md`):**
    > Our training data is D = (X, y
    > ),
    > where X ∈R70×9 is a matrix of variables and y
    > ∈{0, 1}70 gives the as-
    > sociated labels.
  - **Anchor (Section 4.2 (Classification method), p. 36, `text`, `parsed/paper.md`):**
    > To validate these classiﬁers, we randomly selected a reduced
    > training set of half the available data D; the remaining data formed a test
    > set. On this test set, we evaluated how closely the algorithm’s classiﬁca-
    > tions matched the hand labels according to two metrics (see e.g. Mur-
    > phy (2012)): the area under the receiver operating characteristic curve
    > (auc), which is equal to one for a perfect classiﬁer, and one half for a
  - **Anchor (Section 4.2 (Classification method), p. 37, `text`, `parsed/paper.md`):**
    > completely random classiﬁer, and the log-likelihood, which should ideally
    > be high. This experiment was repeated for one hundred random selec-
    > tions of training set, and the average results tabulated in Table 2.
  - **Anchor (Table 2, p. 37 (PDF p. 38), `table`, `parsed/paper.md`):**
    > | classifier model | auc | log-likelihood |
    > | --- | --- | --- |
    > | exponentiated quadratic | 0.894 | −163.3 |
    > | rational quadratic | 0.893 | −163.7 |
    > | linear (logit regression) | 0.827 | −205.0 |
  - **Verification Command (`analysis`):** `uv run python verify_table2_ll.py` (exit `0` — Verified 702 Appendix occupations (prob range [0.0028, 0.99]) and 70 hand-labels (37 ones, 33 zeros; in-sample LL=-17.16, AUC=0.9636). On n_test=35, Table 2 LL (-163.3 to -205.0) is 6.73x-8.45x worse than coin flip (-24.26) and worse than 35 errors at p=0.99 (-161.18); on n=3500, all three violate exact Jensen upper bounds (-256.55, -258.97, -418.71). Divided by 10, ratios to Bayes-optimal binormal n=35 LL are 1.138, 1.135, 1.148.)
- **R2 — `meta_reviewer` (gemini-4-neon-high):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently stress-tested against every conceivable benign explanation (overconfident GP/logit miscalibration on n_test = 35, natural-log/log2/log10 scaling, summed vs. averaged splits, hypergeometric split-to-split class-imbalance variation, marginal training likelihood, and PDF typesetting inspection of printed pp. 36–37 / PDF pp. 37–38 and p. 45 / PDF p. 46). None reconciles Table 2's values (−163.3, −163.7, −205.0) with the stated protocol of 100 random 50/50 splits of N = 70 (confirmed verbatim both on p. 36–37 and p. 45, with no explanatory footnote). Specifically: (1) As a literal average over 100 splits of n_test = 35, −163.3 to −205.0 imply −4.67 to −5.86 nats/obs (6.73x–8.45x worse than a 50/50 coin flip at −24.26, and worse than predicting 0.99 on the wrong class for all 35 test points at −161.18). Direct simulation of Gauss-Hermite EP GP classification across signal scales sf in [1, 50] confirms predictive variance integration keeps n_test = 35 test LL calibrated near −18 to −22 nats, and the paper's own full GP produces probabilities strictly in [0.0028, 0.99] across all 702 occupations (in-sample LL = −17.16 on all 70 labels). (2) As a sum over all 100 splits (3,500 test evaluations), exact multi-bin SLSQP optimization and the distribution-free Jensen lower convex envelope strictly bound natural-log LL_sum <= −256.55, −258.97, −418.71 at fixed pi_1 = 37/70 (and <= −253.84, −256.24, −414.29 even after accounting for hypergeometric split-to-split imbalance E[H(K/35)] = 0.684213); under uniform AUC across splits even log10 bounds (−258.60, −260.36, −364.76) are strictly violated. (3) Dividing all three entries by 10 (−16.33, −16.37, −20.50) yields remarkably consistent ratios of 1.138, 1.135, and 1.148 to Bayes-optimal calibrated binormal n_test = 35 log-likelihoods (−14.36, −14.42, −17.86), confirming an undocumented factor-of-10 scaling/aggregation error (e.g., summing 10 splits or dividing a 100-split sum by 10 rather than 100). Medium severity is appropriate because the relative model ranking is preserved while the reported magnitudes are impossible under the stated validation protocol.
  - **Anchor (Table 2, printed p. 37 (PDF p. 38), `table`, `parsed/paper.md`):**
    > | classifier model | auc | log-likelihood |
    > | --- | --- | --- |
    > | exponentiated quadratic | 0.894 | −163.3 |
    > | rational quadratic | 0.893 | −163.7 |
    > | linear (logit regression) | 0.827 | −205.0 |
  - **Anchor (Section 5, printed p. 45 (PDF p. 46), `text`, `parsed/paper.md`):**
    > Our ﬁndings were robust to the choice of the 70 occupations that formed
    > our training data. This was conﬁrmed by the experimental results tabu-
    > lated in Table 2: a gp classiﬁer trained on half of the training data was
    > demonstrably able to accurately predict the labels of the other half, over
    > one hundred diﬀerent partitions. That these predictions are accurate for
    > many possible partitions of the training set suggests that slight modiﬁca-
    > tions to this set are unlikely to lead to substantially diﬀerent results on
    > the entire dataset.
  - **Verification Command (`analysis`):** `uv run python meta_verify_r2.py` (exit `0` — Verified all 702 Appendix occupations (monotonic, unique SOCs) and 70 labels (37 ones, 33 zeros; in-sample LL=-17.16, AUC=0.9636). Confirmed Table 2 LLs (-163.3, -163.7, -205.0) are worse than 35 errors at p=0.99 (-161.18) on n=35, strictly violate exact hypergeometric-adjusted Jensen natural-log upper bounds (-253.84, -256.24, -414.29) and uniform-AUC log10 upper bounds (-258.60, -260.36, -364.76) on n=3500, and match 10x calibrated n=35 binormal LLs at ratios 1.138, 1.135, 1.148.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
