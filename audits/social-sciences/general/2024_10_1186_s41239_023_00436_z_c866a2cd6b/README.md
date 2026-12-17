# Audit Report: A meta systematic review of artificial intelligence in higher education: a call for increased ethics, collaboration, and rigour

## Executive Summary

- **Paper ID:** `10_1186_s41239_023_00436_z_c866a2cd6b`
- **Status:** `in_review`
- **Authors:** Melissa Bond, Hassan Khosravi, Maarten F. de Laat, Nina Bergdahl, Violeta Negrea, Emily Oxley, Phuong Pham, Sin Wang Chong, George Siemens
- **Year:** 2024
- **Venue:** International Journal of Educational Technology in Higher Education
- **Discipline:** Social Sciences
- **DOI:** `10.1186/s41239-023-00436-z`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Not applicable: tertiary review (review of reviews) with narrative synthesis and descriptive counts/percentages of 66 included secondary studies; no causal identification strategy and no pooled effect-size meta-analysis
- **Generated At:** 2026-12-17 22:45:55 UTC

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
| Deterministic Forensics Flags | 6 |
| Flags by Severity | high: 1, medium: 5 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Findings: General publication characteristics; What kinds of evidence syntheses are being conducted in AIHEd?; How collaborative is AIHEd evidence synthesis?] (Tables: table_3): The corpus is 66 higher-education AI evidence syntheses, predominantly systematic reviews (66.7%, n=44), usually team-authored (89.4%, n=59) in mostly domestic-only collaborations (71.2%), with authors most often from North America (27.3%).
  > 66 publications were included for data extraction and synthesis in EPPI
- **`C2`** [Abstract; Findings: AIEd applications in higher education; Key findings in AIEd higher education evidence synthesis; Table 5 (parsed file table_4.json)] (Tables: table_4): By stated focus most reviews are General AIEd (47.0%, n=31) or Profiling and Prediction (28.8%, n=19), but in their findings adaptive systems and personalisation predominate, discussed by 54.5% (n=36), closely followed by profiling and prediction (48.5%, n=32).
  > Findings show that these reviews mostly focused on AIHEd generally (47.0%) or Profiling and Prediction (28.8%) as thematic foci, however key findings
- **`C3`** [Findings: AIHEd evidence synthesis quality; Discussion: A call for increased rigour; Table 4 Quality assessment and Fig. 6 (quality table/figure in text, not a parsed table file)]: Included reviews average 6.57 out of 10 on the adapted quality assessment, yet 45.5% undertook no quality assessment, 51.5% reported nothing on inter-rater reliability, only 24.2% gave their exact data-extraction coding scheme, 31.8% searched only one or two databases, and 34.8% did not reflect on limitations; 65% are described as critically low to medium quality.
  > only 24.2% provided their exact data extraction coding scheme, 45.5% did not undertake any form of quality assessment, and 34.8% did not
- **`C4`** [Findings: Benefits and challenges within AIHEd; Table 6 Benefits and Table 7 Challenges (parsed files table_5.json and table_6.json)] (Tables: table_5, table_6): Among the 31 general/varied-application reviews coded for benefits and challenges, personalised learning is the top benefit (38.7%, n=12) and lack of ethical consideration is the top challenge (29.0%, n=9), followed by curriculum, infrastructure, teacher technical knowledge and shifting authority at 22.6% each (n=7).
  > Twelve benefits were identified across the 31 reviews (see Additional file 12: Appendix L), with personalised learning the most prominent (see Table 6).
