# Audit Report: GPTs are GPTs: An Early Look at the Labor Market Impact Potential of Large Language Models

## Executive Summary

- **Paper ID:** `arxiv_2303_10130_ca0779ceaf`
- **Status:** `in_review`
- **Authors:** Tyna Eloundou, Sam Manning, Pamela Mishkin, Daniel Rock
- **Year:** 2023
- **Venue:** Science
- **Discipline:** Social Sciences
- **DOI:** `10.1126/science.adj0998`
- **arXiv ID:** `2303.10130`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** No causal identification; descriptive task-exposure measurement from human and GPT-4 annotations aggregated from O*NET DWAs/tasks to occupations (alpha=E1, beta=E1+0.5*E2, zeta=E1+E2), with descriptive OLS regressions on O*NET skills and on prior occupational exposure measures
- **Generated At:** 2026-12-17 22:30:46 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 5 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 3 |
| Total Tickets | 8 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | medium: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Introduction; Results - Summary Statistics and Wages and Employment] (Tables: table_3, table_2): Around 80% of U.S. workers are in occupations with at least 10% of tasks exposed under the preferred beta measure, and approximately 19% are in occupations with at least 50% of tasks exposed.
  > Based on the $\beta$ values, we estimate that 80% of workers belong to an occupation with at least 10% of its tasks exposed to LLMs, while 19% of workers are in an occupation where over half of its tasks are labeled as exposed.
- **`C2`** [Abstract; Methods - Exposure (alpha/beta/zeta definitions); Results - Summary Statistics; Discussion - GPTs as a General-Purpose Technology] (Tables: table_3): Direct LLM exposure covers about 15% of tasks, but incorporating LLM-powered software and tooling raises the exposed share to between 47% and 56% of all tasks, so complementary software more than doubles measured exposure.
  > about 15% of all worker tasks in the US could be completed significantly faster at the same level of quality. When incorporating software and tooling built on top of LLMs, this share increases to between 47 and 56% of all tasks.
- **`C3`** [Abstract; Introduction; Results - Wages and Employment, Barriers to Entry, and Typical Education Needed for Entry] (Tables: table_7, table_10, table_13): Exposure is higher for higher-wage and higher-preparation occupations: it rises from Job Zone 1 to Job Zone 4 and is flat or lower in Job Zone 5, with broadly similar education and on-the-job-training gradients.
  > The projected effects span all wage levels, with higher-income jobs potentially facing greater exposure to LLM capabilities and LLM-powered software.
- **`C4`** [Introduction; Table 6 (duplicated as Table 9)] (Tables: table_6, table_9): In occupation-level regressions on O*NET skill importance, programming and writing skills are positively associated with LLM exposure, while science and critical-thinking skills are negatively associated with exposure.
  > When regressing exposure measures on skillsets using O*NET's skill rubric, we discover that roles heavily reliant on science and critical thinking skills show a negative correlation with exposure, while programming and writing skills are positively associated with LLM exposure.
- **`C5`** [Introduction; Validation of Measures - Comparison to Earlier Efforts] (Tables: table_11, table_12): The new LLM exposure measures are generally positively associated with prior software, suitability-for-machine-learning, and routine-cognitive measures (and negatively with routine-manual/robot measures), and prior measures plus wages leave 28-40% of variance unexplained.
  > In all regressions, the $R^2$ ranges between 60.7% (column 3) and 72.8% (column 5). This suggests that our measure, which explicitly focuses on LLM capabilities, has between 28 and 40% unexplained variance compared to other measurements.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_9a41005a8489` | `table_math` | `MEDIUM` | table:table_2 | expected 100% | 704.90% | Percentage column 'Agreement' in table_2 sums to 704.90% instead of 100% (tolerance ±0.45%). (`Column 'Agreement' percentages (9 rows)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 5)

### [HIGH] Skills regression table breaks the exact link between its three exposure measures in the first four rows (`tkt_198cc4d9dfee`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper defines the middle exposure score as the average of the lower-bound and upper-bound scores, so in a regression on the same skills and occupations the middle column must equal the average of the other two columns. Eight rows satisfy this to rounding, but the constant and the next three skills are off by 0.07 to 0.57, and reading comprehension changes sign. The printed upper-bound values for those rows match, in order, the values implied for the following rows, which points to a one-row shift in that column rather than to a different model. The skills named in the headline claim (programming, writing, science and critical thinking) do satisfy the link, so that directional claim survives, but the upper-bound column for the affected rows cannot be trusted as printed.

**Evidence Anchors:**
- **Location:** Methods and Data Collection - Exposure, definitions of the three exposure measures (`text`, file `parsed/paper.md`)
> $\beta$, which is the sum of E1 and 0.5*E2
- **Location:** Methods and Data Collection - Exposure, definitions of the three exposure measures (`text`, file `parsed/paper.md`)
> and (iii) $\zeta$, the sum of E1 and E2
- **Location:** Skills regression table caption (`table`, file `parsed/paper.md`)
> Task ratings within each occupation for exposure have equal weight.
- **Location:** Skills regression table, Constant row (alpha, beta, zeta columns) (`table`, file `parsed/paper.md`)
> | Constant | 0.082*** | -0.112*** | 0.300*** |
- **Location:** Skills regression table, Active Listening row (`table`, file `parsed/paper.md`)
> | Active Listening | 0.128** | 0.214*** | 0.449*** |
- **Location:** Skills regression table, Mathematics row (`table`, file `parsed/paper.md`)
> | Mathematics | -0.127*** | 0.161*** | 0.787*** |
- **Location:** Skills regression table, Reading Comprehension row (`table`, file `parsed/paper.md`)
> | Reading Comprehension | 0.153*** | 0.470*** | -0.346*** |
- **Location:** Skills regression table, Science row (`table`, file `parsed/paper.md`)
> | Science | -0.114*** | -0.230*** | -0.346*** |
- **Location:** Skills regression table, Programming row (a matching control row) (`table`, file `parsed/paper.md`)
> | Programming | 0.637*** | 0.623*** | 0.609*** |

**Math / Logic Trace:**

