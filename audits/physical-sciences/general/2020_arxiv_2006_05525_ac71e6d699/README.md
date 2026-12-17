# Audit Report: Knowledge Distillation: A Survey

## Executive Summary

- **Paper ID:** `arxiv_2006_05525_ac71e6d699`
- **Status:** `in_review`
- **Authors:** Jianping Gou, Baosheng Yu, Stephen John Maybank, Dacheng Tao
- **Year:** 2020
- **Venue:** International Journal of Computer Vision
- **Discipline:** Physical Sciences
- **DOI:** `10.1007/s11263-021-01453-z`
- **arXiv ID:** `2006.05525`
- **Paper Type:** `review_survey`
- **Identification Strategy:** None - narrative literature survey and synthesis of published results; no primary causal identification strategy, experiment, or estimator is implemented in this paper
- **Generated At:** 2026-12-17 22:45:39 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 6 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 1 |
| Total Tickets | 7 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Performance Comparison section, concluding paragraph after Tables tbp10 and tbp100 (Table 5 and Table 6, CIFAR10 and CIFAR100)] (Tables: table_5, table_6): Knowledge distillation is an effective and efficient technique for compressing deep models, as concluded from the CIFAR-10 and CIFAR-100 performance comparison across teacher-student methods.
  > Through the performance comparison of different knowledge distillation methods, it can be easily concluded that knowledge distillation is an effective and efficient technique of compressing deep models.
- **`C2`** [Performance Comparison section, enumerated observations from Tables tbp10 and tbp100 (Table 5 and Table 6)] (Tables: table_5, table_6): Online knowledge distillation through collaborative learning (deep mutual learning and related collaborative methods) can significantly improve the performance of deep models.
  > \item The online knowledge distillation through collaborative learning \citep{ZhangY2018,YaoA2020} can significantly improve the performance of the deep models.
- **`C3`** [Performance Comparison section, enumerated observations from Tables tbp10 and tbp100 (Table 5 and Table 6, Self-Distillation sections)] (Tables: table_5, table_6): Self-knowledge distillation methods can improve the performance of deep models compared with individually trained baselines.
  > \item The self-knowledge distillation \citep{YangCXie2019,YuanL2019,XuLiu2019,Sukmin2019} can well improve the performance of the deep models.
- **`C4`** [Performance Comparison section, enumerated observations from Tables tbp10 and tbp100 (Table 5 and Table 6, Knowledge columns)] (Tables: table_5, table_6): Offline distillation methods often transfer feature-based knowledge, whereas online distillation methods often transfer response-based knowledge.
  > \item The offline and online distillation methods often transfer feature-based knowledge and response-based knowledge, respectively.
- **`C5`** [Performance Comparison section, enumerated observations from Tables tbp10 and tbp100 (Table 5 and Table 6)] (Tables: table_5, table_6): The performance of lightweight student models can be improved by knowledge transfer from high-capacity teacher models.
  > \item The performance of the lightweight deep models (student) can be improved by the knowledge transfer from the high-capacity teacher models.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 6)

### [HIGH] Efficiency and compression size are concluded but never measured (`tkt_9d43c2cad214`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The survey concludes that knowledge distillation is an effective and efficient technique for compressing deep models, based on its CIFAR10 and CIFAR100 comparison tables. Those tables report only accuracy: the columns are method, knowledge type, teacher baseline accuracy, student baseline accuracy, and distilled accuracy. No column gives model size, parameter count, amount of computation, memory use, running time, or energy use, so how efficient or how compressed the student models are is never quantified. Some rows also pair identical teacher and student architectures, for example ResNet14 at 66.88% for both teacher and student in CIFAR100 rising to 68.40% after distillation, which shows an accuracy gain with no reduction in model architecture in that row. The accuracy-improvement part of the conclusion is visible in the tables, but the efficiency and compression part is not measured there.

**Evidence Anchors:**
- **Location:** Performance Comparison section, concluding paragraph after the CIFAR10 and CIFAR100 tables (`text`, file `parsed/paper.md`)
> Through the performance comparison of different knowledge distillation methods, it can be easily concluded that knowledge distillation is an effective and efficient technique of compressing deep models.
- **Location:** Performance Comparison section, description of the CIFAR10 and CIFAR100 tables (`text`, file `parsed/paper.md`)
> the experimental classification accuracy results (%) of the KD methods are directly derived from the corresponding original papers
- **Location:** CIFAR10 performance table (Table 5), header row; the CIFAR100 table (Table 6) uses the same header row (`table`, file `parsed/paper.md`)
> | Methods | Knowledge | Teacher (baseline) | Student (baseline) | Accuracies |
- **Location:** CIFAR100 performance table (Table 6), ACNs row with ResNet14 as both teacher and student (`table`, file `parsed/paper.md`)
> | ACNs \citep{ZhangH2021} | ResK | ResNet14 (66.88) | ResNet14 (66.88) | 68.40 (1.52 $\uparrow$) |

**Math / Logic Trace:**

