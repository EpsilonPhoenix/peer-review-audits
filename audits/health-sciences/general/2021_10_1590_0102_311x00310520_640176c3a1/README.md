# Audit Report: Atenção primária à saúde em áreas rurais: acesso, organização e força de trabalho em saúde em revisão integrativa de literatura

## Executive Summary

- **Paper ID:** `10_1590_0102_311x00310520_640176c3a1`
- **Status:** `completed`
- **Authors:** Cassiano Mendes Franco, Juliana Gagno Lima, Lígia Giovanella
- **Year:** 2021
- **Venue:** Cadernos de Saúde Pública
- **Discipline:** Health Sciences
- **DOI:** `10.1590/0102-311x00310520`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Integrative literature review of 69 studies (2000–2019) from Cochrane, MEDLINE, Rural and Remote Health, and Australian Journal of Rural Health, categorized into access (n=23), organization of care (n=25), and health workforce (n=21).
- **Generated At:** 2026-12-28 22:22:25 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 4 total (3 passed, 1 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 1 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 1 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [sec:metodologia]: The database search yielded 210 initial articles (MEDLINE 37, Cochrane 34, RRH 58, AJRH 81), reduced to 205 after duplicates/unavailability, 95 after title/abstract screening, and 69 after full-text review.
  > Selecionou-se inicialmente 210 artigos.
- **`C2`** [sec:resultados / Tabela 1] (Tables: table_5): By field of research (reported total n=72), Australia accounts for 38.0% (n=27), the United States for 12.7% (n=9), and Canada for 8.4% (n=6); by author institution (n=88), they account for 36.4% (n=32), 17.0% (n=15), and 9.1% (n=8).
  > Nas duas formas de localização, Austrália teve a maior representação (36,4% e 38%), seguida pelos Estados Unidos (17% e 12,7%) e Canadá (9,1% e 8,4%) (Tabela 1).
- **`C3`** [sec:resultados / Tabela 2] (Tables: table_6): The 69 included articles were mutually exclusively categorized into access (n=23), organization of care (n=25), and health workforce (n=21).
  > Na Tabela 2 apresenta-se os temas dos artigos classificados nas categorias acesso (23), organização da atenção à saúde (25) e força de trabalho em saúde (21).

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Tabela 1 divides top-3 country percentages under 'Por campo de pesquisa' by 71 instead of the stated total 72 (`tkt_04d6b1405c37`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Tabela 1 ('Por campo de pesquisa', total stated as 72), all seven regional rows divide correctly by 72 and sum to 72 (100.0%). However, the three top-country rows (Australia n=27, United States n=9, Canada n=6) report 38.0%, 12.7%, and 8.4%, which are computed using n=71 (27/71=38.03%, 9/71=12.68%, 6/71=8.45%) instead of n=72 (37.50%, 12.50%, 8.33%). The same inconsistent percentages (38%, 12.7%, 8.4%) are repeated in the Results text.

**Evidence Anchors:**
- **Location:** sec:resultados (`text`)
> Nas duas formas de localização, Austrália teve a maior representação (36,4% e 38%), seguida pelos Estados Unidos (17% e 12,7%) e Canadá (9,1% e 8,4%) (Tabela 1).
- **Location:** Tabela 1 ('Por campo de pesquisa' total) (`table`)
> 72 **

**Math / Logic Trace:**

Regional sum under 'Por campo de pesquisa': 29+15+5+8+7+4+4 = 72 (40.3%+20.8%+6.9%+11.1%+9.7%+5.6%+5.6% = 100.0%, all dividing by 72). Top-3 countries under the same column: Australia 27/72=37.50% vs 27/71=38.03% (reported 38.0%); USA 9/72=12.50% vs 9/71=12.68% (reported 12.7%); Canada 6/72=8.33% vs 6/71=8.45% (reported 8.4%). Error magnitude is 0.1–0.5 percentage points.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_tabela1_pcts.py
```
- **Observed Summary:** All 7 regional rows match n=72 exactly; top-3 country rows (AU 27, US 9, CA 6) match n=71 (38.0%, 12.7%, 8.4%) instead of n=72 (37.5%, 12.5%, 8.3%).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Tabela 1 ('Por campo de pesquisa', total stated as 72), all seven regional rows divide correctly by 72 and sum to 72 (100.0%). However, the three top-country rows (Australia n=27, United States n=9, Canada n=6) report 38.0%, 12.7%, and 8.4%, which are computed using n=71 (27/71=38.03%, 9/71=12.68%, 6/71=8.45%) instead of n=72 (37.50%, 12.50%, 8.33%). The same inconsistent percentages (38%, 12.7%, 8.4%) are repeated in the Results text.
  - **Anchor (sec:resultados, `text`):**
    > Nas duas formas de localização, Austrália teve a maior representação (36,4% e 38%), seguida pelos Estados Unidos (17% e 12,7%) e Canadá (9,1% e 8,4%) (Tabela 1).
  - **Anchor (Tabela 1 ('Por campo de pesquisa' total), `table`):**
    > 72 **
  - **Verification Command (`analysis`):** `python3 verify_tabela1_pcts.py` (exit `0` — All 7 regional rows match n=72 exactly; top-3 country rows (AU 27, US 9, CA 6) match n=71 (38.0%, 12.7%, 8.4%) instead of n=72 (37.5%, 12.5%, 8.3%).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Tabela 1 and Results: under 'Por campo de pesquisa' the 7 regional rows sum to 72 and divide correctly by 72 (sum = 100.0%), whereas the 3 top-country rows (Australia n=27, USA n=9, Canada n=6) report 38.0%, 12.7%, and 8.4%, matching division by 71 (38.03%, 12.68%, 8.45%) rather than 72 (37.50%, 12.50%, 8.33%). Confirmed as a minor denominator mismatch (0.1–0.5 percentage points) that does not alter the review's substantive conclusions.
  - **Anchor (sec:resultados, `text`):**
    > Nas duas formas de localização, Austrália teve a maior representação (36,4% e 38%), seguida pelos Estados Unidos (17% e 12,7%) e Canadá (9,1% e 8,4%) (Tabela 1).
  - **Verification Command (`analysis`):** `python3 verify_tabela1_pcts.py` (exit `0` — Confirmed regional rows use n=72 while top-3 country rows use n=71.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
