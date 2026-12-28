# Audit Report: Overview of a formal scoping review on health system report cards

## Executive Summary

- **Paper ID:** `10_1186_1748_5908_5_2_f5910dfecd`
- **Status:** `completed`
- **Authors:** Susan Brien, Diane Lorenzetti, Steven J. Lewis, James M Kennedy, William Amin Ghali
- **Year:** 2010
- **Venue:** Implementation Science
- **Discipline:** Health Sciences
- **DOI:** `10.1186/1748-5908-5-2`
- **PMCID:** `PMC2823624`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Formal scoping review using the Arksey & O'Malley York framework across 14 peer-reviewed and grey literature databases (1980–June 2006, updated to November 2008), websites, reference lists, and stakeholder consultation.
- **Generated At:** 2026-12-28 22:21:03 UTC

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

- **`C1`** [Abstract; Results (sec:sec17)]: The review included 1,222 articles total across the four topic areas: effectiveness (n=194), methodology (n=815), stakeholder views (n=144), and ethics (n=69).
  > Each of the selected articles were categorized into the four focus areas: evidence of report card effectiveness in improving the quality of healthcare (n = 194); stakeholders' opinions, views and understanding of report cards (n = 144); articles addressing various methods (e.g., statistics, data sources, quality indicators, data display, distribution) of report cards (n = 815); and ethical considerations or issues that have arisen due to health system report card use (n = 69; Figure 1).
- **`C2`** [Abstract; Results (sec:sec17)]: Abstract reports 10,102 articles identified from database searches (821 relevant + 401 additional = 1,222), whereas Results reports 10,218 identified (942 + 280 = 1,221 charted).
  > A total of 10,218 articles were initially identified as potentially relevant from our search of the peer-reviewed and grey literature electronic databases. Using the abstract screening tool, 976 articles were retrieved for charting. Of these articles, 821 were read in more detail and charted. An additional 121 items from website searching and other sources (e.g. reference lists) were charted for a total of 942 articles in the initial round of searching. Updating the electronic databases search yielded an additional 3,014 articles, of which 280 were charted, for a total of 1,221 articles charted.