1) Claimed conclusion (C1) has two parts: effective (accuracy improves) and efficient compression (smaller/cheaper/faster). 2) The evidence invoked is the CIFAR10/CIFAR100 comparison, described in the paper itself as classification accuracy results (%). 3) Header check on the transcribed columns [Methods, Knowledge, Teacher (baseline), Student (baseline), Accuracies] gives 0 of 5 columns measuring parameter count, computation, memory, latency/time, energy, or model size; architecture names alone give no quantified compression ratio or cost saving and no training-cost accounting. 4) Of the 73 method rows across the two tables (29 + 44), the 7 rows with identical teacher/student architecture names (e.g., CIFAR100 ACNs ResNet14 66.88% -> 66.88% -> 68.40%) improve accuracy with baseline difference 0.00 and no architecture reduction, so they cannot support a compression conclusion. Hence accuracy effectiveness is shown for many rows, but efficiency/compression magnitude is not identified by the tabulated evidence. This weakens, rather than wholly overturns, C1, so it is major rather than critical.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The survey concludes that knowledge distillation is an effective and efficient technique for compressing deep models, based on its CIFAR10 and CIFAR100 comparison tables. Those tables report only accuracy: the columns are method, knowledge type, teacher baseline accuracy, student baseline accuracy, and distilled accuracy. No column gives model size, parameter count, amount of computation, memory use, running time, or energy use, so how efficient or how compressed the student models are is never quantified. Some rows also pair identical teacher and student architectures, for example ResNet14 at 66.88% for both teacher and student in CIFAR100 rising to 68.40% after distillation, which shows an accuracy gain with no reduction in model architecture in that row. The accuracy-improvement part of the conclusion is visible in the tables, but the efficiency and compression part is not measured there.
  - **Anchor (Performance Comparison section, concluding paragraph after the CIFAR10 and CIFAR100 tables, `text`, `parsed/paper.md`):**
    > Through the performance comparison of different knowledge distillation methods, it can be easily concluded that knowledge distillation is an effective and efficient technique of compressing deep models.
  - **Anchor (Performance Comparison section, description of the CIFAR10 and CIFAR100 tables, `text`, `parsed/paper.md`):**
    > the experimental classification accuracy results (%) of the KD methods are directly derived from the corresponding original papers
  - **Anchor (CIFAR10 performance table (Table 5), header row; the CIFAR100 table (Table 6) uses the same header row, `table`, `parsed/paper.md`):**
    > | Methods | Knowledge | Teacher (baseline) | Student (baseline) | Accuracies |
  - **Anchor (CIFAR100 performance table (Table 6), ACNs row with ResNet14 as both teacher and student, `table`, `parsed/paper.md`):**
    > | ACNs \citep{ZhangH2021} | ResK | ResNet14 (66.88) | ResNet14 (66.88) | 68.40 (1.52 $\uparrow$) |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified and found no valid defense in the Performance Comparison section, Tables 5 and 6, the Discussion/Challenges, the paper's sole footnote (a definition of 'hint'), or any appendix/replication material (none are present). The paper itself describes the tabulated evidence as classification accuracy results only, and the table headers [Methods, Knowledge, Teacher (baseline), Student (baseline), Accuracies] contain 0 of 5 columns measuring parameter count, computation, memory, latency/time, energy, or model size. I recounted the parsed tables: 29 CIFAR10 rows + 44 CIFAR100 rows = 73 rows, of which 7 have identical teacher and student architecture names (4 on CIFAR10, 3 on CIFAR100, e.g. ACNs ResNet14 at 66.88% for both on CIFAR100 rising to 68.40%), so those rows show an accuracy gain with no architecture reduction. Architecture names elsewhere give at most a qualitative smaller/larger ordering, with no quantified compression ratio or cost saving, and the text elsewhere acknowledges that the complex teacher's huge training time cannot be avoided, which the conclusion does not account for. The accuracy ('effective') half of the conclusion is visible in the tables, but the 'efficient technique of compressing' half is not measured by the comparison invoked for it. This weakens rather than wholly overturns the claim, consistent with major impact.
  - **Anchor (Performance Comparison section, concluding paragraph after the CIFAR10 and CIFAR100 tables, `text`, `parsed/paper.md`):**
    > Through the performance comparison of different knowledge distillation methods, it can be easily concluded that knowledge distillation is an effective and efficient technique of compressing deep models.
  - **Anchor (Performance Comparison section, description of the CIFAR10 and CIFAR100 tables, `text`, `parsed/paper.md`):**
    > the experimental classification accuracy results (%) of the KD methods are directly derived from the corresponding original papers
  - **Anchor (CIFAR10 performance table (Table 5), header row; the CIFAR100 table (Table 6) uses the same header row, `table`, `parsed/paper.md`):**
    > | Methods | Knowledge | Teacher (baseline) | Student (baseline) | Accuracies |
  - **Anchor (CIFAR100 performance table (Table 6), ACNs row with ResNet14 as both teacher and student, `table`, `parsed/paper.md`):**
    > | ACNs \citep{ZhangH2021} | ResK | ResNet14 (66.88) | ResNet14 (66.88) | 68.40 (1.52 $\uparrow$) |
  - **Anchor (Offline Distillation section, discussion of two-phase training cost, `text`, `parsed/paper.md`):**
    > the complex high-capacity teacher model with huge training time can not be avoided

### [MEDIUM] Application-wide success claims go beyond the CIFAR-only numbers shown (`tkt_88a4609a9fc8`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Applications sections extend strong conclusions far beyond the CIFAR10 and CIFAR100 image-classification accuracy tables: efficient and effective learning for many visual recognition tasks, easily and effectively solving many multilingual language tasks, satisfying real-time, limited-resource and high-accuracy needs in speech recognition, easily solving cross-domain speech problems, and successful use in recommender systems and against adversarial attacks. Those sections describe many cited methods but report no accuracy, error-rate, model-size, speed, or other numerical results for visual, language, speech, recommendation, privacy, or adversarial applications. The paper's own challenges discussion also says a student can learn little from some teachers because of the capacity gap and that understanding of the empirical evaluations remains insufficient, which sits uneasily with unqualified words such as easily and successfully. Citations show that methods were tried in these areas, but the strength of the summarised claims is not substantiated by any numbers presented in the survey itself.

**Evidence Anchors:**
- **Location:** Applications section, opening paragraph (`text`, file `parsed/paper.md`)
> As an effective technique for the compression and acceleration of deep neural networks, knowledge distillation has been widely used in different fields of artificial intelligence, including visual recognition, speech recognition, natural language processing (NLP), and recommendation systems.
- **Location:** KD in Visual Recognition section, summarised observations (`text`, file `parsed/paper.md`)
> \item Knowledge distillation provides efficient and effective teacher-student learning for a variety of different visual recognition tasks, because a lightweight student network can be easily trained under the guidance of the high-capacity teacher networks.
- **Location:** KD in NLP section, summarised observations (`text`, file `parsed/paper.md`)
> \item The teacher-student knowledge transfer can easily and effectively solve many multilingual tasks, considering that knowledge from multilingual models can be transferred and shared by each other.
- **Location:** KD in Speech Recognition section, summarised observations (`text`, file `parsed/paper.md`)
> \item The lightweight student model can satisfy the practical requirements of speech recognition, such as real-time responses, use of limited resources and high recognition accuracy.
- **Location:** KD in Speech Recognition section, summarised observations (`text`, file `parsed/paper.md`)
> \item Knowledge distillation using teacher-student knowledge transfer can easily solve the cross-domain or cross-modal speech recognition in applications such as multi-accent and multilingual speech recognition.
- **Location:** KD in Other Applications section, recommender systems paragraph (`text`, file `parsed/paper.md`)
> knowledge distillation has been successfully applied in recommender systems for deep model compression and acceleration
- **Location:** Performance Comparison section, description of the tabulated datasets (`text`, file `parsed/paper.md`)
> The two datasets are CIFAR10 and CIFAR100
- **Location:** Challenges section in Conclusion and Discussion (`text`, file `parsed/paper.md`)
> some recent works find that the student model can learn little from some teacher models due to the model capacity gap between the teacher model and the student model
- **Location:** Challenges section in Conclusion and Discussion (`text`, file `parsed/paper.md`)
> the understanding of knowledge distillation including theoretical explanations and empirical evaluations remains insufficient

