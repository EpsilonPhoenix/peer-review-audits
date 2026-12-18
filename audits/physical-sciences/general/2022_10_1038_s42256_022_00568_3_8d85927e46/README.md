# Audit Report: Three types of incremental learning

## Executive Summary

- **Paper ID:** `10_1038_s42256_022_00568_3_8d85927e46`
- **Status:** `in_review`
- **Authors:** Gido M. van de Ven, Tinne Tuytelaars, Andreas Savas Tolias
- **Year:** 2022
- **Venue:** Nature Machine Intelligence
- **Discipline:** Physical Sciences
- **DOI:** `10.1038/s42256-022-00568-3`
- **PMCID:** `PMC9771807`
- **Paper Type:** `methodological`
- **Identification Strategy:** Controlled machine-learning benchmark experiments, not a causal identification design: sequential training on Split MNIST and Split CIFAR-100 performed under task-incremental, domain-incremental and class-incremental protocols, with matched architectures/training as far as possible and comparison against None (sequential standard training) lower-target and Joint (trained on all contexts at once) upper-target baselines.
- **Generated At:** 2026-12-18 02:26:59 UTC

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
| Withdrawn (`WITHDRAWN`) | 1 |
| Total Tickets | 2 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Three continual learning scenarios section; Table 1; Fig. 1] (Tables: Table 1): Supervised continual learning falls into three fundamental scenarios distinguished by whether context identity is known at test time and, if not, whether it must be inferred: task-incremental (known, not inferred), domain-incremental (not known, not necessary to infer because contexts share the same outputs), and class-incremental (not known, must be inferred/discriminated across contexts).
  > lack of a common framework. To help address this, we describe three
- **`C2`** [Results section; Table 2 (Split MNIST); Table 3 (Split CIFAR-100)] (Tables: Table 2, Table 3): Difficulty increases sharply from task- to domain- to class-incremental learning on both Split MNIST and Split CIFAR-100, most pronouncedly for parameter regularization: EWC and SI are near the Joint upper target under task-incremental learning, much lower under domain-incremental learning, and essentially at the None lower target under class-incremental learning.
  > pronounced for the parameter regularization methods. On both protocols, EWC and SI performed close to the upper target when context
- **`C3`** [Results section; Discussion; Table 2; Table 3] (Tables: Table 2, Table 3): Replay-based methods perform relatively well in all three scenarios and are among the top performers in each, although their accuracy still falls from task- to domain- to class-incremental learning.
  > Replay-based methods performed relatively well in all three
- **`C4`** [Results section (stored-data comparison, Extended Data Fig. 1 referenced); Discussion; Table 2; Table 3] (Tables: Table 2, Table 3): Among methods using a stored-data memory buffer, simple standard experience replay (ER) usually beats more complex uses of stored data: ER comfortably outperforms A-GEM on all experiments and, on Split MNIST, performs better than FROMP on two of three scenarios, despite A-GEM/FROMP having higher computational cost; iCaRL is the clear improvement over ER only in class-incremental learning with a relatively small buffer.
  > by more complex ways of using stored data. In fact, perhaps surprisingly, on all experiments ER comfortably outperformed A-GEM, and
