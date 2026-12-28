# Audit Report: 595

## Executive Summary

- **Paper ID:** `595_5eff78d357`
- **Status:** `completed`
- **Authors:** Marlla Rúbya Ferreira Paiva, José Reginaldo Feijão Parente, Israel Rocha Brandão, Ana Helena Araújo Bomfim Queiroz
- **Year:** 2016
- **Venue:** SANARE - Revista de Políticas Públicas
- **Discipline:** Social Sciences
- **Paper Type:** `review_survey`
- **Identification Strategy:** Integrative literature review of 10 Portuguese-language articles (2010-2014) selected from BVS, Capes, and SciELO databases and qualitatively categorized using ATLAS.ti
- **Generated At:** 2026-12-28 22:11:13 UTC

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

- **`C1`** [Metodologia, Table 1 and Quadro 1 (p. 3-4)] (Tables: table_1, table_2): Ten articles published between 2010 and 2014 were selected for the integrative review: 3 from BVS, 5 from Capes, and 2 from SciELO.
  > Foram selecionados 3 artigos na BVS, 5 artigos na Capes e 2 artigos na SciELO, totalizando 10 artigos (Tabela 1).
- **`C2`** [Resultados e Discussão, Quadro 3 (p. 5)] (Tables: table_4): Eight of the 10 selected articles (80%) report the use of active teaching-learning methodologies in Higher Education (primarily health professions), while only 2 of the 10 address Basic Education or Technical Training.
  > Constatou-se que 8 dos 10 artigos selecionados apresentam uso das metodologias ativas de ensino-aprendizagem no Ensino Superior, com predomínio do contexto da educação em saúde.
- **`C3`** [Resultados e Discussão, Quadro 4 (p. 6)] (Tables: table_5): At least 22 distinct types of operationalization of active teaching-learning methodologies were observed across the selected articles.
  > Nos artigos selecionados foram observados ao menos 22 diferentes tipos de operacionalização de metodologias ativas.
- **`C4`** [Resultados e Discussão (p. 6)]: Seven of the 10 selected articles reference Paulo Freire's contributions, though only 2 apply them directly in the operationalization of the methodologies; neither 'círculo de cultura' nor TBL appears explicitly in any article.
  > Outro ponto que chama atenção nos resultados é o fato de que dos 10 artigos selecionados 7 fazem referência às contribuições de Paulo Freire, entretanto, apenas em 2 artigos isso ocorre diretamente na operacionalização das metodologias de ensino-aprendizagem aplicadas.