**Math / Logic Trace:**

1) Scope of tabulated evidence: the Performance Comparison section describes only two datasets, CIFAR10 and CIFAR100 image classification, and only accuracy results (%). 2) Scope of the application claims: 9 transcribed summary sentences across 4 areas (visual recognition, NLP, speech recognition, other applications) use strong wording (13 hits for efficient/effective/easily/successfully/real-time/high recognition accuracy in the standalone recount) but contain 0 numeric percentage results. 3) A full-text scan of the Applications sections likewise found no percentage results and no parameter/FLOP/latency measures for those domains; support offered there is citation lists describing methods, not comparative outcomes. 4) Internal tension: the Challenges section states students can learn little from some teachers because of the capacity gap and that empirical understanding remains insufficient, contradicting unqualified 'easily trained' / 'easily and effectively solve' language. Therefore the existence of applications is documented, but their claimed efficiency, effectiveness, ease, and real-time/high-accuracy success are generalised beyond the evidence presented in this survey.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Applications sections extend strong conclusions far beyond the CIFAR10 and CIFAR100 image-classification accuracy tables: efficient and effective learning for many visual recognition tasks, easily and effectively solving many multilingual language tasks, satisfying real-time, limited-resource and high-accuracy needs in speech recognition, easily solving cross-domain speech problems, and successful use in recommender systems and against adversarial attacks. Those sections describe many cited methods but report no accuracy, error-rate, model-size, speed, or other numerical results for visual, language, speech, recommendation, privacy, or adversarial applications. The paper's own challenges discussion also says a student can learn little from some teachers because of the capacity gap and that understanding of the empirical evaluations remains insufficient, which sits uneasily with unqualified words such as easily and successfully. Citations show that methods were tried in these areas, but the strength of the summarised claims is not substantiated by any numbers presented in the survey itself.
  - **Anchor (Applications section, opening paragraph, `text`, `parsed/paper.md`):**
    > As an effective technique for the compression and acceleration of deep neural networks, knowledge distillation has been widely used in different fields of artificial intelligence, including visual recognition, speech recognition, natural language processing (NLP), and recommendation systems.
  - **Anchor (KD in Visual Recognition section, summarised observations, `text`, `parsed/paper.md`):**
    > \item Knowledge distillation provides efficient and effective teacher-student learning for a variety of different visual recognition tasks, because a lightweight student network can be easily trained under the guidance of the high-capacity teacher networks.
  - **Anchor (KD in NLP section, summarised observations, `text`, `parsed/paper.md`):**
    > \item The teacher-student knowledge transfer can easily and effectively solve many multilingual tasks, considering that knowledge from multilingual models can be transferred and shared by each other.
  - **Anchor (KD in Speech Recognition section, summarised observations, `text`, `parsed/paper.md`):**
    > \item The lightweight student model can satisfy the practical requirements of speech recognition, such as real-time responses, use of limited resources and high recognition accuracy.
  - **Anchor (KD in Speech Recognition section, summarised observations, `text`, `parsed/paper.md`):**
    > \item Knowledge distillation using teacher-student knowledge transfer can easily solve the cross-domain or cross-modal speech recognition in applications such as multi-accent and multilingual speech recognition.
  - **Anchor (KD in Other Applications section, recommender systems paragraph, `text`, `parsed/paper.md`):**
    > knowledge distillation has been successfully applied in recommender systems for deep model compression and acceleration
  - **Anchor (Performance Comparison section, description of the tabulated datasets, `text`, `parsed/paper.md`):**
    > The two datasets are CIFAR10 and CIFAR100
  - **Anchor (Challenges section in Conclusion and Discussion, `text`, `parsed/paper.md`):**
    > some recent works find that the student model can learn little from some teacher models due to the model capacity gap between the teacher model and the student model
  - **Anchor (Challenges section in Conclusion and Discussion, `text`, `parsed/paper.md`):**
    > the understanding of knowledge distillation including theoretical explanations and empirical evaluations remains insufficient
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified across the full Applications sections (visual recognition, NLP, speech recognition, other applications), the Challenges/Discussion, and the sole footnote; there is no appendix or replication material supplying the missing numbers. The only tabulated performance evidence in the survey is CIFAR10/CIFAR100 image-classification accuracy. A full-text scan of the Applications sections found zero percentage performance results and no error-rate, model-size, parameter, FLOP, or latency measures for those domains (mentions such as a 2,000-hour, 5-language speech task describe dataset scale, not outcomes); support there is lists of cited methods and qualitative descriptions. Against that, the summary bullets assert efficient/effective/easy success across four areas, including solving many multilingual tasks easily and satisfying real-time, limited-resource and high-accuracy speech requirements, without comparative numbers in the survey itself. The Challenges section, far from defending this wording, states that students can learn little from some teachers because of the capacity gap and that theoretical and empirical understanding remains insufficient, which sits uneasily with unqualified 'easily'/'successfully' language. Citations document that methods were tried in these areas, but the strength, ease, efficiency and real-time/high-accuracy claims are generalised beyond the evidence presented in this survey, consistent with major impact.
  - **Anchor (Applications section, opening paragraph, `text`, `parsed/paper.md`):**
    > As an effective technique for the compression and acceleration of deep neural networks, knowledge distillation has been widely used in different fields of artificial intelligence, including visual recognition, speech recognition, natural language processing (NLP), and recommendation systems.
  - **Anchor (KD in Visual Recognition section, summarised observations, `text`, `parsed/paper.md`):**
    > \item Knowledge distillation provides efficient and effective teacher-student learning for a variety of different visual recognition tasks, because a lightweight student network can be easily trained under the guidance of the high-capacity teacher networks.
  - **Anchor (KD in NLP section, summarised observations, `text`, `parsed/paper.md`):**
    > \item The teacher-student knowledge transfer can easily and effectively solve many multilingual tasks, considering that knowledge from multilingual models can be transferred and shared by each other.
  - **Anchor (KD in Speech Recognition section, summarised observations, `text`, `parsed/paper.md`):**
    > \item The lightweight student model can satisfy the practical requirements of speech recognition, such as real-time responses, use of limited resources and high recognition accuracy.
  - **Anchor (KD in Speech Recognition section, summarised observations, `text`, `parsed/paper.md`):**
    > \item Knowledge distillation using teacher-student knowledge transfer can easily solve the cross-domain or cross-modal speech recognition in applications such as multi-accent and multilingual speech recognition.
  - **Anchor (KD in Other Applications section, recommender systems paragraph, `text`, `parsed/paper.md`):**
    > knowledge distillation has been successfully applied in recommender systems for deep model compression and acceleration
  - **Anchor (Performance Comparison section, description of the tabulated datasets, `text`, `parsed/paper.md`):**
    > The two datasets are CIFAR10 and CIFAR100
  - **Anchor (Challenges section in Conclusion and Discussion, `text`, `parsed/paper.md`):**
    > some recent works find that the student model can learn little from some teacher models due to the model capacity gap between the teacher model and the student model
  - **Anchor (Challenges section in Conclusion and Discussion, `text`, `parsed/paper.md`):**
    > the understanding of knowledge distillation including theoretical explanations and empirical evaluations remains insufficient
  - **Anchor (KD in Speech Recognition section, qualitative description with dataset size but no accuracy/error outcome, `text`, `parsed/paper.md`):**
    > The learned student model performs well on 2,000-hour large vocabulary continuous speech recognition (LVCSR) tasks in 5 languages.

