# Audit Report: What is an evidence map? A systematic review of published evidence maps and their definitions, methods, and products

## Executive Summary

- **Paper ID:** `10_1186_s13643_016_0204_x_7850dc9b08`
- **Status:** `completed`
- **Authors:** Isomi M Miake-Lye, Susanne Hempel, Roberta M. Shanman, Paul G Shekelle
- **Year:** 2016
- **Venue:** Systematic Reviews
- **Discipline:** Social Sciences
- **DOI:** `10.1186/s13643-016-0204-x`
- **PMCID:** `PMC4750281`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Systematic review of published evidence maps across 10 electronic databases through 2015-08-21, plus reference mining and expert recommendations; dual independent screening and verified data abstraction with narrative synthesis (no meta-analysis).
- **Generated At:** 2026-12-28 22:10:16 UTC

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
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Results (sec:sec7); Table 1] (Tables: tab1): Thirty-nine publications met inclusion criteria out of 147 screened titles (145 from database searches, 1 from reference mining, 1 from expert recommendations), comprising 26 explicit published maps, 8 online database maps, and 5 methodology-only publications.
  > Having met inclusion criteria, thirty-nine publications were included at the full text review. Of these, 34 publications presented evidence maps explicitly and five publications used a mapping methodology without presenting a map
- **`C2`** [Abstract; Results — Definition of evidence map (sec:sec8)] (Tables: tab1): Of the 31 evidence maps with elements of a definition (after collapsing duplicate project publications), 67% (21/31) identified gaps or future research needs, 58% (18/31) referenced audience engagement/user-friendly products, 55% (17/31) described a broad field, 48% (15/31) stated a systematic process, and 23% (7/31) stated a visual depiction; 68% (21/31) included 4 or 5 components.
  > Thus, of the 31 evidence maps with elements of a definition, the most commonly stated component of the definition was a review of evidence to identify gaps or future research needs (67 %, 21/31).
- **`C3`** [Discussion (sec:sec14); Results — Definition of evidence map (sec:sec8)]: Only four of 31 evidence maps (12%) satisfied all five components of the implied definition.
  > However, only four of 31 studies (12 %) satisfied all five of these components.
- **`C4`** [Results — Domains used to classify data in evidence maps (sec:sec9); Table 2] (Tables: tab2): Across 26 collapsed evidence maps presenting domains, the most common domain was literature size (13/26, 50%), followed by intervention (12/26, 46%), study design (10/26, 38%), sample size (10/26, 38%), disorder/condition (9/26, 35%), and outcomes (9/26, 35%), with an average of 4 domains (range 2 to 7).
  > Thirteen evidence maps categorized their literature by the amount of literature relevant to a particular domain (literature size domain, 50 %, see Table 2). Other popular domains included intervention (N = 12, 46 %), study design (N = 10, 38 %), sample size (N = 10, 38 %), disorder/condition (N = 9, 35 %), and outcomes (N = 9, 35 %).