- **`C3`** [Results (sec:sec19)]: Level-of-reporting counts list 328 system/plan, 443 hospital/facility, 159 group, 167 individual, 22 spanning two or more levels, and 125 not applicable/unclear.
  > More specifically, 328 articles pertained to quality reporting at the level of healthcare system or healthcare plan. Four hundred and forty-three articles described an aspect of quality reporting at the level of hospitals or other healthcare facilities (e.g., nursing home, long-term care facility or psychiatric facility). One hundred and fifty-nine articles focused on quality of care provided by groups of healthcare providers such as clinical departments, groups of physicians, nurses or other providers (e.g., therapists), and 167 articles pertained to healthcare quality provided by individual physicians, nurses, or other providers. Twenty-two articles spanned two or more of these healthcare levels, and for 125 articles it was either not an applicable or relevant categorization (e.g., a specific statistical model) or it was not immediately apparent at what level the article reported on healthcare quality.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_d791910d8e47` | `sample_drift` | `HIGH` | sec:sec17 | max_N=815 | min_analysis_N=69 (-746, -91.5%) | Unexplained sample size drop from 815 (sec:abstract) to 69 (sec:sec17): drop of 746 observations (91.5%) with no nearby exclusion/attrition explanation. (`n = 815 (sec:abstract) -> n = 69 (sec:sec17)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [LOW] Abstract vs Results search-hit mismatch (10,102 vs 10,218) and charting sum error (942 + 280 = 1,222, reported as 1,221) (`tkt_f1666816b66d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In the Abstract, 10,102 articles are reported from searching the literature databases, with 821 relevant + 401 additional = 1,222 total included (matching the topic sum 194+144+815+69=1,222). In Results ('Overview of results'), the initial database total is given as 10,218 (116 higher), and 821 + 121 = 942 plus 280 is misstated as '1,221 articles charted' instead of 1,222. These are minor arithmetic/reporting typos that do not affect the scoping review's findings.

**Evidence Anchors:**
- **Location:** Abstract — Results (`text`, file `parsed/paper.md`)
> Results: A total of 10,102 articles were identified from searching the literature databases, 821 were deemed relevant to our scoping review. An additional 401 were identified from updates, website searching, references lists, key journals, and stakeholder suggestions for a total of 1,222 included articles.
- **Location:** Results — Overview of results (sec:sec17) (`text`, file `parsed/paper.md`)
> A total of 10,218 articles were initially identified as potentially relevant from our search of the peer-reviewed and grey literature electronic databases. Using the abstract screening tool, 976 articles were retrieved for charting. Of these articles, 821 were read in more detail and charted. An additional 121 items from website searching and other sources (e.g. reference lists) were charted for a total of 942 articles in the initial round of searching. Updating the electronic databases search yielded an additional 3,014 articles, of which 280 were charted, for a total of 1,221 articles charted.

**Math / Logic Trace:**

10,218 - 10,102 = 116 discrepancy in initial database records. 821 + 121 + 280 = 942 + 280 = 1,222 != 1,221 (off by 1). Topic sum: 194 + 144 + 815 + 69 = 1,222.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_scoping_counts.py
```
- **Observed Summary:** Confirmed 10,218 - 10,102 = 116 and 942 + 280 = 1,222 (vs 1,221 reported in Results).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In the Abstract, 10,102 articles are reported from searching the literature databases, with 821 relevant + 401 additional = 1,222 total included (matching the topic sum 194+144+815+69=1,222). In Results ('Overview of results'), the initial database total is given as 10,218 (116 higher), and 821 + 121 = 942 plus 280 is misstated as '1,221 articles charted' instead of 1,222. These are minor arithmetic/reporting typos that do not affect the scoping review's findings.
  - **Anchor (Abstract — Results, `text`, `parsed/paper.md`):**
    > Results: A total of 10,102 articles were identified from searching the literature databases, 821 were deemed relevant to our scoping review. An additional 401 were identified from updates, website searching, references lists, key journals, and stakeholder suggestions for a total of 1,222 included articles.
  - **Anchor (Results — Overview of results (sec:sec17), `text`, `parsed/paper.md`):**
    > A total of 10,218 articles were initially identified as potentially relevant from our search of the peer-reviewed and grey literature electronic databases. Using the abstract screening tool, 976 articles were retrieved for charting. Of these articles, 821 were read in more detail and charted. An additional 121 items from website searching and other sources (e.g. reference lists) were charted for a total of 942 articles in the initial round of searching. Updating the electronic databases search yielded an additional 3,014 articles, of which 280 were charted, for a total of 1,221 articles charted.
  - **Verification Command (`analysis`):** `python3 verify_scoping_counts.py` (exit `0` — Confirmed 10,218 - 10,102 = 116 and 942 + 280 = 1,222 (vs 1,221 reported in Results).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified with verify_scoping_counts.py. Both are genuine minor arithmetic/reporting discrepancies; forensics sample_drift flag correctly dismissed.

### [LOW] Level-of-reporting article counts sum to 1,244 instead of 1,222 (22 articles double-counted) (`tkt_0a4f3e697bc4`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Results ('Level of healthcare quality reporting'), the counts are 328 (system/plan) + 443 (hospital/facility) + 159 (group) + 167 (individual) + 22 (two or more levels) + 125 (not applicable/unclear) = 1,244, exceeding 1,222 by exactly 22. The text does not clarify that the 22 multi-level articles are non-mutually-exclusive overlaps with the four primary levels (which would sum to 1,222 if the 22 are excluded). Minor reporting ambiguity.

**Evidence Anchors:**
- **Location:** Results — Level of healthcare quality reporting (sec:sec19) (`text`, file `parsed/paper.md`)
> More specifically, 328 articles pertained to quality reporting at the level of healthcare system or healthcare plan. Four hundred and forty-three articles described an aspect of quality reporting at the level of hospitals or other healthcare facilities (e.g., nursing home, long-term care facility or psychiatric facility). One hundred and fifty-nine articles focused on quality of care provided by groups of healthcare providers such as clinical departments, groups of physicians, nurses or other providers (e.g., therapists), and 167 articles pertained to healthcare quality provided by individual physicians, nurses, or other providers. Twenty-two articles spanned two or more of these healthcare levels, and for 125 articles it was either not an applicable or relevant categorization (e.g., a specific statistical model) or it was not immediately apparent at what level the article reported on healthcare quality.

**Math / Logic Trace:**

328 + 443 + 159 + 167 + 22 + 125 = 1,244. 1,244 - 1,222 = 22.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_scoping_counts.py
```
- **Observed Summary:** Confirmed level counts sum to 1,244 (+22 over 1,222).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Results ('Level of healthcare quality reporting'), the counts are 328 (system/plan) + 443 (hospital/facility) + 159 (group) + 167 (individual) + 22 (two or more levels) + 125 (not applicable/unclear) = 1,244, exceeding 1,222 by exactly 22. The text does not clarify that the 22 multi-level articles are non-mutually-exclusive overlaps with the four primary levels (which would sum to 1,222 if the 22 are excluded). Minor reporting ambiguity.
  - **Anchor (Results — Level of healthcare quality reporting (sec:sec19), `text`, `parsed/paper.md`):**
    > More specifically, 328 articles pertained to quality reporting at the level of healthcare system or healthcare plan. Four hundred and forty-three articles described an aspect of quality reporting at the level of hospitals or other healthcare facilities (e.g., nursing home, long-term care facility or psychiatric facility). One hundred and fifty-nine articles focused on quality of care provided by groups of healthcare providers such as clinical departments, groups of physicians, nurses or other providers (e.g., therapists), and 167 articles pertained to healthcare quality provided by individual physicians, nurses, or other providers. Twenty-two articles spanned two or more of these healthcare levels, and for 125 articles it was either not an applicable or relevant categorization (e.g., a specific statistical model) or it was not immediately apparent at what level the article reported on healthcare quality.
  - **Verification Command (`analysis`):** `python3 verify_scoping_counts.py` (exit `0` — Confirmed level counts sum to 1,244 (+22 over 1,222).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified with verify_scoping_counts.py. Both are genuine minor arithmetic/reporting discrepancies; forensics sample_drift flag correctly dismissed.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