### [MEDIUM] Same method listed with different knowledge types in Table 3 and in the CIFAR tables (`tkt_bb2ede0f85b1`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** One cited method (Zhao et al. 2020, labelled CTKD in the CIFAR tables) is given two different knowledge listings: Table 3 ticks response-based and feature-based knowledge and marks relation-based knowledge absent, while both CIFAR tables list relation-based and feature-based knowledge with no response-based knowledge. The response-based and relation-based entries are exactly swapped between tables while the feature-based entry agrees, so at least one table misclassifies the method and any count of offline knowledge types depends on which table a reader trusts.

**Evidence Anchors:**
- **Location:** Table 3 caption (knowledge-type abbreviations) (`table`)
> The response-based knowledge, feature-based knowledge and relation-based knowledge are abbreviated as `ResK', `FeaK' and `RelK', respectively.
- **Location:** Table 3, Offline Distillation rows (Zhao et al. 2020) (`table`)
> | \cite{ZhaoH2020} | \CheckmarkBold | \CheckmarkBold | \XSolidBold |
- **Location:** Table 5, Offline Distillation rows (CTKD) (`table`)
> | CTKD \citep{ZhaoH2020} | RelK, FeaK | WRN-40-1 (93.43) | WRN-16-1 (91.28) | 92.50 (1.22 $\uparrow$) |
- **Location:** Table 6, Offline Distillation rows (CTKD) (`table`)
> | CTKD \citep{ZhaoH2020} | RelK, FeaK | ResNet110 (72.65) | ResNet20 (68.33) | 70.75 (2.42 $\uparrow$) |

**Math / Logic Trace:**

Table 3 row = {response-based, feature-based}; Table 5 row = Table 6 row = {relation-based, feature-based}. Symmetric difference = {response-based, relation-based}; tables 5 and 6 agree with each other. A single-row swap cannot be reconciled by the two CIFAR rows using different teacher-student pairs, because the Knowledge column is a property of the method, not of the pair.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** One cited method (Zhao et al. 2020, labelled CTKD in the CIFAR tables) is given two different knowledge listings: Table 3 ticks response-based and feature-based knowledge and marks relation-based knowledge absent, while both CIFAR tables list relation-based and feature-based knowledge with no response-based knowledge. The response-based and relation-based entries are exactly swapped between tables while the feature-based entry agrees, so at least one table misclassifies the method and any count of offline knowledge types depends on which table a reader trusts.
  - **Anchor (Table 3 caption (knowledge-type abbreviations), `table`):**
    > The response-based knowledge, feature-based knowledge and relation-based knowledge are abbreviated as `ResK', `FeaK' and `RelK', respectively.
  - **Anchor (Table 3, Offline Distillation rows (Zhao et al. 2020), `table`):**
    > | \cite{ZhaoH2020} | \CheckmarkBold | \CheckmarkBold | \XSolidBold |
  - **Anchor (Table 5, Offline Distillation rows (CTKD), `table`):**
    > | CTKD \citep{ZhaoH2020} | RelK, FeaK | WRN-40-1 (93.43) | WRN-16-1 (91.28) | 92.50 (1.22 $\uparrow$) |
  - **Anchor (Table 6, Offline Distillation rows (CTKD), `table`):**
    > | CTKD \citep{ZhaoH2020} | RelK, FeaK | ResNet110 (72.65) | ResNet20 (68.33) | 70.75 (2.42 $\uparrow$) |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in the paper text and tables. Table 3's columns are ResK, FeaK, RelK (per its caption abbreviations), and the ZhaoH2020 row ticks ResK and FeaK and crosses RelK. Both CIFAR tables list the same citation, labelled CTKD, as RelK, FeaK with no ResK. The feature-based entry agrees, but response-based and relation-based are exactly swapped, and Tables 5 and 6 agree with each other against Table 3. I found no footnote, appendix, discussion passage, or variant note in the survey explaining that the multi-teacher entry and the CIFAR entries describe different knowledge variants of the same cited method, so at least one taxonomy listing misclassifies CTKD.
  - **Anchor (Table 3 caption (knowledge-type abbreviations), `table`):**
    > The response-based knowledge, feature-based knowledge and relation-based knowledge are abbreviated as `ResK', `FeaK' and `RelK', respectively.
  - **Anchor (Table 3, Offline Distillation rows (Zhao et al. 2020), `table`):**
    > | \cite{ZhaoH2020} | \CheckmarkBold | \CheckmarkBold | \XSolidBold |
  - **Anchor (Table 5, Offline Distillation rows (CTKD), `table`):**
    > | CTKD \citep{ZhaoH2020} | RelK, FeaK | WRN-40-1 (93.43) | WRN-16-1 (91.28) | 92.50 (1.22 $\uparrow$) |
  - **Anchor (Table 6, Offline Distillation rows (CTKD), `table`):**
    > | CTKD \citep{ZhaoH2020} | RelK, FeaK | ResNet110 (72.65) | ResNet20 (68.33) | 70.75 (2.42 $\uparrow$) |

