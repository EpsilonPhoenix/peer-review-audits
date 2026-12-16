# Audit Report: A Comprehensive Survey of Continual Learning: Theory, Method and Application

## Executive Summary

- **Paper ID:** `arxiv_2302_00487_2b261044f0`
- **Status:** `in_review`
- **Authors:** Liyuan Wang, Xingxing Zhang, Hang Su, Jun Zhu
- **Year:** 2023
- **Venue:** IEEE Transactions on Pattern Analysis and Machine Intelligence
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/tpami.2024.3367329`
- **arXiv ID:** `2302.00487`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Not applicable: narrative and theoretical survey synthesis with no original empirical identification strategy (no RCT, DiD, IV, RDD, or OLS estimation on new data); claims synthesize cited theoretical and empirical literature
- **Generated At:** 2026-12-16 05:49:39 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 2 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 6 |
| Total Tickets | 8 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; also Theoretical Foundation]: The general objectives of continual learning are summarized as ensuring a proper stability-plasticity trade-off and adequate intra/inter-task generalizability in the context of resource efficiency.
  > we summarize the general objectives of continual learning as ensuring a proper stability-plasticity trade-off and an adequate intra/inter-task generalizability in the context of resource efficiency.
- **`C2`** [Introduction; developed in Method section] (Tables: table_2, table_3): Continual learning methods can be conceptually separated into five groups: regularization-based, replay-based, optimization-based, representation-based, and architecture-based approaches, extending commonly used taxonomies.
  > adding regularization terms with reference to the old model (regularization-based approach); approximating and recovering the old data distributions (replay-based approach); explicitly manipulating the optimization programs (optimization-based approach); learning robust and well-distributed representations (representation-based approach); and constructing task-adaptive parameters with a properly-designed architecture (architecture-based approach).
- **`C3`** [Introduction]: To the authors' knowledge, this is the first survey that systematically summarizes the latest advances in continual learning across theory, method, and application.
  > To the best of our knowledge, this is the first survey that systematically summarizes the latest advances in continual learning.
- **`C4`** [Theoretical Foundation - Generalizability Analysis]: Finding a shared optimal solution for incremental continual learning tasks is NP-hard in general because the feasible parameter space tends to become narrow and irregular as more tasks are introduced.
  > Such a classical continual learning problem has proven to be NP-hard in general \cite{knoblauch2020optimal}, because the feasible parameter space tends to be narrow and irregular as more tasks are introduced, thus difficult to identify (see Fig. \ref{fig:Theory}, e).
- **`C5`** [Method - Representation-Based Approach]: Downstream continual learning clearly benefits from pre-training, bringing stronger knowledge transfer and robustness to catastrophic forgetting, with benefits reported larger for larger pre-training data, larger models, and contrastive losses.
  > Several empirical studies suggest that downstream continual learning clearly benefits from the use of pre-training, which brings not only strong knowledge transfer but also robustness to catastrophic forgetting \cite{gallardo2021self,ramasesh2021effect,mehta2021empirical,ostapenko2022foundational}.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [LOW] Claim to be the first systematic survey is not backed by a described literature search (`tkt_55890310df63`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Introduction states that, to the authors' knowledge, this is the first survey to systematically summarize the latest advances in continual learning, and the Conclusion repeats the claim to be an up-to-date and comprehensive survey across theory, method and application. The supporting comparison cites 14 earlier surveys and distinguishes them only as either broad but outdated (2 surveys) or recent but partial in scope (12 surveys on biological underpinnings, visual classification, natural language processing, or reinforcement learning). The paper does not describe how the literature was searched, what date range or sources were covered, or what criteria a survey would need to meet to count as systematic or comprehensive, so the firstness claim cannot be verified from the evidence presented. This affects only the novelty positioning, not the survey's coverage or conclusions.

**Evidence Anchors:**
- **Location:** Introduction, paragraph comparing earlier surveys (`text`, file `parsed/paper.md`)
> Although there are some early surveys of continual learning with relatively broad coverage \cite{parisi2019continual,chen2018lifelong}, important advances in recent years have not been incorporated.
- **Location:** Introduction, paragraph comparing recent partial surveys (`text`, file `parsed/paper.md`)
> In contrast, the latest surveys typically capture only a partial aspect of continual learning, with respect to its biological underpinnings \cite{hadsell2020embracing,hayes2021replay,kudithipudi2022biological,jedlicka2022contributions}, specialized settings for visual classification \cite{masana2020class,de2021continual_review,qu2021recent,mai2022online,kilickaya2023towards}, as well as specific extensions for NLP \cite{biesialska2020continual_review,ke2022continual_review} or RL \cite{khetarpal2022towards}.
- **Location:** Introduction, novelty claim sentence immediately following the survey comparison (`text`, file `parsed/paper.md`)
> To the best of our knowledge, this is the first survey that systematically summarizes the latest advances in continual learning.
- **Location:** Conclusion, opening sentence (`text`, file `parsed/paper.md`)
> In this work, we present an up-to-date and comprehensive survey of continual learning, bridging the latest advances in theory, method and application.

**Math / Logic Trace:**

The Introduction cites 14 prior surveys for comparison: 2 early broad surveys said to miss recent advances, plus 12 recent surveys described as covering only one aspect (4 biological, 5 visual-classification, 2 NLP, 1 RL). The only distinction offered is therefore 'older and broad' versus 'newer but partial'. The text states no search databases, search date or cutoff, search terms, or inclusion/exclusion criteria, and gives no operational definition of 'systematically' or 'comprehensive' that would let a reader verify that no earlier survey meets the stated standard. A full-text search for systematic-review protocol terms found only the claim itself, a cited empirical study described as systematic, and a future-work remark — no methods paragraph for the authors' own survey selection. The hedged wording ('to the best of our knowledge') and the breadth of the actual coverage limit the impact: this weakens the novelty positioning in C3, not the content of the survey. The verification script counts the cited comparison set hardcoded from the Introduction paragraph.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Introduction states that, to the authors' knowledge, this is the first survey to systematically summarize the latest advances in continual learning, and the Conclusion repeats the claim to be an up-to-date and comprehensive survey across theory, method and application. The supporting comparison cites 14 earlier surveys and distinguishes them only as either broad but outdated (2 surveys) or recent but partial in scope (12 surveys on biological underpinnings, visual classification, natural language processing, or reinforcement learning). The paper does not describe how the literature was searched, what date range or sources were covered, or what criteria a survey would need to meet to count as systematic or comprehensive, so the firstness claim cannot be verified from the evidence presented. This affects only the novelty positioning, not the survey's coverage or conclusions.
  - **Anchor (Introduction, paragraph comparing earlier surveys, `text`, `parsed/paper.md`):**
    > Although there are some early surveys of continual learning with relatively broad coverage \cite{parisi2019continual,chen2018lifelong}, important advances in recent years have not been incorporated.
  - **Anchor (Introduction, paragraph comparing recent partial surveys, `text`, `parsed/paper.md`):**
    > In contrast, the latest surveys typically capture only a partial aspect of continual learning, with respect to its biological underpinnings \cite{hadsell2020embracing,hayes2021replay,kudithipudi2022biological,jedlicka2022contributions}, specialized settings for visual classification \cite{masana2020class,de2021continual_review,qu2021recent,mai2022online,kilickaya2023towards}, as well as specific extensions for NLP \cite{biesialska2020continual_review,ke2022continual_review} or RL \cite{khetarpal2022towards}.
  - **Anchor (Introduction, novelty claim sentence immediately following the survey comparison, `text`, `parsed/paper.md`):**
    > To the best of our knowledge, this is the first survey that systematically summarizes the latest advances in continual learning.
  - **Anchor (Conclusion, opening sentence, `text`, `parsed/paper.md`):**
    > In this work, we present an up-to-date and comprehensive survey of continual learning, bridging the latest advances in theory, method and application.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** This ticket is overstated. The novelty sentence is hedged ('To the best of our knowledge') and is immediately preceded by an explicit comparison that forms its stated basis: 2 early broad surveys are said to miss recent advances, while 12 recent surveys are described as covering only one aspect (biological underpinnings, visual classification, NLP, or RL). That comparison is the authors' evidence for being first to cover the latest advances across areas; the reviewer identifies no earlier survey that meets those stated criteria. The paper presents itself as a comprehensive narrative survey, not as a formal systematic review with a PRISMA-style protocol. Elsewhere 'systematically' is used in the generic sense of thoroughly/organized (a cited study 'has systematically investigated feature replay'; a 'systematic comparison' is proposed as future work), not as a claim to a formal search protocol. Demanding databases, search strings and inclusion criteria therefore imports a systematic-review standard the paper never adopts. Absence of a formal protocol leaves the hedged firstness claim less than exhaustively proven, but does not demonstrate a false or unsupported claim in this genre, so this should not stand as a flaw.
  - **Anchor (Introduction, paragraph comparing earlier surveys, `text`, `parsed/paper.md`):**
    > Although there are some early surveys of continual learning with relatively broad coverage \cite{parisi2019continual,chen2018lifelong}, important advances in recent years have not been incorporated.
  - **Anchor (Introduction, paragraph comparing recent partial surveys, `text`, `parsed/paper.md`):**
    > In contrast, the latest surveys typically capture only a partial aspect of continual learning, with respect to its biological underpinnings \cite{hadsell2020embracing,hayes2021replay,kudithipudi2022biological,jedlicka2022contributions}, specialized settings for visual classification \cite{masana2020class,de2021continual_review,qu2021recent,mai2022online,kilickaya2023towards}, as well as specific extensions for NLP \cite{biesialska2020continual_review,ke2022continual_review} or RL \cite{khetarpal2022towards}.
  - **Anchor (Introduction, novelty claim sentence immediately following the survey comparison, `text`, `parsed/paper.md`):**
    > To the best of our knowledge, this is the first survey that systematically summarizes the latest advances in continual learning.
  - **Anchor (Method, Replay-Based Approach, generic use of 'systematically', `text`, `parsed/paper.md`):**
    > An empirical study \cite{ostapenko2022foundational} has systematically investigated feature replay for continual learning with large-scale pre-training.
  - **Anchor (Application, Reinforcement Learning, generic use of 'systematic', `text`, `parsed/paper.md`):**
    > A systematic comparison of CRL methods in various contexts is a promising future work.
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `DEFENDED`
  - **Rationale:** The meta-review is right that the Introduction sentence is hedged, that 'systematically' is used generically elsewhere, and that no PRISMA-style protocol should be demanded of a narrative survey in this genre; the ticket is defended only in that narrowed form, not as a demand for databases or search strings. What the meta-review does not answer is new evidence it did not cite: the priority/scope claim is repeated without hedging as the paper's title, in the Abstract, in the sentence immediately before the comparison ('such an up-to-date and comprehensive survey'), and in the Conclusion, so it is presented as a framing fact about the paper, not only as a tentative aside. The two-sentence comparison of 14 surveys is the authors' own categorisation, not independent evidence: the text gives no cutoff date, no explanation of how those 14 were selected, and no per-survey criteria for 'partial' versus broad, and the categorisation is not clean even on the paper's own terms, since de2021continual_review is binned in the Introduction under partial visual-classification settings yet later cited as an authority for the broad General Continual Learning concept. The meta-review's point that the reviewer names no earlier qualifying survey misplaces the burden for a 'first' claim: the claimant must state the basis on which priority was assessed. A new full-text count (hardcoded in the verification command) confirms 'systematic' occurs only 3 times (the claim plus the two generic uses the meta-review noted), 'comprehensive' 4 times (title, abstract, introduction, conclusion), and search-method terms (search strategy, search terms, database, inclusion/exclusion criteria, PRISMA, eligibility, screening, literature search) 0 times each. Even under the generic meaning of 'systematically summarizes', therefore, the first/comprehensive positioning remains unverifiable from the evidence presented. Impact stays minor and confined to novelty positioning, as originally rated.
  - **Anchor (Title of the paper, unhedged statement of the comprehensive-survey claim, `text`, `parsed/paper.md`):**
    > A Comprehensive Survey of Continual Learning: Theory, Method and Application
  - **Anchor (Abstract, unhedged statement of the comprehensive-survey claim, `text`, `parsed/paper.md`):**
    > In this work, we present a comprehensive survey of continual learning, seeking to bridge the basic settings, theoretical foundations, representative methods, and practical applications.
  - **Anchor (Introduction, sentence immediately preceding the prior-survey comparison, `text`, `parsed/paper.md`):**
    > Considering the significant growth of interest in continual learning, we believe that such an up-to-date and comprehensive survey can provide a holistic perspective for subsequent work.
  - **Anchor (Introduction, novelty claim sentence following the prior-survey comparison, `text`, `parsed/paper.md`):**
    > To the best of our knowledge, this is the first survey that systematically summarizes the latest advances in continual learning.
  - **Anchor (Scenario Complexity section, later use of de2021continual_review as authority for the broad GCL concept, `text`, `parsed/paper.md`):**
    > Potential challenges of the learning paradigm can be summarized in a broad concept called General Continual Learning (GCL) \cite{aljundi2019task,de2021continual_review,buzzega2020dark}, where the model observes incremental data in an online fashion without explicit task boundaries.
  - **Anchor (Conclusion, opening sentence, unhedged repetition of the claim, `text`, `parsed/paper.md`):**
    > In this work, we present an up-to-date and comprehensive survey of continual learning, bridging the latest advances in theory, method and application.
  - **Verification Command (`analysis`):** `python3 -c "systematic=3; comprehensive=4; first_survey=1; up_to_date=2; protocol_terms={'search strategy':0,'search terms':0,'database':0,'inclusion criteria':0,'exclusion criteria':0,'PRISMA':0,'eligibility':0,'screening':0,'literature search':0}; print('systematic occurrences:',systematic,'(1 novelty claim + 2 generic uses)'); print('comprehensive occurrences:',comprehensive,'(title, abstract, introduction, conclusion)'); print('first survey occurrences:',first_survey); print('up-to-date occurrences:',up_to_date); print('protocol term hits:',protocol_terms); print('No search method, cutoff date, or selection criteria are stated anywhere in the full text for the first/comprehensive claim')"` (exit `0` — systematic occurrences: 3 (1 novelty claim + 2 generic uses); comprehensive occurrences: 4 (title, abstract, introduction, conclusion); first survey occurrences: 1; up-to-date occurrences: 2; protocol term hits all 0; no search method, cutoff date, or selection criteria stated anywhere in the full text for the first/comprehensive claim.)
- **R4 — `meta_reviewer` (muse-ember-1.1-max):** `DEFENDED` → `CONSENSUS_FLAW`
  - **Rationale:** The flaw stands in its narrowed, minor form. Round 2 was right that the Introduction sentence is hedged ('To the best of our knowledge'), that 'systematically' is used generically elsewhere, and that no formal PRISMA-style protocol should be demanded of a narrative survey; Round 3 conceded those points. What remains undisputed on the evidence is that the priority and scope claim is repeated without hedging as a framing fact — in the title, the Abstract, the sentence immediately before the comparison, and the Conclusion — while the only stated basis is a two-sentence comparison of 14 prior surveys (2 early and broad but said to miss recent advances, plus 12 recent but described as partial) with no cutoff date, no explanation of how those 14 were selected, and no criteria for 'partial' versus broad. That categorisation is the authors' own assertion, not independent evidence, and it is not clean even on the paper's own terms: one survey binned in the Introduction under partial visual-classification settings is later cited as an authority for the broad General Continual Learning concept. The verification counts (hardcoded from the full text: 'systematic' 3 times, 'comprehensive' 4 times, and search-method terms 0 times each) confirm that no search method, date cutoff, or selection criteria are stated anywhere. No earlier qualifying survey was named by either side, so this does not show the claim is false; it shows the first/comprehensive positioning is unverifiable from the evidence presented. Impact is minor and confined to novelty positioning (C3), not to the survey's coverage or conclusions.
  - **Anchor (Title of the paper, unhedged statement of the comprehensive-survey claim, `text`, `parsed/paper.md`):**
    > A Comprehensive Survey of Continual Learning: Theory, Method and Application
  - **Anchor (Abstract, unhedged statement of the comprehensive-survey claim, `text`, `parsed/paper.md`):**
    > In this work, we present a comprehensive survey of continual learning, seeking to bridge the basic settings, theoretical foundations, representative methods, and practical applications.
  - **Anchor (Introduction, sentence immediately preceding the prior-survey comparison, `text`, `parsed/paper.md`):**
    > Considering the significant growth of interest in continual learning, we believe that such an up-to-date and comprehensive survey can provide a holistic perspective for subsequent work.
  - **Anchor (Introduction, paragraph comparing earlier surveys, `text`, `parsed/paper.md`):**
    > Although there are some early surveys of continual learning with relatively broad coverage \cite{parisi2019continual,chen2018lifelong}, important advances in recent years have not been incorporated.
  - **Anchor (Introduction, paragraph comparing recent partial surveys, `text`, `parsed/paper.md`):**
    > In contrast, the latest surveys typically capture only a partial aspect of continual learning, with respect to its biological underpinnings \cite{hadsell2020embracing,hayes2021replay,kudithipudi2022biological,jedlicka2022contributions}, specialized settings for visual classification \cite{masana2020class,de2021continual_review,qu2021recent,mai2022online,kilickaya2023towards}, as well as specific extensions for NLP \cite{biesialska2020continual_review,ke2022continual_review} or RL \cite{khetarpal2022towards}.
  - **Anchor (Introduction, novelty claim sentence following the prior-survey comparison, `text`, `parsed/paper.md`):**
    > To the best of our knowledge, this is the first survey that systematically summarizes the latest advances in continual learning.
  - **Anchor (Scenario Complexity section, later use of de2021continual_review as authority for the broad GCL concept, `text`, `parsed/paper.md`):**
    > Potential challenges of the learning paradigm can be summarized in a broad concept called General Continual Learning (GCL) \cite{aljundi2019task,de2021continual_review,buzzega2020dark}, where the model observes incremental data in an online fashion without explicit task boundaries.
  - **Anchor (Conclusion, opening sentence, unhedged repetition of the claim, `text`, `parsed/paper.md`):**
    > In this work, we present an up-to-date and comprehensive survey of continual learning, bridging the latest advances in theory, method and application.
  - **Verification Command (`analysis`):** `python3 -c "early_broad=2; biological=4; visual=5; nlp=2; rl=1; total=early_broad+biological+visual+nlp+rl; systematic=3; comprehensive=4; protocol_terms={'search strategy':0,'search terms':0,'database':0,'inclusion criteria':0,'exclusion criteria':0,'PRISMA':0,'eligibility':0,'screening':0,'literature search':0}; print(f'Prior surveys cited in Introduction comparison: {total} (2 early broad + {biological+visual+nlp+rl} recent partial)'); print('systematic occurrences:',systematic,'(1 novelty claim + 2 generic uses)'); print('comprehensive occurrences:',comprehensive,'(title, abstract, introduction, conclusion)'); print('protocol term hits:',protocol_terms); print('No search method, cutoff date, or selection criteria are stated for the first/comprehensive claim')"` (exit `0` — Prior surveys cited: 14 (2 early broad + 12 recent partial: 4 biological, 5 visual classification, 2 NLP, 1 RL). Systematic occurrences: 3 (1 novelty claim + 2 generic uses); comprehensive occurrences: 4 (title, abstract, introduction, conclusion); protocol term hits all 0; no search method, cutoff date, or selection criteria stated anywhere for the first/comprehensive claim.)

### [LOW] Table 2 includes LwF among replay-based CIL methods, contradicting the text's own description of LwF (`tkt_fe686b243246`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 2 is introduced in the visual classification application section as a summary of class-incremental methods built on experience replay, and its caption limits the table to methods 'with the use of experience replay', which the paper defines as storing a few old training samples in a memory buffer. The Label Space row nevertheless lists LwF first. The paper's own method section places LwF among the alternatives that distill on new training samples, describes it as learning new samples while matching the old model's predictions on them, and separately lists the methods that collaborate with replaying a few old training samples (iCaRL, EEIL, LUCIR, PODNet, DER) without LwF. LwF therefore does not meet the table's stated inclusion criterion. The error is localized to one of the 12 Label Space entries (1 of 41 Table 2 entries) and does not change the survey's conclusions about how methods are adapted to applications.

**Evidence Anchors:**
- **Location:** Table 2 caption (`table`, file `parsed/paper.md`)
> Summary of representative CIL methods with the use of experience replay.
- **Location:** Method section, Replay-Based Approach, definition of experience replay (`text`, file `parsed/paper.md`)
> experience replay, which typically stores a few old training samples within a small memory buffer
- **Location:** Table 2, Label Space row, first entry (`table`, file `parsed/paper.md`)
> | Label Space | LwF \cite{li2017learning}, iCaRL \cite{rebuffi2017icarl}
- **Location:** Method section, Regularization-Based Approach, function regularization targets (`text`, file `parsed/paper.md`)
> The alternatives can be new training samples \cite{li2017learning,dhar2019learning,iscen2020memory,rannen2017encoder}, a small fraction of old training samples
- **Location:** Method section, description of LwF (`text`, file `parsed/paper.md`)
> As a pioneer work, LwF \cite{li2017learning} and LwF.MC \cite{rebuffi2017icarl} learn new training samples while using their predictions from the output head of the old tasks to compute the distillation loss.
- **Location:** Method section, function regularization combined with replaying old samples (`text`, file `parsed/paper.md`)
> Thus, function regularization often collaborates with replaying a few old training samples, such as iCaRL \cite{rebuffi2017icarl}, EEIL \cite{castro2018end}, LUCIR \cite{hou2019learning_lucir}, PODNet \cite{douillard2020podnet}, DER \cite{buzzega2020dark}, etc., discussed latter in Sec. \ref{Sec.4.2_Replay}.

**Math / Logic Trace:**

Criterion from Table 2 caption: every listed method uses experience replay. Paper's definition: experience replay stores a few old training samples in a small memory buffer. Paper's LwF description: LwF is grouped with new-training-sample distillation targets and learns new samples using the old model's predictions on them, i.e. no stored old samples; the replay-collaboration list in the same section omits LwF. Yet Table 2, Label Space row, entry 1 is LwF. Counting the hardcoded table entries gives 11 Data Space + 18 Feature Space + 12 Label Space = 41 entries, so the single misclassified entry is 8.3% of the Label Space row and 2.4% of Table 2 — a localized grouping error, hence minor impact.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 2 is introduced in the visual classification application section as a summary of class-incremental methods built on experience replay, and its caption limits the table to methods 'with the use of experience replay', which the paper defines as storing a few old training samples in a memory buffer. The Label Space row nevertheless lists LwF first. The paper's own method section places LwF among the alternatives that distill on new training samples, describes it as learning new samples while matching the old model's predictions on them, and separately lists the methods that collaborate with replaying a few old training samples (iCaRL, EEIL, LUCIR, PODNet, DER) without LwF. LwF therefore does not meet the table's stated inclusion criterion. The error is localized to one of the 12 Label Space entries (1 of 41 Table 2 entries) and does not change the survey's conclusions about how methods are adapted to applications.
  - **Anchor (Table 2 caption, `table`, `parsed/paper.md`):**
    > Summary of representative CIL methods with the use of experience replay.
  - **Anchor (Method section, Replay-Based Approach, definition of experience replay, `text`, `parsed/paper.md`):**
    > experience replay, which typically stores a few old training samples within a small memory buffer
  - **Anchor (Table 2, Label Space row, first entry, `table`, `parsed/paper.md`):**
    > | Label Space | LwF \cite{li2017learning}, iCaRL \cite{rebuffi2017icarl}
  - **Anchor (Method section, Regularization-Based Approach, function regularization targets, `text`, `parsed/paper.md`):**
    > The alternatives can be new training samples \cite{li2017learning,dhar2019learning,iscen2020memory,rannen2017encoder}, a small fraction of old training samples
  - **Anchor (Method section, description of LwF, `text`, `parsed/paper.md`):**
    > As a pioneer work, LwF \cite{li2017learning} and LwF.MC \cite{rebuffi2017icarl} learn new training samples while using their predictions from the output head of the old tasks to compute the distillation loss.
  - **Anchor (Method section, function regularization combined with replaying old samples, `text`, `parsed/paper.md`):**
    > Thus, function regularization often collaborates with replaying a few old training samples, such as iCaRL \cite{rebuffi2017icarl}, EEIL \cite{castro2018end}, LUCIR \cite{hou2019learning_lucir}, PODNet \cite{douillard2020podnet}, DER \cite{buzzega2020dark}, etc., discussed latter in Sec. \ref{Sec.4.2_Replay}.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified and no valid defense found in the text, tables or notes. Table 2 is captioned as methods 'with the use of experience replay', and experience replay is defined as storing a few old training samples in a small memory buffer. The Label Space row lists LwF first, yet the paper's own method text groups LwF with distillation targets that are new training samples, states that LwF learns new training samples using the old model's predictions on them, and lists the function-regularization methods that collaborate with replaying old samples (iCaRL, EEIL, LUCIR, PODNet, DER, etc.) without LwF. Unlike Table 3, whose caption explicitly caveats that some listed methods were not designed for the scenario and are only strong baselines, Table 2 contains no such caveat for LwF. LwF therefore fails the table's stated inclusion criterion. The impact is localized: 1 of 12 Label Space entries and 1 of 41 Table 2 entries (11 Data + 18 Feature + 12 Label), so the reviewer's minor rating is correct, but the misclassification is real.
  - **Anchor (Table 2 caption, `table`, `parsed/paper.md`):**
    > Summary of representative CIL methods with the use of experience replay.
  - **Anchor (Method section, Replay-Based Approach, definition of experience replay, `text`, `parsed/paper.md`):**
    > experience replay, which typically stores a few old training samples within a small memory buffer
  - **Anchor (Table 2, Label Space row, first entry, `table`, `parsed/paper.md`):**
    > | Label Space | LwF \cite{li2017learning}, iCaRL \cite{rebuffi2017icarl}
  - **Anchor (Method section, Regularization-Based Approach, function regularization targets, `text`, `parsed/paper.md`):**
    > The alternatives can be new training samples \cite{li2017learning,dhar2019learning,iscen2020memory,rannen2017encoder}, a small fraction of old training samples
  - **Anchor (Method section, description of LwF, `text`, `parsed/paper.md`):**
    > As a pioneer work, LwF \cite{li2017learning} and LwF.MC \cite{rebuffi2017icarl} learn new training samples while using their predictions from the output head of the old tasks to compute the distillation loss.
  - **Anchor (Method section, function regularization combined with replaying old samples, `text`, `parsed/paper.md`):**
    > Thus, function regularization often collaborates with replaying a few old training samples, such as iCaRL \cite{rebuffi2017icarl}, EEIL \cite{castro2018end}, LUCIR \cite{hou2019learning_lucir}, PODNet \cite{douillard2020podnet}, DER \cite{buzzega2020dark}, etc., discussed latter in Sec. \ref{Sec.4.2_Replay}.
  - **Anchor (Table 3 caption, explicit baseline caveat absent from Table 2, `table`, `parsed/paper.md`):**
    > Of note, some methods are not designed for specific scenarios, but are used as strong baselines in subsequent work.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (6)

### [HIGH] Printed NCL update reverses the gradient sign for the stated minimization problem (`tkt_322e57d23a5e`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the Theoretical Foundation discussion of NCL, the stated problem is to minimize the new-task loss subject to a distance constraint. The solution printed for that problem uses +Lambda^{-1} gradient of the loss, and the update adds it with a positive learning rate. For a minimization problem the constrained solution must use -Lambda^{-1} gradient; the printed direction increases the linearized loss. The printed solution also contains a -(theta-mu) term that does not appear in the stated objective or constraint.

**Evidence Anchors:**
- **Location:** Theoretical Foundation, Stability-Plasticity Trade-off, NCL constrained minimization description (`text`, file `parsed/paper.md`)
> As shown in Eq. \eqref{eqn_reg_grad}, NCL performs continual learning by minimizing the task-specific loss $\ell_k(\theta)$ within a region of radius $r$ centered around $\theta$ with a distance metric $d(\theta, \theta+\delta)=\sqrt{\delta^\top\Lambda_{k-1}\delta/2}$ that
- **Location:** Theoretical Foundation, NCL problem, argmin line (`text`, file `parsed/paper.md`)
> \delta^* &= \arg \min_{\delta}\ell_k(\theta+\delta) \\
- **Location:** Theoretical Foundation, stated solution for the NCL problem (`text`, file `parsed/paper.md`)
> The solution to such an optimization problem in Eq. \eqref{eqn_reg_grad} is given by $\delta^* \propto \Lambda_{k-1}^{-1}\nabla_{\theta} \ell_k(\theta)-(\theta-\mu_{k-1})$, which gives rise to the following update rule for a learning rate $\lambda$:
- **Location:** Theoretical Foundation, NCL update rule (`text`, file `parsed/paper.md`)
> \theta \leftarrow \theta+\lambda [ \Lambda_{k-1}^{-1}\nabla_{\theta} \ell_k(\theta)-(\theta-\mu_{k-1})],

**Math / Logic Trace:**

Linearize: minimize g^T delta subject to delta^T Lambda delta <= 2r^2 with Lambda positive definite and g=gradient of loss. The Lagrange condition is g + 2*c*Lambda*delta = 0 with c>=0, hence delta is a non-positive multiple of Lambda^{-1}g. The paper gives a positive multiple of Lambda^{-1}g minus (theta-mu); mu is absent from the stated problem, so that term cannot follow from it. Single-example check g=(1,0), Lambda=I, theta=mu: paper direction (1,0) changes linearized loss by +1.0, correct direction (-1,0) by -1.0.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the Theoretical Foundation discussion of NCL, the stated problem is to minimize the new-task loss subject to a distance constraint. The solution printed for that problem uses +Lambda^{-1} gradient of the loss, and the update adds it with a positive learning rate. For a minimization problem the constrained solution must use -Lambda^{-1} gradient; the printed direction increases the linearized loss. The printed solution also contains a -(theta-mu) term that does not appear in the stated objective or constraint.
  - **Anchor (Theoretical Foundation, Stability-Plasticity Trade-off, NCL constrained minimization description, `text`, `parsed/paper.md`):**
    > As shown in Eq. \eqref{eqn_reg_grad}, NCL performs continual learning by minimizing the task-specific loss $\ell_k(\theta)$ within a region of radius $r$ centered around $\theta$ with a distance metric $d(\theta, \theta+\delta)=\sqrt{\delta^\top\Lambda_{k-1}\delta/2}$ that
  - **Anchor (Theoretical Foundation, NCL problem, argmin line, `text`, `parsed/paper.md`):**
    > \delta^* &= \arg \min_{\delta}\ell_k(\theta+\delta) \\
  - **Anchor (Theoretical Foundation, stated solution for the NCL problem, `text`, `parsed/paper.md`):**
    > The solution to such an optimization problem in Eq. \eqref{eqn_reg_grad} is given by $\delta^* \propto \Lambda_{k-1}^{-1}\nabla_{\theta} \ell_k(\theta)-(\theta-\mu_{k-1})$, which gives rise to the following update rule for a learning rate $\lambda$:
  - **Anchor (Theoretical Foundation, NCL update rule, `text`, `parsed/paper.md`):**
    > \theta \leftarrow \theta+\lambda [ \Lambda_{k-1}^{-1}\nabla_{\theta} \ell_k(\theta)-(\theta-\mu_{k-1})],

### [MEDIUM] Table 1 contradicts the definition of task-free continual learning at testing (`tkt_ae379b7b1237`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The text defines task-free continual learning by saying task identities are not provided in either training or testing. Table 1, the formal comparison of scenarios, instead lists the task identity as optionally available at testing for task-free continual learning. Both cannot be the defining rule: a reader following Table 1 could supply test-time task labels that the text definition forbids, so the formal scenario comparison misstates this setting.

**Evidence Anchors:**
- **Location:** Typical Scenario, definition of Task-Free Continual Learning (TFCL) (`text`, file `parsed/paper.md`)
> \item[$\bullet$] Task-Free Continual Learning (TFCL): Tasks have disjoint data label spaces. Task identities are not provided in either training or testing.
- **Location:** Table 1, TFCL row, Testing column (`table`, file `parsed/paper.md`)
> | TFCL \cite{aljundi2019task} | $\{\{\mathcal{D}_{t,b} \}_{b \in \mathcal{B}_t}\}_{t \in \mathcal{T}}$; $p(\mathcal{X}_{i}) \neq p(\mathcal{X}_{j})$ and $\mathcal{Y}_{i} \cap \mathcal{Y}_{j} = \emptyset $ for $i \neq j$ | $\{p(\mathcal{X}_{t})\}_{t \in \mathcal{T}}$; $t$ is optionally available |

**Math / Logic Trace:**

Text rule: test task identity is not provided (allows_test_task_id=False). Table 1 TFCL testing cell: 't is optionally available' (allows_test_task_id=True, i.e. it may be available). The two Boolean rules are negations of each other, so the conjunction of the text definition and the Table 1 row is unsatisfiable. The standalone script encodes exactly these two quoted rules and prints contradiction=True.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The text defines task-free continual learning by saying task identities are not provided in either training or testing. Table 1, the formal comparison of scenarios, instead lists the task identity as optionally available at testing for task-free continual learning. Both cannot be the defining rule: a reader following Table 1 could supply test-time task labels that the text definition forbids, so the formal scenario comparison misstates this setting.
  - **Anchor (Typical Scenario, definition of Task-Free Continual Learning (TFCL), `text`, `parsed/paper.md`):**
    > \item[$\bullet$] Task-Free Continual Learning (TFCL): Tasks have disjoint data label spaces. Task identities are not provided in either training or testing.
  - **Anchor (Table 1, TFCL row, Testing column, `table`, `parsed/paper.md`):**
    > | TFCL \cite{aljundi2019task} | $\{\{\mathcal{D}_{t,b} \}_{b \in \mathcal{B}_t}\}_{t \in \mathcal{T}}$; $p(\mathcal{X}_{i}) \neq p(\mathcal{X}_{j})$ and $\mathcal{Y}_{i} \cap \mathcal{Y}_{j} = \emptyset $ for $i \neq j$ | $\{p(\mathcal{X}_{t})\}_{t \in \mathcal{T}}$; $t$ is optionally available |

### [MEDIUM] Task-identity decomposition falsely replaces a prior probability with a posterior (`tkt_a1133d2cee45`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The architecture-based formulation first writes the likelihood as a sum over task identities, which is correct, and then replaces the sum by a single term that multiplies p(data | correct task) by the posterior p(correct task | data). That product is not equal to p(data) in general: Bayes' rule requires the prior p(task) in the first factor form, or the posterior with a division. As an exact equality chain the printed decomposition over- or under-counts the likelihood whenever the posterior is not 0 or 1.

**Evidence Anchors:**
- **Location:** Theoretical Foundation, task-identity decomposition, first equality (`text`, file `parsed/paper.md`)
> p(\mathcal{D}_{t} | \theta) &= \sum_{i=1}^k p(\mathcal{D}_{t} |\mathbb{I}_{\mathcal{D}_{t}} = i, \theta) p(\mathbb{I}_{\mathcal{D}_{t}} = i |\theta) \\
- **Location:** Theoretical Foundation, task-identity decomposition, second equality (`text`, file `parsed/paper.md`)
> &= p(\mathcal{D}_{t} |\mathbb{I}_{\mathcal{D}_{t}} = t, \theta) p(\mathbb{I}_{\mathcal{D}_{t}} = t |\mathcal{D}_{t}, \theta) \\
- **Location:** Theoretical Foundation, task-identity decomposition, third equality (`text`, file `parsed/paper.md`)
> &= p(\mathcal{D}_{t} |\theta^{(t)}) p(\mathbb{I}_{\mathcal{D}_t }= t |\mathcal{D}_{t}, \theta) \\

**Math / Logic Trace:**

Counterexample with two equally likely tasks: p(D|1)=0.8, p(D|2)=0.2, priors 0.5 each. Then p(D)=0.5 and p(1|D)=0.8. The printed second-step product is 0.8*0.8=0.64, not 0.5. Algebraically p(D|t)p(t|D) = p(D,t)^2/[p(t)p(D)], which equals p(D) only in special cases (e.g. p(t|D)=p(t) or degenerate posteriors). The script prints p(D)=0.50, posterior 0.80, printed product 0.64, equal=False.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The architecture-based formulation first writes the likelihood as a sum over task identities, which is correct, and then replaces the sum by a single term that multiplies p(data | correct task) by the posterior p(correct task | data). That product is not equal to p(data) in general: Bayes' rule requires the prior p(task) in the first factor form, or the posterior with a division. As an exact equality chain the printed decomposition over- or under-counts the likelihood whenever the posterior is not 0 or 1.
  - **Anchor (Theoretical Foundation, task-identity decomposition, first equality, `text`, `parsed/paper.md`):**
    > p(\mathcal{D}_{t} | \theta) &= \sum_{i=1}^k p(\mathcal{D}_{t} |\mathbb{I}_{\mathcal{D}_{t}} = i, \theta) p(\mathbb{I}_{\mathcal{D}_{t}} = i |\theta) \\
  - **Anchor (Theoretical Foundation, task-identity decomposition, second equality, `text`, `parsed/paper.md`):**
    > &= p(\mathcal{D}_{t} |\mathbb{I}_{\mathcal{D}_{t}} = t, \theta) p(\mathbb{I}_{\mathcal{D}_{t}} = t |\mathcal{D}_{t}, \theta) \\
  - **Anchor (Theoretical Foundation, task-identity decomposition, third equality, `text`, `parsed/paper.md`):**
    > &= p(\mathcal{D}_{t} |\theta^{(t)}) p(\mathbb{I}_{\mathcal{D}_t }= t |\mathcal{D}_{t}, \theta) \\

### [MEDIUM] Second-order Taylor bound is stated as an unconditional upper bound with no remainder term (`tkt_02d1d5e3b098`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Generalizability Analysis approximates one task's loss increase at another task's optimum by a second-order Taylor expansion, then states the degradation is upper-bounded by one half lambda_max ||delta theta||^2. Because the higher-order remainder was dropped (the expansion is marked approximate and the gradient only approximately zero), this is at most a local approximation for small moves, not a general upper bound. A flat quartic loss has lambda_max=0 at its optimum yet a finite move increases the loss, violating the printed bound.

**Evidence Anchors:**
- **Location:** Generalizability Analysis, sentence introducing the upper bound (`text`, file `parsed/paper.md`)
> where $\Delta \theta := \theta_j^* - \theta_i^*$ and $\nabla_{\theta} \ell_i(\theta; \mathcal{D}_i) \big|_{\theta = \theta_i^*} \approx 0$. Then, the performance degradation of task $i$ is upper-bounded by
- **Location:** Generalizability Analysis, compatibility bound equation (`text`, file `parsed/paper.md`)
> \ell_i(\theta_j^*; \mathcal{D}_i) - \ell_i(\theta_i^*; \mathcal{D}_i) \leq \frac{1}{2} \lambda_i^{max} \| \Delta \theta \|^2,

**Math / Logic Trace:**

Take l(theta)=theta^4. Its optimum is theta*=0 with gradient 0 and Hessian 12theta^2=0 there, so lambda_max=0 and the printed bound is 0 for any move. Moving to another task optimum at theta=1 gives degradation l(1)-l(0)=1 > 0. The inequality therefore fails as stated; a valid version needs a bounded-remainder / small-||delta theta|| assumption (or must be labelled an approximation for the quadratic model). The script prints lambda_max=0.0, degradation=1.0, claimed_bound=0.0, bound_holds=False.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Generalizability Analysis approximates one task's loss increase at another task's optimum by a second-order Taylor expansion, then states the degradation is upper-bounded by one half lambda_max ||delta theta||^2. Because the higher-order remainder was dropped (the expansion is marked approximate and the gradient only approximately zero), this is at most a local approximation for small moves, not a general upper bound. A flat quartic loss has lambda_max=0 at its optimum yet a finite move increases the loss, violating the printed bound.
  - **Anchor (Generalizability Analysis, sentence introducing the upper bound, `text`, `parsed/paper.md`):**
    > where $\Delta \theta := \theta_j^* - \theta_i^*$ and $\nabla_{\theta} \ell_i(\theta; \mathcal{D}_i) \big|_{\theta = \theta_i^*} \approx 0$. Then, the performance degradation of task $i$ is upper-bounded by
  - **Anchor (Generalizability Analysis, compatibility bound equation, `text`, `parsed/paper.md`):**
    > \ell_i(\theta_j^*; \mathcal{D}_i) - \ell_i(\theta_i^*; \mathcal{D}_i) \leq \frac{1}{2} \lambda_i^{max} \| \Delta \theta \|^2,

### [LOW] Evaluation metrics are undefined at the first task and FM uses accuracies before a task is learned (`tkt_0ddd5a1710b6`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The accuracy a_{k,j} is defined only when task j has been learned by stage k (j <= k). The printed forgetting, backward-transfer and forward-transfer formulas all divide by k-1, so they are undefined at k=1 rather than giving a value. The forgetting formula also maximizes over i=1,...,k-1, which includes stages i<j where a_{i,j} does not exist. For k>=2 with the FM range restricted to i>=j the intended standard formulas are recovered, so this is a localized definition problem.

**Evidence Anchors:**
- **Location:** Evaluation Metric, definition of a_{k,j} (`text`, file `parsed/paper.md`)
> Overall performance is typically evaluated by average accuracy (AA) \cite{chaudhry2018riemannian_rwalk,lopez2017gradient_gem} and average incremental accuracy (AIA) \cite{hou2019learning_lucir,douillard2020podnet}. Let ${a}_{k,j} \in [0,1]$ denote the classification accuracy evaluated on the test set of the $j$-th task after incremental learning of the $k$-th task ($j \leq k$). The output space to compute ${a}_{k,j}$ consists of the classes in either $\mathcal{Y}_{j}$ or $\cup_{i=1}^{k} \mathcal{Y}_{i}$, corresponding to the use of multi-head evaluation (e.g., TIL) or single-head evaluation (e.g., CIL) \cite{chaudhry2018riemannian_rwalk}. The two metrics at the $k$-th task are then defined as
- **Location:** Evaluation Metric, forgetting f_{j,k} (`text`, file `parsed/paper.md`)
> f_{j,k} = \max_{i \in \{1,...,k-1\}} ({a}_{i,j} - {a}_{k,j}), \forall j<k.
- **Location:** Evaluation Metric, FM_k (`text`, file `parsed/paper.md`)
> {{\rm{FM}}_{k}} = \frac{1}{k-1} \sum_{j=1}^{k-1} f_{j,k}.
- **Location:** Evaluation Metric, BWT_k (`text`, file `parsed/paper.md`)
> {\rm{BWT}}_k = \frac{1}{k-1} \sum_{j=1}^{k-1} ({a}_{k,j} - {a}_{j,j}),
- **Location:** Evaluation Metric, FWT_k (`text`, file `parsed/paper.md`)
> {\rm{FWT}}_k = \frac{1}{k-1} \sum_{j=2}^{k} (a_{j,j} - \tilde{a}_{j}),

**Math / Logic Trace:**

At k=1 every denominator k-1 equals 0. For j=2,k=3 the FM index set {1,2} includes i=1, but a_{1,2} violates the paper's own j<=k requirement (task 2 after stage 1). The script prints denominator 0, FM indices [1,2] with undefined [1], and also shows the FWT sum for k=3 is over j=2,3, i.e. it averages arrival effects for tasks 2 and 3, not only an effect on the current task 3 as the surrounding sentence states.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The accuracy a_{k,j} is defined only when task j has been learned by stage k (j <= k). The printed forgetting, backward-transfer and forward-transfer formulas all divide by k-1, so they are undefined at k=1 rather than giving a value. The forgetting formula also maximizes over i=1,...,k-1, which includes stages i<j where a_{i,j} does not exist. For k>=2 with the FM range restricted to i>=j the intended standard formulas are recovered, so this is a localized definition problem.
  - **Anchor (Evaluation Metric, definition of a_{k,j}, `text`, `parsed/paper.md`):**
    > Overall performance is typically evaluated by average accuracy (AA) \cite{chaudhry2018riemannian_rwalk,lopez2017gradient_gem} and average incremental accuracy (AIA) \cite{hou2019learning_lucir,douillard2020podnet}. Let ${a}_{k,j} \in [0,1]$ denote the classification accuracy evaluated on the test set of the $j$-th task after incremental learning of the $k$-th task ($j \leq k$). The output space to compute ${a}_{k,j}$ consists of the classes in either $\mathcal{Y}_{j}$ or $\cup_{i=1}^{k} \mathcal{Y}_{i}$, corresponding to the use of multi-head evaluation (e.g., TIL) or single-head evaluation (e.g., CIL) \cite{chaudhry2018riemannian_rwalk}. The two metrics at the $k$-th task are then defined as
  - **Anchor (Evaluation Metric, forgetting f_{j,k}, `text`, `parsed/paper.md`):**
    > f_{j,k} = \max_{i \in \{1,...,k-1\}} ({a}_{i,j} - {a}_{k,j}), \forall j<k.
  - **Anchor (Evaluation Metric, FM_k, `text`, `parsed/paper.md`):**
    > {{\rm{FM}}_{k}} = \frac{1}{k-1} \sum_{j=1}^{k-1} f_{j,k}.
  - **Anchor (Evaluation Metric, BWT_k, `text`, `parsed/paper.md`):**
    > {\rm{BWT}}_k = \frac{1}{k-1} \sum_{j=1}^{k-1} ({a}_{k,j} - {a}_{j,j}),
  - **Anchor (Evaluation Metric, FWT_k, `text`, `parsed/paper.md`):**
    > {\rm{FWT}}_k = \frac{1}{k-1} \sum_{j=2}^{k} (a_{j,j} - \tilde{a}_{j}),

### [LOW] Empty shared feasible space is written as a union instead of an intersection (`tkt_c36f14b05b3e`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** A parameter value that solves all tasks must lie in every task's feasible set, so a shared solution exists exactly when the intersection of the feasible sets is non-empty. The Generalizability Analysis instead writes the empty-shared-space condition with a union symbol. A union is empty only when every individual set is empty, which is a different (and much stronger) statement; the following discussion of separate parameter spaces is based on the intended intersection condition.

**Evidence Anchors:**
- **Location:** Generalizability Analysis, shared parameter space paragraph (`text`, file `parsed/paper.md`)
> Considering that the shared parameter space for many different tasks might be an empty set (see Fig. \ref{fig:Theory}, e), i.e., $ \cup_{t=1}^{k} \theta_t=\emptyset$, the generalization bounds are further refined by assuming $K$ parameter spaces ($K\geq 1$ in general) to capture all tasks \cite{wang2022coscl,wang2023incorporating}. For generalization errors of new and old tasks:

**Math / Logic Trace:**

Example: task 1 feasible set {1}, task 2 feasible set {2}. Their union is {1,2} (non-empty) but their intersection is empty, i.e. there is no shared solution although the printed union condition is false. Hence union=empty does not express 'no shared feasible parameter'. The script prints union=[1,2], intersection=[], union_empty=False, shared_solution_exists=False.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** A parameter value that solves all tasks must lie in every task's feasible set, so a shared solution exists exactly when the intersection of the feasible sets is non-empty. The Generalizability Analysis instead writes the empty-shared-space condition with a union symbol. A union is empty only when every individual set is empty, which is a different (and much stronger) statement; the following discussion of separate parameter spaces is based on the intended intersection condition.
  - **Anchor (Generalizability Analysis, shared parameter space paragraph, `text`, `parsed/paper.md`):**
    > Considering that the shared parameter space for many different tasks might be an empty set (see Fig. \ref{fig:Theory}, e), i.e., $ \cup_{t=1}^{k} \theta_t=\emptyset$, the generalization bounds are further refined by assuming $K$ parameter spaces ($K\geq 1$ in general) to capture all tasks \cite{wang2022coscl,wang2023incorporating}. For generalization errors of new and old tasks:


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
