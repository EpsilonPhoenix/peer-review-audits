# Audit Report: Reporting Guideline for Chatbot Health Advice Studies: The CHART Statement

## Executive Summary

- **Paper ID:** `10_1001_jamanetworkopen_2025_30220_a467cc1e76`
- **Status:** `completed`
- **Authors:** The CHART Collaborative, Bright Huo, Gary S. Collins, David Chartash, Arun James Thirunavukarasu, Annette Flanagin, Alfonso Iorio, Giovanni Enrico Cacciamani, Xi Chen, Nan Liu, Piyush Mathur, An‐Wen Chan, Christine M. Laine, Daniela Pacella, Michael Berkwits, Stavros Athanasios Antoniou, Jennifer Camaradou, Carolyn Canfield, Michael Mittelman, Timothy Feeney, Elizabeth Loder, Riaz Ahmed Agha, Ashirbani Saha, Julio M. Mayol, Anthony Paulo Sunjaya, Hugh Harvey, Jeremy Y. Ng, Tyler McKechnie, Yung Lee, Nipun Verma, Gregor Štiglic, Melissa D. McCradden, Karim Ramji, Vanessa Boudreau, Monica Ortenzi, Joerg J Meerpohl, Per Olav Vandvik, Thomas Agoritsas, Diana S. Samuel, Helen Frankish, Michael Anderson, Xiaomei Yao, Stacy Loeb, Cynthia Lokker, Xiaoxuan Liu, Eliseo Güallar, Gordon Henry Guyatt
- **Year:** 2025
- **Venue:** JAMA Network Open
- **Discipline:** Health Sciences
- **DOI:** `10.1001/jamanetworkopen.2025.30220`
- **PMCID:** `PMC12315282`
- **Paper Type:** `methodological`
- **Identification Strategy:** Modified asynchronous two-round Delphi consensus survey (n=531/1043 respondents) informed by a systematic review (7,752 screened, 137 included studies), followed by three synchronous expert panel consensus meetings (n=48 stakeholders) and two rounds of pilot testing.
- **Generated At:** 2026-12-28 22:12:18 UTC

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

- **`C1`** [sec:sec2]: A systematic review screened 7,752 articles to identify 137 eligible CHA studies and generated 120 candidate checklist items.
  > We screened 7752 articles to identify 137 eligible articles of interest. Considerable variation in methodology and reporting was observed, and we identified 120 candidate checklist items for CHART (Appendix 1).
- **`C2`** [sec:sec3]: 531 of 1,043 invited advisory committee members (50.9%) completed both Delphi rounds, adding 28 candidate items and rating a total of 140 candidate checklist items for expert panel review.
  > A total of 531/1043 (50.9%) members participated in both Delphi consensus rounds, rating a total of 140 candidate checklist items for review by the expert panel (Appendix 1).
- **`C3`** [sec:sec4] (Tables: tab2, tab3): An international panel of 48 stakeholders used an 80% consensus threshold across three 4-hour Zoom meetings (12 collective hours) to finalize 12 checklist items and 9 abstract checklist items.
  > After extensive discussion, the expert panel reached consensus on 12 checklist items (Appendix 2) and 9 abstract checklist items (Appendix 3).
- **`C4`** [sec:abstract / sec:sec7 / tab2] (Tables: tab2): The finalized CHART checklist consists of 12 items and 39 subitems covering Title & Abstract, Introduction, Methods, Results, Discussion, and Open Science.
  > The CHART checklist consists of 12 items comprising 39 subitems for the complete and transparent reporting of CHA studies.