Definitions: alpha = E1, beta = E1 + 0.5*E2, zeta = E1 + E2, so beta = (alpha + zeta)/2 for every occupation. The three columns are regressions of alpha, beta and zeta on the same skill regressors with the same (equal) task weights, and OLS coefficients are linear in the dependent variable, so coef(beta) must equal (coef(alpha) + coef(zeta))/2 row by row, up to rounding of about 0.001. Recomputation: Constant predicted beta 0.191 vs printed -0.112 (diff -0.303); Active Listening 0.288 vs 0.214 (-0.074); Mathematics 0.330 vs 0.161 (-0.169); Reading Comprehension -0.096 vs 0.470 (+0.567). The other eight rows (Science through Programming) match within 0.001. Implied zeta = 2*beta - alpha for the first five rows is -0.306, 0.300, 0.449, 0.787, -0.346, while the printed zeta column reads 0.300, 0.449, 0.787, -0.346, -0.346: each printed value equals the implied value for the next row, and Science's -0.346 is duplicated. This is the signature of a one-row shift in the zeta column for the top rows, not of sampling variation (which cannot break an exact algebraic identity). Under the printed alpha and beta columns, reading comprehension's zeta coefficient should be about +0.787, not the printed -0.346, and the constant's zeta should be about -0.306, not +0.300.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper defines the middle exposure score as the average of the lower-bound and upper-bound scores, so in a regression on the same skills and occupations the middle column must equal the average of the other two columns. Eight rows satisfy this to rounding, but the constant and the next three skills are off by 0.07 to 0.57, and reading comprehension changes sign. The printed upper-bound values for those rows match, in order, the values implied for the following rows, which points to a one-row shift in that column rather than to a different model. The skills named in the headline claim (programming, writing, science and critical thinking) do satisfy the link, so that directional claim survives, but the upper-bound column for the affected rows cannot be trusted as printed.
  - **Anchor (Methods and Data Collection - Exposure, definitions of the three exposure measures, `text`, `parsed/paper.md`):**
    > $\beta$, which is the sum of E1 and 0.5*E2
  - **Anchor (Methods and Data Collection - Exposure, definitions of the three exposure measures, `text`, `parsed/paper.md`):**
    > and (iii) $\zeta$, the sum of E1 and E2
  - **Anchor (Skills regression table caption, `table`, `parsed/paper.md`):**
    > Task ratings within each occupation for exposure have equal weight.
  - **Anchor (Skills regression table, Constant row (alpha, beta, zeta columns), `table`, `parsed/paper.md`):**
    > | Constant | 0.082*** | -0.112*** | 0.300*** |
  - **Anchor (Skills regression table, Active Listening row, `table`, `parsed/paper.md`):**
    > | Active Listening | 0.128** | 0.214*** | 0.449*** |
  - **Anchor (Skills regression table, Mathematics row, `table`, `parsed/paper.md`):**
    > | Mathematics | -0.127*** | 0.161*** | 0.787*** |
  - **Anchor (Skills regression table, Reading Comprehension row, `table`, `parsed/paper.md`):**
    > | Reading Comprehension | 0.153*** | 0.470*** | -0.346*** |
  - **Anchor (Skills regression table, Science row, `table`, `parsed/paper.md`):**
    > | Science | -0.114*** | -0.230*** | -0.346*** |
  - **Anchor (Skills regression table, Programming row (a matching control row), `table`, `parsed/paper.md`):**
    > | Programming | 0.637*** | 0.623*** | 0.609*** |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Upheld after independent recomputation and a full-text check for a defence. The definitions alpha=E1, beta=E1+0.5*E2 and zeta=E1+E2 imply beta=(alpha+zeta)/2 for every occupation, and Table 6 states equal task weights for the same skill regressors in all three columns. No footnote, appendix text, Discussion or Limitations passage states a different sample or different weighting for zeta. Recomputed predicted beta is 0.191 vs printed -0.112 for the Constant, 0.288 vs 0.214 for Active Listening, 0.330 vs 0.161 for Mathematics and -0.096 vs 0.470 for Reading Comprehension, while Science through Programming match within 0.001. Implied zeta (=2*beta-alpha) for the first five rows is -0.306, 0.300, 0.449, 0.787, -0.346, whereas the printed zeta column reads 0.300, 0.449, 0.787, -0.346, -0.346: a one-row shift with Science duplicated. The commented-out duplicate Table 9 repeats the identical numbers and is not a correction. The beta coefficients behind the headline C4 skills (programming, writing, science, critical thinking) survive, but the printed zeta values for the Constant, Active Listening, Mathematics and Reading Comprehension cannot be correct as printed.
  - **Anchor (Methods and Data Collection - Exposure, definitions of the three exposure measures, `text`, `parsed/paper.md`):**
    > $\beta$, which is the sum of E1 and 0.5*E2
  - **Anchor (Methods and Data Collection - Exposure, definitions of the three exposure measures, `text`, `parsed/paper.md`):**
    > and (iii) $\zeta$, the sum of E1 and E2
  - **Anchor (Skills regression table caption, `table`, `parsed/paper.md`):**
    > Task ratings within each occupation for exposure have equal weight.
  - **Anchor (Skills regression table, Constant row (alpha, beta, zeta columns), `table`, `parsed/paper.md`):**
    > | Constant | 0.082*** | -0.112*** | 0.300*** |
  - **Anchor (Skills regression table, Active Listening row, `table`, `parsed/paper.md`):**
    > | Active Listening | 0.128** | 0.214*** | 0.449*** |
  - **Anchor (Skills regression table, Mathematics row, `table`, `parsed/paper.md`):**
    > | Mathematics | -0.127*** | 0.161*** | 0.787*** |
  - **Anchor (Skills regression table, Reading Comprehension row, `table`, `parsed/paper.md`):**
    > | Reading Comprehension | 0.153*** | 0.470*** | -0.346*** |
  - **Anchor (Skills regression table, Science row, `table`, `parsed/paper.md`):**
    > | Science | -0.114*** | -0.230*** | -0.346*** |
  - **Anchor (Skills regression table, Programming row (a matching control row), `table`, `parsed/paper.md`):**
    > | Programming | 0.637*** | 0.623*** | 0.609*** |

### [MEDIUM] It's not clear whether a small job counts the same as a job with millions of workers (`tkt_8e6fcc300a56`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Job Zone, on-the-job training, and typical-education tables put total worker counts next to average exposure for each group, but they never say how jobs in a group are averaged together: counting each job once, or counting each worker once. The training table caption only says how tasks are weighted inside a single job, and the education table caption does not say even that. The text meanwhile talks about workers and individuals (for example, people with a degree being more exposed, and a median worker's pay), which sounds like counting each worker once. That cannot be what all the tables do: the training and education tables cover the same 199.5 million workers, yet counting each worker once gives different overall averages from the two tables, by more than rounding can explain. So a reader cannot tell whether a tiny occupation counts the same as one with millions of workers, and the tables as written support a claim about jobs in general, not the worker-level wording in the text. The rise from the lowest-education group to degree groups is still large in the published job-level figures, so this does not by itself overturn the direction of the pattern.

**Evidence Anchors:**
- **Location:** On-the-job training table caption (`table`, file `parsed/paper.md`)
> Task weights are equal within an occupation and sum to one.
- **Location:** Typical-education table caption (`table`, file `parsed/paper.md`)
> Mean exposure scores for occupations, grouped by typical education needed for entry into the occupation.
- **Location:** Results - Typical Education Needed for Entry (`text`, file `parsed/paper.md`)
> individuals holding Bachelor's, Master's, and professional degrees are more exposed to LLMs and LLM-powered software than those without formal educational credentials
- **Location:** Results - Typical Education Needed for Entry (`text`, file `parsed/paper.md`)
> There are 3,504,000 workers for whom we lack data on education and on-the-job training requirements, and they are therefore excluded from the summary tables.

**Math / Logic Trace:**

