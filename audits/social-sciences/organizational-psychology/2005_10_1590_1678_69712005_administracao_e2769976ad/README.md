# Audit Report: VALORES ORGANIZACIONAIS E COMPROMETIMENTO AFETIVO

## Executive Summary

- **Paper ID:** `10_1590_1678_69712005_administracao_e2769976ad`
- **Status:** `completed`
- **Authors:** Álvaro Tamayo
- **Year:** 2005
- **Venue:** RAM. Revista de Administração Mackenzie
- **Discipline:** Social Sciences
- **DOI:** `10.1590/1678-69712005/administracao.v6n3p192-213`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Cross-sectional survey (N=200 public-sector employees in Brazil) analyzed with stepwise multiple regression of affective commitment on eight IPVO organizational value factors
- **Generated At:** 2026-12-28 22:27:05 UTC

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

- **`C1`** [Section 2.1 (Amostra)]: The sample comprised 200 public organization employees (48% male, 52% female; mean tenure 7.75 years, SD 5.26; mean age 34.71 years, SD 7.97, range 22-55; 34.5% up to high school).
  > A amostra foi constituída por 200 trabalhadores de uma organização pública, homens (48%) e mulheres (52%), sendo o tempo de serviço na organização de 7,75 anos (DP = 5,26).
- **`C2`** [Section 3.2 (Os valores organizacionais como antecedentes do comprometimento)]: Five IPVO factors significantly predicted affective organizational commitment (R^2 = 0.311, p < 0.000): Prestige (β=0.44, p<0.000), Welfare (β=0.37, p<0.000), Autonomy (β=0.27, p<0.001), Tradition (described as negative, reported as β=0.26, p<0.002), and Mastery (β=-0.27, p<0.001).
  > A relação dos fatores Tradição e Domínio, pelo contrário, é negativa. Isto significa que maior a importância destes fatores na organização, menor será o comprometimento afetivo de seus membros. O fator Tradição (β = 0,26; p < 0,002)

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Sign omission for Tradition regression coefficient: reported as β = 0.26 despite being described as negative throughout (`tkt_3e0a81d3f9bd`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The Abstract, Section 3.2 opening ('O β foi positivo para os três primeiros e negativo para os dois últimos'), and the two-paragraph discussion of Tradition all state that Tradition has a negative relationship with affective organizational commitment. Yet when reporting the statistic in Section 3.2, the paper prints 'O fator Tradição (β = 0,26; p < 0,002)' without a minus sign (unlike Mastery, printed as 'β = -0,27'). This is a clear sign-omission typo in the reported coefficient.

**Evidence Anchors:**
- **Location:** Section 3.2, paragraph 1 (`text`, file `parsed/paper.md`)
> O β foi positivo para os três primeiros e negativo para os dois últimos.
- **Location:** Section 3.2, paragraph 5 (`text`, file `parsed/paper.md`)
> A relação dos fatores Tradição e Domínio, pelo contrário, é negativa. Isto significa que maior a importância destes fatores na organização, menor será o comprometimento afetivo de seus membros. O fator Tradição (β = 0,26; p < 0,002)

**Math / Logic Trace:**

Text states β is negative for the last two predictors (Tradition and Mastery). Mastery is printed with a minus sign (β = -0.27), while Tradition is printed without a minus sign (β = 0.26).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The Abstract, Section 3.2 opening ('O β foi positivo para os três primeiros e negativo para os dois últimos'), and the two-paragraph discussion of Tradition all state that Tradition has a negative relationship with affective organizational commitment. Yet when reporting the statistic in Section 3.2, the paper prints 'O fator Tradição (β = 0,26; p < 0,002)' without a minus sign (unlike Mastery, printed as 'β = -0,27'). This is a clear sign-omission typo in the reported coefficient.
  - **Anchor (Section 3.2, paragraph 1, `text`, `parsed/paper.md`):**
    > O β foi positivo para os três primeiros e negativo para os dois últimos.
  - **Anchor (Section 3.2, paragraph 5, `text`, `parsed/paper.md`):**
    > A relação dos fatores Tradição e Domínio, pelo contrário, é negativa. Isto significa que maior a importância destes fatores na organização, menor será o comprometimento afetivo de seus membros. O fator Tradição (β = 0,26; p < 0,002)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified verbatim in Section 3.2: the text explicitly states that Tradition and Mastery have negative β values ('O β foi positivo para os três primeiros e negativo para os dois últimos' and 'A relação dos fatores Tradição e Domínio, pelo contrário, é negativa'), yet prints 'O fator Tradição (β = 0,26; p < 0,002)' without a minus sign. Confirmed as a localized sign-omission error (minor).
  - **Anchor (Section 3.2, paragraph 5, `text`, `parsed/paper.md`):**
    > A relação dos fatores Tradição e Domínio, pelo contrário, é negativa. Isto significa que maior a importância destes fatores na organização, menor será o comprometimento afetivo de seus membros. O fator Tradição (β = 0,26; p < 0,002)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
