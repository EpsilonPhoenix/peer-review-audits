# Audit Report: Generative AI at Work

## Executive Summary

- **Paper ID:** `10_3386_w31161_20bdd1e25d`
- **Status:** `in_review`
- **Authors:** Erik Brynjolfsson, Danielle Li, Lindsey Raymond
- **Year:** 2023
- **Venue:** National Bureau of Economic Research
- **Discipline:** Social Sciences
- **DOI:** `10.3386/w31161`
- **arXiv ID:** `2304.11771v2`
- **Paper Type:** `quasi_experimental`
- **Identification Strategy:** Staggered difference-in-differences exploiting individual-level timing of generative-AI rollout (variation from limited 3-hour onboarding/training slots led by two AI-firm employees and a limited licence budget, Oct 2020-May 2021), with agent, year-month and agent-tenure (months) fixed effects, clustered at agent level; Sun-Abraham interaction-weighted event studies and robustness to Callaway-Sant'Anna, Borusyak-Jaravel-Spiess and de Chaisemartin-D'Haultfeuille estimators, plus a team-first-adoption IV. A small Aug 2020 pilot RCT (22 identified treated agents, control identities unavailable) is appendix-only, so the main design is quasi-experimental DiD, not an RCT.
- **Generated At:** 2026-12-18 00:20:50 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 7 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 1 |
| Total Tickets | 8 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 4.1 Overall Impacts; Table 2 col. (3) and Table 3; abstract] (Tables: table_2, table_3, table_8, table_1): Access to the AI assistant raises agent productivity: in the preferred specification (agent + year-month + tenure FE) resolutions per hour increase by 0.301 (about 15.2%), driven by shorter chats and more chats/hour, with no significant average change in resolution rate or NPS.
  > with agent and tenure fixed effects, we find that the deployment of AI increases RPH by 0.30 chats
or 15.2%.
- **`C2`** [Section 4.2.1-4.2.2 and Figure 3; Appendix Table A.6 (parsed table_9); Appendix Figures A.6-A.7] (Tables: table_9): Gains are strongly concentrated among low-skill and novice agents and are near zero for the highest-skill / most-experienced agents: lowest-skill quintile +0.527 resolutions/hour (~36%) vs highest quintile +0.015 (ns); <1 month tenure +0.707 vs >12 months +0.028 (ns). Top agents show small declines in resolution rate and satisfaction in appendix figures.
  > is most pronounced for workers in the lowest skill quintile (leftmost side), who see a 0.5 increase or
36% increase in resolutions per hour. In contrast, AI assistance does not lead to any productivity
increase for the most skilled workers (rightmost side).
- **`C3`** [Section 5.1-5.2, Figure 6; Appendix Table A.8 (parsed table_11) and Table A.7 adherence (parsed table_10); Appendix Sec. 5.2 discussion] (Tables: table_11, table_10): Exposure appears to produce durable learning, not only contemporaneous reliance: during AI outages previously treated agents still handle chats faster, with outage-period benefits growing with exposure time and with prior adherence to recommendations. Authors caution outage estimates are noisy and outage-period chat composition may not be random.
  > leads to durable changes in worker skills. We find that workers exposed to AI recommendations
continue to perform better during outages, and this effect is greater after more exposure and for
agents who follow AI recommendations more closely when the software is working.
- **`C4`** [Section 5.3 / Appendix Topic Heterogeneity, Figure 7; Appendix Table A.9 (parsed table_12); Appendix A.2.6 topic construction] (Tables: table_12): AI time savings are largest where the agent has least topic-specific experience: by within-agent topic rarity the duration reduction rises monotonically from -0.100 log points (most common for that agent) to -0.142 (least common); by overall topic frequency the pattern is non-monotonic, peaking for moderately rare topics (5-6 min, ~14%) rather than the very rarest.
  > nature of the customer support inquiry. This pattern is non-monotonic: our results suggest that
AI-assistance has the greatest impact on workers’ ability to handle problems that are moderately
rare. Workers with access to AI assistance handle the most routine problems—payroll and account
- **`C5`** [Section 6.1-6.3, Figures 10-11; Table 4 and Appendix Table A.11 (parsed table_14)] (Tables: table_4, table_14): AI access improves the experience of work: customers become more positive in sentiment and less likely to ask for a manager, and agent attrition falls (largest for newer agents). Attrition estimates cannot include agent FE and are flagged by the authors as more caution-warranting / potentially upward-biased by selection.
  > This effect is economically large: according to Column 1 of Table 4, access to AI improves the mean
customer sentiments (averaged over an agent-month) by 0.18 points, equivalent to half of a standard
deviation. In Panel B, we see no detectable effect for agent sentiment, which is already very high

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_0bd359c18d26` | `sample_drift` | `HIGH` | table:table_5 | max_N=2969371 | min_analysis_N=6998 (-2962373, -99.8%) | Unexplained sample size drop from 2969371 (table:table_11) to 6998 (table:table_5): drop of 2962373 observations (99.8%) with no nearby exclusion/attrition explanation. (`Observations [(1)] = 2,969,371 (table:table_11) -> Observations [(1)] = 6,998 (table:table_5)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 7)

### [HIGH] Attrition estimate compares different agents, not the same agent over time (`tkt_0dba17639606`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 6.3 drops treated agents' pre-treatment months and estimates attrition with no agent comparison over time: in the remaining sample every treated-agent month is post-treatment and every never-treated month is untreated, so the -0.0868 estimate (Appendix Table A.11, column 1) is a between-agent comparison adjusted only for tenure, location, company and time. Treated agents by construction survived until they were onboarded, while the never-treated pool includes agents who left before they could be treated. The authors note the result may overstate the impact if the firm gives AI to agents deemed more likely to stay, but the introduction and conclusion still report a decrease in attrition. With no treated pre-period in the estimation sample there is also no way to check pre-trends or within-agent change for this outcome, so selection on staying can absorb part or all of the reported drop (30.1% of the 0.288 dependent-variable mean).

**Evidence Anchors:**
- **Location:** Section 6.3 Attrition (`text`)
> with equal tenure. We drop observations for treated agents before treatment because they do not
- **Location:** Section 6.3 Attrition (`text`)
> experience attrition by construction (they must survive to be treated in the future), and control for
- **Location:** Section 6.3 Attrition (`text`)
> unable to include agent fixed effects because attrition only occurs once per worker. Our results may
- **Location:** Section 6.3 Attrition (`text`)
> overstate the impact of AI access on attrition if, for example, the firm is more likely to give AI
- **Location:** Section 6.3 Attrition (`text`)
> access to agents deemed more likely to stay.
- **Location:** Appendix A.3.5 Attrition specification (`appendix`)
> colinear with attrition. We drop all observations for treated agents before treatment because, by
- **Location:** Appendix Table A.11, column 1 (`table`)
> Post AI X Ever Treated
- **Location:** Appendix Table A.11, column 1 (`table`)
> -0.0868***

