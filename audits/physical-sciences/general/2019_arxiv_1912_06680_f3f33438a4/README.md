# Audit Report: Dota 2 with Large Scale Deep Reinforcement Learning

## Executive Summary

- **Paper ID:** `arxiv_1912_06680_f3f33438a4`
- **Status:** `in_review`
- **Authors:** OpenAI, :, Christopher Berner, Greg Brockman, Brooke Chan, Vicki Cheung, Przemysław Dębiak, Christy Dennison, David Farhi, Quirin Fischer, Shariq Hashme, Chris Hesse, Rafal Józefowicz, Scott Gray, Catherine Olsson, Jakub Pachocki, Michael Petrov, Henrique P. d. O. Pinto, Jonathan Raiman, Tim Salimans, Jeremy Schlatter, Jonas Schneider, Szymon Sidor, Ilya Sutskever, Jie Tang, Filip Wolski, Susan Zhang
- **Year:** 2019
- **Venue:** arXiv
- **Discipline:** Physical Sciences
- **DOI:** `10.48550/arxiv.1912.06680`
- **arXiv ID:** `1912.06680`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** Large-scale self-play reinforcement learning experiment (PPO) with human benchmarks and small-scale ablation experiments; no econometric causal identification strategy
- **Generated At:** 2026-12-18 01:04:56 UTC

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
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 3 |
| Total Tickets | 10 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Introduction; Experiments and Evaluation > Human Evaluation] (Tables: Figure fig:final-ts (TrueSkill over training, og_trueskill_human.pdf); no extracted table): OpenAI Five defeated the reigning Dota 2 world champions Team OG 2-0 in a best-of-three match on 13 April 2019, presented as evidence that self-play reinforcement learning reached the highest levels of human play.
  > On April 13th, \openaifive played a high-profile game against OG, the reigning \dota world champions, winning a best-of-three (2-0) and demonstrating that our system can learn to play at the highest levels of skill.
- **`C2`** [Experiments and Evaluation > Human Evaluation, including footnote on abandoned games] (Tables: No extracted table (0 parsed tables); counts reported in text and footnote): In the public OpenAI Arena showcase (April 18-21, 2019), OpenAI Five won 99.4% of games against human teams, with abandoned games counted as wins for OpenAI Five.
  > In total, Five played 3,193 teams in 7,257 total games, winning 99.4%
- **`C3`** [Training System > Continual Transfer via Surgery; Experiments and Evaluation > Validating Surgery with cleanexpname] (Tables: Figure fig:rerun-graphs (rerun-vs-five-trueskill.pdf); no extracted table): The surgery method allowed continuous training over ten months across model and environment changes without restarting from scratch; the authors estimate that retraining from scratch after each of twenty major surgeries would have taken 40 months instead of 10.
  > As a naive comparison, if we had trained from scratch after each of our twenty major surgeries, the project would have taken 40 months instead of 10 (in practice we likely would have made fewer changes).
- **`C4`** [Experiments and Evaluation > Validating Surgery with cleanexpname] (Tables: Figure fig:rerun-graphs (rerun-vs-five-trueskill.pdf); no extracted table): A clean from-scratch rerun using only the final environment and architecture (Final Experiment / cleanexpname, May 18-June 12, 2019) reproduced and then exceeded OpenAI Five skill, reaching over 98% winrate against the final OpenAI Five when training was ceased.
  > \cleanexpname continued to improve beyond \openaifive's skill, and reached over 98% winrate against the final version of \openaifive.
- **`C5`** [Experiments and Evaluation > Batch Size; Data Quality figure fig:lotsa-results] (Tables: Figure fig:lotsa-results, subfigure subfig:batch-size (scale_trueskill.pdf / scale_speedup.pdf); no extracted table): Increasing batch size sped up early training but sublinearly: the Final Experiment-scale batch of 983k timesteps reached the studied TrueSkill threshold about 2.5x faster (in versions) than a 123k baseline, rather than the 8x linear-speedup ideal.
  > In \autoref{subfig:batch-size}, we see that \cleanexpname's batch size (983k time steps) had a speedup factor of around 2.5x over the baseline batch size (123k). If we had instead used the smaller batch size, then, we might expect to wait 5 months for the same result.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 7)

### [HIGH] Headline Arena win rate counts thousands of abandoned games as wins (`tkt_f726809fe0b3`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper reports 7,257 Arena games with 99.4% won, and elsewhere repeats that 99.4% figure without explaining the counting rule. Its own note says 3,140 of the 7,215 wins were games that human players abandoned, sometimes right after the hero draft and before the main game began, and that those abandoned games were counted as wins for the AI. Games played to a finish therefore numbered 4,117, with 4,075 wins and 42 losses, which is 98.98% won. The AI still dominates games that were actually completed, but the headline mixes abandoned starts with completed wins, and one summary passage describes the percentage as a share of human players rather than a share of games.

**Evidence Anchors:**
- **Location:** Experiments and Evaluation > Human Evaluation (`text`)
> In total, Five played 3,193 teams in 7,257 total games, winning 99.4%
- **Location:** Experiments and Evaluation > Human Evaluation (note on abandoned games) (`footnote`)
> even abandoning games right after an unfavorable hero selection draft before the main game begins.
- **Location:** Experiments and Evaluation > Human Evaluation (note on abandoned games) (`footnote`)
> \openaifive does not abandon games, so we count abandoned games as wins for \openaifive. These abandoned games (3140 of the 7215 wins)
- **Location:** Introduction (`text`)
> \openaifive won 99.4% of over 7000 games.
- **Location:** Experiments and Evaluation (`text`)
> and 99.4% of human players during a multi-day online showcase

**Math / Logic Trace:**

The totals reconcile: 7,215 wins + 42 losses = 7,257 games, and 7,215 / 7,257 = 99.4212%. The flaw is the definition of a win, not addition. Abandoned games are 3,140 / 7,215 = 43.5204% of all claimed wins and 43.2686% of all counted games. Removing them from both counts gives (7,215 - 3,140) / (7,257 - 3,140) = 4,075 / 4,117 = 98.9798% won among completed games, only 0.4414 percentage points below the headline rate. So dominance in completed games survives, but 43.5% of the claimed wins were not games played to a finish, and the unqualified repetitions (including one phrased as a share of human players, not games) overstate what the 99.4% counts.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper reports 7,257 Arena games with 99.4% won, and elsewhere repeats that 99.4% figure without explaining the counting rule. Its own note says 3,140 of the 7,215 wins were games that human players abandoned, sometimes right after the hero draft and before the main game began, and that those abandoned games were counted as wins for the AI. Games played to a finish therefore numbered 4,117, with 4,075 wins and 42 losses, which is 98.98% won. The AI still dominates games that were actually completed, but the headline mixes abandoned starts with completed wins, and one summary passage describes the percentage as a share of human players rather than a share of games.
  - **Anchor (Experiments and Evaluation > Human Evaluation, `text`):**
    > In total, Five played 3,193 teams in 7,257 total games, winning 99.4%
  - **Anchor (Experiments and Evaluation > Human Evaluation (note on abandoned games), `footnote`):**
    > even abandoning games right after an unfavorable hero selection draft before the main game begins.
  - **Anchor (Experiments and Evaluation > Human Evaluation (note on abandoned games), `footnote`):**
    > \openaifive does not abandon games, so we count abandoned games as wins for \openaifive. These abandoned games (3140 of the 7215 wins)
  - **Anchor (Introduction, `text`):**
    > \openaifive won 99.4% of over 7000 games.
  - **Anchor (Experiments and Evaluation, `text`):**
    > and 99.4% of human players during a multi-day online showcase
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified: 7215 wins + 42 losses = 7257 games, and 7215/7257 = 99.4212%. The footnote discloses that abandoned games were counted as wins, and 3140/7215 = 43.5204% of claimed wins were abandoned, sometimes right after the draft before the main game began. Completed games were 4117 with 4075 wins (98.9798%), only 0.4414 percentage points below the headline, so dominance survives. The flaw stands as scoped: the Introduction and Experiments overview repeat 99.4% without the counting qualification, and the overview misphrases it as a share of human players rather than games.
  - **Anchor (Experiments and Evaluation > Human Evaluation, `text`):**
    > In total, Five played 3,193 teams in 7,257 total games, winning 99.4%
  - **Anchor (Experiments and Evaluation > Human Evaluation (note on abandoned games), `footnote`):**
    > even abandoning games right after an unfavorable hero selection draft before the main game begins.
  - **Anchor (Experiments and Evaluation > Human Evaluation (note on abandoned games), `footnote`):**
    > \openaifive does not abandon games, so we count abandoned games as wins for \openaifive. These abandoned games (3140 of the 7215 wins)
  - **Anchor (Introduction, `text`):**
    > \openaifive won 99.4% of over 7000 games.
  - **Anchor (Experiments and Evaluation, `text`):**
    > and 99.4% of human players during a multi-day online showcase

