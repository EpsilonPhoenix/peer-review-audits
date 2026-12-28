# Audit Report: Advancing healthcare AI governance through a comprehensive maturity model based on systematic review

## Executive Summary

- **Paper ID:** `10_1038_s41746_026_02418_7_5648479ddd`
- **Status:** `completed`
- **Authors:** Rowan Hussein, Anna Zink, Bashar Ramadan, Frederick Matthew Howard, Maia Hightower, Sachin Shah, Brett K. Beaulieu‐Jones
- **Year:** 2026
- **Venue:** npj Digital Medicine
- **Discipline:** Health Sciences
- **DOI:** `10.1038/s41746-026-02418-7`
- **PMCID:** `PMC13004926`
- **Paper Type:** `review_survey`
- **Identification Strategy:** PRISMA-guided systematic review of 29 healthcare AI governance frameworks (2019-2024, PubMed/Medline search April 13, 2025 plus 2 grey literature and 2 manual additions), mapped onto 7 governance domains to synthesize Table 3 recommendations and the 5-level HAIRA maturity model.
- **Generated At:** 2026-12-28 22:10:26 UTC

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

- **`C1`** [Results (paragraph 1); Figure 1] (Tables: tab2): The search returned 2351 articles, narrowed to 2110 (2019-2024, deduplicated) and 260 in selected journals, resulting in 29 included articles (including 2 grey literature and 2 not indexed in the database).
  > The search process resulted in a final inclusion of 29 articles, including 2 additional articles from grey literature and 2 articles not indexed in the database, to ensure in-depth analysis (Fig. 1).
- **`C2`** [Results; Table 2] (Tables: tab2): Table 2 maps 29 included articles across 7 AI governance domains, reporting column totals of 17, 16, 6, 16, 16, 16, and 17 (sum 104) alongside individual row totals.
  > The selected articles and their recommendation categories are presented in Table 2. Across the literature, emphasis is placed on problem formulation, algorithm development/model training, and monitoring/maintenance.
- **`C3`** [Results (paragraphs 4-11); Table 2] (Tables: tab2): Seven included articles encompassed at least six of the seven domains of AI governance, which are summarized in Results (listing Abramoff, Bedoya, CHAI, Dagan, Kim, NIST AI RMF, and Roski).
  > Seven articles encompassed at least six of the seven domains of AI governance.
- **`C4`** [Results / Review of governance recommendations; Table 3] (Tables: tab3): Table 3 consolidates harmonized recommendations across the 7 governance domains for items supported by at least two reviewed articles.
  > Table 3 consolidates key recommendations from existing frameworks, including those supported by at least two reviewed articles.