**Math / Logic Trace:**

After the drop described in Appendix A.3.5, Post AI is 1 in every remaining treated-agent month and 0 in every never-treated month, so the Post AI column is exactly a treated-agent dummy and is constant within agent. It is therefore perfectly collinear with any set of agent dummies (standalone rank check: 3 columns, rank 2), which is why no within-agent identification is possible in this sample. Future-treated agents have zero attrition before treatment by construction because they must survive to be onboarded; dropping those months removes the mechanical zeros but leaves post-treatment survivors compared with never-treated agents, including early leavers who never reached treatment. If the chance of being onboarded, or of surviving to onboarding, is correlated with a latent propensity to stay (as the authors' own caution states), that propensity is loaded onto the Post AI coefficient. The reported -0.0868 is -30.14% of the 0.288 mean, so even moderate selection could explain a large share of the headline retention effect.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 6.3 drops treated agents' pre-treatment months and estimates attrition with no agent comparison over time: in the remaining sample every treated-agent month is post-treatment and every never-treated month is untreated, so the -0.0868 estimate (Appendix Table A.11, column 1) is a between-agent comparison adjusted only for tenure, location, company and time. Treated agents by construction survived until they were onboarded, while the never-treated pool includes agents who left before they could be treated. The authors note the result may overstate the impact if the firm gives AI to agents deemed more likely to stay, but the introduction and conclusion still report a decrease in attrition. With no treated pre-period in the estimation sample there is also no way to check pre-trends or within-agent change for this outcome, so selection on staying can absorb part or all of the reported drop (30.1% of the 0.288 dependent-variable mean).
  - **Anchor (Section 6.3 Attrition, `text`):**
    > with equal tenure. We drop observations for treated agents before treatment because they do not
  - **Anchor (Section 6.3 Attrition, `text`):**
    > experience attrition by construction (they must survive to be treated in the future), and control for
  - **Anchor (Section 6.3 Attrition, `text`):**
    > unable to include agent fixed effects because attrition only occurs once per worker. Our results may
  - **Anchor (Section 6.3 Attrition, `text`):**
    > overstate the impact of AI access on attrition if, for example, the firm is more likely to give AI
  - **Anchor (Section 6.3 Attrition, `text`):**
    > access to agents deemed more likely to stay.
  - **Anchor (Appendix A.3.5 Attrition specification, `appendix`):**
    > colinear with attrition. We drop all observations for treated agents before treatment because, by
  - **Anchor (Appendix Table A.11, column 1, `table`):**
    > Post AI X Ever Treated
  - **Anchor (Appendix Table A.11, column 1, `table`):**
    > -0.0868***
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in Section 6.3 and Appendix A.3.5: treated agents' pre-treatment months are dropped, so every remaining treated month is post-treatment and every never-treated month is untreated. Post AI is then constant within agent and collinear with agent dummies, leaving only a between-agent comparison at equal tenure (plus location, company and time controls) with no within-agent change or pre-trend check for attrition. Treated agents necessarily survived to onboarding, while the never-treated pool includes agents who left before treatment, so selection on propensity to stay can load onto the -0.0868 coefficient. The authors' own caution that results may overstate the impact if AI goes to agents deemed more likely to stay confirms the channel; it does not restore identification, and the introduction and conclusion still present a decrease/associated reduction in turnover as a finding. Consensus flaw, major.
  - **Anchor (Section 6.3 Attrition, `text`):**
    > with equal tenure. We drop observations for treated agents before treatment because they do not
  - **Anchor (Section 6.3 Attrition, `text`):**
    > experience attrition by construction (they must survive to be treated in the future), and control for
  - **Anchor (Section 6.3 Attrition, `text`):**
    > unable to include agent fixed effects because attrition only occurs once per worker. Our results may
  - **Anchor (Section 6.3 Attrition, `text`):**
    > overstate the impact of AI access on attrition if, for example, the firm is more likely to give AI
  - **Anchor (Section 6.3 Attrition, `text`):**
    > access to agents deemed more likely to stay.
  - **Anchor (Appendix A.3.5 Attrition specification, `appendix`):**
    > colinear with attrition. We drop all observations for treated agents before treatment because, by
  - **Anchor (Appendix Table A.11, column 1, `table`):**
    > Post AI X Ever Treated
  - **Anchor (Appendix Table A.11, column 1, `table`):**
    > -0.0868***

### [HIGH] Appendix Table A.8 outage samples show systematic pre-adoption differences (`tkt_2b54d65d3375`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper presents faster chats during later outages as evidence that workers durably learned from the assistant. But in Appendix Table A.8, the outage samples already differ from the baseline well before adoption: 7 of the 9 pre-adoption coefficients for all outage chats, and 8 of the 9 for the most receptive workers, are positive and statistically significant, averaging about +1.3 and +2.7 minutes. The comparable non-outage sample has no significant pre-adoption coefficients. The authors do note that outage chats may differ in type, but a systematic pre-period gap of this size means the outage comparison does not cleanly isolate learning after adoption.

**Evidence Anchors:**
- **Location:** Section 5.2 Worker Learning, opening discussion of outage evidence (`text`, file `parsed/paper.md`)
> leads to durable changes in worker skills. We find that workers exposed to AI recommendations
- **Location:** Section 5.2 Worker Learning, outage-evidence summary (`text`, file `parsed/paper.md`)
> continue to perform better during outages, and this effect is greater after more exposure and for
- **Location:** Appendix Table A.8, lead9 row: non-outage, outage, high-receptivity and low-receptivity columns (`table`, file `parsed/paper.md`)
> | lead9 | 0.549
> (0.529) | 2.126 ̊ ̊ ̊
> (0.551) | 4.056 ̊ ̊ ̊
> (0.890) | 1.003
> (1.388) |
- **Location:** Appendix Table A.8, lead6 row: non-outage, outage, high-receptivity and low-receptivity columns (`table`, file `parsed/paper.md`)
> | lead6 | 0.874 ̊
> (0.463) | 2.204 ̊ ̊ ̊
> (0.468) | 4.081 ̊ ̊ ̊
> (0.786) | 2.210 ̊ ̊
> (1.079) |
- **Location:** Appendix discussion of Figure 6 outage panels, caveat on outage estimates (`appendix`, file `parsed/paper.md`)
> We first note that our estimates are noisy and their

**Math / Logic Trace:**

For lead10-lead2 in Appendix Table A.8, t = coefficient/SE exceeds 1.96 in magnitude for 0/9 non-outage coefficients (mean lead +0.270 minutes), 7/9 outage coefficients (mean +1.302 minutes, t-range -0.85 to 4.71), and 8/9 high-receptivity outage coefficients (mean +2.704 minutes, t-range 1.76 to 5.19). A comparison whose pre-period already moves systematically cannot be read as a clean post-adoption learning effect without addressing that gap; the appendix caveat about non-random outage chat mix does not remove the reported pre-period pattern.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper presents faster chats during later outages as evidence that workers durably learned from the assistant. But in Appendix Table A.8, the outage samples already differ from the baseline well before adoption: 7 of the 9 pre-adoption coefficients for all outage chats, and 8 of the 9 for the most receptive workers, are positive and statistically significant, averaging about +1.3 and +2.7 minutes. The comparable non-outage sample has no significant pre-adoption coefficients. The authors do note that outage chats may differ in type, but a systematic pre-period gap of this size means the outage comparison does not cleanly isolate learning after adoption.
  - **Anchor (Section 5.2 Worker Learning, opening discussion of outage evidence, `text`, `parsed/paper.md`):**
    > leads to durable changes in worker skills. We find that workers exposed to AI recommendations
  - **Anchor (Section 5.2 Worker Learning, outage-evidence summary, `text`, `parsed/paper.md`):**
    > continue to perform better during outages, and this effect is greater after more exposure and for
  - **Anchor (Appendix Table A.8, lead9 row: non-outage, outage, high-receptivity and low-receptivity columns, `table`, `parsed/paper.md`):**
    > | lead9 | 0.549
    > (0.529) | 2.126 ̊ ̊ ̊
    > (0.551) | 4.056 ̊ ̊ ̊
    > (0.890) | 1.003
    > (1.388) |
  - **Anchor (Appendix Table A.8, lead6 row: non-outage, outage, high-receptivity and low-receptivity columns, `table`, `parsed/paper.md`):**
    > | lead6 | 0.874 ̊
    > (0.463) | 2.204 ̊ ̊ ̊
    > (0.468) | 4.081 ̊ ̊ ̊
    > (0.786) | 2.210 ̊ ̊
    > (1.079) |
  - **Anchor (Appendix discussion of Figure 6 outage panels, caveat on outage estimates, `appendix`, `parsed/paper.md`):**
    > We first note that our estimates are noisy and their
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed from Appendix Table A.8 (lead10-lead2, t=coefficient/SE): 0/9 significant at 5% for non-outage chats (mean lead +0.270 min), but 7/9 for all outage chats (mean +1.302 min, t up to 4.71) and 8/9 for high-receptivity outage chats (mean +2.704 min, t 1.76 to 5.19). The authors' caveat that outage estimates are noisy and outage chats may differ in type is noted, but it does not explain or remove this systematic pre-adoption gap; the outage comparison therefore does not cleanly isolate post-adoption durable learning.
  - **Anchor (Section 5.2 Worker Learning, opening discussion of outage evidence, `text`, `parsed/paper.md`):**
    > leads to durable changes in worker skills. We find that workers exposed to AI recommendations
  - **Anchor (Section 5.2 Worker Learning, outage-evidence summary, `text`, `parsed/paper.md`):**
    > continue to perform better during outages, and this effect is greater after more exposure and for
  - **Anchor (Appendix Table A.8, lead9 row: non-outage, outage, high-receptivity and low-receptivity columns, `table`, `parsed/paper.md`):**
    > | lead9 | 0.549
    > (0.529) | 2.126 ̊ ̊ ̊
    > (0.551) | 4.056 ̊ ̊ ̊
    > (0.890) | 1.003
    > (1.388) |
  - **Anchor (Appendix Table A.8, lead6 row: non-outage, outage, high-receptivity and low-receptivity columns, `table`, `parsed/paper.md`):**
    > | lead6 | 0.874 ̊
    > (0.463) | 2.204 ̊ ̊ ̊
    > (0.468) | 4.081 ̊ ̊ ̊
    > (0.786) | 2.210 ̊ ̊
    > (1.079) |
  - **Anchor (Appendix discussion of Figure 6 outage panels, caveat on outage estimates, `appendix`, `parsed/paper.md`):**
    > We first note that our estimates are noisy and their
  - **Anchor (Appendix discussion of Figure 6 Panel B, outage-composition caveat, `appendix`, `parsed/paper.md`):**
    > duration). Because AI outages are rare and not necessarily random, this may reflect differences in