### [MEDIUM] Correlation-congruence method described with feature knowledge in text but listed without it in the CIFAR-100 table (`tkt_f7f4a421ee3a`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the graph-based distillation discussion the survey says this method (Peng et al. 2019, labelled CCKD) matched response-based and feature-based knowledge and also used graph-based knowledge, and it explains that graph-based knowledge falls in line with relation-based knowledge. The CIFAR-100 table, however, lists the method with relation-based and response-based knowledge only, omitting the feature-based component described in the text. Text and table therefore disagree on a core taxonomy label for the same method.

**Evidence Anchors:**
- **Location:** Graph-Based Distillation section, opening paragraph (`text`)
> As described in Section \ref{3.3}, the graph-based knowledge falls in line of relation-based knowledge.
- **Location:** Graph-Based Distillation section (`text`)
> \cite{Peng2019} not only matched the response-based and feature-based knowledge, but also used the graph-based knowledge.
- **Location:** Table 6, Offline Distillation rows (CCKD) (`table`)
> | CCKD \citep{Peng2019} | RelK, ResK | ResNet110 (---) | ResNet20 (68.40) | 72.40 (4.00 $\uparrow$) |

**Math / Logic Trace:**

Text set = {response-based, feature-based} (explicit) union {graph-based} (explicit), with graph-based = relation-based by the survey's own sentence, giving {response-based, feature-based, relation-based}. Table 6 set = {relation-based, response-based}. Missing from table = {feature-based}; nothing in the table is absent from the text. The CIFAR-100 Knowledge column is presented as the method's knowledge types, so the omission is an internal inconsistency, not a within-category summary choice.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the graph-based distillation discussion the survey says this method (Peng et al. 2019, labelled CCKD) matched response-based and feature-based knowledge and also used graph-based knowledge, and it explains that graph-based knowledge falls in line with relation-based knowledge. The CIFAR-100 table, however, lists the method with relation-based and response-based knowledge only, omitting the feature-based component described in the text. Text and table therefore disagree on a core taxonomy label for the same method.
  - **Anchor (Graph-Based Distillation section, opening paragraph, `text`):**
    > As described in Section \ref{3.3}, the graph-based knowledge falls in line of relation-based knowledge.
  - **Anchor (Graph-Based Distillation section, `text`):**
    > \cite{Peng2019} not only matched the response-based and feature-based knowledge, but also used the graph-based knowledge.
  - **Anchor (Table 6, Offline Distillation rows (CCKD), `table`):**
    > | CCKD \citep{Peng2019} | RelK, ResK | ResNet110 (---) | ResNet20 (68.40) | 72.40 (4.00 $\uparrow$) |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. The graph-based section states explicitly that Peng2019 matched response-based and feature-based knowledge and also used graph-based knowledge, and states that graph-based knowledge falls in line with relation-based knowledge, giving a text set of response-based, feature-based and relation-based knowledge. Table 6 lists CCKD (Peng2019) as RelK, ResK only, omitting the feature-based component. I checked the relation-based discussion and Table 2 (CCKD listed by instance relation) and found no note stating that the CIFAR-100 table lists only a subset of knowledge types for this method, so the text and table remain internally inconsistent on a core taxonomy label.
  - **Anchor (Graph-Based Distillation section, opening paragraph, `text`):**
    > As described in Section \ref{3.3}, the graph-based knowledge falls in line of relation-based knowledge.
  - **Anchor (Graph-Based Distillation section, `text`):**
    > \cite{Peng2019} not only matched the response-based and feature-based knowledge, but also used the graph-based knowledge.
  - **Anchor (Table 6, Offline Distillation rows (CCKD), `table`):**
    > | CCKD \citep{Peng2019} | RelK, ResK | ResNet110 (---) | ResNet20 (68.40) | 72.40 (4.00 $\uparrow$) |

### [MEDIUM] Pair-wise relationship method listed only as response-based in the cross-modal table (`tkt_6ad516dd6e26`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The cross-modal section describes this method (Tian et al. 2020) as introducing a contrastive loss to transfer a pair-wise relationship across modalities, and the relation-based section both defines relation-based knowledge in terms of relationships between layers or samples and cites this work for structured knowledge. Table 4 nevertheless lists the method with response-based knowledge only and no relation-based knowledge. By the survey's own definitions the described transfer is relationship-based, so the table entry contradicts the text and inflates the count of offline response-based-only cross-modal rows.

**Evidence Anchors:**
- **Location:** Cross-Modal Distillation section (`text`)
> \cite{Tian2020} introduced a contrastive loss to transfer pair-wise relationship across different modalities.
- **Location:** Relation-Based Knowledge section, opening (`text`)
> Relation-based knowledge further explores the relationships between different layers or data samples.
- **Location:** Relation-Based Knowledge section, paragraph on structured knowledge (`text`)
> such as structured knowledge of the data \citep{LiuC2019,ChenH2018,Peng2019,Tung2019,Tian2020}
- **Location:** Table 4, cross-modal rows (Tian 2020) (`table`)
> | \cite{Tian2020} | RGB images | Depth images | ResK | Offline |

**Math / Logic Trace:**

