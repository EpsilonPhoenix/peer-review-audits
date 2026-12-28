# Audit Report: Comunicação nas práticas em saúde: revisão integrativa da literatura

## Executive Summary

- **Paper ID:** `10_1590_s0104_12902014000400019_abf4af37c4`
- **Status:** `completed`
- **Authors:** Maria Wanderléya de Lavor Coriolano-Marinus, Bianca Arruda Manchester de Queiroga, Lídia Ruiz‐Moreno, Luciane Soares de Lima
- **Year:** 2014
- **Venue:** Saúde e Sociedade
- **Discipline:** Health Sciences
- **DOI:** `10.1590/s0104-12902014000400019`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Integrative literature review (2000-2010) searching LILACS, MedLine, and Science Direct, synthesizing included articles into four thematic axes.
- **Generated At:** 2026-12-28 22:23:16 UTC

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

- **`C1`** [Método (sec:m_todo); Quadro 1] (Tables: table_1, table_2): The first search (LILACS 1,401; MedLine 31,654) yielded 13 selected publications, and the second LILACS search (92 hits, 78 excluded -> 14, then 9 after reading) yielded 9 studies, 'totaling 29' articles.
  > No sentido de relacionar a comunicação às prá
ticas educativas em saúde, a busca com os descrito
res comunicação e educação em saúde apontou 92
trabalhos na base de dados Lilacs. Desses, 63 foram
excluídos por não disponibilizarem o texto completo,
10 extrapolavam o período de tempo delimitado, dois
enfocavam a comunicação em massa, um enfocava
deficiências orgânicas e dois estavam repetidos
em relação à busca anterior, restando na inclusão
de 14 trabalhos. Ao se proceder à leitura dos textos
selecionados, restaram 9 estudos, que abordavam
a comunicação do ponto de vista interacional, to
talizando 29.
- **`C2`** [Abstract; Resultados e discussão (sec:resultados_e_discuss_o)] (Tables: table_1, table_2): Included articles were organized into four thematic axes: (1) communication in professional-user relationships, (2) barriers to communication, (3) communication and health professional education, and (4) dialogic communicative models.
  > Quando cruzados os descritores comunicação
em saúde ou comunicação, foram encontrados na
base Lilacs 1.401 publicações e na MedLine, 31.654.
Considerando os critérios de inclusão, foram sele
cionadas 13 publicações.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [HIGH] Search/selection arithmetic yields 22 included articles (13 + 9), not the reported total of 29 (`tkt_93d46a0f13e6`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Methods states that the first search (LILACS 1,401; MedLine 31,654) yielded 13 selected publications. The second search in LILACS retrieved 92 records, excluded 63 + 10 + 2 + 1 + 2 = 78 (leaving 14), and retained 9 after full-text reading. Yet the same sentence concludes 'totalizando 29' (13 + 9 = 22, missing 7 articles — 24% of the reported 29-study corpus). Even using the pre-reading count of 14 gives 13 + 14 = 27 != 29. Additionally, Science Direct is listed as one of the three searched databases, but no retrieval or inclusion count is ever reported for it.

**Evidence Anchors:**
- **Location:** Método (sec:m_todo) (`text`, file `parsed/paper.md`)
> Quando cruzados os descritores comunicação
> em saúde ou comunicação, foram encontrados na
> base Lilacs 1.401 publicações e na MedLine, 31.654.
> Considerando os critérios de inclusão, foram sele
> cionadas 13 publicações.
- **Location:** Método (sec:m_todo) (`text`, file `parsed/paper.md`)
> No sentido de relacionar a comunicação às prá
> ticas educativas em saúde, a busca com os descrito
> res comunicação e educação em saúde apontou 92
> trabalhos na base de dados Lilacs. Desses, 63 foram
> excluídos por não disponibilizarem o texto completo,
> 10 extrapolavam o período de tempo delimitado, dois
> enfocavam a comunicação em massa, um enfocava
> deficiências orgânicas e dois estavam repetidos
> em relação à busca anterior, restando na inclusão
> de 14 trabalhos. Ao se proceder à leitura dos textos
> selecionados, restaram 9 estudos, que abordavam
> a comunicação do ponto de vista interacional, to
> talizando 29.
- **Location:** Método (sec:m_todo) (`text`, file `parsed/paper.md`)
> Após a definição da questão condutora, os cri
> térios para inclusão dos artigos foram: (1) artigos
> nas bases de dados Literatura Latino-Americana em
> Ciências da Saúde (Lilacs) e Literatura Internacional
> em Ciências da Saúde (MedLine) e Science Direct;

**Math / Logic Trace:**

Search 1 included: 13. Search 2: 92 - (63+10+2+1+2) = 14 -> 9 final. Total = 13 + 9 = 22 (reported: 29; unaccounted gap = 7 studies, 24.1% of 29). Pre-reading sum: 13 + 14 = 27 (still 2 short).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_sus_flow.py
```
- **Observed Summary:** Confirmed 13 + 9 = 22 vs reported total of 29 (gap = 7 unaccounted studies).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Methods states that the first search (LILACS 1,401; MedLine 31,654) yielded 13 selected publications. The second search in LILACS retrieved 92 records, excluded 63 + 10 + 2 + 1 + 2 = 78 (leaving 14), and retained 9 after full-text reading. Yet the same sentence concludes 'totalizando 29' (13 + 9 = 22, missing 7 articles — 24% of the reported 29-study corpus). Even using the pre-reading count of 14 gives 13 + 14 = 27 != 29. Additionally, Science Direct is listed as one of the three searched databases, but no retrieval or inclusion count is ever reported for it.
  - **Anchor (Método (sec:m_todo), `text`, `parsed/paper.md`):**
    > Quando cruzados os descritores comunicação
    > em saúde ou comunicação, foram encontrados na
    > base Lilacs 1.401 publicações e na MedLine, 31.654.
    > Considerando os critérios de inclusão, foram sele
    > cionadas 13 publicações.
  - **Anchor (Método (sec:m_todo), `text`, `parsed/paper.md`):**
    > No sentido de relacionar a comunicação às prá
    > ticas educativas em saúde, a busca com os descrito
    > res comunicação e educação em saúde apontou 92
    > trabalhos na base de dados Lilacs. Desses, 63 foram
    > excluídos por não disponibilizarem o texto completo,
    > 10 extrapolavam o período de tempo delimitado, dois
    > enfocavam a comunicação em massa, um enfocava
    > deficiências orgânicas e dois estavam repetidos
    > em relação à busca anterior, restando na inclusão
    > de 14 trabalhos. Ao se proceder à leitura dos textos
    > selecionados, restaram 9 estudos, que abordavam
    > a comunicação do ponto de vista interacional, to
    > talizando 29.
  - **Anchor (Método (sec:m_todo), `text`, `parsed/paper.md`):**
    > Após a definição da questão condutora, os cri
    > térios para inclusão dos artigos foram: (1) artigos
    > nas bases de dados Literatura Latino-Americana em
    > Ciências da Saúde (Lilacs) e Literatura Internacional
    > em Ciências da Saúde (MedLine) e Science Direct;
  - **Verification Command (`analysis`):** `python3 verify_sus_flow.py` (exit `0` — Confirmed 13 + 9 = 22 vs reported total of 29 (gap = 7 unaccounted studies).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified with verify_sus_flow.py against Método (sec:m_todo). 13 + 9 = 22 != 29 leaves 7 studies (24%) completely unaccounted for in the integrative review's selection flow. Confirmed major.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