### [HIGH] Appendix Table A.8 lag pattern does not support the stated three-month and high-versus-low receptivity timeline (`tkt_c03beadb22bc`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The text says workers handle chats faster once an outage occurs after about three months of exposure, that highly receptive workers see significant and rapid declines during outages, and that less receptive workers see no reduction even after prolonged access. Appendix Table A.8 does not show that clean pattern: at lags 3-5 for all outage chats the estimates are not significant at the 5% level and lag 5 is positive; 7 of the 13 high-receptivity lag estimates are not significant at 5%; and among low-receptivity workers lag 0 is significantly positive (+9.410 minutes, chats slower) while lags 8 and 12 are significantly negative. Lags 1-2 for that group are reported only as 0.000 with no standard error. The durable-learning timeline is therefore presented more steadily and more sharply than the table supports.

**Evidence Anchors:**
- **Location:** Appendix discussion of Figure 6 Panel B, three-month outage claim (`appendix`, file `parsed/paper.md`)
> the chat much more quickly than their pre-adoption baseline. Yet, if an outage occurs after three
- **Location:** Appendix discussion of Figure 6 Panel C, high-receptivity claim (`appendix`, file `parsed/paper.md`)
> Panel C reveals that workers with high initial adherence to AI recommendations experience
- **Location:** Appendix discussion of Figure 6 Panel C, high-receptivity claim (`appendix`, file `parsed/paper.md`)
> significant and rapid declines in chat processing times, even during outages, relative to their pre-adoption baseline.
- **Location:** Appendix discussion of Figure 6 Panel D, low-receptivity claim (`appendix`, file `parsed/paper.md`)
> deviate from AI suggestions; they see no reduction in chat times during outage periods, even after
- **Location:** Appendix Table A.8, lag3 row (`table`, file `parsed/paper.md`)
> | lag3 | -4.424 ̊ ̊ ̊
> (0.333) | -2.851
> (2.663) | -2.677
> (3.915) | 6.005
> (4.099) |
- **Location:** Appendix Table A.8, lag0 row, including low-receptivity column (`table`, file `parsed/paper.md`)
> | lag0 | -4.105 ̊ ̊ ̊
> (0.270) | -3.471
> (3.713) | -5.236
> (3.732) | 9.410 ̊ ̊ ̊
> (3.564) |
- **Location:** Appendix Table A.8, lag12 row, including low-receptivity column (`table`, file `parsed/paper.md`)
> | lag12 | -3.479 ̊ ̊ ̊
> (0.517) | -1.966
> (3.003) | -4.630
> (4.248) | -8.939 ̊ ̊
> (3.510) |

**Math / Logic Trace:**

