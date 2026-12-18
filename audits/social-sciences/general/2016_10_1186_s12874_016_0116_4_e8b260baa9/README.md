# Audit Report: A scoping review on the conduct and reporting of scoping reviews

## Executive Summary

- **Paper ID:** `10_1186_s12874_016_0116_4_e8b260baa9`
- **Status:** `completed`
- **Authors:** Andrea C. Tricco, Erin Lillie, Wasifa Zarin, Kelly Kathleen O’Brien, Heather L. Colquhoun, Monika Kastner, Danielle Elaine Levac, Carmen Ng, Jane Pearson Sharpe, Katherine Wilson, Meghan Kenny, Rachel Warren, Charlotte Wilson, Henry T. Stelfox, Sharon Elizabeth Straus
- **Year:** 2016
- **Venue:** BMC Medical Research Methodology
- **Discipline:** Social Sciences
- **DOI:** `10.1186/s12874-016-0116-4`
- **PMCID:** `PMC4746911`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Descriptive scoping review (Arksey and O'Malley / Joanna Briggs Institute framework) with frequency counts and qualitative content analysis; no causal identification strategy
- **Generated At:** 2026-12-18 01:17:39 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 4 total (4 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 5 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 1 |
| Total Tickets | 6 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract (Results); Results: Literature search and Study characteristics; Table 1] (Tables: Table 1): Of 1525 citations searched, 516 articles were included, of which 494 were scoping reviews disseminated between 1999 and 2014, with 45% published after 2012 and yearly counts increasing in recent years.
  > The 494 scoping reviews were disseminated between 1999 and 2014, with 45 % published after 2012.
- **`C2`** [Abstract (Results); Results: Methodological conduct of the scoping reviews and Scoping review conduct compared with the Joanna Briggs Institute Guidance; Tables 2-3] (Tables: Table 2, Table 3): Compliance with Joanna Briggs Institute guidance was low: only 13% reported an a priori protocol, about one-third used two reviewers at each stage, 43% used a pre-defined charting form, and 47% presented a study flow diagram.
  > screening, 30 % used two reviewers for data charting, and 43 % used a pre-defined charting form.
- **`C3`** [Abstract (Results); Results: Study characteristics; Table 1] (Tables: Table 1): The included scoping reviews were mainly conducted in North America (53%) or Europe (38%), 64% reported a public source of funding, and they included on average 118 studies (range 1 to 2600).
  > funding (64 %). The number of studies included in the scoping reviews ranged from 1 to 2600 (mean of 118).
- **`C4`** [Results: Methodological conduct of the scoping reviews and Knowledge translation activities; Tables 2 and 4] (Tables: Table 2, Table 4): Scoping reviews were mainly used to identify evidence gaps (85%) and future research opportunities (84%), strengths and limitations (69%), and policy or practice implications (54%); only 12% recommended a future systematic review, 1% conducted a meta-analysis, and 21% a formal qualitative analysis. Main target audiences were researchers (89%), healthcare professionals (84%), and government authorities and policy-makers (53%).
  > identified evidence gaps (85 %), future research opportunities (84 %), strengths and limitations (69 %), and implications for policy or practice (54 %).
- **`C5`** [Abstract (Results and Conclusion); Results: Reporting guidance and quality of reporting; Conclusions]: The authors conclude there is a need for a guideline to standardize scoping review reporting, after identifying no guidelines for reporting scoping reviews and no studies that assessed the quality of scoping review reporting.
  > there is need for a guideline to standardize reporting.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_19124b92e681` | `sample_drift` | `HIGH` | sec:methods_5 | max_N=494 | min_analysis_N=48 (-446, -90.3%) | Unexplained sample size drop from 494 (sec:methods_4) to 48 (sec:methods_5): drop of 446 observations (90.3%) with no nearby exclusion/attrition explanation. (`N = 494 (sec:methods_4) -> 48 participants (sec:methods_5)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 5)

