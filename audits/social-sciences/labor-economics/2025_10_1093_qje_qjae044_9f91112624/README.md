# Audit Report: Generative AI at Work

## Executive Summary

- **Paper ID:** `10_1093_qje_qjae044_9f91112624`
- **Status:** `in_review`
- **Authors:** Erik Brynjolfsson, Danielle Li, Lindsey Raymond
- **Year:** 2025
- **Venue:** The Quarterly Journal of Economics
- **Discipline:** Social Sciences
- **DOI:** `10.1093/qje/qjae044`
- **Paper Type:** `quasi_experimental`
- **Identification Strategy:** Staggered difference-in-differences from the staggered rollout of AI access (two-way fixed effects with agent, year-month and agent-tenure-month fixed effects, clustered at agent level), supplemented by Sun-Abraham interaction-weighted event studies and alternative robust DiD estimators (Callaway-Sant'Anna, Borusyak et al., de Chaisemartin-D'Haultfoeuille); a small 22-agent pilot RCT is reported in Appendix A.1
- **Generated At:** 2026-12-16 05:48:55 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 8 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 1 |
| Total Tickets | 9 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Section 4.1 Overall Impacts; Table 2 col. 3 and Table 3 (parsed tables table_2, table_3, pp.56-57)] (Tables: table_2, table_3, table_8): Access to the generative AI assistant raises average worker productivity by about 15%: resolutions per hour increase by 0.30 chats (15.2%) in the preferred specification, driven by shorter chats and more chats per hour, with no significant average change in resolution rate or customer satisfaction (NPS).
  > with agent and tenure fixed effects, we find that the deployment of AI increases RPH by 0.30 chats
- **`C2`** [Section 4.2 Heterogeneity by Agent Skill and Tenure (4.2.1-4.2.3); Figure 3; Appendix Table A.6 (parsed table_9, p.85)] (Tables: table_9): Productivity gains are concentrated among less-skilled and less-experienced agents: the lowest pre-treatment skill quintile gains about 0.53 resolutions/hour (~36%) and agents with <1 month tenure at adoption gain 0.71, while the highest skill quintile and agents with >12 months tenure show essentially zero gain; for high-skill/high-tenure agents there are small declines in resolution rate and satisfaction.
  > is most pronounced for workers in the lowest skill quintile (leftmost side), who see a 0.5 increase or
- **`C3`** [Section 5.1 Adherence to AI recommendations and 5.2 Worker Learning; Figure 5; Appendix Tables A.7-A.8 (parsed tables table_10 p.92, table_11 p.97)] (Tables: table_10, table_11): Mechanism: agents who follow AI recommendations more closely gain more (adherence gradient), adherence rises over time, and exposed workers retain gains during AI outages — consistent with durable learning rather than only rote reliance on suggestions (authors' interpretation).
  > continue to perform better during outages, and this effect is greater after more exposure and for
- **`C4`** [Section 6 Effects on the Experience of Work (6.1-6.3); Table 4 (p.58) and Appendix Table A.11 (parsed tables table_4, table_14, p.106)] (Tables: table_4, table_14): AI access improves the experience of work: customer sentiment rises by 0.177 points, customer requests to speak to a manager fall by 0.875 percentage points, and agent attrition falls by 8.7 percentage points, with the largest attrition reductions among newer agents; the authors caution the attrition result cannot include agent fixed effects.
  > customer sentiments (averaged over an agent-month) by 0.18 points, equivalent to half of a standard
- **`C5`** [Abstract; Sections 5.3-5.4 (Topic Handling and Language Fluency, summarized in Section 5 introduction); Appendix Tables for topic heterogeneity and language fluency (parsed tables table_12 p.100, table_13 p.103)] (Tables: table_12, table_13): Conversational mechanisms: gains are largest for relatively rare/less-routine problems (largest call-duration reductions for less common topics, especially within-agent rare topics) and AI access improves agents' English fluency/comprehensibility, more so for Philippines-based than US-based agents.
  > chats and provide evidence that access to AI improves their English language fluency, especially

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_3f06dbe0ec4a` | `sample_drift` | `HIGH` | table:table_5 | max_N=2969371 | min_analysis_N=6998 (-2962373, -99.8%) | Unexplained sample size drop from 2969371 (table:table_11) to 6998 (table:table_5): drop of 2962373 observations (99.8%) with no nearby exclusion/attrition explanation. (`Observations [(1)] = 2,969,371 (table:table_11) -> Observations [(1)] = 6,998 (table:table_5)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 8)

### [HIGH] Workers given AI may already have been more likely to stay (`tkt_21614b1c6369`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper reports that workers leave 8.68 percentage points less often after AI access (Appendix Table A.11). That comparison is not within the same worker over time: it cannot include worker fixed effects, months before access for eventually treated workers are dropped, and managers chose who was onboarded and when. The authors themselves warn that the firm may have given AI to workers deemed more likely to stay. Because each worker's underlying likelihood of staying is not held constant, selecting likely stayers for AI can appear as an AI effect even if AI changed nothing. A simple zero-effect example in the verification script produces a spurious gap close to the reported size, so the 8.7-point figure should not be read as a clean causal retention effect.

**Evidence Anchors:**
- **Location:** Section 6.3, Attrition (`text`, file `parsed/paper.md`)
> unable to include agent fixed effects because attrition only occurs once per worker.
- **Location:** Section 6.3, Attrition (`text`, file `parsed/paper.md`)
> experience attrition by construction (they must survive to be treated in the future), and control for
- **Location:** Section 6.3, Attrition (`text`, file `parsed/paper.md`)
> overstate the impact of AI access on attrition if, for example, the firm is more likely to give AI
- **Location:** Section 6.3, Attrition (`text`, file `parsed/paper.md`)
> access to agents deemed more likely to stay.
- **Location:** Appendix A.3.5, Attrition (`appendix`, file `parsed/paper.md`)
> construction, agents must survive through treatment to receive AI assistance.
- **Location:** Appendix discussion of individual AI adoption (`appendix`, file `parsed/paper.md`)
> During the rollout process, managers were in charge of deciding which agents to onboard on to

**Math / Logic Trace:**

After pre-access months for treated workers are dropped, every treated worker-month left in the attrition sample is post-access, so there is no within-worker pre/post contrast and no separate treated-group level that can absorb a permanent propensity to stay; the controls are calendar month, tenure, location and employing company only. The zero-effect illustration hard-codes two equal-sized types at the same tenure (60% of likely stayers and 40% of likely leavers receive AI, monthly leave probabilities 0.10 and 0.50). It gives a treated hazard of 0.2600, a never-treated hazard of 0.3400, a spurious difference of -0.0800 and an overall hazard of 0.3000, close to the reported Appendix Table A.11 estimate of -0.0868 and DV mean of 0.288. This does not prove selection was exactly that strong; it shows the estimate is not separated from the plausible selection on stay propensity that the authors themselves flag.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper reports that workers leave 8.68 percentage points less often after AI access (Appendix Table A.11). That comparison is not within the same worker over time: it cannot include worker fixed effects, months before access for eventually treated workers are dropped, and managers chose who was onboarded and when. The authors themselves warn that the firm may have given AI to workers deemed more likely to stay. Because each worker's underlying likelihood of staying is not held constant, selecting likely stayers for AI can appear as an AI effect even if AI changed nothing. A simple zero-effect example in the verification script produces a spurious gap close to the reported size, so the 8.7-point figure should not be read as a clean causal retention effect.
  - **Anchor (Section 6.3, Attrition, `text`, `parsed/paper.md`):**
    > unable to include agent fixed effects because attrition only occurs once per worker.
  - **Anchor (Section 6.3, Attrition, `text`, `parsed/paper.md`):**
    > experience attrition by construction (they must survive to be treated in the future), and control for
  - **Anchor (Section 6.3, Attrition, `text`, `parsed/paper.md`):**
    > overstate the impact of AI access on attrition if, for example, the firm is more likely to give AI
  - **Anchor (Section 6.3, Attrition, `text`, `parsed/paper.md`):**
    > access to agents deemed more likely to stay.
  - **Anchor (Appendix A.3.5, Attrition, `appendix`, `parsed/paper.md`):**
    > construction, agents must survive through treatment to receive AI assistance.
  - **Anchor (Appendix discussion of individual AI adoption, `appendix`, `parsed/paper.md`):**
    > During the rollout process, managers were in charge of deciding which agents to onboard on to
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed as a major identification weakness. Appendix A.3.5 Equation 7 includes year-month, tenure, location and company controls but no agent fixed effects, and pre-treatment observations for treated agents are dropped, so every treated agent-month remaining is post-access and there is no within-agent pre/post contrast that can absorb a permanent propensity to stay. Managers chose onboarding, and the authors themselves state the estimate may overstate the effect if AI was given to agents deemed more likely to stay; that disclosure corroborates the selection channel rather than curing it. The reported -0.0868 (DV mean 0.288) is also exactly the size a zero-effect selection example can produce: with equal-sized types leaving at 0.10 and 0.50 per month and managers treating 60% of likely stayers but only 40% of likely leavers, the treated hazard is 0.2600 and the never-treated hazard is 0.3400, a spurious -0.0800 gap. The Section 6.3 text still presents magnitudes (about 10 points, a 40% fall for newer agents) before the caution, so the 8.7-point figure is not separated from survivor/manager selection into treatment.
  - **Anchor (Section 6.3, Attrition, `text`, `parsed/paper.md`):**
    > unable to include agent fixed effects because attrition only occurs once per worker.
  - **Anchor (Section 6.3, Attrition, `text`, `parsed/paper.md`):**
    > experience attrition by construction (they must survive to be treated in the future), and control for
  - **Anchor (Section 6.3, Attrition, `text`, `parsed/paper.md`):**
    > overstate the impact of AI access on attrition if, for example, the firm is more likely to give AI
  - **Anchor (Section 6.3, Attrition, `text`, `parsed/paper.md`):**
    > access to agents deemed more likely to stay.
  - **Anchor (Appendix A.3.5, Attrition, `appendix`, `parsed/paper.md`):**
    > construction, agents must survive through treatment to receive AI assistance.
  - **Anchor (Appendix discussion of individual AI adoption, `appendix`, `parsed/paper.md`):**
    > During the rollout process, managers were in charge of deciding which agents to onboard on to