- **`C5`** [Results section; Discussion; Table 2; Table 3] (Tables: Table 2, Table 3): In class-incremental learning the best-performing methods either use a generative model or store previously seen data: template-based/generative classification (Generative Classifier, iCaRL) and generative/stored-data replay revisit classes not observed together, whereas parameter regularization fails almost completely because it provides no way to compare classes from different contexts.
  > For class-incremental learning, the methods that performed best

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [MEDIUM] Unqualified replay ranking claim contradicted for DGR on Split CIFAR-100 (`tkt_60b4f41f3c36`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Results text says replay-based methods were among the top performers in each scenario on both protocols. In Table 3 for Split CIFAR-100, however, DGR — listed there as a replay method — ranks 9th of 11 in task-incremental learning, 7th of 9 in domain-incremental learning and 8th of 11 in class-incremental learning. In the two harder scenarios it is only about 2 percentage points above the None lower target and 18 to 37 points below the best method. The paper itself later notes that DGR did not perform well on this protocol, so the general sentence overstates the CIFAR-100 evidence; other replay methods such as ER and BI-R do perform near the top, which is why this is a localized wording problem rather than a collapse of the replay conclusion.

**Evidence Anchors:**
- **Location:** Results text, paragraph beginning 'Replay-based methods performed relatively well' (`text`, file `parsed/paper.md`)
> and replay-based methods were among the top performers in each
- **Location:** Table 3 (Split CIFAR-100), DGR row (`table`, file `parsed/paper.md`)
> | Replay | DGR | - | Yes | 71.40 (±0.32) | 20.52 (±0.43) | 9.67 (±0.22) |
- **Location:** Table 3 (Split CIFAR-100), ER row (best domain-incremental method) (`table`, file `parsed/paper.md`)
> |  | ER | 100 | - | 76.43 (±0.24) | 39.00 (±0.34) | 37.57 (±0.21) |
- **Location:** Results text, paragraph on generative-model methods (`text`, file `parsed/paper.md`)
> observed with Split CIFAR-100. In particular, DGR did not perform well

**Math / Logic Trace:**

Ranking all Table 3 entries within each scenario (10 seeds): DGR task-incremental 71.40% is 9th of 11 and 7.74 points below the best non-baseline method (BI-R, 79.14%); domain-incremental 20.52% is 7th of 9, 18.48 points below ER (39.00%) and only 2.10 points above None (18.42%); class-incremental 9.67% is 8th of 11, 37.16 points below the Generative Classifier (46.83%) and only 1.96 points above None (7.71%). The standalone script recomputes these ranks and gaps from the hardcoded Table 3 values. Hence the unqualified statement that replay-based methods were among the top performers in each scenario does not hold for DGR on Split CIFAR-100, even though ER/BI-R support a narrower family-level reading.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Results text says replay-based methods were among the top performers in each scenario on both protocols. In Table 3 for Split CIFAR-100, however, DGR — listed there as a replay method — ranks 9th of 11 in task-incremental learning, 7th of 9 in domain-incremental learning and 8th of 11 in class-incremental learning. In the two harder scenarios it is only about 2 percentage points above the None lower target and 18 to 37 points below the best method. The paper itself later notes that DGR did not perform well on this protocol, so the general sentence overstates the CIFAR-100 evidence; other replay methods such as ER and BI-R do perform near the top, which is why this is a localized wording problem rather than a collapse of the replay conclusion.
  - **Anchor (Results text, paragraph beginning 'Replay-based methods performed relatively well', `text`, `parsed/paper.md`):**
    > and replay-based methods were among the top performers in each
  - **Anchor (Table 3 (Split CIFAR-100), DGR row, `table`, `parsed/paper.md`):**
    > | Replay | DGR | - | Yes | 71.40 (±0.32) | 20.52 (±0.43) | 9.67 (±0.22) |
  - **Anchor (Table 3 (Split CIFAR-100), ER row (best domain-incremental method), `table`, `parsed/paper.md`):**
    > |  | ER | 100 | - | 76.43 (±0.24) | 39.00 (±0.34) | 37.57 (±0.21) |
  - **Anchor (Results text, paragraph on generative-model methods, `text`, `parsed/paper.md`):**
    > observed with Split CIFAR-100. In particular, DGR did not perform well
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed from Table 3: DGR (listed under Replay) ranks 9th of 11 for task-incremental (71.40%), 7th of 9 for domain-incremental (20.52%, only 2.10 points above None at 18.42% and 18.48 below ER at 39.00%), and 8th of 11 for class-incremental (9.67%, only 1.96 above None at 7.71% and 37.16 below the Generative Classifier at 46.83%). The Results sentence is explicitly scoped to both protocols and each scenario, so the later statement that DGR did not perform well on Split CIFAR-100 confirms the exception rather than retracting the blanket ranking sentence. ER and BI-R do perform near the top, so this remains a localized minor overstatement, as the ticket states, not a collapse of the replay conclusion.
  - **Anchor (Results text, paragraph beginning 'Replay-based methods performed relatively well', `text`, `parsed/paper.md`):**
    > Although on both protocols their performance still
  - **Anchor (Results text, paragraph beginning 'Replay-based methods performed relatively well', `text`, `parsed/paper.md`):**
    > and replay-based methods were among the top performers in each
  - **Anchor (Results text, immediately after the replay ranking sentence, `text`, `parsed/paper.md`):**
    > scenario. Template-based classification also performed well with
  - **Anchor (Table 3 (Split CIFAR-100), DGR row, `table`, `parsed/paper.md`):**
    > | Replay | DGR | - | Yes | 71.40 (±0.32) | 20.52 (±0.43) | 9.67 (±0.22) |
  - **Anchor (Table 3 (Split CIFAR-100), ER row, `table`, `parsed/paper.md`):**
    > |  | ER | 100 | - | 76.43 (±0.24) | 39.00 (±0.34) | 37.57 (±0.21) |
  - **Anchor (Results text, paragraph on generative-model methods, `text`, `parsed/paper.md`):**
    > observed with Split CIFAR-100. In particular, DGR did not perform well


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 1)

