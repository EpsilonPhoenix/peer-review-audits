# Audit Report: The Rise and Potential of Large Language Model Based Agents: A Survey

## Executive Summary

- **Paper ID:** `arxiv_2309_07864_3f4ef69b64`
- **Status:** `in_review`
- **Authors:** Zhiheng Xi, Wenxiang Chen, Xin Guo, Wei He, Yiwen Ding, Boyang Hong, Ming Zhang, Junzhe Wang, Senjie Jin, Enyu Zhou, Rui Zheng, Xiaoran Fan, Xiao Wang, Limao Xiong, Yuhao Zhou, Weiran Wang, Changhao Jiang, Yicheng Zou, Xiangyang Liu, Zhangyue Yin, Shihan Dou, Rongxiang Weng, Wensen Cheng, Qi Zhang, Wenjuan Qin, Yongyan Zheng, Xipeng Qiu, Xuanjing Huang, Tao Gui
- **Year:** 2023
- **Venue:** Science China Information Sciences
- **Discipline:** Physical Sciences
- **DOI:** `10.1007/s11432-024-4222-0`
- **arXiv ID:** `2309.07864`
- **Paper Type:** `review_survey`
- **Identification Strategy:** none - narrative literature survey and conceptual framework synthesis; no original causal identification strategy, experiment, dataset analysis, or statistical estimation
- **Generated At:** 2026-12-16 05:37:37 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 1 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 1 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Introduction; Section: The Birth of An Agent: Construction of LLM-based Agents]: LLM-based agents are presented through a general framework comprising three main components: brain, perception, and action, which can be tailored for different applications.
  > Building upon this, we present a general framework for LLM-based agents, comprising three main components: brain, perception, and action, and the framework can be tailored for different applications.
- **`C2`** [Introduction; Section: Why is LLM suitable as the primary component of an Agent's brain?]: LLMs are argued to be suitable foundations / brains for agents because they have demonstrated knowledge acquisition, instruction comprehension, generalization, planning, and reasoning capabilities, and effective natural-language interaction with humans.
  > Despite this, LLMs have demonstrated powerful capabilities in knowledge acquisition, instruction comprehension, generalization, planning, and reasoning, while displaying effective natural language interactions with humans.
- **`C3`** [Section: Agents in Practice: Harnessing AI for Good; Section: Scaling Up the Number of Agents (Discussion)]: Multi-agent systems based on LLMs are claimed to have demonstrated superior performance in task-oriented applications and to exhibit a range of social phenomena in simulation.
  > multi-agent systems based on LLMs have demonstrated superior performance in task-oriented applications and have been able to exhibit a range of social phenomena in simulation.
- **`C4`** [Section: Evaluation for LLM-based Agents (Discussion), utility / sociability / values / continual evolution dimensions]: Although LLM-based agents are described as performing well in standalone operation, collective cooperation, and human interaction, quantifying and objectively evaluating them remains a challenge.
  > While LLM-based agents have demonstrated excellent performance in areas such as standalone operation, collective cooperation, and human interaction, quantifying and objectively evaluating them remains a challenge
- **`C5`** [Section: Security, Trustworthiness and Other Potential Risks of LLM-based Agents - Adversarial Robustness (Discussion)]: Adversarial attacks on LLM-based agents, unlike attacks confined to textual errors in LLMs, could potentially drive genuinely destructive actions with substantial societal harm because agents have a broader range of actions.
  > While the impact of adversarial attacks on LLMs is confined to textual errors, for LLM-based agents with a broader range of actions, adversarial attacks could potentially drive them to take genuinely destructive actions, resulting in substantial societal harm.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [HIGH] Prompt-supplied character portrayal is presented as intrinsic, emerging personality without separating designer input from an agent trait (`tkt_bc452d6a100c`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `meta_reviewer` / `muse-ember-1.1-max`

**Summary:** In the agent-society section the survey describes agents as displaying intrinsic personality traits and as exhibiting a form of personality that develops through interaction, and it endorses human personality questionnaires as insights into emerging character traits. In the same section, however, it explains that character is commonly supplied from outside: concise prompt summaries encapsulate desired traits and direct the agent to align its responses with the outlined portrayal. The survey never separates a designer-supplied portrayal from a trait that arose inside the agent, and it does not apply its own earlier warning that attributing psychological states to artificial agents can be anthropomorphism lacking scientific rigor. A reader is therefore led to treat acted-out, instructed behaviour as evidence of an agent's own emerging personality and social character.

**Evidence Anchors:**
- **Location:** Agent Society: From Individuality to Sociality, overview figure caption (`text`, file `parsed/paper.md`)
> It also displays intrinsic personality traits involving cognition, emotion, and character.
- **Location:** Agent Society, Behavior and Personality of LLM-based Agents, Personality (`text`, file `parsed/paper.md`)
> Just as human personality emerges through socialization, agents also exhibit a form of personality that develops through interactions with the group and the environment
- **Location:** Agent Society, Personality, Character portrayal (`text`, file `parsed/paper.md`)
> These frameworks provide valuable insights into the emerging character traits exhibited by LLM-based agents.
- **Location:** Agent Society, Personality, Character portrayal (`text`, file `parsed/paper.md`)
> One effective approach is prompt engineering, which involves the concise summaries that encapsulate desired character traits, interests, or other attributes
- **Location:** Agent Society, Personality, Character portrayal (`text`, file `parsed/paper.md`)
> These prompts serve as cues for LLM-based agents, directing their responses and behaviors to align with the outlined character portrayal.
- **Location:** Background, Origin of AI Agent (`text`, file `parsed/paper.md`)
> Some people argue that attributing psychological states like intention to artificial agents is a form of anthropomorphism and lacks scientific rigor

**Math / Logic Trace:**

1) Claim side: the survey labels traits as intrinsic and as emerging/developing through interaction, and presents human personality frameworks as insight into emerging traits. 2) Production side in the same section: the described method writes the desired traits into a prompt summary and uses that summary to direct responses to align with the outlined portrayal, i.e. the trait is an input supplied by the designer. 3) Missing separation: the survey text provides no distinction, control, or validity discussion separating supplied portrayal from an internally developed trait, and does not carry its earlier anthropomorphism warning into this section. 4) Conclusion: behaviour produced by following a supplied character description cannot, on the evidence as presented in the survey, be attributed as an intrinsic or emerging personality of the agent. The flaw is in the survey's attribution, not in the existence of role-play systems.