### [HIGH] Wins in a restricted version are presented as wins in the full game (`tkt_15fe5bb0670d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Headline passages say that beating Team OG shows play at the highest level and superhuman performance. Elsewhere the paper states that its system used only 17 of the normal 117 heroes, omitted items that let a player control extra units at the same time, and left the order of item and ability purchases, courier control, and which items to keep in reserve to hand-written rules rather than the learned policy. It also received an organized list of game facts for the whole map at once, while a person must click around the map to gather the same facts, and the paper offers only its belief that this difference does not significantly bias the comparison. The result shows very strong play in the restricted version that was actually tested; the headline wording, without that qualification, claims more about the full game than the test covered.

**Evidence Anchors:**
- **Location:** Abstract (`text`)
> By defeating the \dota world champion (Team OG), \openaifive demonstrates that self-play reinforcement learning can achieve superhuman performance on a difficult task.
- **Location:** Dota section (`text`)
> \item Subset of 17 heroes --- in the normal game players select before the game one from a pool of 117 heroes to play; we support 17 of them.
- **Location:** Dota section (`text`)
> \item No support for items which allow a player to temporarily control multiple units at the same time (Illusion Rune, Helm of the Dominator, Manta Style, and Necronomicon).
- **Location:** Playing Dota using AI (`text`)
> Certain game mechanics were controlled by hand-scripted logic rather than the policy: the order in which heroes purchase items and abilities, control of the unique courier unit, and which items heroes keep in reserve.
- **Location:** Playing Dota using AI (`text`)
> the model does get to see all the information available simultaneously every time step, whereas a human needs to actively click to see various parts of the map and status modifiers.

**Math / Logic Trace:**

Only 17 / 117 = 14.5299% of the normal hero pool was supported; 100 / 117 = 85.4701% of heroes were absent. Four named item types that create extra controlled units were removed, and three listed decision areas (purchase order, courier control, reserve items) were hand-scripted rather than learned. A win in that restricted variant therefore does not, without qualification, identify performance in the full game with all heroes, all items, and all decisions learned. The limitations are acknowledged in the body of the paper, but the abstract-level claims of highest-level and superhuman play omit them.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Headline passages say that beating Team OG shows play at the highest level and superhuman performance. Elsewhere the paper states that its system used only 17 of the normal 117 heroes, omitted items that let a player control extra units at the same time, and left the order of item and ability purchases, courier control, and which items to keep in reserve to hand-written rules rather than the learned policy. It also received an organized list of game facts for the whole map at once, while a person must click around the map to gather the same facts, and the paper offers only its belief that this difference does not significantly bias the comparison. The result shows very strong play in the restricted version that was actually tested; the headline wording, without that qualification, claims more about the full game than the test covered.
  - **Anchor (Abstract, `text`):**
    > By defeating the \dota world champion (Team OG), \openaifive demonstrates that self-play reinforcement learning can achieve superhuman performance on a difficult task.
  - **Anchor (Dota section, `text`):**
    > \item Subset of 17 heroes --- in the normal game players select before the game one from a pool of 117 heroes to play; we support 17 of them.
  - **Anchor (Dota section, `text`):**
    > \item No support for items which allow a player to temporarily control multiple units at the same time (Illusion Rune, Helm of the Dominator, Manta Style, and Necronomicon).
  - **Anchor (Playing Dota using AI, `text`):**
    > Certain game mechanics were controlled by hand-scripted logic rather than the policy: the order in which heroes purchase items and abilities, control of the unique courier unit, and which items heroes keep in reserve.
  - **Anchor (Playing Dota using AI, `text`):**
    > the model does get to see all the information available simultaneously every time step, whereas a human needs to actively click to see various parts of the map and status modifiers.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified: only 17/117 = 14.5299% of the normal hero pool was supported (100 heroes absent), four named multi-unit items were unsupported, and three decision areas were hand-scripted rather than learned. The body discloses these restrictions, so the win is valid for the restricted variant actually contested, but abstract/introduction-level claims of defeating the world champions and achieving superhuman performance omit that variant scope. The whole-map simultaneous observation advantage is likewise only addressed by the authors' stated belief that it does not introduce significant bias, not by a main-text experiment. Consensus as scoped to the unqualified headline presentation, not as a denial of the restricted-variant result.
  - **Anchor (Abstract, `text`):**
    > By defeating the \dota world champion (Team OG), \openaifive demonstrates that self-play reinforcement learning can achieve superhuman performance on a difficult task.
  - **Anchor (Dota section, `text`):**
    > \item Subset of 17 heroes --- in the normal game players select before the game one from a pool of 117 heroes to play; we support 17 of them.
  - **Anchor (Dota section, `text`):**
    > \item No support for items which allow a player to temporarily control multiple units at the same time (Illusion Rune, Helm of the Dominator, Manta Style, and Necronomicon).
  - **Anchor (Playing Dota using AI, `text`):**
    > Certain game mechanics were controlled by hand-scripted logic rather than the policy: the order in which heroes purchase items and abilities, control of the unique courier unit, and which items heroes keep in reserve.
  - **Anchor (Playing Dota using AI, `text`):**
    > the model does get to see all the information available simultaneously every time step, whereas a human needs to actively click to see various parts of the map and status modifiers.

### [HIGH] Clean rerun cannot validate lossless surgery or the restart counterfactual (`tkt_72d15cff73ff`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper presents the from-scratch rerun as validation that surgery saved time and worked without loss of performance. But that rerun was done only after the original ten-month run, using the final game version, network design, code and settings that the original run itself had produced; the authors state that running it from the start was impossible without those lessons. No version of the agent was restarted at an actual change point for comparison, and the hypothetical restart curve in the surgery comparison figure simply assumes the learning curve would have been identical after every restart, even though each intermediate restart would only have needed to regain the skill reached at that earlier, simpler stage. The rerun also finished ahead of the surgery-trained agent, which the authors say plateaued at a weaker level than the from-scratch agent, the opposite pattern from a clean demonstration that nothing was lost, and that gap is entangled with the different end-of-training schedule. So the rerun shows the final recipe can beat the final surgery-trained agent; it does not isolate how much skill, if any, was lost or saved at each surgery, which is the claim it is presented as validating.

**Evidence Anchors:**
- **Location:** Experiments and Evaluation > Validating Surgery with cleanexpname (`text`)
> In order to validate the time and resources saved by our surgery method (see \autoref{sec:surgery}), we trained a second agent between May 18, 2019 and June 12, 2019, using only the final environment, model architecture, etc.
- **Location:** Experiments and Evaluation > Validating Surgery with cleanexpname (caption to the surgery comparison figure) (`text`)
> The ideal option would be to run \cleanexpname-like training from the very start, but this is impossible --- the \openaifive curve represents lessons learned that led to the final codebase, environment, etc., without which it would not be possible to train \cleanexpname.
- **Location:** Experiments and Evaluation > Validating Surgery with cleanexpname (caption to the surgery comparison figure) (`text`)
> skill (assuming pessimistically that the curve would be identical to \openaifive).
- **Location:** Training System > Continual Transfer via Surgery (`text`)
> Surgery enabled continuous training without loss in performance (see \autoref{fig:rerun-graphs}).
- **Location:** Experiments and Evaluation > Validating Surgery with cleanexpname (`text`)
> However, the model ultimately plateaued at a weaker skill level than the from-scratch model was able to achieve.
- **Location:** Experiments and Evaluation > Validating Surgery with cleanexpname (`text`)
> \cleanexpname continued to improve beyond \openaifive's skill, and reached over 98% winrate against the final version of \openaifive.