Text description = transfer of a pair-wise relationship = relationship-based knowledge under the survey definition ('relationships between different layers or data samples'). Table 4 listing = {response-based}. Intersection is empty: the table's sole knowledge type is not the type the text describes, and the described type (relation-based) is absent from the table.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The cross-modal section describes this method (Tian et al. 2020) as introducing a contrastive loss to transfer a pair-wise relationship across modalities, and the relation-based section both defines relation-based knowledge in terms of relationships between layers or samples and cites this work for structured knowledge. Table 4 nevertheless lists the method with response-based knowledge only and no relation-based knowledge. By the survey's own definitions the described transfer is relationship-based, so the table entry contradicts the text and inflates the count of offline response-based-only cross-modal rows.
  - **Anchor (Cross-Modal Distillation section, `text`):**
    > \cite{Tian2020} introduced a contrastive loss to transfer pair-wise relationship across different modalities.
  - **Anchor (Relation-Based Knowledge section, opening, `text`):**
    > Relation-based knowledge further explores the relationships between different layers or data samples.
  - **Anchor (Relation-Based Knowledge section, paragraph on structured knowledge, `text`):**
    > such as structured knowledge of the data \citep{LiuC2019,ChenH2018,Peng2019,Tung2019,Tian2020}
  - **Anchor (Table 4, cross-modal rows (Tian 2020), `table`):**
    > | \cite{Tian2020} | RGB images | Depth images | ResK | Offline |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against the survey's own definitions. The cross-modal section describes Tian2020 as transferring a pair-wise relationship across modalities with a contrastive loss, the relation-based section defines relation-based knowledge as exploring relationships between layers or data samples and cites Tian2020 for structured knowledge, yet Table 4 lists Tian2020 with ResK only and no RelK. I found no footnote or other passage stating that Table 4 records only a primary knowledge type or that this contrastive pair-wise transfer should be coded as response-based, so the described relationship-based component is missing from the table taxonomy. Even if the original method also involves a response component, the omission of the relationship component described in the text is a genuine internal inconsistency.
  - **Anchor (Cross-Modal Distillation section, `text`):**
    > \cite{Tian2020} introduced a contrastive loss to transfer pair-wise relationship across different modalities.
  - **Anchor (Relation-Based Knowledge section, opening, `text`):**
    > Relation-based knowledge further explores the relationships between different layers or data samples.
  - **Anchor (Relation-Based Knowledge section, paragraph on structured knowledge, `text`):**
    > such as structured knowledge of the data \citep{LiuC2019,ChenH2018,Peng2019,Tung2019,Tian2020}
  - **Anchor (Table 4, cross-modal rows (Tian 2020), `table`):**
    > | \cite{Tian2020} | RGB images | Depth images | ResK | Offline |

### [MEDIUM] Sequential born-again methods grouped under the online heading in Table 3 (`tkt_a8a19e1c4349`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The survey defines online distillation as teacher and student being updated simultaneously, but describes born-again networks as training generation by generation in a step-by-step manner (each student becomes the next teacher), and elsewhere discusses the born-again reference under self-distillation as optimising same-architecture models one by one. Table 3 nevertheless places both born-again references under its Online Distillation heading, where the teacher of each generation is in fact fixed while the next student trains. The scheme labels therefore contradict the survey's own definition and descriptions, which also affects any offline-versus-online counts built from Table 3.

**Evidence Anchors:**
- **Location:** Online Distillation section, opening paragraph (`text`)
> In online distillation, both the teacher model and the student model are updated simultaneously, and the whole knowledge distillation framework is end-to-end trainable.
- **Location:** Multi-Teacher Distillation section (`text`)
> Born again networks address multiple teachers in a step-by-step manner, {\it i.e.}, the student at the $t$ step is used as the teacher of the student at the ${t+1}$ step \citep{Furlanello2018}, and similar ideas can be found in \citep{YangC2019}.
- **Location:** Self-Distillation section (`text`)
> Self distillation is also adopted to optimize deep models (the teacher or student networks) with the same architecture one by one \citep{Furlanello2018,Bagherinezhad2018}. Each network distills the knowledge of the previous network using a teacher-student optimization.
- **Location:** Table 3, Online Distillation heading (`table`)
> | Online Distillation |  |  |  |
- **Location:** Table 3, Online Distillation rows (Furlanello et al. 2018) (`table`)
> | \cite{Furlanello2018} | \CheckmarkBold | \XSolidBold | \XSolidBold |
- **Location:** Table 3, Online Distillation rows (Yang et al. 2019) (`table`)
> | \cite{YangC2019} | \CheckmarkBold | \XSolidBold | \XSolidBold |

**Math / Logic Trace:**

