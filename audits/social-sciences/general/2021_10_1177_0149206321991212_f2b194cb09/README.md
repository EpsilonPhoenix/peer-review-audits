# Audit Report: The Corporate Governance of Environmental Sustainability: A Review and Proposal for More Integrated Research

## Executive Summary

- **Paper ID:** `10_1177_0149206321991212_f2b194cb09`
- **Status:** `completed`
- **Authors:** Ruth V. Aguilera, Juan Alberto Aragón Correa, Valentina Marano, Pete Tashman
- **Year:** 2021
- **Venue:** Journal of Management
- **Discipline:** Social Sciences
- **DOI:** `10.1177/0149206321991212`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Narrative literature review of 124 articles sampled from 21 journals (out of 55 searched, including FT50 plus specialized CG/sustainability journals) published between 1997 and 2020, organized around five corporate governance actors (owners, boards of directors, CEOs, TMTs, and employees).
- **Generated At:** 2026-12-28 21:55:39 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 0 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 0 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | critical: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 'Scope and Method of the Review' (sec:methods)]: Searching 55 journals (FT50 plus specialized CG and environmental sustainability journals) yielded a sample of 124 articles from 21 journals spanning 1997 to 2020, growing from 5 articles in 1990-2000 to over 100 in 2010-2020.
  > After searching 55 journals, we sampled 124 articles from 21 journals during the years 1997 to 2020.
- **`C2`** [Section 'Analysis of the Literature' (sec:results)]: The literature examines environmental sustainability primarily through three outcomes (environmental strategy, performance, disclosure) and five governance actors (owners, BODs, CEOs, TMTs, employees), drawing mainly on agency, resource dependence, upper echelons, and institutional theories.
  > Agency, resource dependence, upper echelons, and institutional theories are the most common theoretical perspectives in extant research about the CG of environmental sustainability.
- **`C3`** [Section 'Analysis of the Literature' -> 'Owners' (Shareholder activism)]: Environmental and social shareholder resolutions grew from 33% in 2006-2010 to almost 50% by the end of 2017, citing Eccles and Klimenko (2019).
  > Now, according to Eccles and Klimenko (2019), about half of the S&P companies discuss ESG topics in their quarterly calls with investors and analysts, and the percentage of shareholder resolutions focused on environmental and social issues has grown from 33% in the period between 2006 to 2010 to almost 50% by the end of 2017—with climate change and other environmental issues as leading topics.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_35cfe4fc2967` | `prompt_injection` | `CRITICAL` | pdf:page_1 | — | — | Concealed PDF text containing reviewer/prompt keywords detected (tiny_font, white_text) (`https://doi.org/10.1177/0149206321991212 991212 JOMXXX10.1177/0149206321991212Journal of Management / Month XXXX Aguilera et al. / CG of Environmental Sustainab`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
