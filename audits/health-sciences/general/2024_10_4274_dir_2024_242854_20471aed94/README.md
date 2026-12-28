# Audit Report: Bias in artificial intelligence for medical imaging: fundamentals, detection, avoidance, mitigation, challenges, ethics, and prospects

## Executive Summary

- **Paper ID:** `10_4274_dir_2024_242854_20471aed94`
- **Status:** `completed`
- **Authors:** Burak Koçak, Andrea Ponsiglione, Arnaldo Stanzione, Christian Blüthgen, João Santinha, Lorenzo Ugga, Merel Huisman, Michail E. Klontzas, Roberto Cannella, Renato Cuocolo
- **Year:** 2024
- **Venue:** Diagnostic and Interventional Radiology
- **Discipline:** Health Sciences
- **DOI:** `10.4274/dir.2024.242854`
- **PMCID:** `PMC11880872`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Narrative collaborative literature review (no original empirical dataset, statistical test, or mathematical derivation).
- **Generated At:** 2026-12-28 21:49:41 UTC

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

- **`C1`** [Section 'Potential challenges']: Fewer than approximately 6% of published articles in radiology journals partially or completely share the experimental data used to build AI models.
  > In the current radiological literature, there are ongoing difficulties in sharing benchmark datasets, with fewer than approximately 6% of all published articles in radiology journals partially or completely sharing the experimental data used to build the AI models.125
- **`C2`** [Section 'Ethical considerations']: The European Union AI Act regulates high-risk AI applications such as healthcare (Article 6), mandates data governance and bias mitigation measures (Article 10), and post-market surveillance (Article 61), set to fully take effect in 2026.
  > The recent European Union’s AI Act serves as a pioneering legal framework aimed at regulating AI use, particularly in high-risk applications such as healthcare (as defined in Article 6). Set to fully take effect in 2026, the act governs the development, deployment, and use of AI, ensuring safety, transparency, and adherence to ethical standards across the EU.
- **`C3`** [Sections 'Types and sources of bias' and 'Mitigation strategies'] (Tables: Table 1, Table 2, Table 3): AI bias can be organized across three stages of the AI life cycle: study design and dataset, modeling, and deployment, with mitigation strategies categorized into preprocessing, in-processing (training), and post-processing.
  > One way to comprehend imaging AI bias is by examining sources of bias related to fundamental components of the AI life cycle: study design and dataset (formulating the research question, collection, annotation, preprocessing, etc.), modeling (development and evaluation before using in real-world settings), and deployment (implementation in real-world settings).

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