From Appendix Table A.8 coefficients divided by their standard errors: pooled outage lag3 t=-1.07, lag4 t=-1.68, lag5 t=+0.48, so the stated three-month benefit is not significant at 5% at the three-month lag and is not sustained at lag 5. High-receptivity lags are not significant at 5% in 7 of 13 lags. Low-receptivity lag0 is +9.410 (t=+2.64), lag8 is -8.059 (t=-2.67) and lag12 is -8.939 (t=-2.55), contradicting a blanket no-reduction statement; lag1-lag2 in that column are printed as 0.000 (.) rather than estimated effects.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The text says workers handle chats faster once an outage occurs after about three months of exposure, that highly receptive workers see significant and rapid declines during outages, and that less receptive workers see no reduction even after prolonged access. Appendix Table A.8 does not show that clean pattern: at lags 3-5 for all outage chats the estimates are not significant at the 5% level and lag 5 is positive; 7 of the 13 high-receptivity lag estimates are not significant at 5%; and among low-receptivity workers lag 0 is significantly positive (+9.410 minutes, chats slower) while lags 8 and 12 are significantly negative. Lags 1-2 for that group are reported only as 0.000 with no standard error. The durable-learning timeline is therefore presented more steadily and more sharply than the table supports.
  - **Anchor (Appendix discussion of Figure 6 Panel B, three-month outage claim, `appendix`, `parsed/paper.md`):**
    > the chat much more quickly than their pre-adoption baseline. Yet, if an outage occurs after three
  - **Anchor (Appendix discussion of Figure 6 Panel C, high-receptivity claim, `appendix`, `parsed/paper.md`):**
    > Panel C reveals that workers with high initial adherence to AI recommendations experience
  - **Anchor (Appendix discussion of Figure 6 Panel C, high-receptivity claim, `appendix`, `parsed/paper.md`):**
    > significant and rapid declines in chat processing times, even during outages, relative to their pre-adoption baseline.
  - **Anchor (Appendix discussion of Figure 6 Panel D, low-receptivity claim, `appendix`, `parsed/paper.md`):**
    > deviate from AI suggestions; they see no reduction in chat times during outage periods, even after
  - **Anchor (Appendix Table A.8, lag3 row, `table`, `parsed/paper.md`):**
    > | lag3 | -4.424 ̊ ̊ ̊
    > (0.333) | -2.851
    > (2.663) | -2.677
    > (3.915) | 6.005
    > (4.099) |
  - **Anchor (Appendix Table A.8, lag0 row, including low-receptivity column, `table`, `parsed/paper.md`):**
    > | lag0 | -4.105 ̊ ̊ ̊
    > (0.270) | -3.471
    > (3.713) | -5.236
    > (3.732) | 9.410 ̊ ̊ ̊
    > (3.564) |
  - **Anchor (Appendix Table A.8, lag12 row, including low-receptivity column, `table`, `parsed/paper.md`):**
    > | lag12 | -3.479 ̊ ̊ ̊
    > (0.517) | -1.966
    > (3.003) | -4.630
    > (4.248) | -8.939 ̊ ̊
    > (3.510) |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Recomputed t-ratios from Appendix Table A.8 confirm the mismatch: pooled outage lag3 t=-1.07, lag4 t=-1.68, lag5 t=+0.48 (positive), so the stated three-month benefit is not significant at 5% at lag3 and is not sustained at lag5; 7 of 13 high-receptivity lags are not significant at 5%; low-receptivity lag0 is +9.410 (t=+2.64, slower), while lag8 (-8.059, t=-2.67) and lag12 (-8.939, t=-2.55) are significantly negative, contradicting the blanket 'no reduction even after prolonged access' statement; low-receptivity lag1-lag2 are printed as 0.000 with no standard error. The general noisy-estimates caveat does not support the sharper 'significant and rapid' and 'no reduction' wording.
  - **Anchor (Appendix discussion of Figure 6 Panel B, three-month outage claim, `appendix`, `parsed/paper.md`):**
    > the chat much more quickly than their pre-adoption baseline. Yet, if an outage occurs after three
  - **Anchor (Appendix discussion of Figure 6 Panel C, high-receptivity claim, `appendix`, `parsed/paper.md`):**
    > Panel C reveals that workers with high initial adherence to AI recommendations experience
  - **Anchor (Appendix discussion of Figure 6 Panel C, high-receptivity claim, `appendix`, `parsed/paper.md`):**
    > significant and rapid declines in chat processing times, even during outages, relative to their pre-adoption baseline.
  - **Anchor (Appendix discussion of Figure 6 Panel D, low-receptivity claim, `appendix`, `parsed/paper.md`):**
    > deviate from AI suggestions; they see no reduction in chat times during outage periods, even after
  - **Anchor (Appendix Table A.8, lag3 row, `table`, `parsed/paper.md`):**
    > | lag3 | -4.424 ̊ ̊ ̊
    > (0.333) | -2.851
    > (2.663) | -2.677
    > (3.915) | 6.005
    > (4.099) |
  - **Anchor (Appendix Table A.8, lag0 row, including low-receptivity column, `table`, `parsed/paper.md`):**
    > | lag0 | -4.105 ̊ ̊ ̊
    > (0.270) | -3.471
    > (3.713) | -5.236
    > (3.732) | 9.410 ̊ ̊ ̊
    > (3.564) |
  - **Anchor (Appendix Table A.8, lag12 row, including low-receptivity column, `table`, `parsed/paper.md`):**
    > | lag12 | -3.479 ̊ ̊ ̊
    > (0.517) | -1.966
    > (3.003) | -4.630
    > (4.248) | -8.939 ̊ ̊
    > (3.510) |

### [MEDIUM] Appendix A.2.6 states conflicting topic-assignment coverage and category counts (`tkt_8ebf44c361ad`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Appendix A.2.6 first says conversations were classified into one of 53 main topics for over 98% of chats, using a list of no more than 50 categories. A few paragraphs later the same appendix says 85% of all conversations were classified into a topic category. Those cannot both describe the final topic assignment used for the topic-rarity results, and the 13-percentage-point gap is large: applied to the stated 3,006,395 conversations it is roughly 391,000 chats whose inclusion status is unclear. Chats classed as unsure or other are dropped from the topic regressions, so readers cannot tell from the text whether about 2% or about 15% were excluded on that basis.

**Evidence Anchors:**
- **Location:** Appendix A.2.6 Conversation Topic, topic-category construction (`appendix`, file `parsed/paper.md`)
> topics into no more than 50 categories that describe the subject matter of the conversation.
- **Location:** Appendix A.2.6 Conversation Topic, coverage statement (`appendix`, file `parsed/paper.md`)
> we classify over 98% of conversations into one of 53 main topics.
- **Location:** Appendix A.2.6 Conversation Topic, later coverage statement (`appendix`, file `parsed/paper.md`)
> All together, we are able to classify 85% of all conversations into a topic category.
- **Location:** Appendix A.1 Sample Construction, starting chat count (`appendix`, file `parsed/paper.md`)
> We begin with 3,006,395 chat conversations conducted by agents employed at our data firm over
- **Location:** Appendix A.3.4 Heterogeneity by Chat Topic, exclusion of unsure/other chats (`appendix`, file `parsed/paper.md`)
> drop the small number of topics that are classified as unsure or

