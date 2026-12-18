# Audit Report: ChatGPT: five priorities for research

## Executive Summary

- **Paper ID:** `10_1038_d41586_023_00288_7_1b4dbae0cf`
- **Status:** `completed`
- **Authors:** Eva A.M. van Dis, Johan Bollen, Willem H. Zuidema, Robert van Rooij, Claudi Bockting
- **Year:** 2023
- **Venue:** Nature
- **Discipline:** Physical Sciences
- **DOI:** `10.1038/d41586-023-00288-7`
- **Paper Type:** `other`
- **Identification Strategy:** None - Nature Comment/perspective with illustrative anecdotal prompting of ChatGPT; no causal identification design, sampling frame, or statistical estimator
- **Generated At:** 2026-12-17 23:10:39 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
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

- **`C1`** [Hold on to human verification (Main Text)]: ChatGPT often produced false and misleading text on specialized research questions; for example, asked how many patients with depression experience relapse after treatment, it gave an overly general answer arguing treatment effects are typically long-lasting, whereas cited studies put relapse risk at 29% to 51% in the first year after treatment completion.
  > of relapse ranges from 29% to 51% in the first
- **`C2`** [Hold on to human verification (Main Text), referring to Supplementary information Fig. S3]: When asked to summarize a JAMA Psychiatry systematic review on CBT for anxiety-related disorders co-authored by two of the authors, ChatGPT fabricated a convincing summary containing factual errors and wrong data, stating the review was based on 46 studies when it was actually based on 69, and exaggerating the effectiveness of CBT.
  > 46 studies (it was actually based on 69) and,
- **`C3`** [Invest in truly open LLMs / transparency discussion (Main Text)]: ChatGPT's knowledge of researchers appears opaque and unpredictable: prompted to explain several researchers' work, it succeeded for researchers with an h-index around 20 but failed to generate any information at all on several highly cited and renowned scientists with an h-index of more than 80.
  > around 20, it failed to generate any information at all on the work of several highly cited
- **`C4`** [Hold on to human verification and Develop rules for accountability (Main Text)]: Large language models should not be authors because they cannot be held accountable; human authors must remain accountable, expert-driven fact-checking is indispensable, and author-contribution statements should disclose whether and to what extent AI technologies were used.
  > For now, LLMs should not be authors of
- **`C5`** [Main Text (introduction) and section headings throughout: Hold on to human verification; Develop rules for accountability; Embrace the benefits of AI; Invest in truly open LLMs; Widen the debate]: Use of this technology in research is inevitable so banning it will not work; the research community should instead debate governance and adopt five priorities: hold on to human verification, develop rules for accountability, embrace the benefits of AI, invest in truly open LLMs, and widen the debate.
  > inevitable, therefore, banning it will not work.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
