# Audit Report: What social media told us in the time of COVID-19: a scoping review

## Executive Summary

- **Paper ID:** `10_1016_s2589_7500_20_30315_0_3521ef4c8b`
- **Status:** `completed`
- **Authors:** Shu‐Feng Tsao, Helen Chen, Therese Tisseverasinghe, Yang Yang, Lianghua Li, Zahid A Butt
- **Year:** 2021
- **Venue:** The Lancet Digital Health
- **Discipline:** Social Sciences
- **DOI:** `10.1016/s2589-7500(20)30315-0`
- **PMCID:** `PMC7906737`
- **arXiv ID:** `2101.01688`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Scoping review following Arksey & O'Malley / Levac et al. and PRISMA-ScR guidelines across PubMed/MEDLINE, Scopus, and PsycINFO (Nov 2019–Nov 2020)
- **Generated At:** 2026-12-28 21:49:34 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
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

- **`C1`** [Results (sec:cesec60)] (Tables: tbl1): From 2,405 retrieved records (PubMed 1,084, Scopus 1,021, PsycINFO 300), removing 670 duplicates left 1,735 articles; excluding 1,434 non-empirical articles left 301 for full-text review, and 81 empirical peer-reviewed studies were included.
  > With the application of appropriate search filters, a total of 2405 articles were retrieved from the identified databases: PubMed (1084 articles), Scopus (1021 articles), and PsycINFO (300 articles). Among these, 670 duplicates were excluded. Of the remaining 1735 articles, 1434 were deemed to be non-empirical, such as comments, editorial essays, letters, opinions, and reviews. These exclusions left 301 articles for a full-text review on the basis of the screening results of titles and abstracts. After the full-text review, 81 articles were included in this scoping review
- **`C2`** [Abstract, Introduction, Results (sec:cesec60–sec:cesec90), Table 1] (Tables: tbl1): The 81 included studies are categorized into themes with reported prose counts of 12 infodemics, 48 public attitudes, 2 mental health, 6 detection/prediction, 6 government responses, and 8 quality of health information in YouTube videos (while Abstract/Introduction/Methods refer to 'five themes' but list six).
  > We identified six themes: infodemics, public attitudes, mental health, detecting or predicting COVID-19 cases, government responses, and quality of health information in prevention education videos.
- **`C3`** [Results (sec:cesec60), Discussion (sec:cesec100), Table 1] (Tables: tbl1): Twitter (45 of 81, 56%) and Sina Weibo (16 of 81, 20%) were the most frequently studied platforms, and the Discussion states they combined to over 70% (59 of 81) of selected studies.
  > Additionally, data from Twitter and Sina Weibo accounted for over 70% (59 of 81) of our selected studies.
