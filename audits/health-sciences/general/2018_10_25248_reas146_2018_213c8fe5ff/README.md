# Audit Report: Perfil Clínico Epidemiológico da Hanseníase: Uma Revisão Integrativa

## Executive Summary

- **Paper ID:** `10_25248_reas146_2018_213c8fe5ff`
- **Status:** `completed`
- **Authors:** Dilbert Silva Velôso, Caroline Baima de Melo, Thamys Layara Bandeira de Sá, Jéssica Pereira dos Santos, Elaine Ferreira do Nascimento, Filipe Aníbal Carvalho‐Costa
- **Year:** 2018
- **Venue:** Revista Eletrônica Acervo Saúde
- **Discipline:** Health Sciences
- **DOI:** `10.25248/reas146_2018`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Integrative literature review of 15 articles selected from 144 BVS (LILACS, MEDLINE) records published 2007-2016 on the clinical-epidemiological profile of leprosy.
- **Generated At:** 2026-12-28 22:23:34 UTC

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

- **`C1`** [Abstract, Metodologia & Resultados (Quadro 01)] (Tables: table_1): Of 144 BVS records, 101 were excluded leaving 43, and 15 studies published 2009-2016 were included, with 40% (6) in 2015, 27% (4) in 2016, and 33% (5) in Hansenologia Internationalis.
  > Após a análise dos artigos, observou-se que o período de publicação variou entre o ano 2009 e 2016, com predominância de 40% dos estudos (06 artigos) no ano de 2015 e 27% (04 artigos) em 2016.
- **`C2`** [Resultados - A Clínica da Hanseníase]: In summarizing study E3 (Cavalcanti et al., 2012), operational classification is reported as paucibacilar 54.3% and multibacilar 47.7% (summing to 102.0%).
  > Foi demonstrado também neste estudo que a classificação operacional que apresentou maior representatividade foi a paucibacilar (54,3%), enquanto que a multibacilar (47,7%).

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [LOW] Binary leprosy classification percentages sum to 102.0% when summarizing E3 (`tkt_7c376a41c895`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Resultados ('A Clínica da Hanseníase'), summarizing study E3 (Cavalcanti et al., 2012, n=1,213), the authors report paucibacilar as 54.3% and multibacilar as 47.7%. Because WHO operational classification partitions every case into either PB or MB, these percentages must sum to 100%, not 102.0% (excess +2.0%, likely a transcription typo such as 54.3%/45.7% or 52.3%/47.7%).

**Evidence Anchors:**
- **Location:** Resultados - A Clínica da Hanseníase (`text`, file `parsed/paper.md`)
> Foi demonstrado também neste estudo que a classificação operacional que apresentou maior representatividade foi a paucibacilar (54,3%), enquanto que a multibacilar (47,7%).

**Math / Logic Trace:**

PB (54.3%) + MB (47.7%) = 102.0% > 100.0% (+2.0% excess).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Resultados ('A Clínica da Hanseníase'), summarizing study E3 (Cavalcanti et al., 2012, n=1,213), the authors report paucibacilar as 54.3% and multibacilar as 47.7%. Because WHO operational classification partitions every case into either PB or MB, these percentages must sum to 100%, not 102.0% (excess +2.0%, likely a transcription typo such as 54.3%/45.7% or 52.3%/47.7%).
  - **Anchor (Resultados - A Clínica da Hanseníase, `text`, `parsed/paper.md`):**
    > Foi demonstrado também neste estudo que a classificação operacional que apresentou maior representatividade foi a paucibacilar (54,3%), enquanto que a multibacilar (47,7%).
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified: 54.3% (paucibacilar) + 47.7% (multibacilar) = 102.0%, mathematically impossible for a mutually exclusive binary operational classification. Appropriately graded as minor.

### [LOW] Quadro 01 publication years contradict the References list for E5, E12, and E13, distorting 2015/2016 counts (`tkt_99634b82b4da`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Abstract and Resultados report '40% dos estudos (06 artigos) no ano de 2015 e 27% (04 artigos) em 2016', matching Quadro 01. However, the References list reports different publication years for three of the 15 included studies: E5 (Pieri et al.) is 2014 in Quadro 01 vs 2012 in References (#24); E12 (Matos et al.) is 2016 in Quadro 01 vs 2015 in References (#12) and in-text; and E13 (Oliveira et al.) is 2016 in Quadro 01 vs 2015 in References (#22). Using the References years yields 8 articles (53%) in 2015 and 2 articles (13%) in 2016.

**Evidence Anchors:**
- **Location:** Resultados e Discussão (`text`, file `parsed/paper.md`)
> Após a análise dos artigos, observou-se que o período de publicação variou entre o ano 2009 e 2016, com predominância de 40% dos estudos (06 artigos) no ano de 2015 e 27% (04 artigos) em 2016.
- **Location:** Referências (#12) (`text`, file `parsed/paper.md`)
> 12. MATOS EVM, FERREIRA AMR, PALMEIRA IP et al. Conjuntura epidemiológica da hanseníase em menores de quinze anos, no período de 2003 a 2013, Belém – PA. Hansen Int. 2015; 40 (2): p. 17-23.

**Math / Logic Trace:**

Moving E12 and E13 from 2016 to 2015 changes 2015 from 6/15 (40%) to 8/15 (53.3%) and 2016 from 4/15 (27%) to 2/15 (13.3%). E5 also shifts from 2014 (Quadro 01) to 2012 (References #24).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Abstract and Resultados report '40% dos estudos (06 artigos) no ano de 2015 e 27% (04 artigos) em 2016', matching Quadro 01. However, the References list reports different publication years for three of the 15 included studies: E5 (Pieri et al.) is 2014 in Quadro 01 vs 2012 in References (#24); E12 (Matos et al.) is 2016 in Quadro 01 vs 2015 in References (#12) and in-text; and E13 (Oliveira et al.) is 2016 in Quadro 01 vs 2015 in References (#22). Using the References years yields 8 articles (53%) in 2015 and 2 articles (13%) in 2016.
  - **Anchor (Resultados e Discussão, `text`, `parsed/paper.md`):**
    > Após a análise dos artigos, observou-se que o período de publicação variou entre o ano 2009 e 2016, com predominância de 40% dos estudos (06 artigos) no ano de 2015 e 27% (04 artigos) em 2016.
  - **Anchor (Referências (#12), `text`, `parsed/paper.md`):**
    > 12. MATOS EVM, FERREIRA AMR, PALMEIRA IP et al. Conjuntura epidemiológica da hanseníase em menores de quinze anos, no período de 2003 a 2013, Belém – PA. Hansen Int. 2015; 40 (2): p. 17-23.
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Referências: E5 (2014 vs 2012), E12 (2016 vs 2015), and E13 (2016 vs 2015) have conflicting publication years between Quadro 01 and References, altering the 2015/2016 distribution from 6/4 (40%/27%) to 8/2 (53%/13%). Appropriately graded as minor.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
