# Audit Report: Explainability for artificial intelligence in healthcare: a multidisciplinary perspective

## Executive Summary

- **Paper ID:** `10_1186_s12911_020_01332_6_980f905d94`
- **Status:** `in_review`
- **Authors:** Julia Amann, Alessandro Blasimme, Effy Vayena, Dietmar Frey, Vince I. Madai
- **Year:** 2020
- **Venue:** BMC Medical Informatics and Decision Making
- **Discipline:** Physical Sciences
- **DOI:** `10.1186/s12911-020-01332-6`
- **PMCID:** `PMC7706019`
- **Paper Type:** `other`
- **Identification Strategy:** None (non-empirical): conceptual analysis of the literature on explainability in AI-based clinical decision support systems from technological, legal, medical, and patient perspectives, followed by a normative ethical assessment using Beauchamp and Childress's four principles (autonomy, beneficence, nonmaleficence, and justice). No sample, estimation, or causal identification strategy.
- **Generated At:** 2026-12-18 00:32:00 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 3 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 2 |
| Total Tickets | 5 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract (Results) and Conclusion]: Omitting explainability in clinical decision support systems poses a threat to core ethical values in medicine and may have detrimental consequences for individual and public health.
  > We conclude that omitting explainability in clinical decision support systems poses a threat to core ethical values in medicine and may have detrimental consequences for individual and public health.
- **`C2`** [Results - The technological perspective]: There is a trade-off between performance and explainability that is a major challenge for developers of clinical decision support systems.
  > Thus, there is a trade-off between performance and explainability, and this trade-off is a big challenge for the developers of clinical decision support systems.
- **`C3`** [Results - The legal perspective]: From a legal perspective, explainability is relevant in three core fields: informed consent, certification and approval as medical devices, and liability.
  > From a Western legal point-of-view, we identified three core fields for explainability: (1) Informed consent, (2) Certification and approval as medical devices (acc. to Food and Drug Administration/FDA and Medical Device Regulation/MDR) and (3) Liability.
- **`C4`** [Results - The medical perspective]: Explainability enables resolution of disagreement between an AI system and human experts, succeeding mostly for systematic error / AI bias rather than random error.
  > Explainability enables the resolution of disagreement between an AI system and human experts, no matter on whose side the error in judgment is situated. It should be noted that this will succeed mostly in cases of systematic error, of AI bias, rather than in cases of random error.