- **`C5`** [Findings: What research gaps have been identified?; Discussion: A call for increased ethics / collaboration / rigour; Conclusion; Table 8 (parsed file table_7.json)] (Tables: table_7): The leading research gap across the 66 reviews is ethical implications (40.9%, n=27), followed by need for more methodological approaches (36.4%, n=24) and more research in Education (33.3%, n=22), grounding the paper's call for increased ethics, collaboration and rigour.
  > more than 10% of the corpus (see Table 8). The most prominent research issue (in 40.9%

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_08d2f3c0f46c` | `sample_drift` | `HIGH` | sec:results | max_N=275 | min_analysis_N=12 (-263, -95.6%) | Unexplained sample size drop from 275 (sec:methods) to 12 (sec:results): drop of 263 observations (95.6%) with no nearby exclusion/attrition explanation. (`n = 275 (sec:methods) -> n = 12 (sec:results)`) |
| `flg_5c40f450d8ff` | `table_math` | `MEDIUM` | table:table_4 | expected 100% | 109.10% | Percentage column '%' in table_4 sums to 109.10% instead of 100% (tolerance ±0.25%). (`Column '%' percentages (5 rows)`) |
| `flg_8bf578af4c95` | `table_math` | `MEDIUM` | table:table_5 | expected 100% | 180.80% | Percentage column '%' in table_5 sums to 180.80% instead of 100% (tolerance ±0.30%). (`Column '%' percentages (6 rows)`) |
| `flg_bc277817e002` | `table_math` | `MEDIUM` | table:table_6 | expected 100% | 119.40% | Percentage column '%' in table_6 sums to 119.40% instead of 100% (tolerance ±0.25%). (`Column '%' percentages (5 rows)`) |
| `flg_cc63c6e51e01` | `table_math` | `MEDIUM` | table:table_3 | expected 100% | 78.80% | Percentage column 'Percentage' in table_3 sums to 78.80% instead of 100% (tolerance ±0.45%). (`Column 'Percentage' percentages (9 rows)`) |
| `flg_d58294f72526` | `table_math` | `MEDIUM` | table:table_7 | expected 100% | 218.20% | Percentage column '%' in table_7 sums to 218.20% instead of 100% (tolerance ±0.50%). (`Column '%' percentages (10 rows)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [LOW] Open-access percentage cannot come from a corpus of 66 reviews (`tkt_006a0906d85e`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `grim_failure`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Findings say that only 67.6% of the 66 reviews are available open access, while the Discussion gives the same quantity as 67.7%. Neither figure can arise from a whole number of reviews out of 66: 44 reviews would be 66.7% and 45 reviews would be 68.2%. The two reported values also disagree with each other. This is a localized error in the description of the corpus and does not change the review's main conclusions about ethics, collaboration, or rigour.

**Evidence Anchors:**
- **Location:** Findings: General publication characteristics (`text`, file `parsed/paper.md`)
> Of the 66 evidence syntheses identified solely focused on AIEd in higher education
- **Location:** Findings: General publication characteristics (`text`, file `parsed/paper.md`)
> but only 67.6% are available open access
- **Location:** Discussion (`text`, file `parsed/paper.md`)
> only 67.7% of evidence synthesis in this sample were published

**Math / Logic Trace:**

The denominator is the stated corpus of 66 reviews. Computing round(100*k/66, 1) for every whole-number count k from 0 to 66 gives no match for either reported value (the matching-count lists are empty for both 67.6 and 67.7). The nearest attainable values are 44/66 = 66.6667% -> 66.7% and 45/66 = 68.1818% -> 68.2%. The paper therefore reports two different values, 67.6% and 67.7%, neither of which is attainable from the stated denominator.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Findings say that only 67.6% of the 66 reviews are available open access, while the Discussion gives the same quantity as 67.7%. Neither figure can arise from a whole number of reviews out of 66: 44 reviews would be 66.7% and 45 reviews would be 68.2%. The two reported values also disagree with each other. This is a localized error in the description of the corpus and does not change the review's main conclusions about ethics, collaboration, or rigour.
  - **Anchor (Findings: General publication characteristics, `text`, `parsed/paper.md`):**
    > Of the 66 evidence syntheses identified solely focused on AIEd in higher education
  - **Anchor (Findings: General publication characteristics, `text`, `parsed/paper.md`):**
    > but only 67.6% are available open access
  - **Anchor (Discussion, `text`, `parsed/paper.md`):**
    > only 67.7% of evidence synthesis in this sample were published
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in the full text: the Findings sentence begins with the corpus of 66 reviews and reports 67.6% open access, while the Discussion reports 67.7% for this same sample. I checked the surrounding Findings text, Discussion, Limitations and footnote 23 (which only points to the Appendix A study list) and found no different denominator, missing-data count, or other explanation. Recomputing round(100*k/66, 1) for every whole-number count k from 0 to 66 gives no match for either 67.6% or 67.7%; the nearest attainable values are 44/66 = 66.7% and 45/66 = 68.2%. The paper therefore gives two conflicting values, neither attainable from the stated sample of 66. This is a localized minor descriptive error and does not change the main conclusions about ethics, collaboration, or rigour.
  - **Anchor (Findings: General publication characteristics, `text`, `parsed/paper.md`):**
    > Of the 66 evidence syntheses identified solely focused on AIEd in higher education
  - **Anchor (Findings: General publication characteristics, `text`, `parsed/paper.md`):**
    > but only 67.6% are available open access
  - **Anchor (Discussion, `text`, `parsed/paper.md`):**
    > only 67.7% of evidence synthesis in this sample were published

### [LOW] Top six countries come from four continents, not six (`tkt_b13801b73a7b`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Discussion says the top six most productive countries come from six different continents. Table 3 lists those six as the United States and Canada (both North America), Australia (Oceania), South Africa (Africa), and China and Saudi Arabia (both Asia), which is four continents. Even if the Middle East is counted separately from Asia, as the paper does in its geography paragraph, there are five regions, still not six, and no European or South or Central American country appears in the top six. The separate statement that all continents except South and Central America appear in the top nine is correct, so the error is localized to this Discussion sentence and overstates the geographic spread without changing the review's main conclusions.

**Evidence Anchors:**
- **Location:** Discussion (`text`, file `parsed/paper.md`)
> six most productive countries from six different continents
- **Location:** Table 3 (`table`, file `parsed/paper.md`)
> Table 3 Top nine most productive countries
- **Location:** Table 3 (`table`, file `parsed/paper.md`)
> | 1 | United States | 11 | 16.7 |
- **Location:** Table 3 (`table`, file `parsed/paper.md`)
> | 2 | Canada | 9 | 13.6 |
- **Location:** Table 3 (`table`, file `parsed/paper.md`)
> | 3 | Australia | 7 | 10.6 |
- **Location:** Table 3 (`table`, file `parsed/paper.md`)
> | 4 | South Africa | 6 | 9.1 |
- **Location:** Table 3 (`table`, file `parsed/paper.md`)
> | 5 | China | 5 | 7.6 |
- **Location:** Table 3 (`table`, file `parsed/paper.md`)
> | 6 | Saudi Arabia | 4 | 6.1 |
- **Location:** Findings: geographical distribution and collaboration (`text`, file `parsed/paper.md`)
> Central America are represented in the top nine most productive countries.

**Math / Logic Trace:**

Table 3 ranks 1-5 plus the tied rank-6 country Saudi Arabia give the six countries: United States (North America), Canada (North America), Australia (Oceania), South Africa (Africa), China (Asia), Saudi Arabia (Asia). The distinct-continent set is {Africa, Asia, North America, Oceania}, size 4. Counting Saudi Arabia's Middle East location separately from Asia, as the geography paragraph does, gives {Africa, Asia, Middle East, North America, Oceania}, size 5. Neither count equals the claimed 6, and no six-distinct-continent reading is possible because two pairs of countries share a continent.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Discussion says the top six most productive countries come from six different continents. Table 3 lists those six as the United States and Canada (both North America), Australia (Oceania), South Africa (Africa), and China and Saudi Arabia (both Asia), which is four continents. Even if the Middle East is counted separately from Asia, as the paper does in its geography paragraph, there are five regions, still not six, and no European or South or Central American country appears in the top six. The separate statement that all continents except South and Central America appear in the top nine is correct, so the error is localized to this Discussion sentence and overstates the geographic spread without changing the review's main conclusions.
  - **Anchor (Discussion, `text`, `parsed/paper.md`):**
    > six most productive countries from six different continents
  - **Anchor (Table 3, `table`, `parsed/paper.md`):**
    > Table 3 Top nine most productive countries
  - **Anchor (Table 3, `table`, `parsed/paper.md`):**
    > | 1 | United States | 11 | 16.7 |
  - **Anchor (Table 3, `table`, `parsed/paper.md`):**
    > | 2 | Canada | 9 | 13.6 |
  - **Anchor (Table 3, `table`, `parsed/paper.md`):**
    > | 3 | Australia | 7 | 10.6 |
  - **Anchor (Table 3, `table`, `parsed/paper.md`):**
    > | 4 | South Africa | 6 | 9.1 |
  - **Anchor (Table 3, `table`, `parsed/paper.md`):**
    > | 5 | China | 5 | 7.6 |
  - **Anchor (Table 3, `table`, `parsed/paper.md`):**
    > | 6 | Saudi Arabia | 4 | 6.1 |
  - **Anchor (Findings: geographical distribution and collaboration, `text`, `parsed/paper.md`):**
    > Central America are represented in the top nine most productive countries.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 3 and the Discussion sentence itself. The first six countries listed are the United States and Canada (both North America), Australia (Oceania), South Africa (Africa), and China and Saudi Arabia (both Asia): four distinct continents. Even counting the Middle East separately from Asia, as the geography paragraph does, these six countries span only five regions. Including Spain, who is tied at rank 6, would make seven countries through that rank, not six, so the tie does not rescue the literal claim of six countries from six different continents. No European, South American or Central American country is among the first six rows. The sentence overstates the geographic spread, but the error is localized and minor.
  - **Anchor (Discussion, `text`, `parsed/paper.md`):**
    > six most productive countries from six different continents
  - **Anchor (Table 3, `table`, `parsed/paper.md`):**
    > Table 3 Top nine most productive countries
  - **Anchor (Table 3, `table`, `parsed/paper.md`):**
    > | 1 | United States | 11 | 16.7 |
  - **Anchor (Table 3, `table`, `parsed/paper.md`):**
    > | 2 | Canada | 9 | 13.6 |
  - **Anchor (Table 3, `table`, `parsed/paper.md`):**
    > | 3 | Australia | 7 | 10.6 |
  - **Anchor (Table 3, `table`, `parsed/paper.md`):**
    > | 4 | South Africa | 6 | 9.1 |
  - **Anchor (Table 3, `table`, `parsed/paper.md`):**
    > | 5 | China | 5 | 7.6 |
  - **Anchor (Table 3, `table`, `parsed/paper.md`):**
    > | 6 | Saudi Arabia | 4 | 6.1 |
  - **Anchor (Table 3, `table`, `parsed/paper.md`):**
    > | = | Spain | 4 | 6.1 |
  - **Anchor (Findings: geographical distribution and collaboration, `text`, `parsed/paper.md`):**
    > Central America are represented in the top nine most productive countries.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (3)

### [HIGH] Table 5 'primary focus' counts add up to more reviews than the 66 included (`tkt_79d1ad5e9392`)

- **Verdict:** `CHALLENGED`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 5 is titled as the primary focus of each of the 66 reviews, which implies each review is counted once and the five shares partition the corpus. Instead its rows (General AIEd 31, Profiling and Prediction 19, Adaptive Systems and Personalisation 18, Assessment and Evaluation 3, Intelligent Tutoring Systems 1) add to 72 reviews and 109.1%, six assignments too many, with no multiple-mentions note of the kind used in Tables 6, 7 and 8. The text reinforces a single-count reading by defining General AIEd as reviews not specifying a particular focus, yet the abstract still reports the General and Profiling shares as the reviews' thematic foci. Each individual percentage is correctly computed from its count, so this is not a division or rounding error: either some reviews were coded under more than one focus despite the 'primary' label, or at least one count is wrong, and the published table does not say which. The true primary-focus distribution therefore cannot be recovered, and close comparisons in the text (for example Profiling and Prediction at 19 versus Adaptive Systems and Personalisation at 18) are not reliable as stated.

**Evidence Anchors:**
- **Location:** Table 5, caption (`table`, file `parsed/paper.md`)
> Table 5 AI applications as the primary focus across reviews (n = 66)
- **Location:** Table 5, General AIEd row (`table`, file `parsed/paper.md`)
> | General AIEd | 31 | 47.0 |
- **Location:** Table 5, Profiling and Prediction row (`table`, file `parsed/paper.md`)
> | Profiling and Prediction | 19 | 28.8 |
- **Location:** Table 5, Adaptive Systems and Personalisation row (`table`, file `parsed/paper.md`)
> | Adaptive Systems and Personalisation | 18 | 27.3 |
- **Location:** Table 5, Assessment and Evaluation row (`table`, file `parsed/paper.md`)
> | Assessment and Evaluation | 3 | 4.5 |
- **Location:** Table 5, Intelligent Tutoring Systems row (`table`, file `parsed/paper.md`)
> | Intelligent Tutoring Systems | 1 | 1.5 |
- **Location:** Findings: AIEd applications in higher education (`text`, file `parsed/paper.md`)
> with any reviews not specifying a particular focus categorised as ‘General AIEd’ (see Table 5)
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> Findings show that these reviews mostly focused on AIHEd generally (47.0%) or Profiling and Prediction (28.8%) as thematic foci

**Math / Logic Trace:**

Caption states N=66 and labels the rows the primary focus, so a valid partition requires sum(counts)=66 and sum(percentages)=100.0% (within rounding). Actual: 31+19+18+3+1=72 counts (excess 6) and 47.0+28.8+27.3+4.5+1.5=109.1% (excess 9.1 points, far beyond the maximum 0.25-point rounding slack for five one-decimal percentages). Row-by-row division is correct (31/66=47.0%, 19/66=28.8%, 18/66=27.3%, 3/66=4.5%, 1/66=1.5%), so the failure is the partition itself: at least six assignments are second counts or erroneous counts. By contrast Tables 6, 7 and 8 explicitly state 'multiple mentions possible', which explains their >100% sums; Table 5 has no such note and its General AIEd definition (no particular focus specified) implies disjoint categories.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 5 is titled as the primary focus of each of the 66 reviews, which implies each review is counted once and the five shares partition the corpus. Instead its rows (General AIEd 31, Profiling and Prediction 19, Adaptive Systems and Personalisation 18, Assessment and Evaluation 3, Intelligent Tutoring Systems 1) add to 72 reviews and 109.1%, six assignments too many, with no multiple-mentions note of the kind used in Tables 6, 7 and 8. The text reinforces a single-count reading by defining General AIEd as reviews not specifying a particular focus, yet the abstract still reports the General and Profiling shares as the reviews' thematic foci. Each individual percentage is correctly computed from its count, so this is not a division or rounding error: either some reviews were coded under more than one focus despite the 'primary' label, or at least one count is wrong, and the published table does not say which. The true primary-focus distribution therefore cannot be recovered, and close comparisons in the text (for example Profiling and Prediction at 19 versus Adaptive Systems and Personalisation at 18) are not reliable as stated.
  - **Anchor (Table 5, caption, `table`, `parsed/paper.md`):**
    > Table 5 AI applications as the primary focus across reviews (n = 66)
  - **Anchor (Table 5, General AIEd row, `table`, `parsed/paper.md`):**
    > | General AIEd | 31 | 47.0 |
  - **Anchor (Table 5, Profiling and Prediction row, `table`, `parsed/paper.md`):**
    > | Profiling and Prediction | 19 | 28.8 |
  - **Anchor (Table 5, Adaptive Systems and Personalisation row, `table`, `parsed/paper.md`):**
    > | Adaptive Systems and Personalisation | 18 | 27.3 |
  - **Anchor (Table 5, Assessment and Evaluation row, `table`, `parsed/paper.md`):**
    > | Assessment and Evaluation | 3 | 4.5 |
  - **Anchor (Table 5, Intelligent Tutoring Systems row, `table`, `parsed/paper.md`):**
    > | Intelligent Tutoring Systems | 1 | 1.5 |
  - **Anchor (Findings: AIEd applications in higher education, `text`, `parsed/paper.md`):**
    > with any reviews not specifying a particular focus categorised as ‘General AIEd’ (see Table 5)
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > Findings show that these reviews mostly focused on AIHEd generally (47.0%) or Profiling and Prediction (28.8%) as thematic foci
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** The addition in the ticket is correct (31+19+18+3+1=72 and 47.0+28.8+27.3+4.5+1.5=109.1%), but the ticket's conclusion that this is a major table arithmetic error is overstated. I checked the Discussion, Limitations, footnotes and tables, and the relevant author explanation is in the methods coding description: a review could carry two codes under 'Focus of AI review', because Alkhalil et al. (2021) is explicitly described as coded as both Profiling and Prediction and Adaptive Systems and Personalisation under that field. That directly breaks the ticket's assumption that Table 5 must be a one-code-per-review partition, and makes a total above 66 expected under the authors' coding rather than proof that a count is wrong. Each row percentage is also correctly computed from its count over 66 (for example 31/66=47.0% and 19/66=28.8%), so the rows remain usable as counts of reviews coded with each focus, even though they cannot be read as a single mutually exclusive primary-focus split. The caption should ideally have said multiple codes were possible, as Tables 6, 7 and 8 do, so the wording is imperfect; but that labelling point does not sustain the ticket as written, namely a high-severity arithmetic error making the reported counts and the 19-versus-18 comparison unreliable as prevalences.
  - **Anchor (Table 5, caption, `table`, `parsed/paper.md`):**
    > Table 5 AI applications as the primary focus across reviews (n = 66)
  - **Anchor (Table 5, General AIEd row, `table`, `parsed/paper.md`):**
    > | General AIEd | 31 | 47.0 |
  - **Anchor (Method: data extraction coding of review focus, `text`, `parsed/paper.md`):**
    > Findings’. For example, Alkhalil et al.’s (2021) mapping review of big data analytics
  - **Anchor (Method: data extraction coding of review focus, `text`, `parsed/paper.md`):**
    > in higher education was coded as ‘Profiling and Prediction’ and ‘Adaptive Systems
  - **Anchor (Method: data extraction coding of review focus, `text`, `parsed/paper.md`):**
    > and Personalisation’ under ‘Focus of AI review’, but they also discussed the use of big

### [MEDIUM] Reviews not reporting inter-rater checks are counted two incompatible ways (51.5% vs 43.9%) (`tkt_6a5d833603a1`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the quality-assessment findings, 51.5% of the 66 reviews (34 reviews) are said to have not reported anything about inter-rater reliability or how screening and coding decisions were decided. In the Discussion, the same shortcoming is described as affecting less than half of the reviews, 43.9% (n = 29), and this lower figure is used to claim the field is doing better than previous umbrella reviews. Both statements use plain-language descriptions of not reporting inter-rater processes for the same 66 reviews, yet they differ by 5 reviews (7.6 percentage points) and put the share on opposite sides of half. A reader cannot tell which count is correct, and the 'less than half / better than before' claim cannot stand alongside the findings figure. The paper never explains that two different coding questions were used.

**Evidence Anchors:**
- **Location:** Findings: AIHEd evidence synthesis quality (`text`)
> report anything about inter-rater reliability or how screening and coding decisions were
- **Location:** Discussion: collaboration and inter-rater agreement paragraph (`text`)
> noted here, however, that less than half of the reviews in this corpus (43.9%, n = 29) did
- **Location:** Discussion: collaboration and inter-rater agreement paragraph (`text`)
> not report any inter-rater agreement processes, which, although this is better than what

**Math / Logic Trace:**

Same denominator N=66. Findings: 51.5% x 66 = 34 reviews not reporting inter-rater reliability (34/66 = 51.5152%, over half). Discussion: n=29 not reporting inter-rater agreement processes (29/66 = 43.9394% -> 43.9%, less than half). Gap = 34-29 = 5 reviews = 7.58pp. The Discussion additionally draws a comparative conclusion ('less than half... better than previous umbrella reviews') that is false if the Findings figure (over half) is the correct one.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the quality-assessment findings, 51.5% of the 66 reviews (34 reviews) are said to have not reported anything about inter-rater reliability or how screening and coding decisions were decided. In the Discussion, the same shortcoming is described as affecting less than half of the reviews, 43.9% (n = 29), and this lower figure is used to claim the field is doing better than previous umbrella reviews. Both statements use plain-language descriptions of not reporting inter-rater processes for the same 66 reviews, yet they differ by 5 reviews (7.6 percentage points) and put the share on opposite sides of half. A reader cannot tell which count is correct, and the 'less than half / better than before' claim cannot stand alongside the findings figure. The paper never explains that two different coding questions were used.
  - **Anchor (Findings: AIHEd evidence synthesis quality, `text`):**
    > report anything about inter-rater reliability or how screening and coding decisions were
  - **Anchor (Discussion: collaboration and inter-rater agreement paragraph, `text`):**
    > noted here, however, that less than half of the reviews in this corpus (43.9%, n = 29) did
  - **Anchor (Discussion: collaboration and inter-rater agreement paragraph, `text`):**
    > not report any inter-rater agreement processes, which, although this is better than what

### [MEDIUM] Skipping quality appraisal earns full marks for some review types, inflating their scores (`tkt_237b94a400d0`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Under the scoring rules, review types said not to need a quality assessment (for example scoping, mapping and traditional literature reviews) are coded 'not applicable' and awarded the full point, while a systematic review that likewise undertakes no quality assessment scores zero on that item. The same behaviour therefore differs by a whole point out of 10 depending only on review type, which can move a review across quality-band boundaries and mechanically flatters the types granted the free point — the paper itself notes scoping reviews were predominantly coded high or excellent quality. At the same time, the findings count all 30 reviews that undertook no quality assessment (45.5%) as a concerning shortcoming, including reviews the scoring rules simultaneously reward with full marks. The headline average of 6.57 out of 10 and the quality-band percentages pool scores built on different denominators, so comparisons across review types (and the pooled mean) are distorted by an amount that grows with the number of reviews granted the free point.

**Evidence Anchors:**
- **Location:** Method: Data extraction (quality scoring) (`text`)
> traditional literature, and mapping reviews, see Sutton et al., 2019) and so these were
- **Location:** Method: Data extraction (quality scoring) (`text`)
> coded as ‘not applicable’ (N/A) in the coding scheme and scored 1.
- **Location:** Findings: AIHEd evidence synthesis quality (`text`)
> decided between review teams, only 24.2% provided their exact data extraction coding scheme, 45.5% did not undertake any form of quality assessment, and 34.8% did not
- **Location:** Findings appendix discussion of quality by review type (Appendix K paragraph) (`text`)
> were predominantly coded as ‘high quality’ or ‘excellent quality’, with far more variability

**Math / Logic Trace:**

Quality-appraisal item: Yes=1, Partly=0.5, No=0, but N/A=1. Two reviews meeting the other 9 items and undertaking no quality appraisal score 9/10 (systematic type, No=0) versus 10/10 (N/A type, scored 1): a 1.0-point gap for identical behaviour, enough to cross the medium (5-7) to high (7.5-8.5) boundary. Each free point inflates the pooled mean by 1/66 = 0.0152; the 8 scoping reviews alone would add up to 0.12 points if granted it (6.57 -> 6.45 without). The 45.5% 'did not undertake quality assessment' statistic (30/66) mixes reviews penalised with reviews rewarded for the same omission.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Under the scoring rules, review types said not to need a quality assessment (for example scoping, mapping and traditional literature reviews) are coded 'not applicable' and awarded the full point, while a systematic review that likewise undertakes no quality assessment scores zero on that item. The same behaviour therefore differs by a whole point out of 10 depending only on review type, which can move a review across quality-band boundaries and mechanically flatters the types granted the free point — the paper itself notes scoping reviews were predominantly coded high or excellent quality. At the same time, the findings count all 30 reviews that undertook no quality assessment (45.5%) as a concerning shortcoming, including reviews the scoring rules simultaneously reward with full marks. The headline average of 6.57 out of 10 and the quality-band percentages pool scores built on different denominators, so comparisons across review types (and the pooled mean) are distorted by an amount that grows with the number of reviews granted the free point.
  - **Anchor (Method: Data extraction (quality scoring), `text`):**
    > traditional literature, and mapping reviews, see Sutton et al., 2019) and so these were
  - **Anchor (Method: Data extraction (quality scoring), `text`):**
    > coded as ‘not applicable’ (N/A) in the coding scheme and scored 1.
  - **Anchor (Findings: AIHEd evidence synthesis quality, `text`):**
    > decided between review teams, only 24.2% provided their exact data extraction coding scheme, 45.5% did not undertake any form of quality assessment, and 34.8% did not
  - **Anchor (Findings appendix discussion of quality by review type (Appendix K paragraph), `text`):**
    > were predominantly coded as ‘high quality’ or ‘excellent quality’, with far more variability


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