- **`C5`** [Results — Visual representation of data (sec:sec11); Table 2] (Tables: tab2): Among 24 collapsed published visual evidence maps, cross-tabular format was most common (10/24, 42%), followed by bubble plots (8/24, 33%), flow charts (2/24, 8%), bar charts (2/24, 8%), and conceptual frameworks (2/24, 8%); 16/24 (67%) presented more than one table or graphic.
  > Most of the 24 published evidence maps used some variant of a cross-tabular format for their main findings, with counts or sums of publications arrayed across various domains (N = 10, 42 %). Eight bubble plots (33 %), two flow charts (8 %), and two bar charts (8 %) were used as the main findings diagram in evidence mapping publications.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [LOW] Inconsistent percentage rounding for 21/31 (67% vs 68%) and 4/31 (12% vs 13%) (`tkt_dc558174d010`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In the Results section ('Definition of evidence map') and Abstract, the fraction 21/31 (67.74%) is reported as 67% for identifying gaps/future research needs, whereas one paragraph later the exact same fraction 21/31 is reported as 68% for including four or five definition components. In the Discussion, 4/31 (12.90%) is reported as 12% instead of 13%. All other reported percentages in the section round correctly to the nearest integer. These are minor presentation/truncation errors that do not affect the qualitative findings.

**Evidence Anchors:**
- **Location:** Results — Definition of evidence map (sec:sec8) (`text`, file `parsed/paper.md`)
> Thus, of the 31 evidence maps with elements of a definition, the most commonly stated component of the definition was a review of evidence to identify gaps or future research needs (67 %, 21/31).
- **Location:** Results — Definition of evidence map (sec:sec8) (`text`, file `parsed/paper.md`)
> Thus, 68 % (21/31) evidence maps with definitions included four or five of the five most common components.
- **Location:** Discussion (sec:sec14) (`text`, file `parsed/paper.md`)
> However, only four of 31 studies (12 %) satisfied all five of these components.

**Math / Logic Trace:**

21/31 = 0.677419... -> 67.74%, rounds to 68% (not 67%). Reported as 67% for gaps and 68% for 4-of-5/5-of-5 components. 4/31 = 0.129032... -> 12.90%, rounds to 13% (not 12%).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_percentages.py
```
- **Observed Summary:** Confirmed 21/31 = 67.74% (rounds to 68%, reported as both 67% and 68%) and 4/31 = 12.90% (rounds to 13%, reported as 12%).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In the Results section ('Definition of evidence map') and Abstract, the fraction 21/31 (67.74%) is reported as 67% for identifying gaps/future research needs, whereas one paragraph later the exact same fraction 21/31 is reported as 68% for including four or five definition components. In the Discussion, 4/31 (12.90%) is reported as 12% instead of 13%. All other reported percentages in the section round correctly to the nearest integer. These are minor presentation/truncation errors that do not affect the qualitative findings.
  - **Anchor (Results — Definition of evidence map (sec:sec8), `text`, `parsed/paper.md`):**
    > Thus, of the 31 evidence maps with elements of a definition, the most commonly stated component of the definition was a review of evidence to identify gaps or future research needs (67 %, 21/31).
  - **Anchor (Results — Definition of evidence map (sec:sec8), `text`, `parsed/paper.md`):**
    > Thus, 68 % (21/31) evidence maps with definitions included four or five of the five most common components.
  - **Anchor (Discussion (sec:sec14), `text`, `parsed/paper.md`):**
    > However, only four of 31 studies (12 %) satisfied all five of these components.
  - **Verification Command (`analysis`):** `python3 verify_percentages.py` (exit `0` — Confirmed 21/31 = 67.74% (rounds to 68%, reported as both 67% and 68%) and 4/31 = 12.90% (rounds to 13%, reported as 12%).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against the Abstract, Results ('Definition of evidence map'), and Discussion: 21/31 = 67.74% is reported as 67% for identifying gaps/future research needs and as 68% one paragraph later for including 4 or 5 components; 4/31 = 12.90% is reported as 12% in the Discussion instead of 13%. No footnote or appendix explains truncation versus rounding. Confirmed as a genuine minor reporting inconsistency.
  - **Verification Command (`analysis`):** `python3 verify_percentages.py` (exit `0` — Confirmed 21/31 = 67.74% (reported as both 67% and 68%) and 4/31 = 12.90% (reported as 12%).)

### [LOW] Denominator mismatch (30 vs 31) and citation-list count mismatch (16 vs 17) in definition synthesis (`tkt_d04bec5aa8d8`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In 'Definition of evidence map', the authors start from 39 included publications, collapse 8 online publications into 2 projects (GEM and headspace, -6) and 2 dual-publication pairs [41, 48, 49, 58] into 2 maps (-2), and state that 1 publication [32] provided neither definition nor citation (-1). That leaves 30 evidence maps with definitions/citations, yet the narrative immediately reports all proportions over a denominator of 31 (consistent with including [32] in Table 1's 24+2+5=31 collapsed entries). In the next paragraph, the text states 'Seventeen of the evidence maps included four of the five definition components' but lists 16 bracketed references ([16, 35–38, 40–42, 44–47, 51–53, 56]), so 1 + 3 + 16 = 20 rather than 21. These minor counting discrepancies do not change the review's main conclusion.

**Evidence Anchors:**
- **Location:** Results — Definition of evidence map (sec:sec8) (`text`, file `parsed/paper.md`)
> Of the 39 included studies, eight were associated with two evidence mapping projects: GEM [16, 62, 64, 65] and headspace [17, 61, 63, 66]; these publications were grouped by project in the following discussion since publications from the same project employ the same definition. In two instances, there were two publications from a single mapping project, and these were also grouped, resulting in two evidence maps from these four publications [41, 48, 49, 58]. One publication provided neither definition nor citation [32].
- **Location:** Results — Definition of evidence map (sec:sec8) (`text`, file `parsed/paper.md`)
> Seventeen of the evidence maps included four of the five definition components, including those that used a systematic process or visual depiction without explicitly stating this [16, 35–38, 40–42, 44–47, 51–53, 56].

**Math / Logic Trace:**

39 included - (8 - 2) online collapsing - (4 - 2) duplicate-pair collapsing = 31 total distinct maps (matching Table 1: 24 + 2 + 5 = 31). Subtracting 1 publication with neither definition nor citation [32] yields 30, not 31. Citation count in [16, 35-38, 40-42, 44-47, 51-53, 56] = 1 + 4 + 3 + 4 + 3 + 1 = 16, not 17.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_def_counts.py
```
- **Observed Summary:** Confirmed 39 - 6 - 2 - 1 = 30 vs reported denominator 31, and 16 cited refs in the 4-of-5 list vs text claim of 17.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In 'Definition of evidence map', the authors start from 39 included publications, collapse 8 online publications into 2 projects (GEM and headspace, -6) and 2 dual-publication pairs [41, 48, 49, 58] into 2 maps (-2), and state that 1 publication [32] provided neither definition nor citation (-1). That leaves 30 evidence maps with definitions/citations, yet the narrative immediately reports all proportions over a denominator of 31 (consistent with including [32] in Table 1's 24+2+5=31 collapsed entries). In the next paragraph, the text states 'Seventeen of the evidence maps included four of the five definition components' but lists 16 bracketed references ([16, 35–38, 40–42, 44–47, 51–53, 56]), so 1 + 3 + 16 = 20 rather than 21. These minor counting discrepancies do not change the review's main conclusion.
  - **Anchor (Results — Definition of evidence map (sec:sec8), `text`, `parsed/paper.md`):**
    > Of the 39 included studies, eight were associated with two evidence mapping projects: GEM [16, 62, 64, 65] and headspace [17, 61, 63, 66]; these publications were grouped by project in the following discussion since publications from the same project employ the same definition. In two instances, there were two publications from a single mapping project, and these were also grouped, resulting in two evidence maps from these four publications [41, 48, 49, 58]. One publication provided neither definition nor citation [32].
  - **Anchor (Results — Definition of evidence map (sec:sec8), `text`, `parsed/paper.md`):**
    > Seventeen of the evidence maps included four of the five definition components, including those that used a systematic process or visual depiction without explicitly stating this [16, 35–38, 40–42, 44–47, 51–53, 56].
  - **Verification Command (`analysis`):** `python3 verify_def_counts.py` (exit `0` — Confirmed 39 - 6 - 2 - 1 = 30 vs reported denominator 31, and 16 cited refs in the 4-of-5 list vs text claim of 17.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified: 39 included publications minus 6 (8 online pubs collapsed into GEM and headspace) minus 2 (2 dual-publication pairs [41,48,49,58]) equals 31 collapsed maps (matching Table 1's 24+2+5=31 entries). Although retention of [32] in the total denominator explains why N=31 was used in the 'no citations' count (15/31), calling all 31 'evidence maps with elements of a definition' contradicts the prior sentence stating [32] had neither definition nor citation. Furthermore, the sentence claiming 'Seventeen' 4-component maps lists exactly 16 references ([16, 35-38, 40-42, 44-47, 51-53, 56]), so 1 + 3 + 16 = 20, not 21. Confirmed as a genuine minor counting/reporting flaw.
  - **Verification Command (`analysis`):** `python3 verify_def_counts.py` (exit `0` — Confirmed 39 - 6 - 2 - 1 = 30 vs reported 31 denominator and 16 cited refs vs 17 claimed.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