### [HIGH] Skill and tenure heterogeneity are not separated from each other (`tkt_ab025396aba2`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper says its regressions isolate the distinct roles of skill and experience. In fact, the skill analysis controls only for tenure level, and the tenure analysis controls only for skill level at AI access in the same way; neither analysis also allows the AI effect to vary by the other dimension. A control that applies equally before and after AI cannot remove a difference that only appears after AI starts. The tenure column also falls from 12,295 to 8,148 worker-months (a 33.7% drop) with no stated sample restriction, even though the appendix says skill at AI is undefined for never-treated workers. The reported skill and tenure gradients may therefore partly be the same underlying pattern counted twice.

**Evidence Anchors:**
- **Location:** Section 4.2.2, closing paragraph on separating skill and experience (`text`, file `parsed/paper.md`)
> are designed to isolate the distinct roles of skill and experience (e.g. our skill regressions control
- **Location:** Section 4.2.2, closing paragraph on separating skill and experience (`text`, file `parsed/paper.md`)
> for experience and vice versa). This suggests that even within the same task, access to AI systems
- **Location:** Appendix A.3.1, skill specification controls (`appendix`, file `parsed/paper.md`)
> – Xit is a set of time-varying controls, specifically fixed effects for agent tenure in months.
- **Location:** Appendix A.3.2, tenure specification controls (`appendix`, file `parsed/paper.md`)
> – Xi includes a set of fixed effects for agent i’s skill quintile at the time of treatment. This is
> only available for treated agents and is time-invariant.
- **Location:** Appendix A.3.2, skill-at-AI availability (`appendix`, file `parsed/paper.md`)
> at AI treatment is time invariant and is not defined for control group workers. Standard errors are
- **Location:** Appendix Table A.6 notes, columns 1 and 2 controls (`table`, file `parsed/paper.md`)
> deployment, including agent, year-month and agent skill at AI deployment fixed effects. Observations are at the
- **Location:** Appendix Table A.6, Observations row (`table`, file `parsed/paper.md`)
> Observations
> 12,295
> 8,148

**Math / Logic Trace:**

