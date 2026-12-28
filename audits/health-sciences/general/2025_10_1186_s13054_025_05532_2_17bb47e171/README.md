# Audit Report: Implementing Artificial Intelligence in Critical Care Medicine: a consensus of 22

## Executive Summary

- **Paper ID:** `10_1186_s13054_025_05532_2_17bb47e171`
- **Status:** `completed`
- **Authors:** Maurizio Cecconi, Massimiliano Greco, Benjamin Shickel, Derek C. Angus, Heatherlee Bailey, Elena Giovanna Bignami, Thierry Calandra, Leo Anthony Celi, Sharon Einav, Paul W. G. Elbers, Ari Ercole, Hernando Gómez, Michelle N. Gong, Matthieu Komorowski, Vincent X. Liu, Soojin Park, Aarti Sarwal, Christopher W. Seymour, Fernando Godinho Zampieri, Fabio Silvio Taccone, Jean‐Louis Vincent, Azra Bihorac
- **Year:** 2025
- **Venue:** Critical Care
- **Discipline:** Health Sciences
- **DOI:** `10.1186/s13054-025-05532-2`
- **PMCID:** `PMC12239397`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Expert consensus synthesis (iterative multidisciplinary discussions without formal evidence grading, voting, or new empirical data collection)
- **Generated At:** 2026-12-28 22:08:44 UTC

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

- **`C1`** [Introduction & Section 'Main barriers and challenges for AI integration in critical care']: Most AI tools in critical care remain poorly validated and untested in real clinical settings, lacking temporal and geographic validity and potentially underrepresenting vulnerable populations.
  > Despite the need to support overwhelmed ICUs facing staff shortages, increasing case complexity, and rising costs, most AI tools remain poorly validated and untested in real settings.
- **`C2`** [Sections 'Develop and assess the Human-AI interface' and 'Establish social contract for AI use in healthcare']: The consensus recommends starting with human-AI augmentation (enhancing clinical performance compared to human alone) rather than full human-AI synergy, supported by multidisciplinary AI oversight boards and dedicated hospital AI committees.
  > To support the introduction of AI in clinical practice in intensive care, we propose starting with the concept of human-AI augmentation, which is more inclusive and better established according to medical literature [34].
- **`C3`** [Sections 'Standardize data to promote reproducible AI models' and 'Encourage collaborative AI models']: Standardizing ICU data using OMOP CDM and FHIR, plus adopting collaborative data models (networking, federated learning, centralized approaches) and synthetic data/digital twins, is necessary for reproducible and generalizable AI models.
  > The Observational Medical Outcomes Partnership (OMOP) Common Data Model (CDM), which embeds standard vocabularies such as LOINC and SNOMED CT, continues to gain popularity as a framework for structuring healthcare data, enabling cross-centre data exchange and model interoperability [52–54].
- **`C4`** [Section 'Develop rigorous AI research methodology']: AI research in critical care should adhere to established reporting and validation frameworks including TRIPOD-AI, PROBAST-AI, CONSORT-AI, and STARD-AI, as many ICU AI studies still fail to meet these standards.
  > Despite the availability of these frameworks, many ICU studies involving AI methods still fail to meet these standards, leading to concerns about inadequate external validation and generalizability [68, 72, 73].
- **`C5`** [Sections 'Continuous evaluation of dynamic models and post-marketing surveillance' and 'Require adequate regulations for AI deployment in clinical practice']: Dynamic AI systems require continuous post-market surveillance and serious incident reporting (within 15 days or less under the EU AI Act model), alongside clear pre-market evaluation and liability/insurance frameworks.
  > In practice, this requires AI commercial entities to provide post-marketing surveillance plans and to report serious incidents within a predefined time window (15 days or less) [18].

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
