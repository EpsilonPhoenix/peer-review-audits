# Audit Report: A Primer for Evaluating Large Language Models in Social-Science Research

## Executive Summary

- **Paper ID:** `10_1177_25152459251325174_f017b6721d`
- **Status:** `completed`
- **Authors:** Suhaib Abdurahman, Alireza Salkhordeh Ziabari, Alexander Kentaro Moore, Daniel M. Bartels, Morteza Dehghani
- **Year:** 2025
- **Venue:** Advances in Methods and Practices in Psychological Science
- **Discipline:** Social Sciences
- **DOI:** `10.1177/25152459251325174`
- **Paper Type:** `methodological`
- **Identification Strategy:** Methodological primer and best-practices checklist for using and evaluating autoregressive LLMs in social-science research (data coding and simulating human data), illustrated with a worked Appendix example; no original empirical study or causal identification strategy.
- **Generated At:** 2026-12-28 22:09:51 UTC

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
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract & Table 3 (pp. 12-13)] (Tables: table_4, table_5): The primer provides a structured checklist and methodological recommendations covering model stability, non-determinism, prompt/parameter reporting, human validation, and error handling for replicable LLM-based social-science research.
  > We provide authors of social scientific research with essential recommendations to ensure replicable and robust results using LLMs.
- **`C2`** [Main text, 'Using LLMs in Social Scientific Research']: LLM adoption in scientific writing is growing rapidly (citing Liang et al., 2024: 6.3% to 17.5% of scientific publications since 2020), while LLM reasoning still lags humans on benchmarks like ARC (10-20% vs ~80%).
  > Recent studies underscore this trend, with Liang et al. (2024) estimating that a significant portion (6.3% to 17.5%) of scientific publications since 2020 have used LLMs in their writing, with usage steadily rising (Kobak et al., 2024).
- **`C3`** [Main text & Table 3 (pp. 12-13), Table 4 (p. 19)] (Tables: table_5, table_6): Because autoregressive LLMs are non-deterministic and evolve over time (citing prime-checking accuracy dropping from 84% to 51.1% and F1 dropping from 0.59/0.56 to 0.399/0.488), researchers should record exact model versions, query dates, parameters, and validate outputs against human annotations.
  > We offer practical advice on assessing the appropriateness of LLM applications in submitted studies, emphasizing the need for transparency in methodological reporting and the challenges posed by the non-deterministic and continuously evolving nature of these models.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_c85aeffafd52` | `prompt_injection` | `HIGH` | section:3_2_model_parameters_and_settings | — | — | Potential prompt-injection directive detected (system_prompt_reference): 'System Prompt' |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