Appendix A.3.1 (skill specification, Equation 2) puts tenure-month fixed effects in Xit as a main effect only; there is no AI-by-tenure interaction. Appendix A.3.2 (tenure specification, Equation 3) puts skill-at-AI fixed effects in Xi as a main effect only; there is no AI-by-skill interaction. The appendix itself calls the skill-at-AI control time-invariant, and the tenure regression also includes agent fixed effects, so that control is absorbed by the agent effects (the script's dummy-matrix rank demo shows skill dummies add no rank beyond agent dummies). Controlling a main effect does not block confounding of a treatment-effect interaction: if the AI effect varies by skill, and skill composition differs across tenure-at-AI groups, the tenure coefficients absorb skill-driven differences, and vice versa. Some correlation is expected because skill is previous-quarter performance (Appendix A.2.2) and Section 4.2.3 shows performance rises with tenure, yet Table A.6 reports no joint skill-by-tenure model and no joint distribution. Separately, Table A.6 Observations fall from 12,295 in the skill column to 8,148 in the tenure column (4,147 fewer, 33.7%, script) and the DV mean changes from 2.176 to 2.284, while the table notes state the controls but no sample restriction; Appendix A.3.2 says skill at AI is not defined for control-group workers, implying the tenure column uses a different comparison sample that is never stated.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper says its regressions isolate the distinct roles of skill and experience. In fact, the skill analysis controls only for tenure level, and the tenure analysis controls only for skill level at AI access in the same way; neither analysis also allows the AI effect to vary by the other dimension. A control that applies equally before and after AI cannot remove a difference that only appears after AI starts. The tenure column also falls from 12,295 to 8,148 worker-months (a 33.7% drop) with no stated sample restriction, even though the appendix says skill at AI is undefined for never-treated workers. The reported skill and tenure gradients may therefore partly be the same underlying pattern counted twice.
  - **Anchor (Section 4.2.2, closing paragraph on separating skill and experience, `text`, `parsed/paper.md`):**
    > are designed to isolate the distinct roles of skill and experience (e.g. our skill regressions control
  - **Anchor (Section 4.2.2, closing paragraph on separating skill and experience, `text`, `parsed/paper.md`):**
    > for experience and vice versa). This suggests that even within the same task, access to AI systems
  - **Anchor (Appendix A.3.1, skill specification controls, `appendix`, `parsed/paper.md`):**
    > – Xit is a set of time-varying controls, specifically fixed effects for agent tenure in months.
  - **Anchor (Appendix A.3.2, tenure specification controls, `appendix`, `parsed/paper.md`):**
    > – Xi includes a set of fixed effects for agent i’s skill quintile at the time of treatment. This is
    > only available for treated agents and is time-invariant.
  - **Anchor (Appendix A.3.2, skill-at-AI availability, `appendix`, `parsed/paper.md`):**
    > at AI treatment is time invariant and is not defined for control group workers. Standard errors are
  - **Anchor (Appendix Table A.6 notes, columns 1 and 2 controls, `table`, `parsed/paper.md`):**
    > deployment, including agent, year-month and agent skill at AI deployment fixed effects. Observations are at the
  - **Anchor (Appendix Table A.6, Observations row, `table`, `parsed/paper.md`):**
    > Observations
    > 12,295
    > 8,148
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in Appendix A.3.1-A.3.2 and Table A.6. The skill specification interacts AI access only with skill quintile and adds tenure-month fixed effects as a main effect; the tenure specification interacts AI access only with tenure-at-AI and adds skill-at-AI fixed effects that the appendix calls time-invariant (hence also absorbed by agent fixed effects). Neither specification includes an AI-by-the-other-dimension interaction and no joint skill-by-tenure model is reported anywhere in the text. A main-effect control cannot remove post-access effect differences that vary by the other dimension, especially as skill (previous-quarter performance) and tenure are correlated. The authors' own sentence claims the regressions isolate the distinct roles. Secondary point: Table A.6 falls from 12,295 to 8,148 observations (4,147 fewer, 33.7%) with DV mean 2.176 to 2.284; Appendix A.3.2 saying skill-at-AI is not defined for control workers hints at a restricted comparison sample, but the table notes never state that sample restriction, and that hint does not cure the interaction flaw.
  - **Anchor (Section 4.2.2, closing paragraph on separating skill and experience, `text`, `parsed/paper.md`):**
    > are designed to isolate the distinct roles of skill and experience (e.g. our skill regressions control
  - **Anchor (Section 4.2.2, closing paragraph on separating skill and experience, `text`, `parsed/paper.md`):**
    > for experience and vice versa). This suggests that even within the same task, access to AI systems
  - **Anchor (Appendix A.3.1, skill specification controls, `appendix`, `parsed/paper.md`):**
    > – Xit is a set of time-varying controls, specifically fixed effects for agent tenure in months.
  - **Anchor (Appendix A.3.2, tenure specification controls, `appendix`, `parsed/paper.md`):**
    > – Xi includes a set of fixed effects for agent i’s skill quintile at the time of treatment. This is
    > only available for treated agents and is time-invariant.
  - **Anchor (Appendix A.3.2, skill-at-AI availability, `appendix`, `parsed/paper.md`):**
    > at AI treatment is time invariant and is not defined for control group workers. Standard errors are
  - **Anchor (Appendix Table A.6, Observations row, `table`, `parsed/paper.md`):**
    > Observations
    > 12,295
    > 8,148
  - **Anchor (Appendix Table A.6, DV Mean row, `table`, `parsed/paper.md`):**
    > DV Mean
    > 2.176
    > 2.284

### [HIGH] Mean-reversion check cannot distinguish bounce-back from a real skill gradient (`tkt_2e0a921d7184`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Workers are put into skill groups using their performance just before AI, using the same speed, resolution and satisfaction measures that make up the outcome, and the paper then checks for bounce-back by plotting raw resolutions per hour over time for three broad groups. It argues that because all three lines rise, there is no strong evidence of bounce-back. That check cannot show this: the paper's own experience curves show never-treated workers rising from about 1.8 to 2.5 resolutions per hour with experience alone, so rising raw lines are expected even if a low group bounces back and a high group falls back relative to trend. The three-group plot also pools the fourth quintile (gain 0.261) with the fifth (gain 0.015, not significant), hiding the flat top quintile. The text and appendix also describe the skill window differently (month prior versus previous quarter), which matters for how much short-term noise is in the grouping.

**Evidence Anchors:**
- **Location:** Appendix A.2.2, skill index components (`appendix`, file `parsed/paper.md`)
> We construct an agent skill index that incorporates call handling speed, issue resolution rates,
> and customer satisfaction.
- **Location:** Appendix A.2.2, skill quintile timing (`appendix`, file `parsed/paper.md`)
> then categorize agents into quintiles based on their average skill index from the previous quarter.
- **Location:** Section 4.2.1, skill timing described as month prior (`text`, file `parsed/paper.md`)
> our skill index, measured in the month prior to AI-access. To isolate the impact of worker skill,
- **Location:** Section 4.2.1, mean-reversion check conclusion (`text`, file `parsed/paper.md`)
> improved output. However, our analysis reveals a consistent linear increase in productivity across
> all skill levels after AI implementation, with no strong evidence of mean reversion, suggesting that
- **Location:** Appendix Figure A.9 notes, tercile grouping (`appendix`, file `parsed/paper.md`)
> AI assistance. The graph segments agents into three groups based on their skill level at the time of AI deployment.
> The green line represents the highest-performing third of agents, those in the top tercile of the skill index. The red
- **Location:** Section 4.2.3, never-treated experience curve (`text`, file `parsed/paper.md`)
> We see that all agents begin around 1.8 resolutions per hour. Never-treated workers (long dashed
> blue line) slowly improve their productivity with experience, reaching approximately 2.5 resolutions
> per hour 8 to 10 months later. In contrast, workers who always have access to AI assistance (short

**Math / Logic Trace:**

Skill groups are formed from pre-AI rankings of average handle time, resolution rate and customer satisfaction (Appendix A.2.2), closely related to the outcome resolutions per hour. Grouping workers by a recent performance average and then comparing their later change is exactly the setting where transitory shocks fade: a worker ranked low partly because of a bad recent spell tends to rebound, and a worker ranked high partly because of a good spell tends to fall back, even with no differential AI effect. Averaging over a quarter reduces but does not remove the transitory component, and Section 4.2.1 instead describes the index as measured in the month prior. The paper's check (Section 4.2.1, Figure A.9) plots raw levels by tercile and reasons that mean reversion would require the top tercile's level to fall. That expectation ignores experience growth documented in the same paper: never-treated workers rise from about 1.8 to about 2.5 resolutions per hour (script: +0.7) with experience alone, so every raw line can rise while low groups still rebound relative to trend and high groups fall back relative to trend. The tercile plot also pools the top two quintiles; with Table A.6 effects Q4 = 0.261 and Q5 = 0.015, an illustrative uniform-within-Q4 top-tercile average is about 0.113 (script), masking the flat Q5. The script also shows the Q1-Q5 gap itself is large (0.512, approx. p < 0.001 treating reported SEs as independent), so this ticket does not claim the whole gradient is bounce-back; it shows the paper's stated check provides no evidence capable of ruling a bounce-back component out. A valid check would compare pre-performance groups with the same classification among never-treated or not-yet-treated workers, adjusting for tenure trends, or use a skill measure lagged well before adoption.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Workers are put into skill groups using their performance just before AI, using the same speed, resolution and satisfaction measures that make up the outcome, and the paper then checks for bounce-back by plotting raw resolutions per hour over time for three broad groups. It argues that because all three lines rise, there is no strong evidence of bounce-back. That check cannot show this: the paper's own experience curves show never-treated workers rising from about 1.8 to 2.5 resolutions per hour with experience alone, so rising raw lines are expected even if a low group bounces back and a high group falls back relative to trend. The three-group plot also pools the fourth quintile (gain 0.261) with the fifth (gain 0.015, not significant), hiding the flat top quintile. The text and appendix also describe the skill window differently (month prior versus previous quarter), which matters for how much short-term noise is in the grouping.
  - **Anchor (Appendix A.2.2, skill index components, `appendix`, `parsed/paper.md`):**
    > We construct an agent skill index that incorporates call handling speed, issue resolution rates,
    > and customer satisfaction.
  - **Anchor (Appendix A.2.2, skill quintile timing, `appendix`, `parsed/paper.md`):**
    > then categorize agents into quintiles based on their average skill index from the previous quarter.
  - **Anchor (Section 4.2.1, skill timing described as month prior, `text`, `parsed/paper.md`):**
    > our skill index, measured in the month prior to AI-access. To isolate the impact of worker skill,
  - **Anchor (Section 4.2.1, mean-reversion check conclusion, `text`, `parsed/paper.md`):**
    > improved output. However, our analysis reveals a consistent linear increase in productivity across
    > all skill levels after AI implementation, with no strong evidence of mean reversion, suggesting that
  - **Anchor (Appendix Figure A.9 notes, tercile grouping, `appendix`, `parsed/paper.md`):**
    > AI assistance. The graph segments agents into three groups based on their skill level at the time of AI deployment.
    > The green line represents the highest-performing third of agents, those in the top tercile of the skill index. The red
  - **Anchor (Section 4.2.3, never-treated experience curve, `text`, `parsed/paper.md`):**
    > We see that all agents begin around 1.8 resolutions per hour. Never-treated workers (long dashed
    > blue line) slowly improve their productivity with experience, reaching approximately 2.5 resolutions
    > per hour 8 to 10 months later. In contrast, workers who always have access to AI assistance (short
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. Skill quintiles are built from pre-access rankings of handle time, resolution and satisfaction (the same components as the outcome), described in Appendix A.2.2 as the previous-quarter average but in Section 4.2.1 as measured in the month prior; averaging over a quarter reduces but does not eliminate transitory shocks. The stated check in Section 4.2.1/Figure A.9 plots raw resolutions per hour by skill tercile and expects top-tercile agents to show decreased performance if bounce-back were operating. That prediction ignores the paper's own Section 4.2.3 experience curves: never-treated workers rise from about 1.8 to about 2.5 resolutions per hour (+0.7) with experience alone, so all raw lines can rise while low groups rebound and high groups fall back relative to trend. The tercile plot also pools Q4 (0.261) with Q5 (0.015, n.s.), an illustrative pooled top-tercile effect of about 0.113 masking the flat top quintile. This does not prove the whole Q1-Q5 gap (0.512) is bounce-back; it proves the paper's check cannot rule a bounce-back component out, and no lagged-skill or never-treated placebo classification is reported.
  - **Anchor (Appendix A.2.2, skill index components, `appendix`, `parsed/paper.md`):**
    > We construct an agent skill index that incorporates call handling speed, issue resolution rates,
    > and customer satisfaction.
  - **Anchor (Appendix A.2.2, skill quintile timing, `appendix`, `parsed/paper.md`):**
    > then categorize agents into quintiles based on their average skill index from the previous quarter.
  - **Anchor (Section 4.2.1, skill timing described as month prior, `text`, `parsed/paper.md`):**
    > our skill index, measured in the month prior to AI-access. To isolate the impact of worker skill,
  - **Anchor (Section 4.2.1, mean-reversion check conclusion, `text`, `parsed/paper.md`):**
    > improved output. However, our analysis reveals a consistent linear increase in productivity across
    > all skill levels after AI implementation, with no strong evidence of mean reversion, suggesting that
  - **Anchor (Appendix Figure A.9 notes, tercile grouping, `appendix`, `parsed/paper.md`):**
    > AI assistance. The graph segments agents into three groups based on their skill level at the time of AI deployment.
    > The green line represents the highest-performing third of agents, those in the top tercile of the skill index. The red
  - **Anchor (Section 4.2.3, never-treated experience curve, `text`, `parsed/paper.md`):**
    > We see that all agents begin around 1.8 resolutions per hour. Never-treated workers (long dashed
    > blue line) slowly improve their productivity with experience, reaching approximately 2.5 resolutions
    > per hour 8 to 10 months later. In contrast, workers who always have access to AI assistance (short

### [HIGH] Outage learning test fails its pre-AI trend check and early lags do not match the text (`tkt_f7e901ea00cf`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The learning claim rests on chats handled during AI outages after adoption, compared with before adoption. In Appendix Table A.8 those outage samples already show large, statistically strong increases in chat duration before adoption (high-adherence sample: 8 of 9 pre-period estimates significant at the 1% level, averaging +2.70 minutes), whereas the non-outage sample shows none. A test whose 'before' period is already on a different path cannot cleanly identify learning from the 'after' drop. The text also says benefits appear after three months and that high-adherence workers improve rapidly during outages, but pooled outage lag 3 is insignificant and lag 5 is positive, and high-adherence lag 2 is essentially zero. Two low-adherence early lags are printed as 0.000 with no standard error at all. The authors note outages are rare and not necessarily random, but the published learning conclusion goes beyond what this table can support.

**Evidence Anchors:**
- **Location:** Section 5 introduction, outage learning claim (`text`, file `parsed/paper.md`)
> even when recommendations are unavailable. These outage-period gains are more pronounced for
> workers with more prior exposure to AI assistance, and especially those who had been following AI
- **Location:** Section 5.2, caveat that outages are rare and not necessarily random (`text`, file `parsed/paper.md`)
> duration). Because AI outages are rare and not necessarily random, this may reflect differences in
- **Location:** Section 5.2, claim that outages after three months are handled faster (`text`, file `parsed/paper.md`)
> the chat much more quickly than their pre-adoption baseline. Yet, if an outage occurs after three
> months of exposure to AI recommendations, workers handle the chat faster—even though they are
- **Location:** Section 5.2, claim of significant rapid declines for high-adherence workers during outages (`text`, file `parsed/paper.md`)
> significant and rapid declines in chat processing times, even during outages, relative to their pre-adoption baseline. In contrast, Panel D shows no such improvement for workers who frequently
- **Location:** Appendix Table A.8, low-receptivity lag1 coefficient printed as 0.000 (`table`, file `parsed/paper.md`)
> 0.000
- **Location:** Appendix Table A.8, missing standard error printed as (.) (`table`, file `parsed/paper.md`)
> (.)

**Math / Logic Trace:**

Script recomputes t = coefficient/SE (normal approximation) for every lead (lead10-lead2) in Appendix Table A.8. Non-outage leads average +0.271 minutes with 0/9 at |t| > 2.576. Pooled-outage leads average +1.302 minutes with 7/9 at |t| > 2.576, and high-adherence outage leads average +2.704 minutes with 8/9 at |t| > 2.576 (lead9 = 4.056, SE 0.890, in the table). Pre-adoption coefficients this far from zero in exactly the samples used for the learning test mean the before/after contrast is contaminated by differing pre-trends or by which chats/cohorts fall in outage windows. Early post lags also contradict the text timeline (script): pooled outage lag3 = -2.851 (p = 0.284) and lag5 = +0.838 (p = 0.631), so 'after three months' is not supported at lag 3; high-adherence lag2 = -0.201 (p = 0.958) and lag5 = +0.695 (p = 0.734), so 'significant and rapid' does not describe lags 0-5 (lag0 p = 0.161, lag3 p = 0.494). Low-adherence lag0 is actually +9.410 minutes (SE 3.564, p = 0.008), an increase, and low-adherence lag1/lag2 are printed as 0.000 with (.) for the standard error, i.e. dropped/undefined coefficients presented as estimates. The authors' own caveat that outages are not necessarily random (anchored) acknowledges part of this, but the abstract/introduction/conclusion learning claims and the Section 5.2 timeline statements are not supported by the table, and no pre-trend discussion is given.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The learning claim rests on chats handled during AI outages after adoption, compared with before adoption. In Appendix Table A.8 those outage samples already show large, statistically strong increases in chat duration before adoption (high-adherence sample: 8 of 9 pre-period estimates significant at the 1% level, averaging +2.70 minutes), whereas the non-outage sample shows none. A test whose 'before' period is already on a different path cannot cleanly identify learning from the 'after' drop. The text also says benefits appear after three months and that high-adherence workers improve rapidly during outages, but pooled outage lag 3 is insignificant and lag 5 is positive, and high-adherence lag 2 is essentially zero. Two low-adherence early lags are printed as 0.000 with no standard error at all. The authors note outages are rare and not necessarily random, but the published learning conclusion goes beyond what this table can support.
  - **Anchor (Section 5 introduction, outage learning claim, `text`, `parsed/paper.md`):**
    > even when recommendations are unavailable. These outage-period gains are more pronounced for
    > workers with more prior exposure to AI assistance, and especially those who had been following AI
  - **Anchor (Section 5.2, caveat that outages are rare and not necessarily random, `text`, `parsed/paper.md`):**
    > duration). Because AI outages are rare and not necessarily random, this may reflect differences in
  - **Anchor (Section 5.2, claim that outages after three months are handled faster, `text`, `parsed/paper.md`):**
    > the chat much more quickly than their pre-adoption baseline. Yet, if an outage occurs after three
    > months of exposure to AI recommendations, workers handle the chat faster—even though they are
  - **Anchor (Section 5.2, claim of significant rapid declines for high-adherence workers during outages, `text`, `parsed/paper.md`):**
    > significant and rapid declines in chat processing times, even during outages, relative to their pre-adoption baseline. In contrast, Panel D shows no such improvement for workers who frequently
  - **Anchor (Appendix Table A.8, low-receptivity lag1 coefficient printed as 0.000, `table`, `parsed/paper.md`):**
    > 0.000
  - **Anchor (Appendix Table A.8, missing standard error printed as (.), `table`, `parsed/paper.md`):**
    > (.)
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed Appendix Table A.8 (t = coef/SE, normal approximation). Pre-access leads (lead10-lead2): non-outage mean +0.270 minutes with 0/9 at |t|>2.576; pooled outage mean +1.302 with 7/9; high-adherence outage mean +2.704 with 8/9 (e.g. lead9 4.056, SE 0.890). The exact samples used for the outage learning test are therefore already on a different pre-path, contaminating the before/after contrast. Early post lags also do not match the text timeline: pooled outage lag3 -2.851 (p=0.284) and lag5 +0.838 (p=0.631); high-adherence lag0 p=0.161, lag2 -0.201 (p=0.958), lag3 p=0.494, lag5 +0.695 (p=0.734) (lag4 is borderline, p=0.047, but the lags 0-5 pattern is not significant and rapid). Low-adherence lag0 is +9.410 (SE 3.564, p=0.008), an increase, and lag1/lag2 are printed as 0.000 with (.) standard errors. The authors' caveat that outages are rare and not necessarily random acknowledges chat-type differences but never addresses these leads or the timeline, while the introduction/conclusion still claim durable learning after exposure. The caveat is partial and does not cure the flaw.
  - **Anchor (Section 5 introduction, outage learning claim, `text`, `parsed/paper.md`):**
    > even when recommendations are unavailable. These outage-period gains are more pronounced for
    > workers with more prior exposure to AI assistance, and especially those who had been following AI
  - **Anchor (Section 5.2, caveat that outages are rare and not necessarily random, `text`, `parsed/paper.md`):**
    > duration). Because AI outages are rare and not necessarily random, this may reflect differences in
  - **Anchor (Section 5.2, claim that outages after three months are handled faster, `text`, `parsed/paper.md`):**
    > the chat much more quickly than their pre-adoption baseline. Yet, if an outage occurs after three
    > months of exposure to AI recommendations, workers handle the chat faster—even though they are
  - **Anchor (Section 5.2, claim of significant rapid declines for high-adherence workers during outages, `text`, `parsed/paper.md`):**
    > significant and rapid declines in chat processing times, even during outages, relative to their pre-adoption baseline. In contrast, Panel D shows no such improvement for workers who frequently
  - **Anchor (Appendix Table A.8, low-receptivity lag1 coefficient printed as 0.000, `table`, `parsed/paper.md`):**
    > 0.000
  - **Anchor (Appendix Table A.8, missing standard error printed as (.), `table`, `parsed/paper.md`):**
    > (.)

### [HIGH] Fluency scores grade assisted output that includes copied AI wording, not unaided worker English (`tkt_97e1b08e9ecf`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Fluency is scored by asking an AI judge to grade only the worker's messages. After AI access, those messages often contain the AI's own suggested wording: adherence means copying the AI text or entering highly similar text, and average adherence is 38%. A higher score can therefore mean the worker sent better-written AI text, not that the worker's own unaided English improved; the paper never separates copied from original writing and does not report fluency during outages, when no suggestions arrive. The check meant to validate the AI judge is also weak: 100 conversations, only average scores compared (4.29 vs 4.22, p = 0.22; 4.31 vs 4.40, p = 0.12), with no agreement or correlation reported. 'Not significantly different' on 100 cases is compatible with judge bias of roughly 0.11 to 0.20 points (script), the same order as the reported 0.24-0.25 effects.

**Evidence Anchors:**
- **Location:** Section 5 introduction, claim that AI improves workers' English language skills (`text`, file `parsed/paper.md`)
> In addition, we also show that AI assistance improves workers’ English language skills, with the
- **Location:** Section 5.1, adherence defined by copying AI text (`text`, file `parsed/paper.md`)
> company considers an agent to have adhered when they either directly copy the AI’s proposed text
- **Location:** Appendix A.2.5, fluency prompt scores only agent text (`appendix`, file `parsed/paper.md`)
> that only includes what the customer service agent writes to the customer. Based on
- **Location:** Appendix A.2.5, validation sample size (`appendix`, file `parsed/paper.md`)
> To validate the LLM’s scores, we had two independent human reviewers evaluate 100 randomly
- **Location:** Appendix A.2.5, native-fluency validation means and p-value (`appendix`, file `parsed/paper.md`)
> The mean score given by the LLM was 4.29, while the average score from the human
> evaluators was 4.22. The difference between these scores was not statistically significant, with a
> p-value of 0.22.
- **Location:** Appendix A.2.5, comprehensibility validation means and p-value (`appendix`, file `parsed/paper.md`)
> asking human evaluators to assess the comprehensibility of the agents’ speech. The mean comprehensibility score assigned by the LLM was 4.31, while the average score given by human evaluators
> was 4.40. The difference between these scores was not statistically significant, with a p-value of
> 0.12.
- **Location:** Section 5.1, average adherence rate (`text`, file `parsed/paper.md`)
> The average adherence rate is 38%, with an interquartile range of 23% to 50%: agents frequently

**Math / Logic Trace:**

The fluency outcome is an AI judge's score for agent-only text (prompt anchored). Post-access agent text is a mixture of the worker's own writing and AI-suggested wording that the worker copies or closely paraphrases (adherence definition anchored; average adherence 38% anchored). The estimated +0.250 native-fluency and +0.241 comprehensibility effects (fluency table at end of paper) therefore identify an effect on assisted output quality, not on unaided worker skill, unless copied and original text are separated or unaided writing (e.g. during outages) is scored; neither is done. Section 5 instead describes the result as improved worker English language skills (anchored). The validation (anchored) compares only means on n = 100 and reports no case-by-case agreement, correlation, or equivalence bound; errors of opposite sign can cancel in a mean comparison. Script back-calculates from the reported two-sided p-values (normal approximation; the appendix does not state the test): native diff +0.07 has approx. 95% CI [-0.042, 0.182] and comprehensibility diff -0.09 has approx. 95% CI [-0.204, 0.024]. Those intervals include judge biases equal to about 73% and 85% of the reported effects, so the validation cannot rule out differential scoring of AI-polished post-access text of a size comparable to the headline fluency gains. The timing/pre-post mix of the 100 validation conversations is also not stated.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Fluency is scored by asking an AI judge to grade only the worker's messages. After AI access, those messages often contain the AI's own suggested wording: adherence means copying the AI text or entering highly similar text, and average adherence is 38%. A higher score can therefore mean the worker sent better-written AI text, not that the worker's own unaided English improved; the paper never separates copied from original writing and does not report fluency during outages, when no suggestions arrive. The check meant to validate the AI judge is also weak: 100 conversations, only average scores compared (4.29 vs 4.22, p = 0.22; 4.31 vs 4.40, p = 0.12), with no agreement or correlation reported. 'Not significantly different' on 100 cases is compatible with judge bias of roughly 0.11 to 0.20 points (script), the same order as the reported 0.24-0.25 effects.
  - **Anchor (Section 5 introduction, claim that AI improves workers' English language skills, `text`, `parsed/paper.md`):**
    > In addition, we also show that AI assistance improves workers’ English language skills, with the
  - **Anchor (Section 5.1, adherence defined by copying AI text, `text`, `parsed/paper.md`):**
    > company considers an agent to have adhered when they either directly copy the AI’s proposed text
  - **Anchor (Appendix A.2.5, fluency prompt scores only agent text, `appendix`, `parsed/paper.md`):**
    > that only includes what the customer service agent writes to the customer. Based on
  - **Anchor (Appendix A.2.5, validation sample size, `appendix`, `parsed/paper.md`):**
    > To validate the LLM’s scores, we had two independent human reviewers evaluate 100 randomly
  - **Anchor (Appendix A.2.5, native-fluency validation means and p-value, `appendix`, `parsed/paper.md`):**
    > The mean score given by the LLM was 4.29, while the average score from the human
    > evaluators was 4.22. The difference between these scores was not statistically significant, with a
    > p-value of 0.22.
  - **Anchor (Appendix A.2.5, comprehensibility validation means and p-value, `appendix`, `parsed/paper.md`):**
    > asking human evaluators to assess the comprehensibility of the agents’ speech. The mean comprehensibility score assigned by the LLM was 4.31, while the average score given by human evaluators
    > was 4.40. The difference between these scores was not statistically significant, with a p-value of
    > 0.12.
  - **Anchor (Section 5.1, average adherence rate, `text`, `parsed/paper.md`):**
    > The average adherence rate is 38%, with an interquartile range of 23% to 50%: agents frequently
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. The fluency prompt scores only text the agent sends to the customer, while adherence is defined as directly copying the AI's proposed text or entering highly similar content, with average adherence 38%. Post-access sent text is therefore a mixture of the worker's own writing and copied AI wording, yet Section 5 describes the result as improved workers' English language skills and Section 5.4.1 as improved worker ability, and the paper never separates copied from original text nor scores unaided writing during outages. The +0.250/+0.241 effects thus identify assisted-output quality, not unaided worker English. The validation is means-only on n=100 with no agreement, correlation or equivalence bound and no stated pre/post mix: native 4.29 vs 4.22 (p=0.22) back-calculates (normal approximation, test type unstated) to about 95% CI [-0.042, 0.182], and comprehensibility 4.31 vs 4.40 (p=0.12) to about [-0.203, 0.023]; the widest endpoints are about 73% and 84% of the reported effects, so judge bias comparable to the headline gains is not ruled out.
  - **Anchor (Section 5 introduction, claim that AI improves workers' English language skills, `text`, `parsed/paper.md`):**
    > In addition, we also show that AI assistance improves workers’ English language skills, with the
  - **Anchor (Section 5.1, adherence defined by copying AI text, `text`, `parsed/paper.md`):**
    > company considers an agent to have adhered when they either directly copy the AI’s proposed text
  - **Anchor (Appendix A.2.5, fluency prompt scores only agent text, `appendix`, `parsed/paper.md`):**
    > that only includes what the customer service agent writes to the customer. Based on
  - **Anchor (Appendix A.2.5, validation sample size, `appendix`, `parsed/paper.md`):**
    > To validate the LLM’s scores, we had two independent human reviewers evaluate 100 randomly
  - **Anchor (Appendix A.2.5, native-fluency validation means and p-value, `appendix`, `parsed/paper.md`):**
    > The mean score given by the LLM was 4.29, while the average score from the human
    > evaluators was 4.22. The difference between these scores was not statistically significant, with a
    > p-value of 0.22.
  - **Anchor (Appendix A.2.5, comprehensibility validation means and p-value, `appendix`, `parsed/paper.md`):**
    > asking human evaluators to assess the comprehensibility of the agents’ speech. The mean comprehensibility score assigned by the LLM was 4.31, while the average score given by human evaluators
    > was 4.40. The difference between these scores was not statistically significant, with a p-value of
    > 0.12.
  - **Anchor (Section 5.1, average adherence rate, `text`, `parsed/paper.md`):**
    > The average adherence rate is 38%, with an interquartile range of 23% to 50%: agents frequently

### [HIGH] Topic analysis coverage rates and sample loss are internally inconsistent (`tkt_8de7300b59bb`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `undisclosed_exclusion`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Appendix A.2.6 says over 98% of conversations were classified into 53 main topics, then says 85% were classified into a topic category. The topic-frequency table uses 2,089,995 chats, about 70% of the 2,969,371 chats in the non-outage chat-duration table, a loss of roughly 30% that is nowhere reconciled; the specification note describes the dropped unsure/other topics as a 'small number'. Human checking also shows the labels are noisy even on clear cases: the three human judges unanimously agree only 30% of the time, and the AI label differs from their unanimous label 13% of the time (34% against the majority label). If hard-to-classify chats are also rarer or more ambiguous topics, the rarity pattern is built from a selected, mislabelled subset.

**Evidence Anchors:**
- **Location:** Appendix A.2.6, statement that over 98% were classified into 53 main topics (`appendix`, file `parsed/paper.md`)
> we classify over 98% of conversations into one of 53 main topics. Appendix Figure A.16 displays a
- **Location:** Appendix A.2.6, statement that 85% were classified into a topic category (`appendix`, file `parsed/paper.md`)
> All together, we are able to classify 85% of all conversations into a topic category. The subjects
- **Location:** Appendix A.3.4, note dropping unsure/other topics (`appendix`, file `parsed/paper.md`)
> drop the small number of topics that are classified as unsure or “other.” We also estimate a separate
- **Location:** Appendix A.2.6, human unanimous and modal agreement rates (`appendix`, file `parsed/paper.md`)
> 30% of the sample, all three human evaluators unanimously agree on the same topic (“unanimous
> topic”). In 75% of the sample (which includes the unanimous subset), at least two evaluators agree
- **Location:** Appendix A.2.6, AI label agreement with human labels (`appendix`, file `parsed/paper.md`)
> human-evaluated subsets, we find that for unanimous-consensus conversations, the LLM selects the
> same topic as the human evaluators 87% of the time. For modal-consensus conversations, the LLM
> selects the modal topic 66% of the time. In the case of discordant conversations, where there is no
- **Location:** Appendix Table A.9, Observations row (`table`, file `parsed/paper.md`)
> Observations
> 2,089,995
> 2,089,995
- **Location:** Appendix A.2.6, ranking topics by frequency (`appendix`, file `parsed/paper.md`)
> We use these topic categories to rank topics by overall topic frequency across all conversations.

**Math / Logic Trace:**

Script hard-codes the reported counts: topic table N = 2,089,995 (Appendix Table A.9, anchored); non-outage chat-duration table N = 2,969,371 (Appendix Table A.8, column 1, the closest chat-level duration sample); total chats = 3,006,395 (Appendix A.1). Topic N is 70.4% of the non-outage N (a 29.6% shortfall) and 69.5% of all chats. At the appendix's own 85% coverage rate one would expect about 2,523,965 chats from the non-outage base (433,970 more than used); at 98% one would expect about 2,909,984 (819,989 more). Different transcript availability could explain part of a gap, but the paper gives no reconciliation, states two coverage rates 13 points apart, counts 50 categories plus 'other' plus 'unsure' (= 52, script) while calling them 53 main topics, and the specification note (anchored) calls the dropped unsure/other topics a 'small number'. Validation (anchored) is on n = 100: humans are unanimous only 30% of the time and fully discordant 25%; the AI label disagrees with the unanimous human label 13% of the time and with the modal label 34% of the time. Topic-frequency quartiles are built from these labels (anchored), so both the unexplained exclusion and label error fall hardest exactly where the claim needs clean measurement - rare, ambiguous topics - weakening the topic-rarity mechanism evidence in C5.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Appendix A.2.6 says over 98% of conversations were classified into 53 main topics, then says 85% were classified into a topic category. The topic-frequency table uses 2,089,995 chats, about 70% of the 2,969,371 chats in the non-outage chat-duration table, a loss of roughly 30% that is nowhere reconciled; the specification note describes the dropped unsure/other topics as a 'small number'. Human checking also shows the labels are noisy even on clear cases: the three human judges unanimously agree only 30% of the time, and the AI label differs from their unanimous label 13% of the time (34% against the majority label). If hard-to-classify chats are also rarer or more ambiguous topics, the rarity pattern is built from a selected, mislabelled subset.
  - **Anchor (Appendix A.2.6, statement that over 98% were classified into 53 main topics, `appendix`, `parsed/paper.md`):**
    > we classify over 98% of conversations into one of 53 main topics. Appendix Figure A.16 displays a
  - **Anchor (Appendix A.2.6, statement that 85% were classified into a topic category, `appendix`, `parsed/paper.md`):**
    > All together, we are able to classify 85% of all conversations into a topic category. The subjects
  - **Anchor (Appendix A.3.4, note dropping unsure/other topics, `appendix`, `parsed/paper.md`):**
    > drop the small number of topics that are classified as unsure or “other.” We also estimate a separate
  - **Anchor (Appendix A.2.6, human unanimous and modal agreement rates, `appendix`, `parsed/paper.md`):**
    > 30% of the sample, all three human evaluators unanimously agree on the same topic (“unanimous
    > topic”). In 75% of the sample (which includes the unanimous subset), at least two evaluators agree
  - **Anchor (Appendix A.2.6, AI label agreement with human labels, `appendix`, `parsed/paper.md`):**
    > human-evaluated subsets, we find that for unanimous-consensus conversations, the LLM selects the
    > same topic as the human evaluators 87% of the time. For modal-consensus conversations, the LLM
    > selects the modal topic 66% of the time. In the case of discordant conversations, where there is no
  - **Anchor (Appendix Table A.9, Observations row, `table`, `parsed/paper.md`):**
    > Observations
    > 2,089,995
    > 2,089,995
  - **Anchor (Appendix A.2.6, ranking topics by frequency, `appendix`, `parsed/paper.md`):**
    > We use these topic categories to rank topics by overall topic frequency across all conversations.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified and recomputed. Appendix A.2.6 states both over 98% classified into one of 53 main topics and 85% classified into a topic category (13 points apart, never defined as different stages; 50 categories plus other plus unsure equals 52, not 53). The topic table uses 2,089,995 chats, which is 70.4% of the 2,969,371-chat non-outage duration sample (a 29.6% shortfall) and 69.5% of all 3,006,395 chats; at the appendix's own 85% rate one would expect about 2,523,965 chats from the non-outage base, 433,970 more than used, yet Appendix A.3.4 calls the dropped unsure/other topics a small number and no reconciliation is given. Human validation on n=100 is also weak for a 50-way rarity ranking: unanimous agreement on only 30%, modal 75%, discordant 25%; the LLM matches the unanimous label 87% of the time (differs 13%) and the modal label 66% (differs 34%). Frequency quartiles built from these labels in a selected subset are therefore exposed to exactly the exclusion and label error the rarity claim needs to avoid. Even if 98% vs 85% could conceivably denote any-label vs real-category, the paper never states that and it does not explain the sample size or the small-number description.
  - **Anchor (Appendix A.2.6, statement that over 98% were classified into 53 main topics, `appendix`, `parsed/paper.md`):**
    > we classify over 98% of conversations into one of 53 main topics. Appendix Figure A.16 displays a
  - **Anchor (Appendix A.2.6, statement that 85% were classified into a topic category, `appendix`, `parsed/paper.md`):**
    > All together, we are able to classify 85% of all conversations into a topic category. The subjects
  - **Anchor (Appendix A.3.4, note dropping unsure/other topics, `appendix`, `parsed/paper.md`):**
    > drop the small number of topics that are classified as unsure or “other.” We also estimate a separate
  - **Anchor (Appendix A.2.6, human unanimous and modal agreement rates, `appendix`, `parsed/paper.md`):**
    > 30% of the sample, all three human evaluators unanimously agree on the same topic (“unanimous
    > topic”). In 75% of the sample (which includes the unanimous subset), at least two evaluators agree
  - **Anchor (Appendix A.2.6, AI label agreement with human labels, `appendix`, `parsed/paper.md`):**
    > human-evaluated subsets, we find that for unanimous-consensus conversations, the LLM selects the
    > same topic as the human evaluators 87% of the time. For modal-consensus conversations, the LLM
    > selects the modal topic 66% of the time. In the case of discordant conversations, where there is no
  - **Anchor (Appendix Table A.9, Observations row, `table`, `parsed/paper.md`):**
    > Observations
    > 2,089,995
    > 2,089,995
  - **Anchor (Appendix A.2.6, ranking topics by frequency, `appendix`, `parsed/paper.md`):**
    > We use these topic categories to rank topics by overall topic frequency across all conversations.
  - **Anchor (Appendix Table A.8, Observations row (non-outage first), `table`, `parsed/paper.md`):**
    > 2,969,371
    > 1,829,527
    > 1,220,852
    > 323,810

### [MEDIUM] Agent sentiment is called undetectable and 1% of a standard deviation despite a significant Table 4 estimate (`tkt_580e33c4d996`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 6.1 says there is no detectable effect on agent sentiment and describes the Table 4 increase as only 0.02 points or about 1% of a standard deviation. Table 4 actually reports 0.0198 with SE 0.00599 (t = 3.306, p = 0.0009, three stars). Agent sentiment is measured from -1 to 1 with a mean of 0.896, so the largest possible standard deviation given that mean and scale is 0.444; the effect is therefore at least 4.5% of a standard deviation, not 1%. A 1% claim would imply a standard deviation of 1.980, impossible on a -1 to 1 scale. The effect is also 19.0% of the remaining headroom up to 1. This understates a secondary outcome and does not overturn the customer-sentiment result.

**Evidence Anchors:**
- **Location:** Section 6.1, Customer Sentiment (`text`, file `parsed/paper.md`)
> In Panel B, we see no detectable effect for agent sentiment, which is already very high
- **Location:** Section 6.1, Customer Sentiment (`text`, file `parsed/paper.md`)
> at baseline. Column 2 of Table 4 indicates that agent sentiments increase by only 0.02 points or
- **Location:** Section 6.1, Customer Sentiment (`text`, file `parsed/paper.md`)
> about 1% of a standard deviation.
- **Location:** Appendix A.2.7, Conversation Sentiment (`appendix`, file `parsed/paper.md`)
> The model generates a sentiment measure on a scale from -1 to 1, with -1 indicating negative
- **Location:** Table 4, Experience of Work, columns 1 and 2 (`table`, file `parsed/paper.md`)
> 0.177*** 0.0198***
- **Location:** Table 4, Experience of Work (`table`, file `parsed/paper.md`)
> | DV Mean | 0.141 0.896 | 0.0377 |

**Math / Logic Trace:**

Table 4 column 2 hard-coded values: coefficient 0.0198, SE 0.00599, DV mean 0.896 on a -1 to 1 scale. t = 3.306 and two-sided normal p = 0.0009. For a variable bounded between -1 and 1 with mean 0.896, the largest possible standard deviation is sqrt((1 - 0.896)(0.896 - (-1))) = 0.444, so 0.0198 is at least 4.5% of one standard deviation; the actual standard deviation is smaller, making the share larger. Interpreting 0.0198 as 1% of a standard deviation implies a standard deviation of 1.980, above the maximum possible value of 1 on this scale. The effect is 19.0% of the headroom from 0.896 up to the maximum of 1.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 6.1 says there is no detectable effect on agent sentiment and describes the Table 4 increase as only 0.02 points or about 1% of a standard deviation. Table 4 actually reports 0.0198 with SE 0.00599 (t = 3.306, p = 0.0009, three stars). Agent sentiment is measured from -1 to 1 with a mean of 0.896, so the largest possible standard deviation given that mean and scale is 0.444; the effect is therefore at least 4.5% of a standard deviation, not 1%. A 1% claim would imply a standard deviation of 1.980, impossible on a -1 to 1 scale. The effect is also 19.0% of the remaining headroom up to 1. This understates a secondary outcome and does not overturn the customer-sentiment result.
  - **Anchor (Section 6.1, Customer Sentiment, `text`, `parsed/paper.md`):**
    > In Panel B, we see no detectable effect for agent sentiment, which is already very high
  - **Anchor (Section 6.1, Customer Sentiment, `text`, `parsed/paper.md`):**
    > at baseline. Column 2 of Table 4 indicates that agent sentiments increase by only 0.02 points or
  - **Anchor (Section 6.1, Customer Sentiment, `text`, `parsed/paper.md`):**
    > about 1% of a standard deviation.
  - **Anchor (Appendix A.2.7, Conversation Sentiment, `appendix`, `parsed/paper.md`):**
    > The model generates a sentiment measure on a scale from -1 to 1, with -1 indicating negative
  - **Anchor (Table 4, Experience of Work, columns 1 and 2, `table`, `parsed/paper.md`):**
    > 0.177*** 0.0198***
  - **Anchor (Table 4, Experience of Work, `table`, `parsed/paper.md`):**
    > | DV Mean | 0.141 0.896 | 0.0377 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed as a minor reporting error. Table 4 column 2 reports 0.0198 with SE 0.00599, so t = 3.306 (two-sided normal p about 0.0009) and the estimate carries three stars, contradicting the loose no-detectable-effect wording as presented alongside the pooled result. Decisively, the sentence explicitly ties the Table 4 increase to about 1% of a standard deviation: on the Appendix A.2.7 scale from -1 to 1 with DV mean 0.896, the largest possible standard deviation is sqrt((1 - 0.896)(0.896 + 1)) = 0.444, so 0.0198 is at least 4.5% of one standard deviation, while a 1% claim would imply a standard deviation of 1.980, impossible for a variable bounded between -1 and 1. The effect is also 19.0% of the headroom from 0.896 to the maximum of 1. This understates a secondary outcome only and does not overturn the customer-sentiment result.
  - **Anchor (Section 6.1, Customer Sentiment, `text`, `parsed/paper.md`):**
    > In Panel B, we see no detectable effect for agent sentiment, which is already very high
  - **Anchor (Section 6.1, Customer Sentiment, `text`, `parsed/paper.md`):**
    > at baseline. Column 2 of Table 4 indicates that agent sentiments increase by only 0.02 points or
  - **Anchor (Section 6.1, Customer Sentiment, `text`, `parsed/paper.md`):**
    > about 1% of a standard deviation.
  - **Anchor (Appendix A.2.7, Conversation Sentiment, `appendix`, `parsed/paper.md`):**
    > The model generates a sentiment measure on a scale from -1 to 1, with -1 indicating negative
  - **Anchor (Table 4, Experience of Work, columns 1 and 2, `table`, `parsed/paper.md`):**
    > 0.177*** 0.0198***
  - **Anchor (Table 4, Experience of Work, `table`, `parsed/paper.md`):**
    > | DV Mean | 0.141 0.896 | 0.0377 |

### [LOW] Appendix Table A.11 note describes the wrong outcome and wrong controls (`tkt_edc76d9976d8`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The note below Appendix Table A.11 describes results for resolutions per hour and says columns 2 and 3 include worker fixed effects, with column 3 as the preferred specification. The table itself reports whether a worker leaves that month, and its fixed-effect rows are calendar month, location, tenure and employing company, with no worker fixed-effect row. The main text and appendix specification say worker fixed effects cannot be included for attrition. A reader relying on the note would think the attrition estimates hold each worker constant, as in the main productivity estimates, which hides the selection problem in the first ticket. The estimates themselves are unchanged.

**Evidence Anchors:**
- **Location:** Appendix Table A.11 notes (`footnote`, file `parsed/paper.md`)
> deployment on our main measure of productivity, resolutions per hour, the number of technical support problems
- **Location:** Appendix Table A.11 notes (`footnote`, file `parsed/paper.md`)
> 3 include agent-level fixed effects, and Column 3, our preferred specification described by Equation 1, also includes
- **Location:** Section 6.3, Attrition (`text`, file `parsed/paper.md`)
> unable to include agent fixed effects because attrition only occurs once per worker.
- **Location:** Appendix Table A.11, fixed-effect rows (`table`, file `parsed/paper.md`)
> | Location FE | Yes | Yes | Yes |

**Math / Logic Trace:**

Hard-coded comparison: Appendix Table A.11 columns are headed Leaves this Month, while its note describes resolutions per hour. The fixed-effect rows listed for Appendix Table A.11 are Year Month FE, Location FE, Agent Tenure FE and Agent Company FE; Agent FE is not among them. The note nevertheless claims agent-level fixed effects in columns 2 and 3, contradicting both the table rows and the statement that agent fixed effects cannot be included because attrition occurs once per worker.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The note below Appendix Table A.11 describes results for resolutions per hour and says columns 2 and 3 include worker fixed effects, with column 3 as the preferred specification. The table itself reports whether a worker leaves that month, and its fixed-effect rows are calendar month, location, tenure and employing company, with no worker fixed-effect row. The main text and appendix specification say worker fixed effects cannot be included for attrition. A reader relying on the note would think the attrition estimates hold each worker constant, as in the main productivity estimates, which hides the selection problem in the first ticket. The estimates themselves are unchanged.
  - **Anchor (Appendix Table A.11 notes, `footnote`, `parsed/paper.md`):**
    > deployment on our main measure of productivity, resolutions per hour, the number of technical support problems
  - **Anchor (Appendix Table A.11 notes, `footnote`, `parsed/paper.md`):**
    > 3 include agent-level fixed effects, and Column 3, our preferred specification described by Equation 1, also includes
  - **Anchor (Section 6.3, Attrition, `text`, `parsed/paper.md`):**
    > unable to include agent fixed effects because attrition only occurs once per worker.
  - **Anchor (Appendix Table A.11, fixed-effect rows, `table`, `parsed/paper.md`):**
    > | Location FE | Yes | Yes | Yes |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed as a minor table-note error. The note below Appendix Table A.11 describes the impact on resolutions per hour and states that columns 2 and 3 include agent-level fixed effects with column 3 as the preferred Equation 1 specification. The table itself is headed Leaves this Month, its fixed-effect rows are Year Month, Location, Agent Tenure and Agent Company with no Agent FE row, and Section 6.3 states agent fixed effects cannot be included because attrition occurs once per worker. The note is therefore a copy-paste description of the main productivity table rather than the attrition table; a reader relying on it would wrongly believe each worker is held constant. The estimates themselves are unchanged.
  - **Anchor (Appendix Table A.11 notes, `footnote`, `parsed/paper.md`):**
    > deployment on our main measure of productivity, resolutions per hour, the number of technical support problems
  - **Anchor (Appendix Table A.11 notes, `footnote`, `parsed/paper.md`):**
    > 3 include agent-level fixed effects, and Column 3, our preferred specification described by Equation 1, also includes
  - **Anchor (Section 6.3, Attrition, `text`, `parsed/paper.md`):**
    > unable to include agent fixed effects because attrition only occurs once per worker.
  - **Anchor (Appendix Table A.11, fixed-effect rows, `table`, `parsed/paper.md`):**
    > | Location FE | Yes | Yes | Yes |
  - **Anchor (Appendix Table A.11, column headings, `table`, `parsed/paper.md`):**
    > Leaves this Month


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 1)

Preserved for precision auditing, false-positive analysis, and prompt tuning.

<details>
<summary>Expand 1 withdrawn ticket(s)</summary>

### [MEDIUM] Manager-request percentage uses a baseline that does not match Table 4 (`tkt_2baae49c222f`)

- **Verdict:** `WITHDRAWN`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 6.2 states a baseline of approximately 6 percentage points and an almost 25% decline in requests to speak to a manager. Table 4 reports an average effect of -0.875 percentage points with a DV mean of 3.77%. That average effect is 23.2% of the Table 4 mean but only 14.6% of the stated 6-point baseline; a 25% fall from 6 points would require -1.5 points, far larger than the Table 4 average. The three numbers therefore cannot all describe the same average effect. The absolute effect is precisely estimated (t = -4.353), so this is a magnitude-reporting inconsistency rather than evidence that the direction is wrong.

**Evidence Anchors:**
- **Location:** Section 6.2, Customer Confidence and Managerial Escalation (`text`, file `parsed/paper.md`)
> Relative to a baseline rate of approximately 6 percentage points, these coefficients
- **Location:** Section 6.2, Customer Confidence and Managerial Escalation (`text`, file `parsed/paper.md`)
> suggest that AI assistance generates an almost 25% decline in customer requests to speak to a
- **Location:** Table 4, Experience of Work, column 3 (`table`, file `parsed/paper.md`)
> (0.0116) (0.00599) | -0.00875***
- **Location:** Table 4, Experience of Work (`table`, file `parsed/paper.md`)
> | DV Mean | 0.141 0.896 | 0.0377 |

**Math / Logic Trace:**

Table 4 column 3 hard-coded values: coefficient -0.00875, SE 0.00201, DV mean 0.0377 (3.77%). Dividing by the Table 4 mean gives -0.2321 (-23.2%). Dividing by the text baseline of 0.06 gives -0.1458 (-14.6%). A 25% fall from 0.06 would need a coefficient of -0.01500, not -0.00875, and the t statistic is -4.353, matching the printed significance stars. So the percentage claim matches the Table 4 mean, not the stated 6-point baseline, for the average effect in Table 4.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 6.2 states a baseline of approximately 6 percentage points and an almost 25% decline in requests to speak to a manager. Table 4 reports an average effect of -0.875 percentage points with a DV mean of 3.77%. That average effect is 23.2% of the Table 4 mean but only 14.6% of the stated 6-point baseline; a 25% fall from 6 points would require -1.5 points, far larger than the Table 4 average. The three numbers therefore cannot all describe the same average effect. The absolute effect is precisely estimated (t = -4.353), so this is a magnitude-reporting inconsistency rather than evidence that the direction is wrong.
  - **Anchor (Section 6.2, Customer Confidence and Managerial Escalation, `text`, `parsed/paper.md`):**
    > Relative to a baseline rate of approximately 6 percentage points, these coefficients
  - **Anchor (Section 6.2, Customer Confidence and Managerial Escalation, `text`, `parsed/paper.md`):**
    > suggest that AI assistance generates an almost 25% decline in customer requests to speak to a
  - **Anchor (Table 4, Experience of Work, column 3, `table`, `parsed/paper.md`):**
    > (0.0116) (0.00599) | -0.00875***
  - **Anchor (Table 4, Experience of Work, `table`, `parsed/paper.md`):**
    > | DV Mean | 0.141 0.896 | 0.0377 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** Challenged as overstated through estimand conflation. The ticket's arithmetic is correct for the Table 4 pooled average (-0.00875 is 23.2% of the overall DV mean 0.0377 and only 14.6% of 0.06), but Section 6.2 does not predicate the almost-25% claim on that pooled average divided by the stated baseline. The paragraph introduces Panel C of Figure 10, describes a gradual decline in requests, and then says that relative to a baseline of approximately 6 percentage points, these coefficients suggest almost a 25% decline. A gradual event-study path can reach about -0.015 (25% of 0.06) at later horizons while its pooled average is -0.00875, and the Table 4 DV mean is the mean over the whole regression sample, not the stated pre-treatment baseline for the treated cohorts in that panel. The ticket substitutes the pooled Table 4 coefficient and the overall DV mean for the Panel C coefficients and baseline and offers no Panel C coefficient values to show the endpoint claim is impossible, so it does not establish the alleged three-number inconsistency for the estimand actually referenced.
  - **Anchor (Section 6.2, Customer Confidence and Managerial Escalation, `text`, `parsed/paper.md`):**
    > In Panel C of Figure 10, we consider the impact of AI-assistance on the frequency of chat
  - **Anchor (Section 6.2, Customer Confidence and Managerial Escalation, `text`, `parsed/paper.md`):**
    > Following the introduction of AI assistance, we see a gradual decline in requests for
  - **Anchor (Section 6.2, Customer Confidence and Managerial Escalation, `text`, `parsed/paper.md`):**
    > Relative to a baseline rate of approximately 6 percentage points, these coefficients
  - **Anchor (Section 6.2, Customer Confidence and Managerial Escalation, `text`, `parsed/paper.md`):**
    > suggest that AI assistance generates an almost 25% decline in customer requests to speak to a
  - **Anchor (Table 4, Experience of Work, column 3, `table`, `parsed/paper.md`):**
    > (0.0116) (0.00599) | -0.00875***
  - **Anchor (Table 4, Experience of Work, `table`, `parsed/paper.md`):**
    > | DV Mean | 0.141 0.896 | 0.0377 |
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `WITHDRAWN`
  - **Rationale:** Withdrawn: the Meta-Reviewer's challenge genuinely invalidates the ticket as framed, and I am not conceding merely because it was challenged. My Round 1 arithmetic is correct for the Table 4 pooled average (-0.00875 is 23.2% of the whole-sample DV mean 0.0377 and 14.6% of 0.06), but Section 6.2 does not attach the almost-25% sentence to that pooled average. It first introduces Panel C of Figure 10, describes a gradual decline after AI introduction, and only then says that, relative to a baseline of approximately 6 percentage points, 'these coefficients' suggest almost a 25% decline - the antecedent is the Panel C event-study coefficients just described, not Table 4 column 3, which Section 6.2 never mentions. Section 6.1 shows the contrast: for Panels A and B the paper explicitly ties the discussion to Table 4 ('according to Column 1 of Table 4' and 'Column 2 of Table 4 indicates'), while Section 6.2 makes no such tie to Table 4 column 3. A gradual path can therefore reach roughly -1.5 percentage points at later horizons (25% of 0.06) while averaging -0.875 points overall, and the verification below shows exactly that compatibility with a simple illustrative ramp (mean -0.00875, endpoint -0.01500). The Table 4 DV mean is also the mean over the whole regression sample, not the stated pre-treatment baseline, so substituting it and the pooled coefficient for the Panel C coefficients and baseline does not prove the three-number inconsistency I alleged for the same average effect. Because I have no Panel C coefficient values showing the endpoint claim is impossible, the ticket as a proven table-arithmetic error cannot stand.
  - **Anchor (Section 6.2, Customer Confidence and Managerial Escalation, `text`, `parsed/paper.md`):**
    > In Panel C of Figure 10, we consider the impact of AI-assistance on the frequency of chat
  - **Anchor (Section 6.2, Customer Confidence and Managerial Escalation, `text`, `parsed/paper.md`):**
    > Following the introduction of AI assistance, we see a gradual decline in requests for
  - **Anchor (Section 6.2, Customer Confidence and Managerial Escalation, `text`, `parsed/paper.md`):**
    > Relative to a baseline rate of approximately 6 percentage points, these coefficients
  - **Anchor (Section 6.2, Customer Confidence and Managerial Escalation, `text`, `parsed/paper.md`):**
    > suggest that AI assistance generates an almost 25% decline in customer requests to speak to a
  - **Anchor (Section 6.1, Customer Sentiment, `text`, `parsed/paper.md`):**
    > according to Column 1 of Table 4, access to AI improves the mean
  - **Anchor (Section 6.1, Customer Sentiment, `text`, `parsed/paper.md`):**
    > Column 2 of Table 4 indicates that agent sentiments increase by only 0.02 points or
  - **Anchor (Table 4, Experience of Work, column 3, `table`, `parsed/paper.md`):**
    > (0.0116) (0.00599) | -0.00875***
  - **Anchor (Table 4, Experience of Work, `table`, `parsed/paper.md`):**
    > | DV Mean | 0.141 0.896 | 0.0377 |
  - **Verification Command (`analysis`):** `python3 -c 'coef=-0.00875; dv_mean=0.0377; baseline=0.06; path=[-0.0025,-0.005,-0.0075,-0.01,-0.0125,-0.015]; print(f"pooled/DVmean={coef/dv_mean:.4f} pooled/baseline={coef/baseline:.4f}"); print(f"illustrative gradual path mean={sum(path)/len(path):.5f} endpoint={path[-1]:.5f} endpoint/baseline={path[-1]/baseline:.4f}")'` (exit `0` — pooled/DVmean=-0.2321 pooled/baseline=-0.1458; illustrative gradual path mean=-0.00875 endpoint=-0.01500 endpoint/baseline=-0.2500)

</details>