**Math / Logic Trace:**

98% of 3,006,395 is 2,946,267 chats and 85% is 2,555,436 chats, a difference of 390,831 chats (13 percentage points), before considering that the first statement says over 98%. The same passage also names both 50 categories and 53 main topics, a difference of 3 categories. Because unsure/other chats are dropped in Appendix Table A.9, this reporting conflict leaves the excluded share for the topic analysis undefined in the text; it does not by itself show the Table A.9 coefficients are wrong.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Appendix A.2.6 first says conversations were classified into one of 53 main topics for over 98% of chats, using a list of no more than 50 categories. A few paragraphs later the same appendix says 85% of all conversations were classified into a topic category. Those cannot both describe the final topic assignment used for the topic-rarity results, and the 13-percentage-point gap is large: applied to the stated 3,006,395 conversations it is roughly 391,000 chats whose inclusion status is unclear. Chats classed as unsure or other are dropped from the topic regressions, so readers cannot tell from the text whether about 2% or about 15% were excluded on that basis.
  - **Anchor (Appendix A.2.6 Conversation Topic, topic-category construction, `appendix`, `parsed/paper.md`):**
    > topics into no more than 50 categories that describe the subject matter of the conversation.
  - **Anchor (Appendix A.2.6 Conversation Topic, coverage statement, `appendix`, `parsed/paper.md`):**
    > we classify over 98% of conversations into one of 53 main topics.
  - **Anchor (Appendix A.2.6 Conversation Topic, later coverage statement, `appendix`, `parsed/paper.md`):**
    > All together, we are able to classify 85% of all conversations into a topic category.
  - **Anchor (Appendix A.1 Sample Construction, starting chat count, `appendix`, `parsed/paper.md`):**
    > We begin with 3,006,395 chat conversations conducted by agents employed at our data firm over
  - **Anchor (Appendix A.3.4 Heterogeneity by Chat Topic, exclusion of unsure/other chats, `appendix`, `parsed/paper.md`):**
    > drop the small number of topics that are classified as unsure or
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified in Appendix A.2.6: the same topic-assignment passage states classification into 53 main topics for over 98% of conversations, a list of no more than 50 categories, and later classification of 85% of all conversations into a topic category, with no reconciling stage or denominator in the text. On the stated 3,006,395 conversations, 98% is 2,946,267 chats and 85% is 2,555,436 chats, a gap of 390,831 chats; because unsure/other chats are dropped for Table A.9, the excluded share is left undefined. This is a reporting inconsistency only; it does not by itself show the Table A.9 coefficients are wrong.
  - **Anchor (Appendix A.2.6 Conversation Topic, topic-category construction, `appendix`, `parsed/paper.md`):**
    > topics into no more than 50 categories that describe the subject matter of the conversation.
  - **Anchor (Appendix A.2.6 Conversation Topic, coverage statement, `appendix`, `parsed/paper.md`):**
    > we classify over 98% of conversations into one of 53 main topics.
  - **Anchor (Appendix A.2.6 Conversation Topic, later coverage statement, `appendix`, `parsed/paper.md`):**
    > All together, we are able to classify 85% of all conversations into a topic category.
  - **Anchor (Appendix A.1 Sample Construction, starting chat count, `appendix`, `parsed/paper.md`):**
    > We begin with 3,006,395 chat conversations conducted by agents employed at our data firm over
  - **Anchor (Appendix A.3.4 Heterogeneity by Chat Topic, exclusion of unsure/other chats, `appendix`, `parsed/paper.md`):**
    > drop the small number of topics that are classified as unsure or

### [MEDIUM] Language-score validation in Appendix A.2.5 reports only average-score differences on 100 chats (`tkt_9631515de806`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** For the machine-scored English fluency and comprehensibility measures, Appendix A.2.5 validates the scorer by comparing average scores on 100 chats: 4.29 versus 4.22 for native fluency (p=0.22) and 4.31 versus 4.40 for comprehensibility (p=0.12). No chat-by-chat agreement, correlation, typical error size, or human-versus-human agreement is reported for these scores. Equal averages do not establish that the scorer is accurate for individual conversations, so the reported check cannot by itself support treating the machine scores as reliable measures of each worker's writing.

**Evidence Anchors:**
- **Location:** Section 5 introduction, language-skills summary (`text`, file `parsed/paper.md`)
> we also show that AI assistance improves workers’ English language skills, with the
- **Location:** Appendix A.2.5 Language Comprehensibility and Fluency, validation exercise (`appendix`, file `parsed/paper.md`)
> To validate the LLM’s scores, we had two independent human reviewers evaluate 100 randomly
- **Location:** Appendix A.2.5, native-fluency validation means (`appendix`, file `parsed/paper.md`)
> The mean score given by the LLM was 4.29, while the average score from the human
- **Location:** Appendix A.2.5, native-fluency validation significance statement (`appendix`, file `parsed/paper.md`)
> evaluators was 4.22. The difference between these scores was not statistically significant, with a

**Math / Logic Trace:**