**Math / Logic Trace:**

Validation logic: to show surgery preserved performance and saved restart time, one needs either (a) skill measured immediately before and after each surgery in a common setting, or (b) a matched arm restarted at change points and trained to the same targets. The single rerun provides neither: it starts only at the end, with the final environment, architecture and hyperparameters that were themselves learned during the surgery trajectory (authors state the from-start version was impossible without those lessons), so any difference from the original agent combines surgery effects with final-recipe knowledge and schedule differences. The 40-month counterfactual additionally assumes every intermediate restart would have taken as long as retraining all the way to final skill (identical curve), although intermediate restarts would only have needed to reach intermediate skill in earlier, simpler versions of the task. The rerun beating the surgery-trained final agent, described as having plateaued weaker, is evidence of a cumulative gap relative to fresh final-recipe training, not evidence of zero loss.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper presents the from-scratch rerun as validation that surgery saved time and worked without loss of performance. But that rerun was done only after the original ten-month run, using the final game version, network design, code and settings that the original run itself had produced; the authors state that running it from the start was impossible without those lessons. No version of the agent was restarted at an actual change point for comparison, and the hypothetical restart curve in the surgery comparison figure simply assumes the learning curve would have been identical after every restart, even though each intermediate restart would only have needed to regain the skill reached at that earlier, simpler stage. The rerun also finished ahead of the surgery-trained agent, which the authors say plateaued at a weaker level than the from-scratch agent, the opposite pattern from a clean demonstration that nothing was lost, and that gap is entangled with the different end-of-training schedule. So the rerun shows the final recipe can beat the final surgery-trained agent; it does not isolate how much skill, if any, was lost or saved at each surgery, which is the claim it is presented as validating.
  - **Anchor (Experiments and Evaluation > Validating Surgery with cleanexpname, `text`):**
    > In order to validate the time and resources saved by our surgery method (see \autoref{sec:surgery}), we trained a second agent between May 18, 2019 and June 12, 2019, using only the final environment, model architecture, etc.
  - **Anchor (Experiments and Evaluation > Validating Surgery with cleanexpname (caption to the surgery comparison figure), `text`):**
    > The ideal option would be to run \cleanexpname-like training from the very start, but this is impossible --- the \openaifive curve represents lessons learned that led to the final codebase, environment, etc., without which it would not be possible to train \cleanexpname.
  - **Anchor (Experiments and Evaluation > Validating Surgery with cleanexpname (caption to the surgery comparison figure), `text`):**
    > skill (assuming pessimistically that the curve would be identical to \openaifive).
  - **Anchor (Training System > Continual Transfer via Surgery, `text`):**
    > Surgery enabled continuous training without loss in performance (see \autoref{fig:rerun-graphs}).
  - **Anchor (Experiments and Evaluation > Validating Surgery with cleanexpname, `text`):**
    > However, the model ultimately plateaued at a weaker skill level than the from-scratch model was able to achieve.
  - **Anchor (Experiments and Evaluation > Validating Surgery with cleanexpname, `text`):**
    > \cleanexpname continued to improve beyond \openaifive's skill, and reached over 98% winrate against the final version of \openaifive.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified, with scope narrowed to the validation logic. The paper frames the rerun as validating the time and resources saved by surgery and repeatedly states that surgery continued training without loss in performance, yet the rerun started only after the original run had finished, using only the final environment and architecture, and the caption admits that clean training from the very start would have been impossible without the lessons of the original curve. No pre- and post-surgery skill measurements in a common setting and no restart-at-an-actual-change-point arm are reported; the hypothetical restart panel instead assumes the identical curve, labelled pessimistic by the authors. The appendix's exact function-preservation argument covers only additive and architecture cases where equality can be enforced by construction; environment and game-version changes and the LSTM doubling are treated only approximately, and the main text itself states that the surgery-trained model plateaued at a weaker skill level than the from-scratch model and describes learning to continue without affecting final performance as future work. Those disclosures qualify and partly contradict the without-loss and validation framing rather than rebut it. This does not show surgery was useless; it shows the single final rerun, which finished ahead of the surgery-trained agent on a different end-of-training schedule, does not isolate per-surgery loss or validate the restart counterfactual.
  - **Anchor (Experiments and Evaluation > Validating Surgery with cleanexpname, `text`):**
    > In order to validate the time and resources saved by our surgery method (see \autoref{sec:surgery}), we trained a second agent between May 18, 2019 and June 12, 2019, using only the final environment, model architecture, etc.
  - **Anchor (Training System > Continual Transfer via Surgery, `text`):**
    > Surgery enabled continuous training without loss in performance (see \autoref{fig:rerun-graphs}).
  - **Anchor (Experiments and Evaluation > Validating Surgery with cleanexpname (caption to the surgery comparison figure), `text`):**
    > The ideal option would be to run \cleanexpname-like training from the very start, but this is impossible --- the \openaifive curve represents lessons learned that led to the final codebase, environment, etc., without which it would not be possible to train \cleanexpname.
  - **Anchor (Experiments and Evaluation > Validating Surgery with cleanexpname (caption to the surgery comparison figure), `text`):**
    > skill (assuming pessimistically that the curve would be identical to \openaifive).
  - **Anchor (Experiments and Evaluation > Validating Surgery with cleanexpname, `text`):**
    > However, the model ultimately plateaued at a weaker skill level than the from-scratch model was able to achieve.
  - **Anchor (Experiments and Evaluation > Validating Surgery with cleanexpname, `text`):**
    > \cleanexpname continued to improve beyond \openaifive's skill, and reached over 98% winrate against the final version of \openaifive.

### [MEDIUM] A single best-of-three sweep is treated as stronger proof than two games can provide (`tkt_a5e6d7b8f402`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The champion match finished 2-0, so only two games were played. Two wins cannot pin down how often the AI would win a single game against that particular opponent: even a team with an even chance in each game would sweep two straight 25% of the time, and the standard 95% range for its true per-game win chance after 2 wins in 2 games runs from about 16% to 100%. The paper itself notes that one showmatch does not prove broad understanding, yet its stronger wording says this result demonstrates play at the highest level. The thousands of public Arena games support dominance over the general player pool, but they do not give the same precision about this specific champion opponent.

**Evidence Anchors:**
- **Location:** Experiments and Evaluation > Human Evaluation (`text`)
> winning a best-of-three (2-0) and demonstrating that our system can learn to play at the highest levels of skill.
- **Location:** Experiments and Evaluation > Human Evaluation (`text`)
> While winning a single high-stakes showmatch against the world champion indicates a very high level of skill, it does not prove a broad understanding of the variety of challenges the human community can present.

**Math / Logic Trace:**

With 2 wins in 2 played games, the probability of a 2-0 sweep is p^2 for a true per-game win chance p: p=0.5 gives 0.2500, p=0.4 gives 0.1600, p=0.3 gives 0.0900, and p=0.2 gives 0.0400. The exact 95% interval for p after 2 successes in 2 trials is [0.1581, 1.0000] (lower bound = square root of 0.025). The 2-0 result is therefore consistent with anything from well below even odds to near-certain winning against OG specifically, so on its own it cannot demonstrate the highest level; it is one suggestive match, with the broader Arena evidence covering mainly non-champion opponents.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The champion match finished 2-0, so only two games were played. Two wins cannot pin down how often the AI would win a single game against that particular opponent: even a team with an even chance in each game would sweep two straight 25% of the time, and the standard 95% range for its true per-game win chance after 2 wins in 2 games runs from about 16% to 100%. The paper itself notes that one showmatch does not prove broad understanding, yet its stronger wording says this result demonstrates play at the highest level. The thousands of public Arena games support dominance over the general player pool, but they do not give the same precision about this specific champion opponent.
  - **Anchor (Experiments and Evaluation > Human Evaluation, `text`):**
    > winning a best-of-three (2-0) and demonstrating that our system can learn to play at the highest levels of skill.
  - **Anchor (Experiments and Evaluation > Human Evaluation, `text`):**
    > While winning a single high-stakes showmatch against the world champion indicates a very high level of skill, it does not prove a broad understanding of the variety of challenges the human community can present.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified as a minor, OG-specific statistical point: a 2-0 sweep is p^2 for a true per-game win chance p (p=0.5 gives 0.2500), and the exact 95% interval after 2 wins in 2 games is [0.1581, 1.0000], so those two games alone leave the long-run per-game rate against OG very uncertain. The authors' adjacent caveat about broad understanding and the broader Arena evidence against mostly non-champion opponents do not estimate that OG-specific rate, and do not cure the stronger wording that the 2-0 alone is demonstrating play at the highest levels. Consensus at minor impact, as scoped.
  - **Anchor (Experiments and Evaluation > Human Evaluation, `text`):**
    > winning a best-of-three (2-0) and demonstrating that our system can learn to play at the highest levels of skill.
  - **Anchor (Experiments and Evaluation > Human Evaluation, `text`):**
    > While winning a single high-stakes showmatch against the world champion indicates a very high level of skill, it does not prove a broad understanding of the variety of challenges the human community can present.