Preserved for precision auditing, false-positive analysis, and prompt tuning.

<details>
<summary>Expand 1 withdrawn ticket(s)</summary>

### [MEDIUM] No clear iCaRL advantage over ER in Table 3 CIFAR-100 class-incremental results (`tkt_ed553d04473c`)

- **Verdict:** `WITHDRAWN`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Results text says a clear improvement over ER was only observed with iCaRL when the memory buffer was relatively small. That description fits Split MNIST, where iCaRL beats ER by 3.70 points in class-incremental learning, but not the Split CIFAR-100 numbers in Table 3 at the reported budget of 100 examples per class: iCaRL scores 37.83% and ER 37.57%, a difference of only 0.26 points (under 1% in relative terms). Using the reported standard errors, the difference is under one standard error of the difference. Table 3 therefore shows no clear iCaRL advantage on CIFAR-100, so the sentence needs the protocol distinction made explicit. This does not affect the separate finding that ER beats A-GEM clearly on CIFAR-100.

**Evidence Anchors:**
- **Location:** Results text, paragraph on methods using stored data (`text`, file `parsed/paper.md`)
> memory buffer (Extended Data Fig. 1). A clear improvement over ER
- **Location:** Results text, paragraph on methods using stored data (following sentence fragment) (`text`, file `parsed/paper.md`)
> was only observed with iCaRL, and only when the size of the memory
- **Location:** Table 3 (Split CIFAR-100), iCaRL row, class-incremental column (`table`, file `parsed/paper.md`)
> |  | iCaRL | 100 | - | - | - | 37.83 (±0.21) |
- **Location:** Table 3 (Split CIFAR-100), ER row, class-incremental column (`table`, file `parsed/paper.md`)
> |  | ER | 100 | - | 76.43 (±0.24) | 39.00 (±0.34) | 37.57 (±0.21) |

**Math / Logic Trace:**

