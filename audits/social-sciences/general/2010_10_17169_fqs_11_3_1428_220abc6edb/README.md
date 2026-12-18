# Audit Report: Sample Size and Saturation in PhD Studies Using Qualitative Interviews

## Executive Summary

- **Paper ID:** `10_17169_fqs_11_3_1428_220abc6edb`
- **Status:** `completed`
- **Authors:** Mark Mason
- **Year:** 2010
- **Venue:** Forum qualitative Sozialforschung
- **Discipline:** Social Sciences
- **DOI:** `10.17169/fqs-11.3.1428`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Descriptive content analysis of thesis abstracts with no causal identification strategy; chi-squared goodness-of-fit and randomness-of-fluctuations tests of the sample-size distribution
- **Generated At:** 2026-12-18 00:14:15 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 6 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 6 |
| Deterministic Forensics Flags | 3 |
| Flags by Severity | high: 3 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Section 2 Method [sec:methods_2]; Table 1 TOTAL row] (Tables: table_1, table_2): From searches of the Index to Theses (theses.com) database conducted 3-24 August 2009 over 532,646 abstracts, using 'Any field' contains a TESCH methodological approach term and 'interviews' and 'Degree' contains 'PhD', and excluding abstracts without an exact interview number, fieldwork-team authorship, repeat interviews with the same participant, and clinical psychology doctorates (focus groups also excluded), the author retained 560 PhD studies that fitted the inclusion criteria, from 2,533 studies found across 26 TESCH (1990) approaches.
  > Five hundred and sixty studies were
identified that fitted the inclusion criteria. Results showed that the mean sample size was 31;
- **`C2`** [Section 3 Results [sec:results]; Table 1 TOTAL row in table_2] (Tables: table_1, table_2): Across the 560 included studies, participant/sample sizes ranged from 1 to 95, with mean 31, median 28, mode 30 and standard deviation 18.7; the distribution is described as bi-modal at 20 and 30 and positively skewed (skewness 0.936, kurtosis 0.705).
  > Table 1 shows that the overall range of the numbers of participants used was
from 95 (using a case study approach) to 1 (also using a case study and a life
history approach). Of the 560 studies analysed the median and mean were 28,
and 31 respectively, suggesting perhaps that the measures of central dispersion
were generally consistent. However, the distribution is bi-modal (20 and 30) and
the standard deviation was 18.7, which suggests that distribution of studies was
- **`C3`** [Abstract; Section 3 Results, Figures 1-2 discussion [sec:results]] (Tables: table_1, table_2): Sample sizes are non-randomly concentrated on multiples of ten: 114 studies (20% of 560) used a sample size ending in zero across nine such sizes, and 10, 20, 30 and 40 were the four highest individual sample sizes providing 17% of studies; a chi-squared goodness-of-fit test rejects the null that qualitative sample sizes are equally likely to end on any integer (Chi-square = 108.475, p = 0.000), and a randomness-of-fluctuations test gives statistic 5.17, p = 0.00025.
  > the sample sizes ending in a zero account (i.e. studies with 10, 20, 30
participants etc.) for 114 of the studies in the sample. These nine sample sizes
accounted for 20% of the total number of studies used in this analysis. [33]
- **`C4`** [Section 3 Results [sec:results]; Table 1 by methodological group (table_1 and table_2)] (Tables: table_1, table_2): Methodological approaches are very unevenly represented and detailed statistical analysis by approach was not possible: seven of the 26 TESCH approaches returned no studies fitting the search criteria and one more returned none after inclusion; case study was most frequent (1,401 found, 179 included, 13% fitting inclusion), followed by grounded theory (429 found, 174 included, 41%), together 63% of the included sample; among major approaches case study had the highest mean (36 participants), while action research and life history each averaged 23.
  > The approach utilising interviews most frequently were case study projects