### [HIGH] Two-reviewer percentages count a verifier as an independent second reviewer (`tkt_107c80233646`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Abstract reports that 36% used two reviewers for selecting citations, 29% for full-text screening and 30% for data charting, and the Results text describes missing independent dual screening as 64% and 71%. Table 3 separates at least two independent reviewers (167, 133 and 108 reviews; 34%, 27% and 22%) from one reviewer plus one verifier (10, 11 and 43 reviews). The abstract percentages only match, for the first two stages, if the verifier group is added to the independent group, and even then data charting is 151/494 = 30.6%, not 30% by normal rounding. Counting a verifier as an independent second reviewer inflates especially data charting, from 22% independent dual charting to a claimed 30%. Compliance was still low under either definition, so the overall need-for-better-reporting conclusion survives, but the size of the gap to the guidance is distorted.

**Evidence Anchors:**
- **Location:** Abstract, Results (`text`)
> use of a protocol, 36 % used two reviewers for selecting citations for inclusion, 29 % used two reviewers for full-text
- **Location:** Abstract, Results (`text`)
> screening, 30 % used two reviewers for data charting, and 43 % used a pre-defined charting form.
- **Location:** Table 3 Review process, at-least-two-independent-reviewers row (`table`)
> reviewers | 167 (34 %) | 133 (27 %) | 108 (22 %) |
- **Location:** Table 3 Review process, one reviewer and one verifier row (`table`)
> verifier | 10 (2 %) | 11 (2 %) | 43 (9 %) |
- **Location:** Results, Scoping review conduct compared with the Joanna Briggs Institute Guidance (`text`)
> reviewers independently screen titles/abstracts (missing
- **Location:** Results, Scoping review conduct compared with the Joanna Briggs Institute Guidance (`text`)
> in 64 %) and screen full-text articles (missing in 71 %),

**Math / Logic Trace:**

Table 3 denominator is 494. Independent-only: 167/494=33.81%->34%, 133/494=26.92%->27%, 108/494=21.86%->22%. Adding the verifier row: (167+10)/494=35.83%->36%, (133+11)/494=29.15%->29%, (108+43)/494=30.57%->31% (abstract says 30%). Independent-only missing: 100-33.81=66.19% and 100-26.92=73.08%, not the text values 64% and 71%, which are 100 minus the abstract (verifier-inclusive) percentages. Hence the abstract and guidance-comparison text do not use the Table 3 independent-reviewer definition they invoke.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Abstract reports that 36% used two reviewers for selecting citations, 29% for full-text screening and 30% for data charting, and the Results text describes missing independent dual screening as 64% and 71%. Table 3 separates at least two independent reviewers (167, 133 and 108 reviews; 34%, 27% and 22%) from one reviewer plus one verifier (10, 11 and 43 reviews). The abstract percentages only match, for the first two stages, if the verifier group is added to the independent group, and even then data charting is 151/494 = 30.6%, not 30% by normal rounding. Counting a verifier as an independent second reviewer inflates especially data charting, from 22% independent dual charting to a claimed 30%. Compliance was still low under either definition, so the overall need-for-better-reporting conclusion survives, but the size of the gap to the guidance is distorted.
  - **Anchor (Abstract, Results, `text`):**
    > use of a protocol, 36 % used two reviewers for selecting citations for inclusion, 29 % used two reviewers for full-text
  - **Anchor (Abstract, Results, `text`):**
    > screening, 30 % used two reviewers for data charting, and 43 % used a pre-defined charting form.
  - **Anchor (Table 3 Review process, at-least-two-independent-reviewers row, `table`):**
    > reviewers | 167 (34 %) | 133 (27 %) | 108 (22 %) |
  - **Anchor (Table 3 Review process, one reviewer and one verifier row, `table`):**
    > verifier | 10 (2 %) | 11 (2 %) | 43 (9 %) |
  - **Anchor (Results, Scoping review conduct compared with the Joanna Briggs Institute Guidance, `text`):**
    > reviewers independently screen titles/abstracts (missing
  - **Anchor (Results, Scoping review conduct compared with the Joanna Briggs Institute Guidance, `text`):**
    > in 64 %) and screen full-text articles (missing in 71 %),
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed from Table 3 (N=494): independent-only shares are 167/494=33.8%, 133/494=26.9% and 108/494=21.9%, matching the table's 34%, 27% and 22%. The abstract's 36%, 29% and 30% are reproduced only by adding the separate '1 reviewer & 1 verifier' row (177/494=35.8%, 144/494=29.2%, 151/494=30.6%; the last rounds to 31%, not 30%). The guidance-comparison text invokes reviewers screening 'independently' yet gives missing values 64% and 71%, i.e. 100 minus the verifier-inclusive abstract percentages, not the independent-only complements (66% and 73%). No discussion, footnote, appendix description or table note in the workspace defines a verifier as an independent second reviewer. The flaw is therefore confirmed; it overstates independent dual review (especially data charting, 22% vs a claimed 30%) without overturning the qualitative low-compliance conclusion.
  - **Anchor (Abstract, Results, `text`):**
    > use of a protocol, 36 % used two reviewers for selecting citations for inclusion, 29 % used two reviewers for full-text
  - **Anchor (Abstract, Results, `text`):**
    > screening, 30 % used two reviewers for data charting, and 43 % used a pre-defined charting form.
  - **Anchor (Table 3 Review process, at-least-two-independent-reviewers row, `table`):**
    > reviewers | 167 (34 %) | 133 (27 %) | 108 (22 %) |
  - **Anchor (Table 3 Review process, one reviewer and one verifier row, `table`):**
    > verifier | 10 (2 %) | 11 (2 %) | 43 (9 %) |
  - **Anchor (Results, Scoping review conduct compared with the Joanna Briggs Institute Guidance, `text`):**
    > reviewers independently screen titles/abstracts (missing
  - **Anchor (Results, Scoping review conduct compared with the Joanna Briggs Institute Guidance, `text`):**
    > in 64 %) and screen full-text articles (missing in 71 %),