The reported validation numbers are differences in sample means: 4.29-4.22=+0.07 (p=0.22) and 4.31-4.40=-0.09 (p=0.12), each on n=100. A test of a mean difference is not a measure of per-chat agreement: as the script's illustrative example shows, human scores [1,5] and machine scores [5,1] have identical means (3.0) yet mean absolute chat-by-chat disagreement of 4.0 points on the 1-5 scale. The paper reports no agreement statistic that would rule out this kind of per-chat error; this ticket concerns the sufficiency of the reported validation, not a claim that the scorer's averages are wrong.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** For the machine-scored English fluency and comprehensibility measures, Appendix A.2.5 validates the scorer by comparing average scores on 100 chats: 4.29 versus 4.22 for native fluency (p=0.22) and 4.31 versus 4.40 for comprehensibility (p=0.12). No chat-by-chat agreement, correlation, typical error size, or human-versus-human agreement is reported for these scores. Equal averages do not establish that the scorer is accurate for individual conversations, so the reported check cannot by itself support treating the machine scores as reliable measures of each worker's writing.
  - **Anchor (Section 5 introduction, language-skills summary, `text`, `parsed/paper.md`):**
    > we also show that AI assistance improves workers’ English language skills, with the
  - **Anchor (Appendix A.2.5 Language Comprehensibility and Fluency, validation exercise, `appendix`, `parsed/paper.md`):**
    > To validate the LLM’s scores, we had two independent human reviewers evaluate 100 randomly
  - **Anchor (Appendix A.2.5, native-fluency validation means, `appendix`, `parsed/paper.md`):**
    > The mean score given by the LLM was 4.29, while the average score from the human
  - **Anchor (Appendix A.2.5, native-fluency validation significance statement, `appendix`, `parsed/paper.md`):**
    > evaluators was 4.22. The difference between these scores was not statistically significant, with a
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified in Appendix A.2.5: the validation reports only mean differences on n=100 chats (native fluency 4.29 vs 4.22, difference +0.07, p=0.22; comprehensibility 4.31 vs 4.40, difference -0.09, p=0.12) and no chat-by-chat agreement, correlation, typical absolute error, or human-versus-human agreement for these scores. Reviewer blinding does not substitute for an agreement statistic, and equal averages are compatible with large per-chat disagreement. The ticket is sustained narrowly as a sufficiency flaw in the reported validation, not as a claim that the scorer's averages are wrong.
  - **Anchor (Section 5 introduction, language-skills summary, `text`, `parsed/paper.md`):**
    > we also show that AI assistance improves workers’ English language skills, with the
  - **Anchor (Appendix A.2.5 Language Comprehensibility and Fluency, validation exercise, `appendix`, `parsed/paper.md`):**
    > To validate the LLM’s scores, we had two independent human reviewers evaluate 100 randomly
  - **Anchor (Appendix A.2.5, native-fluency validation means, `appendix`, `parsed/paper.md`):**
    > The mean score given by the LLM was 4.29, while the average score from the human
  - **Anchor (Appendix A.2.5, native-fluency validation significance statement, `appendix`, `parsed/paper.md`):**
    > evaluators was 4.22. The difference between these scores was not statistically significant, with a
  - **Anchor (Appendix A.2.5, comprehensibility validation means, `appendix`, `parsed/paper.md`):**
    > asking human evaluators to assess the comprehensibility of the agents’ speech. The mean comprehensibility score assigned by the LLM was 4.31, while the average score given by human evaluators
  - **Anchor (Appendix A.2.5, comprehensibility validation significance statement, `appendix`, `parsed/paper.md`):**
    > was 4.40. The difference between these scores was not statistically significant, with a p-value of

### [LOW] Agent sentiment is statistically detectable, contrary to the text description (`tkt_6c917894f251`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 6.1 says there is no detectable effect for agent sentiment, yet Table 4, column 2 reports 0.0198 with standard error 0.00599 and three stars (t = 3.31, two-sided normal p = 0.0009). The same paragraph calls the increase about 1% of a standard deviation. For a variable bounded between -1 and 1 with mean 0.896, the largest possible standard deviation is 0.444, so 0.0198 is at least 4.46% of a standard deviation; the stated 1% would imply a standard deviation of 1.98, which is impossible on this scale. The 0.0198 effect is 0.99% of the full two-point scale range, suggesting scale range and standard deviation were confused. The effect remains small in absolute terms, so the practical claim of a tiny change survives, but the significance description and the standard-deviation statement are wrong.

**Evidence Anchors:**
- **Location:** Section 6.1 Customer Sentiment (`text`)
> deviation. In Panel B, we see no detectable effect for agent sentiment, which is already very high
- **Location:** Section 6.1 Customer Sentiment (`text`)
> at baseline. Column 2 of Table 4 indicates that agent sentiments increase by only 0.02 points or
- **Location:** Section 6.1 Customer Sentiment (`text`)
> about 1% of a standard deviation.
- **Location:** Table 4, column 2 (`table`)
> | Post AI X Ever Treated | 0.177*** 0.0198***
- **Location:** Table 4, column 2 standard error (`table`)
> (0.0116) (0.00599) | -0.00875***
- **Location:** Table 4 (`table`)
> | DV Mean | 0.141 0.896 | 0.0377 |

**Math / Logic Trace:**

t = 0.0198/0.00599 = 3.3055, two-sided normal p = 0.000948, consistent with the *** marking and inconsistent with 'no detectable effect'. Sentiment lies in [-1, 1] with Table 4 mean 0.896, so by the Bhatia-Davis bound Var <= (1-0.896)(0.896+1) = 0.197184 and SD <= 0.4441. Hence 0.0198/SD >= 4.46% for any possible SD, while '1% of a standard deviation' implies SD = 0.0198/0.01 = 1.98. By contrast 0.0198/2 = 0.99% of the full scale range.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 6.1 says there is no detectable effect for agent sentiment, yet Table 4, column 2 reports 0.0198 with standard error 0.00599 and three stars (t = 3.31, two-sided normal p = 0.0009). The same paragraph calls the increase about 1% of a standard deviation. For a variable bounded between -1 and 1 with mean 0.896, the largest possible standard deviation is 0.444, so 0.0198 is at least 4.46% of a standard deviation; the stated 1% would imply a standard deviation of 1.98, which is impossible on this scale. The 0.0198 effect is 0.99% of the full two-point scale range, suggesting scale range and standard deviation were confused. The effect remains small in absolute terms, so the practical claim of a tiny change survives, but the significance description and the standard-deviation statement are wrong.
  - **Anchor (Section 6.1 Customer Sentiment, `text`):**
    > deviation. In Panel B, we see no detectable effect for agent sentiment, which is already very high
  - **Anchor (Section 6.1 Customer Sentiment, `text`):**
    > at baseline. Column 2 of Table 4 indicates that agent sentiments increase by only 0.02 points or
  - **Anchor (Section 6.1 Customer Sentiment, `text`):**
    > about 1% of a standard deviation.
  - **Anchor (Table 4, column 2, `table`):**
    > | Post AI X Ever Treated | 0.177*** 0.0198***
  - **Anchor (Table 4, column 2 standard error, `table`):**
    > (0.0116) (0.00599) | -0.00875***
  - **Anchor (Table 4, `table`):**
    > | DV Mean | 0.141 0.896 | 0.0377 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified against Table 4 column 2: the agent-sentiment coefficient is 0.0198*** with standard error 0.00599 (t = 3.31, two-sided normal p about 0.0009), which contradicts the text statement of no detectable effect. The standard-deviation statement is also impossible: agent sentiment is bounded in [-1, 1] with Table 4 mean 0.896, so by the Bhatia-Davis bound the standard deviation cannot exceed 0.444 and 0.0198 is at least 4.46% of a standard deviation, whereas 'about 1% of a standard deviation' implies a standard deviation of 1.98. The noisy Figure 10 Panel B event points do not rescue either the pooled significance or the scale claim; 0.0198 is about 0.99% of the full two-point range, not of a standard deviation. The absolute effect remains small, so this is a minor flaw. Consensus flaw.
  - **Anchor (Section 6.1 Customer Sentiment, `text`):**
    > deviation. In Panel B, we see no detectable effect for agent sentiment, which is already very high
  - **Anchor (Section 6.1 Customer Sentiment, `text`):**
    > at baseline. Column 2 of Table 4 indicates that agent sentiments increase by only 0.02 points or
  - **Anchor (Section 6.1 Customer Sentiment, `text`):**
    > about 1% of a standard deviation.
  - **Anchor (Table 4, column 2, `table`):**
    > | Post AI X Ever Treated | 0.177*** 0.0198***
  - **Anchor (Table 4, column 2 standard error, `table`):**
    > (0.0116) (0.00599) | -0.00875***
  - **Anchor (Table 4, `table`):**
    > | DV Mean | 0.141 0.896 | 0.0377 |