### [MEDIUM] Over-98% winrate reported without a game count at an outcome-dependent stopping point (`tkt_bc7f17a6f248`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** For the key rerun result the paper gives only that the clean agent reached over 98% wins against the final original agent, with no number of head-to-head games, win-loss split, or uncertainty range, and it says training was ceased at that point before the settings had been fully annealed to their final values. A percentage without its denominator cannot be audited: as the verification script shows, 49 wins in 50 games and 980 wins in 1,000 games both give 98% but their 95% Wilson ranges run from about 0.90 to 0.97 at the lower end. Stopping as soon as a monitored score crosses a target also makes the reported value a selected crossing snapshot rather than a measurement at a pre-set final checkpoint. This does not overturn the direction of the result — even the small-sample cases above still favour the rerun — but the exact 'over 98%' figure, the paper's sole quantitative endpoint for the rerun comparison, is unverifiable as reported.

**Evidence Anchors:**
- **Location:** Experiments and Evaluation > Validating Surgery with cleanexpname (`text`)
> \cleanexpname continued to improve beyond \openaifive's skill, and reached over 98% winrate against the final version of \openaifive.
- **Location:** Experiments and Evaluation > Validating Surgery with cleanexpname (`text`)
> We wanted to validate that our final code and hyperparameters would reproduce \openaifive performance, so we ceased training at that point.
- **Location:** Experiments and Evaluation > Validating Surgery with cleanexpname (`text`)
> We believe \cleanexpname would have continued improving, both because of its upward trend and because we had yet to fully anneal hyperparameters like learning rate and horizon to their final \openaifive settings.

**Math / Logic Trace:**

Reported rate = 0.98 with undisclosed denominator n. Wilson 95% intervals for exactly 98% observed wins: n=50 (49 wins) [0.8950, 0.9965]; n=100 (98) [0.9300, 0.9945]; n=500 (490) [0.9636, 0.9891]; n=1000 (980) [0.9693, 0.9870] (script output). The smallest sample that can be strictly over 98% at all is 50 wins in 51 games. Because training was ceased at the crossing point rather than at a pre-set checkpoint with a pre-set evaluation size, the reported crossing value is also subject to selection (first-crossing) optimism. Hence precision of the headline endpoint cannot be assessed from the paper, although the sign of the comparison (rerun ahead) survives these illustrative sample sizes.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** For the key rerun result the paper gives only that the clean agent reached over 98% wins against the final original agent, with no number of head-to-head games, win-loss split, or uncertainty range, and it says training was ceased at that point before the settings had been fully annealed to their final values. A percentage without its denominator cannot be audited: as the verification script shows, 49 wins in 50 games and 980 wins in 1,000 games both give 98% but their 95% Wilson ranges run from about 0.90 to 0.97 at the lower end. Stopping as soon as a monitored score crosses a target also makes the reported value a selected crossing snapshot rather than a measurement at a pre-set final checkpoint. This does not overturn the direction of the result — even the small-sample cases above still favour the rerun — but the exact 'over 98%' figure, the paper's sole quantitative endpoint for the rerun comparison, is unverifiable as reported.
  - **Anchor (Experiments and Evaluation > Validating Surgery with cleanexpname, `text`):**
    > \cleanexpname continued to improve beyond \openaifive's skill, and reached over 98% winrate against the final version of \openaifive.
  - **Anchor (Experiments and Evaluation > Validating Surgery with cleanexpname, `text`):**
    > We wanted to validate that our final code and hyperparameters would reproduce \openaifive performance, so we ceased training at that point.
  - **Anchor (Experiments and Evaluation > Validating Surgery with cleanexpname, `text`):**
    > We believe \cleanexpname would have continued improving, both because of its upward trend and because we had yet to fully anneal hyperparameters like learning rate and horizon to their final \openaifive settings.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified as a minor reporting flaw only. The sole over-98% statement gives no direct head-to-head game count, win-loss split or uncertainty interval in the main text, and the TrueSkill appendix does not state that this specific winrate against the final version was derived from its 750-games-against-the-reference-pool logging with any particular denominator. I reproduced the Wilson intervals for exactly 98% observed wins: 49/50 gives [0.8950, 0.9965], 98/100 gives [0.9300, 0.9945], 490/500 gives [0.9636, 0.9891] and 980/1000 gives [0.9693, 0.9870], so the direction favouring the rerun survives these illustrative sample sizes but the exact over-98% precision is unverifiable as reported. The text also says training was ceased at that point, before hyperparameters had been fully annealed, so the figure is an outcome-contingent crossing snapshot rather than a measurement at a pre-set final checkpoint with a pre-set evaluation size. The ticket correctly does not claim the rerun failed to move ahead.
  - **Anchor (Experiments and Evaluation > Validating Surgery with cleanexpname, `text`):**
    > \cleanexpname continued to improve beyond \openaifive's skill, and reached over 98% winrate against the final version of \openaifive.
  - **Anchor (Experiments and Evaluation > Validating Surgery with cleanexpname, `text`):**
    > We wanted to validate that our final code and hyperparameters would reproduce \openaifive performance, so we ceased training at that point.
  - **Anchor (Experiments and Evaluation > Validating Surgery with cleanexpname, `text`):**
    > We believe \cleanexpname would have continued improving, both because of its upward trend and because we had yet to fully anneal hyperparameters like learning rate and horizon to their final \openaifive settings.
  - **Verification Command (`analysis`):** `python3 -c "import math; z=1.959964; f=lambda w,g: ((w/g+z*z/(2*g)-z*math.sqrt((w/g)*(1-w/g)/g+z*z/(4*g*g)))/(1+z*z/g),(w/g+z*z/(2*g)+z*math.sqrt((w/g)*(1-w/g)/g+z*z/(4*g*g)))/(1+z*z/g)); print([(g,round(0.98*g),f(round(0.98*g),g)) for g in (50,100,500,1000)])"` (exit `0` — games=50 wins=49 Wilson95=[0.8950, 0.9965]; games=100 wins=98 Wilson95=[0.9300, 0.9945]; games=500 wins=490 Wilson95=[0.9636, 0.9891]; games=1000 wins=980 Wilson95=[0.9693, 0.9870])

### [MEDIUM] Forty-month counterfactual inputs conflict with the paper's own surgery list and rerun dates (`tkt_ce7622ab33c8`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The 40-month headline is simple arithmetic: twenty major surgeries times the rerun's stated two months. The paper's own appendix surgery list, described as all successful surgeries and major environment changes, contains fifteen dated changes after the opening start row, not twenty, and the main text dates the rerun 18 May to 12 June 2019 (25 days) while also calling it two months, whereas the appendix compute note dates it 18 May to 12 July 2019 (55 days). Using the listed fifteen changes gives 30 months at two months each, or about 27 months at 55 days each — still well above the actual ten months, but roughly a quarter to a third below the headline. The pace is also described inconsistently, as about one surgery per two weeks and as changing the environment every week, which over the roughly 42-week original run would imply about forty-two changes rather than twenty. The direction of the saving survives these corrections; the precise 40-month figure does not follow from the paper's own list and dates.