### [MEDIUM] Patient target-audience percentage in the text confuses the count with the percent (`tkt_28a62c8831ea`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the Knowledge translation activities section the text lists the main target audiences as researchers 89%, healthcare professionals 84%, policy-makers 53%, and patients 27%, citing Table 4. Table 4 (n=494) lists Patients and Community Members as 27 (5%). Twenty-seven is the count, not the percent: 27/494 is 5.5%, rounded to 5% in the table. The text therefore overstates patient/community targeting about five-fold, although this secondary audience result does not drive the paper's main conclusion about reporting guidance.

**Evidence Anchors:**
- **Location:** Results, Knowledge translation activities (`text`)
> and policy-makers (53 %), and patients (27 %; Table 4).
- **Location:** Table 4 Target audience(s) (`table`)
> | Patients and Community Members | 27 (5 %) |
- **Location:** Table 4 Target audience(s), header (`table`)
> (n = 494) | Count (%) |

**Math / Logic Trace:**

27/494*100 = 5.47%, which rounds to the table value 5%. The text value 27% would require about 133 reviews (0.27*494=133.4), not 27. The discrepancy is exactly the count copied into a percent position.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the Knowledge translation activities section the text lists the main target audiences as researchers 89%, healthcare professionals 84%, policy-makers 53%, and patients 27%, citing Table 4. Table 4 (n=494) lists Patients and Community Members as 27 (5%). Twenty-seven is the count, not the percent: 27/494 is 5.5%, rounded to 5% in the table. The text therefore overstates patient/community targeting about five-fold, although this secondary audience result does not drive the paper's main conclusion about reporting guidance.
  - **Anchor (Results, Knowledge translation activities, `text`):**
    > and policy-makers (53 %), and patients (27 %; Table 4).
  - **Anchor (Table 4 Target audience(s), `table`):**
    > | Patients and Community Members | 27 (5 %) |
  - **Anchor (Table 4 Target audience(s), header, `table`):**
    > (n = 494) | Count (%) |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed: Table 4 (n=494) lists Patients and Community Members as 27 (5%), and 27/494 = 5.47% -> 5%. The Results text cites Table 4 yet states patients (27%), copying the count into the percent position; 27% of 494 would require about 133 reviews. No footnote, discussion passage or appendix text in the workspace offers a different patient-target denominator that would reconcile 27%. Confirmed as a localized overstatement of patient/community targeting; it does not drive the main reporting-guideline conclusion.
  - **Anchor (Results, Knowledge translation activities, `text`):**
    > and policy-makers (53 %), and patients (27 %; Table 4).
  - **Anchor (Table 4 Target audience(s), `table`):**
    > | Patients and Community Members | 27 (5 %) |
  - **Anchor (Table 4 Target audience(s), header, `table`):**
    > (n = 494) | Count (%) |

