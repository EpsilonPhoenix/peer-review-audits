# Audit Report: The use of intercoder reliability in qualitative interview data analysis in science education

## Executive Summary

- **Paper ID:** `10_1080_02635143_2021_1993179_c5b6a95771`
- **Status:** `completed`
- **Authors:** Kason Ka Ching Cheung, Kevin W. H. Tai
- **Year:** 2021
- **Venue:** Research in Science & Technological Education
- **Discipline:** Social Sciences
- **DOI:** `10.1080/02635143.2021.1993179`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Content analysis / methodological survey of 317 articles published in 2019 across four top science education journals (JRST, SE, IJSE, RISE), screening down to 103 interview studies and 19 studies reporting intercoder reliability.
- **Generated At:** 2026-12-28 22:18:35 UTC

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

- **`C1`** [Abstract & Section 6.1 (Stages 1-4)] (Tables: table_1, table_2): Out of 317 articles from 4 journals in 2019 (JRST 56, SE 47, IJSE 135, RISE 79), 103 reported interview data and 19 (18.4%) reported intercoder reliability tests.
  > A total of 103 papers were included in this round.
- **`C2`** [Section 7, RQ(1)] (Tables: table_1, table_2): Among the 103 interview studies, case studies (8.7%) and mixed-method studies (5.8%) are claimed to 'each have nine studies' reporting intercoder reliability.
  > It is noticeable that both case studies (8.7%) and mixed-method studies (5.8%) each have nine studies that have reported the intercoder reliability tests.
- **`C3`** [Section 7, RQ2(a) & Table 3] (Tables: table_4): 74% (14/19) of studies reporting reliability use the term 'interrater reliability', while 11% (2/19) use 'intercoder reliability' and 16% (3/19) use others/not mentioned.
  > Majority of these studies (74%) uses the term ‘interrater reliability’ to describe their reliability tests.
- **`C4`** [Section 7 RQ2(b) & Section 8.3]: Figure 4(C) / RQ2(b) reports 53% did not discuss resolving disagreements and 42% gave no detail, whereas Section 8.3 states 32% provided no example of resolving disagreements.
  > As shown in Figure 4(C), 53% of the studies did not describe how the disagreements were resolved.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [LOW] Mixed-method ICR count stated as 'nine' despite 5.8% (6/103) and Table 1 listing 6 mixed-method studies (`tkt_290b318984d8`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Section 7 RQ(1), the text writes: 'both case studies (8.7%) and mixed-method studies (5.8%) each have nine studies that have reported the intercoder reliability tests.' While 9/103 = 8.7% matches the 9 case-study rows in Table 1, Table 1 contains only 6 mixed-method studies (Lee et al., Spektor-Levy & Yifrach, Lavi & Dori, Khishfe, Lally & Forbes, Borgerding & Kaya), which equals 6/103 = 5.8%. The remaining 4 studies are 'Others' (3) and 'Phenomenology' (1), summing to 19.

**Evidence Anchors:**
- **Location:** Section 7, RQ(1) (`text`, file `parsed/paper.md`)
> It is noticeable that both case studies (8.7%) and mixed-method studies (5.8%) each have nine studies that have reported the intercoder reliability tests.

**Math / Logic Trace:**

Out of N=103 interview studies, 9/103 = 8.74% (8.7%) and 6/103 = 5.83% (5.8%). Total in Table 1: 9 (case-study) + 6 (mixed-method) + 3 (others) + 1 (phenomenology) = 19.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Section 7 RQ(1), the text writes: 'both case studies (8.7%) and mixed-method studies (5.8%) each have nine studies that have reported the intercoder reliability tests.' While 9/103 = 8.7% matches the 9 case-study rows in Table 1, Table 1 contains only 6 mixed-method studies (Lee et al., Spektor-Levy & Yifrach, Lavi & Dori, Khishfe, Lally & Forbes, Borgerding & Kaya), which equals 6/103 = 5.8%. The remaining 4 studies are 'Others' (3) and 'Phenomenology' (1), summing to 19.
  - **Anchor (Section 7, RQ(1), `text`, `parsed/paper.md`):**
    > It is noticeable that both case studies (8.7%) and mixed-method studies (5.8%) each have nine studies that have reported the intercoder reliability tests.
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 1: case-study = 9 (9/103 = 8.7%), mixed-method = 6 (6/103 = 5.8%), others = 3, phenomenology = 1 (total 19). The text claiming both 'each have nine studies' is a genuine minor arithmetic/reporting slip.

### [LOW] Section 8.3 cites 32% for missing disagreement-resolution discussion, contradicting 53% in RQ2(b)/Figure 4(C) (`tkt_63f5644f35a5`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Section 7 RQ2(b) and Figure 4(C), 53% (10/19) of studies did not describe how coding disagreements were resolved, 42% (8/19) mentioned discussion without detail, and 5% (1/19) gave detail. In Section 8.3, however, the authors state '32% of the studies did not provide an example of how disagreements on coding were resolved', which appears to repeat the '31.5%' (6/19 = 31.6%, rounded to 32% in Figure 4A) figure for unknown percentage of intercoder data in the immediately preceding clause.

**Evidence Anchors:**
- **Location:** Section 7, RQ2(b) (`text`, file `parsed/paper.md`)
> As shown in Figure 4(C), 53% of the studies did not describe how the disagreements were resolved.
- **Location:** Section 8.3 (`text`, file `parsed/paper.md`)
> 32% of the studies did not provide an example of how disagreements on coding were resolved.

**Math / Logic Trace:**

Figure 4(C) partitions n=19 as 10/19 = 52.6% (53%) no discussion, 8/19 = 42.1% (42%) no detail, and 1/19 = 5.3% (5%) detail. 32% corresponds to 6/19 = 31.6% (the unknown data-proportion slice in Figure 4A), not Figure 4(C).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Section 7 RQ2(b) and Figure 4(C), 53% (10/19) of studies did not describe how coding disagreements were resolved, 42% (8/19) mentioned discussion without detail, and 5% (1/19) gave detail. In Section 8.3, however, the authors state '32% of the studies did not provide an example of how disagreements on coding were resolved', which appears to repeat the '31.5%' (6/19 = 31.6%, rounded to 32% in Figure 4A) figure for unknown percentage of intercoder data in the immediately preceding clause.
  - **Anchor (Section 7, RQ2(b), `text`, `parsed/paper.md`):**
    > As shown in Figure 4(C), 53% of the studies did not describe how the disagreements were resolved.
  - **Anchor (Section 8.3, `text`, `parsed/paper.md`):**
    > 32% of the studies did not provide an example of how disagreements on coding were resolved.
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified between Section 7 RQ2(b)/Figure 4(C) (53% no discussion, 42% no detail, 5% detail) and Section 8.3 ('32%'). The 32% matches Figure 4(A) unknown data proportion (6/19 = 31.6%) and is a genuine minor copy-paste/reporting error.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