**Evidence Anchors:**
- **Location:** Experiments and Evaluation > Validating Surgery with cleanexpname (`text`)
> As a naive comparison, if we had trained from scratch after each of our twenty major surgeries, the project would have taken 40 months instead of 10 (in practice we likely would have made fewer changes).
- **Location:** Experiments and Evaluation > Validating Surgery with cleanexpname (`text`)
> \cleanexpname took 2 months and $150\pm5$ \pflopsday\ of compute (see \autoref{fig:rerun-graphs}).
- **Location:** Experiments and Evaluation > Validating Surgery with cleanexpname (`text`)
> In order to validate the time and resources saved by our surgery method (see \autoref{sec:surgery}), we trained a second agent between May 18, 2019 and June 12, 2019, using only the final environment, model architecture, etc.
- **Location:** Training System > Continual Transfer via Surgery (`text`)
> In the end, we performed over twenty surgeries (along with many unsuccessful surgery attempts) over the ten-month lifetime of \openaifive (see \autoref{table:list-surgeries} in \autoref{appendix:surgery} for a full list).
- **Location:** Experiments and Evaluation > Validating Surgery with cleanexpname (`text`)
> This process of surgery successfully allowed us to change the environment every week.
- **Location:** Appendix > Compute Usage (`appendix`, file `raw/latex/section-compute.tex`)
> between May 18th and July 12th, 2019.
- **Location:** Appendix > Surgery (table list-surgeries caption) (`appendix`, file `raw/latex/section-surgery-details.tex`)
> All successful surgeries and major environment changes performed during the training of \openaifive.

**Math / Logic Trace:**

Claimed: 20 restarts x 2 months = 40 months. Appendix surgery list post-start dated rows = 15 (script enumerates the 15 dates), so 15 x 2 = 30 months. Rerun span: main-text dates 2019-05-18 to 2019-06-12 = 25 days, not 2 months; appendix compute dates 2019-05-18 to 2019-07-12 = 55 days = 1.81 months. At 55 days, 15 restarts = 825 days = 27.10 months and even 20 restarts = 36.14 months, both below 40; at the main-text 25 days the figures fall to 12.32 and 16.43 months. Frequency check: original run 2018-06-30 to 2019-04-22 = 296 days = 42.29 weeks; 20 surgeries imply 2.11 weeks each, contradicting 'every week' (which would imply about 42 changes). All inputs are hardcoded in the verification script; month = 365.25/12 days.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The 40-month headline is simple arithmetic: twenty major surgeries times the rerun's stated two months. The paper's own appendix surgery list, described as all successful surgeries and major environment changes, contains fifteen dated changes after the opening start row, not twenty, and the main text dates the rerun 18 May to 12 June 2019 (25 days) while also calling it two months, whereas the appendix compute note dates it 18 May to 12 July 2019 (55 days). Using the listed fifteen changes gives 30 months at two months each, or about 27 months at 55 days each — still well above the actual ten months, but roughly a quarter to a third below the headline. The pace is also described inconsistently, as about one surgery per two weeks and as changing the environment every week, which over the roughly 42-week original run would imply about forty-two changes rather than twenty. The direction of the saving survives these corrections; the precise 40-month figure does not follow from the paper's own list and dates.
  - **Anchor (Experiments and Evaluation > Validating Surgery with cleanexpname, `text`):**
    > As a naive comparison, if we had trained from scratch after each of our twenty major surgeries, the project would have taken 40 months instead of 10 (in practice we likely would have made fewer changes).
  - **Anchor (Experiments and Evaluation > Validating Surgery with cleanexpname, `text`):**
    > \cleanexpname took 2 months and $150\pm5$ \pflopsday\ of compute (see \autoref{fig:rerun-graphs}).
  - **Anchor (Experiments and Evaluation > Validating Surgery with cleanexpname, `text`):**
    > In order to validate the time and resources saved by our surgery method (see \autoref{sec:surgery}), we trained a second agent between May 18, 2019 and June 12, 2019, using only the final environment, model architecture, etc.
  - **Anchor (Training System > Continual Transfer via Surgery, `text`):**
    > In the end, we performed over twenty surgeries (along with many unsuccessful surgery attempts) over the ten-month lifetime of \openaifive (see \autoref{table:list-surgeries} in \autoref{appendix:surgery} for a full list).
  - **Anchor (Experiments and Evaluation > Validating Surgery with cleanexpname, `text`):**
    > This process of surgery successfully allowed us to change the environment every week.
  - **Anchor (Appendix > Compute Usage, `appendix`, `raw/latex/section-compute.tex`):**
    > between May 18th and July 12th, 2019.
  - **Anchor (Appendix > Surgery (table list-surgeries caption), `appendix`, `raw/latex/section-surgery-details.tex`):**
    > All successful surgeries and major environment changes performed during the training of \openaifive.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified on the paper's own printed inputs, with the ticket's own caveat preserved that the direction of the saving survives. The 40-month figure is 20 restarts times the stated 2 months, but the appendix table described as all successful surgeries and major environment changes contains 15 dated post-start rows in the compiled paper (the remaining rows are commented out), not over twenty as the main text claims while pointing to that table for a full list. The rerun dates also conflict internally: the main text dates give May 18 to June 12, 2019 (25 days) while calling the run 2 months, whereas the appendix compute note dates it May 18 to July 12, 2019 (55 days, about 1.81 months). Hence 15 restarts at the stated 2 months give 30 months, and at the appendix span give about 27.1 months, both materially below the 40-month headline even though still well above 10 months. The every-week pace statement is looser than the every 1-2 weeks statement and is not needed for this conclusion. The authors' naive-comparison caveat limits how precise a claim they make, but it does not reconcile the count and date conflicts in the inputs to the headline figure.
  - **Anchor (Experiments and Evaluation > Validating Surgery with cleanexpname, `text`):**
    > As a naive comparison, if we had trained from scratch after each of our twenty major surgeries, the project would have taken 40 months instead of 10 (in practice we likely would have made fewer changes).
  - **Anchor (Experiments and Evaluation > Validating Surgery with cleanexpname, `text`):**
    > \cleanexpname took 2 months and $150\pm5$ \pflopsday\ of compute (see \autoref{fig:rerun-graphs}).
  - **Anchor (Experiments and Evaluation > Validating Surgery with cleanexpname, `text`):**
    > In order to validate the time and resources saved by our surgery method (see \autoref{sec:surgery}), we trained a second agent between May 18, 2019 and June 12, 2019, using only the final environment, model architecture, etc.
  - **Anchor (Training System > Continual Transfer via Surgery, `text`):**
    > In the end, we performed over twenty surgeries (along with many unsuccessful surgery attempts) over the ten-month lifetime of \openaifive (see \autoref{table:list-surgeries} in \autoref{appendix:surgery} for a full list).
  - **Anchor (Experiments and Evaluation > Validating Surgery with cleanexpname, `text`):**
    > This timeframe is significantly longer than the frequency of our surgery changes (which happened every 1-2 weeks).
  - **Anchor (Experiments and Evaluation > Validating Surgery with cleanexpname, `text`):**
    > This process of surgery successfully allowed us to change the environment every week.
  - **Anchor (Appendix > Compute Usage, `appendix`, `raw/latex/section-compute.tex`):**
    > between May 18th and July 12th, 2019.
  - **Anchor (Appendix > Surgery (table list-surgeries caption), `appendix`, `raw/latex/section-surgery-details.tex`):**
    > All successful surgeries and major environment changes performed during the training of \openaifive.
  - **Verification Command (`analysis`):** `python3 -c "from datetime import date; print((date(2019,6,12)-date(2019,5,18)).days,(date(2019,7,12)-date(2019,5,18)).days,15*2,20*2,15*55/(365.25/12),20*55/(365.25/12))"` (exit `0` — main-text span 25 days; appendix span 55 days; 15x2=30 months and 20x2=40 months; at 55 days per restart 15 restarts=27.10 months and 20 restarts=36.14 months)

### [LOW] Reaction-time comparison mixes unlike ways of seeing and acting (`tkt_0bd8a5600010`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** After calling reaction time the key measure of human skill in this game, the paper gives 217 milliseconds for the AI and about 250 milliseconds for typical human visual reaction, while admitting that reliable data on professional players are hard to find. The comparison is not like-for-like: the AI receives organized game facts for the whole map at once and acts every fourth video frame, about every 133 milliseconds, whereas a person must look around the screen and click to collect the same information. The 217-millisecond figure may describe the AI's own internal pipeline, but this passage does not establish that the AI reacts faster than professional players responding inside the actual game.