**Deliberation Transcript (R1–R4):**
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED_BY_META`
  - **Rationale:** In the agent-society section the survey describes agents as displaying intrinsic personality traits and as exhibiting a form of personality that develops through interaction, and it endorses human personality questionnaires as insights into emerging character traits. In the same section, however, it explains that character is commonly supplied from outside: concise prompt summaries encapsulate desired traits and direct the agent to align its responses with the outlined portrayal. The survey never separates a designer-supplied portrayal from a trait that arose inside the agent, and it does not apply its own earlier warning that attributing psychological states to artificial agents can be anthropomorphism lacking scientific rigor. A reader is therefore led to treat acted-out, instructed behaviour as evidence of an agent's own emerging personality and social character.
  - **Anchor (Agent Society: From Individuality to Sociality, overview figure caption, `text`, `parsed/paper.md`):**
    > It also displays intrinsic personality traits involving cognition, emotion, and character.
  - **Anchor (Agent Society, Behavior and Personality of LLM-based Agents, Personality, `text`, `parsed/paper.md`):**
    > Just as human personality emerges through socialization, agents also exhibit a form of personality that develops through interactions with the group and the environment
  - **Anchor (Agent Society, Personality, Character portrayal, `text`, `parsed/paper.md`):**
    > These frameworks provide valuable insights into the emerging character traits exhibited by LLM-based agents.
  - **Anchor (Agent Society, Personality, Character portrayal, `text`, `parsed/paper.md`):**
    > One effective approach is prompt engineering, which involves the concise summaries that encapsulate desired character traits, interests, or other attributes
  - **Anchor (Agent Society, Personality, Character portrayal, `text`, `parsed/paper.md`):**
    > These prompts serve as cues for LLM-based agents, directing their responses and behaviors to align with the outlined character portrayal.
  - **Anchor (Background, Origin of AI Agent, `text`, `parsed/paper.md`):**
    > Some people argue that attributing psychological states like intention to artificial agents is a form of anthropomorphism and lacks scientific rigor
- **R3 — `reviewer` (muse-ember-1.1-max):** `PROPOSED_BY_META` → `CONSENSUS_FLAW`
  - **Rationale:** I agree with this flaw after checking the full Personality discussion, not only the quotes in the meta ticket. The survey calls traits intrinsic and says a form of personality develops through interaction, then treats human personality questionnaires as insight into emerging traits. In the same discussion it also describes two designer-supplied routes to those traits: prompt summaries that contain the desired traits and steer responses to match a portrayal, and personality-enriched training datasets after which agents are said to internalize and exhibit distinct traits. The survey adds that users can deliberately shape agents toward desired profiles. It provides no warning in this section that behavior following an instructed or trained-in profile should not be read as a trait that emerged inside the agent on its own, even though it earlier notes that attributing psychological states to artificial agents can be anthropomorphism lacking scientific rigor. The problem is the attribution in the survey, not the existence of systems that can role-play a supplied character.
  - **Anchor (Agent Society: From Individuality to Sociality, overview figure caption, `text`, `parsed/paper.md`):**
    > It also displays intrinsic personality traits involving cognition, emotion, and character.
  - **Anchor (Agent Society, Behavior and Personality of LLM-based Agents, Personality, `text`, `parsed/paper.md`):**
    > Just as human personality emerges through socialization, agents also exhibit a form of personality that develops through interactions with the group and the environment
  - **Anchor (Agent Society, Personality, Character portrayal, `text`, `parsed/paper.md`):**
    > These frameworks provide valuable insights into the emerging character traits exhibited by LLM-based agents.
  - **Anchor (Agent Society, Personality, Character portrayal, `text`, `parsed/paper.md`):**
    > Recent work has also explored customizable character portrayal in LLM-based agents
  - **Anchor (Agent Society, Personality, Character portrayal, `text`, `parsed/paper.md`):**
    > By optimizing LLMs through careful techniques, users can align with desired profiles and shape diverse and relatable agents.
  - **Anchor (Agent Society, Personality, Character portrayal, `text`, `parsed/paper.md`):**
    > One effective approach is prompt engineering, which involves the concise summaries that encapsulate desired character traits, interests, or other attributes
  - **Anchor (Agent Society, Personality, Character portrayal, `text`, `parsed/paper.md`):**
    > These prompts serve as cues for LLM-based agents, directing their responses and behaviors to align with the outlined character portrayal.
  - **Anchor (Agent Society, Personality, Character portrayal, `text`, `parsed/paper.md`):**
    > Furthermore, personality-enriched datasets can also be used to train and fine-tune LLM-based agents
  - **Anchor (Agent Society, Personality, Character portrayal, `text`, `parsed/paper.md`):**
    > Through exposure to these datasets, LLM-based agents gradually internalize and exhibit distinct personality traits.
  - **Anchor (Background, Origin of AI Agent, `text`, `parsed/paper.md`):**
    > Some people argue that attributing psychological states like intention to artificial agents is a form of anthropomorphism and lacks scientific rigor


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