Step 1, same workers: training-table worker totals sum to 90776+3066+3063+66234+31285+5070 = 199494 (000s); education-table totals sum to 36187+67033+9636+2898+3537+71698+3216+5290 = 199495 (000s). The text says the same 3,504,000 workers lacking education/training data are excluded from the summary tables, and the Job Zone total is 202997 (000s), i.e. about 3502-3503 (000s) more, matching that exclusion up to rounding to the nearest thousand. Step 2, worker-counted averages must agree: if every group figure counted each worker once and used the same job scores, the overall average reconstructed from either partition of the same workers would be identical. Each published group figure is rounded to two decimals, so each reconstructed average can be off by at most 0.005, and the two reconstructions can differ by at most 0.010 from rounding alone (worker-total rounding to the nearest thousand and the 1000-worker total gap change an average bounded in [0,1] by far less). Step 3, they do not agree: human middle measure (beta in the paper) reconstructs as 0.3045 from the training table versus 0.2929 from the education table, a difference of 0.0116; human high measure (zeta) reconstructs as 0.4597 versus 0.4412, a difference of 0.0186. Both exceed 0.010, the beta differences for the model scores (0.0123 middle, 0.0134 high, computed in audit checks) also exceed it. Conclusion: the published group figures cannot all be worker-counted averages of the same scores; at least one table uses a different averaging rule (for example counting each occupation once) or a different within-job task weighting, and no caption states the across-occupation rule (the education caption does not even state the within-occupation task weighting stated for the other two tables). Step 4, consequence: worker/individual wording in the text is not established by the tables as captioned. The job-level contrasts themselves are large (for example human middle measure 0.10 for no formal credential versus 0.47 for a bachelor's degree), so the direction across occupations is not overturned on the published numbers alone. Hence major (evidence for the worker-level claim is weakened/distorted) rather than critical.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Job Zone, on-the-job training, and typical-education tables put total worker counts next to average exposure for each group, but they never say how jobs in a group are averaged together: counting each job once, or counting each worker once. The training table caption only says how tasks are weighted inside a single job, and the education table caption does not say even that. The text meanwhile talks about workers and individuals (for example, people with a degree being more exposed, and a median worker's pay), which sounds like counting each worker once. That cannot be what all the tables do: the training and education tables cover the same 199.5 million workers, yet counting each worker once gives different overall averages from the two tables, by more than rounding can explain. So a reader cannot tell whether a tiny occupation counts the same as one with millions of workers, and the tables as written support a claim about jobs in general, not the worker-level wording in the text. The rise from the lowest-education group to degree groups is still large in the published job-level figures, so this does not by itself overturn the direction of the pattern.
  - **Anchor (On-the-job training table caption, `table`, `parsed/paper.md`):**
    > Task weights are equal within an occupation and sum to one.
  - **Anchor (Typical-education table caption, `table`, `parsed/paper.md`):**
    > Mean exposure scores for occupations, grouped by typical education needed for entry into the occupation.
  - **Anchor (Results - Typical Education Needed for Entry, `text`, `parsed/paper.md`):**
    > individuals holding Bachelor's, Master's, and professional degrees are more exposed to LLMs and LLM-powered software than those without formal educational credentials
  - **Anchor (Results - Typical Education Needed for Entry, `text`, `parsed/paper.md`):**
    > There are 3,504,000 workers for whom we lack data on education and on-the-job training requirements, and they are therefore excluded from the summary tables.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed and searched the full text, captions, footnotes, Discussion, Limitations and appendix; no valid defense found. Same workers: training-table totals sum to 199494 (000s) and education-table totals to 199495 (000s), the text says the same 3,504,000 workers lacking education/training data are excluded from the summary tables, and the Job Zone total is 202997 (000s), about 3502 (000s) more, matching that exclusion up to rounding to the nearest thousand. If both tables' group scores counted each worker once using the same occupation scores, both reconstructions of the overall average would agree within two-decimal rounding: each reconstruction is off by at most 0.005, so the two can differ by at most 0.010 (worker-total rounding and the 1000-worker total gap are negligible for scores in [0,1]). They do not agree for the preferred beta measure or the zeta upper bound: human beta reconstructs as 0.3045 from training vs 0.2929 from education (difference 0.0116) and human zeta as 0.4597 vs 0.4412 (difference 0.0186); model beta and zeta differences (0.0123 and 0.0134) also exceed 0.010. So the tables cannot all be worker-counted averages of the same scores: at least one uses a different across-occupation rule (e.g. each occupation once) or a different within-occupation task weighting. No caption states that rule: the Job Zone and training captions state only within-occupation task weights, the education caption states neither, and a full-text search found an explicit across-occupation weighting statement only for the industry figures, not for these tables. Meanwhile the text uses worker/individual wording (median worker; individuals holding degrees are more exposed). The published occupation-level contrasts are large (human beta 0.10 for no formal credential vs 0.47 for a bachelor's degree), so the direction across occupations is not overturned, but the worker-level claim is not established by the tables as captioned: major, as the Reviewer stated.
  - **Anchor (On-the-job training table caption, `table`, `parsed/paper.md`):**
    > Task weights are equal within an occupation and sum to one.
  - **Anchor (Job Zone table caption, `table`, `parsed/paper.md`):**
    > Task weights are equal for all tasks.
  - **Anchor (Typical-education table caption, `table`, `parsed/paper.md`):**
    > Mean exposure scores for occupations, grouped by typical education needed for entry into the occupation.
  - **Anchor (Results - Typical Education Needed for Entry, `text`, `parsed/paper.md`):**
    > individuals holding Bachelor's, Master's, and professional degrees are more exposed to LLMs and LLM-powered software than those without formal educational credentials
  - **Anchor (Results - Typical Education Needed for Entry, `text`, `parsed/paper.md`):**
    > There are 3,504,000 workers for whom we lack data on education and on-the-job training requirements, and they are therefore excluded from the summary tables.
  - **Verification Command (`analysis`):** `python3 -c "tw=[90776,3066,3063,66234,31285,5070]; tm=[0.42,0.04,0.36,0.21,0.21,0.18]; th=[0.63,0.07,0.55,0.32,0.32,0.28]; ew=[36187,67033,9636,2898,3537,71698,3216,5290]; em=[0.10,0.20,0.19,0.39,0.31,0.47,0.46,0.41]; eh=[0.15,0.31,0.31,0.55,0.49,0.70,0.66,0.60]; wa=lambda w,s: sum(a*b for a,b in zip(w,s))/sum(w); print(sum(tw),sum(ew)); print(f'{wa(tw,tm):.4f} {wa(ew,em):.4f} diff={abs(wa(tw,tm)-wa(ew,em)):.4f}'); print(f'{wa(tw,th):.4f} {wa(ew,eh):.4f} diff={abs(wa(tw,th)-wa(ew,eh)):.4f}')"` (exit `0` — Prints worker totals 199494 and 199495 (000s), human beta worker-weighted reconstructions 0.3045 vs 0.2929 (difference 0.0116) and human zeta 0.4597 vs 0.4412 (difference 0.0186), both exceeding the 0.010 maximum difference explainable by two-decimal rounding.)

### [LOW] Stars in the skills table understate significance for five coefficients (`tkt_badc59caa6d4`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `statcheck_decision_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Using the conventional star thresholds that reproduce every star in the comparison-to-earlier-measures regression table (three stars for a two-sided p-value below 0.01, two below 0.05, one below 0.10), five coefficients in the skills table carry fewer stars than their own printed estimate and standard error imply. All five remain statistically significant at at least the 5 percent level, so this understates rather than creates evidence and does not change the direction of the headline skills claim; it is a localized reporting error in the same table as the larger upper-bound-column problem.

**Evidence Anchors:**
- **Location:** Skills regression table, Active Listening row (`table`, file `parsed/paper.md`)
> | Active Listening | 0.128** | 0.214*** | 0.449*** |
- **Location:** Skills regression table, Active Learning row (`table`, file `parsed/paper.md`)
> | Active Learning | -0.157*** | -0.065** | 0.028 |
- **Location:** Skills regression table, Critical Thinking row (`table`, file `parsed/paper.md`)
> | Critical Thinking | -0.264*** | -0.196*** | -0.129** |
- **Location:** Skills regression table, Learning Strategies row (`table`, file `parsed/paper.md`)
> | Learning Strategies | -0.072* | -0.209*** | -0.346*** |
- **Location:** Skills regression table, Monitoring row (`table`, file `parsed/paper.md`)
> | Monitoring | -0.067** | -0.149*** | -0.232*** |
- **Location:** Comparison-to-earlier-measures regression table, AI (Webb) row (star-threshold control) (`table`, file `parsed/paper.md`)
> AI (Webb) | 0.00080\sym{***} | 0.00090\sym{***} | 0.00036 |