- **`C5`** [Resultados e Discussão (p. 7) and Conclusão (p. 7-8)] (Tables: table_3): Six main benefits and four main challenges of active teaching-learning methodologies were identified across the included studies.
  > Foram identificados quatro desafios principais: mudança do sistema tradicional de educação; dificuldade quanto à formação profissional do educador; dificuldade de contemplar os conhecimentos essenciais; e dificuldade para articular a parceria com outros profissionais no campo de atuação.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [HIGH] Systematization table (Quadro 1) omits 7 of the 10 selected review articles and 2 of the 3 listed articles are missing from References (`tkt_2e26c613c75c`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `undisclosed_exclusion`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Metodologia, Tabela 1 states that 10 articles were selected across SciELO (2), Capes (5), and BVS (3), and introduces Quadro 1 as the systematization of the selected articles. However, Quadro 1 contains only 3 entries (Gomes MPC et al., 2010; Prado ML et al., 2012; Limberger JB, 2013)—omitting 7 of the 10 included studies (70%). In addition, only Prado ML et al. (2012) (Ref. 17) appears in the numbered References list (Refs. 1–19); Gomes MPC et al. (Ciênc Educ. 2010;16(1):1) and Limberger JB (Interface Comun Saúde Educ. 2013;17(47):969-75) are both missing from the bibliography (Ref. 14 is a different paper by Gomes AP et al. in Rev Bras Educ Méd). Together with Refs. 12–18 (7 papers), only 9 distinct articles can be identified across the entire paper, leaving the 10th selected article completely undocumented.

**Evidence Anchors:**
- **Location:** Metodologia (p. 3) (`text`, file `parsed/paper.md`)
> Foram selecionados 3 artigos na BVS, 5 artigos na Capes e 2 artigos na SciELO, totalizando 10 artigos (Tabela 1).
- **Location:** Metodologia (p. 3) (`text`, file `parsed/paper.md`)
> O Quadro 1 caracteriza a sistematização dos artigos selecionados11.
- **Location:** Quadro 1 (p. 4) (`table`, file `parsed/tables/table_2.json`)
> Gomes MPC
- **Location:** Quadro 1 (p. 4) (`table`, file `parsed/tables/table_2.json`)
> Limberger

**Math / Logic Trace:**

Tabela 1 total = 2 (SciELO) + 5 (Capes) + 3 (BVS) = 10 selected articles. Quadro 1 rows = 3 (1 Capes, 1 SciELO, 1 BVS). Omitted from Quadro 1 = 10 - 3 = 7 articles (70%). Of the 3 articles in Quadro 1, only 1 (Prado ML et al., Ref. 17) appears in References 1–19; 2 (Gomes MPC et al., Limberger JB) are absent. Union of Quadro 1 (3 studies) and Refs. 12–18 (7 studies, overlapping only on Prado ML et al.) yields 9 identifiable studies, leaving 1 of the 10 claimed articles unidentified anywhere in the paper.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 -c "db={'SciELO':2,'Capes':5,'BVS':3}; q1=3; refs_q1=1; print('claimed', sum(db.values()), 'q1', q1, 'omitted', sum(db.values())-q1, 'refs_q1', refs_q1)"
```
- **Observed Summary:** claimed 10 q1 3 omitted 7 refs_q1 1

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Metodologia, Tabela 1 states that 10 articles were selected across SciELO (2), Capes (5), and BVS (3), and introduces Quadro 1 as the systematization of the selected articles. However, Quadro 1 contains only 3 entries (Gomes MPC et al., 2010; Prado ML et al., 2012; Limberger JB, 2013)—omitting 7 of the 10 included studies (70%). In addition, only Prado ML et al. (2012) (Ref. 17) appears in the numbered References list (Refs. 1–19); Gomes MPC et al. (Ciênc Educ. 2010;16(1):1) and Limberger JB (Interface Comun Saúde Educ. 2013;17(47):969-75) are both missing from the bibliography (Ref. 14 is a different paper by Gomes AP et al. in Rev Bras Educ Méd). Together with Refs. 12–18 (7 papers), only 9 distinct articles can be identified across the entire paper, leaving the 10th selected article completely undocumented.
  - **Anchor (Metodologia (p. 3), `text`, `parsed/paper.md`):**
    > Foram selecionados 3 artigos na BVS, 5 artigos na Capes e 2 artigos na SciELO, totalizando 10 artigos (Tabela 1).
  - **Anchor (Metodologia (p. 3), `text`, `parsed/paper.md`):**
    > O Quadro 1 caracteriza a sistematização dos artigos selecionados11.
  - **Anchor (Quadro 1 (p. 4), `table`, `parsed/tables/table_2.json`):**
    > Gomes MPC
  - **Anchor (Quadro 1 (p. 4), `table`, `parsed/tables/table_2.json`):**
    > Limberger
  - **Verification Command (`analysis`):** `python3 -c "db={'SciELO':2,'Capes':5,'BVS':3}; q1=3; refs_q1=1; print('claimed', sum(db.values()), 'q1', q1, 'omitted', sum(db.values())-q1, 'refs_q1', refs_q1)"` (exit `0` — claimed 10 q1 3 omitted 7 refs_q1 1)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against parsed/paper.md and parsed/tables/table_2.json: Tabela 1 reports 10 selected articles (2 SciELO, 5 Capes, 3 BVS), but Quadro 1 lists only 3 articles (Gomes MPC et al., Prado ML et al., Limberger JB) followed directly by 'Fonte: Elaborado pelos autores.' Furthermore, References 1-19 contain only Prado ML et al. (Ref. 17); Gomes MPC et al. (Ciênc Educ. 2010;16(1):1) and Limberger JB (Interface Comun Saúde Educ. 2013;17(47):969-75) are absent (Ref. 14 is a different paper by Gomes AP et al.). The 10th selected article cannot be identified anywhere in the manuscript.
  - **Verification Command (`analysis`):** `python3 -c "db={'SciELO':2,'Capes':5,'BVS':3}; print(sum(db.values())-3)"` (exit `0` — 7)

### [LOW] Quadro 4 cites only 8 distinct author-year labels and conflates two different 'Gomes et al. (2010)' papers (`tkt_beb83b413e86`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Quadro 4 lists 8 distinct author-year labels: Gomes et al. (2010), Marin et al. (2010), Paranhos e Mendes (2010), Pedrosa et al. (2011), Prado et al. (2012), Limberger (2013), Carraro et al. (2011), and Maia et al. (2012). Because the paper contains two distinct 2010 'Gomes et al.' publications—Gomes MPC et al. in Ciênc Educ. (Quadro 1) and Gomes AP et al. in Rev Bras Educ Méd (Ref. 14)—the table cannot disambiguate which paper (or both) supports each methodology row, and even counting both leaves at least 1 of the 10 selected articles unaccounted for.

**Evidence Anchors:**
- **Location:** Quadro 4 (p. 6) (`text`, file `parsed/paper.md`)
> Gomes et al. (2010) e Marin et al. (2010)
- **Location:** References, Ref. 14 (p. 9) (`text`, file `parsed/paper.md`)
> 14. Gomes AP, Arcuri MB, Cristel EC, Ribeiro RM, Souza LMBM,

**Math / Logic Trace:**

Distinct author-year labels in Quadro 4 = 8. Even if 'Gomes et al. (2010)' represents 2 distinct papers (Gomes MPC et al. 2010 and Gomes AP et al. 2010), total = 9 < 10 claimed selected articles. Furthermore, no disambiguation (e.g., 2010a/2010b) is provided.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Quadro 4 lists 8 distinct author-year labels: Gomes et al. (2010), Marin et al. (2010), Paranhos e Mendes (2010), Pedrosa et al. (2011), Prado et al. (2012), Limberger (2013), Carraro et al. (2011), and Maia et al. (2012). Because the paper contains two distinct 2010 'Gomes et al.' publications—Gomes MPC et al. in Ciênc Educ. (Quadro 1) and Gomes AP et al. in Rev Bras Educ Méd (Ref. 14)—the table cannot disambiguate which paper (or both) supports each methodology row, and even counting both leaves at least 1 of the 10 selected articles unaccounted for.
  - **Anchor (Quadro 4 (p. 6), `text`, `parsed/paper.md`):**
    > Gomes et al. (2010) e Marin et al. (2010)
  - **Anchor (References, Ref. 14 (p. 9), `text`, `parsed/paper.md`):**
    > 14. Gomes AP, Arcuri MB, Cristel EC, Ribeiro RM, Souza LMBM,
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified: Quadro 4 cites exactly 8 distinct author-year labels (Gomes et al. 2010, Marin et al. 2010, Paranhos e Mendes 2010, Pedrosa et al. 2011, Prado et al. 2012, Limberger 2013, Carraro et al. 2011, Maia et al. 2012), leaving at least 1 of the 10 selected studies unaccounted for and failing to disambiguate Gomes MPC et al. (Quadro 1) from Gomes AP et al. (Ref. 14).


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