Table 3 class-incremental (10 seeds, budget 100/class): iCaRL 37.83 +- 0.21 vs ER 37.57 +- 0.21, difference = 0.26 points. With SE(diff)=sqrt(0.21^2+0.21^2)=0.297 (the paper reports no paired per-seed differences), z=0.88, two-sided normal p=0.381; relative difference = 0.69%. By contrast Split MNIST class-incremental in Table 2: iCaRL 92.49 +- 0.12 vs ER 88.79 +- 0.20, difference = 3.70 points, z=15.86. The standalone script recomputes both contrasts from the hardcoded table values. So 'clear improvement' is supported on Split MNIST but not by the CIFAR-100 Table 3 numbers (0.26 points is also practically negligible regardless of pairing).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Results text says a clear improvement over ER was only observed with iCaRL when the memory buffer was relatively small. That description fits Split MNIST, where iCaRL beats ER by 3.70 points in class-incremental learning, but not the Split CIFAR-100 numbers in Table 3 at the reported budget of 100 examples per class: iCaRL scores 37.83% and ER 37.57%, a difference of only 0.26 points (under 1% in relative terms). Using the reported standard errors, the difference is under one standard error of the difference. Table 3 therefore shows no clear iCaRL advantage on CIFAR-100, so the sentence needs the protocol distinction made explicit. This does not affect the separate finding that ER beats A-GEM clearly on CIFAR-100.
  - **Anchor (Results text, paragraph on methods using stored data, `text`, `parsed/paper.md`):**
    > memory buffer (Extended Data Fig. 1). A clear improvement over ER
  - **Anchor (Results text, paragraph on methods using stored data (following sentence fragment), `text`, `parsed/paper.md`):**
    > was only observed with iCaRL, and only when the size of the memory
  - **Anchor (Table 3 (Split CIFAR-100), iCaRL row, class-incremental column, `table`, `parsed/paper.md`):**
    > |  | iCaRL | 100 | - | - | - | 37.83 (±0.21) |
  - **Anchor (Table 3 (Split CIFAR-100), ER row, class-incremental column, `table`, `parsed/paper.md`):**
    > |  | ER | 100 | - | 76.43 (±0.24) | 39.00 (±0.34) | 37.57 (±0.21) |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** The Table 3 arithmetic is correct (iCaRL 37.83 vs ER 37.57 at 100 examples/class, 0.26 points), but the ticket mis-scopes the authors' sentence. The sentence is expressly conditional on a relatively small buffer and follows the statement that the buffer-size results held across different sizes in Extended Data Fig. 1; Methods likewise state that 100/class applied except for the Extended Data Fig. 1 experiments. In Extended Data Fig. 1 panel b (Split CIFAR-100, class-incremental), the iCaRL line is clearly above the ER line at small budgets (from 1 up to roughly 20-50/class) and the lines converge/cross only around the larger budget consistent with the Table 3 tie at 100/class. The conditional claim is therefore supported on CIFAR-100 as well as MNIST, and no protocol distinction is missing. The ticket tests a small-buffer statement against the standard 100/class table entry.
  - **Anchor (Results text, stored-data paragraph immediately before the iCaRL sentence, `text`, `parsed/paper.md`):**
    > These results held for different sizes of the
  - **Anchor (Results text, stored-data paragraph, `text`, `parsed/paper.md`):**
    > memory buffer (Extended Data Fig. 1). A clear improvement over ER
  - **Anchor (Results text, stored-data paragraph, `text`, `parsed/paper.md`):**
    > was only observed with iCaRL, and only when the size of the memory
  - **Anchor (Results text, stored-data paragraph, `text`, `parsed/paper.md`):**
    > buffer was relatively small.
  - **Anchor (Methods, Memory buffer and generative models, `text`, `parsed/paper.md`):**
    > Except for the experiments in Extended Data Fig. 1, 100
  - **Anchor (Methods, Memory buffer and generative models, `text`, `parsed/paper.md`):**
    > examples per class were allowed to be stored in the memory buffer (that
  - **Anchor (Extended Data Fig. 1 caption, `text`, `parsed/paper.md`):**
    > different methods that use stored data on Split MNIST (a) and on Split
  - **Anchor (Extended Data Fig. 1 caption, `text`, `parsed/paper.md`):**
    > CIFAR-100 (b) as a function of the number of examples per class that is allowed to
  - **Anchor (Table 3 (Split CIFAR-100), iCaRL row at standard 100/class budget, `table`, `parsed/paper.md`):**
    > |  | iCaRL | 100 | - | - | - | 37.83 (±0.21) |
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `WITHDRAWN`
  - **Rationale:** WITHDRAWN: the meta-reviewer's scope evidence invalidates the R1 test. The authors did not claim an iCaRL advantage at the standard Table 3 budget; they qualified the claim as holding 'only when the size of the memory buffer was relatively small', immediately after citing Extended Data Fig. 1 for different buffer sizes. Methods likewise states that 100 examples per class applied except for the Extended Data Fig. 1 experiments, and the Extended Data Fig. 1 caption states that panel (b) varies the number of examples per class on Split CIFAR-100. In panel (b) for class-incremental learning, the iCaRL line sits clearly above the ER line at small budgets (from 1 per class up to tens per class) and the two lines converge near 100 per class, which is exactly the near-tie shown in Table 3 (iCaRL 37.83 vs ER 37.57 at 100/class). The Table 3 arithmetic was correct, but it tested a small-buffer conditional statement against the wrong budget, so it does not contradict the conditional claim and no missing protocol distinction is established.
  - **Anchor (Results text, stored-data paragraph, `text`, `parsed/paper.md`):**
    > was only observed with iCaRL, and only when the size of the memory
  - **Anchor (Results text, stored-data paragraph, `text`, `parsed/paper.md`):**
    > buffer was relatively small.
  - **Anchor (Results text, stored-data paragraph, `text`, `parsed/paper.md`):**
    > memory buffer (Extended Data Fig. 1). A clear improvement over ER
  - **Anchor (Methods, Memory buffer and generative models, `text`, `parsed/paper.md`):**
    > Except for the experiments in Extended Data Fig. 1, 100
  - **Anchor (Methods, Memory buffer and generative models, `text`, `parsed/paper.md`):**
    > examples per class were allowed to be stored in the memory buffer (that
  - **Anchor (Extended Data Fig. 1 caption, `text`, `parsed/paper.md`):**
    > CIFAR-100 (b) as a function of the number of examples per class that is allowed to
  - **Anchor (Table 3 (Split CIFAR-100), iCaRL row at standard 100/class budget where lines converge, `table`, `parsed/paper.md`):**
    > |  | iCaRL | 100 | - | - | - | 37.83 (±0.21) |

</details>
