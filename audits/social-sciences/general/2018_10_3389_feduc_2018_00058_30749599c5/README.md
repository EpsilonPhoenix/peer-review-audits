# Audit Report: A Systematic Review of Factors That Influence Youths Career Choices—the Role of Culture

## Executive Summary

- **Paper ID:** `10_3389_feduc_2018_00058_30749599c5`
- **Status:** `completed`
- **Authors:** Peter Akosah-Twumasi, Theophilus I. Emeto, Daniel Lindsay, Komla Tsey, Bunmi S. Malau‐Aduli
- **Year:** 2018
- **Venue:** Frontiers in Education
- **Discipline:** Social Sciences
- **DOI:** `10.3389/feduc.2018.00058`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Systematic review following Joanna Briggs Institute (JBI) format searching ERIC, PsycINFO, Scopus, and Informit (Jan 1997-May 2018), synthesizing 30 included peer-reviewed studies (29 quantitative, 1 qualitative) using Carpenter and Foster's 3-dimensional framework.
- **Generated At:** 2026-12-28 22:17:14 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 1 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 1 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Results - Study Selection] (Tables: table_1): PRISMA screening reduced 5,201 database + 38 hand-searched records to 597 deduplicated records, 76 full-text articles, and 30 included studies (29 quantitative, 1 qualitative).
  > Applying this screening process resulted in 30 studies for inclusion in the qualitative review synthesis (see Figure 1).
- **`C2`** [Results - Study Characteristics] (Tables: table_1): Of the 30 included studies, 14 examined both collectivist and individualistic settings, 12 collectivist only, 3 collectivist-to-individualistic migrants, and 1 both dimensions within a single setting.
  > Fourteen studies included participants from both collectivist and individualistic cultural settings
- **`C3`** [Results - Quality of Methods] (Tables: table_6): Of the 29 quantitative studies appraised with the JBI cross-sectional tool (Table 2B), 9 (31%) scored 6.5-7 (high quality) and 20 (69%) were moderate quality.
  > Using the JBI cross-sectional CA tool, 9 of the 29 quantitative studies (31 %) were of sound methodology (score of 6.5–7). The other 20 studies (69 %) were of moderate quality (Table 2B).

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Study-count mismatches and double-counted citations in Study Characteristics (`tkt_cd3cc40d3119`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In the Results 'Study Characteristics' paragraph, the authors report that 14 studies examined both collectivist and individualistic settings, 12 focused on collectivist settings, 3 examined migrants moving from collectivist to individualistic settings, and 1 considered both dimensions in a single setting (14+12+3+1=30). However, counting the parenthetical citations shows 18 studies in the first list (it includes all 4 studies from the migrant and single-setting groups: Howard et al., 2009; Hui and Lent, 2018; Polenova et al., 2018; Tao et al., 2018) and only 11 in the collectivist-only list (missing Sawitri and Creed, 2015, which appears in the factor breakdown above). This is a localized reporting inconsistency that does not affect the qualitative synthesis.

**Evidence Anchors:**
- **Location:** Results - Study Characteristics, p. 4 (`text`, file `parsed/paper.md`)
> Fourteen studies included participants from both collectivist and individualistic cultural settings
- **Location:** Results - Study Characteristics, p. 4 (`text`, file `parsed/paper.md`)
> Twelve studies focused on collectivist cultural settings

**Math / Logic Trace:**

18 citations listed under 'Fourteen studies' minus 4 overlapping citations (Howard et al., 2009; Hui and Lent, 2018; Polenova et al., 2018; Tao et al., 2018) leaves 14 unique studies in that group; 11 citations listed under 'Twelve studies' omits 1 study; union across all 4 lists = 29 unique citations (1 short of 30).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In the Results 'Study Characteristics' paragraph, the authors report that 14 studies examined both collectivist and individualistic settings, 12 focused on collectivist settings, 3 examined migrants moving from collectivist to individualistic settings, and 1 considered both dimensions in a single setting (14+12+3+1=30). However, counting the parenthetical citations shows 18 studies in the first list (it includes all 4 studies from the migrant and single-setting groups: Howard et al., 2009; Hui and Lent, 2018; Polenova et al., 2018; Tao et al., 2018) and only 11 in the collectivist-only list (missing Sawitri and Creed, 2015, which appears in the factor breakdown above). This is a localized reporting inconsistency that does not affect the qualitative synthesis.
  - **Anchor (Results - Study Characteristics, p. 4, `text`, `parsed/paper.md`):**
    > Fourteen studies included participants from both collectivist and individualistic cultural settings
  - **Anchor (Results - Study Characteristics, p. 4, `text`, `parsed/paper.md`):**
    > Twelve studies focused on collectivist cultural settings
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Results - Study Characteristics (p. 4): 18 citations are listed in the 'Fourteen studies' group (including all 4 from the migrant and single-setting groups), 11 are listed in the 'Twelve studies' group (omitting 1 study), yielding 29 unique citations across the 4 lists rather than 30. Appropriately graded as minor since it is a localized citation-grouping inconsistency that does not affect the qualitative synthesis.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