- **`C5`** [Discussion; Table 4; Methods / Derivation of HAIRA] (Tables: tab4): The proposed Healthcare AI governance readiness assessment (HAIRA) defines 5 maturity levels (Level 1 Initial/Ad Hoc to Level 5 Leading) across the 7 governance domains using a minimum-domain (weakest-link) placement rule.
  > We apply a minimum-domain (“weakest-link”) rule: the HAIRA level is the highest level for which every domain meets the level’s minimum standard; if any domain falls short, overall placement is capped at the next lower level.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [MEDIUM] Four Table 2 column totals undercount checkmarks by 1 (sum 104 vs row-total sum 108) (`tkt_c9ecfb99100e`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Table 2 (29 included frameworks mapped across 7 AI governance domains), all 29 row totals match their checkmarks and sum to 108. However, the bottom 'Total number of papers addressing category' row undercounts 4 of the 7 columns by 1 each: Problem formulation (17 checkmarks vs reported 16), External algorithm evaluation and selection (7 vs 6), Algorithm development and model training (17 vs 16), and Model evaluation and validation (17 vs 16). Consequently, the reported column totals sum to 104 rather than 108.

**Evidence Anchors:**
- **Location:** Table 2 (totals row) (`table`, file `parsed/tables/tab2.json`)
> Total number of papers addressing category | 17 | 16 | 6 | 16 | 16 | 16 | 17 |

**Math / Logic Trace:**

Row totals (29 rows): 6+7+5+6+6+3+2+2+7+1+4+5+5+1+5+6+3+5+1+3+1+2+6+4+2+1+3+3+3 = 108. Reported column totals: 17+16+6+16+16+16+17 = 104 (deficit of 4). Actual checkmark counts per column: Org=17, Problem formulation=17 (rep 16), External eval=7 (rep 6), Algorithm dev=17 (rep 16), Model eval=17 (rep 16), Deployment=16, Monitoring=17.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 2 (29 included frameworks mapped across 7 AI governance domains), all 29 row totals match their checkmarks and sum to 108. However, the bottom 'Total number of papers addressing category' row undercounts 4 of the 7 columns by 1 each: Problem formulation (17 checkmarks vs reported 16), External algorithm evaluation and selection (7 vs 6), Algorithm development and model training (17 vs 16), and Model evaluation and validation (17 vs 16). Consequently, the reported column totals sum to 104 rather than 108.
  - **Anchor (Table 2 (totals row), `table`, `parsed/tables/tab2.json`):**
    > Total number of papers addressing category | 17 | 16 | 6 | 16 | 16 | 16 | 17 |
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against all 29 rows and 7 columns of Table 2: all row totals are exact and sum to 108, whereas the reported column totals row (17, 16, 6, 16, 16, 16, 17) sums to 104, undercounting Problem formulation (17 vs 16), External algorithm evaluation (7 vs 6), Algorithm development (17 vs 16), and Model evaluation (17 vs 16) by 1 each.

### [LOW] Summary of 'at least six domains' articles lists NIST (5 domains) and omits Callahan et al. (6 domains) (`tkt_43ccdf9ed8d0`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Results, the authors state that 'Seven articles encompassed at least six of the seven domains of AI governance' and summarize seven items: Abramoff et al., Bedoya et al., CHAI, Dagan et al., Kim et al., NIST AI RMF, and Roski et al. In Table 2, however, NIST AI RMF (grey) covers only 5 domains (missing External algorithm evaluation and Algorithm development), while Callahan et al. (FURM) [48] covers 6 domains and is omitted from that prose list.

**Evidence Anchors:**
- **Location:** Results (paragraph 4) (`text`, file `parsed/paper.md`)
> Seven articles encompassed at least six of the seven domains of AI governance. The insights and recommendations from these comprehensive works have been analyzed and incorporated into our broader synthesis and generalizations. Below is a broad summary of their foci:
- **Location:** Results (paragraph 10) (`text`, file `parsed/paper.md`)
> NIST AI Risk Management Framework (AI RMF)31 (grey literature) is built around four iterative, interconnected functions: govern, map, measure, and manage, with the objective of enabling trustworthy AI by emphasizing transparency, fairness, accountability, and robustness.

**Math / Logic Trace:**

Table 2 rows with >=6 checkmarks: Abramoff (6), Bedoya (7), Callahan (6), CHAI (6), Dagan (7), Kim (6), Roski (6) — total 7. NIST (grey) has 5 checkmarks in Table 2. Results prose lists NIST instead of Callahan.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Results, the authors state that 'Seven articles encompassed at least six of the seven domains of AI governance' and summarize seven items: Abramoff et al., Bedoya et al., CHAI, Dagan et al., Kim et al., NIST AI RMF, and Roski et al. In Table 2, however, NIST AI RMF (grey) covers only 5 domains (missing External algorithm evaluation and Algorithm development), while Callahan et al. (FURM) [48] covers 6 domains and is omitted from that prose list.
  - **Anchor (Results (paragraph 4), `text`, `parsed/paper.md`):**
    > Seven articles encompassed at least six of the seven domains of AI governance. The insights and recommendations from these comprehensive works have been analyzed and incorporated into our broader synthesis and generalizations. Below is a broad summary of their foci:
  - **Anchor (Results (paragraph 10), `text`, `parsed/paper.md`):**
    > NIST AI Risk Management Framework (AI RMF)31 (grey literature) is built around four iterative, interconnected functions: govern, map, measure, and manage, with the objective of enabling trustworthy AI by emphasizing transparency, fairness, accountability, and robustness.
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 2: the 7 frameworks covering >=6 domains are Abramoff (6), Bedoya (7), Callahan (6), CHAI (6), Dagan (7), Kim (6), and Roski (6). Results prose instead lists NIST AI RMF (5 domains in Table 2) and omits Callahan et al. [48] (6 domains).


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