**Math / Logic Trace:**

For each printed coefficient, t = estimate / standard error and the two-sided normal p-value is erfc(|t|/sqrt(2)). Five entries mismatch the conventional thresholds that match all stars in the comparison table: Active Listening alpha t=2.72, p=0.0065, should be *** but is **; Active Learning beta t=-2.71, p=0.0068, *** vs **; Critical Thinking zeta t=-3.07, p=0.0021, *** vs **; Learning Strategies alpha t=-2.57, p=0.0101, ** vs *; Monitoring alpha t=-2.91, p=0.0036, *** vs **. The skills table does not report its sample size, so the check uses the large-sample approximation appropriate for an occupation-level regression on hundreds of occupations (the human exposure rating elsewhere in the paper has 750 occupations); rounding of the printed estimates and standard errors (3 decimal places) cannot move any of these t-values across the relevant threshold except possibly the borderline Learning Strategies case, which is still below 0.05 and therefore at least **. In the comparison table the same calculation reproduces all 57 printed star assignments, confirming the thresholds.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Using the conventional star thresholds that reproduce every star in the comparison-to-earlier-measures regression table (three stars for a two-sided p-value below 0.01, two below 0.05, one below 0.10), five coefficients in the skills table carry fewer stars than their own printed estimate and standard error imply. All five remain statistically significant at at least the 5 percent level, so this understates rather than creates evidence and does not change the direction of the headline skills claim; it is a localized reporting error in the same table as the larger upper-bound-column problem.
  - **Anchor (Skills regression table, Active Listening row, `table`, `parsed/paper.md`):**
    > | Active Listening | 0.128** | 0.214*** | 0.449*** |
  - **Anchor (Skills regression table, Active Learning row, `table`, `parsed/paper.md`):**
    > | Active Learning | -0.157*** | -0.065** | 0.028 |
  - **Anchor (Skills regression table, Critical Thinking row, `table`, `parsed/paper.md`):**
    > | Critical Thinking | -0.264*** | -0.196*** | -0.129** |
  - **Anchor (Skills regression table, Learning Strategies row, `table`, `parsed/paper.md`):**
    > | Learning Strategies | -0.072* | -0.209*** | -0.346*** |
  - **Anchor (Skills regression table, Monitoring row, `table`, `parsed/paper.md`):**
    > | Monitoring | -0.067** | -0.149*** | -0.232*** |
  - **Anchor (Comparison-to-earlier-measures regression table, AI (Webb) row (star-threshold control), `table`, `parsed/paper.md`):**
    > AI (Webb) | 0.00080\sym{***} | 0.00090\sym{***} | 0.00036 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Upheld after independent recomputation. With t=coefficient/standard error, the five flagged entries imply Active Listening alpha t=2.72, p=0.0065 (normal; 0.0066 on t with 738 df), Active Learning beta t=-2.71, p=0.0068, Critical Thinking zeta t=-3.07, p=0.0021, Learning Strategies alpha t=-2.57, p=0.0101, and Monitoring alpha t=-2.91, p=0.0036, so each should carry one more star under the conventional *** p<0.01, ** p<0.05, * p<0.10 thresholds. Those thresholds reproduce all 57 star assignments in the comparison-to-earlier-measures table (Table 12) under both the normal approximation and a t distribution with about 669 df, confirming the paper's convention. Worst-case rounding of the 3-decimal printed coefficients and standard errors still leaves the first, second, third and fifth below 0.01 and Learning Strategies below 0.05, so all five are at least one star too low; Table 6 gives no footnote defining different thresholds. This understates significance only and does not change any sign or the C4 headline direction, consistent with minor impact.
  - **Anchor (Skills regression table, Active Listening row, `table`, `parsed/paper.md`):**
    > | Active Listening | 0.128** | 0.214*** | 0.449*** |
  - **Anchor (Skills regression table, Active Listening standard-error row, `table`, `parsed/paper.md`):**
    > |  | (0.047) | (0.043) | (0.027) |
  - **Anchor (Skills regression table, Active Learning row, `table`, `parsed/paper.md`):**
    > | Active Learning | -0.157*** | -0.065** | 0.028 |
  - **Anchor (Skills regression table, Active Learning standard-error row, `table`, `parsed/paper.md`):**
    > |  | (0.027) | (0.024) | (0.032) |
  - **Anchor (Skills regression table, Critical Thinking row, `table`, `parsed/paper.md`):**
    > | Critical Thinking | -0.264*** | -0.196*** | -0.129** |
  - **Anchor (Skills regression table, Critical Thinking standard-error row, `table`, `parsed/paper.md`):**
    > |  | (0.036) | (0.033) | (0.042) |
  - **Anchor (Skills regression table, Learning Strategies row, `table`, `parsed/paper.md`):**
    > | Learning Strategies | -0.072* | -0.209*** | -0.346*** |
  - **Anchor (Skills regression table, Learning Strategies standard-error row, `table`, `parsed/paper.md`):**
    > |  | (0.028) | (0.025) | (0.034) |
  - **Anchor (Skills regression table, Monitoring row, `table`, `parsed/paper.md`):**
    > | Monitoring | -0.067** | -0.149*** | -0.232*** |
  - **Anchor (Skills regression table, Monitoring standard-error row, `table`, `parsed/paper.md`):**
    > |  | (0.023) | 0.020) | (0.026) |
  - **Anchor (Comparison-to-earlier-measures regression table, AI (Webb) row (star-threshold control), `table`, `parsed/paper.md`):**
    > AI (Webb) | 0.00080\sym{***} | 0.00090\sym{***} | 0.00036 |

### [LOW] Text misreports the range of fit in the comparison-to-earlier-measures regressions (`tkt_9c055f0df983`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The validation text says the fit ranges from 60.7 percent in column 3 to 72.8 percent in column 5. The printed table values are 60.737 percent in column 3, a lower 60.198 percent in column 4, and a maximum of 71.213 percent in column 5. The correct range is therefore 60.2 to 71.2 percent, leaving 28.8 to 39.8 percent unexplained. The rounded conclusion that roughly 28 to 40 percent of variance is unexplained is broadly unchanged, but both stated endpoints and the identity of the lowest-fitting column are wrong.

**Evidence Anchors:**
- **Location:** Validation of Measures - Comparison to Earlier Efforts, paragraph reporting fit (`text`, file `parsed/paper.md`)
> In all regressions, the $R^2$ ranges between 60.7% (column 3) and 72.8% (column 5).
- **Location:** Validation of Measures - Comparison to Earlier Efforts, paragraph reporting fit (`text`, file `parsed/paper.md`)
> This suggests that our measure, which explicitly focuses on LLM capabilities, has between 28 and 40% unexplained variance compared to other measurements.
- **Location:** Comparison-to-earlier-measures regression table, R-squared row, columns 1 to 6 (`table`, file `parsed/paper.md`)
> | $R^2$ | 0.68741 | 0.68212 | 0.60737 | 0.60198 | 0.71213 | 0.71126 |

**Math / Logic Trace:**

