# Audit Report: Apoio ao aleitamento materno pelos profissionais de saúde: revisão integrativa da literatura

## Executive Summary

- **Paper ID:** `10_1016_j_rpped_2014_10_002_694795250e`
- **Status:** `completed`
- **Authors:** Jordana Moreira de Almeida, Sylvana de Araújo Barros Luz, Fábio da Veiga Ued
- **Year:** 2015
- **Venue:** Revista Paulista de Pediatria
- **Discipline:** Health Sciences
- **DOI:** `10.1016/j.rpped.2014.10.002`
- **PMCID:** `PMC4620964`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Integrative literature review screening 1,396 records from 7 databases (1997-2013) to select 18 studies classified by Stetler et al. levels of evidence (III-IV)
- **Generated At:** 2026-12-28 22:23:52 UTC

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

- **`C1`** [Abstract and Results (sec7), Table 1] (Tables: t02): Of 1,396 studies retrieved across 7 databases, 1,369 were excluded on title/abstract and 9 of the remaining 27 were excluded for not meeting inclusion criteria, yielding 18 included articles.
  > Therefore, in this integrative review, 27 studies were potentially relevant to be analyzed, based on the reading and analysis of titles and abstracts, but nine did not meet the inclusion criteria, and were also excluded. Finally, this study included 18 articles
- **`C2`** [Results (sec7)] (Tables: t02): Among the 18 included articles, English was the most frequent language (60.0%), followed by Portuguese (40%).
  > As for the language, it seems the English language was the most frequent (60.0%), followed by Portuguese (40%).
- **`C3`** [Results (sec7), Table 1] (Tables: t02): Included studies were predominantly descriptive qualitative and review articles (levels of evidence III and IV), published 1997-2013, summarized in Table 1.
  > The articles found were published in the years 1997-2013 and are shown in Table 1.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [MEDIUM] Reported language breakdown (60.0% English, 40% Portuguese) is mathematically impossible for n = 18 articles (`tkt_15194a5fe55f`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `grim_failure`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Results states that 18 articles were included in the integrative review (consistent with Table 1, which lists 18 rows), and then reports: 'As for the language, it seems the English language was the most frequent (60.0%), followed by Portuguese (40%).' Neither percentage is mathematically possible for N = 18: 60.0% corresponds to 10.80 articles (nearest integers: 10/18 = 55.6%, 11/18 = 61.1%), and 40.0% corresponds to 7.20 articles (nearest integers: 7/18 = 38.9%, 8/18 = 44.4%). Even rounding to the nearest whole percent, 11/18 rounds to 61% and 7/18 rounds to 39%—not 60% and 40%.

**Evidence Anchors:**
- **Location:** Results (sec7) (`text`, file `parsed/paper.md`)
> Finally, this study included 18 articles
- **Location:** Results (sec7) (`text`, file `parsed/paper.md`)
> As for the language, it seems the English language was the most frequent (60.0%), followed by Portuguese (40%).

**Math / Logic Trace:**

For N = 18: 0.60 × 18 = 10.80 (non-integer). Nearest integer counts: 10/18 = 55.56% (diff 4.44 pp), 11/18 = 61.11% (diff 1.11 pp). For Portuguese: 0.40 × 18 = 7.20 (non-integer). Nearest integer counts: 7/18 = 38.89% (diff 1.11 pp), 8/18 = 44.44% (diff 4.44 pp). Neither 60.0% nor 40.0% can arise from any integer count divided by 18.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 -c "n=18; print(10/n*100, 11/n*100, 7/n*100, 8/n*100)"
```
- **Observed Summary:** 55.5556 61.1111 38.8889 44.4444

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Results states that 18 articles were included in the integrative review (consistent with Table 1, which lists 18 rows), and then reports: 'As for the language, it seems the English language was the most frequent (60.0%), followed by Portuguese (40%).' Neither percentage is mathematically possible for N = 18: 60.0% corresponds to 10.80 articles (nearest integers: 10/18 = 55.6%, 11/18 = 61.1%), and 40.0% corresponds to 7.20 articles (nearest integers: 7/18 = 38.9%, 8/18 = 44.4%). Even rounding to the nearest whole percent, 11/18 rounds to 61% and 7/18 rounds to 39%—not 60% and 40%.
  - **Anchor (Results (sec7), `text`, `parsed/paper.md`):**
    > Finally, this study included 18 articles
  - **Anchor (Results (sec7), `text`, `parsed/paper.md`):**
    > As for the language, it seems the English language was the most frequent (60.0%), followed by Portuguese (40%).
  - **Verification Command (`analysis`):** `python3 -c "n=18; print(10/n*100, 11/n*100, 7/n*100, 8/n*100)"` (exit `0` — 55.5556 61.1111 38.8889 44.4444)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified: for N = 18 included articles (confirmed by 18 rows in Table 1), 60.0% = 10.80 articles and 40.0% = 7.20 articles. Nearest integers are 10/18 (55.56%), 11/18 (61.11%), 7/18 (38.89%), and 8/18 (44.44%). Neither 60.0% nor 40% is possible from N = 18, even with rounding to the nearest whole percent (likely an approximate/hand-rounded summary or denominator error).
  - **Verification Command (`analysis`):** `python3 -c "n=18; print(10/n*100, 11/n*100, 7/n*100, 8/n*100)"` (exit `0` — 55.5556 61.1111 38.8889 44.4444)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
