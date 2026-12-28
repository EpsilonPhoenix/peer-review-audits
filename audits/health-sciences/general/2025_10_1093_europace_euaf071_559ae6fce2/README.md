# Audit Report: State of the Art of Artificial Intelligence in Clinical Electrophysiology in 2025: A Scientific Statement of the European Heart Rhythm Association (EHRA) of the ESC, the Heart Rhythm Society (HRS), and the ESC Working Group on E-Cardiology

## Executive Summary

- **Paper ID:** `10_1093_europace_euaf071_559ae6fce2`
- **Status:** `completed`
- **Authors:** Emma Svennberg, Janet K. Han, Enrico Gianluca Caiani, Sandy Engelhardt, Sabine Ernst, Paul A. Friedman, Rodrigue Garcia, Hamid Ghanbari, Gerhard Hindricks, Sharon H Man, José Millet, Sanjiv M. Narayan, G. André Ng, Peter A. Noseworthy, Fleur V.Y. Tjong, Julia Ramírez, Jagmeet P. Singh, Natalia A. Trayanova, David Duncker, Jacob Tfelt‐Hansen, Joseph Barker, Rubén Casado-Arroyo, Neal A. Chatterjee, Giulio Conte, Søren Zöga Diederichsen, Dominik Linz, Arun Umesh Mahtani, Alessandro Zorzi
- **Year:** 2025
- **Venue:** EP Europace
- **Discipline:** Health Sciences
- **DOI:** `10.1093/europace/euaf071`
- **PMCID:** `PMC12123071`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Modified two-round Delphi consensus process developing a 29-item (+2 unnumbered Title/Conclusion) EHRA AI reporting checklist, applied retrospectively to 55 EP AI studies (31 AF, 18 SCD, 6 EP lab) published May 2021 to May 2024.
- **Generated At:** 2026-12-28 21:59:35 UTC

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

- **`C1`** [Abstract]: The Abstract claims that in no domain did reporting of a specific checklist item exceed 55% of included papers.
  > Results differed between the different domains, but in no domain reporting of a specific item exceeded 55% of included papers.
- **`C2`** [AI in AF management — Checklist application] (Tables: euaf071_t2): In the atrial fibrillation (AF) domain (31 papers), 16 of 29 checklist items (55%) were reported by >=85% of papers, with 8 of 13 Methods items (61.5%) reported by >=85% and only 2 of 31 papers (6%) addressing trial registration.
  > The application of the EHRA AI checklist to all identified papers showed that 16 of 29 items (55%) were reported at a very good level (i.e. reported by ≥85% of papers).
- **`C3`** [AI in the EP lab — Checklist application] (Tables: euaf071_t2): In the EP lab domain (6 papers), 13 of 29 items (45%) were reported by >=85% of papers, while balanced groups, missingness/poor data, and external validation were reported by only 1 of 6 papers (17%) each.
  > Applying the EHRA AI checklist to these papers showed that 13 of 29 items (45%) were reported by ≥85% of papers (very well reported).

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [HIGH] Abstract directly contradicts Results by claiming no item exceeded 55% reporting across papers (confusing % of items >=85% with % of papers) (`tkt_0c82537eee51`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The Abstract states: 'Results differed between the different domains, but in no domain reporting of a specific item exceeded 55% of included papers.' However, the Results section reports the exact opposite numerator/denominator: in atrial fibrillation (AF, n=31), '16 of 29 items (55%) were reported at a very good level (i.e. reported by >=85% of papers)'; in EP lab applications (n=6), '13 of 29 items (45%) were reported by >=85% of papers (very well reported).' Thus, 55% is the maximum share of checklist *items* that achieved >=85% reporting across papers, NOT an upper bound on how often any specific item was reported across papers.

**Evidence Anchors:**
- **Location:** Abstract (`text`)
> Results differed between the different domains, but in no domain reporting of a specific item exceeded 55% of included papers.
- **Location:** AI in AF management — Checklist application (`text`)
> The application of the EHRA AI checklist to all identified papers showed that 16 of 29 items (55%) were reported at a very good level (i.e. reported by ≥85% of papers).
- **Location:** AI in the EP lab — Checklist application (`text`)
> Applying the EHRA AI checklist to these papers showed that 13 of 29 items (45%) were reported by ≥85% of papers (very well reported).

**Math / Logic Trace:**

AF domain (31 papers): 16 / 29 = 55.17% (reported 55%) of checklist items were reported by >=85% of papers. EP lab domain (6 papers): 13 / 29 = 44.83% (reported 45%) of checklist items were reported by >=85% of papers. Therefore, at least 16 items in AF and 13 items in EP lab were reported by >=85% of papers, directly contradicting the Abstract's claim that 'in no domain reporting of a specific item exceeded 55% of included papers' (85% > 55%).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_ehra_abstract.py
```
- **Observed Summary:** AF: 16/29 = 55.17% of items reported by >=85% of papers; EP lab: 13/29 = 44.83% of items reported by >=85% of papers (contradicts Abstract's 55% per-item cap).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The Abstract states: 'Results differed between the different domains, but in no domain reporting of a specific item exceeded 55% of included papers.' However, the Results section reports the exact opposite numerator/denominator: in atrial fibrillation (AF, n=31), '16 of 29 items (55%) were reported at a very good level (i.e. reported by >=85% of papers)'; in EP lab applications (n=6), '13 of 29 items (45%) were reported by >=85% of papers (very well reported).' Thus, 55% is the maximum share of checklist *items* that achieved >=85% reporting across papers, NOT an upper bound on how often any specific item was reported across papers.
  - **Anchor (Abstract, `text`):**
    > Results differed between the different domains, but in no domain reporting of a specific item exceeded 55% of included papers.
  - **Anchor (AI in AF management — Checklist application, `text`):**
    > The application of the EHRA AI checklist to all identified papers showed that 16 of 29 items (55%) were reported at a very good level (i.e. reported by ≥85% of papers).
  - **Anchor (AI in the EP lab — Checklist application, `text`):**
    > Applying the EHRA AI checklist to these papers showed that 13 of 29 items (45%) were reported by ≥85% of papers (very well reported).
  - **Verification Command (`analysis`):** `python3 verify_ehra_abstract.py` (exit `0` — AF: 16/29 = 55.17% of items reported by >=85% of papers; EP lab: 13/29 = 44.83% of items reported by >=85% of papers (contradicts Abstract's 55% per-item cap).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified verbatim against the Abstract and Results sections. The Abstract states 'in no domain reporting of a specific item exceeded 55% of included papers,' whereas Results report 16/29 AF items (55%) and 13/29 EP lab items (45%) were reported by >=85% of papers. This directly misstates the headline empirical finding in the Abstract by conflating the share of items exceeding 85% reporting with the reporting rate of an individual item across papers.
  - **Anchor (Abstract, `text`):**
    > Results differed between the different domains, but in no domain reporting of a specific item exceeded 55% of included papers.
  - **Verification Command (`analysis`):** `python3 verify_ehra_abstract.py` (exit `0` — Confirmed 16/29 AF items (55%) and 13/29 EP lab items (45%) were reported by >=85% of papers, contradicting Abstract's 55% per-item ceiling.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