(1,401). However, only 13% of these fitted the inclusion criteria. This is followed
by grounded theory studies (429). A greater proportion of these fitted the
inclusion criteria (41%). Case study and grounded theory designs accounted for
nearly two thirds (63%) of the entire sample. [38]
- **`C5`** [Section 3 Results, guideline comparison bullets [sec:results]; guidelines reviewed in Section 1.2] (Tables: table_1, table_2): Compared with published sample-size/saturation guidelines, 80% of studies met Bertaux's minimum of 15 participants, 85% lay under 50 (Ritchie et al.), 45% were up to 25 participants (Charmaz), and 33% (186 studies) used 20 or fewer participants (Green and Thorogood); within approaches, 49% of grounded theory studies fell in Creswell's 20-30 range (37% in Morse's 30-50 range) and 68% of phenomenology studies fell in Creswell's 5-25 range.
  > Eighty per cent of the total proportion of qualitative studies met BERTAUX's
(1981) guideline: while just under half (45%) met CHARMAZ's (2006)
guidelines for qualitative samples, with up to 25 participants being "adequate"
(p.114). A third of the studies (33% or 186) used sample sizes of 20 or under
(GREEN & THOROGOOD, 2009 [2004]). Finally, 85% met RITCHIE et al.'s
(2003) assertion that qualitative samples "often lie under 50" (p.84). [41]

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_09b23d44e6fc` | `sample_drift` | `HIGH` | sec:results | max_N=350 | min_analysis_N=25 (-325, -92.9%) | Unexplained sample size drop from 350 (sec:discussion) to 25 (sec:results): drop of 325 observations (92.9%) with no nearby exclusion/attrition explanation. (`350 participants (sec:discussion) -> 25 participants (sec:results)`) |
| `flg_0ebe6a83c3be` | `table_math` | `HIGH` | table:table_2 | 2533 | 605 | Column total mismatch in table_2 [1]: reported total is 2533, but constituent rows sum to 605 (tolerance ±0.5). (`TOTAL [1]: 2533`) |
| `flg_c81effbe8cec` | `table_math` | `HIGH` | table:table_2 | 560 | 259 | Column total mismatch in table_2 [1]: reported total is 560, but constituent rows sum to 259 (tolerance ±0.5). (`TOTAL [1]: 560`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 6)

### [MEDIUM] Reported chi-square value does not match the counts in Figure 2 (`tkt_2de97e296409`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3 reports Chi-square = 108.475 (p=0.000) for the test that sample sizes are equally likely to end on any digit. Figure 2 prints counts for endings 0 to 9 of 114, 54, 52, 39, 60, 64, 53, 53, 37 and 34, which sum to the stated sample of 560 studies, and the text confirms 114 for endings in zero. Under the stated equal-likelihood null the expected count is 56 per ending, giving a chi-square of 82.4286, not 108.475, a difference of 26.0464. The corrected value is still far above the 27.877 critical value at the 0.001 level for 9 degrees of freedom (p is about 5.3e-14), so rejecting the null and the main conclusion about excess multiples of ten do not change, but the reported strength of evidence is misstated.

**Evidence Anchors:**
- **Location:** Section 3 Results, paragraph after Figure 2 (`text`)
> A Chi-squared "goodness-of-fit" test16 was then used to test the null hypothesis
> that samples used in qualitative studies are equally likely to end on any integer.
> Results from the test indicate that Chi-square = 108.475; p=0.000, as a result the
> null hypothesis is rejected17. [35]
- **Location:** Section 3 Results, Figure 2 caption (`text`)
> Figure 2: Number of studies with a sample ending in each integer [34]
- **Location:** Section 3 Results, discussion of Figure 1 (`text`)
> the sample sizes ending in a zero account (i.e. studies with 10, 20, 30
> participants etc.) for 114 of the studies in the sample.

**Math / Logic Trace:**

Figure 2 counts (0-9): 114, 54, 52, 39, 60, 64, 53, 53, 37, 34; sum = 560. Expected under the paper's stated null = 560/10 = 56 per ending. Contributions (observed-56)^2/56 are 60.0714, 0.0714, 0.2857, 5.1607, 0.2857, 1.1429, 0.1607, 0.1607, 6.4464 and 8.6429, summing to 82.4286. Reported 108.475 minus 82.4286 = 26.0464. Expected counts proportional to how many integers from 1 to 95 end in each digit (9 for endings 0, 6, 7, 8, 9 and 10 for endings 1-5) give 90.15, also not 108.475, as shown in the verification script.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3 reports Chi-square = 108.475 (p=0.000) for the test that sample sizes are equally likely to end on any digit. Figure 2 prints counts for endings 0 to 9 of 114, 54, 52, 39, 60, 64, 53, 53, 37 and 34, which sum to the stated sample of 560 studies, and the text confirms 114 for endings in zero. Under the stated equal-likelihood null the expected count is 56 per ending, giving a chi-square of 82.4286, not 108.475, a difference of 26.0464. The corrected value is still far above the 27.877 critical value at the 0.001 level for 9 degrees of freedom (p is about 5.3e-14), so rejecting the null and the main conclusion about excess multiples of ten do not change, but the reported strength of evidence is misstated.
  - **Anchor (Section 3 Results, paragraph after Figure 2, `text`):**
    > A Chi-squared "goodness-of-fit" test16 was then used to test the null hypothesis
    > that samples used in qualitative studies are equally likely to end on any integer.
    > Results from the test indicate that Chi-square = 108.475; p=0.000, as a result the
    > null hypothesis is rejected17. [35]
  - **Anchor (Section 3 Results, Figure 2 caption, `text`):**
    > Figure 2: Number of studies with a sample ending in each integer [34]
  - **Anchor (Section 3 Results, discussion of Figure 1, `text`):**
    > the sample sizes ending in a zero account (i.e. studies with 10, 20, 30
    > participants etc.) for 114 of the studies in the sample.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** CONSENSUS_FLAW. I independently read the Figure 2 bars as printed: 114, 54, 52, 39, 60, 64, 53, 53, 37, 34 for endings 0-9, summing to 560. Under the paper's stated null (equally likely to end on any integer) the expected count is 56 per ending, and sum((observed-56)^2/56) = 82.4286, not the reported 108.475 (difference 26.0464). Footnotes 16-17 give only generic definitions of the test and null hypothesis, with no alternative expected counts or exclusion that could produce 108.475; expected counts proportional to how many integers 1-95 end in each digit give 90.15, also not 108.475. The Discussion repeats the conclusion but not the value. The corrected 82.43 still far exceeds the 27.877 critical value (df=9, alpha=0.001; p about 5.3e-14), so rejection of the null stands, but the reported statistic is wrong.
  - **Anchor (Section 3 Results, paragraph after Figure 2, `text`):**
    > A Chi-squared "goodness-of-fit" test16 was then used to test the null hypothesis
    > that samples used in qualitative studies are equally likely to end on any integer.
    > Results from the test indicate that Chi-square = 108.475; p=0.000, as a result the
    > null hypothesis is rejected17. [35]
  - **Anchor (Section 3 Results, Figure 2 caption, `text`):**
    > Figure 2: Number of studies with a sample ending in each integer [34]
  - **Anchor (Section 3 Results, discussion of Figure 1, `text`):**
    > the sample sizes ending in a zero account (i.e. studies with 10, 20, 30
    > participants etc.) for 114 of the studies in the sample.

### [MEDIUM] Figure 1 stops at sample size 55 and omits larger studies (`tkt_7aa6c9ec1fe7`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Figure 1 is presented as showing how many studies used each individual sample size, and the text and Table 1 give an overall range of 1 to 95 participants. As printed, Figure 1 has 55 bars for sample sizes 1 to 55 only. Their labels sum to 501 studies, leaving 59 studies (10.5% of the 560) with sizes 56 to 95 unplotted, with no axis break or note in the figure. The surrounding text even discusses size 60 in the 60-69 range, which cannot be seen in the figure as printed. The peaks at 20, 30 and 40 and the statistics reported in the text appear to use the full sample, so the main multiples-of-ten pattern is still visible, but the published chart is incomplete and understates the right-hand tail.

**Evidence Anchors:**
- **Location:** Section 3 Results, Figure 1 caption (`text`)
> Figure 1: Number of studies by each individual sample size [31]
- **Location:** Section 3 Results, Table 1 discussion (`text`)
> Table 1 shows that the overall range of the numbers of participants used was
> from 95 (using a case study approach) to 1 (also using a case study and a life
> history approach).
- **Location:** Section 3 Results, discussion of Figure 1 pattern (`text`)
> continues with the prevalence of studies using 50 and 60 as their sample size
> comparative to the numbers around them (i.e. 50 is the most prevalent sample
> size with samples using any number from 50-59, and the same for 60).

**Math / Logic Trace:**

Figure 1 bar labels for sizes 1-55 sum to 501 (verification script lists all 55 labels in order). Stated total sample = 560, so 560-501 = 59 studies are missing from the chart, i.e. 59/560 = 10.5%. The stated overall maximum is 95, well above the figure's last plotted size of 55, confirming sizes 56-95 are omitted without any note.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Figure 1 is presented as showing how many studies used each individual sample size, and the text and Table 1 give an overall range of 1 to 95 participants. As printed, Figure 1 has 55 bars for sample sizes 1 to 55 only. Their labels sum to 501 studies, leaving 59 studies (10.5% of the 560) with sizes 56 to 95 unplotted, with no axis break or note in the figure. The surrounding text even discusses size 60 in the 60-69 range, which cannot be seen in the figure as printed. The peaks at 20, 30 and 40 and the statistics reported in the text appear to use the full sample, so the main multiples-of-ten pattern is still visible, but the published chart is incomplete and understates the right-hand tail.
  - **Anchor (Section 3 Results, Figure 1 caption, `text`):**
    > Figure 1: Number of studies by each individual sample size [31]
  - **Anchor (Section 3 Results, Table 1 discussion, `text`):**
    > Table 1 shows that the overall range of the numbers of participants used was
    > from 95 (using a case study approach) to 1 (also using a case study and a life
    > history approach).
  - **Anchor (Section 3 Results, discussion of Figure 1 pattern, `text`):**
    > continues with the prevalence of studies using 50 and 60 as their sample size
    > comparative to the numbers around them (i.e. 50 is the most prevalent sample
    > size with samples using any number from 50-59, and the same for 60).
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** CONSENSUS_FLAW. Figure 1 as printed has bars only for individual sample sizes 1 to 55 (axis ends at 55); its 55 bar labels sum to 501 studies, leaving 560-501=59 studies (10.5%) with sizes 56-95 unplotted. The text and Table 1 give an overall range of 1 to 95 and even discuss prevalence at size 60 in the 60-69 range, yet there is no axis break, truncation note, caption qualification, footnote or Discussion remark explaining the omission. The visible peaks at 20, 30 and 40 remain, but the published chart is incomplete and hides the right-hand tail, exactly as ticketed.
  - **Anchor (Section 3 Results, Figure 1 caption, `text`):**
    > Figure 1: Number of studies by each individual sample size [31]
  - **Anchor (Section 3 Results, Table 1 discussion, `text`):**
    > Table 1 shows that the overall range of the numbers of participants used was
    > from 95 (using a case study approach) to 1 (also using a case study and a life
    > history approach).
  - **Anchor (Section 3 Results, discussion of Figure 1 pattern, `text`):**
    > continues with the prevalence of studies using 50 and 60 as their sample size
    > comparative to the numbers around them (i.e. 50 is the most prevalent sample
    > size with samples using any number from 50-59, and the same for 60).

### [LOW] Ethnomethodology row in Table 1 is internally impossible for two studies (`tkt_a114787aa962`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Ethnomethodology row of Table 1 lists 2 included studies, with highest size 55, lowest size 11, mean 31, median 31 and standard deviation 27.6. With exactly two integer sample sizes the two values must be 11 and 55, so the mean and median must both be 33, not 31. Their sample standard deviation would be 31.1 and their population standard deviation 22.0, neither of which is the reported 27.6. The row cannot be correct as printed under either convention. This group contains only 2 studies and the overall Table 1 totals still reconstruct to the reported overall mean and standard deviation, so the main findings are unaffected.

**Evidence Anchors:**
- **Location:** Section 3 Results, Table 1 Ethnomethodology row (`text`)
> | Ethno-
> methodolgy | 7 | 2 | 55 | 11 | - | 31 | 31 | 27.6 |
- **Location:** Section 3 Results, Table 1 column headings (`text`)
> |  |  |  | High | Low | Mode | Mean | Medi
> an | St.
> Dev. |

**Math / Logic Trace:**

n=2, high=55, low=11 forces the values to be {11, 55}. Mean = (11+55)/2 = 33 and median = 33, contradicting reported mean 31 and median 31. Squared deviations from 33 sum to 484; sample standard deviation = sqrt(484/1) = 31.11 and population standard deviation = sqrt(484/2) = 22.00, contradicting reported 27.6.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Ethnomethodology row of Table 1 lists 2 included studies, with highest size 55, lowest size 11, mean 31, median 31 and standard deviation 27.6. With exactly two integer sample sizes the two values must be 11 and 55, so the mean and median must both be 33, not 31. Their sample standard deviation would be 31.1 and their population standard deviation 22.0, neither of which is the reported 27.6. The row cannot be correct as printed under either convention. This group contains only 2 studies and the overall Table 1 totals still reconstruct to the reported overall mean and standard deviation, so the main findings are unaffected.
  - **Anchor (Section 3 Results, Table 1 Ethnomethodology row, `text`):**
    > | Ethno-
    > methodolgy | 7 | 2 | 55 | 11 | - | 31 | 31 | 27.6 |
  - **Anchor (Section 3 Results, Table 1 column headings, `text`):**
    > |  |  |  | High | Low | Mode | Mean | Medi
    > an | St.
    > Dev. |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** CONSENSUS_FLAW. The Ethnomethodology row (confirmed in the printed Table 1, not only the parsed text) lists 2 included studies, High 55, Low 11, Mean 31, Median 31, St.Dev. 27.6. With n=2 the only two values must be 11 and 55, forcing mean=median=33, not 31. Their sample SD would be 31.1 and population SD 22.0, neither equal to the reported 27.6. No footnote redefines the columns for this row. The group has only 2 studies and the overall weighted mean/SD still reconstruct to about 31/18.7, so the main findings are unaffected, but the row is impossible as printed.
  - **Anchor (Section 3 Results, Table 1 Ethnomethodology row, `text`):**
    > | Ethno-
    > methodolgy | 7 | 2 | 55 | 11 | - | 31 | 31 | 27.6 |
  - **Anchor (Section 3 Results, Table 1 column headings, `text`):**
    > |  |  |  | High | Low | Mode | Mean | Medi
    > an | St.
    > Dev. |

### [LOW] Symbolic interactionism highest and lowest sizes are reversed in Table 1 (`tkt_0090127d8ee8`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Symbolic interactionism row of Table 1 lists a highest sample size of 4 and a lowest sample size of 87, with mean 33 and median 28 for 12 studies. A highest value cannot be below the lowest value, and a mean of 33 cannot be above a highest value of 4 or below a lowest value of 87. The row is impossible as printed and the two range figures appear transposed (highest 87, lowest 4 would be compatible with the reported mean and median). The overall Table 1 range of 1 to 95 and the main conclusions are unaffected.

**Evidence Anchors:**
- **Location:** Section 3 Results, Table 1 Symbolic interactionism row (`text`)
> | Symbolic
> interactionism | 22 | 12 | 4 | 87 | - | 33 | 28 | 26.5 |
- **Location:** Section 3 Results, Table 1 column headings (`text`)
> |  |  |  | High | Low | Mode | Mean | Medi
> an | St.
> Dev. |

**Math / Logic Trace:**

Printed high=4, low=87 violates high >= low. Reported mean=33 satisfies 33 > 4 (above the printed high) and 33 < 87 (below the printed low), and reported median=28 > 4 likewise. A group mean must lie between the group's lowest and highest values, so the printed range cannot coexist with the printed mean and median.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Symbolic interactionism row of Table 1 lists a highest sample size of 4 and a lowest sample size of 87, with mean 33 and median 28 for 12 studies. A highest value cannot be below the lowest value, and a mean of 33 cannot be above a highest value of 4 or below a lowest value of 87. The row is impossible as printed and the two range figures appear transposed (highest 87, lowest 4 would be compatible with the reported mean and median). The overall Table 1 range of 1 to 95 and the main conclusions are unaffected.
  - **Anchor (Section 3 Results, Table 1 Symbolic interactionism row, `text`):**
    > | Symbolic
    > interactionism | 22 | 12 | 4 | 87 | - | 33 | 28 | 26.5 |
  - **Anchor (Section 3 Results, Table 1 column headings, `text`):**
    > |  |  |  | High | Low | Mode | Mean | Medi
    > an | St.
    > Dev. |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** CONSENSUS_FLAW. The Symbolic interactionism row (confirmed in the printed Table 1) lists High 4 and Low 87 with Mean 33 and Median 28 for 12 studies. High cannot be below Low, and a mean/median must lie between the group's lowest and highest values, whereas 33 and 28 are both above the printed High of 4 and below the printed Low of 87. Transposing the two range figures (High 87, Low 4) would be compatible with the mean and median. No footnote or text explains a different column order for this row, so the reversal stands as a minor flaw.
  - **Anchor (Section 3 Results, Table 1 Symbolic interactionism row, `text`):**
    > | Symbolic
    > interactionism | 22 | 12 | 4 | 87 | - | 33 | 28 | 26.5 |
  - **Anchor (Section 3 Results, Table 1 column headings, `text`):**
    > |  |  |  | High | Low | Mode | Mean | Medi
    > an | St.
    > Dev. |

### [LOW] Text undercounts approaches that returned no studies in Table 1 (`tkt_700b9678fac0`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3 states that seven of the 26 TESCH approaches returned no studies fitting the search criteria, with a further one returning none after the inclusion criteria were applied. Counting the found column of the paper's own Table 1, nine approaches have zero found: Ecological Psychology, Educational ethnography, Education connoisseurship, Ethnoscience, Event structure, Heuristic research, Reflective phenomenology, Structural ethnography and Transcendental realism. Holistic ethnography (1 found, 0 included) is the separate further case with none in the final sample. The correct count from the table is therefore nine with none found plus one found-but-none-included, i.e. ten with none in the final sample, not seven plus one. The totals of 2,533 found and 560 included still reconcile, so the main findings are unaffected.

**Evidence Anchors:**
- **Location:** Section 3 Results, discussion of Table 1 by approach (`text`)
> Of the
> 26 approaches identified by TESCH, seven did not return any studies that fitted
> the search criteria, and a further one did not return any studies into the sample
> once the inclusion criteria were applied.
- **Location:** Section 3 Results, Table 1 Holistic ethnography row (`text`)
> | Holistic
> ethnography | 1 | 0 | - | - | - | - | - | - |
- **Location:** Section 3 Results, Table 1 TOTAL row (`text`)
> | TOTAL | 2533 | 560 | 95 | 1 | 30 | 31 | 28 | 18.7 |

**Math / Logic Trace:**

Table 1 found counts for the 26 approaches contain nine zeros (listed in the summary and printed by the verification script), and exactly one approach with found > 0 but included = 0 (Holistic ethnography, 1 found, 0 included). Nine plus one = 10 approaches contribute no included studies. The text's seven plus one = 8 contradicts the table's 9 plus 1 = 10, while the column sums 2,533 and 560 match the TOTAL row.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3 states that seven of the 26 TESCH approaches returned no studies fitting the search criteria, with a further one returning none after the inclusion criteria were applied. Counting the found column of the paper's own Table 1, nine approaches have zero found: Ecological Psychology, Educational ethnography, Education connoisseurship, Ethnoscience, Event structure, Heuristic research, Reflective phenomenology, Structural ethnography and Transcendental realism. Holistic ethnography (1 found, 0 included) is the separate further case with none in the final sample. The correct count from the table is therefore nine with none found plus one found-but-none-included, i.e. ten with none in the final sample, not seven plus one. The totals of 2,533 found and 560 included still reconcile, so the main findings are unaffected.
  - **Anchor (Section 3 Results, discussion of Table 1 by approach, `text`):**
    > Of the
    > 26 approaches identified by TESCH, seven did not return any studies that fitted
    > the search criteria, and a further one did not return any studies into the sample
    > once the inclusion criteria were applied.
  - **Anchor (Section 3 Results, Table 1 Holistic ethnography row, `text`):**
    > | Holistic
    > ethnography | 1 | 0 | - | - | - | - | - | - |
  - **Anchor (Section 3 Results, Table 1 TOTAL row, `text`):**
    > | TOTAL | 2533 | 560 | 95 | 1 | 30 | 31 | 28 | 18.7 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** CONSENSUS_FLAW. Counting the found column of Table 1 gives nine approaches with zero found (Ecological Psychology, Educational ethnography, Education connoisseurship, Ethnoscience, Event structure, Heuristic research, Reflective phenomenology, Structural ethnography, Transcendental realism), plus Holistic ethnography with 1 found and 0 included. The text's seven-with-none-found plus one-further-with-none-included therefore contradicts the table's nine plus one (ten contributing no included studies). The Method and table headings distinguish studies found from studies after inclusion criteria, and no footnote redefines the search criteria; the column totals 2533 and 560 do reconcile, so this is a text-count error only.
  - **Anchor (Section 3 Results, discussion of Table 1 by approach, `text`):**
    > Of the
    > 26 approaches identified by TESCH, seven did not return any studies that fitted
    > the search criteria, and a further one did not return any studies into the sample
    > once the inclusion criteria were applied.
  - **Anchor (Section 3 Results, Table 1 Holistic ethnography row, `text`):**
    > | Holistic
    > ethnography | 1 | 0 | - | - | - | - | - | - |
  - **Anchor (Section 3 Results, Table 1 TOTAL row, `text`):**
    > | TOTAL | 2533 | 560 | 95 | 1 | 30 | 31 | 28 | 18.7 |

### [LOW] Percentage said to lie under 50 actually counts sizes of exactly 50 (`tkt_ff3f8944ba30`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The guideline comparison reports that 85% of studies met Ritchie et al.'s assertion that qualitative samples often lie under 50. From the Figure 1 counts, sample sizes 1 to 49 sum to 466 studies, which is 83.2% of 560, while adding the 10 studies of exactly 50 gives 476, which is exactly 85.0%. The reported 85% therefore matches counting sizes of 50 or under, not under 50. The neighbouring guideline percentages in the same bullet do check out from the same counts (186 studies of 20 or under = 33.2%, 251 of 25 or under = 44.8%, and 446 of 15 or over = 79.6%), so this is a localised boundary error in one secondary comparison and does not affect the main conclusion.

**Evidence Anchors:**
- **Location:** Section 3 Results, guideline comparison bullets (`text`)
> Finally, 85% met RITCHIE et al.'s
> (2003) assertion that qualitative samples "often lie under 50" (p.84). [41]
- **Location:** Section 3 Results, Figure 1 caption (`text`)
> Figure 1: Number of studies by each individual sample size [31]
- **Location:** Abstract (`text`)
> Five hundred and sixty studies were
> identified that fitted the inclusion criteria.

**Math / Logic Trace:**

Figure 1 counts for sizes 1-49 sum to 466; 466/560 = 83.2%. Size 50 contributes 10 studies, so sizes 1-50 sum to 476; 476/560 = 85.0%, exactly the reported percentage. Studies of exactly 50 do not lie under 50, so the under-50 share should be reported as about 83%, not 85%.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The guideline comparison reports that 85% of studies met Ritchie et al.'s assertion that qualitative samples often lie under 50. From the Figure 1 counts, sample sizes 1 to 49 sum to 466 studies, which is 83.2% of 560, while adding the 10 studies of exactly 50 gives 476, which is exactly 85.0%. The reported 85% therefore matches counting sizes of 50 or under, not under 50. The neighbouring guideline percentages in the same bullet do check out from the same counts (186 studies of 20 or under = 33.2%, 251 of 25 or under = 44.8%, and 446 of 15 or over = 79.6%), so this is a localised boundary error in one secondary comparison and does not affect the main conclusion.
  - **Anchor (Section 3 Results, guideline comparison bullets, `text`):**
    > Finally, 85% met RITCHIE et al.'s
    > (2003) assertion that qualitative samples "often lie under 50" (p.84). [41]
  - **Anchor (Section 3 Results, Figure 1 caption, `text`):**
    > Figure 1: Number of studies by each individual sample size [31]
  - **Anchor (Abstract, `text`):**
    > Five hundred and sixty studies were
    > identified that fitted the inclusion criteria.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** CONSENSUS_FLAW. From the Figure 1 counts, sizes 1-49 sum to 466 studies = 83.2% of 560, while size 50 contributes 10 studies, giving 476 = 85.0% for sizes 50 or under - exactly the reported percentage. The quoted guideline is that samples 'often lie under 50', so studies of exactly 50 should not be counted as under 50. The Discussion's contrast with studies using 'more than 50' shows the author operationalised the threshold as 50-or-under, but that does not make the under-50 statement correct. Neighbouring checks from the same counts pass (20 or under: 186 = 33.2%; 25 or under: 251 = 44.8%; 15 or over: 446 = 79.6%), confirming the Figure 1 counts and localising the error to this boundary.
  - **Anchor (Section 3 Results, guideline comparison bullets, `text`):**
    > Finally, 85% met RITCHIE et al.'s
    > (2003) assertion that qualitative samples "often lie under 50" (p.84). [41]
  - **Anchor (Section 3 Results, Figure 1 caption, `text`):**
    > Figure 1: Number of studies by each individual sample size [31]
  - **Anchor (Abstract, `text`):**
    > Five hundred and sixty studies were
    > identified that fitted the inclusion criteria.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
