# Audit Report: Combined use of the Consolidated Framework for Implementation Research (CFIR) and the Theoretical Domains Framework (TDF): a systematic review

## Executive Summary

- **Paper ID:** `10_1186_s13012_016_0534_z_2c1eddaa21`
- **Status:** `completed`
- **Authors:** Sarah Abigail Birken, Byron J. Powell, Justin Presseau, M. Alexis Kirk, Fabiana Lorencatto, Natalie J. Gould, Christopher Michael Shea, Bryan Jeffrey Weiner, Jill J. Francis, Yan Yu, Emily Ruth Haines, Laura J. Damschroder
- **Year:** 2017
- **Venue:** Implementation Science
- **Discipline:** Health Sciences
- **DOI:** `10.1186/s13012-016-0534-z`
- **PMCID:** `PMC5217749`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Qualitative systematic review (PRISMA-compliant, PROSPERO CRD42015027615) searching MEDLINE/PubMed, PsycInfo, Web of Science, and Google Scholar for empirical studies and protocols using both CFIR and TDF, synthesized via framework analysis.
- **Generated At:** 2026-12-28 22:20:45 UTC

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

- **`C1`** [Abstract; Results (sec:sec7); Table 1] (Tables: tab1): From 95 publications (18 duplicates removed, 65 excluded of 77 screened), 12 empirical records using CFIR+TDF were included: 5 protocols and 7 completed studies.
  > Our search yielded 95 publications. We removed 18 duplicates, leaving 77 for screening; of these, we excluded 65 publications because they did not mention both the CFIR and the TDF, were not written in English, or did not report a protocol or results of empirical studies (see Fig. 1). We identified 12 CFIR + TDF articles; the final list of included studies comprised five protocols for empirical studies (Gould [22], Prior [23], Manca [24], Graham-Rowe [25], Sales [26]) and seven completed empirical studies (Murphy [27], English [28], Bunger [29], Moullin [30], Newlands [31], Templeton [32], Elouafkaoui [33]).
- **`C2`** [Abstract; Stated rationale (sec:sec17); Discussion (sec:sec18); Table 2] (Tables: tab2): Eight of 12 studies explicitly stated a rationale for using CFIR+TDF: 3 cited multiple study purposes (Prior, Manca, Murphy) and 6 cited multiple conceptual levels (Gould, Prior, Graham-Rowe, Sales, Moullin, Templeton), with Prior citing both; 4 studies stated no explicit rationale.
  > Three studies indicated that using CFIR + TDF addressed multiple study purposes. Six studies indicated that using CFIR + TDF addressed multiple conceptual levels. Four studies did not explicitly state their rationale for using CFIR + TDF.
- **`C3`** [Stated rationale (sec:sec17); Table 2] (Tables: tab2): No included study cited accounting for multiple theoretical perspectives or adequately operationalizing key constructs as its rationale for combining CFIR and TDF.
  > None of the studies’ rationales for using CFIR + TDF related to accounting for multiple theoretical perspectives or adequately operationalizing key constructs.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Implications section states 'six' studies cited multiple purposes, contradicting Abstract, Results, Discussion, and Table 2 (three studies) (`tkt_9f1bec32c69b`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In the Implications section, the authors state that 'six included studies suggested that either the CFIR or the TDF offered an overarching perspective on implementation determinants, whereas the other was described as more conducive to translating findings into practical approaches to implementation.' This doubles the verified count of three studies (Manca et al. [24], Murphy et al. [27], Prior et al. [23]) consistently reported in the Abstract, Results, Discussion, and Table 2.

**Evidence Anchors:**
- **Location:** Implications (sec:sec19) (`text`, file `parsed/paper.md`)
> Specifically, authors of six included studies suggested that either the CFIR or the TDF offered an overarching perspective on implementation determinants, whereas the other was described as more conducive to translating findings into practical approaches to implementation.
- **Location:** Results - Stated rationale (sec:sec17) (`text`, file `parsed/paper.md`)
> Of the eight studies that explicitly stated their rationale for using CFIR + TDF, three indicated that the CFIR and the TDF addressed different purposes (Prior [23], Manca [24], Murphy [27]).

**Math / Logic Trace:**

Table 2 counts across N=12 included studies: Purpose = 3 (Manca [24], Murphy [27], Prior [23]); Conceptual level = 6 (Gould [22], Graham-Rowe [25], Moullin [30], Prior [23], Sales [26], Templeton [32]); Union = 8 (overlap = Prior [23]); No stated rationale = 4 (Bunger [29], Elouafkaoui [33], English [28], Newlands [31]). Implications erroneously substitutes 'six' for 'three' on the purpose count (likely duplicating 'six' from the adjacent conceptual-level sentence).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In the Implications section, the authors state that 'six included studies suggested that either the CFIR or the TDF offered an overarching perspective on implementation determinants, whereas the other was described as more conducive to translating findings into practical approaches to implementation.' This doubles the verified count of three studies (Manca et al. [24], Murphy et al. [27], Prior et al. [23]) consistently reported in the Abstract, Results, Discussion, and Table 2.
  - **Anchor (Implications (sec:sec19), `text`, `parsed/paper.md`):**
    > Specifically, authors of six included studies suggested that either the CFIR or the TDF offered an overarching perspective on implementation determinants, whereas the other was described as more conducive to translating findings into practical approaches to implementation.
  - **Anchor (Results - Stated rationale (sec:sec17), `text`, `parsed/paper.md`):**
    > Of the eight studies that explicitly stated their rationale for using CFIR + TDF, three indicated that the CFIR and the TDF addressed different purposes (Prior [23], Manca [24], Murphy [27]).
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 2, Abstract, Results (sec:sec17), Discussion (sec:sec18), and Implications (sec:sec19). Exactly 3 studies cited multiple purposes (Manca [24], Murphy [27], Prior [23]), not 6 as stated in Implications. Impact correctly rated minor.
  - **Anchor (Implications (sec:sec19), `text`, `parsed/paper.md`):**
    > Specifically, authors of six included studies suggested that either the CFIR or the TDF offered an overarching perspective on implementation determinants, whereas the other was described as more conducive to translating findings into practical approaches to implementation.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