Printed R-squared by column: 0.68741, 0.68212, 0.60737, 0.60198, 0.71213, 0.71126. Minimum = 0.60198 (60.198 percent, column 4), maximum = 0.71213 (71.213 percent, column 5). The text instead gives 60.7 percent (column 3) as the minimum, missing the lower column-4 value, and 72.8 percent (column 5) as the maximum, overstating the table's 71.213 percent by about 1.6 percentage points. Unexplained share = 1 - R-squared, giving 28.79 percent (column 5) to 39.80 percent (column 4), not the range implied by the text endpoints.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The validation text says the fit ranges from 60.7 percent in column 3 to 72.8 percent in column 5. The printed table values are 60.737 percent in column 3, a lower 60.198 percent in column 4, and a maximum of 71.213 percent in column 5. The correct range is therefore 60.2 to 71.2 percent, leaving 28.8 to 39.8 percent unexplained. The rounded conclusion that roughly 28 to 40 percent of variance is unexplained is broadly unchanged, but both stated endpoints and the identity of the lowest-fitting column are wrong.
  - **Anchor (Validation of Measures - Comparison to Earlier Efforts, paragraph reporting fit, `text`, `parsed/paper.md`):**
    > In all regressions, the $R^2$ ranges between 60.7% (column 3) and 72.8% (column 5).
  - **Anchor (Validation of Measures - Comparison to Earlier Efforts, paragraph reporting fit, `text`, `parsed/paper.md`):**
    > This suggests that our measure, which explicitly focuses on LLM capabilities, has between 28 and 40% unexplained variance compared to other measurements.
  - **Anchor (Comparison-to-earlier-measures regression table, R-squared row, columns 1 to 6, `table`, `parsed/paper.md`):**
    > | $R^2$ | 0.68741 | 0.68212 | 0.60737 | 0.60198 | 0.71213 | 0.71126 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Upheld after direct recomputation from the printed Table 12 R-squared row (columns 1-6: 0.68741, 0.68212, 0.60737, 0.60198, 0.71213, 0.71126). The minimum is 0.60198 (60.198%) in column 4, not 60.7% in column 3, and the maximum is 0.71213 (71.213%) in column 5, not 72.8%. The correct range is therefore 60.2% to 71.2%, leaving 28.79% to 39.80% unexplained, so the rounded 28-40% conclusion is broadly unchanged but both stated endpoints and the identity of the lowest-fitting column in the validation text are wrong. No footnote or appendix supplies an alternative R-squared series, and the Table 12 caption defines columns 1-6 exactly as the text references them.
  - **Anchor (Validation of Measures - Comparison to Earlier Efforts, paragraph reporting fit, `text`, `parsed/paper.md`):**
    > In all regressions, the $R^2$ ranges between 60.7% (column 3) and 72.8% (column 5).
  - **Anchor (Validation of Measures - Comparison to Earlier Efforts, paragraph reporting fit, `text`, `parsed/paper.md`):**
    > This suggests that our measure, which explicitly focuses on LLM capabilities, has between 28 and 40% unexplained variance compared to other measurements.
  - **Anchor (Comparison-to-earlier-measures regression table, R-squared row, columns 1 to 6, `table`, `parsed/paper.md`):**
    > | $R^2$ | 0.68741 | 0.68212 | 0.60737 | 0.60198 | 0.71213 | 0.71126 |

### [LOW] The top Job Zone pay figure differs by $1,000 between the text and its table (`tkt_0f663e5575df`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the Barriers to Entry text, the paper says the median worker in Job Zone 5 earns $80,980. In the Job Zone table on the same pages, Job Zone 5 is listed at $81,980. One of the two figures is wrong by $1,000 (about 1.2%). Either figure is still the highest of the five Job Zones, so the claim that pay rises across Job Zones is unchanged; the error is the wrong number itself.

**Evidence Anchors:**
- **Location:** Results - Barriers to Entry (`text`, file `parsed/paper.md`)
> the median worker in Job Zone 5 earning $\$80,980$
- **Location:** Job Zone table, Job Zone 5 row (`table`, file `parsed/paper.md`)
> \$81,980 | 21,221 | 0.23 | 0.13 | 0.43 | 0.45 | 0.63 | 0.76

**Math / Logic Trace:**

