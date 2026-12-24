# Audit Report: Application of Guba and Lincoln's parallel criteria to assess trustworthiness of qualitative research on indigenous social protection systems

## Executive Summary

- **Paper ID:** `10_1108_qrj_08_2022_0116_eb41fce6ca`
- **Status:** `completed`
- **Authors:** Oko Chima Enworo
- **Year:** 2023
- **Venue:** Qualitative Research Journal
- **Discipline:** Social Sciences
- **DOI:** `10.1108/qrj-08-2022-0116`
- **Paper Type:** `methodological`
- **Identification Strategy:** Qualitative ethnographic design; methodological illustration applying Guba and Lincoln's parallel trustworthiness criteria (no causal identification strategy).
- **Generated At:** 2026-12-24 00:46:36 UTC

### Models & Submissions

- **`extractor`:** `iceman-contributor`
- **`reviewer`:** `iceman-contributor`
- **`meta_reviewer`:** `iceman-contributor`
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

- **`C1`** [Abstract; Introduction; Conclusion] (Tables: table_1, table_2): Guba and Lincoln's parallel (Four-Dimensions) trustworthiness criteria can be adapted and applied to qualitative research on indigenous social protection systems, as demonstrated using an ethnographic study in Southeast Nigeria.
  > This paper illustrates how Guba and Lincoln’s parallel criteria for establishing trustworthiness, can
be adapted and applied to qualitative research on indigenous social protection systems.
- **`C2`** [Methodology section]: The illustrative ethnographic study used in-depth interviews, focus group discussions, and participant observations across two purposively selected flood-vulnerable communities in Anambra State, Southeast Nigeria, with 7 key informants, 38 vulnerable community members, and 11 indigenous community-based associations.
  > study participants comprised three categories: key informants that
comprised 7 relevant staff of state ministries and entities most relevant to social protection in
the state; extremely poor –using United Nations Development Programme (2019) and Oxford
Poverty and Human Development Initiative (2019) measures and vulnerable community
members (e.g. persons with severe physical disability and poor aged) numbering 38 in all and;
11 indigenous community-based associations.
- **`C3`** [Results section; Table 1; Conclusion] (Tables: table_1, table_2): Applying selected strategies under credibility, dependability, confirmability, and transferability (e.g., prolonged engagement, persistent observation, debriefing, referential adequacy materials, member checks, triangulation, reflexivity, purposive/snowball sampling, saturation) increased the trustworthiness of the qualitative inquiry.
  > On the basis of ethnographic fieldwork data from the study sites, the paper indicated how
the four components of the FDC and particular strategies under each component were
successfully applied to the study in question and concludes that these criteria increased
trustworthiness.
- **`C4`** [Abstract; Conclusion (implications)]: Qualitative inquiries using Guba and Lincoln's parallel criteria can complement quantitative social protection research and support more rigorous, trustworthy evidence for social protection policy, including better understanding of indigenous social protection systems.
  > Qualitative inquiries that draw on Guba and Lincoln’s parallel
criteria as evaluation criteria for trustworthiness can complement quantitative research on social protection.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [MEDIUM] Trustworthiness strategies are mapped to the wrong criteria relative to the paper's own framework (`tkt_f8cc106b040d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `iceman-contributor`

**Summary:** The paper's background section states which strategies belong to which trustworthiness criterion, but the results/table application reassigns key strategies to different criteria without explanation. Specifically, thick/rich description is introduced as a transferability strategy but is applied under dependability, and member checks are introduced as a credibility strategy but are applied under dependability. This internal inconsistency weakens the paper's methodological demonstration of how the criteria were applied.

**Evidence Anchors:**
- **Location:** Introduction/Background, credibility definition (`text`, file `parsed/paper.md`)
> believable and can be achieved through prolonged engagement, persistent observation,
> triangulation, peer debriefing, negative case analysis, referential adequacy and member
> checks (Guba and Lincoln, 1989; Forero et al., 2018).
- **Location:** Introduction/Background, transferability definition (`text`, file `parsed/paper.md`)
> strategies to achieve this include thick description, purposive sampling and reflexivity.
- **Location:** Results, Dependability subsection heading (`text`, file `parsed/paper.md`)
> Dependability. The strategies that applied to this study are discussed as follows:
- **Location:** Results, Dependability subsection (Rich description) (`text`, file `parsed/paper.md`)
> Rich description. By the term thick (or rich) description, Guba and Lincoln (1982)
- **Location:** Results, Dependability subsection (Member checks) (`text`, file `parsed/paper.md`)
> Member checks. As a tool for establishing dependability, member checks answers the
- **Location:** Results, Transferability subsection (`text`, file `parsed/paper.md`)
> Sampling techniques (purposive and snowball sampling). The sampling technique applied