**Evidence Anchors:**
- **Location:** Experiments and Evaluation > Human Evaluation (`text`)
> \openaifive can react to a game event in 217ms on average.
- **Location:** Experiments and Evaluation > Human Evaluation (`text`)
> It is difficult to find reliable data on \dota professionals' reaction times, but typical human visual reaction time is approximately 250ms\cite{jain2015reaction}.
- **Location:** Playing Dota using AI (`text`)
> Although the \dota engine runs at 30 frames per second, \openaifive only acts on every 4th frame which we call a {\it timestep}.
- **Location:** Playing Dota using AI (`text`)
> the model does get to see all the information available simultaneously every time step, whereas a human needs to actively click to see various parts of the map and status modifiers.

**Math / Logic Trace:**

The arithmetic is possible but the comparison is mismatched. At 30 frames per second acting every 4th frame, one action step is 1000 x 4 / 30 = 133.3333 milliseconds, so 217 milliseconds is 1.6275 action steps (plus any pipeline delay) rather than a direct observation-to-response measure comparable to a person's. The stated gap to the generic human figure is 250 - 217 = 33 milliseconds, i.e. 13.2000% below 250. No professional-player in-game reaction benchmark is supplied (the paper says such data are difficult to find), and the AI's whole-map-at-once input differs from a human's click-to-inspect input, so the passage cannot support a like-for-like claim about beating professional reaction times.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** After calling reaction time the key measure of human skill in this game, the paper gives 217 milliseconds for the AI and about 250 milliseconds for typical human visual reaction, while admitting that reliable data on professional players are hard to find. The comparison is not like-for-like: the AI receives organized game facts for the whole map at once and acts every fourth video frame, about every 133 milliseconds, whereas a person must look around the screen and click to collect the same information. The 217-millisecond figure may describe the AI's own internal pipeline, but this passage does not establish that the AI reacts faster than professional players responding inside the actual game.
  - **Anchor (Experiments and Evaluation > Human Evaluation, `text`):**
    > \openaifive can react to a game event in 217ms on average.
  - **Anchor (Experiments and Evaluation > Human Evaluation, `text`):**
    > It is difficult to find reliable data on \dota professionals' reaction times, but typical human visual reaction time is approximately 250ms\cite{jain2015reaction}.
  - **Anchor (Playing Dota using AI, `text`):**
    > Although the \dota engine runs at 30 frames per second, \openaifive only acts on every 4th frame which we call a {\it timestep}.
  - **Anchor (Playing Dota using AI, `text`):**
    > the model does get to see all the information available simultaneously every time step, whereas a human needs to actively click to see various parts of the map and status modifiers.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified as a minor implied-comparison flaw: the gap is 250 - 217 = 33 ms (13.2000% below the generic figure), and one action step is 1000*4/30 = 133.3333 ms, so 217 ms is 1.6275 action steps. The paper hedges that reliable professional data are difficult to find and cites a typical human visual figure instead, which confirms there is no professional in-game benchmark; it does not make the comparison like-for-like, given the AI receives whole-map information simultaneously while a human must click to inspect, and acts on a discrete every-fourth-frame cadence. Consensus as scoped: the passage does not establish faster reactive performance than professional players inside the actual game.
  - **Anchor (Experiments and Evaluation > Human Evaluation, `text`):**
    > \openaifive can react to a game event in 217ms on average.
  - **Anchor (Experiments and Evaluation > Human Evaluation, `text`):**
    > It is difficult to find reliable data on \dota professionals' reaction times, but typical human visual reaction time is approximately 250ms\cite{jain2015reaction}.
  - **Anchor (Playing Dota using AI, `text`):**
    > Although the \dota engine runs at 30 frames per second, \openaifive only acts on every 4th frame which we call a {\it timestep}.
  - **Anchor (Playing Dota using AI, `text`):**
    > the model does get to see all the information available simultaneously every time step, whereas a human needs to actively click to see various parts of the map and status modifiers.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (3)

### [HIGH] Batch-size speedup is confounded by untuned settings and is not a total-compute efficiency gain (`tkt_ca70f81fe611`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper reports that a 983k batch reached the early TrueSkill 175 mark about 2.5 times faster, in training versions, than a 123k baseline, and converts that into an expected five months instead of two for the full Final Experiment. That comparison held the learning rate and other settings fixed at the small-scale baseline values for every batch size; the authors disclose they did not tune settings separately for each batch size, and the appendix says this was because they lacked the resources to optimise hyperparameters at each size. Batch size and settings therefore move together, so the 2.5-fold number measures one untuned combination, not the causal effect of batch size alone, and the direction of the bias is unknown because the cited large-batch literature stresses that learning-rate tuning is what makes strong scaling possible. The speed measure is also in versions, with roughly eight times as many machines for the large batch, so reaching the same mark took about 3.2 times as many total timesteps (script-verified below): faster on the wall clock only by spending far more compute, which contradicts the figure caption's claim that higher speedup means training was both faster and more efficient. Finally, the factor was read at an arbitrary early threshold in roughly one-week runs at one-eighth scale, while the paper itself says the speedup appears to grow with TrueSkill and may change later; applying the single early 2.5 factor to the whole two-month run is an extrapolation, not a measurement.

**Evidence Anchors:**
- **Location:** Experiments and Evaluation > Data Quality (caption to the batch-size, staleness and sample-reuse figure) (`text`)
> we ran multiple training runs varying only that parameter
- **Location:** Experiments and Evaluation > Batch Size (`text`)
> in this ablation study we did not tune hyperparameters such as learning rate separately for each batch size.
- **Location:** Experiments and Evaluation > Batch Size (`text`)
> \cleanexpname's batch size (983k time steps) had a speedup factor of around 2.5x over the baseline batch size (123k)
- **Location:** Experiments and Evaluation > Data Quality (caption to the batch-size, staleness and sample-reuse figure) (`text`)
> Higher speedup means that training was faster and more efficient.
- **Location:** Experiments and Evaluation > Data Quality (caption to the batch-size, staleness and sample-reuse figure) (`text`)
> These runs cover early training (approximately one week) at small scale (8x smaller than \cleanexpname).
- **Location:** Experiments and Evaluation > Batch Size (`text`)
> we might expect to wait 5 months for the same result
- **Location:** Experiments and Evaluation > Data Quality (caption to the batch-size, staleness and sample-reuse figure) (`text`)
> These four thresholds are chosen arbitrarily; a few are omitted when the uncertainties are too large
- **Location:** Appendix > Scale and Data Quality Ablation Details > Batch Size (`appendix`, file `raw/latex/section-substudies.tex`)
> Because we do not have the resources to separately optimize these hyperparameters at each individual batch size, we keep all other hyperparameters fixed to those listed under ``baseline'' in \autoref{table:hyperparams}.

**Math / Logic Trace:**

