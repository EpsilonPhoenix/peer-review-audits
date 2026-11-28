# Audit Report: Interrater reliability: the kappa statistic

## Executive Summary

- **Paper ID:** `10_11613_bm_2012_031_8ecf287c94`
- **Status:** `completed`
- **Authors:** Marry L. McHugh
- **Year:** 2012
- **Venue:** Biochemia Medica
- **DOI:** `10.11613/bm.2012.031`
- **Paper Type:** `methodological`
- **Identification Strategy:** None (methodological tutorial and critical evaluation of interrater reliability metrics—percent agreement and Cohen's kappa—using fictitious and worked illustrative contingency examples rather than an empirical causal identification design)
- **Generated At:** 2026-11-28 23:06:44 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-hydrogen-medium`
- **`reviewer`:** `gemini-4-neon-high`
- **`meta_reviewer`:** `gemini-4-neon-high`
- **Submissions:** 4 total (4 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 5 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 5 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract (p. 276) and Section: Cohen's kappa (p. 279)] (Tables: table_3): Cohen's original interpretation thresholds for kappa are too lenient for health-related research because they classify values as low as 0.41 as moderate; in healthcare settings, any kappa below 0.60 indicates inadequate interrater agreement.
  > any kappa below 0. 60 indicates inadequate agreement among the raters and little confidence should be placed in the study results.
- **`C2`** [Section: Cohen's kappa (pp. 279-280) and Table 3] (Tables: table_3): Squaring Cohen's kappa conceptually estimates the proportion of reliable (accurate) data due to rater congruence, motivating a stricter interpretation scale where kappa 0.40-0.59 represents 'Weak' agreement (15-35% reliable data) and 0.60-0.79 represents 'Moderate' agreement (35-63% reliable data).
  > While the true COD is calculated only on the Pearson r, an estimate of variance accounted for can be obtained for any correlation statistic
- **`C3`** [Section: Confidence intervals for kappa (pp. 280-281), Figure 3 / Table 4, and Conclusions (pp. 281-282)] (Tables: table_4): Cohen's kappa can substantially underestimate agreement relative to percent agreement when expected chance agreement is high (e.g., kappa = 0.85 vs. 94% raw agreement in Figure 3/Table 4; kappa = 0.555 vs. 94.2% agreement in Simundic et al. 2009) because its assumptions about rater independence and marginal-based guessing are not well supported.
  > The greater the expected chance agreement, the lower the resulting value of the kappa.
- **`C4`** [Section: Confidence intervals for kappa (p. 281)] (Tables: table_4): As a general heuristic, sample sizes for Cohen's kappa should not be fewer than 30 comparisons because small samples yield wide confidence intervals that may include no agreement, whereas sample sizes of 1,000 or more produce very small CIs and precise estimates.
  > sample sizes should not consist of less than 30 comparisons. Sample sizes of 1,000 or more are mathematically most likely to produce very small CIs, which means the estimate of agreement is likely to be very precise.
- **`C5`** [Section: Cohen's kappa (p. 279) and Conclusions (p. 282)] (Tables: table_1, table_2, table_3): Researchers should compute both percent agreement (with 80% as a common minimum acceptable threshold) and Cohen's kappa, relying on kappa when substantial rater guessing is likely and on percent agreement when raters are well trained and little guessing is expected.
  > Perhaps the best advice for researchers is to calculate both percent agreement and kappa.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 5)

### [HIGH] Invalid mathematical derivation equating squared kappa (kappa^2) to '% of reliable/accurate data' and internal contradictions (pp. 279-280, Table 3, Figure 2) (`tkt_bc47c06e20af`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `gemini-4-neon-high`

**Summary:** Claim C2 and Table 3 rest on the invalid mathematical claim that Cohen's kappa is a correlation coefficient whose square (kappa^2) estimates the percentage of reliable/accurate data (analogous to Pearson's R^2). This derivation fails on three mathematical grounds—(1) kappa is not a Pearson correlation in general (even in binary 2x2 tables, kappa != phi whenever marginals differ, as in Figure 3), (2) even in Classical Test Theory for parallel measurements, the reliability (proportion of true variance Var(T)/Var(X)) equals r itself rather than r^2, so squaring double-penalizes error, and (3) kappa depends on prevalence and measures consistency rather than ground-truth accuracy—and produces direct internal contradictions between Table 3 (1 - kappa^2), adjacent text on pp. 279-280 (1 - kappa), and Figure 2 (which squares percent agreement contrary to p. 278).

**Evidence Anchors:**
- **Location:** Section: Cohen's kappa, p. 279 (`text`, file `parsed/paper.md`)
> While the true
> COD is calculated only on the Pearson r, an estimate
> of variance accounted for can be obtained for any
> correlation statistic by squaring the correlation val-
> ue. By extension, the squaring the kappa translates
> conceptually to the amount of accuracy (i. e. the re-
> verse of error) in the data due to congruence
> among the data collectors.
- **Location:** Table 3 (Interpretation of Cohen's kappa), p. 279 (`table`, file `parsed/tables/table_3.json`)
> 40-. 59 | Weak | 15-35%.
- **Location:** Table 3 (Interpretation of Cohen's kappa), p. 279 (`table`, file `parsed/tables/table_3.json`)
> 60-. 79 | Moderate | 35-63%.
- **Location:** Section: Cohen's kappa, p. 279 (continues on p. 280) (`text`, file `parsed/paper.md`)
> For reliability of only 0. 50 to 0. 60, it must
- **Location:** Section: Cohen's kappa, p. 280 (`text`, file `parsed/paper.md`)
> be understood that means that 40% to 50% of the
> data being analyzed are erroneous.
- **Location:** Figure 2, p. 280 (`text`, file `parsed/paper.md`)
> Relationship of Agreement to Disagreement
> in Scores based on Squared Kappa or
> Percent Agreement Statistics
> Value
> v2
> 20 = 4%.
> 40 = 16%.
> 60 = 36%.
> 90 = 81%.
> 80 = 64%
> 1. 00 = 100%

**Math / Logic Trace:**

1) Non-equivalence to Pearson r: For k >= 3 nominal categories, kappa has no metric variance and is not a correlation coefficient. Even for a 2x2 table, kappa = (Po - Pe)/(1 - Pe) equals Pearson phi only when marginal totals are identical (p1. = p.1); on the paper's own Figure 3 data (a=147, b=3, c=10, d=62), kappa = 0.862924 != phi = 0.865284. 2) Classical Test Theory (CTT) error: Under parallel measurements X1 = T + E1, X2 = T + E2 with Var(E1) = Var(E2) = Var(E), Corr(X1, X2) = Cov(X1, X2)/sqrt(Var(X1)Var(X2)) = Var(T)/(Var(T) + Var(E)) = reliability. Thus the proportion of true (reliable) variance is r itself, NOT r^2; squaring gives (Var(T)/Var(X))^2, which double-penalizes measurement error. 3) Counterexample to 'accuracy': If two independent raters each have 95% sensitivity and 95% specificity on a trait with 95% prevalence, each rater is 95% accurate and raw agreement is 90.50%, yet kappa = 0.4475 and kappa^2 = 20.03% (Table 3 classifies this as 'Weak' with 65-85% unreliable data). Similarly, for Simundic et al. (2009) cited on p. 281 (94.2% agreement, kappa = 0.555), kappa^2 = 30.80% (Table 3: 15-35% reliable), contradicting p. 278's claim that percent agreement 'is directly interpreted as the percent of data that are correct'. 4) Internal contradictions: (a) Text on pp. 279-280 states reliability of 0.50-0.60 means 40%-50% erroneous (1 - kappa), directly contradicting Table 3 on the same page, which uses 1 - kappa^2 (75% erroneous at kappa = 0.50; 64% erroneous at kappa = 0.60); (b) Figure 2 squares both kappa and percent agreement (0.80 -> 64% correct), contradicting p. 278 where 80% percent agreement means 80% correct / 20% erroneous; (c) Table 3's squared endpoints are also slightly miscomputed (.40^2 = 16% vs printed 15%, .60^2 = 36% vs printed 35%, .79^2 = 62.41% vs printed 63%).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
uv run python verify_kappa_audit.py --check squared_kappa
```
- **Observed Summary:** Verified Fig. 3 kappa (0.8629) != phi (0.8653); SymPy CTT proof Corr(X1,X2) = Var(T)/Var(X); 95%-accurate raters at 95% prevalence yield raw agreement 90.50% but kappa = 0.4475 and kappa^2 = 20.03%; confirmed p. 279-280 text (1-k: 40-50% error) contradicts Table 3 (1-k^2: 64-75% error).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-neon-high):** `NEW` → `PROPOSED`
  - **Rationale:** Claim C2 and Table 3 rest on the invalid mathematical claim that Cohen's kappa is a correlation coefficient whose square (kappa^2) estimates the percentage of reliable/accurate data (analogous to Pearson's R^2). This derivation fails on three mathematical grounds—(1) kappa is not a Pearson correlation in general (even in binary 2x2 tables, kappa != phi whenever marginals differ, as in Figure 3), (2) even in Classical Test Theory for parallel measurements, the reliability (proportion of true variance Var(T)/Var(X)) equals r itself rather than r^2, so squaring double-penalizes error, and (3) kappa depends on prevalence and measures consistency rather than ground-truth accuracy—and produces direct internal contradictions between Table 3 (1 - kappa^2), adjacent text on pp. 279-280 (1 - kappa), and Figure 2 (which squares percent agreement contrary to p. 278).
  - **Anchor (Section: Cohen's kappa, p. 279, `text`, `parsed/paper.md`):**
    > While the true
    > COD is calculated only on the Pearson r, an estimate
    > of variance accounted for can be obtained for any
    > correlation statistic by squaring the correlation val-
    > ue. By extension, the squaring the kappa translates
    > conceptually to the amount of accuracy (i. e. the re-
    > verse of error) in the data due to congruence
    > among the data collectors.
  - **Anchor (Table 3 (Interpretation of Cohen's kappa), p. 279, `table`, `parsed/tables/table_3.json`):**
    > 40-. 59 | Weak | 15-35%.
  - **Anchor (Table 3 (Interpretation of Cohen's kappa), p. 279, `table`, `parsed/tables/table_3.json`):**
    > 60-. 79 | Moderate | 35-63%.
  - **Anchor (Section: Cohen's kappa, p. 279 (continues on p. 280), `text`, `parsed/paper.md`):**
    > For reliability of only 0. 50 to 0. 60, it must
  - **Anchor (Section: Cohen's kappa, p. 280, `text`, `parsed/paper.md`):**
    > be understood that means that 40% to 50% of the
    > data being analyzed are erroneous.
  - **Anchor (Figure 2, p. 280, `text`, `parsed/paper.md`):**
    > Relationship of Agreement to Disagreement
    > in Scores based on Squared Kappa or
    > Percent Agreement Statistics
    > Value
    > v2
    > 20 = 4%.
    > 40 = 16%.
    > 60 = 36%.
    > 90 = 81%.
    > 80 = 64%
    > 1. 00 = 100%
  - **Verification Command (`analysis`):** `uv run python verify_kappa_audit.py --check squared_kappa` (exit `0` — Verified Fig. 3 kappa (0.8629) != phi (0.8653); SymPy CTT proof Corr(X1,X2) = Var(T)/Var(X); 95%-accurate raters at 95% prevalence yield raw agreement 90.50% but kappa = 0.4475 and kappa^2 = 20.03%; confirmed p. 279-280 text (1-k: 40-50% error) contradicts Table 3 (1-k^2: 64-75% error).)
- **R2 — `meta_reviewer` (gemini-4-neon-high):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified via SymPy symbolic proof, numerical counterexamples, and full-text inspection of pp. 278–282. Although the author writes that squaring kappa 'translates conceptually' to accuracy, she operationalizes kappa^2 quantitatively in Table 3 ('% of Data that are Reliable') and Figure 2 ('Value -> v^2') to motivate Claim C2 and reject kappa < 0.60, with no caveat walking this back anywhere in the paper. All four prongs of the Reviewer's critique hold strictly: (1) kappa is not a Pearson correlation in general and diverges from Pearson phi even in 2x2 tables with unequal marginals (e.g., Fig. 3 kappa = 0.862924 != phi = 0.865284); (2) in Classical Test Theory for parallel measurements X1 = T + E1 and X2 = T + E2, the proportion of true-score (reliable) variance Var(T)/Var(X) equals Corr(X1, T)^2 = Corr(X1, X2) itself, NOT Corr(X1, X2)^2, so squaring a reliability coefficient double-penalizes error; (3) because kappa is prevalence-dependent and measures chance-corrected consistency rather than ground-truth accuracy, two independent 95%-accurate raters at 95% prevalence yield 90.50% raw agreement yet kappa = 0.4475 and kappa^2 = 20.03% (labeled 'Weak / 15-35% reliable' in Table 3); and (4) the paper directly contradicts itself on pp. 279–280 (stating 0.50–0.60 reliability implies 40%–50% erroneous data and kappa < 0.60 implies about half the data may be incorrect, i.e., 1 - kappa, right next to Table 3's 1 - kappa^2 giving 64%–75% erroneous data), in Figure 2 (squaring percent agreement to 64% at 0.80 contrary to p. 278), and in Table 3's slightly misrounded endpoints (.40^2 = 16% vs 15%, .60^2 = 36% vs 35%, .79^2 = 62.41% vs 63%).
  - **Anchor (Section: Cohen's kappa, p. 279, `text`, `parsed/paper.md`):**
    > While the true
    > COD is calculated only on the Pearson r, an estimate
    > of variance accounted for can be obtained for any
    > correlation statistic by squaring the correlation val-
    > ue. By extension, the squaring the kappa translates
    > conceptually to the amount of accuracy (i. e. the re-
    > verse of error) in the data due to congruence
    > among the data collectors.
  - **Anchor (Section: Cohen's kappa, p. 280, `text`, `parsed/paper.md`):**
    > be understood that means that 40% to 50% of the
    > data being analyzed are erroneous. When kappa val-
    > ues are below 0. 60, the confidence intervals about
    > the obtained kappa are sufficiently wide that one
    > can surmise that about half the data may be incor-
    > rect (10).
  - **Anchor (Table 3 (Interpretation of Cohen's kappa), p. 279, `table`, `parsed/tables/table_3.json`):**
    > 40-. 59 | Weak | 15-35%.
  - **Verification Command (`analysis`):** `uv run python meta_audit.py --check ticket2` (exit `0` — Verified Fig. 3 kappa (0.862924) != phi (0.865284); SymPy CTT proof Corr(X1,T)^2 == Corr(X1,X2) == Var(T)/Var(X); 95%-accurate raters at 95% prevalence give 90.50% raw agreement but kappa = 0.4475 and kappa^2 = 20.03%; confirmed Table 3 squared boundary discrepancies.)

### [MEDIUM] Multiple arithmetic errors in worked Cohen's kappa and 95% CI example (Figure 3, Figure 4, pp. 280-282) (`tkt_736e3f24b799`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-neon-high`

**Summary:** The paper's sole worked calculation of Cohen's kappa (Figure 3 / Table 4 and Figure 4, n = 222) contains multiple arithmetic errors: (1) the first expected-agreement term (157 * 150) / 222 = 106.0811 is printed as 108.08 in Figure 4, and the printed numerator sum (108.08 + 21.08) / 222 = 0.5818 rounds to 0.58 rather than the reported 0.57 (which instead matches the correct unrounded sum 127.1622 / 222 = 0.5728); (2) Cohen's kappa is miscalculated as 0.85 even from the paper's own rounded formula (.94 - .57) / (1 - .57) = 0.37 / 0.43 = 0.8605 (exact unrounded kappa = 0.8629), both of which round to 0.86; and (3) this error propagates directly into the 95% CI on p. 281 (reported as 0.78 to 0.92 instead of 0.79 to 0.94 using exact kappa = 0.8629 and exact asymptotic SE = 0.03675, or 0.79 to 0.93 using rounded kappa = 0.86 and SE = 0.037).

**Evidence Anchors:**
- **Location:** Section: Cohen's kappa, p. 280 (`text`, file `parsed/paper.md`)
> An example of the kappa statistic calculated may
> be found in Figure 3. Notice that the percent
> agreement is 0. 94 while the Kappa is 0. 85 — a con-
> siderable reduction in the level of congruence.
- **Location:** Section: Confidence intervals for kappa, p. 281 (`text`, file `parsed/paper.md`)
> For the Figure 3 data, Kappa = . 85 with a 95% Con-
> fidence Interval is calculated as follows:
> 0. 85 - 1.96 x 0. 037 to 0. 85 + 1.96 x 0. 037, which cal-
> culates to an interval of 0. 77748 to 0. 92252 which
> rounds to a confidence interval of 0. 78 to 0. 92.
- **Location:** Figure 4 (Calculation of the kappa statistic), p. 282 (`text`, file `parsed/paper.md`)
> 108 08
> 21 08
> 222
> 57
- **Location:** Figure 3 / Table 4 (Data for kappa calculation example), p. 280 (`table`, file `parsed/tables/table_4.json`)
> Rater 2 | normal | 147 3 | 150 | rm1
- **Location:** Figure 3 / Table 4 (Data for kappa calculation example), p. 280 (`table`, file `parsed/tables/table_4.json`)
> Column | Marginals | 157 65 | 222 | n

**Math / Logic Trace:**

From Figure 3 / Table 4 (n = 222): a = 147, b = 3 (rm1 = 150); c = 10, d = 62 (rm2 = 72); cm1 = 157, cm2 = 65. Observed agreement Po = (147 + 62)/222 = 209/222 = 0.941441 (rounds to 0.94). Expected agreement terms: Term 1 = (157 * 150)/222 = 23550/222 = 106.081081 (Figure 4 erroneously prints 108.08, an error of +2.00); Term 2 = (65 * 72)/222 = 4680/222 = 21.081081 (Figure 4 prints 21.08). Exact Pr(e) = (106.081081 + 21.081081)/222 = 127.162162/222 = 0.572803 (rounds to 0.57), whereas Figure 4's printed terms yield (108.08 + 21.08)/222 = 129.16/222 = 0.581802 (rounds to 0.58, inconsistent with the printed .57). For kappa, exact kappa = (0.941441 - 0.572803)/(1 - 0.572803) = 0.368639/0.427197 = 0.862924 (rounds to 0.86), and even from Figure 4's own printed rounded inputs, (.94 - .57)/(1 - .57) = 0.37/0.43 = 0.860465 (rounds to 0.86; cannot round or even truncate to .85). Propagating the erroneous kappa = 0.85 into the 95% CI on p. 281 yields [0.77748, 0.92252] -> 0.78 to 0.92, whereas exact kappa = 0.862924 with exact Fleiss-Cohen-Everitt asymptotic SE = 0.036749 yields [0.7909, 0.9350] (0.79 to 0.94; or [0.7875, 0.9325] -> 0.79 to 0.93 using rounded kappa = 0.86 and SE = 0.037). Additionally, the SE denominator 222*(1 - 0.57)^2 = 41.0478 on p. 281 is truncated to 41.04 (leaving SE = 0.037 unchanged).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
uv run python verify_kappa_audit.py --check fig4
```
- **Observed Summary:** (157*150)/222 = 106.0811 (Fig. 4 prints 108.08); (108.08+21.08)/222 = 0.5818 vs printed .57; exact kappa = 0.8629 and (.94-.57)/(1-.57) = 0.8605 vs printed .85; exact 95% CI = [0.7909, 0.9350] vs reported 0.78 to 0.92.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-neon-high):** `NEW` → `PROPOSED`
  - **Rationale:** The paper's sole worked calculation of Cohen's kappa (Figure 3 / Table 4 and Figure 4, n = 222) contains multiple arithmetic errors: (1) the first expected-agreement term (157 * 150) / 222 = 106.0811 is printed as 108.08 in Figure 4, and the printed numerator sum (108.08 + 21.08) / 222 = 0.5818 rounds to 0.58 rather than the reported 0.57 (which instead matches the correct unrounded sum 127.1622 / 222 = 0.5728); (2) Cohen's kappa is miscalculated as 0.85 even from the paper's own rounded formula (.94 - .57) / (1 - .57) = 0.37 / 0.43 = 0.8605 (exact unrounded kappa = 0.8629), both of which round to 0.86; and (3) this error propagates directly into the 95% CI on p. 281 (reported as 0.78 to 0.92 instead of 0.79 to 0.94 using exact kappa = 0.8629 and exact asymptotic SE = 0.03675, or 0.79 to 0.93 using rounded kappa = 0.86 and SE = 0.037).
  - **Anchor (Section: Cohen's kappa, p. 280, `text`, `parsed/paper.md`):**
    > An example of the kappa statistic calculated may
    > be found in Figure 3. Notice that the percent
    > agreement is 0. 94 while the Kappa is 0. 85 — a con-
    > siderable reduction in the level of congruence.
  - **Anchor (Section: Confidence intervals for kappa, p. 281, `text`, `parsed/paper.md`):**
    > For the Figure 3 data, Kappa = . 85 with a 95% Con-
    > fidence Interval is calculated as follows:
    > 0. 85 - 1.96 x 0. 037 to 0. 85 + 1.96 x 0. 037, which cal-
    > culates to an interval of 0. 77748 to 0. 92252 which
    > rounds to a confidence interval of 0. 78 to 0. 92.
  - **Anchor (Figure 4 (Calculation of the kappa statistic), p. 282, `text`, `parsed/paper.md`):**
    > 108 08
    > 21 08
    > 222
    > 57
  - **Anchor (Figure 3 / Table 4 (Data for kappa calculation example), p. 280, `table`, `parsed/tables/table_4.json`):**
    > Rater 2 | normal | 147 3 | 150 | rm1
  - **Anchor (Figure 3 / Table 4 (Data for kappa calculation example), p. 280, `table`, `parsed/tables/table_4.json`):**
    > Column | Marginals | 157 65 | 222 | n
  - **Verification Command (`analysis`):** `uv run python verify_kappa_audit.py --check fig4` (exit `0` — (157*150)/222 = 106.0811 (Fig. 4 prints 108.08); (108.08+21.08)/222 = 0.5818 vs printed .57; exact kappa = 0.8629 and (.94-.57)/(1-.57) = 0.8605 vs printed .85; exact 95% CI = [0.7909, 0.9350] vs reported 0.78 to 0.92.)
- **R2 — `meta_reviewer` (gemini-4-neon-high):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against both the original PDF (pages 5–7, Figures 3–4, and p. 281) and exact rational arithmetic in Python. Direct visual inspection of the PDF confirms that '108.08' and '(.94 - .57)/(1 - .57) = .85' in Figure 4 (p. 282) are genuine printed errors rather than OCR artifacts. Exact calculation from Figure 3 (a=147, b=3, c=10, d=62; rm1=150, rm2=72, cm1=157, cm2=65, n=222) yields Term 1 = (157*150)/222 = 106.081081 (not 108.08), Term 2 = (65*72)/222 = 21.081081, and exact Pr(e) = 0.572803 (rounds to 0.57), whereas Figure 4's printed terms yield (108.08 + 21.08)/222 = 0.581802 (rounds to 0.58, contradicting the printed .57). Furthermore, every plausible rounding path for kappa rounds to 0.86 rather than 0.85: exact kappa = 0.862924, printed rounded inputs (.94 - .57)/(1 - .57) = 0.860465, using .58 gives (.94 - .58)/(1 - .58) = 0.857143, and exact Po with printed-term Pe gives 0.859974. The miscomputed kappa = 0.85 propagates directly into the 95% CI on p. 281 (reported as 0.78 to 0.92 instead of 0.79 to 0.94 using exact kappa and exact first-principles delta-method SE = 0.036749, or 0.79 to 0.93 using rounded kappa = 0.86 and SE = 0.037; p. 281 also truncates 222*(1 - 0.57)^2 = 41.0478 to 41.04). No footnote, caveat, or erratum explains or corrects these arithmetic errors.
  - **Anchor (Section: Cohen's kappa, p. 280, `text`, `parsed/paper.md`):**
    > An example of the kappa statistic calculated may
    > be found in Figure 3. Notice that the percent
    > agreement is 0. 94 while the Kappa is 0. 85 — a con-
    > siderable reduction in the level of congruence.
  - **Anchor (Section: Confidence intervals for kappa, p. 281, `text`, `parsed/paper.md`):**
    > For the Figure 3 data, Kappa = . 85 with a 95% Con-
    > fidence Interval is calculated as follows:
    > 0. 85 - 1.96 x 0. 037 to 0. 85 + 1.96 x 0. 037, which cal-
    > culates to an interval of 0. 77748 to 0. 92252 which
    > rounds to a confidence interval of 0. 78 to 0. 92.
  - **Anchor (Figure 4 (Calculation of the kappa statistic), p. 282, `text`, `parsed/paper.md`):**
    > 108 08
    > 21 08
    > 222
    > 57
  - **Verification Command (`analysis`):** `uv run python meta_audit.py --check ticket1` (exit `0` — Verified Term 1 = 106.081081 vs printed 108.08; (108.08+21.08)/222 = 0.581802 vs printed .57; all rounding paths for kappa yield 0.86 (exact 0.862924, printed-input 0.860465, Pe=0.58 gives 0.857143) rather than .85; exact 95% CI = [0.7909, 0.9350] vs reported 0.78 to 0.92.)

### [MEDIUM] Prescribed standard error formula for Cohen's kappa is mathematically invalid / superseded (p. 281) (`tkt_3d9a72d29ee3`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `gemini-4-neon-high`

**Summary:** On p. 281, the paper instructs researchers that 'To obtain the standard error of kappa (SE_kappa) the following formula should be used: SE_kappa = sqrt(p(1-p) / (n(1-p_e)^2))'. This is Cohen's (1960) approximate formula, which treats expected chance agreement p_e as a fixed deterministic constant and was formally proven mathematically incorrect by Fleiss, Cohen, and Everitt (1969) using the multinomial delta method. Under skewed marginals (common in clinical screening), this formula severely inflates SE_kappa and confidence interval widths—and diverges to infinity as marginal prevalence approaches 0 or 1 under independence, whereas the true asymptotic SE remains 1/sqrt(n).

**Evidence Anchors:**
- **Location:** Section: Confidence intervals for kappa, p. 281 (`text`, file `parsed/paper.md`)
> To obtain the standard error of kappa (SEκ) the fol-
> lowing formula should be used:
> SE
> p
> p
> n
> pe
> κ =
> −
> −
> (
> )
> (
> )
> 1
> 1
> 2
- **Location:** Section: Confidence intervals for kappa, p. 281 (`text`, file `parsed/paper.md`)
> Thus, the standard error of kappa for the data in
> Figure 3, P = 0. 94, pe = 0. 57, and N = 222

**Math / Logic Trace:**

McHugh's formula SE_McHugh = sqrt(p_o(1 - p_o) / (n*(1 - p_e)^2)) treats p_e as a fixed constant so that Var(kappa_hat) = Var(p_o)/(1 - p_e)^2. In reality, p_e = sum_i p_{i.}*p_{.i} is a random function of sample marginals correlated with p_o. By Fleiss, Cohen, and Everitt (1969, Psychol Bull 72:323-327), the valid asymptotic variance is Var_FCE(kappa_hat) = (A + B - C) / (n*(1 - p_e)^2), where A = sum_i p_ii*(1 - (p_{i.} + p_{.i})*(1 - kappa))^2, B = (1 - kappa)^2 * sum_{i != j} p_ij*(p_{.i} + p_{j.})^2, and C = (kappa - p_e*(1 - kappa))^2. SymPy symbolic evaluation for a 2x2 table of independent raters (kappa = 0) with symmetric marginals (q, 1-q) proves Var_FCE = 1/n (constant for all q in (0,1)), whereas Var_McHugh = (1 - 2*q*(1-q)) / (2*n*q*(1-q)), so Var_McHugh / Var_FCE = (1 - 2*q*(1-q)) / (2*q*(1-q)) -> +infinity as q -> 0 or 1. Monte Carlo simulation (50,000 multinomial draws, n = 200) confirms: for independent 90/10 marginals (kappa = 0), SE_McHugh = 0.1509 vs SE_FCE = 0.0707 and empirical SD = 0.0701 (2.13x inflation); for skewed moderate agreement (cells [0.85, 0.05; 0.05, 0.05], kappa = 0.444), SE_McHugh = 0.1179 vs SE_FCE = 0.1041 and empirical SD = 0.1060 (1.13x inflation). On the specific Figure 3 table (high agreement kappa = 0.863), the numerical gap happens to be negligible (0.0369 vs 0.0367), but prescribing the refuted 1960 formula as the general standard in a biostatistics tutorial produces invalid SEs and CIs under skewed clinical prevalences.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
uv run python verify_kappa_audit.py --check se_formula
```
- **Observed Summary:** SymPy proved for 2x2 independent symmetric marginals (q, 1-q): Var_FCE = 1/n vs Var_McHugh = (1-2q(1-q))/(2nq(1-q)), diverging as q->0; 50k Monte Carlo at 90/10 (n=200) confirmed SE_McHugh = 0.1509 vs SE_FCE = 0.0707 and empirical SD = 0.0701 (2.13x inflation).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-neon-high):** `NEW` → `PROPOSED`
  - **Rationale:** On p. 281, the paper instructs researchers that 'To obtain the standard error of kappa (SE_kappa) the following formula should be used: SE_kappa = sqrt(p(1-p) / (n(1-p_e)^2))'. This is Cohen's (1960) approximate formula, which treats expected chance agreement p_e as a fixed deterministic constant and was formally proven mathematically incorrect by Fleiss, Cohen, and Everitt (1969) using the multinomial delta method. Under skewed marginals (common in clinical screening), this formula severely inflates SE_kappa and confidence interval widths—and diverges to infinity as marginal prevalence approaches 0 or 1 under independence, whereas the true asymptotic SE remains 1/sqrt(n).
  - **Anchor (Section: Confidence intervals for kappa, p. 281, `text`, `parsed/paper.md`):**
    > To obtain the standard error of kappa (SEκ) the fol-
    > lowing formula should be used:
    > SE
    > p
    > p
    > n
    > pe
    > κ =
    > −
    > −
    > (
    > )
    > (
    > )
    > 1
    > 1
    > 2
  - **Anchor (Section: Confidence intervals for kappa, p. 281, `text`, `parsed/paper.md`):**
    > Thus, the standard error of kappa for the data in
    > Figure 3, P = 0. 94, pe = 0. 57, and N = 222
  - **Verification Command (`analysis`):** `uv run python verify_kappa_audit.py --check se_formula` (exit `0` — SymPy proved for 2x2 independent symmetric marginals (q, 1-q): Var_FCE = 1/n vs Var_McHugh = (1-2q(1-q))/(2nq(1-q)), diverging as q->0; 50k Monte Carlo at 90/10 (n=200) confirmed SE_McHugh = 0.1509 vs SE_FCE = 0.0707 and empirical SD = 0.0701 (2.13x inflation).)
- **R2 — `meta_reviewer` (gemini-4-neon-high):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified from first principles in SymPy by computing the exact multinomial delta-method variance grad(kappa)^T * Sigma * grad(kappa) directly from cell probabilities (p11, p12, p21, p22) without relying on the pre-coded Fleiss-Cohen-Everitt (1969) expression. The first-principles Jacobian derivation matches Fleiss-Cohen-Everitt (1969) to machine precision (<1e-12) and proves that for independent 2x2 raters with symmetric marginals (q, 1-q), the true asymptotic variance is identically 1/n, whereas McHugh's prescribed Cohen (1960) formula gives (1 - 2q(1-q)) / (2nq(1-q)), which diverges to +infinity as q -> 0 or 1 (inflating SE by 2.13x at 90/10 marginals and 3.09x at 95/5 marginals). Full-text inspection of p. 281 confirms McHugh prescribes this superseded formula unqualifiedly ('the following formula should be used') without noting it is an approximation, without citing Fleiss, Cohen, and Everitt (1969) (in which Cohen himself retracted the 1960 formula 43 years earlier), and without warning about its severe failure under the skewed clinical prevalences discussed on the very same page.
  - **Anchor (Section: Confidence intervals for kappa, p. 281, `text`, `parsed/paper.md`):**
    > To obtain the standard error of kappa (SEκ) the fol-
    > lowing formula should be used:
    > SE
    > p
    > p
    > n
    > pe
    > κ =
    > −
    > −
    > (
    > )
    > (
    > )
    > 1
    > 1
    > 2
  - **Verification Command (`analysis`):** `uv run python meta_audit.py --check ticket3` (exit `0` — First-principles SymPy multinomial delta method proves Var_delta = 1/n for 2x2 independent symmetric marginals (q, 1-q), while McHugh/Cohen(1960) gives (-q^2 + q - 1/2)/(n*q*(q-1)), inflating SE by 2.13x at 90/10 and 3.09x at 95/5.)

### [MEDIUM] Misattribution of Landis & Koch (1977) kappa interpretation thresholds to Jacob Cohen (1960) (Abstract p. 276 & p. 279) (`tkt_a30186943ea6`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `gemini-4-neon-high`

**Summary:** Claim C1 and the paper's motivating critique target 'Cohen's suggested interpretation' of kappa—specifically attributing the six-band qualitative scale (<=0 no agreement, 0.01-0.20 none to slight, 0.21-0.40 fair, 0.41-0.60 moderate, 0.61-0.80 substantial, 0.81-1.00 almost perfect) to Jacob Cohen. Jacob Cohen (1960, Ref. 5) never proposed these thresholds or verbal labels; they were introduced 17 years later by Landis and Koch (1977, Biometrics 33:159-174, Table 1), who explicitly noted their divisions were arbitrary and who are omitted entirely from McHugh's references.

**Evidence Anchors:**
- **Location:** Abstract, p. 276 (`text`, file `parsed/paper.md`)
> Cohen’s suggested interpretation may be too lenient for health
> related studies because it implies that a score as low as 0.41 might be acceptable.
- **Location:** Section: Cohen's kappa, p. 279 (`text`, file `parsed/paper.md`)
> Cohen suggested the Kappa result be interpreted as
> follows: values ≤ 0 as indicating no agreement and
> 0. 01–0. 20 as none to slight, 0. 21–0. 40 as fair, 0. 41–
> 0. 60 as moderate, 0. 61–0. 80 as substantial, and 0. 81–
> 1.00 as almost perfect agreement.

**Math / Logic Trace:**

Jacob Cohen's foundational paper 'A coefficient of agreement for nominal scales' (Educ Psychol Meas 1960;20:37-46, cited as Ref. 5) derives the kappa statistic, its upper bound, and approximate standard error/significance tests, but does not propose any qualitative verbal interpretation table (slight/fair/moderate/substantial/almost perfect). The exact numerical bands and verbal labels quoted on p. 279 (<0.00 Poor, 0.00-0.20 Slight, 0.21-0.40 Fair, 0.41-0.60 Moderate, 0.61-0.80 Substantial, 0.81-1.00 Almost Perfect) originate from J. R. Landis & G. G. Koch (1977), 'The measurement of observer agreement for categorical data' (Biometrics 33(1):159-174, Table 1), which is absent from McHugh's reference list (Refs. 1-12). Critiquing Cohen (1960) for leniency based on thresholds actually authored by Landis and Koch (1977) misattributes the source of the benchmark central to Claim C1.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-neon-high):** `NEW` → `PROPOSED`
  - **Rationale:** Claim C1 and the paper's motivating critique target 'Cohen's suggested interpretation' of kappa—specifically attributing the six-band qualitative scale (<=0 no agreement, 0.01-0.20 none to slight, 0.21-0.40 fair, 0.41-0.60 moderate, 0.61-0.80 substantial, 0.81-1.00 almost perfect) to Jacob Cohen. Jacob Cohen (1960, Ref. 5) never proposed these thresholds or verbal labels; they were introduced 17 years later by Landis and Koch (1977, Biometrics 33:159-174, Table 1), who explicitly noted their divisions were arbitrary and who are omitted entirely from McHugh's references.
  - **Anchor (Abstract, p. 276, `text`, `parsed/paper.md`):**
    > Cohen’s suggested interpretation may be too lenient for health
    > related studies because it implies that a score as low as 0.41 might be acceptable.
  - **Anchor (Section: Cohen's kappa, p. 279, `text`, `parsed/paper.md`):**
    > Cohen suggested the Kappa result be interpreted as
    > follows: values ≤ 0 as indicating no agreement and
    > 0. 01–0. 20 as none to slight, 0. 21–0. 40 as fair, 0. 41–
    > 0. 60 as moderate, 0. 61–0. 80 as substantial, and 0. 81–
    > 1.00 as almost perfect agreement.
- **R2 — `meta_reviewer` (gemini-4-neon-high):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against the full text, reference list (Refs. 1–12, p. 282), and bibliographic record. Both the Abstract (p. 276) and Section 'Cohen's kappa' (p. 279) explicitly attribute the six-band verbal interpretation scale (<=0 no agreement, 0.01–0.20 none to slight, 0.21–0.40 fair, 0.41–0.60 moderate, 0.61–0.80 substantial, 0.81–1.00 almost perfect) to Jacob Cohen, and the only Cohen publication cited is Cohen (1960, Educ Psychol Meas 20:37–46, Ref. 5). Cohen (1960) never proposed qualitative threshold bands; those bands and labels originate from Landis and Koch (1977, Biometrics 33:159–174, Table 1), who explicitly cautioned that their divisions were arbitrary and who are omitted entirely from McHugh's references. Because Claim C1's motivating critique targets 'Cohen's suggested interpretation' as overly lenient, this is a substantive, unmitigated misattribution.
  - **Anchor (Abstract, p. 276, `text`, `parsed/paper.md`):**
    > Cohen’s suggested interpretation may be too lenient for health
    > related studies because it implies that a score as low as 0.41 might be acceptable.
  - **Anchor (Section: Cohen's kappa, p. 279, `text`, `parsed/paper.md`):**
    > Cohen suggested the Kappa result be interpreted as
    > follows: values ≤ 0 as indicating no agreement and
    > 0. 01–0. 20 as none to slight, 0. 21–0. 40 as fair, 0. 41–
    > 0. 60 as moderate, 0. 61–0. 80 as substantial, and 0. 81–
    > 1.00 as almost perfect agreement.
  - **Anchor (References, p. 282, `text`, `parsed/paper.md`):**
    > 5. Cohen J. A coefficient of agreement for nominal scales.
    > Educ Psychol Meas 1960;20:37-46.

### [MEDIUM] False claim that percent agreement is 'not an estimate' with 'little need for confidence intervals', directly contradicting the paper's own SE_kappa formula (pp. 281–282) (`tkt_c302deaa614b`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `meta_reviewer` / `gemini-4-neon-high`

**Summary:** On p. 281, the paper asserts that 'The percent agreement statistic is a direct measure and not an estimate. There is therefore little need for confidence intervals', contrasting it with Cohen's kappa on the same sample. This claim is statistically false—sample percent agreement p_hat_o = X/n is a binomial estimator of population agreement with sampling variance p_o(1 - p_o)/n—and directly contradicts McHugh's own SE_kappa formula nine lines later on the same page, which is algebraically SE(p_hat_o) / (1 - p_e) and thus derives 100% of kappa's variance from the sampling variance of percent agreement. Combined with Claim C5 (p. 282) advising researchers with well-trained raters to rely on percent agreement, discouraging confidence intervals conceals substantial sampling uncertainty in typical clinical reliability samples (e.g., 80% agreement yields a 95% exact binomial CI of [44.4%, 97.5%] at n=10 as in Table 1, and [61.4%, 92.3%] at the paper's n=30 minimum heuristic).

**Evidence Anchors:**
- **Location:** Section: Confidence intervals for kappa, p. 281 (`text`, file `parsed/paper.md`)
> The percent agree-
> ment statistic is a direct measure and not an esti-
> mate. There is therefore little need for confidence
> intervals. The kappa is, however, an estimate of in-
> terrater reliability and confidence intervals are
> therefore of more interest.
- **Location:** Section: Confidence intervals for kappa, p. 281 (`text`, file `parsed/paper.md`)
> To obtain the standard error of kappa (SEκ) the fol-
> lowing formula should be used:
> SE
> p
> p
> n
> pe
> κ =
> −
> −
> (
> )
> (
> )
> 1
> 1
> 2
- **Location:** Section: Conclusions, p. 282 (`text`, file `parsed/paper.md`)
> if raters are well trained and little guessing
> is likely to exist, the researcher may safely rely on
> percent agreement to determine interrater relia-
> bility.

**Math / Logic Trace:**

1) Sampling distribution of percent agreement: For n independent items evaluated by two raters, observed percent agreement p_hat_o = (1/n) * sum_{i=1}^n I(Y_{i1} = Y_{i2}) is an unbiased binomial estimator of the population agreement probability p_o, with sampling variance Var(p_hat_o) = p_o(1 - p_o)/n and standard error SE(p_hat_o) = sqrt(p_o(1 - p_o)/n). Treating p_hat_o as a non-random 'direct measure' while treating kappa_hat on the same n items as a random sample estimate requiring CIs is internally inconsistent: if the n items were treated as a complete finite population without sampling error, kappa would also have zero sampling variance. 2) Direct algebraic self-contradiction on p. 281: McHugh's prescribed SE_kappa formula, sqrt(p(1-p) / (n*(1-p_e)^2)), satisfies Var_kappa_McHugh == Var(p_hat_o) / (1 - p_e)^2 identically (verified symbolically in SymPy). Thus 100% of the variance in her SE_kappa formula comes from treating percent agreement p_hat_o as a random binomial estimator; if p_hat_o were 'not an estimate' (Var(p_hat_o) = 0), her own SE_kappa would be identically zero. 3) Practical magnitude of omitted uncertainty: Using scipy.stats.binomtest, the paper's 80% acceptability threshold has wide 95% CIs at small and moderate sample sizes—for Table 1 (8/10 = 80%), SE = 0.1265, exact Clopper-Pearson 95% CI = [0.4439, 0.9748] (Wilson [0.4902, 0.9433]); for McHugh's p. 281 minimum heuristic (24/30 = 80%), SE = 0.0730, exact 95% CI = [0.6143, 0.9229] (Wilson [0.6269, 0.9049]); even for Figure 3 (209/222 = 94.14%), SE = 0.0158, exact 95% CI = [0.9019, 0.9685].

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
uv run python meta_audit.py --check pct_ci
```
- **Observed Summary:** SymPy proved Var_kappa_McHugh == Var(p_o)/(1-p_e)^2 identically; scipy.stats.binomtest confirmed 80% agreement has exact 95% CI [0.4439, 0.9748] at n=10 (Table 1) and [0.6143, 0.9229] at n=30 (p. 281 heuristic), and 209/222 (Fig. 3) has 95% CI [0.9019, 0.9685].

**Deliberation Transcript (R1–R4):**
- **R2 — `meta_reviewer` (gemini-4-neon-high):** `NEW` → `PROPOSED_BY_META`
  - **Rationale:** On p. 281, the paper asserts that 'The percent agreement statistic is a direct measure and not an estimate. There is therefore little need for confidence intervals', contrasting it with Cohen's kappa on the same sample. This claim is statistically false—sample percent agreement p_hat_o = X/n is a binomial estimator of population agreement with sampling variance p_o(1 - p_o)/n—and directly contradicts McHugh's own SE_kappa formula nine lines later on the same page, which is algebraically SE(p_hat_o) / (1 - p_e) and thus derives 100% of kappa's variance from the sampling variance of percent agreement. Combined with Claim C5 (p. 282) advising researchers with well-trained raters to rely on percent agreement, discouraging confidence intervals conceals substantial sampling uncertainty in typical clinical reliability samples (e.g., 80% agreement yields a 95% exact binomial CI of [44.4%, 97.5%] at n=10 as in Table 1, and [61.4%, 92.3%] at the paper's n=30 minimum heuristic).
  - **Anchor (Section: Confidence intervals for kappa, p. 281, `text`, `parsed/paper.md`):**
    > The percent agree-
    > ment statistic is a direct measure and not an esti-
    > mate. There is therefore little need for confidence
    > intervals. The kappa is, however, an estimate of in-
    > terrater reliability and confidence intervals are
    > therefore of more interest.
  - **Anchor (Section: Confidence intervals for kappa, p. 281, `text`, `parsed/paper.md`):**
    > To obtain the standard error of kappa (SEκ) the fol-
    > lowing formula should be used:
    > SE
    > p
    > p
    > n
    > pe
    > κ =
    > −
    > −
    > (
    > )
    > (
    > )
    > 1
    > 1
    > 2
  - **Anchor (Section: Conclusions, p. 282, `text`, `parsed/paper.md`):**
    > if raters are well trained and little guessing
    > is likely to exist, the researcher may safely rely on
    > percent agreement to determine interrater relia-
    > bility.
  - **Verification Command (`analysis`):** `uv run python meta_audit.py --check pct_ci` (exit `0` — SymPy proved Var_kappa_McHugh == Var(p_o)/(1-p_e)^2 identically; scipy.stats.binomtest confirmed 80% agreement has exact 95% CI [0.4439, 0.9748] at n=10 (Table 1) and [0.6143, 0.9229] at n=30 (p. 281 heuristic), and 209/222 (Fig. 3) has 95% CI [0.9019, 0.9685].)
- **R3 — `reviewer` (gemini-4-neon-high):** `PROPOSED_BY_META` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed via independent inspection of both parsed/paper.md and the typeset equations in raw/paper.pdf (p. 6 / journal p. 281), as well as independent symbolic (SymPy) and numerical (scipy.stats.binomtest) verification. On p. 281, McHugh explicitly asserts that 'The percent agreement statistic is a direct measure and not an estimate. There is therefore little need for confidence intervals,' contrasting it with Cohen's kappa on the same sample. This statement is statistically false and directly self-contradictory: (1) Observed percent agreement p_hat_o = X/n is a binomial sample estimator of population agreement p_o with sampling variance p_o(1 - p_o)/n and standard error SE(p_hat_o) = sqrt(p_o(1 - p_o)/n); treating n items as a finite population without sampling error would equally imply zero sampling variance for kappa. (2) Nine lines later on p. 281, the paper prescribes SE_kappa = sqrt(p(1 - p) / (n * (1 - p_e)^2)), where p is literally raw percent agreement (substituted as P = 0.94 from Figure 3). Symbolically, Var_kappa_McHugh == Var(p_hat_o) / (1 - p_e)^2 and SE_kappa_McHugh == SE(p_hat_o) / (1 - p_e) identically (for 0 < p_e < 1), so 100% of the variance in McHugh's own SE_kappa formula derives from treating percent agreement as a random binomial estimator; numerically on Figure 3 (P = 0.94, p_e = 0.57, n = 222), SE(p_hat_o) = 0.015939 and SE(p_hat_o)/(1 - 0.57) = 0.037068, reproducing the paper's 0.037. (3) Combined with Claim C5 (p. 282) advising researchers with well-trained raters to rely on percent agreement, advising against CIs conceals wide sampling uncertainty at the sample sizes discussed in the paper: at 80% observed agreement, exact Clopper-Pearson 95% CIs are [28.4%, 99.5%] for n = 5 (p. 281 small-sample example), [44.4%, 97.5%] for n = 10 (Table 1), and [61.4%, 92.3%] for n = 30 (p. 281 minimum heuristic), and [90.2%, 96.9%] for 209/222 = 94.14% (Figure 3).
  - **Anchor (Section: Confidence intervals for kappa, p. 281 (PDF p. 6), `text`, `parsed/paper.md`):**
    > The percent agree-
    > ment statistic is a direct measure and not an esti-
    > mate. There is therefore little need for confidence
    > intervals. The kappa is, however, an estimate of in-
    > terrater reliability and confidence intervals are
    > therefore of more interest.
  - **Anchor (Section: Confidence intervals for kappa, p. 281 (PDF p. 6), `text`, `parsed/paper.md`):**
    > To obtain the standard error of kappa (SEκ) the fol-
    > lowing formula should be used:
    > SE
    > p
    > p
    > n
    > pe
    > κ =
    > −
    > −
    > (
    > )
    > (
    > )
    > 1
    > 1
    > 2
    > Thus, the standard error of kappa for the data in
    > Figure 3, P = 0. 94, pe = 0. 57, and N = 222
  - **Anchor (Section: Confidence intervals for kappa, p. 281 (PDF p. 6), `text`, `parsed/paper.md`):**
    > While the kappa can be calculated
    > for fairly small sample sizes (e. g. 5), the CI for such
    > studies is likely to be quite wide resulting in “no
    > agreement” being within the CI. As a general heu-
    > ristic, sample sizes should not consist of less than
    > 30 comparisons.
  - **Anchor (Section: Conclusions, p. 282 (PDF p. 7), `text`, `parsed/paper.md`):**
    > if raters are well trained and little guessing
    > is likely to exist, the researcher may safely rely on
    > percent agreement to determine interrater relia-
    > bility.
  - **Verification Command (`analysis`):** `uv run python r3_verify_pct_ci.py` (exit `0` — SymPy proved Var_kappa_McHugh == Var(p_hat_o)/(1 - pe)^2 and SE_kappa_McHugh == SE(p_hat_o)/(1 - pe) identically (vanishing when Var(p_hat_o)=0); for Fig. 3 inputs (P=0.94, pe=0.57, n=222), SE(p_hat_o)=0.015939 and SE(p_hat_o)/(1-pe)=0.037068 matching paper's 0.037; scipy.stats.binomtest confirmed exact 95% CIs at 80% agreement of [0.2836, 0.9949] (n=5), [0.4439, 0.9748] (n=10, Table 1), [0.6143, 0.9229] (n=30 heuristic), and [0.9019, 0.9685] for 209/222 (Fig. 3).)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