Online (survey definition) requires simultaneous teacher/student updates. Born-again training (survey description) is sequential: generation t is completed, then serves as fixed teacher for generation t+1; the self-distillation passage likewise says models are optimised one by one with each network distilling the previous network. Sequential fixed-teacher training does not satisfy the simultaneous-update condition, yet both references appear after the Table 3 Online Distillation heading: 2 inconsistent placements.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The survey defines online distillation as teacher and student being updated simultaneously, but describes born-again networks as training generation by generation in a step-by-step manner (each student becomes the next teacher), and elsewhere discusses the born-again reference under self-distillation as optimising same-architecture models one by one. Table 3 nevertheless places both born-again references under its Online Distillation heading, where the teacher of each generation is in fact fixed while the next student trains. The scheme labels therefore contradict the survey's own definition and descriptions, which also affects any offline-versus-online counts built from Table 3.
  - **Anchor (Online Distillation section, opening paragraph, `text`):**
    > In online distillation, both the teacher model and the student model are updated simultaneously, and the whole knowledge distillation framework is end-to-end trainable.
  - **Anchor (Multi-Teacher Distillation section, `text`):**
    > Born again networks address multiple teachers in a step-by-step manner, {\it i.e.}, the student at the $t$ step is used as the teacher of the student at the ${t+1}$ step \citep{Furlanello2018}, and similar ideas can be found in \citep{YangC2019}.
  - **Anchor (Self-Distillation section, `text`):**
    > Self distillation is also adopted to optimize deep models (the teacher or student networks) with the same architecture one by one \citep{Furlanello2018,Bagherinezhad2018}. Each network distills the knowledge of the previous network using a teacher-student optimization.
  - **Anchor (Table 3, Online Distillation heading, `table`):**
    > | Online Distillation |  |  |  |
  - **Anchor (Table 3, Online Distillation rows (Furlanello et al. 2018), `table`):**
    > | \cite{Furlanello2018} | \CheckmarkBold | \XSolidBold | \XSolidBold |
  - **Anchor (Table 3, Online Distillation rows (Yang et al. 2019), `table`):**
    > | \cite{YangC2019} | \CheckmarkBold | \XSolidBold | \XSolidBold |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified, including checking the possible defense that self-distillation is called a special case of online distillation. That sentence concerns the same network used as teacher and student within self-distillation, whereas the survey describes born-again training as step-by-step sequential generations (student at step t becomes teacher at step t+1) and elsewhere as optimising same-architecture models one by one, each distilling the previous network. Sequential fixed-teacher generations do not meet the survey's online definition that teacher and student are updated simultaneously in an end-to-end trainable framework, yet Table 3 places both Furlanello2018 and YangC2019 under its Online Distillation heading. No footnote or discussion passage reconciles this placement with the simultaneous-update definition, so the scheme labels contradict the survey's own definitions and descriptions.
  - **Anchor (Online Distillation section, opening paragraph, `text`):**
    > In online distillation, both the teacher model and the student model are updated simultaneously, and the whole knowledge distillation framework is end-to-end trainable.
  - **Anchor (Multi-Teacher Distillation section, `text`):**
    > Born again networks address multiple teachers in a step-by-step manner, {\it i.e.}, the student at the $t$ step is used as the teacher of the student at the ${t+1}$ step \citep{Furlanello2018}, and similar ideas can be found in \citep{YangC2019}.
  - **Anchor (Self-Distillation section, `text`):**
    > Self distillation is also adopted to optimize deep models (the teacher or student networks) with the same architecture one by one \citep{Furlanello2018,Bagherinezhad2018}. Each network distills the knowledge of the previous network using a teacher-student optimization.
  - **Anchor (Self-Distillation section, opening paragraph on same-network self-distillation, `text`):**
    > This can be regarded as a special case of online distillation.
  - **Anchor (Table 3, Online Distillation heading, `table`):**
    > | Online Distillation |  |  |  |
  - **Anchor (Table 3, Online Distillation rows (Furlanello et al. 2018), `table`):**
    > | \cite{Furlanello2018} | \CheckmarkBold | \XSolidBold | \XSolidBold |
  - **Anchor (Table 3, Online Distillation rows (Yang et al. 2019), `table`):**
    > | \cite{YangC2019} | \CheckmarkBold | \XSolidBold | \XSolidBold |


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 1)

Preserved for precision auditing, false-positive analysis, and prompt tuning.

<details>
<summary>Expand 1 withdrawn ticket(s)</summary>

### [HIGH] Offline-versus-online knowledge statement is contradicted by the multi-teacher and cross-modal tables (`tkt_6414becce620`)

- **Verdict:** `WITHDRAWN`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The survey states without qualification that offline methods often transfer feature-based knowledge and online methods often transfer response-based knowledge. That pattern holds in the CIFAR-10/CIFAR-100 performance tables, but it is reversed for offline methods in the survey's own Table 3 (multi-teacher) and Table 4 (cross-modal): of 21 offline rows in those two tables, 17 use response-based knowledge and only 8 use feature-based knowledge, and 10 offline rows use response-based knowledge alone. The online half of the statement is broadly consistent there (5 of 6 rows use response-based knowledge), but the offline half fails as a general claim about offline methods, so a reader relying on the taxonomy tables would draw the opposite conclusion for multi-teacher and cross-modal work.

**Evidence Anchors:**
- **Location:** Performance Comparison section, bullet list of observations (`text`)
> \item The offline and online distillation methods often transfer feature-based knowledge and response-based knowledge, respectively.
- **Location:** Table 3 caption (knowledge-type abbreviations) (`table`)
> The response-based knowledge, feature-based knowledge and relation-based knowledge are abbreviated as `ResK', `FeaK' and `RelK', respectively.
- **Location:** Table 3, Offline Distillation heading (`table`)
> | Offline Distillation |  |  |  |
- **Location:** Table 3, Offline Distillation rows (`table`)
> | \cite{Fukuda2017} | \CheckmarkBold | \XSolidBold | \XSolidBold |
- **Location:** Table 3, Offline Distillation rows (`table`)
> | \cite{YangZ2020} | \CheckmarkBold | \XSolidBold | \XSolidBold |
- **Location:** Table 4, cross-modal rows (Offline) (`table`)
> | \cite{Gupta2016} | RGB images | Depth images | ResK | Offline |
- **Location:** Table 4, cross-modal rows (Offline) (`table`)
> | \cite{Tian2020} | RGB images | Depth images | ResK | Offline |
- **Location:** Table 4, cross-modal rows (Online) (`table`)
> | \cite{Roheda2018} | Temporal data | Spatial data | FeaK | Online |

**Math / Logic Trace:**

