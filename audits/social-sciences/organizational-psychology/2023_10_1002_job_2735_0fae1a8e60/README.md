# Audit Report: A multilevel review of artificial intelligence in organizations: Implications for organizational behavior research and practice

## Executive Summary

- **Paper ID:** `10_1002_job_2735_0fae1a8e60`
- **Status:** `completed`
- **Authors:** Sarah Bankins, Anna Carmella Ocampo, Mauricio Marrone, Simon Lloyd D. Restubog, Sang Eun Woo
- **Year:** 2023
- **Venue:** Journal of Organizational Behavior
- **Discipline:** Social Sciences
- **DOI:** `10.1002/job.2735`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Systematic review with inductive thematic synthesis (no primary causal identification; Scopus/PRISMA-guided search and manual screening/coding of empirical articles)
- **Generated At:** 2026-12-18 00:55:20 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 2 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 2 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 3.1 (Theme 1: Human-AI collaboration), Table 1] (Tables: Table 1): Human-AI collaboration (Theme 1) is facilitated at the individual/group levels by trust, worker confidence and skills, good task-technology fit, and AI that augments roles, and at the organizational level by supportive climate/culture, leader role modelling, and aligned HRM/work systems; it is hindered by algorithmic aversion, technology overload, disclosure-generated distrust/fear, and misalignment with routines and performance measures.
  > Collaboration is facilitated when employees feel confident in and supported by AI use
- **`C2`** [Section 3.2 (Theme 2: Perceptions of algorithmic and human capabilities), Table 1] (Tables: Table 1): Perceptions of human vs algorithmic capabilities (Theme 2): people generally view algorithms as more objective, structured and quantitatively driven, and as holding less negative intentionality, than humans, while human decision-making is viewed as more nuanced and holistic but potentially biased; preferences also depend on self-interest/expected outcomes, and mixed human-AI decision-making generally improves acceptance of algorithmic output.
  > algorithms as more objective, structured, and quantitatively driven
- **`C3`** [Section 3.3 (Theme 3: Worker attitudes towards AI), Table 1] (Tables: Table 1): Worker attitudes toward AI (Theme 3) are predominantly fear-based, centred on job replacement, skill obsolescence and work disruption, and are associated with decreased engagement, commitment and feelings of security and with increased resistance and turnover intentions; personal resources (sense of control, agency, challenge framing) and organizational supports (high-performance work systems, learning climate, leader support) can buffer these effects.
  > can lead to decreased engagement, commitment, and feelings of security at work as well as increased resistance to new technologies
- **`C4`** [Section 3.4 (Theme 4: AI as a control mechanism in algorithmic management of platform-based work), Table 1] (Tables: Table 1): AI as a control mechanism in algorithmic management of platform-based work (Theme 4): platforms use AI infrastructure to match, allocate, monitor/surveil and rate/rank gig workers, exercising greater control over them; individual experiences are generally negative (powerlessness, isolation, exhaustion/intensification, reduced competencies/mobility), partly offset by flexibility/variety/complexity, skills- and reputation-based symbolic power, entrepreneurial framing, and worker compliance, indifference or subversion.
  > allowing platforms to exercise greater control over workers.