- **`C5`** [sec:sec5]: Two rounds of iterative pilot testing by groups of five authors evaluating 10 published CHA studies reached saturation with no items flagged as inappropriate.
  > Saturation was reached after two rounds of pilot testing.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [LOW] Delphi candidate checklist item counts do not reconcile (120 + 28 = 148 vs. reported 140) (`tkt_950b8bb02980`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The Methods section reports identifying 120 candidate checklist items from the systematic review (referencing Appendix 1). The Modified Delphi section then reports that advisory committee members generated 28 additional candidate checklist items across both rounds, yet concludes that members rated a total of 140 candidate checklist items for review by the expert panel (also referencing Appendix 1). The 8-item discrepancy (120 + 28 = 148 vs. 140) is not explained in the main text.

**Evidence Anchors:**
- **Location:** sec:sec2 (`text`)
> we identified 120 candidate checklist items for CHART (Appendix 1).
- **Location:** sec:sec3 (`text`)
> generating a total of 28 additional candidate checklist items across both Delphi rounds. A total of 531/1043 (50.9%) members participated in both Delphi consensus rounds, rating a total of 140 candidate checklist items for review by the expert panel (Appendix 1).

**Math / Logic Trace:**

120 initial candidate checklist items + 28 additional candidate checklist items suggested across both Delphi rounds = 148 total items. The reported total rated for expert panel review is 140, leaving 8 items unaccounted for (diff = -8) with no mention of deduplication, merging, or removal.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_chart_counts.py
```
- **Observed Summary:** 120 + 28 = 148 vs reported 140 (diff = -8); 531/1043 = 50.91% matches reported 50.9%; Table 2 sums to 39 subitems as claimed.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The Methods section reports identifying 120 candidate checklist items from the systematic review (referencing Appendix 1). The Modified Delphi section then reports that advisory committee members generated 28 additional candidate checklist items across both rounds, yet concludes that members rated a total of 140 candidate checklist items for review by the expert panel (also referencing Appendix 1). The 8-item discrepancy (120 + 28 = 148 vs. 140) is not explained in the main text.
  - **Anchor (sec:sec2, `text`):**
    > we identified 120 candidate checklist items for CHART (Appendix 1).
  - **Anchor (sec:sec3, `text`):**
    > generating a total of 28 additional candidate checklist items across both Delphi rounds. A total of 531/1043 (50.9%) members participated in both Delphi consensus rounds, rating a total of 140 candidate checklist items for review by the expert panel (Appendix 1).
  - **Verification Command (`analysis`):** `python3 verify_chart_counts.py` (exit `0` — 120 + 28 = 148 vs reported 140 (diff = -8); 531/1043 = 50.91% matches reported 50.9%; Table 2 sums to 39 subitems as claimed.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Methods (sec:sec2) and Modified Delphi (sec:sec3): the paper states 120 candidate items were identified initially and 28 additional candidate items were suggested across both Delphi rounds (120 + 28 = 148), yet reports 140 candidate checklist items rated for the expert panel with no explanation of how 8 items were merged, deduplicated, or removed. Confirmed as a minor accounting discrepancy.
  - **Anchor (sec:sec2, `text`):**
    > we identified 120 candidate checklist items for CHART (Appendix 1).
  - **Verification Command (`analysis`):** `python3 verify_chart_counts.py` (exit `0` — Confirmed 120 + 28 = 148 vs reported 140 (diff = -8).)

### [LOW] Internal table and subitem cross-reference errors in Results and Discussion (`tkt_06d722728d80`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Two localized cross-reference errors appear in the main text relative to Tables 2 and 3. First, the Results section directs readers to '(item 12) (Table 3)' for training data, ethics, privacy, licensing, and data access, but Table 3 (the Abstract Checklist) covers only parent items 2–10 and omits item 12 completely (item 12 appears in Table 2). Second, the Bias and Patient Safety section cites '(item 5biii, item 7bii)' for including patients in CHA studies; in Table 2, patient and public involvement during prompt engineering is subitem 5aiii, whereas 5b has no subitems.

**Evidence Anchors:**
- **Location:** sec:sec7 (`text`)
> whether the training data can be accessed (item 12) (Table 3).
- **Location:** sec:sec12 (`text`)
> (item 5biii, item 7bii)

**Math / Logic Trace:**

Table 3 contains rows for items 2a–10a only (no item 12). Table 2 contains item 5aiii ('Provide details of any patient and public involvement during prompt engineering') and item 5b ('Provide study prompts') with no 5biii subitem.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Two localized cross-reference errors appear in the main text relative to Tables 2 and 3. First, the Results section directs readers to '(item 12) (Table 3)' for training data, ethics, privacy, licensing, and data access, but Table 3 (the Abstract Checklist) covers only parent items 2–10 and omits item 12 completely (item 12 appears in Table 2). Second, the Bias and Patient Safety section cites '(item 5biii, item 7bii)' for including patients in CHA studies; in Table 2, patient and public involvement during prompt engineering is subitem 5aiii, whereas 5b has no subitems.
  - **Anchor (sec:sec7, `text`):**
    > whether the training data can be accessed (item 12) (Table 3).
  - **Anchor (sec:sec12, `text`):**
    > (item 5biii, item 7bii)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently confirmed against Tables 2 and 3: Table 3 contains only items 2a–10a (no item 12), so '(item 12) (Table 3)' in Results misdirects readers; and Table 2 contains subitem 5aiii ('patient and public involvement during prompt engineering') with no 5biii subitem, so '(item 5biii, item 7bii)' in Discussion is a typographical cross-reference error. Both are minor and do not affect the guideline content.
  - **Anchor (sec:sec7, `text`):**
    > whether the training data can be accessed (item 12) (Table 3).


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
