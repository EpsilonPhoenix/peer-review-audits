# Audit Report: Do environmental, social, and governance activities improve corporate financial performance?

## Executive Summary

- **Paper ID:** `10_1002_bse_2224_5f3f407a9d`
- **Status:** `completed`
- **Authors:** Jun Xie, Wataru Nozawa, Michiyuki Yagi, Hidemichi Fujii, Shunsuke Managi
- **Year:** 2018
- **Venue:** Business Strategy and the Environment
- **Discipline:** Social Sciences
- **DOI:** `10.1002/bse.2224`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Two-stage observational analysis: (1) sector-level Data Envelopment Analysis (DEA) to estimate corporate efficiency for 6,631 global firms (2015); (2) nonparametric regression, piecewise linear regression across disclosure quartiles (0-25, 25-50, 50-75, 75-100), and OLS regressions with sector and country controls
- **Generated At:** 2026-12-28 21:50:22 UTC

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

- **`C1`** [Section 4 Data and Table 1 (p. 9, 26)] (Tables: table_1, table_7): The sample covers 6,631 companies in 2015 from 74 countries and 11 sectors from the Bloomberg ESG database, with ESG/G score available for 6,615 firms, E score for 3,618 firms, and S score for 4,389 firms.
  > In the first step, the financial data of 6631 companies in 2015 from 74 countries1 and 11 sectors were used to estimate the corporate efficiency for each firm.
- **`C2`** [Section 5.2 and Table 3 (p. 11-12, 28)] (Tables: table_3): ESG disclosure exhibits a nonlinear relationship with corporate efficiency: positive at the moderate disclosure level (25-50: coef=0.0055***, SE=0.0005), negative at low (0-25: -0.0010*, SE=0.0006) and high (75-100: -0.0200***, SE=0.0078) levels, with governance disclosure showing the strongest positive association (50-75: 0.0104***).
  > At the lower-middle disclosure level, the ESG score has a significant and positive effect on corporate efficiency.
- **`C3`** [Section 5.3 Environmental Activities and Table 4 (p. 13-14, 29)] (Tables: table_4): Among environmental activities, green building policy is positively associated with corporate efficiency (coef=0.036 higher) and ROA, while environmental quality management policy is negatively associated with efficiency and market value.
  > The efficiency score of firms that employed a green building policy is 0.036 higher than the score of firms that did not.
- **`C4`** [Section 5.3 Social Activities and Table 5 (p. 15, 30)] (Tables: table_5): Among social activities, equal opportunity (+0.043) and training policies (+0.048) are positively associated with corporate efficiency, whereas health and safety policy is negatively associated with efficiency.
  > Regarding corporate efficiency, the efficiency scores of firms with equal opportunity policies are 0.043 greater than those of other firms.