Counting knowledge types present per row (a row with two types counts for both): Table 3 offline (11 rows) response-based 9, feature-based 5, relation-based 2; Table 4 offline (10 rows) response-based 8, feature-based 3, relation-based 1. Combined offline = 21 rows, response-based 17/21 = 81.0%, feature-based 8/21 = 38.1%, response-based-only rows = 10. Combined online in Tables 3+4 = 6 rows, response-based 5, feature-based 2, relation-based 0. Hence 'offline often feature-based' is false for the Table 3/Table 4 population even though it holds in the CIFAR performance tables; the bullet statement overgeneralises from that subset.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The survey states without qualification that offline methods often transfer feature-based knowledge and online methods often transfer response-based knowledge. That pattern holds in the CIFAR-10/CIFAR-100 performance tables, but it is reversed for offline methods in the survey's own Table 3 (multi-teacher) and Table 4 (cross-modal): of 21 offline rows in those two tables, 17 use response-based knowledge and only 8 use feature-based knowledge, and 10 offline rows use response-based knowledge alone. The online half of the statement is broadly consistent there (5 of 6 rows use response-based knowledge), but the offline half fails as a general claim about offline methods, so a reader relying on the taxonomy tables would draw the opposite conclusion for multi-teacher and cross-modal work.
  - **Anchor (Performance Comparison section, bullet list of observations, `text`):**
    > \item The offline and online distillation methods often transfer feature-based knowledge and response-based knowledge, respectively.
  - **Anchor (Table 3 caption (knowledge-type abbreviations), `table`):**
    > The response-based knowledge, feature-based knowledge and relation-based knowledge are abbreviated as `ResK', `FeaK' and `RelK', respectively.
  - **Anchor (Table 3, Offline Distillation heading, `table`):**
    > | Offline Distillation |  |  |  |
  - **Anchor (Table 3, Offline Distillation rows, `table`):**
    > | \cite{Fukuda2017} | \CheckmarkBold | \XSolidBold | \XSolidBold |
  - **Anchor (Table 3, Offline Distillation rows, `table`):**
    > | \cite{YangZ2020} | \CheckmarkBold | \XSolidBold | \XSolidBold |
  - **Anchor (Table 4, cross-modal rows (Offline), `table`):**
    > | \cite{Gupta2016} | RGB images | Depth images | ResK | Offline |
  - **Anchor (Table 4, cross-modal rows (Offline), `table`):**
    > | \cite{Tian2020} | RGB images | Depth images | ResK | Offline |
  - **Anchor (Table 4, cross-modal rows (Online), `table`):**
    > | \cite{Roheda2018} | Temporal data | Spatial data | FeaK | Online |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** The ticket's count for Tables 3 and 4 is arithmetically correct, but its premise that the survey states the pattern 'without qualification' is wrong and the ticket is overstated for the claim as written. The bullet is introduced explicitly as an observation 'From the performance comparison in Table tbp10 and Table tbp100' (Tables 5 and 6), i.e. the CIFAR-10/CIFAR-100 performance tables, not as a summary of the multi-teacher (Table 3) and cross-modal (Table 4) taxonomies. In that stated scope the observation is supported: recounting the offline rows of Tables 5 and 6 gives 29 of 40 rows including feature-based knowledge and only 3 including response-based knowledge, so offline often feature-based holds there (and it also holds pooled across Tables 3-6 offline rows, 37 of 61 including feature-based versus 20 of 61 including response-based). Tables 3 and 4 do show subfield heterogeneity for multi-teacher and cross-modal offline methods, but a scoped 'often' observation from Tables 5/6 is not contradicted merely because two different subpopulations differ; at most this is a missing heterogeneity caveat, not the major general-claim failure alleged.
  - **Anchor (Performance Comparison section, paragraph introducing the enumerated observations, `text`):**
    > From the performance comparison in Table \ref{tbp10} and Table \ref{tbp100}, several observations can be summarized as
  - **Anchor (Performance Comparison section, bullet list of observations, `text`):**
    > \item The offline and online distillation methods often transfer feature-based knowledge and response-based knowledge, respectively.
  - **Anchor (Table 5, Offline Distillation rows (FT example), `table`):**
    > | FT \citep{KimPark2018} | FeaK | ResNet56 (93.61) | ResNet20 (92.22) | 93.15 (0.93 $\uparrow$) |
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `WITHDRAWN`
  - **Rationale:** Withdrawn because the meta-reviewer's cited EvidenceAnchor genuinely invalidates the R1 premise. The bullet list is explicitly introduced as observations "From the performance comparison in Table \ref{tbp10} and Table \ref{tbp100}" (the CIFAR-10 and CIFAR-100 performance Tables 5 and 6), not as a summary of the multi-teacher Table 3 and cross-modal Table 4 taxonomies, so the claim was not stated "without qualification" as R1 alleged. In that stated scope the observation is supported by my own recount: the 40 offline rows in Tables 5 and 6 include feature-based knowledge in 29 rows and response-based knowledge in only 3 rows (Table 5: 11 of 15 feature-based, 0 response-based; Table 6: 18 of 25 feature-based, 3 response-based). The Tables 3 and 4 counts in R1 remain arithmetically correct, but they show only that the multi-teacher and cross-modal subpopulations differ from the performance tables; that heterogeneity does not contradict a scoped "often" observation drawn from Tables 5 and 6, and at most amounts to a missing caveat rather than the major general-claim failure alleged in R1.
  - **Anchor (Performance Comparison section, paragraph introducing the enumerated observations, `text`):**
    > From the performance comparison in Table \ref{tbp10} and Table \ref{tbp100}, several observations can be summarized as
  - **Anchor (Performance Comparison section, bullet list of observations, `text`):**
    > \item The offline and online distillation methods often transfer feature-based knowledge and response-based knowledge, respectively.
  - **Anchor (Table 5, Offline Distillation rows (FT example), `table`):**
    > | FT \citep{KimPark2018} | FeaK | ResNet56 (93.61) | ResNet20 (92.22) | 93.15 (0.93 $\uparrow$) |
  - **Verification Command (`analysis`):** `python3 -c '
F="FeaK"; R="ResK"
t5=["RelK","FeaK","RelK","RelK","RelK","FeaK","FeaK","FeaK","FeaK","FeaK","FeaK","FeaK","FeaK","RelK,FeaK","RelK,FeaK"]
t6=["RelK","FeaK","RelK,FeaK","RelK","RelK,ResK","FeaK","RelK","RelK","RelK,ResK","RelK,ResK","FeaK","FeaK","FeaK","FeaK","FeaK","FeaK","FeaK","FeaK","FeaK","RelK,FeaK","RelK,FeaK","FeaK","FeaK","FeaK","FeaK"]
rows=t5+t6
print("Table5 offline", len(t5), sum(F in r for r in t5), sum(R in r for r in t5))
print("Table6 offline", len(t6), sum(F in r for r in t6), sum(R in r for r in t6))
print("Tables5+6 offline", len(rows), sum(F in r for r in rows), sum(R in r for r in rows))
assert len(rows)==40 and sum(F in r for r in rows)==29 and sum(R in r for r in rows)==3
'` (exit `0` — Exit 0. Printed (offline row count, feature-based count, response-based count): Table5 offline 15 11 0; Table6 offline 25 18 3; Tables5+6 offline 40 29 3.)

</details>