### [MEDIUM] Literature-search flow in the text leaves seven full-text papers unaccounted for (`tkt_c1c9caf2e140`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Results text says 874 potentially relevant full-text papers were screened, then lists 346 exclusions for not being a methodology paper or scoping review, 3 for not being related to human health and 2 for not being written in English, and then says 516 papers were included. Those listed exclusions total 351, and 874-351=523, seven more than the stated included total. The included total itself is corroborated elsewhere by its breakdown (494 scoping reviews plus 18 companion reports plus 4 development papers), so this appears to be an incomplete flow accounting in the text rather than a different analytic sample, but seven papers are unexplained by the numbers as written.

**Evidence Anchors:**
- **Location:** Results, Literature search (`text`)
> After screening 874 potentially relevant full-text papers,
- **Location:** Results, Literature search (`text`)
> 346 were excluded for not being a methodology paper or
- **Location:** Results, Literature search (`text`)
> scoping review, 3 were excluded for not being related to
- **Location:** Results, Literature search (`text`)
> human health, and 2 were excluded for not being written
- **Location:** Results, Literature search (`text`)
> in English. Subsequently, 516 papers were included (full

**Math / Logic Trace:**

874 - 346 - 3 - 2 = 523. The text then states 516 included. 523-516=7 papers are not accounted for by the three exclusion reasons listed in that passage.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Results text says 874 potentially relevant full-text papers were screened, then lists 346 exclusions for not being a methodology paper or scoping review, 3 for not being related to human health and 2 for not being written in English, and then says 516 papers were included. Those listed exclusions total 351, and 874-351=523, seven more than the stated included total. The included total itself is corroborated elsewhere by its breakdown (494 scoping reviews plus 18 companion reports plus 4 development papers), so this appears to be an incomplete flow accounting in the text rather than a different analytic sample, but seven papers are unexplained by the numbers as written.
  - **Anchor (Results, Literature search, `text`):**
    > After screening 874 potentially relevant full-text papers,
  - **Anchor (Results, Literature search, `text`):**
    > 346 were excluded for not being a methodology paper or
  - **Anchor (Results, Literature search, `text`):**
    > scoping review, 3 were excluded for not being related to
  - **Anchor (Results, Literature search, `text`):**
    > human health, and 2 were excluded for not being written
  - **Anchor (Results, Literature search, `text`):**
    > in English. Subsequently, 516 papers were included (full
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed the passage arithmetic: 874 full-text papers screened minus the three listed exclusion reasons (346 + 3 + 2 = 351) leaves 523, not the subsequently stated 516 included papers, a gap of 7. Overlapping exclusion reasons cannot explain a shortfall in this direction (overlap would leave more, not fewer, papers). I found no additional exclusion category in the Results text, tables, discussion, limitations or footnote/appendix material in the workspace that accounts for the missing seven. The included total is corroborated by its own breakdown elsewhere (494 + 18 + 4 = 516), so this is an incomplete/unreconciled flow accounting in the text as written, as the ticket states, rather than evidence of a different analytic sample.
  - **Anchor (Results, Literature search, `text`):**
    > After screening 874 potentially relevant full-text papers,
  - **Anchor (Results, Literature search, `text`):**
    > 346 were excluded for not being a methodology paper or
  - **Anchor (Results, Literature search, `text`):**
    > scoping review, 3 were excluded for not being related to
  - **Anchor (Results, Literature search, `text`):**
    > human health, and 2 were excluded for not being written
  - **Anchor (Results, Literature search, `text`):**
    > in English. Subsequently, 516 papers were included (full

### [LOW] Both-types knowledge translation percentage in the text doubles the Table 2 value (`tkt_53510de5ded6`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Results text first correctly gives integrated knowledge translation as 6% and end-of-grant as 9%, then says six percent reported using both integrated and end-of-grant strategies. Table 2 lists the combined category Integrated and End-of-grant as 15 (3%), integrated-only as 28 (6%) and end-of-grant-only as 46 (9%) out of 494. The 6% attached to 'both' in the text is the integrated-only percentage, about double the correct 3% for both. Knowledge translation was uncommon under either number, so this localized error does not change the main conclusion.

**Evidence Anchors:**
- **Location:** Results, Knowledge translation activities (`text`)
> in 9 % of the reviews. Six percent of the scoping reviews
- **Location:** Results, Knowledge translation activities (`text`)
> reported using both integrated and end-of-grant knowledge translation strategies. The target audience for the
- **Location:** Table 2 Summary of scoping review methods, Knowledge Translation (`table`)
> 1 (0 %) | Knowledge Integrated and 15 (3 %)
- **Location:** Table 2 Summary of scoping review methods, Knowledge Translation (`table`)
> Integrated 28 (6 %)

**Math / Logic Trace:**

15/494*100=3.04%->3% (both category in Table 2). 28/494*100=5.67%->6% (integrated-only row). 46/494*100=9.31%->9% (end-of-grant-only row). The text assigns the integrated-only 6% to the both category; 6% of 494 is 29.6 reviews, roughly double the table count of 15 for both.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Results text first correctly gives integrated knowledge translation as 6% and end-of-grant as 9%, then says six percent reported using both integrated and end-of-grant strategies. Table 2 lists the combined category Integrated and End-of-grant as 15 (3%), integrated-only as 28 (6%) and end-of-grant-only as 46 (9%) out of 494. The 6% attached to 'both' in the text is the integrated-only percentage, about double the correct 3% for both. Knowledge translation was uncommon under either number, so this localized error does not change the main conclusion.
  - **Anchor (Results, Knowledge translation activities, `text`):**
    > in 9 % of the reviews. Six percent of the scoping reviews
  - **Anchor (Results, Knowledge translation activities, `text`):**
    > reported using both integrated and end-of-grant knowledge translation strategies. The target audience for the
  - **Anchor (Table 2 Summary of scoping review methods, Knowledge Translation, `table`):**
    > 1 (0 %) | Knowledge Integrated and 15 (3 %)
  - **Anchor (Table 2 Summary of scoping review methods, Knowledge Translation, `table`):**
    > Integrated 28 (6 %)
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed from Table 2 (n=494): the combined 'Integrated and End-of-grant' category is 15/494 = 3.04% -> 3%, integrated-only is 28/494 = 5.67% -> 6%, and end-of-grant-only is 46/494 = 9.31% -> 9%. The text correctly gives the latter two figures and then assigns the integrated-only 6% to using both strategies ('Six percent ... reported using both integrated and end-of-grant'), about double the table's both-category value; 6% of 494 is about 30 reviews, not 15. No footnote or appendix description in the workspace redefines the combined category to reconcile this. Confirmed as a localized error; knowledge translation was uncommon under either number.
  - **Anchor (Results, Knowledge translation activities, `text`):**
    > in 9 % of the reviews. Six percent of the scoping reviews
  - **Anchor (Results, Knowledge translation activities, `text`):**
    > reported using both integrated and end-of-grant knowledge translation strategies. The target audience for the
  - **Anchor (Table 2 Summary of scoping review methods, Knowledge Translation, `table`):**
    > 1 (0 %) | Knowledge Integrated and 15 (3 %)
  - **Anchor (Table 2 Summary of scoping review methods, Knowledge Translation, `table`):**
    > Integrated 28 (6 %)

### [LOW] Table 1 duration rows use a 494 denominator under a 516 header without saying so (`tkt_b21cc1bf48f7`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 1 is headed Study Characteristics (N=516), and its year, continent and funding rows each sum to 516. The Duration of review rows, however, are 23, 11, 7 and 453, which sum to 494, and their printed percentages (5%, 2%, 1% and 92%) match a 494 denominator, not 516: for example 453/494=91.7%->92%, whereas 453/516=87.8%->88%. The table does not label that the duration rows cover only the 494 scoping reviews rather than all 516 included articles, so a reader using the stated header would misread the not-reported share by about four percentage points. Duration reporting was rare either way, so the main findings are unaffected.

**Evidence Anchors:**
- **Location:** Table 1 Study characteristics, header (`table`)
> (N = 516) |  | Count (%) |
- **Location:** Table 1 Study characteristics, Duration of review (`table`)
> | Duration of review | <6 months | 23 (5 %) |
- **Location:** Table 1 Study characteristics, Duration of review (`table`)
> |  | 6–12 months | 11 (2 %) |
- **Location:** Table 1 Study characteristics, Duration of review (`table`)
> |  | >12 months | 7 (1 %) |
- **Location:** Table 1 Study characteristics, Duration of review (`table`)
> |  | Not reported | 453 (92 %) |

**Math / Logic Trace:**

23+11+7+453=494, not the header 516 (difference 22, exactly the non-scoping-review articles). Percentages on 494: 23/494=4.66%->5%, 11/494=2.23%->2%, 7/494=1.42%->1%, 453/494=91.70%->92%, matching the printed values. On the header denominator 516 they would be 4.46%, 2.13%, 1.36% and 87.79%. The duration block therefore silently uses a different denominator from the table header.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 1 is headed Study Characteristics (N=516), and its year, continent and funding rows each sum to 516. The Duration of review rows, however, are 23, 11, 7 and 453, which sum to 494, and their printed percentages (5%, 2%, 1% and 92%) match a 494 denominator, not 516: for example 453/494=91.7%->92%, whereas 453/516=87.8%->88%. The table does not label that the duration rows cover only the 494 scoping reviews rather than all 516 included articles, so a reader using the stated header would misread the not-reported share by about four percentage points. Duration reporting was rare either way, so the main findings are unaffected.
  - **Anchor (Table 1 Study characteristics, header, `table`):**
    > (N = 516) |  | Count (%) |
  - **Anchor (Table 1 Study characteristics, Duration of review, `table`):**
    > | Duration of review | <6 months | 23 (5 %) |
  - **Anchor (Table 1 Study characteristics, Duration of review, `table`):**
    > |  | 6–12 months | 11 (2 %) |
  - **Anchor (Table 1 Study characteristics, Duration of review, `table`):**
    > |  | >12 months | 7 (1 %) |
  - **Anchor (Table 1 Study characteristics, Duration of review, `table`):**
    > |  | Not reported | 453 (92 %) |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed: the Duration of review counts 23 + 11 + 7 + 453 sum to 494, and their printed percentages (5%, 2%, 1%, 92%) match a 494 denominator (e.g. 453/494 = 91.7% -> 92%), whereas on the Table 1 header denominator of 516 the not-reported share would be 453/516 = 87.8% -> 88%. The year, continent and funding blocks in the same table do sum to 516, and neither the table (which has no footnote explaining a sub-denominator) nor the surrounding text labels the duration block as covering only the 494 scoping reviews. The percentages are correct for 494, so this is a silent denominator switch under a 516 header as the ticket describes; duration reporting was rare either way, so the main findings are unaffected.
  - **Anchor (Table 1 Study characteristics, header, `table`):**
    > (N = 516) |  | Count (%) |
  - **Anchor (Table 1 Study characteristics, Duration of review, `table`):**
    > | Duration of review | <6 months | 23 (5 %) |
  - **Anchor (Table 1 Study characteristics, Duration of review, `table`):**
    > |  | 6–12 months | 11 (2 %) |
  - **Anchor (Table 1 Study characteristics, Duration of review, `table`):**
    > |  | >12 months | 7 (1 %) |
  - **Anchor (Table 1 Study characteristics, Duration of review, `table`):**
    > |  | Not reported | 453 (92 %) |


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 1)

Preserved for precision auditing, false-positive analysis, and prompt tuning.

<details>
<summary>Expand 1 withdrawn ticket(s)</summary>

### [MEDIUM] Funding-reported percentage in the text cannot be reconciled with Table 1 (`tkt_ec4d08c300fb`)

- **Verdict:** `WITHDRAWN`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Results text says funding was reported in 66% of the reviews, with 64% publicly sponsored. Table 1, headed N=516, lists 330 publicly sponsored, 11 industry-sponsored, 25 non-sponsored and 150 not reported, so 366/516 = 70.9% reported some funding status other than not reported. If the 66% were instead meant to describe only the 494 scoping reviews within the 516, it is still impossible: at most 22 of the 516 are other articles, so at least 344 of the 494 scoping reviews must have a reported funding source, at least 69.6%. The error does not overturn the qualitative point that public funding predominated, but the reported-funding proportion is wrong under either denominator.

**Evidence Anchors:**
- **Location:** Results, Study characteristics (`text`)
> Most were conducted in North America (53 %) and Europe (38 %). Funding was reported in 66 % of the reviews,
- **Location:** Results, Study characteristics (`text`)
> with the majority being publicly sponsored (64 %). The
- **Location:** Table 1 Study characteristics, header (`table`)
> (N = 516) |  | Count (%) |
- **Location:** Table 1 Study characteristics, Funding Sources (`table`)
> | Funding Sources | Publicly sponsored | 330 (64 %) |
- **Location:** Table 1 Study characteristics, Funding Sources (`table`)
> |  | Industry-sponsored | 11 (2 %) |
- **Location:** Table 1 Study characteristics, Funding Sources (`table`)
> |  | Non-sponsored | 25 (5 %) |
- **Location:** Table 1 Study characteristics, Funding Sources (`table`)
> |  | Funding not reported | 150 (29 %) |
- **Location:** Results, Literature search (composition of the 516 included articles) (`text`)
> that described the development of scoping review methodology, 494 were scoping reviews, and 18 were companion reports. All of the 18 companion reports were

**Math / Logic Trace:**

Table 1: 330+11+25=366 reported funding; 366/516=70.93%. Not reported is 150/516=29.07%, whose complement is 70.93%, not 66%. composition anchor: 516 included = 494 scoping reviews + 18 companion reports + 4 development papers, so other=22. If x of the 494 scoping reviews reported funding, Table 1 total reported 366 implies 366-22 <= x <= 366, i.e. 344<=x<=366, i.e. 69.6% to 74.1% of 494. A claim of 66% of 494 (326 reviews) lies below the minimum possible 344, so it cannot describe either the full Table 1 sample or the 494-review subset consistent with Table 1.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Results text says funding was reported in 66% of the reviews, with 64% publicly sponsored. Table 1, headed N=516, lists 330 publicly sponsored, 11 industry-sponsored, 25 non-sponsored and 150 not reported, so 366/516 = 70.9% reported some funding status other than not reported. If the 66% were instead meant to describe only the 494 scoping reviews within the 516, it is still impossible: at most 22 of the 516 are other articles, so at least 344 of the 494 scoping reviews must have a reported funding source, at least 69.6%. The error does not overturn the qualitative point that public funding predominated, but the reported-funding proportion is wrong under either denominator.
  - **Anchor (Results, Study characteristics, `text`):**
    > Most were conducted in North America (53 %) and Europe (38 %). Funding was reported in 66 % of the reviews,
  - **Anchor (Results, Study characteristics, `text`):**
    > with the majority being publicly sponsored (64 %). The
  - **Anchor (Table 1 Study characteristics, header, `table`):**
    > (N = 516) |  | Count (%) |
  - **Anchor (Table 1 Study characteristics, Funding Sources, `table`):**
    > | Funding Sources | Publicly sponsored | 330 (64 %) |
  - **Anchor (Table 1 Study characteristics, Funding Sources, `table`):**
    > |  | Industry-sponsored | 11 (2 %) |
  - **Anchor (Table 1 Study characteristics, Funding Sources, `table`):**
    > |  | Non-sponsored | 25 (5 %) |
  - **Anchor (Table 1 Study characteristics, Funding Sources, `table`):**
    > |  | Funding not reported | 150 (29 %) |
  - **Anchor (Results, Literature search (composition of the 516 included articles), `text`):**
    > that described the development of scoping review methodology, 494 were scoping reviews, and 18 were companion reports. All of the 18 companion reports were
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** The ticket's impossibility proof depends on counting the 25 'Non-sponsored' reviews as reviews that 'reported funding', so that reported = 330+11+25 = 366 and 366/516 = 70.9%. That definition is not stated in the paper, and the 66% figure is exactly reconciled on the Table 1 denominator used by the surrounding percentages in the same paragraph (North America 53%, Europe 38%, publicly sponsored 64% all match N=516) if 'funding was reported' means a funding source was named: publicly sponsored (330) plus industry-sponsored (11) = 341, and 341/516 = 66.09% -> 66%. A non-sponsored review reported an absence of funding, not a funding source, and Table 1 lists it as a distinct funding-source category rather than stating that it counts as reported funding. Under the sponsored-source reading, 66% of the 494-review subset is also arithmetically possible (between 341-22=319 and 341 sponsored reviews among the 494, i.e. 64.6% to 69.0%). The ticket therefore overstates its case: it shows only that 66% is not the complement of 'Funding not reported' under its own counting rule, not that 66% is wrong under either denominator. At most the wording is ambiguous; the ticket as stated (impossible / wrong under either denominator) fails.
  - **Anchor (Results, Study characteristics, `text`):**
    > Most were conducted in North America (53 %) and Europe (38 %). Funding was reported in 66 % of the reviews,
  - **Anchor (Results, Study characteristics, `text`):**
    > with the majority being publicly sponsored (64 %). The
  - **Anchor (Table 1 Study characteristics, header, `table`):**
    > (N = 516) |  | Count (%) |
  - **Anchor (Table 1 Study characteristics, Funding Sources, `table`):**
    > | Funding Sources | Publicly sponsored | 330 (64 %) |
  - **Anchor (Table 1 Study characteristics, Funding Sources, `table`):**
    > |  | Industry-sponsored | 11 (2 %) |
  - **Anchor (Table 1 Study characteristics, Funding Sources, `table`):**
    > |  | Non-sponsored | 25 (5 %) |
  - **Anchor (Table 1 Study characteristics, Funding Sources, `table`):**
    > |  | Funding not reported | 150 (29 %) |
  - **Verification Command (`analysis`):** `python3 -c "print((330+11)/516*100)"` (exit `0` — Prints 66.08527131782945, i.e. publicly (330) plus industry-sponsored (11) reviews are 66.09% of the Table 1 N=516 sample, matching the text's 66% under a named-funding-source reading and contradicting the ticket's claim that 66% is impossible/wrong under either denominator.)
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `WITHDRAWN`
  - **Rationale:** Withdrawn because the Meta-Reviewer's verification genuinely invalidates the R1 impossibility proof. R1 assumed without textual warrant that the 25 'Non-sponsored' reviews count as reviews that 'reported funding' (reported = 330+11+25 = 366, 366/516 = 70.93%). The paper nowhere states that definition, and its own Discussion equates being funded with being sponsored ('completed with funding, which was often from a public organization'). Under the named-source reading the text figure reconciles exactly on the same N=516 denominator as the surrounding percentages in the same sentence (North America 53%, Europe 38%, publicly sponsored 64%): publicly sponsored (330) plus industry-sponsored (11) = 341, and 341/516 = 66.09%, which rounds to the text's 66%. The Meta-Reviewer's verification command python3 -c "print((330+11)/516*100)" prints 66.08527131782945, directly contradicting the ticket headline that 66% is impossible/wrong under either denominator. The 494-review subset is also arithmetically possible under this reading (between 341-22=319 and 341 sponsored reviews among the 494, i.e. 64.57% to 69.03%). At most the wording 'Funding was reported' is ambiguous about whether non-sponsored reviews are included; that ambiguity does not sustain the ticket as stated as an impossible statistic, so I withdraw it.
  - **Anchor (Results, Study characteristics, `text`):**
    > Most were conducted in North America (53 %) and Europe (38 %). Funding was reported in 66 % of the reviews,
  - **Anchor (Results, Study characteristics, `text`):**
    > with the majority being publicly sponsored (64 %). The
  - **Anchor (Table 1 Study characteristics, header, `table`):**
    > (N = 516) |  | Count (%) |
  - **Anchor (Table 1 Study characteristics, Funding Sources, `table`):**
    > | Funding Sources | Publicly sponsored | 330 (64 %) |
  - **Anchor (Table 1 Study characteristics, Funding Sources, `table`):**
    > |  | Industry-sponsored | 11 (2 %) |
  - **Anchor (Table 1 Study characteristics, Funding Sources, `table`):**
    > |  | Non-sponsored | 25 (5 %) |
  - **Anchor (Table 1 Study characteristics, Funding Sources, `table`):**
    > |  | Funding not reported | 150 (29 %) |
  - **Anchor (Discussion, first paragraph, `text`):**
    > reviews were completed with funding, which was often
  - **Anchor (Discussion, first paragraph, `text`):**
    > from a public organization, which suggests that decisionmakers are requesting these reviews. As such, improved
  - **Verification Command (`analysis`):** `python3 -c "print(f'sponsored={(330+11)/516*100:.2f}%'); print(f'complement_not_reported={(516-150)/516*100:.2f}%'); print(f'sponsored_subset_range={(341-22)/494*100:.2f}% to {341/494*100:.2f}%')"` (exit `0` — Prints sponsored=66.09%, complement_not_reported=70.93%, sponsored_subset_range=64.57% to 69.03%. Publicly (330) plus industry-sponsored (11) = 341/516 = 66.09% matches the text's 66% under a named-funding-source reading; 66% of the 494 subset is also possible (64.57%-69.03%).)

</details>