Batch ratio = 983/123 = 7.9919. Reported speedup in versions at TrueSkill 175 = 2.5, implying a power-law exponent of ln(2.5)/ln(7.9919) = 0.4409, i.e. strongly sublinear. Total timesteps to the same threshold scale as batch size times versions needed, so large/small = 7.9919/2.5 = 3.1967: the large batch consumed about 3.2 times more samples and compute to reach the same early mark, directly contradicting 'faster and more efficient' if efficiency means total compute. The wall-clock conversion 2 months x 2.5 = 5 months additionally assumes (i) the version-time ratio stays 2.5 from TrueSkill 175 to final skill, although the text says the factor appears to increase with TrueSkill and may change later in training, and (ii) one-week, one-eighth-scale, fixed-baseline-hyperparameter runs transfer to the two-month full-scale run whose learning rate and horizon were annealed. Because learning rate was fixed at the baseline value (5e-5 in the baseline table) for all batch sizes, the estimand is 'batch size at baseline settings', not the batch-size scaling effect with settings optimised per size; the signed bias from not tuning is unidentified from the reported runs.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper reports that a 983k batch reached the early TrueSkill 175 mark about 2.5 times faster, in training versions, than a 123k baseline, and converts that into an expected five months instead of two for the full Final Experiment. That comparison held the learning rate and other settings fixed at the small-scale baseline values for every batch size; the authors disclose they did not tune settings separately for each batch size, and the appendix says this was because they lacked the resources to optimise hyperparameters at each size. Batch size and settings therefore move together, so the 2.5-fold number measures one untuned combination, not the causal effect of batch size alone, and the direction of the bias is unknown because the cited large-batch literature stresses that learning-rate tuning is what makes strong scaling possible. The speed measure is also in versions, with roughly eight times as many machines for the large batch, so reaching the same mark took about 3.2 times as many total timesteps (script-verified below): faster on the wall clock only by spending far more compute, which contradicts the figure caption's claim that higher speedup means training was both faster and more efficient. Finally, the factor was read at an arbitrary early threshold in roughly one-week runs at one-eighth scale, while the paper itself says the speedup appears to grow with TrueSkill and may change later; applying the single early 2.5 factor to the whole two-month run is an extrapolation, not a measurement.
  - **Anchor (Experiments and Evaluation > Data Quality (caption to the batch-size, staleness and sample-reuse figure), `text`):**
    > we ran multiple training runs varying only that parameter
  - **Anchor (Experiments and Evaluation > Batch Size, `text`):**
    > in this ablation study we did not tune hyperparameters such as learning rate separately for each batch size.
  - **Anchor (Experiments and Evaluation > Batch Size, `text`):**
    > \cleanexpname's batch size (983k time steps) had a speedup factor of around 2.5x over the baseline batch size (123k)
  - **Anchor (Experiments and Evaluation > Data Quality (caption to the batch-size, staleness and sample-reuse figure), `text`):**
    > Higher speedup means that training was faster and more efficient.
  - **Anchor (Experiments and Evaluation > Data Quality (caption to the batch-size, staleness and sample-reuse figure), `text`):**
    > These runs cover early training (approximately one week) at small scale (8x smaller than \cleanexpname).
  - **Anchor (Experiments and Evaluation > Batch Size, `text`):**
    > we might expect to wait 5 months for the same result
  - **Anchor (Experiments and Evaluation > Data Quality (caption to the batch-size, staleness and sample-reuse figure), `text`):**
    > These four thresholds are chosen arbitrarily; a few are omitted when the uncertainties are too large
  - **Anchor (Appendix > Scale and Data Quality Ablation Details > Batch Size, `appendix`, `raw/latex/section-substudies.tex`):**
    > Because we do not have the resources to separately optimize these hyperparameters at each individual batch size, we keep all other hyperparameters fixed to those listed under ``baseline'' in \autoref{table:hyperparams}.

### [HIGH] Sample-reuse test changed game diversity as well as reuse, and its top setting measured 6.3 not 8 (`tkt_f31011c30440`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The main text attributes a factor-of-two slowdown, and failure at the top setting, to reusing each sample 2-3 times and 8 times. The appendix shows the manipulation was different: sample reuse was raised by cutting the number of rollout workers by factors of 2, 4 and 8 while keeping optimisers fixed, which also cuts the number of simultaneous games and therefore the diversity of training games; the authors themselves flag that diversity effect. The design therefore cannot separate 'the same data was reused more' from 'training saw fewer, more correlated games', yet the main figure caption says the runs varied only that one parameter. The labels are also targets rather than measurements: the run described in the main text as reuse 8 measured about 6.3, and the doubled-rollout run labelled 0.5 measured 0.57 (script below). And because batches are sampled randomly from a buffer, a measured average reuse of 1 does not mean each sample was used once; the appendix notes many samples are used twice and some not at all, so the labelled settings are averages over overlapping distributions, not uniform reuse counts. The direction of the reuse result is large in the figures, but the paper's specific attribution and the '8 times' figure are not what was measured.

**Evidence Anchors:**
- **Location:** Experiments and Evaluation > Data Quality (`text`)
> we see that reusing the same data even 2-3 times can cause a factor of two slowdown, and reusing it 8 times may prevent the learning of a competent policy altogether
- **Location:** Experiments and Evaluation > Data Quality (caption to the batch-size, staleness and sample-reuse figure) (`text`)
> we ran multiple training runs varying only that parameter
- **Location:** Appendix > Scale and Data Quality Ablation Details > Sample Quality - Sampling and Sample Reuse (`appendix`, file `raw/latex/section-substudies.tex`)
> so we vary this rate by changing the number of rollout CPU workers and forward pass GPUs while keeping the number of optimizers and everything else fixed.
- **Location:** Appendix > Scale and Data Quality Ablation Details > Sample Quality - Sampling and Sample Reuse (`appendix`, file `raw/latex/section-substudies.tex`)
> To measure the effect of sample reuse we reduced the number of rollouts by 2, 4, and 8x to induce higher sample reuse.
- **Location:** Appendix > Scale and Data Quality Ablation Details > Sample Quality - Sampling and Sample Reuse (`appendix`, file `raw/latex/section-substudies.tex`)
> These adjustments yielded sample reuse measurements between 0.57 and 6.3
- **Location:** Appendix > Scale and Data Quality Ablation Details > Sample Quality - Sampling and Sample Reuse (`appendix`, file `raw/latex/section-substudies.tex`)
> It is important to highlight that adjusting the number of rollouts directly affects the number of simultaneous games being played, which affects the diversity of games that are used for training.
- **Location:** Appendix > Scale and Data Quality Ablation Details > Sample Quality - Sampling and Sample Reuse (caption to the sample-reuse figure) (`appendix`, file `raw/latex/section-substudies.tex`)
> the run with 1/8th as many rollout workers (sample reuse around 6.3), seems to have converged to less than 75 \trueskillname
- **Location:** Appendix > Scale and Data Quality Ablation Details > Sample Quality - Sampling and Sample Reuse (`appendix`, file `raw/latex/section-substudies.tex`)
> sample reuse 1 just means that on \emph{average} each sample is used once, but in fact many samples are used twice, and some not used at all.

**Math / Logic Trace:**

Manipulation check: labelled top setting 8.0 vs measured 6.3 gives ratio 0.7875, i.e. 21.3% below the value quoted in the main text; labelled low setting 0.5 vs measured 0.57 is 14% above label (script). Causal check: reuse was induced only by scaling rollout workers down by 2x, 4x and 8x at fixed optimiser count, so simultaneous games (and hence game diversity and sample correlation) scale down by the same factors (1/2, 1/4, 1/8) together with reuse; no arm holds diversity fixed while varying reuse (e.g. by re-consuming a fixed buffer), so the reuse coefficient is not identified separately from diversity. Distribution check: with random buffer sampling, mean reuse r is an average over a count distribution (reuse 1 still includes samples used twice and samples used zero times, per the appendix), so statements of the form 'each sample is used 8 times' overstate what the treatment was, independent of the 6.3-vs-8 discrepancy.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The main text attributes a factor-of-two slowdown, and failure at the top setting, to reusing each sample 2-3 times and 8 times. The appendix shows the manipulation was different: sample reuse was raised by cutting the number of rollout workers by factors of 2, 4 and 8 while keeping optimisers fixed, which also cuts the number of simultaneous games and therefore the diversity of training games; the authors themselves flag that diversity effect. The design therefore cannot separate 'the same data was reused more' from 'training saw fewer, more correlated games', yet the main figure caption says the runs varied only that one parameter. The labels are also targets rather than measurements: the run described in the main text as reuse 8 measured about 6.3, and the doubled-rollout run labelled 0.5 measured 0.57 (script below). And because batches are sampled randomly from a buffer, a measured average reuse of 1 does not mean each sample was used once; the appendix notes many samples are used twice and some not at all, so the labelled settings are averages over overlapping distributions, not uniform reuse counts. The direction of the reuse result is large in the figures, but the paper's specific attribution and the '8 times' figure are not what was measured.
  - **Anchor (Experiments and Evaluation > Data Quality, `text`):**
    > we see that reusing the same data even 2-3 times can cause a factor of two slowdown, and reusing it 8 times may prevent the learning of a competent policy altogether
  - **Anchor (Experiments and Evaluation > Data Quality (caption to the batch-size, staleness and sample-reuse figure), `text`):**
    > we ran multiple training runs varying only that parameter
  - **Anchor (Appendix > Scale and Data Quality Ablation Details > Sample Quality - Sampling and Sample Reuse, `appendix`, `raw/latex/section-substudies.tex`):**
    > so we vary this rate by changing the number of rollout CPU workers and forward pass GPUs while keeping the number of optimizers and everything else fixed.
  - **Anchor (Appendix > Scale and Data Quality Ablation Details > Sample Quality - Sampling and Sample Reuse, `appendix`, `raw/latex/section-substudies.tex`):**
    > To measure the effect of sample reuse we reduced the number of rollouts by 2, 4, and 8x to induce higher sample reuse.
  - **Anchor (Appendix > Scale and Data Quality Ablation Details > Sample Quality - Sampling and Sample Reuse, `appendix`, `raw/latex/section-substudies.tex`):**
    > These adjustments yielded sample reuse measurements between 0.57 and 6.3
  - **Anchor (Appendix > Scale and Data Quality Ablation Details > Sample Quality - Sampling and Sample Reuse, `appendix`, `raw/latex/section-substudies.tex`):**
    > It is important to highlight that adjusting the number of rollouts directly affects the number of simultaneous games being played, which affects the diversity of games that are used for training.
  - **Anchor (Appendix > Scale and Data Quality Ablation Details > Sample Quality - Sampling and Sample Reuse (caption to the sample-reuse figure), `appendix`, `raw/latex/section-substudies.tex`):**
    > the run with 1/8th as many rollout workers (sample reuse around 6.3), seems to have converged to less than 75 \trueskillname
  - **Anchor (Appendix > Scale and Data Quality Ablation Details > Sample Quality - Sampling and Sample Reuse, `appendix`, `raw/latex/section-substudies.tex`):**
    > sample reuse 1 just means that on \emph{average} each sample is used once, but in fact many samples are used twice, and some not used at all.