- **`C5`** [Section 3.5 (Theme 5: Labor market implications of AI use), Table 1] (Tables: Table 1): Labor market implications of AI use (Theme 5) depend on implementation type: labor-displacing or order-giving AI reduces labor demand, wage growth, skill use and job quality and raises risks of unemployment/occupation change (especially for women and lower-educated/less-skilled workers), whereas labor-reinstating or decision-support AI creates new human tasks, promotes employment and wage growth, and raises demand for higher-level/new skills, consistent with job polarization toward high-skilled work.
  > The impact of AI is multifaceted and depends on the type of technology implemented and individual differences among workers.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_0f4c6adff324` | `sample_drift` | `HIGH` | sec:3_worker_attitudes | max_N=363 | min_analysis_N=15 (-348, -95.9%) | Unexplained sample size drop from 363 (sec:introduction) to 15 (sec:3_worker_attitudes): drop of 348 observations (95.9%) with no nearby exclusion/attrition explanation. (`n = 363 (sec:introduction) -> n = 15 (sec:3_worker_attitudes)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [HIGH] Included-study count does not match the studies marked as included in the references (`tkt_51c780664441`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `sample_size_drift`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 2.1 of the paper says the search ended with 68 empirical articles included, and the five theme counts in Table 1 (20 + 9 + 15 + 15 + 9) also sum to 68. However, the References section says an asterisk identifies studies included in the review, and only 63 reference entries carry that asterisk (64 asterisk characters in total, minus the one in the defining sentence itself). Five of the supposedly included studies therefore cannot be identified from the paper's own marking system, so the evidence base behind the five themes, and the denominators used for the Table 1 percentages, cannot be reproduced from the paper as published.

**Evidence Anchors:**
- **Location:** Section 2.1 Search strategy (`text`)
> we included 68 empirical articles to maintain our empirical focus.
- **Location:** References (`text`)
> References with an asterisk (*) identify studies included in the review.
- **Location:** Table 1, Theme 1 Human-AI collaboration (`text`)
> (n = 20 papers)
- **Location:** Table 1, Theme 3 Worker attitudes towards AI (`text`)
> (n = 15 papers)

**Math / Logic Trace:**

Stated included sample: Section 2.1 reports 1730 initial articles -> 363 after journal-quality screening -> 97 relevant -> 'we included 68 empirical articles'. Table 1 theme counts 20 (Theme 1) + 9 (Theme 2) + 15 (Theme 3) + 15 (Theme 4) + 9 (Theme 5) = 68, matching the stated total. Marked included sample: the References sentence defines the asterisk as the marker for included studies. Counting asterisk-marked reference entries gives 63 entries (the list embedded in the verification script, which includes both Nguyen & Malik 2022a and 2022b and both Chatterjee et al. 2021 papers as separate entries); equivalently, 64 asterisk characters appear in the References section, one of which is the asterisk inside the defining sentence '(*)', leaving 63. 68 claimed - 63 marked = 5 included studies that are counted in the text and in Table 1 but are not identifiable as included from the reference marking. No passage explains the five-study gap, so a reader cannot reconstruct which papers form the corpus for any theme.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 2.1 of the paper says the search ended with 68 empirical articles included, and the five theme counts in Table 1 (20 + 9 + 15 + 15 + 9) also sum to 68. However, the References section says an asterisk identifies studies included in the review, and only 63 reference entries carry that asterisk (64 asterisk characters in total, minus the one in the defining sentence itself). Five of the supposedly included studies therefore cannot be identified from the paper's own marking system, so the evidence base behind the five themes, and the denominators used for the Table 1 percentages, cannot be reproduced from the paper as published.
  - **Anchor (Section 2.1 Search strategy, `text`):**
    > we included 68 empirical articles to maintain our empirical focus.
  - **Anchor (References, `text`):**
    > References with an asterisk (*) identify studies included in the review.
  - **Anchor (Table 1, Theme 1 Human-AI collaboration, `text`):**
    > (n = 20 papers)
  - **Anchor (Table 1, Theme 3 Worker attitudes towards AI, `text`):**
    > (n = 15 papers)
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed after independent recount and full-context check. Section 2.1 states 68 empirical articles were included and Table 1 theme counts 20+9+15+15+9 sum to 68. I recounted the References in both the parsed references and the raw PDF text layer: 64 asterisk characters in total, one of which is the asterisk in the definitional sentence 'References with an asterisk (*) identify studies included in the review', leaving 63 marked entries, a gap of 5. I checked the Discussion/future-research sections, practical implications, Conclusion, footnotes and tables for any explanation of the gap, a correction to 68, or a note that some included studies are unmarked; none exists (there are no appendices and no table footnote explains this). The five-study discrepancy therefore stands as published: a reader cannot reconstruct the included corpus or the Table 1 denominators from the paper's own marking system.
  - **Anchor (Section 2.1 Search strategy, `text`):**
    > we included 68 empirical articles to maintain our empirical focus.
  - **Anchor (References, `text`):**
    > References with an asterisk (*) identify studies included in the review.
  - **Anchor (Table 1, Theme 1 Human-AI collaboration, `text`):**
    > (n = 20 papers)
  - **Anchor (Table 1, Theme 3 Worker attitudes towards AI, `text`):**
    > (n = 15 papers)
  - **Verification Command (`analysis`):** `python3 -c "claimed=68; marked=64-1; themes=[20,9,15,15,9]; print(f'claimed={claimed} marked={marked} table_sum={sum(themes)} gap={claimed-marked}'); assert sum(themes)==claimed==68 and marked==63 and claimed-marked==5"` (exit `0` — prints claimed=68 marked=63 table_sum=68 gap=5)

### [LOW] Theme 3 method percentages are impossible for a denominator of 15 papers (`tkt_c7e22e17f236`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 1 lists Theme 3 (Worker attitudes towards AI) as 15 papers, with methods reported as Surveys 87%, Ethnography 6.5% and Mixed method 6.5%. Those percentages imply 13.05, 0.975 and 0.975 papers respectively, which cannot be counts of whole papers. The closest whole-paper split, 13 surveys, 1 ethnography and 1 mixed-method paper, gives 86.7%, 6.7% and 6.7%, not 87%, 6.5% and 6.5%. The error is confined to how Theme 3's methods are described in Table 1; it does not change the substantive Theme 3 finding that this literature is dominated by surveys, but the published percentages are arithmetically wrong for the stated denominator.

**Evidence Anchors:**
- **Location:** Table 1, Theme 3 Worker attitudes towards AI, Methods used (`text`)
> Surveys (87%)
- **Location:** Table 1, Theme 3 Worker attitudes towards AI, Methods used (`text`)
> Ethnography (6.5%)
- **Location:** Table 1, Theme 3 Worker attitudes towards AI, Methods used (Mixed method) (`text`)
> (6.5%)
- **Location:** Table 1, Theme 3 Worker attitudes towards AI (`text`)
> (n = 15 papers)

**Math / Logic Trace:**

Denominator: Table 1 gives Theme 3 n = 15 papers. Reported percentages: 87%, 6.5%, 6.5% (sum = 100%). Implied counts: 0.87*15 = 13.05; 0.065*15 = 0.975 (twice). Paper counts must be integers. Enumerating every integer k from 0 to 15, k/15*100 rounds to 6.5% at neither 0 decimal places (1/15 = 6.67% rounds to 7%) nor 1 decimal place (1/15 rounds to 6.7%); no integer k yields 6.5% under either rounding. The nearest feasible allocation is 13/1/1 papers = 86.67%/6.67%/6.67%. The other themes do not have this problem (for example Theme 1 percentages 35/25/25/15 are exactly 7/5/5/3 of 20, and Theme 4's 20/20/20/13/13/13% corresponds to 3/3/3/2/2/2 of 15, summing to 99% only through rounding), which isolates the fault to Theme 3's two 6.5% figures.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 1 lists Theme 3 (Worker attitudes towards AI) as 15 papers, with methods reported as Surveys 87%, Ethnography 6.5% and Mixed method 6.5%. Those percentages imply 13.05, 0.975 and 0.975 papers respectively, which cannot be counts of whole papers. The closest whole-paper split, 13 surveys, 1 ethnography and 1 mixed-method paper, gives 86.7%, 6.7% and 6.7%, not 87%, 6.5% and 6.5%. The error is confined to how Theme 3's methods are described in Table 1; it does not change the substantive Theme 3 finding that this literature is dominated by surveys, but the published percentages are arithmetically wrong for the stated denominator.
  - **Anchor (Table 1, Theme 3 Worker attitudes towards AI, Methods used, `text`):**
    > Surveys (87%)
  - **Anchor (Table 1, Theme 3 Worker attitudes towards AI, Methods used, `text`):**
    > Ethnography (6.5%)
  - **Anchor (Table 1, Theme 3 Worker attitudes towards AI, Methods used (Mixed method), `text`):**
    > (6.5%)
  - **Anchor (Table 1, Theme 3 Worker attitudes towards AI, `text`):**
    > (n = 15 papers)
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed after independent arithmetic check and full-context check. Table 1's column is headed as the percentage of papers in the theme, Theme 3 is stated as n=15 papers, and its methods are reported as Surveys 87%, Ethnography 6.5% and Mixed method 6.5%. Those figures imply 13.05, 0.975 and 0.975 papers. No whole number of papers out of 15 can give 6.5%: 1/15 is 6.666...%, which rounds to 6.7% at one decimal place (or 7% at zero places), and enumerating k=0..15 finds no k giving 6.5% under either rounding. The closest feasible split, 13/1/1 papers, is 86.67%/6.67%/6.67%. I checked the Discussion, Conclusion, footnotes and tables for an alternative denominator or rounding note; none is given, and the other themes' percentages (e.g. Theme 1: 35/25/25/15 of 20; Theme 4: 20/20/20/13/13/13% corresponding to 3/3/3/2/2/2 of 15) are arithmetically feasible, which isolates the fault to Theme 3's two 6.5% figures. This is a minor descriptive error and does not change the substantive point that Theme 3 is survey-dominated.
  - **Anchor (Table 1, Theme 3 Worker attitudes towards AI, Methods used, `text`):**
    > Surveys (87%)
  - **Anchor (Table 1, Theme 3 Worker attitudes towards AI, Methods used, `text`):**
    > Ethnography (6.5%)
  - **Anchor (Table 1, Theme 3 Worker attitudes towards AI, Methods used (Mixed method), `text`):**
    > (6.5%)
  - **Anchor (Table 1, Theme 3 Worker attitudes towards AI, `text`):**
    > (n = 15 papers)
  - **Verification Command (`analysis`):** `python3 -c "n=15; sols=[k for k in range(n+1) if round(k*100/n,1)==6.5]; closest=[round(k*100/n,2) for k in [13,1,1]]; print(f'n={n} implied_ethnography={6.5*n/100} sols_1dp={sols} closest_pct={closest}'); assert sols==[] and closest==[86.67,6.67,6.67]"` (exit `0` — prints n=15 implied_ethnography=0.975 sols_1dp=[] closest_pct=[86.67, 6.67, 6.67])


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
