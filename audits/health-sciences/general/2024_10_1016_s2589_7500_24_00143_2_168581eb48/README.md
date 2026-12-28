# Audit Report: Generative artificial intelligence and ethical considerations in health care: a scoping review and ethics checklist

## Executive Summary

- **Paper ID:** `10_1016_s2589_7500_24_00143_2_168581eb48`
- **Status:** `completed`
- **Authors:** Yilin Ning, Salinelat Teixayavong, Yuqing Shang, Julian Savulescu, Vaishaanth Nagaraj, Di Miao, Mayli Mertens, Daniel Shu Wei Ting, Jasmine Chiat Ling Ong, Mingxuan Liu, Jiuwen Cao, Michael Dunn, Roger D. Vaughan, Marcus Eng Hock Ong, Joseph J.�Y. Sung, Eric J. Topol, Nan Liu
- **Year:** 2024
- **Venue:** The Lancet Digital Health
- **Discipline:** Health Sciences
- **DOI:** `10.1016/s2589-7500(24)00143-2`
- **PMCID:** `PMC11542614`
- **arXiv ID:** `2311.02107`
- **Paper Type:** `review_survey`
- **Identification Strategy:** PRISMA-ScR systematic scoping review searching PubMed, Embase, Web of Science, and Scopus (Jan 1, 2013 – July 25, 2023) to map ethical discussions of GenAI in health care across 3 data modalities (text, image, structured) and 9 ethical principles, followed by development of the TREGAI checklist.
- **Generated At:** 2026-12-28 21:52:16 UTC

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
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 'Results' (sec:s6)]: From 1,417 unique articles, 193 were included (162 original research, 31 review-type), of which 85 had dedicated ethical discussions and 29 (9 original, 20 review-type) had a stronger ethical focus.
  > Our scoping review identified 1417 unique articles, of which 193 articles were included for analysis (figure 1).
- **`C2`** [Section 'GenAI for text data-based health care' (sec:s7)]: 41 of the 193 articles covered text data (20 original, 21 review-type; 28 in-depth, 13 brief): 29 focused on ethical issues caused by LLMs, 15 aimed to resolve ethical issues, and 3 discussed both.
  > 41 of the 193 articles discussed the ethical considerations of GenAI applications for text data, with 20 articles describing methodological developments or applications of GenAI and the other 21 articles describing review-type work.
- **`C3`** [Section 'GenAI for image and structured data-based health care' (sec:s8)]: Image (n=98) and structured (n=58) data modalities comprise 155 unique articles (1 overlap), with 63/98 image and 33/58 structured articles only briefly mentioning ethics, and 74 image / 50 structured articles targeting privacy resolution.
  > Notably, more than half of the articles on image data (63 of 98 articles) and structured data (33 of 58 articles) only mentioned ethical considerations as a brief motivation for methodological developments or as a general discussion point (appendix p 10).
- **`C4`** [Section 'Discussion' (sec:s9)]: Among the 29 text articles addressing ethical issues caused by LLMs, 16 discussed solutions (11 beyond governance/regulations) and 13 proposed no solutions.
  > In total, 16 of the 29 articles on ethical issues caused by LLMs discussed possible solutions, and 11 of these articles mentioned solutions beyond governance, which included ensuring doctor autonomy over LLMs, improving user awareness of the limitations of LLMs, and implementing security technology. The other 13 articles did not discuss any solutions.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