Text gives 80980 for Job Zone 5. The Job Zone table gives 81980 for the same Job Zone 5 row. Difference = 81980 - 80980 = 1000, which is 1000/80980*100 = 1.2349% of the text figure. Both 80980 and 81980 remain above the Job Zone 4 figure of 77345, and the five table incomes (30230, 38215, 54815, 77345, 81980) are strictly increasing, so the monotonic-pay statement is unaffected. Hence a wrong, localized number: minor impact.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the Barriers to Entry text, the paper says the median worker in Job Zone 5 earns $80,980. In the Job Zone table on the same pages, Job Zone 5 is listed at $81,980. One of the two figures is wrong by $1,000 (about 1.2%). Either figure is still the highest of the five Job Zones, so the claim that pay rises across Job Zones is unchanged; the error is the wrong number itself.
  - **Anchor (Results - Barriers to Entry, `text`, `parsed/paper.md`):**
    > the median worker in Job Zone 5 earning $\$80,980$
  - **Anchor (Job Zone table, Job Zone 5 row, `table`, `parsed/paper.md`):**
    > \$81,980 | 21,221 | 0.23 | 0.13 | 0.43 | 0.45 | 0.63 | 0.76
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in the full text and tables. The Barriers to Entry text gives Job Zone 5 median pay as $80,980, while the Job Zone table (Table 7, and the commented duplicate Table 8) lists $81,980 for the same row. A full-text search found no footnote, appendix, Discussion or Limitations passage explaining a different year, sample or definition for the two figures; $80,980 occurs only in that text sentence and $81,980 only in the tables. The difference is 81980-80980=1000, i.e. 1.2349% of the text figure. Both figures remain above the Job Zone 4 figure of $77,345 and the five table incomes (30230, 38215, 54815, 77345, 81980) are strictly increasing, so the monotonic-pay claim is unchanged. This is a genuine but localized wrong number: minor impact, as the Reviewer stated.
  - **Anchor (Results - Barriers to Entry, `text`, `parsed/paper.md`):**
    > the median worker in Job Zone 5 earning $\$80,980$
  - **Anchor (Job Zone table, Job Zone 5 row, `table`, `parsed/paper.md`):**
    > \$81,980 | 21,221 | 0.23 | 0.13 | 0.43 | 0.45 | 0.63 | 0.76
  - **Verification Command (`analysis`):** `python3 -c "print(81980-80980); print(f'{(81980-80980)/80980*100:.4f}'); print(80980>77345 and 81980>77345)"` (exit `0` — Prints 1000, 1.2349, and True: the two Job Zone 5 figures differ by $1,000 (1.2349%) and both remain above Job Zone 4's $77,345.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (3)

### [HIGH] Agreement table mixes collapsed and exact agreement, overstating human-GPT-4 validation (`tkt_e2f59276ee99`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The comparison table's caption says agreement means the two sides gave the same label (no exposure, direct exposure, or software exposure). But for the same human-versus-computer pair it reports three different agreement rates: 80.8% for the direct measure, 65.6% for the middle (preferred) measure, and 82.1% for the full measure. Those cannot all be exact-label agreement. The middle measure keeps the three labels distinct (0, one-half, 1), so its 65.6% is the exact-label rate; the direct measure also counts ‘no exposure’ versus ‘software exposure’ as agreement, and the full measure counts ‘direct’ versus ‘software’ as agreement. The paper then describes a ‘high degree of agreement’ and ‘similar agreement levels’ between the two labelling routes. That wording does not survive the table's own numbers: allowing for agreement expected by chance from the printed task-level averages, the direct measure's chance-corrected agreement is only about 0.23 (the two sides agree by chance alone about 75% of the time because most tasks are unexposed), the middle measure's is about 0.44, and the direct-measure correlation is 0.223 for human versus computer but 0.611 for the computer against itself under a second wording. The high percentages mostly reflect many jointly unexposed tasks and collapsed categories, not close agreement on which tasks are directly exposed.

**Evidence Anchors:**
- **Location:** Agreement comparison table caption (`table`, file `parsed/paper.md`)
> The agreement score is determined by looking at how often the two groups agree on the annotation (e.g. E0, E1 or E2).
- **Location:** Agreement comparison table, GPT-4 Rubric 1 versus Human, direct-measure row (`table`, file `parsed/paper.md`)
> | GPT-4, Rubric 1; Human | $\alpha$ | E1 | 80.8% | 0.223 |
- **Location:** Agreement comparison table, GPT-4 Rubric 1 versus Human, middle-measure row (`table`, file `parsed/paper.md`)
> |  | $\beta$ | E1 + .5*E2 | 65.6% | 0.591 |
- **Location:** Agreement comparison table, GPT-4 Rubric 1 versus Human, full-measure row (`table`, file `parsed/paper.md`)
> |  | $\zeta$ | E1 + E2 | 82.1% | 0.654 |
- **Location:** Agreement comparison table, GPT-4 Rubric 1 versus GPT-4 Rubric 2, direct-measure row (`table`, file `parsed/paper.md`)
> | GPT-4, Rubric 1; GPT-4, Rubric 2 | $\alpha$ | E1 | 91.1% | 0.611 |
- **Location:** Introduction, paragraph describing the two labelling routes (`text`, file `parsed/paper.md`)
> We observe similar agreement levels in GPT-4 responses and between human and machine evaluations, when aggregated to the task level.
- **Location:** Limitations of our methodology - Measuring LLMs with GPT-4 (`text`, file `parsed/paper.md`)
> Still, we observe a high degree of agreement between human ratings and GPT-4 ratings at the occupation level concerning overall exposure to LLM systems (see Table \ref{tab:comparison}, Figure \ref{two_agreement_figs}).
- **Location:** Methods and Data Collection - Exposure, definition of the middle measure (`text`, file `parsed/paper.md`)
> $\beta$, which is the sum of E1 and 0.5*E2
- **Location:** Methods and Data Collection - Exposure, definition of the full measure (`text`, file `parsed/paper.md`)
> and (iii) $\zeta$, the sum of E1 and E2

**Math / Logic Trace:**

Step 1, definitions force different agreement rates. Direct = 1 only for E1, else 0; middle = E1 + 0.5*E2 giving values 0, 0.5, 1 for E0, E2, E1; full = 1 for E1 or E2, else 0. Enumerating all nine label pairs shows middle-measure agreement is exactly raw-label agreement (its mapping is one-to-one), direct-measure agreement additionally counts every E0-versus-E2 pair, and full-measure agreement additionally counts every E1-versus-E2 pair. Hence for one fixed pair of labellers the rates must differ exactly as printed (65.6% exact, 80.8% direct-collapsed, 82.1% full-collapsed), and the caption's exact-label definition only matches the middle row. Step 2, chance correction from the paper's own task-level means (direct: Human 0.15, GPT-4 0.14; full: Human 0.47, GPT-4 0.56). Direct: chance agreement = 0.15*0.14 + 0.85*0.86 = 0.7520, so kappa = (0.808-0.7520)/(1-0.7520) = 0.226, and over every rounding corner of the printed two-decimal means and one-decimal agreement kappa stays within 0.20-0.25. Full: chance = 0.47*0.56 + 0.53*0.44 = 0.4964, kappa = 0.645. Middle: category shares from the same means are Human (E0,E2,E1) = (0.53,0.32,0.15) and GPT-4 = (0.44,0.42,0.14), chance = 0.3886, kappa = (0.656-0.3886)/(1-0.3886) = 0.437. As a coherence control, the binary correlations implied by the printed agreements and means are 0.226 (printed 0.223) and 0.655 (printed 0.654), so the inputs are the paper's own consistent numbers. Step 3, the text claims fail on the direct measure: human-versus-computer Pearson is 0.223 versus 0.611 for the computer's two wordings, a gap of 0.388, not similar levels; and family resemblance is only close for the full measure (0.654 versus 0.680), where E1/E2 disagreements are counted as agreement. The preferred middle measure's exact agreement is 65.6% with kappa about 0.44. Conclusion: ‘high degree’ and ‘similar agreement’ overstate the validation; this weakens (but does not by itself overturn) the claimed interchangeability of the human and GPT-4 scores behind the headline exposure shares, hence major rather than critical.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The comparison table's caption says agreement means the two sides gave the same label (no exposure, direct exposure, or software exposure). But for the same human-versus-computer pair it reports three different agreement rates: 80.8% for the direct measure, 65.6% for the middle (preferred) measure, and 82.1% for the full measure. Those cannot all be exact-label agreement. The middle measure keeps the three labels distinct (0, one-half, 1), so its 65.6% is the exact-label rate; the direct measure also counts ‘no exposure’ versus ‘software exposure’ as agreement, and the full measure counts ‘direct’ versus ‘software’ as agreement. The paper then describes a ‘high degree of agreement’ and ‘similar agreement levels’ between the two labelling routes. That wording does not survive the table's own numbers: allowing for agreement expected by chance from the printed task-level averages, the direct measure's chance-corrected agreement is only about 0.23 (the two sides agree by chance alone about 75% of the time because most tasks are unexposed), the middle measure's is about 0.44, and the direct-measure correlation is 0.223 for human versus computer but 0.611 for the computer against itself under a second wording. The high percentages mostly reflect many jointly unexposed tasks and collapsed categories, not close agreement on which tasks are directly exposed.
  - **Anchor (Agreement comparison table caption, `table`, `parsed/paper.md`):**
    > The agreement score is determined by looking at how often the two groups agree on the annotation (e.g. E0, E1 or E2).
  - **Anchor (Agreement comparison table, GPT-4 Rubric 1 versus Human, direct-measure row, `table`, `parsed/paper.md`):**
    > | GPT-4, Rubric 1; Human | $\alpha$ | E1 | 80.8% | 0.223 |
  - **Anchor (Agreement comparison table, GPT-4 Rubric 1 versus Human, middle-measure row, `table`, `parsed/paper.md`):**
    > |  | $\beta$ | E1 + .5*E2 | 65.6% | 0.591 |
  - **Anchor (Agreement comparison table, GPT-4 Rubric 1 versus Human, full-measure row, `table`, `parsed/paper.md`):**
    > |  | $\zeta$ | E1 + E2 | 82.1% | 0.654 |
  - **Anchor (Agreement comparison table, GPT-4 Rubric 1 versus GPT-4 Rubric 2, direct-measure row, `table`, `parsed/paper.md`):**
    > | GPT-4, Rubric 1; GPT-4, Rubric 2 | $\alpha$ | E1 | 91.1% | 0.611 |
  - **Anchor (Introduction, paragraph describing the two labelling routes, `text`, `parsed/paper.md`):**
    > We observe similar agreement levels in GPT-4 responses and between human and machine evaluations, when aggregated to the task level.
  - **Anchor (Limitations of our methodology - Measuring LLMs with GPT-4, `text`, `parsed/paper.md`):**
    > Still, we observe a high degree of agreement between human ratings and GPT-4 ratings at the occupation level concerning overall exposure to LLM systems (see Table \ref{tab:comparison}, Figure \ref{two_agreement_figs}).
  - **Anchor (Methods and Data Collection - Exposure, definition of the middle measure, `text`, `parsed/paper.md`):**
    > $\beta$, which is the sum of E1 and 0.5*E2
  - **Anchor (Methods and Data Collection - Exposure, definition of the full measure, `text`, `parsed/paper.md`):**
    > and (iii) $\zeta$, the sum of E1 and E2

### [MEDIUM] Human primary scores aggregate occupation-blind activity labels to tasks without reporting how often direct task labels override them (`tkt_7cdb933a69de`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper's primary human scores were not built by labelling each job's tasks in the job's context. Labellers applied the rubric to shared building-block activities and to only a subset of tasks, and the methods then aggregate the activity labels to the task level before aggregating to jobs. The labellers were mostly not told which job each activity came from, and the paper itself says this led to unclear aggregation logic and evident discrepancies, giving a sample in which the same activity (‘Execute sales or other financial transactions’) sits behind an in-person cash-handling task for Gambling Cage Workers and behind an email-confirmation task for Online Merchants — work the caption says would be done in person with physicality in one case and solely with a computer in the other. One job-blind activity label copied to both tasks cannot represent both. The paper never reports what share of human task labels came from directly labelling the task in context versus copying aggregated activity labels, nor how several activity labels for one task were combined, so the size of the resulting error in the primary human exposure averages cannot be assessed from the paper. The authors do flag the imprecision, which is why this is major rather than critical, but the flagged problem sits inside the dataset presented as primary.

**Evidence Anchors:**
- **Location:** Methods and Data Collection - Exposure, aggregation sentence (`text`, file `parsed/paper.md`)
> When we have labels for DWAs, we first aggregate them to the task level before aggregating to the occupation level.
- **Location:** Methods and Data Collection - Exposure, Human Ratings bullet (`text`, file `parsed/paper.md`)
> We obtained human annotations by applying the rubric to each O*NET Detailed Worker Activity (DWA) and a subset of all O*NET tasks
- **Location:** Limitations of our methodology - Measuring LLMs with GPT-4 (`text`, file `parsed/paper.md`)
> In this analysis, we present results from human annotators as our primary results.
- **Location:** Limitations of our methodology - Additional Weaknesses, lack of expertise bullet (`text`, file `parsed/paper.md`)
> Human annotators were mostly unaware of the specific occupations mapped to each DWA during the labeling process.
- **Location:** Limitations of our methodology - Additional Weaknesses, lack of expertise bullet (`text`, file `parsed/paper.md`)
> This led to unclear logic for aggregating tasks and occupations, as well as some evident discrepancies in labels, demonstrated in Table \ref{tab:onet}.
- **Location:** First table caption (sample of occupations, tasks and activities) (`table`, file `parsed/paper.md`)
> We see that aggregating over activities alone is imprecise, as evidenced by the fact that we'd expect Gambling Cage Workers to complete the given DWA in person, using some physicality while we'd expect Online Merchants to complete the same activity solely with a computer.
- **Location:** First table, Gambling Cage Workers row (`table`, file `parsed/paper.md`)
> 4668.0 | Gambling Cage Workers | Execute sales or other financial transactions. | Cash checks and process credit card advances for patrons. |
- **Location:** First table, Online Merchants row (`table`, file `parsed/paper.md`)
> 15709 | Online Merchants | Execute sales or other financial transactions. | Deliver e-mail confirmation of completed transactions and shipment.

**Math / Logic Trace:**

Logic, using the paper's own sample. (1) The shared activity ‘Execute sales or other financial transactions.’ appears for Gambling Cage Workers with task ‘Cash checks and process credit card advances for patrons.’ and for Online Merchants with task ‘Deliver e-mail confirmation of completed transactions and shipment.’ (2) Activity labellers were mostly unaware of the occupation, so a DWA-level labelling yields one label for that shared activity. (3) Pure DWA-to-task aggregation therefore assigns that single label to both tasks. (4) The caption expects different exposure for the two settings (in-person work with physicality, versus completing the activity solely with a computer), and the rubric's exposure conditions are about the worker completing the task, so one copied label cannot match both expectations; at least one of the pair is mislabelled under a DWA-copy route. (5) Two of the six sample rows have no DWA at all (‘--’) and identical task text in two different occupations, showing the direct-task route is sometimes unavoidable. (6) The paper reports no count or share for direct-task versus DWA-derived human labels, no rule for combining several DWA labels on one task, and no sensitivity check excluding DWA-derived tasks, yet presents human ratings as primary. The sample proves the failure mode exists; the missing shares mean its magnitude in the full human dataset (and hence in the human averages behind the 15% direct and 47% full task shares) is unquantifiable from the paper. That weakens the primary human evidence without proving the headline values wrong, hence major.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper's primary human scores were not built by labelling each job's tasks in the job's context. Labellers applied the rubric to shared building-block activities and to only a subset of tasks, and the methods then aggregate the activity labels to the task level before aggregating to jobs. The labellers were mostly not told which job each activity came from, and the paper itself says this led to unclear aggregation logic and evident discrepancies, giving a sample in which the same activity (‘Execute sales or other financial transactions’) sits behind an in-person cash-handling task for Gambling Cage Workers and behind an email-confirmation task for Online Merchants — work the caption says would be done in person with physicality in one case and solely with a computer in the other. One job-blind activity label copied to both tasks cannot represent both. The paper never reports what share of human task labels came from directly labelling the task in context versus copying aggregated activity labels, nor how several activity labels for one task were combined, so the size of the resulting error in the primary human exposure averages cannot be assessed from the paper. The authors do flag the imprecision, which is why this is major rather than critical, but the flagged problem sits inside the dataset presented as primary.
  - **Anchor (Methods and Data Collection - Exposure, aggregation sentence, `text`, `parsed/paper.md`):**
    > When we have labels for DWAs, we first aggregate them to the task level before aggregating to the occupation level.
  - **Anchor (Methods and Data Collection - Exposure, Human Ratings bullet, `text`, `parsed/paper.md`):**
    > We obtained human annotations by applying the rubric to each O*NET Detailed Worker Activity (DWA) and a subset of all O*NET tasks
  - **Anchor (Limitations of our methodology - Measuring LLMs with GPT-4, `text`, `parsed/paper.md`):**
    > In this analysis, we present results from human annotators as our primary results.
  - **Anchor (Limitations of our methodology - Additional Weaknesses, lack of expertise bullet, `text`, `parsed/paper.md`):**
    > Human annotators were mostly unaware of the specific occupations mapped to each DWA during the labeling process.
  - **Anchor (Limitations of our methodology - Additional Weaknesses, lack of expertise bullet, `text`, `parsed/paper.md`):**
    > This led to unclear logic for aggregating tasks and occupations, as well as some evident discrepancies in labels, demonstrated in Table \ref{tab:onet}.
  - **Anchor (First table caption (sample of occupations, tasks and activities), `table`, `parsed/paper.md`):**
    > We see that aggregating over activities alone is imprecise, as evidenced by the fact that we'd expect Gambling Cage Workers to complete the given DWA in person, using some physicality while we'd expect Online Merchants to complete the same activity solely with a computer.
  - **Anchor (First table, Gambling Cage Workers row, `table`, `parsed/paper.md`):**
    > 4668.0 | Gambling Cage Workers | Execute sales or other financial transactions. | Cash checks and process credit card advances for patrons. |
  - **Anchor (First table, Online Merchants row, `table`, `parsed/paper.md`):**
    > 15709 | Online Merchants | Execute sales or other financial transactions. | Deliver e-mail confirmation of completed transactions and shipment.

### [LOW] Results and Discussion text misstate the summary-table exposure averages (`tkt_867d7d5d8fe7`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the Summary Statistics text, the paper says the average occupation-level direct-exposure values fall between 0.14 and 0.15 and that the figure rises to over 30% for the middle measure and surpasses 50% for the full measure. The summary table's occupation-level rows are 0.14 and 0.14 for direct (no 0.15; that value is the human task-level direct mean), 0.30 and 0.34 for middle (the human value is exactly 0.30, not over 30%), and 0.46 and 0.55 for full (the human value is 0.46, which does not surpass 50%; only the computer's 0.55 does). Later, the Discussion calls 0.14 ‘the mean’ of the full measure when 0.14 is a direct-measure mean and both full-measure means are far higher. The abstract's task-level range (about 15% direct rising to 47-56% full) does match the table's task-level rows, and the Discussion's ‘more than twice’ comparison is arithmetically right once the misnamed measure is corrected, so these are localized misstatements rather than errors that change the headline claims.

**Evidence Anchors:**
- **Location:** Results - Summary Statistics, first paragraph (`text`, file `parsed/paper.md`)
> Both human and GPT-4 annotations indicate that average occupation-level $\alpha$ values fall between 0.14 and 0.15, suggesting that, on average, approximately 15% of tasks within an occupation are directly exposed to LLMs.
- **Location:** Results - Summary Statistics, first paragraph (`text`, file `parsed/paper.md`)
> This figure increases to over 30% for $\beta$ and surpasses 50% for $\zeta$.
- **Location:** Summary-statistics table, occupation-level direct-measure row (Human mean/std, GPT-4 mean/std) (`table`, file `parsed/paper.md`)
> | $\pmb{\alpha}$ | 0.14 | 0.14 | 0.14 | 0.16 |
- **Location:** Summary-statistics table, occupation-level middle-measure row (`table`, file `parsed/paper.md`)
> | $\pmb{\beta}$ | 0.30 | 0.21 | 0.34 | 0.22 |
- **Location:** Summary-statistics table, occupation-level full-measure row (`table`, file `parsed/paper.md`)
> | $\pmb{\zeta}$ | 0.46 | 0.30 | 0.55 | 0.34 |
- **Location:** Summary-statistics table, task-level direct-measure row (`table`, file `parsed/paper.md`)
> | $\pmb{\alpha}$ | 0.15 | 0.36 | 0.14 | 0.35 |
- **Location:** Summary-statistics table, task-level full-measure row (`table`, file `parsed/paper.md`)
> | $\pmb{\zeta}$ | 0.47 | 0.50 | 0.56 | 0.50 |
- **Location:** Discussion - GPTs as a General-Purpose Technology, second paragraph (`text`, file `parsed/paper.md`)
> The difference in means across all tasks between $\alpha$ and $\zeta$ of 0.42 using the GPT-4 annotations and 0.32 using the human annotations (see Figure \ref{tab:summarystats}), suggests that the average impact of LLM-powered software on task-exposure may be more than twice as large as the mean exposure from LLMs on their own (mean $\zeta$ of 0.14 based on both human annotations and GPT-4 annotations).

**Math / Logic Trace:**

Occupation-level table values are direct (Human 0.14, GPT-4 0.14), middle (0.30, 0.34), full (0.46, 0.55). (1) ‘Between 0.14 and 0.15’ for occupation-level direct requires a value reaching 0.15, but both printed values round to 0.14 (each underlying value below 0.145 at two decimals); 0.15 is the human task-level direct mean, a different row of the same table. (2) ‘Over 30%’ fails for the printed human middle mean of exactly 0.30. (3) ‘Surpasses 50%’ fails for the human full mean under either level: occupation 0.46 and task 0.47 are both below 0.50; only the GPT-4 occupation full mean (0.55) surpasses it. (4) Discussion: task-level full-minus-direct is 0.56-0.14 = 0.42 (GPT-4) and 0.47-0.15 = 0.32 (Human), matching the sentence, and the ratios to the direct means are 3.0 and 2.13, so ‘more than twice’ is correct; but the parenthetical names 0.14 as the full-measure mean, whereas every printed full-measure mean is 0.46, 0.47, 0.55 or 0.56 and 0.14 is a direct-measure mean. Because the abstract's task-level claims (15% direct; 47-56% full) match the task-level rows, correcting these sentences does not change the headline ranges, hence minor.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the Summary Statistics text, the paper says the average occupation-level direct-exposure values fall between 0.14 and 0.15 and that the figure rises to over 30% for the middle measure and surpasses 50% for the full measure. The summary table's occupation-level rows are 0.14 and 0.14 for direct (no 0.15; that value is the human task-level direct mean), 0.30 and 0.34 for middle (the human value is exactly 0.30, not over 30%), and 0.46 and 0.55 for full (the human value is 0.46, which does not surpass 50%; only the computer's 0.55 does). Later, the Discussion calls 0.14 ‘the mean’ of the full measure when 0.14 is a direct-measure mean and both full-measure means are far higher. The abstract's task-level range (about 15% direct rising to 47-56% full) does match the table's task-level rows, and the Discussion's ‘more than twice’ comparison is arithmetically right once the misnamed measure is corrected, so these are localized misstatements rather than errors that change the headline claims.
  - **Anchor (Results - Summary Statistics, first paragraph, `text`, `parsed/paper.md`):**
    > Both human and GPT-4 annotations indicate that average occupation-level $\alpha$ values fall between 0.14 and 0.15, suggesting that, on average, approximately 15% of tasks within an occupation are directly exposed to LLMs.
  - **Anchor (Results - Summary Statistics, first paragraph, `text`, `parsed/paper.md`):**
    > This figure increases to over 30% for $\beta$ and surpasses 50% for $\zeta$.
  - **Anchor (Summary-statistics table, occupation-level direct-measure row (Human mean/std, GPT-4 mean/std), `table`, `parsed/paper.md`):**
    > | $\pmb{\alpha}$ | 0.14 | 0.14 | 0.14 | 0.16 |
  - **Anchor (Summary-statistics table, occupation-level middle-measure row, `table`, `parsed/paper.md`):**
    > | $\pmb{\beta}$ | 0.30 | 0.21 | 0.34 | 0.22 |
  - **Anchor (Summary-statistics table, occupation-level full-measure row, `table`, `parsed/paper.md`):**
    > | $\pmb{\zeta}$ | 0.46 | 0.30 | 0.55 | 0.34 |
  - **Anchor (Summary-statistics table, task-level direct-measure row, `table`, `parsed/paper.md`):**
    > | $\pmb{\alpha}$ | 0.15 | 0.36 | 0.14 | 0.35 |
  - **Anchor (Summary-statistics table, task-level full-measure row, `table`, `parsed/paper.md`):**
    > | $\pmb{\zeta}$ | 0.47 | 0.50 | 0.56 | 0.50 |
  - **Anchor (Discussion - GPTs as a General-Purpose Technology, second paragraph, `text`, `parsed/paper.md`):**
    > The difference in means across all tasks between $\alpha$ and $\zeta$ of 0.42 using the GPT-4 annotations and 0.32 using the human annotations (see Figure \ref{tab:summarystats}), suggests that the average impact of LLM-powered software on task-exposure may be more than twice as large as the mean exposure from LLMs on their own (mean $\zeta$ of 0.14 based on both human annotations and GPT-4 annotations).


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