### [MEDIUM] Long-horizon experiment does not show accurate credit assignment over 6-12 minutes (`tkt_5ae9ec14c29a`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper defines a reward horizon from the discount factor alone, T over (1 minus gamma) with T equal to 0.133 seconds, resumes an already highly trained agent at longer horizons, observes higher win rates against the agent it resumed from, and concludes the optimiser could accurately assign credit over long time scales and learn actions maximising rewards 6-12 minutes ahead. That derivation omits the paper's own advantage-smoothing parameter: with GAE lambda equal to 0.95, the direct weight given to a reward when scoring an earlier action decays as (gamma times lambda) to the power of the steps in between, giving a trace horizon of only about 2.6 seconds, and quadrupling the nominal discount horizon from 180 to 720 seconds changes that direct trace horizon by only about one percent (script below). Long-range influence could still arrive indirectly through the bootstrapped value network, but then win rate alone cannot show that credit was assigned accurately at 6-12 minutes rather than the change in discount simply shifting the value targets, the effective objective and optimisation variance for a pre-trained agent. The caption itself expects long-horizon planning to be present in the skilled resumed agent but not in from-scratch agents, so the experiment also cannot support a general claim about learning long-horizon credit assignment from scratch. No game counts, replicates or credit-assignment measure are reported for this panel.

**Evidence Anchors:**
- **Location:** Experiments and Evaluation > Long term credit assignment (`text`)
> we study the time horizon over which our agent discounts rewards, defined as
- **Location:** Experiments and Evaluation > Long term credit assignment (`text`)
> Here $\gamma$ is the discount factor \cite{schulman2016gae} and $T$ is the real game time corresponding to each step (0.133 seconds).
- **Location:** Experiments and Evaluation > Long term credit assignment (caption to the horizon figure) (`text`)
> We resume training from a trained agent using different horizons (we expect long-horizon planning to be present in highly-skilled agents, but not from-scratch agents).
- **Location:** Experiments and Evaluation > Long term credit assignment (caption to the horizon figure) (`text`)
> The base agent was trained with a horizon of 180 seconds ($\gamma=0.9993$), and we include as a baseline continued training at horizon 180s.
- **Location:** Experiments and Evaluation > Long term credit assignment (`text`)
> we see that resuming training a skilled agent using a longer horizon makes it perform better, up to the longest horizons we explored (6-12 minutes).
- **Location:** Experiments and Evaluation > Long term credit assignment (`text`)
> This implies that our optimization was capable of accurately assigning credit over long time scales, and capable of learning policies and actions which maximize rewards 6-12 minutes into the future.
- **Location:** Training System (discussion of generalised advantage estimation) (`text`)
> Because we use GAE with $\lambda=0.95$, the GAE rewards need to be smoothed over a number of timesteps $\gg1/\lambda=20$; using 256 timesteps causes relatively little loss.

**Math / Logic Trace:**

Paper's horizon: H = T/(1-gamma), T = 0.133s. For nominal H = 180s, gamma = 1 - 0.133/180 = 0.999261 (reported as 0.9993, which itself gives 190.0s, a rounding difference not ticketed). GAE advantage A_t = sum_l (gamma*lambda)^l * delta_{t+l}, so the direct trace horizon is T/(1-gamma*lambda): 2.623s at nominal 180s and 2.651s at nominal 720s, a 1.05% increase while the bare discount horizon quadruples (script output). At a 6-minute lag (2707 steps), the direct GAE weight is 6.825e-62 at nominal 180s and 3.061e-61 at nominal 720s, effectively zero in both cases; any 6-12 minute influence must be bootstrapped through the value function over many training updates, a different mechanism from the stated H formula and one the win-rate panel does not measure. Changing gamma also changes value targets and gradient variance, and the run starts from a pre-trained agent, so the panel identifies 'resuming with a larger discount helped this agent beat its snapshot', not accurate credit assignment over 6-12 minutes or from-scratch long-horizon learning.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper defines a reward horizon from the discount factor alone, T over (1 minus gamma) with T equal to 0.133 seconds, resumes an already highly trained agent at longer horizons, observes higher win rates against the agent it resumed from, and concludes the optimiser could accurately assign credit over long time scales and learn actions maximising rewards 6-12 minutes ahead. That derivation omits the paper's own advantage-smoothing parameter: with GAE lambda equal to 0.95, the direct weight given to a reward when scoring an earlier action decays as (gamma times lambda) to the power of the steps in between, giving a trace horizon of only about 2.6 seconds, and quadrupling the nominal discount horizon from 180 to 720 seconds changes that direct trace horizon by only about one percent (script below). Long-range influence could still arrive indirectly through the bootstrapped value network, but then win rate alone cannot show that credit was assigned accurately at 6-12 minutes rather than the change in discount simply shifting the value targets, the effective objective and optimisation variance for a pre-trained agent. The caption itself expects long-horizon planning to be present in the skilled resumed agent but not in from-scratch agents, so the experiment also cannot support a general claim about learning long-horizon credit assignment from scratch. No game counts, replicates or credit-assignment measure are reported for this panel.
  - **Anchor (Experiments and Evaluation > Long term credit assignment, `text`):**
    > we study the time horizon over which our agent discounts rewards, defined as
  - **Anchor (Experiments and Evaluation > Long term credit assignment, `text`):**
    > Here $\gamma$ is the discount factor \cite{schulman2016gae} and $T$ is the real game time corresponding to each step (0.133 seconds).
  - **Anchor (Experiments and Evaluation > Long term credit assignment (caption to the horizon figure), `text`):**
    > We resume training from a trained agent using different horizons (we expect long-horizon planning to be present in highly-skilled agents, but not from-scratch agents).
  - **Anchor (Experiments and Evaluation > Long term credit assignment (caption to the horizon figure), `text`):**
    > The base agent was trained with a horizon of 180 seconds ($\gamma=0.9993$), and we include as a baseline continued training at horizon 180s.
  - **Anchor (Experiments and Evaluation > Long term credit assignment, `text`):**
    > we see that resuming training a skilled agent using a longer horizon makes it perform better, up to the longest horizons we explored (6-12 minutes).
  - **Anchor (Experiments and Evaluation > Long term credit assignment, `text`):**
    > This implies that our optimization was capable of accurately assigning credit over long time scales, and capable of learning policies and actions which maximize rewards 6-12 minutes into the future.
  - **Anchor (Training System (discussion of generalised advantage estimation), `text`):**
    > Because we use GAE with $\lambda=0.95$, the GAE rewards need to be smoothed over a number of timesteps $\gg1/\lambda=20$; using 256 timesteps causes relatively little loss.


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