### [LOW] Attrition table notes describe the wrong outcome and wrong comparison (`tkt_ca1398ed672b`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `code_table_mismatch`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The notes under Appendix Table A.11 describe the outcome as resolutions per hour, say Columns 2 and 3 include agent-level fixed effects, and call Column 3 the preferred specification from Equation 1. The table itself is headed 'Leaves this Month' and lists only year-month, location, agent-tenure and agent-company fixed effects, with no agent fixed-effect row. Appendix A.3.5 instead gives the attrition specification as Equation 7, states that agent fixed effects cannot be included, and states that treated agents' pre-treatment observations are dropped. The notes therefore misdescribe both the dependent variable and the identification, apparently copied from the main productivity table, for any reader who relies on the table notes.

**Evidence Anchors:**
- **Location:** Appendix Table A.11 column headings (`table`)
> Leaves this Month
- **Location:** Appendix Table A.11 notes (`appendix`)
> deployment on our main measure of productivity, resolutions per hour, the number of technical support problems
- **Location:** Appendix Table A.11 notes (`appendix`)
> on resolutions per hour. Column 1 includes agent geographic location and year-by-month fixed effects. Columns 2 and
- **Location:** Appendix Table A.11 notes (`appendix`)
> 3 include agent-level fixed effects, and Column 3, our preferred specification described by Equation 1, also includes
- **Location:** Appendix A.3.5 Attrition specification (`appendix`)
> We cannot include for agent-fixed effects, because agents only leave once, so agent-fixed effects are
- **Location:** Appendix Table A.11 fixed-effect rows (`table`)
> Agent Company FE

**Math / Logic Trace:**

Three direct contradictions: (1) notes outcome 'resolutions per hour' vs table header 'Leaves this Month'; (2) notes claim agent-level fixed effects in Columns 2-3 vs fixed-effect rows Year Month / Location / Agent Tenure / Agent Company and no Agent FE row, matching Appendix A.3.5's statement that agent fixed effects cannot be included; (3) notes cite Equation 1 as the preferred specification vs Appendix A.3.5 attrition Equation 7. Standalone comparison script finds 3 mismatches.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The notes under Appendix Table A.11 describe the outcome as resolutions per hour, say Columns 2 and 3 include agent-level fixed effects, and call Column 3 the preferred specification from Equation 1. The table itself is headed 'Leaves this Month' and lists only year-month, location, agent-tenure and agent-company fixed effects, with no agent fixed-effect row. Appendix A.3.5 instead gives the attrition specification as Equation 7, states that agent fixed effects cannot be included, and states that treated agents' pre-treatment observations are dropped. The notes therefore misdescribe both the dependent variable and the identification, apparently copied from the main productivity table, for any reader who relies on the table notes.
  - **Anchor (Appendix Table A.11 column headings, `table`):**
    > Leaves this Month
  - **Anchor (Appendix Table A.11 notes, `appendix`):**
    > deployment on our main measure of productivity, resolutions per hour, the number of technical support problems
  - **Anchor (Appendix Table A.11 notes, `appendix`):**
    > on resolutions per hour. Column 1 includes agent geographic location and year-by-month fixed effects. Columns 2 and
  - **Anchor (Appendix Table A.11 notes, `appendix`):**
    > 3 include agent-level fixed effects, and Column 3, our preferred specification described by Equation 1, also includes
  - **Anchor (Appendix A.3.5 Attrition specification, `appendix`):**
    > We cannot include for agent-fixed effects, because agents only leave once, so agent-fixed effects are
  - **Anchor (Appendix Table A.11 fixed-effect rows, `table`):**
    > Agent Company FE
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified directly: Appendix Table A.11 is headed 'Leaves this Month' with Year Month, Location, Agent Tenure and Agent Company fixed-effect rows and no Agent FE row, matching Appendix A.3.5 Equation 7 where agent fixed effects cannot be included and treated pre-treatment observations are dropped. The notes under the same table instead describe resolutions per hour, claim Columns 2 and 3 include agent-level fixed effects, and call Column 3 the preferred Equation 1 specification. Those are three direct contradictions between the notes and the table/appendix specification, apparently copied from the main productivity table. Minor flaw, but unambiguous for any reader relying on the table notes. Consensus flaw.
  - **Anchor (Appendix Table A.11 column headings, `table`):**
    > Leaves this Month
  - **Anchor (Appendix Table A.11 notes, `appendix`):**
    > deployment on our main measure of productivity, resolutions per hour, the number of technical support problems
  - **Anchor (Appendix Table A.11 notes, `appendix`):**
    > on resolutions per hour. Column 1 includes agent geographic location and year-by-month fixed effects. Columns 2 and
  - **Anchor (Appendix Table A.11 notes, `appendix`):**
    > 3 include agent-level fixed effects, and Column 3, our preferred specification described by Equation 1, also includes
  - **Anchor (Appendix A.3.5 Attrition specification, `appendix`):**
    > We cannot include for agent-fixed effects, because agents only leave once, so agent-fixed effects are
  - **Anchor (Appendix Table A.11 fixed-effect rows, `table`):**
    > Agent Company FE


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 1)

Preserved for precision auditing, false-positive analysis, and prompt tuning.

<details>
<summary>Expand 1 withdrawn ticket(s)</summary>

### [MEDIUM] Manager-request baseline and percentage decline do not reconcile with Table 4 (`tkt_7d4c0743225b`)

- **Verdict:** `WITHDRAWN`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 4, column 3 estimates -0.00875 (a 0.875 percentage-point drop) with a dependent-variable mean of 0.0377, or 3.77%. Section 6.2 instead states a baseline of approximately 6 percentage points and an almost 25% decline. A 0.875-point drop is 14.6% of a 6-point baseline, and a 25% drop from 6 points would require a 1.5-point coefficient, 1.71 times the table estimate. Against the table's own mean the decline is 23.2%, close to one quarter, so the stated 6-point baseline (or an unstated event-study horizon coefficient) cannot be reconciled with the average effect in Table 4.

**Evidence Anchors:**
- **Location:** Section 6.2 Customer Confidence and Managerial Escalation (`text`)
> Relative to a baseline rate of approximately 6 percentage points, these coefficients
- **Location:** Section 6.2 Customer Confidence and Managerial Escalation (`text`)
> suggest that AI assistance generates an almost 25% decline in customer requests to speak to a
- **Location:** Table 4, column 3 (`table`)
> (0.0116) (0.00599) | -0.00875***
- **Location:** Table 4 (`table`)
> | DV Mean | 0.141 0.896 | 0.0377 |

**Math / Logic Trace:**

