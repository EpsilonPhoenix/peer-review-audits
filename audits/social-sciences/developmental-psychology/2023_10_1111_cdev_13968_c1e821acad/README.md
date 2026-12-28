# Audit Report: The state of evidence for social and emotional learning: A contemporary meta-analysis of universal school-based SEL interventions

## Executive Summary

- **Paper ID:** `10_1111_cdev_13968_c1e821acad`
- **Status:** `completed`
- **Authors:** Christina Cipriano, Michael J. Strambler, Lauren Hunter Naples, Cheyeon Ha, Megan A. Kirk, Miranda Wood, Kaveri Sehgal, Almut Klara Zieher, Abigail Eveleigh, Michael McCarthy, Melissa Funaro, Annette R. Ponnock, Jason C. Chow, Joseph A. Durlak
- **Year:** 2023
- **Venue:** Child Development
- **Discipline:** Social Sciences
- **DOI:** `10.1111/cdev.13968`
- **Paper Type:** `meta_analysis`
- **Identification Strategy:** Systematic review and three-level Correlated and Hierarchical Effects (CHE) meta-analysis with Robust Variance Estimation (RVE) of 424 RCT and quasi-experimental studies (258 in meta-analytic sample) of universal school-based SEL interventions (2008-2020).
- **Generated At:** 2026-12-28 21:50:13 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 4 total (4 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 5 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 5 |
| Deterministic Forensics Flags | 2 |
| Flags by Severity | medium: 2 |

### Extracted Load-Bearing Claims

- **`C1`** [Results (p. 21-22) and Table 3 (parsed/tables/table_1.json, p. 55)] (Tables: table_1): Across 1,865 outcomes from 258 studies spanning 12 domains, USB SEL interventions show a statistically significant overall post-intervention effect (Hedges' g = 0.194, 95% CI [0.166, 0.221], p < .001), with 9 of 12 domains statistically significant (g = 0.122 to 0.293).
  > Overall, the three-level meta-analytic results, reflecting 1,865 outcomes across 12 domains, revealed a statistically significant intervention effect (Hedges’ g = 0.194; 95% CI= [0.166, 0.221]; p < 0.001) in favor of the SEL intervention condition compared to the control group at post-intervention.
- **`C2`** [Results (p. 22) and Table 3 notes (p. 55)] (Tables: table_1): USB SEL interventions yield a statistically significant improvement in academic achievement (Hedges' g = 0.109, 95% CI [0.037, 0.182], p < .001, k = 77), evaluated as a subset of School Functioning.
  > We further report that students who participated in USB SEL interventions demonstrated significant mean effect size improvement in academic achievement (g = 0.109, k = 77).
- **`C3`** [Results — Follow-up meta-analytic effects (p. 22-23)]: At follow-up (at least 6 months post-intervention, 47 studies, 327 outcomes), USB SEL interventions maintain a statistically significant overall effect (Hedges' g = 0.167, 95% CI [0.103, 0.230], p < .001), with 6 domains remaining significant.
  > Overall, follow-up effect sizes were in favor of SEL intervention condition (Hedges’ g = 0.167; 95% CI = [0.103, 0.230]; p < .001).
- **`C4`** [Results — Moderator analyses (p. 24)] (Tables: table_4): Interventions meeting all four SAFE criteria (Sequenced, Active, Focused, Explicit) show significantly larger effects on SEL skills (g = 0.118, p < .05) and externalizing behaviors (g = 0.098, p < .05) than non-SAFE interventions.
  > This hypothesis was supported: interventions that met all SAFE criteria showed significant effect size improvements in SEL skills (g = 0.118, p < .05), and externalizing behaviors (g = 0.098, p < .05) compared to programs that did not.
- **`C5`** [Results — Potential publication bias (p. 26) and Table 3 (parsed/tables/table_1.json, p. 55)] (Tables: table_1): Egger's regression tests indicate potential publication bias overall (t[1860] = 3.59, p < .001) and specifically in SEL skills, prosocial behaviors, and school climate/safety; published studies show larger average effects (g = 0.220) than unpublished studies (g = 0.164).
  > The results from the Egger’s regression test indicated a potential for publication bias across all domains (t [1860] = 3.59, p < .001), and in the outcome domains of SEL skills (t [320] = 4.10, p < .001), prosocial behavior (t [197]) = 3.30, p = .001), and school climate (t [114] = 4.13, p < .001).

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_c66fcaf24cec` | `table_math` | `MEDIUM` | table:table_4 | expected 100% | 1199.10% | Percentage column '%' in table_4 sums to 1199.10% instead of 100% (tolerance ±1.60%). (`Column '%' percentages (32 rows)`) |
| `flg_d9811beeb2ff` | `table_math` | `MEDIUM` | table:table_2 | expected 100% | 545.10% | Percentage column '%' in table_2 sums to 545.10% instead of 100% (tolerance ±0.95%). (`Column '%' percentages (19 rows)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 5)

### [HIGH] Systematic Discussion vs Table 3/Results effect size discrepancy across 9 of 10 domains (`tkt_f9c8f1013805`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The Discussion section reports higher Hedges' g point estimates than both the Results section and Table 3 for 9 out of 10 significant domains (including academic achievement). Only civic attitudes/behaviors (g = 0.255) matches. Because every discrepancy is strictly positive (+0.002 to +0.015), the Discussion appears to retain stale estimates from an earlier draft or analytic pass rather than the final Table 3 results.

**Evidence Anchors:**
- **Location:** Discussion (p. 27) (`text`, file `parsed/paper.md`)
> We found significant intervention effects in both attitudes/beliefs (g = 0.224), including self-efficacy, self-esteem, mindset, perseverance, and optimism, among others, and civic attitudes and behaviors (g = 0.255)
- **Location:** Discussion (p. 28) (`text`, file `parsed/paper.md`)
> We report statistically significant improvements in students’ SEL skills (g = 0.228), prosocial behaviors (g = 0.193), and a reduction in emotional distress (g = 0.149)
- **Location:** Results (p. 22) (`text`, file `parsed/paper.md`)
> Students who participated in USB SEL interventions demonstrated significant improvement (in order of greatest magnitude) for school climate/safety (g = 0.293, k = 119), civic attitudes/behaviors (g = 0.255, k = 15), SEL skills (g = 0.219, k = 322), peer relationships (g = 0.222, k = 84) attitudes/beliefs (g = 0.209, k = 220), prosocial behaviors (g = 0.178, k = 199), externalizing behaviors (g = 0.162, k = 367), emotional distress (g = 0.140, k = 305), and school functioning (g = 0.122, k = 151), compared to controls.

**Math / Logic Trace:**

Comparing Table 3 / Results vs Discussion: SEL skills 0.219 vs 0.228 (+0.009); Attitudes/beliefs 0.209 vs 0.224 (+0.015); Prosocial behaviors 0.178 vs 0.193 (+0.015); Externalizing behaviors 0.162 vs 0.171 (+0.009); Civic attitudes/behaviors 0.255 vs 0.255 (0.000); Peer relationships 0.222 vs 0.231 (+0.009); Emotional distress 0.140 vs 0.149 (+0.009); School functioning 0.122 vs 0.131 (+0.009); Academic achievement 0.109 vs 0.111 (+0.002); School climate/safety 0.293 vs 0.301 (+0.008). 9/10 domains are systematically higher in the Discussion.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The Discussion section reports higher Hedges' g point estimates than both the Results section and Table 3 for 9 out of 10 significant domains (including academic achievement). Only civic attitudes/behaviors (g = 0.255) matches. Because every discrepancy is strictly positive (+0.002 to +0.015), the Discussion appears to retain stale estimates from an earlier draft or analytic pass rather than the final Table 3 results.
  - **Anchor (Discussion (p. 27), `text`, `parsed/paper.md`):**
    > We found significant intervention effects in both attitudes/beliefs (g = 0.224), including self-efficacy, self-esteem, mindset, perseverance, and optimism, among others, and civic attitudes and behaviors (g = 0.255)
  - **Anchor (Discussion (p. 28), `text`, `parsed/paper.md`):**
    > We report statistically significant improvements in students’ SEL skills (g = 0.228), prosocial behaviors (g = 0.193), and a reduction in emotional distress (g = 0.149)
  - **Anchor (Results (p. 22), `text`, `parsed/paper.md`):**
    > Students who participated in USB SEL interventions demonstrated significant improvement (in order of greatest magnitude) for school climate/safety (g = 0.293, k = 119), civic attitudes/behaviors (g = 0.255, k = 15), SEL skills (g = 0.219, k = 322), peer relationships (g = 0.222, k = 84) attitudes/beliefs (g = 0.209, k = 220), prosocial behaviors (g = 0.178, k = 199), externalizing behaviors (g = 0.162, k = 367), emotional distress (g = 0.140, k = 305), and school functioning (g = 0.122, k = 151), compared to controls.
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Results (p. 22), Table 3 (p. 55), and Discussion (pp. 27-28). Nine of ten significant domain estimates in the Discussion are strictly higher than Results/Table 3 (+0.002 to +0.015 Hedges' g), while only civic attitudes/behaviors (0.255) matches. No explanation is provided in footnotes or text, indicating stale draft estimates remained in the Discussion.
  - **Anchor (Discussion (p. 27), `text`, `parsed/paper.md`):**
    > We found significant intervention effects in both attitudes/beliefs (g = 0.224), including self-efficacy, self-esteem, mindset, perseverance, and optimism, among others, and civic attitudes and behaviors (g = 0.255)

### [HIGH] Discussion opening contradicts Results by claiming academic integration improved outcomes (`tkt_32ebdcfb0569`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `meta_reviewer` / `gemini-4-helium-medium`

**Summary:** In the Results moderator section (p. 24), the authors explicitly state that the hypothesis that programs integrating SEL into academic instruction would yield larger effects 'was not supported.' Yet the opening paragraph of the Discussion (p. 27) lists 'integrated SEL into academic content' alongside SAFE criteria, teacher delivery, and high-quality designs as features that 'differentially improved student’s skills, attitudes, beliefs, and academic outcomes.'

**Evidence Anchors:**
- **Location:** Results — Moderator analyses (p. 24) (`text`, file `parsed/paper.md`)
> We further hypothesized that programs that integrate SEL into academic instruction would yield larger intervention effects than those that did not. This hypothesis was not supported.
- **Location:** Discussion (p. 27) (`text`, file `parsed/paper.md`)
> integrated SEL into academic content, and those studies with high quality designs, differentially improved student’s skills, attitudes, beliefs, and academic outcomes.

**Math / Logic Trace:**

Direct logical contradiction between Results (p. 24: Hypothesis 4d 'was not supported') and Discussion opening summary (p. 27: claims academic integration 'differentially improved' outcomes).

**Deliberation Transcript (R1–R4):**
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED_BY_META`
  - **Rationale:** In the Results moderator section (p. 24), the authors explicitly state that the hypothesis that programs integrating SEL into academic instruction would yield larger effects 'was not supported.' Yet the opening paragraph of the Discussion (p. 27) lists 'integrated SEL into academic content' alongside SAFE criteria, teacher delivery, and high-quality designs as features that 'differentially improved student’s skills, attitudes, beliefs, and academic outcomes.'
  - **Anchor (Results — Moderator analyses (p. 24), `text`, `parsed/paper.md`):**
    > We further hypothesized that programs that integrate SEL into academic instruction would yield larger intervention effects than those that did not. This hypothesis was not supported.
  - **Anchor (Discussion (p. 27), `text`, `parsed/paper.md`):**
    > integrated SEL into academic content, and those studies with high quality designs, differentially improved student’s skills, attitudes, beliefs, and academic outcomes.
- **R3 — `reviewer` (gemini-4-helium-medium):** `PROPOSED_BY_META` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed verbatim against parsed/paper.md: Results (p. 24) states the academic-integration moderator hypothesis 'was not supported,' whereas the Discussion opening paragraph (p. 27) explicitly claims programs that 'integrated SEL into academic content' differentially improved student outcomes.
  - **Anchor (Results — Moderator analyses (p. 24), `text`, `parsed/paper.md`):**
    > We further hypothesized that programs that integrate SEL into academic instruction would yield larger intervention effects than those that did not. This hypothesis was not supported.

### [MEDIUM] Academic achievement p < 0.001 contradicts reported 95% CI [0.037, 0.182] (`tkt_8ef9d2d01692`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In the Table 3 footnote, the academic achievement subset effect is reported as Hedges' g = 0.109, 95% CI [0.037, 0.182], p < 0.001 (k = 77). A symmetric 95% CI of width 0.145 implies SE ≈ 0.0370 and z ≈ 2.947, yielding a two-sided p = 0.00321 (normal) or p = 0.00426 (t with df = 76). The result remains statistically significant at p < 0.01, so the qualitative conclusion is unchanged, but p < 0.001 is mathematically inconsistent with the CI.

**Evidence Anchors:**
- **Location:** Table 3 Notes (p. 55) (`footnote`, file `parsed/paper.md`)
> The outcome ‘Academic Achievement’ was also evaluated as a subset of Domain 8 (School Functioning) Hedges’ g = 0.109; 95% CI= [0.037, 0.182] ]; p < 0.001)

**Math / Logic Trace:**

SE = (0.182 - 0.037) / (2 * 1.96) = 0.0370. z = 0.109 / 0.0370 = 2.947. Two-sided p (normal) = 0.00321; two-sided p (t, df=76) = 0.00426. Even with smaller RVE df (e.g., N=42 studies -> df=41), p is even larger (0.0053). None of these are < 0.001.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In the Table 3 footnote, the academic achievement subset effect is reported as Hedges' g = 0.109, 95% CI [0.037, 0.182], p < 0.001 (k = 77). A symmetric 95% CI of width 0.145 implies SE ≈ 0.0370 and z ≈ 2.947, yielding a two-sided p = 0.00321 (normal) or p = 0.00426 (t with df = 76). The result remains statistically significant at p < 0.01, so the qualitative conclusion is unchanged, but p < 0.001 is mathematically inconsistent with the CI.
  - **Anchor (Table 3 Notes (p. 55), `footnote`, `parsed/paper.md`):**
    > The outcome ‘Academic Achievement’ was also evaluated as a subset of Domain 8 (School Functioning) Hedges’ g = 0.109; 95% CI= [0.037, 0.182] ]; p < 0.001)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified: Hedges' g = 0.109 with symmetric 95% CI [0.037, 0.182] implies SE = 0.0370 and z = 2.947, giving two-sided p = 0.00321 (normal) or 0.00426 (t, df=76). Even with smaller RVE df, p is larger. While still significant at p < 0.01, the reported p < 0.001 in Table 3 notes is mathematically inconsistent with the CI.
  - **Anchor (Table 3 Notes (p. 55), `footnote`, `parsed/paper.md`):**
    > The outcome ‘Academic Achievement’ was also evaluated as a subset of Domain 8 (School Functioning) Hedges’ g = 0.109; 95% CI= [0.037, 0.182] ]; p < 0.001)

### [MEDIUM] Table 2 uses wrong denominator (424 instead of 252) for discrete intervention percentages (`tkt_dc092fc0f4d1`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Table 2 lists 252 discrete SEL interventions: 210 Named and 42 Unnamed. However, the reported percentages are 90.1% and 9.9%, respectively. This occurs because 42 was divided by 424 (total studies) rather than 252 (total discrete interventions), giving 42/424 = 9.91%, and Named was computed as 100% - 9.9% = 90.1%. The forensic flag on Table 2's full percentage column summing to 1199.10% is itself a parser artifact from summing across multiple sub-tables.

**Evidence Anchors:**
- **Location:** Table 2 (p. 58) (`table`, file `parsed/tables/table_4.json`)
> Named | 210 | 90.1
- **Location:** Table 2 (p. 58) (`table`, file `parsed/tables/table_4.json`)
> Unnamed | 42 | 9.9

**Math / Logic Trace:**

210 + 42 = 252 discrete interventions. True shares: 210/252 = 83.33% and 42/252 = 16.67%. Erroneous denominator 424 gives 42/424 = 9.91% (reported 9.9%), complement 100% - 9.9% = 90.1%. Note: forensic flag flg_c66fcaf24cec (1199.10% column sum) is a false positive caused by summing across unrelated sub-tables in Table 2.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Table 2 lists 252 discrete SEL interventions: 210 Named and 42 Unnamed. However, the reported percentages are 90.1% and 9.9%, respectively. This occurs because 42 was divided by 424 (total studies) rather than 252 (total discrete interventions), giving 42/424 = 9.91%, and Named was computed as 100% - 9.9% = 90.1%. The forensic flag on Table 2's full percentage column summing to 1199.10% is itself a parser artifact from summing across multiple sub-tables.
  - **Anchor (Table 2 (p. 58), `table`, `parsed/tables/table_4.json`):**
    > Named | 210 | 90.1
  - **Anchor (Table 2 (p. 58), `table`, `parsed/tables/table_4.json`):**
    > Unnamed | 42 | 9.9
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in Table 2 (p. 58): 210 + 42 = 252 discrete interventions, so the correct percentages are 83.3% (210/252) and 16.7% (42/252). The reported 9.9% equals 42/424 (total studies) and 90.1% is 100% - 9.9%. Forensic flag flg_c66fcaf24cec is confirmed as a parser sub-table concatenation artifact.
  - **Anchor (Table 2 (p. 58), `table`, `parsed/tables/table_4.json`):**
    > Unnamed | 42 | 9.9

### [MEDIUM] Multiple percentage, PRISMA count, and improvement-index arithmetic errors across Table 1, Results, Discussion, and Figure 1 (`tkt_240e383c4d13`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** A systematic arithmetic check reveals several localized discrepancies in descriptive counts and percentages: (1) Results states '381; 72.9%' used education-as-usual or waitlist control, whereas 381/424 = 89.86%; (2) PRISMA Figure 1 shows 165 citation-searching reports assessed and 114 excluded (implying 51 retained), whereas Results states 42 studies were added (382 + 42 = 424); (3) Table 1 reports Federal funding as 154 (36.9%) rather than 36.32%, pushing the funding percentages to sum to 100.6%; (4) Results reports 1,185/2,049 child-reported outcomes as 53.5% instead of 57.83%; (5) Discussion reports 42 studies with achievement data as 14.8%, whereas 42/258 = 16.28% and 42/424 = 9.91%; and (6) the WWC improvement index for g = 0.30 is 11.79 percentile points, not 12.5. Note: forensic flag flg_d9811beeb2ff (Table 1 column summing to 545.10%) is a parser artifact from summing across separate sub-sections.

**Evidence Anchors:**
- **Location:** Results (p. 17) (`text`, file `parsed/paper.md`)
> most studies used an education as usual or waitlist control (381; 72.9%).
- **Location:** Table 1 (p. 56) (`table`, file `parsed/tables/table_2.json`)
> Federal | 154 | 36.9
- **Location:** Figure 1 PRISMA Diagram (p. 54) (`text`, file `parsed/paper.md`)
> Reports assessed for eligibility
> (n = 165)
> Reports excluded
> (n = 114)
- **Location:** Discussion (p. 30) (`text`, file `parsed/paper.md`)
> our reported effect size of 0.30 translates to an improvement index of a 12.5 percentile increase

**Math / Logic Trace:**

381/424 = 89.86% (vs 72.9%). 165 - 114 = 51 (vs 42 added). 154/424 = 36.32% (vs 36.9%; funding % sum = 42.0+36.9+12.5+3.7+5.5 = 100.6%). 1185/2049 = 57.83% (vs 53.5%). 42/258 = 16.28% and 42/424 = 9.91% (vs 14.8%). WWC II = (Phi(0.30)-0.5)*100 = 11.79 pp (vs 12.5 pp).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** A systematic arithmetic check reveals several localized discrepancies in descriptive counts and percentages: (1) Results states '381; 72.9%' used education-as-usual or waitlist control, whereas 381/424 = 89.86%; (2) PRISMA Figure 1 shows 165 citation-searching reports assessed and 114 excluded (implying 51 retained), whereas Results states 42 studies were added (382 + 42 = 424); (3) Table 1 reports Federal funding as 154 (36.9%) rather than 36.32%, pushing the funding percentages to sum to 100.6%; (4) Results reports 1,185/2,049 child-reported outcomes as 53.5% instead of 57.83%; (5) Discussion reports 42 studies with achievement data as 14.8%, whereas 42/258 = 16.28% and 42/424 = 9.91%; and (6) the WWC improvement index for g = 0.30 is 11.79 percentile points, not 12.5. Note: forensic flag flg_d9811beeb2ff (Table 1 column summing to 545.10%) is a parser artifact from summing across separate sub-sections.
  - **Anchor (Results (p. 17), `text`, `parsed/paper.md`):**
    > most studies used an education as usual or waitlist control (381; 72.9%).
  - **Anchor (Table 1 (p. 56), `table`, `parsed/tables/table_2.json`):**
    > Federal | 154 | 36.9
  - **Anchor (Figure 1 PRISMA Diagram (p. 54), `text`, `parsed/paper.md`):**
    > Reports assessed for eligibility
    > (n = 165)
    > Reports excluded
    > (n = 114)
  - **Anchor (Discussion (p. 30), `text`, `parsed/paper.md`):**
    > our reported effect size of 0.30 translates to an improvement index of a 12.5 percentile increase
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified all six discrepancies: control group 381/424 = 89.86% (not 72.9%), PRISMA citation search 165 - 114 = 51 (vs 42 added; though 9 duplicates could explain the gap, the PRISMA box does not report them), Table 1 Federal funding 154/424 = 36.32% (not 36.9%; funding % sums to 100.6%), child-reported outcomes 1,185/2,049 = 57.83% (not 53.5%), achievement N=42 is 16.28% of 258 and 9.91% of 424 (not 14.8%), and WWC II for g = 0.30 is 11.79 pp (not 12.5 pp).
  - **Anchor (Discussion (p. 30), `text`, `parsed/paper.md`):**
    > our reported effect size of 0.30 translates to an improvement index of a 12.5 percentile increase


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