- **`C5`** [Section 5.3 Governance Activities and Table 6 (p. 15-17, 31)] (Tables: table_6): Among governance activities, % independent directors is positively associated with efficiency (0.118***) and market value (0.258**); CEO duality is negatively associated with efficiency (-0.015*, SE=0.001 printed) and positively with ROA (0.009***, SE=0.000 printed); and audit committee meetings have a significant but weak negative relationship with ROA (-0.001***, SE=0.003 printed).
  > We also observed that audit committee meetings have a significant but extremely weak negative relationship with ROA.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [HIGH] Table 6 standard errors are swapped between CEO Duality and Audit Committee Meetings, producing three impossible significance claims (`tkt_b5b41ac6e0dd`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Table 6 (PDF page 31, printed p. 30) reports three impossible coefficient/SE/star combinations across two adjacent rows. As printed, CEO Duality shows Efficiency = -0.015* (SE = 0.001; z = -15.00, p < 1e-49, should be ***) and Market Value = -0.014 (SE = 0.004; z = -3.50, p = 0.0005, should be ***), while Audit Committee Meetings shows ROA = -0.001*** (SE = 0.003; z = -0.33, p = 0.7389, should have no stars). Directly inspecting the raw PDF page confirms this is in the published manuscript, not a parsing artifact. Swapping the two adjacent SE rows — (0.001, 0.000, 0.004) and (0.009, 0.003, 0.029) — restores exact star consistency for all six cells in both rows.

**Evidence Anchors:**
- **Location:** Table 6, CEO Duality row (printed p. 30) (`table`, file `parsed/tables/table_6.json`)
> CEO Duality | (0.001) | (0.000) | (0.004)
- **Location:** Table 6, Audit Committee Meetings row (printed p. 30) (`table`, file `parsed/tables/table_6.json`)
> Audit Committee Meetings | (0.009) | (0.003) | (0.029)
- **Location:** Section 5.3, Governance Activities (p. 17) (`text`, file `parsed/paper.md`)
> We also observed that audit committee meetings have a significant but extremely weak negative relationship with ROA.

**Math / Logic Trace:**

As printed in Table 6 (p. 30): (1) CEO Duality Efficiency: -0.015 / 0.001 = -15.00 (p < 1e-49, labeled '*'); (2) CEO Duality Market Value: -0.014 / 0.004 = -3.50 (p = 0.000465, labeled nonsignificant); (3) Audit Committee Meetings ROA: -0.001 / 0.003 = -0.33 (p = 0.7389, labeled '***'). If the two adjacent SE rows are swapped: CEO Duality Efficiency -0.015/0.009 = -1.67 (p=0.0956, '*'), ROA 0.009/0.003 = 3.00 (p=0.0027, '***'), MV -0.014/0.029 = -0.48 (p=0.6293, ''); Audit Committee Meetings Efficiency 0.001/0.001 = 1.00 (p=0.3173, ''), ROA -0.001/0.000 (se<0.000388 => p<0.01, '***'), MV -0.005/0.004 = -1.25 (p=0.2113, ''). All 6/6 significance stars match exactly after swapping.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Table 6 (PDF page 31, printed p. 30) reports three impossible coefficient/SE/star combinations across two adjacent rows. As printed, CEO Duality shows Efficiency = -0.015* (SE = 0.001; z = -15.00, p < 1e-49, should be ***) and Market Value = -0.014 (SE = 0.004; z = -3.50, p = 0.0005, should be ***), while Audit Committee Meetings shows ROA = -0.001*** (SE = 0.003; z = -0.33, p = 0.7389, should have no stars). Directly inspecting the raw PDF page confirms this is in the published manuscript, not a parsing artifact. Swapping the two adjacent SE rows — (0.001, 0.000, 0.004) and (0.009, 0.003, 0.029) — restores exact star consistency for all six cells in both rows.
  - **Anchor (Table 6, CEO Duality row (printed p. 30), `table`, `parsed/tables/table_6.json`):**
    > CEO Duality | (0.001) | (0.000) | (0.004)
  - **Anchor (Table 6, Audit Committee Meetings row (printed p. 30), `table`, `parsed/tables/table_6.json`):**
    > Audit Committee Meetings | (0.009) | (0.003) | (0.029)
  - **Anchor (Section 5.3, Governance Activities (p. 17), `text`, `parsed/paper.md`):**
    > We also observed that audit committee meetings have a significant but extremely weak negative relationship with ROA.
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified directly against raw PDF page 31 (printed p. 30). Table 6 reports impossible coefficient/SE/star combinations in CEO Duality and Audit Committee Meetings, and swapping the two adjacent standard-error rows ((0.001, 0.000, 0.004) and (0.009, 0.003, 0.029)) restores exact star consistency across all 6 cells. Because the paper relies on Table 6 for its governance conclusions (including interpreting CEO duality and audit committee meetings), this is a genuine major reporting error.
  - **Anchor (Table 6 (printed p. 30), `table`, `parsed/tables/table_6.json`):**
    > CEO Duality | (0.001) | (0.000) | (0.004)

### [LOW] Erroneous reference entry for 'John, 1992' (points to Social Semiotics article 'Misery's Child') (`tkt_824e8026420b`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Section 1 (Introduction), the authors cite John (1992) twice among empirical studies supporting a positive link between corporate social responsibility and corporate financial performance. However, the corresponding entry in the reference list is 'John C. 1992. Misery's Child. Social Semiotics 2 : 73–92. DOI: 10.1080/10350339209360349', which is an unrelated semiotics paper.

**Evidence Anchors:**
- **Location:** Section 1, Introduction (p. 2-3) (`text`, file `parsed/paper.md`)
> The majority of
> empirical studies show a positive linkage between CFP and CSR (Deng et al., 2013; John, 1992;
> Margolis et al., 2009; Orlitzky et al., 2003).
- **Location:** References (p. 21) (`text`, file `parsed/paper.md`)
> John C. 1992. Misery’s Child. Social Semiotics 2 : 73–92. DOI: 10.1080/10350339209360349

**Math / Logic Trace:**

In-text citation '(Deng et al., 2013; John, 1992; Margolis et al., 2009; Orlitzky et al., 2003)' purports to cite an empirical CSR-CFP study, but the sole 'John 1992' bibliography entry is 'Misery's Child' in Social Semiotics, an unrelated paper.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Section 1 (Introduction), the authors cite John (1992) twice among empirical studies supporting a positive link between corporate social responsibility and corporate financial performance. However, the corresponding entry in the reference list is 'John C. 1992. Misery's Child. Social Semiotics 2 : 73–92. DOI: 10.1080/10350339209360349', which is an unrelated semiotics paper.
  - **Anchor (Section 1, Introduction (p. 2-3), `text`, `parsed/paper.md`):**
    > The majority of
    > empirical studies show a positive linkage between CFP and CSR (Deng et al., 2013; John, 1992;
    > Margolis et al., 2009; Orlitzky et al., 2003).
  - **Anchor (References (p. 21), `text`, `parsed/paper.md`):**
    > John C. 1992. Misery’s Child. Social Semiotics 2 : 73–92. DOI: 10.1080/10350339209360349
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in Introduction (p. 2-3) and References (p. 21). The sole bibliography entry matching 'John, 1992' is 'John C. 1992. Misery's Child. Social Semiotics 2 : 73-92', which is unrelated to CSR/CFP empirical research. Minor citation/reference error.
  - **Anchor (References (p. 21), `text`, `parsed/paper.md`):**
    > John C. 1992. Misery’s Child. Social Semiotics 2 : 73–92. DOI: 10.1080/10350339209360349


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