- **`C5`** [Results - Ethical implications (autonomy)]: Opaque medical AI can jeopardize informed consent; appropriate ethical and explainability standards are important to safeguard the autonomy-preserving function of informed consent.
  > Appropriate ethical and explainability standards are therefore important to safeguard the autonomy-preserving function of informed consent.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [HIGH] Mount Sinai chest X-ray study is misdescribed as an ICU-machine risk predictor (`tkt_cc42b3034b8b`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the technological perspective section, the paper retells the cited Zech et al. study (reference 11) as a Mount Sinai model that sorted high-risk from non-high-risk patients, learned no clinically relevant information from the images, and relied only on hardware metadata from a machine used exclusively for high-risk ICU patients at Mount Sinai. Zech et al. actually studied pneumonia detection on chest radiographs across three hospital systems. Their models could exploit hospital and department cues visible in the images, and pooled training at sites with very different pneumonia rates inflated internal scores, but the models still discriminated pneumonia at external sites (for example, AUC 0.815 for the jointly trained model at the external site, and AUC 0.732 externally when site prevalence was balanced). The retelling therefore changes the task, the mechanism, and the extent of the failure, even though the corrected study still warns that site cues can inflate internal performance.

**Evidence Anchors:**
- **Location:** Results - The technological perspective (`text`, file `parsed/paper.md`)
> An example is the model developed by researchers from Mount Sinai hospital which performed very well in distinguishing high-risk patients from non-high-risk patients based on x-ray imaging.
- **Location:** Results - The technological perspective (`text`, file `parsed/paper.md`)
> However, when the tool was applied outside of Mount Sinai, the performance plummeted.
- **Location:** Results - The technological perspective (`text`, file `parsed/paper.md`)
> As it turned out the AI model did not learn clinically relevant information from the images.
- **Location:** Results - The technological perspective (`text`, file `parsed/paper.md`)
> In analogy to the snowy background in the example introduced above, the prediction was based on hardware related meta-data tied to the specific x-ray machine that was used to image the high-risk ICU patients exclusively at Mount Sinai [11].
- **Location:** Results - The technological perspective (`text`, file `parsed/paper.md`)
> Thus, the system was able to distinguish only which machine was used for imaging and not the risk of the patients.

**Math / Logic Trace:**

Step 1 (wrong task): the cited study's title, abstract and methods describe a pneumonia-detection task on chest radiographs from three hospital systems (NIH, Mount Sinai, Indiana), not distinguishing high-risk from non-high-risk patients. Step 2 (wrong mechanism): Zech et al. report that networks could identify the hospital system (99.95% of NIH and 99.98% of Mount Sinai test radiographs) and, within Mount Sinai, the department (inpatient ward vs emergency department, 100% accuracy), exploiting cues in the image pixels such as laterality tokens, acquisition/protocol and manufacturer differences (Konica Minolta inpatient vs Fujifilm emergency department, with different colour handling), combined with large prevalence differences (pneumonia in 34.2% of Mount Sinai images vs 1.2% at NIH and 1.0% at Indiana). That is not hardware metadata from one machine used exclusively for high-risk ICU patients at Mount Sinai, and the pneumonia networks took images, not such metadata, as input. Step 3 (absolutes contradicted numerically, see verification script): a trivial predictor ranking only by hospital prevalence already reached AUC 0.861 on the pooled test set, yet the jointly trained model reached 0.931 internally and still 0.815 at the single external Indiana site, 0.315 above the chance level of 0.500; the Mount Sinai-trained model reached 0.756 at Indiana (0.256 above chance, drop of only 0.046 from its 0.802 internal AUC). A cue tied exclusively to Mount Sinai would be constant within the single Indiana test set and could not produce within-site discrimination above chance. Decisively, when Zech et al. equalised pneumonia prevalence across sites, performance barely changed externally (0.739 internal vs 0.732 external, drop 0.007), showing retained pneumonia signal once the prevalence confound is removed. Conclusion: 'did not learn clinically relevant information', 'only which machine' and 'performance plummeted' outside Mount Sinai overstate and misattribute the source findings. The corrected evidence still supports caution about site confounding, so the technological argument is distorted rather than wholly destroyed: major, not critical.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the technological perspective section, the paper retells the cited Zech et al. study (reference 11) as a Mount Sinai model that sorted high-risk from non-high-risk patients, learned no clinically relevant information from the images, and relied only on hardware metadata from a machine used exclusively for high-risk ICU patients at Mount Sinai. Zech et al. actually studied pneumonia detection on chest radiographs across three hospital systems. Their models could exploit hospital and department cues visible in the images, and pooled training at sites with very different pneumonia rates inflated internal scores, but the models still discriminated pneumonia at external sites (for example, AUC 0.815 for the jointly trained model at the external site, and AUC 0.732 externally when site prevalence was balanced). The retelling therefore changes the task, the mechanism, and the extent of the failure, even though the corrected study still warns that site cues can inflate internal performance.
  - **Anchor (Results - The technological perspective, `text`, `parsed/paper.md`):**
    > An example is the model developed by researchers from Mount Sinai hospital which performed very well in distinguishing high-risk patients from non-high-risk patients based on x-ray imaging.
  - **Anchor (Results - The technological perspective, `text`, `parsed/paper.md`):**
    > However, when the tool was applied outside of Mount Sinai, the performance plummeted.
  - **Anchor (Results - The technological perspective, `text`, `parsed/paper.md`):**
    > As it turned out the AI model did not learn clinically relevant information from the images.
  - **Anchor (Results - The technological perspective, `text`, `parsed/paper.md`):**
    > In analogy to the snowy background in the example introduced above, the prediction was based on hardware related meta-data tied to the specific x-ray machine that was used to image the high-risk ICU patients exclusively at Mount Sinai [11].
  - **Anchor (Results - The technological perspective, `text`, `parsed/paper.md`):**
    > Thus, the system was able to distinguish only which machine was used for imaging and not the risk of the patients.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against the full paper and the cited source. The technological-perspective paragraph is the only account of this example: I found no correction, hedge, or alternative explanation in the Discussion/Conclusion, footnotes (publisher's note only), abbreviations, references, tables (none), or replication files (none). The paper's own bibliography entry for reference 11 titles Zech et al. as a model 'to detect pneumonia in chest radiographs', contradicting the retelling's 'high-risk versus non-high-risk' task. Zech et al. (PLOS Med 2018, doi:10.1371/journal.pmed.1002683) studied pneumonia detection across NIH, Mount Sinai (MSH) and Indiana (IU): pneumonia prevalence was 34.2% at MSH versus 1.2% at NIH and 1.0% at IU, sorting only by hospital system gave AUC 0.861 on the pooled test set, and networks identified hospital system from image features in 99.95% (NIH) and 99.98% (MSH) of radiographs and MSH department (inpatient vs emergency department) at 100%, exploiting cues such as laterality tokens and manufacturer/protocol differences (Konica Minolta inpatient vs Fujifilm emergency department). That is not hardware metadata from a single machine used exclusively for high-risk ICU patients, and the networks took images, not such metadata, as input. The absolutes are also numerically contradicted: the joint model fell from 0.931 internal to 0.815 at external IU (0.315 above the 0.500 chance level), the MSH-trained model fell only from 0.802 internal to 0.756 at IU, and with site prevalence balanced the model scored 0.739 internal versus 0.732 external IU. A cue exclusive to Mount Sinai would be constant within the single IU test set and could not yield that within-site discrimination. The corrected study still warns that site cues and unequal prevalence can inflate pooled internal performance, so the distortion weakens but does not wholly destroy the technological caution: major, as ticketed.
  - **Anchor (Results - The technological perspective, `text`, `parsed/paper.md`):**
    > An example is the model developed by researchers from Mount Sinai hospital which performed very well in distinguishing high-risk patients from non-high-risk patients based on x-ray imaging.
  - **Anchor (Results - The technological perspective, `text`, `parsed/paper.md`):**
    > However, when the tool was applied outside of Mount Sinai, the performance plummeted.
  - **Anchor (Results - The technological perspective, `text`, `parsed/paper.md`):**
    > As it turned out the AI model did not learn clinically relevant information from the images.
  - **Anchor (Results - The technological perspective, `text`, `parsed/paper.md`):**
    > In analogy to the snowy background in the example introduced above, the prediction was based on hardware related meta-data tied to the specific x-ray machine that was used to image the high-risk ICU patients exclusively at Mount Sinai [11].
  - **Anchor (Results - The technological perspective, `text`, `parsed/paper.md`):**
    > Thus, the system was able to distinguish only which machine was used for imaging and not the risk of the patients.
  - **Anchor (References, `text`, `parsed/paper.md`):**
    > Variable generalization performance of a deep learning model to detect pneumonia in chest radiographs: a cross-sectional study.

### [HIGH] Informed-consent field rests on a consent-only premise and conflates data-processing consent with treatment consent (`tkt_0c753db49be2`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The legal section opens its informed-consent field by stating that personal health data may only be processed after the individual consents, that in the absence of general laws this consent is the standard basis for using patient data in AI, and that for diagnostic procedures the underlying algorithms must therefore be explained to the patient. That premise is wrong for the European regime the paper itself invokes: under the General Data Protection Regulation (GDPR), consent is only one of six lawful bases in Article 6(1), and Article 9(2) permits health-data processing for medical diagnosis and the provision of health care without relying on consent. The paragraph also slides between two different legal questions — a lawful basis for processing data, with a purpose specified in advance, and a patient’s authorization for a diagnostic procedure or intervention — as if the second followed from the first. No cited rule is given for that step, and the paper itself then admits that the required extent of information is highly difficult to define and needs clarification from legislative bodies.

**Evidence Anchors:**
- **Location:** Results - The legal perspective (`text`, file `parsed/paper.md`)
> Personal health data may be only processed by law after the individual consents to its use.
- **Location:** Results - The legal perspective (`text`, file `parsed/paper.md`)
> In the absence of general laws facilitating the use of personal data and information, this informed consent is the standard for today’s use of patient data in AI applications [14].
- **Location:** Results - The legal perspective (`text`, file `parsed/paper.md`)
> For obtaining informed consent for diagnostic procedures or interventions the law requires individual and comprehensive information about and understanding of these processes.
- **Location:** Results - The legal perspective (`text`, file `parsed/paper.md`)
> In the case of AI-based decision support, the underlying processes and algorithms have therefore to be explained to the individual patient.
- **Location:** Results - The legal perspective (`text`, file `parsed/paper.md`)
> From a Western legal point-of-view, we identified three core fields for explainability: (1) Informed consent, (2) Certification and approval as medical devices (acc. to Food and Drug Administration/FDA and Medical Device Regulation/MDR) and (3) Liability.
- **Location:** Results - The legal perspective (`text`, file `parsed/paper.md`)
> We would also like to mention that there is a current debate on whether the General Data Protection Regulation (GDPR) in the European Union requires the use of explainable AI in tools working with patient data [17, 18].

**Math / Logic Trace:**

Step 1 (false universal premise): the paper states health data may only be processed after consent and that, absent general laws, consent is the standard basis. Step 2 (primary law contradicts it, see verification script): GDPR Article 6(1) lists six lawful bases (a) consent, (b) contract, (c) legal obligation, (d) vital interests, (e) public task, (f) legitimate interests, so consent is 1 of 6; Article 9(2) then lifts the health-data prohibition on non-consent grounds including (h) processing necessary for medical diagnosis or the provision of health or social care or treatment. Health data can therefore be processed under a non-consent Article 6 basis plus an Article 9(2) exception. Step 3 (internal contradiction): the claimed absence of general laws facilitating data use is contradicted by the paper’s own later reliance on the GDPR as a general EU data-protection regime and on the Medical Device Regulation. Step 4 (conflation): the first sentences concern consent as a basis for using/processing data for a specified purpose; the next sentences suddenly concern consent for a diagnostic procedure, and conclude that algorithms must therefore be explained. Treatment-consent disclosure duties (nature, risks, alternatives) are a different doctrine from a data-processing lawful basis, and neither GDPR purpose specification nor the cited material is shown to impose a duty to explain algorithm workings; the paper itself concedes the level of information needs legislative clarification. Conclusion: the current-law foundation for field (1) is distorted. Informed consent remains a plausible touchpoint and the wider ethical conclusion can rest on the ethics assessment, so this is major rather than critical.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The legal section opens its informed-consent field by stating that personal health data may only be processed after the individual consents, that in the absence of general laws this consent is the standard basis for using patient data in AI, and that for diagnostic procedures the underlying algorithms must therefore be explained to the patient. That premise is wrong for the European regime the paper itself invokes: under the General Data Protection Regulation (GDPR), consent is only one of six lawful bases in Article 6(1), and Article 9(2) permits health-data processing for medical diagnosis and the provision of health care without relying on consent. The paragraph also slides between two different legal questions — a lawful basis for processing data, with a purpose specified in advance, and a patient’s authorization for a diagnostic procedure or intervention — as if the second followed from the first. No cited rule is given for that step, and the paper itself then admits that the required extent of information is highly difficult to define and needs clarification from legislative bodies.
  - **Anchor (Results - The legal perspective, `text`, `parsed/paper.md`):**
    > Personal health data may be only processed by law after the individual consents to its use.
  - **Anchor (Results - The legal perspective, `text`, `parsed/paper.md`):**
    > In the absence of general laws facilitating the use of personal data and information, this informed consent is the standard for today’s use of patient data in AI applications [14].
  - **Anchor (Results - The legal perspective, `text`, `parsed/paper.md`):**
    > For obtaining informed consent for diagnostic procedures or interventions the law requires individual and comprehensive information about and understanding of these processes.
  - **Anchor (Results - The legal perspective, `text`, `parsed/paper.md`):**
    > In the case of AI-based decision support, the underlying processes and algorithms have therefore to be explained to the individual patient.
  - **Anchor (Results - The legal perspective, `text`, `parsed/paper.md`):**
    > From a Western legal point-of-view, we identified three core fields for explainability: (1) Informed consent, (2) Certification and approval as medical devices (acc. to Food and Drug Administration/FDA and Medical Device Regulation/MDR) and (3) Liability.
  - **Anchor (Results - The legal perspective, `text`, `parsed/paper.md`):**
    > We would also like to mention that there is a current debate on whether the General Data Protection Regulation (GDPR) in the European Union requires the use of explainable AI in tools working with patient data [17, 18].
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in the full legal-perspective paragraph and checked the rest of the paper (ethical implications, conclusion, footnotes and references; there are no tables, appendices or replication files) for a defense. The authors' hedge that the extent of information is highly difficult to define and needs legislative clarification, and the ethics section's admission that no consensus has emerged on mandatory disclosure of opaque AI, qualify how much must be explained but do not cure the two defects. First, the consent-only premise is false for the regime the paper itself invokes: GDPR Article 6(1) provides six lawful bases of which consent is only one, and Article 9(2) lifts the health-data prohibition on non-consent grounds including (h) medical diagnosis and provision of health care, so health data can be processed without a consent basis. That also contradicts the claim of an absence of general laws, given the paper's own later reliance on the GDPR and the MDR. Second, the paragraph slides from consent as a lawful basis for data use with a purpose specified in advance to consent for a diagnostic procedure or intervention, and then infers with 'therefore' that algorithms must be explained to the patient, without a cited rule bridging those distinct doctrines. No footnote or later passage supplies that bridge or corrects the premise. The flaw distorts the stated current-law foundation for field (1), while informed consent remains a plausible touchpoint on other grounds, consistent with the reviewer's major rating.
  - **Anchor (Results - The legal perspective, `text`, `parsed/paper.md`):**
    > Personal health data may be only processed by law after the individual consents to its use.
  - **Anchor (Results - The legal perspective, `text`, `parsed/paper.md`):**
    > In the absence of general laws facilitating the use of personal data and information, this informed consent is the standard for today’s use of patient data in AI applications [14].
  - **Anchor (Results - The legal perspective, `text`, `parsed/paper.md`):**
    > For obtaining informed consent for diagnostic procedures or interventions the law requires individual and comprehensive information about and understanding of these processes.
  - **Anchor (Results - The legal perspective, `text`, `parsed/paper.md`):**
    > In the case of AI-based decision support, the underlying processes and algorithms have therefore to be explained to the individual patient.
  - **Anchor (Results - The legal perspective, `text`, `parsed/paper.md`):**
    > Yet, it is important to note that for AI-based CDSS the extent of the information is a priori highly difficult to define, has to be adjusted to the respective use case, and will certainly need clarification from the legislative bodies.
  - **Anchor (Results - Ethical implications, `text`, `parsed/paper.md`):**
    > At the moment, an ethical consensus has not yet emerged as to whether disclosing the use of an opaque medical AI algorithm should be a mandatory requirement of informed consent.

### [LOW] Certification field upgrades FDA discussion-paper silence and MDR silence into a current explainability requirement (`tkt_11b646c9da95`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** For certification and approval, the paper correctly reports that the regulators have been slow to introduce explainability requirements, that explainability is not mentioned in the cited United States Food and Drug Administration (FDA) discussion paper, and that the European Medical Device Regulation (MDR) does not specifically regulate explainability for AI and machine-learning devices. The cited FDA document is a proposed framework issued as a discussion paper requesting feedback; its transparency wording concerns clarity of the output and algorithm for users, mainly around software functions and modifications over time. The section then concludes that both the FDA and the MDR are currently, if vaguely, requiring explainability of model development. That upgrades silence in an FDA proposal and silence in the MDR into a present legal requirement, and extends a user-facing transparency expectation into mandated insight into training, testing and development data. The prospective relevance of certification remains, but the present-tense legal status is overstated.

**Evidence Anchors:**
- **Location:** Results - The legal perspective (`text`, file `parsed/paper.md`)
> With regard to certification and approval as medical devices, the respective bodies have been slow to introduce requirements for explainable AI and its implications on the development and marketing of products.
- **Location:** Results - The legal perspective (`text`, file `parsed/paper.md`)
> In a recent discussion paper, the FDA facilitates in its total product lifecycle approach (TPLC) the constant development and improvement of AI-based medical products.
- **Location:** Results - The legal perspective (`text`, file `parsed/paper.md`)
> Explainability is not mentioned but an “Appropriate level of transparency (clarity) of the output and the algorithm aimed at users” is required [16].
- **Location:** Results - The legal perspective (`text`, file `parsed/paper.md`)
> The MDR does not specifically regulate the need for explainability with regard to medical devices that use artificial intelligence and machine learning in particular.
- **Location:** Results - The legal perspective (`text`, file `parsed/paper.md`)
> In conclusion, both FDA and MDR are currently rather vaguely requiring explainability, i.e. information for traceability, transparency, and explainability of development of ML/DL models that inform medical treatment.

**Math / Logic Trace:**

Step 1 (paper’s own admissions): explainability is not mentioned in the FDA discussion paper, and the MDR does not specifically regulate the need for explainability; the bodies have been slow to introduce such requirements. Step 2 (source status, see verification script): the cited FDA document is titled as a proposed regulatory framework published as a discussion paper and request for feedback, and a full-text search gives zero hits for explainability and zero for interpretability; its transparency bullet is a proposed good-machine-learning-practice expectation aimed at users’ clarity about output, algorithm, functions and modifications. Step 3 (upgrade): the conclusion sentence asserts both regimes are currently vaguely requiring explainability, equating traceability and transparency with explainability of development, and predicts with certainty future mandates covering training, testing, data and overall development processes — none of which follows from the FDA bullet or from MDR silence reported in the same section. Conclusion: a localized present-status misstatement for field (2). The correction leaves certification as a prospective touchpoint and does not affect the three-field taxonomy or the overall ethical conclusion, hence minor.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** For certification and approval, the paper correctly reports that the regulators have been slow to introduce explainability requirements, that explainability is not mentioned in the cited United States Food and Drug Administration (FDA) discussion paper, and that the European Medical Device Regulation (MDR) does not specifically regulate explainability for AI and machine-learning devices. The cited FDA document is a proposed framework issued as a discussion paper requesting feedback; its transparency wording concerns clarity of the output and algorithm for users, mainly around software functions and modifications over time. The section then concludes that both the FDA and the MDR are currently, if vaguely, requiring explainability of model development. That upgrades silence in an FDA proposal and silence in the MDR into a present legal requirement, and extends a user-facing transparency expectation into mandated insight into training, testing and development data. The prospective relevance of certification remains, but the present-tense legal status is overstated.
  - **Anchor (Results - The legal perspective, `text`, `parsed/paper.md`):**
    > With regard to certification and approval as medical devices, the respective bodies have been slow to introduce requirements for explainable AI and its implications on the development and marketing of products.
  - **Anchor (Results - The legal perspective, `text`, `parsed/paper.md`):**
    > In a recent discussion paper, the FDA facilitates in its total product lifecycle approach (TPLC) the constant development and improvement of AI-based medical products.
  - **Anchor (Results - The legal perspective, `text`, `parsed/paper.md`):**
    > Explainability is not mentioned but an “Appropriate level of transparency (clarity) of the output and the algorithm aimed at users” is required [16].
  - **Anchor (Results - The legal perspective, `text`, `parsed/paper.md`):**
    > The MDR does not specifically regulate the need for explainability with regard to medical devices that use artificial intelligence and machine learning in particular.
  - **Anchor (Results - The legal perspective, `text`, `parsed/paper.md`):**
    > In conclusion, both FDA and MDR are currently rather vaguely requiring explainability, i.e. information for traceability, transparency, and explainability of development of ML/DL models that inform medical treatment.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against the full certification passage, the bibliography entry for reference 16, and the rest of the paper; no footnote, appendix, table or replication material defends the conclusion sentence. The paper itself admits the regulators have been slow to introduce explainability requirements, that the FDA document is a recent discussion paper (reference 16 is a proposed regulatory framework published as a discussion paper and request for feedback, not a binding rule), that explainability is not mentioned in it, that its transparency wording is aimed at users and mainly at software functions and modifications over time, and that the MDR does not specifically regulate explainability for AI/ML devices. The concluding sentence then upgrades that silence to both bodies currently, if vaguely, requiring explainability of model development, equating traceability and transparency with explainability of development and asserting future mandates over training, testing and data with certainty. The word 'vaguely' softens but does not cure the present-tense upgrade or the extension from user-facing clarity about functions and modifications to mandated insight into development processes. This is a localized overstatement of current legal status that leaves certification as a prospective touchpoint intact, consistent with the reviewer's minor rating.
  - **Anchor (Results - The legal perspective, `text`, `parsed/paper.md`):**
    > With regard to certification and approval as medical devices, the respective bodies have been slow to introduce requirements for explainable AI and its implications on the development and marketing of products.
  - **Anchor (Results - The legal perspective, `text`, `parsed/paper.md`):**
    > In a recent discussion paper, the FDA facilitates in its total product lifecycle approach (TPLC) the constant development and improvement of AI-based medical products.
  - **Anchor (Results - The legal perspective, `text`, `parsed/paper.md`):**
    > Explainability is not mentioned but an “Appropriate level of transparency (clarity) of the output and the algorithm aimed at users” is required [16].
  - **Anchor (Results - The legal perspective, `text`, `parsed/paper.md`):**
    > This is mainly aimed at the functions of the software and its modifications over time.
  - **Anchor (Results - The legal perspective, `text`, `parsed/paper.md`):**
    > The MDR does not specifically regulate the need for explainability with regard to medical devices that use artificial intelligence and machine learning in particular.
  - **Anchor (Results - The legal perspective, `text`, `parsed/paper.md`):**
    > In conclusion, both FDA and MDR are currently rather vaguely requiring explainability, i.e. information for traceability, transparency, and explainability of development of ML/DL models that inform medical treatment.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (2)

### [HIGH] An explanation of a prediction does not by itself identify who is wrong in a disagreement (`tkt_39aa9e264990`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Results - The medical perspective, the authors say explainability can resolve disagreements no matter who made the error and that this works mostly for systematic bias rather than random error. An explanation only shows which inputs drove the computer's answer; it does not by itself show whether those inputs, the target the system learned to predict, or the doctor's judgment is correct. A systematic bias can produce a normal-looking single-case explanation, while a single random recording mistake can stand out in one case, so the stated ordering needs extra conditions the section does not give, such as valid outcome labels and a group-level audit for bias.

**Evidence Anchors:**
- **Location:** Background (`text`, file `parsed/paper.md`)
> explainability can be understood as a characteristic of an AI-driven system allowing a person to reconstruct why a certain AI came up with the presented predictions
- **Location:** Results - The medical perspective (`text`, file `parsed/paper.md`)
> Individual predictions can be safe-checked for patterns that might indicate a false prediction, e.g. in case of unusual feature distribution in an out-of-sample case.
- **Location:** Results - The medical perspective (`text`, file `parsed/paper.md`)
> Explainability enables the resolution of disagreement between an AI system and human experts, no matter on whose side the error in judgment is situated.
- **Location:** Results - The medical perspective (`text`, file `parsed/paper.md`)
> It should be noted that this will succeed mostly in cases of systematic error, of AI bias, rather than in cases of random error.

**Math / Logic Trace:**

Step 1: The paper defines explainability as reconstructing why the system produced a prediction, so an explanation describes the model, not ground truth. Step 2: The same medical section defines the second-level single-case check as looking for an unusual feature distribution in an out-of-sample case. Step 3 (countermodel in the script): Two patients have the same true need (1, 1) but recorded prior cost 10 versus 2; a cost-based score with threshold 5 flags only the first patient (True, False), yet both cost values lie in the ordinary 0-12 range, so the single-case unusual-feature flag is False. The explanation faithfully reports cost, but does not by itself reveal that cost is a biased stand-in for need. Step 4: By contrast, a random recording error recorded as 12 when the training mean is 0 and standard deviation is 1 gives z = 12.0 and is flagged. Step 5: Therefore 'no matter whose side the error is situated' and 'mostly systematic rather than random' do not follow from per-case explanation alone; they require added conditions such as faithful explanations, valid labels, and population-level bias auditing.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Results - The medical perspective, the authors say explainability can resolve disagreements no matter who made the error and that this works mostly for systematic bias rather than random error. An explanation only shows which inputs drove the computer's answer; it does not by itself show whether those inputs, the target the system learned to predict, or the doctor's judgment is correct. A systematic bias can produce a normal-looking single-case explanation, while a single random recording mistake can stand out in one case, so the stated ordering needs extra conditions the section does not give, such as valid outcome labels and a group-level audit for bias.
  - **Anchor (Background, `text`, `parsed/paper.md`):**
    > explainability can be understood as a characteristic of an AI-driven system allowing a person to reconstruct why a certain AI came up with the presented predictions
  - **Anchor (Results - The medical perspective, `text`, `parsed/paper.md`):**
    > Individual predictions can be safe-checked for patterns that might indicate a false prediction, e.g. in case of unusual feature distribution in an out-of-sample case.
  - **Anchor (Results - The medical perspective, `text`, `parsed/paper.md`):**
    > Explainability enables the resolution of disagreement between an AI system and human experts, no matter on whose side the error in judgment is situated.
  - **Anchor (Results - The medical perspective, `text`, `parsed/paper.md`):**
    > It should be noted that this will succeed mostly in cases of systematic error, of AI bias, rather than in cases of random error.

### [HIGH] Explaining a risk prediction does not identify the effect of changing treatment or lifestyle (`tkt_097a8730fe22`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Results - The patient perspective, the authors present simulating the impact of treatment or lifestyle interventions as a benefit of an explainable AI decision aid for shared decision-making. Showing which factors contributed to a risk assessment explains the model's past calculation; it does not show what the patient's risk would be under a different treatment or lifestyle. That simulation needs evidence about cause and effect, not only a predictive model that fits past data, and the section does not state that extra requirement.

**Evidence Anchors:**
- **Location:** Background (`text`, file `parsed/paper.md`)
> explainability can be understood as a characteristic of an AI-driven system allowing a person to reconstruct why a certain AI came up with the presented predictions
- **Location:** Results - The patient perspective (`text`, file `parsed/paper.md`)
> Explainability can address this issue by providing clinicians and patients with a personalized conversation aid that is based on the patient’s individual characteristics and risk factors.
- **Location:** Results - The patient perspective (`text`, file `parsed/paper.md`)
> By simulating the impact of different treatment or lifestyle interventions, an explainable AI decision aid could help to raise patients’ choice awareness and support clinicians in eliciting patient values and preferences [34].
- **Location:** Results - The patient perspective (`text`, file `parsed/paper.md`)
> As described previously, explainability provides a visual representation or natural language explanation of how different factors contributed to the final risk assessment.

**Math / Logic Trace:**

Step 1: The paper describes explainability in this section as showing how factors contributed to the final risk assessment. Step 2: The shared decision-making claim instead asks for the impact of interventions, that is, risk under a changed treatment or lifestyle. Step 3 (countermodel in the script): Let E be exercise and U an unmeasured health factor, with true risk = 20 - 5E + 10U. In the observed data E equals U, so the predictive model risk = 20 + 5E fits both training cases with errors [0, 0] and faithfully attributes the prediction to E. Step 4: Changing E in that model gives +5, but intervening on E while holding U at 0 changes true risk from 20 to 15, i.e. -5; the discrepancy is +10, the opposite sign. Step 5: Perfect observational fit and a faithful explanation therefore do not identify an intervention effect; causal assumptions and suitable data are additionally required, which explainability alone does not supply.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Results - The patient perspective, the authors present simulating the impact of treatment or lifestyle interventions as a benefit of an explainable AI decision aid for shared decision-making. Showing which factors contributed to a risk assessment explains the model's past calculation; it does not show what the patient's risk would be under a different treatment or lifestyle. That simulation needs evidence about cause and effect, not only a predictive model that fits past data, and the section does not state that extra requirement.
  - **Anchor (Background, `text`, `parsed/paper.md`):**
    > explainability can be understood as a characteristic of an AI-driven system allowing a person to reconstruct why a certain AI came up with the presented predictions
  - **Anchor (Results - The patient perspective, `text`, `parsed/paper.md`):**
    > Explainability can address this issue by providing clinicians and patients with a personalized conversation aid that is based on the patient’s individual characteristics and risk factors.
  - **Anchor (Results - The patient perspective, `text`, `parsed/paper.md`):**
    > By simulating the impact of different treatment or lifestyle interventions, an explainable AI decision aid could help to raise patients’ choice awareness and support clinicians in eliciting patient values and preferences [34].
  - **Anchor (Results - The patient perspective, `text`, `parsed/paper.md`):**
    > As described previously, explainability provides a visual representation or natural language explanation of how different factors contributed to the final risk assessment.


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