- **`C4`** [Results (sec:cesec70–sec:cesec90), Discussion (sec:cesec100)] (Tables: tbl1): Public attitudes accounted for nearly 59% (48 of 81) of reviewed articles, with individual studies reporting proportions such as 24.8% (153/617) misinformation in serious tweets, 23.1% (2,352,585/10,184,351) fake news shares, and 37.14% (39/105) misleading YouTube videos.
  > In our Review, public attitudes accounted for nearly 59% (48 of 81) of the reviewed articles.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_c5e1886d034a` | `sample_drift` | `HIGH` | sec:cesec80 | max_N=599 | min_analysis_N=19 (-580, -96.8%) | Unexplained sample size drop from 599 (sec:cesec80) to 19 (sec:cesec80): drop of 580 observations (96.8%) with no nearby exclusion/attrition explanation. (`599 patients (sec:cesec80) -> 19 patients (sec:cesec80)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [LOW] Results theme counts sum to 82 (not 81) and disagree with Table 1 due to cross-listed studies (`tkt_c727eec0efba`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The Results text counts 12 infodemics + 48 public attitudes + 2 mental health + 6 detection/prediction + 6 government responses + 8 YouTube video quality = 82 studies, one more than the 81 included articles. Comparing against Table 1 shows Zhu et al. (ref 23) is listed under Detection or prediction in Table 1 but counted under Government responses in the text, while Basch et al. (refs 24, 25) and Khatri et al. (ref 26) are listed under Government responses in Table 1 (8 rows) but counted under Prevention education videos in the text (8 studies vs 5 rows in Table 1). Additionally, the Abstract, Introduction, and Methods refer to 'five themes' while enumerating six.

**Evidence Anchors:**
- **Location:** Results — Social media as disease control (`text`, file `parsed/paper.md`)
> Six of 81 articles were categorised as government responses because they examined how government messages and health education material were generated and consumed on social media platforms. Two studies analysed data from Sina Weibo,23, 27 and the other four studies analysed data from Twitter.28, 29, 30, 31
- **Location:** Results — Social media as disease control (`text`, file `parsed/paper.md`)
> Eight chosen studies investigated the quality (ie, the number of recommended prevention behaviours that were covered in the videos—eg, wearing a facemask, washing hands, physical distancing, etc) of YouTube videos with COVID-19 prevention information.
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> From an analysis of 81 studies, we identified five overarching public health themes concerning the role of online social media platforms and COVID-19. These themes focused on: surveying public attitudes, identifying infodemics, assessing mental health, detecting or predicting COVID-19 cases, analysing government responses to the pandemic, and evaluating quality of health information in prevention education videos.

**Math / Logic Trace:**

Sum of Results prose counts: 12 (infodemics) + 48 (public attitudes) + 2 (mental health) + 6 (detection/prediction) + 6 (government responses) + 8 (video quality) = 82 != 81. Sum of Table 1 rows by section header: 12 + 48 + 2 + 6 + 8 + 5 = 81. Exact reconciliation: Zhu et al. (ref 23) is placed in Table 1 under Detection/prediction but double-counted in Government responses prose; Basch et al. (24, 25) and Khatri et al. (26) are placed in Table 1 under Government responses (8 rows) but counted in YouTube video quality prose (8 vs 5 rows in Table 1).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_counts.py
```
- **Observed Summary:** Results prose theme sum is 82 vs Table 1 sum of 81 (Government responses: 6 vs 8; Prevention videos: 8 vs 5).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The Results text counts 12 infodemics + 48 public attitudes + 2 mental health + 6 detection/prediction + 6 government responses + 8 YouTube video quality = 82 studies, one more than the 81 included articles. Comparing against Table 1 shows Zhu et al. (ref 23) is listed under Detection or prediction in Table 1 but counted under Government responses in the text, while Basch et al. (refs 24, 25) and Khatri et al. (ref 26) are listed under Government responses in Table 1 (8 rows) but counted under Prevention education videos in the text (8 studies vs 5 rows in Table 1). Additionally, the Abstract, Introduction, and Methods refer to 'five themes' while enumerating six.
  - **Anchor (Results — Social media as disease control, `text`, `parsed/paper.md`):**
    > Six of 81 articles were categorised as government responses because they examined how government messages and health education material were generated and consumed on social media platforms. Two studies analysed data from Sina Weibo,23, 27 and the other four studies analysed data from Twitter.28, 29, 30, 31
  - **Anchor (Results — Social media as disease control, `text`, `parsed/paper.md`):**
    > Eight chosen studies investigated the quality (ie, the number of recommended prevention behaviours that were covered in the videos—eg, wearing a facemask, washing hands, physical distancing, etc) of YouTube videos with COVID-19 prevention information.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > From an analysis of 81 studies, we identified five overarching public health themes concerning the role of online social media platforms and COVID-19. These themes focused on: surveying public attitudes, identifying infodemics, assessing mental health, detecting or predicting COVID-19 cases, analysing government responses to the pandemic, and evaluating quality of health information in prevention education videos.
  - **Verification Command (`analysis`):** `python3 verify_counts.py` (exit `0` — Results prose theme sum is 82 vs Table 1 sum of 81 (Government responses: 6 vs 8; Prevention videos: 8 vs 5).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 1 and Results prose. The six prose theme counts sum to 12+48+2+6+6+8 = 82 (exceeding the 81 included studies), whereas Table 1 sums to 12+48+2+6+8+5 = 81. The discrepancy is fully accounted for by Zhu et al. (ref 23) appearing under Detection/prediction in Table 1 while cited under Government responses in prose, and Basch et al. (refs 24, 25) and Khatri et al. (ref 26) appearing under Government responses in Table 1 while counted under YouTube prevention education videos in prose. In addition, the Abstract, Introduction, and Methods refer to 'five themes' while enumerating six.
  - **Anchor (Results — Social media as disease control, `text`, `parsed/paper.md`):**
    > Six of 81 articles were categorised as government responses because they examined how government messages and health education material were generated and consumed on social media platforms. Two studies analysed data from Sina Weibo,23, 27 and the other four studies analysed data from Twitter.28, 29, 30, 31
  - **Verification Command (`analysis`):** `python3 verify_counts.py` (exit `0` — Confirmed Results prose sum = 82 vs Table 1 sum = 81.)

### [LOW] Discussion states Twitter and Sina Weibo cover 59 of 81 studies, whereas Table 1 contains 60 unique studies (`tkt_c97eccb0c2e1`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Both Results and Discussion state 45 studies used Twitter and 16 used Sina Weibo. Table 1 confirms 45 Twitter rows and 16 Sina Weibo rows, with exactly 1 overlapping study (Su et al., ref 87, using both Sina Weibo and Twitter). By inclusion-exclusion, the unique union is 45 + 16 - 1 = 60 of 81 (74.1%), one more than the '59 of 81' stated in the Discussion.

**Evidence Anchors:**
- **Location:** Discussion (`text`, file `parsed/paper.md`)
> Additionally, data from Twitter and Sina Weibo accounted for over 70% (59 of 81) of our selected studies.
- **Location:** Results (`text`, file `parsed/paper.md`)
> Data from Twitter (45 articles) and Sina Weibo (16 articles) were undoubtedly the most frequently studied.

**Math / Logic Trace:**

In Table 1, 45 study rows list Twitter and 16 list Sina Weibo, with 1 overlap (Su et al., ref 87: 'Sina Weibo and Twitter'). Therefore |Twitter ∪ Weibo| = 45 + 16 - 1 = 60 (74.1%), not 59 (72.8%). The qualitative claim ('over 70%') remains true.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_counts.py
```
- **Observed Summary:** Twitter=45, Sina Weibo=16, both=1 gives union 60/81 (74.1%) vs Discussion's reported 59/81 (72.8%).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Both Results and Discussion state 45 studies used Twitter and 16 used Sina Weibo. Table 1 confirms 45 Twitter rows and 16 Sina Weibo rows, with exactly 1 overlapping study (Su et al., ref 87, using both Sina Weibo and Twitter). By inclusion-exclusion, the unique union is 45 + 16 - 1 = 60 of 81 (74.1%), one more than the '59 of 81' stated in the Discussion.
  - **Anchor (Discussion, `text`, `parsed/paper.md`):**
    > Additionally, data from Twitter and Sina Weibo accounted for over 70% (59 of 81) of our selected studies.
  - **Anchor (Results, `text`, `parsed/paper.md`):**
    > Data from Twitter (45 articles) and Sina Weibo (16 articles) were undoubtedly the most frequently studied.
  - **Verification Command (`analysis`):** `python3 verify_counts.py` (exit `0` — Twitter=45, Sina Weibo=16, both=1 gives union 60/81 (74.1%) vs Discussion's reported 59/81 (72.8%).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in Table 1: 45 rows use Twitter and 16 rows use Sina Weibo, matching the paper's own stated marginal counts (45 and 16). Only 1 study (Su et al., ref 87) lists both platforms ('Sina Weibo and Twitter'), giving a unique union of 45 + 16 - 1 = 60/81 (74.1%), not 59/81 (72.8%) as stated in the Discussion. Minor off-by-one reporting error; the qualitative claim ('over 70%') holds.
  - **Anchor (Discussion, `text`, `parsed/paper.md`):**
    > Additionally, data from Twitter and Sina Weibo accounted for over 70% (59 of 81) of our selected studies.
  - **Verification Command (`analysis`):** `python3 verify_counts.py` (exit `0` — Confirmed union = 60/81 (74.1%) vs reported 59/81 (72.8%).)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