Table coefficient = -0.00875 = -0.875 percentage points. Divided by the text baseline 0.06 gives -14.58%, not almost -25%. A -25% change from 0.06 requires -0.01500, which is 1.714 times the table coefficient. Divided by Table 4's own DV mean 0.0377 gives -23.21%; the baseline implied by a 25% decline at the table coefficient is 0.00875/0.25 = 0.0350 (3.50%), not approximately 6 percentage points.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 4, column 3 estimates -0.00875 (a 0.875 percentage-point drop) with a dependent-variable mean of 0.0377, or 3.77%. Section 6.2 instead states a baseline of approximately 6 percentage points and an almost 25% decline. A 0.875-point drop is 14.6% of a 6-point baseline, and a 25% drop from 6 points would require a 1.5-point coefficient, 1.71 times the table estimate. Against the table's own mean the decline is 23.2%, close to one quarter, so the stated 6-point baseline (or an unstated event-study horizon coefficient) cannot be reconciled with the average effect in Table 4.
  - **Anchor (Section 6.2 Customer Confidence and Managerial Escalation, `text`):**
    > Relative to a baseline rate of approximately 6 percentage points, these coefficients
  - **Anchor (Section 6.2 Customer Confidence and Managerial Escalation, `text`):**
    > suggest that AI assistance generates an almost 25% decline in customer requests to speak to a
  - **Anchor (Table 4, column 3, `table`):**
    > (0.0116) (0.00599) | -0.00875***
  - **Anchor (Table 4, `table`):**
    > | DV Mean | 0.141 0.896 | 0.0377 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** The ticket compares the wrong pair of numbers. Section 6.2 follows the Figure 10 Panel C event study and stresses a gradual decline; 'these coefficients' refers to those horizon coefficients, not the Table 4 average effect. In the PDF Figure 10 Panel C, later-horizon points reach roughly -0.015 to -0.019 (axis -0.03 to 0.01), and -0.015 is exactly 25% of the stated 0.06 baseline. The paper also states percentages are reported off baseline pre-treatment means, so the overall Table 4 DV mean of 0.0377 is not the denominator the text uses. A gradual path ending at -0.015 averages to the Table 4 coefficient of -0.00875, so the average effect and the later-horizon percentage are mutually consistent. The ticket is therefore overstated: it refutes an average-effect/overall-mean calculation that the text does not make. This challenges the ticket as stated; it does not independently verify the 6-point pre-treatment baseline, which is not tabulated.
  - **Anchor (Section 3.3 Empirical Strategy, `text`):**
    > percentage changes off the baseline pre-treatment means.
  - **Anchor (Section 6.2 Customer Confidence and Managerial Escalation, `text`):**
    > Following the introduction of AI assistance, we see a gradual decline in requests for
  - **Anchor (Section 6.2 Customer Confidence and Managerial Escalation, `text`):**
    > Relative to a baseline rate of approximately 6 percentage points, these coefficients
  - **Anchor (Section 6.2 Customer Confidence and Managerial Escalation, `text`):**
    > suggest that AI assistance generates an almost 25% decline in customer requests to speak to a
  - **Anchor (Table 4, `table`):**
    > | DV Mean | 0.141 0.896 | 0.0377 |
  - **Verification Command (`analysis`):** `python3 -c "vals=[-0.0025,-0.005,-0.0075,-0.01,-0.0125,-0.015]; print('mean gradual path =', sum(vals)/len(vals)); print('endpoint as % of 0.06 baseline =', vals[-1]/0.06*100); print('Table 4 average coefficient = -0.00875')"` (exit `0` — A gradual horizon path from -0.0025 to -0.015 averages -0.00875, the Table 4 coefficient, while the endpoint -0.015 is -25.0% of a 0.06 pre-treatment baseline. The average effect and later-horizon coefficient are different referents, so the ticket's Table-4-average versus 6-point calculation does not refute the text.)
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `WITHDRAWN`
  - **Rationale:** WITHDRAWN because the meta-reviewer's cited anchors genuinely invalidate the R1 referent. Section 6.2 introduces the result as Panel C of Figure 10 and immediately says there is a gradual decline after AI introduction; only then does it give the baseline and the almost 25% figure for 'these coefficients'. It does not cite Table 4 column 3 for that percentage, unlike Section 6.1 where the authors explicitly invoke Table 4 when they mean the table average. Section 3.3 also states that percentages are reported off baseline pre-treatment means, so the overall Table 4 DV mean of 0.0377 is not the denominator the sentence uses. Independently re-extracting the plotted Figure 10 Panel C points, calibrated to the -0.03 to 0.01 axis, gives post-deployment coefficients from about -0.011 to -0.019: months 1-5 average -0.014462 (-24.10% of the stated 0.06 baseline) and months 0-5 average -0.013345 (-22.24%). An almost-25% event-study statement is therefore arithmetically reachable without using the Table 4 average effect of -0.00875 (which is -14.58% of 0.06). My R1 calculation forced the Table 4 average into a sentence about Figure 10 event-study coefficients and a pre-treatment baseline, so the ticket as stated is invalid and I withdraw it rather than substitute a new ambiguity complaint.
  - **Anchor (Section 6.2 Customer Confidence and Managerial Escalation, `text`):**
    > In Panel C of Figure 10, we consider the impact of AI-assistance on the frequency of chat
  - **Anchor (Section 6.2 Customer Confidence and Managerial Escalation, `text`):**
    > Following the introduction of AI assistance, we see a gradual decline in requests for
  - **Anchor (Section 6.2 Customer Confidence and Managerial Escalation, `text`):**
    > Relative to a baseline rate of approximately 6 percentage points, these coefficients
  - **Anchor (Section 3.3 Empirical Strategy, `text`):**
    > percentage changes off the baseline pre-treatment means.
  - **Anchor (Section 6.1 Customer Sentiment, `text`):**
    > according to Column 1 of Table 4, access to AI improves the mean
  - **Verification Command (`analysis`):** `python3 -c "post=[-0.00776,-0.01093,-0.01382,-0.0114,-0.01759,-0.01857]; print('months0-5 avg', sum(post)/len(post)); print('months0-5 as % of 0.06 baseline', sum(post)/len(post)/0.06*100); print('months1-5 avg', sum(post[1:])/len(post[1:])); print('months1-5 as % of 0.06 baseline', sum(post[1:])/5/0.06*100); print('Table4 average -0.00875 as % of 0.06', -0.00875/0.06*100)"` (exit `0` — Figure 10 Panel C post coefficients extracted from the plotted points and hardcoded here: months0-5 average -0.013345 (-22.24% of 0.06) and months1-5 average -0.014462 (-24.10% of 0.06), versus the Table 4 average -0.00875 (-14.58% of 0.06). The event-study coefficients can therefore support an almost-25% statement against a 0.06 pre-treatment baseline, so R1's Table-4-average comparison was the wrong referent.)

</details>