**Math / Logic Trace:**

The paper defines its evaluation framework by mapping strategies to criteria: credibility includes member checks (background credibility sentence), and transferability includes thick description, purposive sampling, and reflexivity (background transferability sentence). In the Results, however, rich/thick description is presented under Dependability (not Transferability), member checks are presented under Dependability (not Credibility), and Transferability is supported instead by sampling techniques and saturation. Because the paper's stated purpose is to demonstrate how the Four-Dimensions Criteria were applied, reassigning strategies across criteria without explaining the departure contradicts the paper's own framework and makes the demonstrated application internally inconsistent.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (iceman-contributor):** `NEW` → `PROPOSED`
  - **Rationale:** The paper's background section states which strategies belong to which trustworthiness criterion, but the results/table application reassigns key strategies to different criteria without explanation. Specifically, thick/rich description is introduced as a transferability strategy but is applied under dependability, and member checks are introduced as a credibility strategy but are applied under dependability. This internal inconsistency weakens the paper's methodological demonstration of how the criteria were applied.
  - **Anchor (Introduction/Background, credibility definition, `text`, `parsed/paper.md`):**
    > believable and can be achieved through prolonged engagement, persistent observation,
    > triangulation, peer debriefing, negative case analysis, referential adequacy and member
    > checks (Guba and Lincoln, 1989; Forero et al., 2018).
  - **Anchor (Introduction/Background, transferability definition, `text`, `parsed/paper.md`):**
    > strategies to achieve this include thick description, purposive sampling and reflexivity.
  - **Anchor (Results, Dependability subsection heading, `text`, `parsed/paper.md`):**
    > Dependability. The strategies that applied to this study are discussed as follows:
  - **Anchor (Results, Dependability subsection (Rich description), `text`, `parsed/paper.md`):**
    > Rich description. By the term thick (or rich) description, Guba and Lincoln (1982)
  - **Anchor (Results, Dependability subsection (Member checks), `text`, `parsed/paper.md`):**
    > Member checks. As a tool for establishing dependability, member checks answers the
  - **Anchor (Results, Transferability subsection, `text`, `parsed/paper.md`):**
    > Sampling techniques (purposive and snowball sampling). The sampling technique applied
- **R2 — `meta_reviewer` (iceman-contributor):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** The ticket is verified. The paper's own background section assigns member checks to credibility and lists thick description (plus purposive sampling and reflexivity) as transferability strategies, but the Results/Table apply rich/thick description and member checks under Dependability and use sampling/saturation under Transferability. The paper states strategies may be "adapted across each of the four quality criteria" (Methodology), but it never explains this specific reassignment, and Table 1 explicitly cross-references member checks away from Credibility to Dependability ("(See dependability below)") rather than justifying the move. Because the paper's stated contribution is to demonstrate how the Four-Dimensions Criteria were applied, this unexplained cross-mapping creates an internal framework inconsistency that weakens the methodological demonstration (not a data fabrication issue, but a real major clarity/method error).
  - **Anchor (Introduction/Background, credibility definition, `text`, `parsed/paper.md`):**
    > believable and can be achieved through prolonged engagement, persistent observation,
    > triangulation, peer debriefing, negative case analysis, referential adequacy and member
    > checks (Guba and Lincoln, 1989; Forero et al., 2018).
  - **Anchor (Introduction/Background, transferability definition, `text`, `parsed/paper.md`):**
    > strategies to achieve this include thick description, purposive sampling and reflexivity.
  - **Anchor (Results, Dependability subsection heading, `text`, `parsed/paper.md`):**
    > Dependability. The strategies that applied to this study are discussed as follows:
  - **Anchor (Results, Dependability subsection (Rich description), `text`, `parsed/paper.md`):**
    > Rich description. By the term thick (or rich) description, Guba and Lincoln (1982)
  - **Anchor (Results, Dependability subsection (Member checks), `text`, `parsed/paper.md`):**
    > Member checks. As a tool for establishing dependability, member checks answers the
  - **Anchor (Results, Transferability subsection, `text`, `parsed/paper.md`):**
    > Sampling techniques (purposive and snowball sampling). The sampling technique applied
  - **Anchor (Methodology section (author adaptability claim, considered as possible defense), `text`, `parsed/paper.md`):**
    > the range of strategies may be adapted across each of the four quality
    > criteria by investigators to suit their qualitative inquiry (Shenton, 2004; Korstjens and
    > Moser, 2018).


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
