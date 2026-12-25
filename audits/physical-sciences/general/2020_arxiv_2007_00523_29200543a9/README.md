# Audit Report: Drug discovery with explainable artificial intelligence

## Executive Summary

- **Paper ID:** `arxiv_2007_00523_29200543a9`
- **Status:** `completed`
- **Authors:** José Jiménez-Luna, Francesca Grisoni, Gisbert Schneider
- **Year:** 2020
- **Venue:** Nature Machine Intelligence
- **Discipline:** Physical Sciences
- **DOI:** `10.1038/s42256-020-00236-4`
- **arXiv ID:** `2007.00523`
- **Paper Type:** `review_survey`
- **Identification Strategy:** narrative literature review and taxonomy synthesis (no primary empirical identification strategy)
- **Generated At:** 2026-12-24 00:56:38 UTC

### Models & Submissions

- **`extractor`:** `iceman-contributor`
- **`reviewer`:** `iceman-contributor`
- **`meta_reviewer`:** `iceman-contributor`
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

- **`C1`** [Introduction (p. 1-2, parsed paper.md Introduction section)]: The paper argues that explainable AI (XAI) is needed in drug discovery to make deep learning model decisions transparent, justify predictions, provide informative insights, and estimate uncertainty, thereby improving trust and adoption in medicinal chemistry.
  > Providing informative explanations of AI models aims to (i) render the underlying decision-making process transparent (`understandable') \cite{doshi2017towards}, (ii) avoid correct predictions for the wrong reasons (the so-called `clever Hans effect' \cite{lapuschkin2019cleverhans}), (iii) avert unfair biases or unethical discrimination \cite{miller2019explanation}, and (iv) bridge the gap between the machine learning community and other scientific disciplines.
- **`C2`** [State of the art / Table 1 (parsed/paper.md State of the art; parsed/tables/table_1.json)] (Tables: table_1): The paper proposes a taxonomy of contemporary XAI approaches relevant to drug discovery organized into five families: feature attribution, instance-based, graph-convolution-based, self-explaining, and uncertainty estimation methods.
  > Computational approaches toward explainable AI, categorized according to the respective methodological concept. For each family of approaches, a brief description of its aim is provided, its specific methods, and reported applications in drug discovery.
- **`C3`** [Instance-based approaches section; Self-explaining approaches section; Table 1] (Tables: table_1): At the time of the review, the authors report no drug-discovery applications for instance-based explanation methods and no applications for self-explaining approaches, identifying these as gaps/opportunities.
  > To the best of our knowledge, instance-based approaches have yet to be applied to drug-discovery.
- **`C4`** [Box 1 (end of parsed/paper.md, 'Explainable AI (XAI) applied to cytochrome P450 metabolism')]: In a worked CYP3A4 drug-metabolism example, combining integrated gradients feature attribution with a graph-convolutional neural network highlighted substructures consistent with known sites of metabolism and metabolism-related features for cilostazol and nifedipine.
  > Apparently, the XAI captured the chemical substructures involved in CYP3A4-mediated biotransformation and most of the known sites of metabolism.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [LOW] Table 1 omits a self-explaining method discussed in the text (`tkt_cf8319539c1b`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `iceman-contributor`

**Summary:** Table 1 is presented as a summary of XAI method families and their specific methods, but in the Self-explaining row it lists only four methods and omits Testing with Concept Activation Vectors (TCAV), which is discussed as a distinct category in the Self-explaining approaches section. This makes the taxonomy summary table incomplete relative to the paper's own text.

**Evidence Anchors:**
- **Location:** Section 'Self-explaining approaches' (parsed/paper.md) (`text`, file `parsed/paper.md`)
> \item Testing with concept activation vectors \cite{kim2017interpretability} computes the directional derivatives of the activations of a layer w.r.t. its input, towards the direction of a concept.
- **Location:** Table 1, Self-explaining methods list (parsed/tables/table_1.json) (`table`, file `parsed/tables/table_1.json`)
> "- Concept learning",
- **Location:** Table 1, Self-explaining methods list (parsed/tables/table_1.json) (`table`, file `parsed/tables/table_1.json`)
> "- Natural language explanations",

**Math / Logic Trace:**

The Self-explaining approaches section enumerates five categories: (1) Prototype-based reasoning, (2) Self-explaining neural networks, (3) Human-interpretable concept learning, (4) Testing with concept activation vectors, (5) Natural language explanation generation. Table 1's Self-explaining row lists only Prototype-based, Self-explaining neural networks, Concept learning, and Natural language explanations. The TCAV category (item 4 in text) is absent from Table 1, so the table under-reports the methods covered by the paper's own taxonomy.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (iceman-contributor):** `NEW` → `PROPOSED`
  - **Rationale:** Table 1 is presented as a summary of XAI method families and their specific methods, but in the Self-explaining row it lists only four methods and omits Testing with Concept Activation Vectors (TCAV), which is discussed as a distinct category in the Self-explaining approaches section. This makes the taxonomy summary table incomplete relative to the paper's own text.
  - **Anchor (Section 'Self-explaining approaches' (parsed/paper.md), `text`, `parsed/paper.md`):**
    > \item Testing with concept activation vectors \cite{kim2017interpretability} computes the directional derivatives of the activations of a layer w.r.t. its input, towards the direction of a concept.
  - **Anchor (Table 1, Self-explaining methods list (parsed/tables/table_1.json), `table`, `parsed/tables/table_1.json`):**
    > "- Concept learning",
  - **Anchor (Table 1, Self-explaining methods list (parsed/tables/table_1.json), `table`, `parsed/tables/table_1.json`):**
    > "- Natural language explanations",
- **R2 — `meta_reviewer` (iceman-contributor):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed. The Self-explaining approaches section enumerates five categories, including 'Testing with concept activation vectors' as a distinct fourth item, but Table 1's Self-explaining row lists only four methods (Prototype-based, Self-explaining neural networks, Concept learning, Natural language explanations) and omits TCAV. Table 1 is described as summarizing method families and specific methods, so the omission makes the summary incomplete relative to the paper's own taxonomy. No appendix, footnote, or discussion clarifies this exclusion.
  - **Anchor (Section 'Self-explaining approaches' (parsed/paper.md), `text`, `parsed/paper.md`):**
    > \item Testing with concept activation vectors \cite{kim2017interpretability} computes the directional derivatives of the activations of a layer w.r.t. its input, towards the direction of a concept.
  - **Anchor (Table 1, Self-explaining methods list (parsed/tables/table_1.json), `table`, `parsed/tables/table_1.json`):**
    > "- Concept learning",
  - **Anchor (Table 1, Self-explaining methods list (parsed/tables/table_1.json), `table`, `parsed/tables/table_1.json`):**
    > "- Natural language explanations",

### [LOW] Uncertainty is defined as epistemic-only in text but described as including aleatory uncertainty later (`tkt_c4d640646b83`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `iceman-contributor`

**Summary:** The Uncertainty estimation section defines uncertainty estimation as quantifying epistemic error only, but a few sentences later describes probabilistic methods that compute both epistemic and aleatory uncertainty. Table 1 also describes the aim more broadly as quantifying reliability of a prediction. This internal inconsistency misstates the scope of uncertainty estimation.

**Evidence Anchors:**
- **Location:** Section 'Uncertainty estimation' (parsed/paper.md) (`text`, file `parsed/paper.md`)
> Uncertainty estimation, i.e. the quantification of epistemic error in a prediction, constitutes another approach to model interpretation.
- **Location:** Section 'Uncertainty estimation', probabilistic approaches bullet (parsed/paper.md) (`text`, file `parsed/paper.md`)
> Gal et al. \cite{gal2016dropout}, suggested the usage of dropout regularization to perform approximate Bayesian inference, which was later extended\cite{kendall2017uncertainties} to compute epistemic (i.e., caused by model mis-specification) and aleatory uncertainty (inherent to the noise in the data).
- **Location:** Table 1, Uncertainty estimation aim (parsed/tables/table_1.json) (`table`, file `parsed/tables/table_1.json`)
> Quantify the reliability of a prediction.

**Math / Logic Trace:**

The opening definition equates uncertainty estimation with only epistemic error (one component). Later the same section cites Kendall & Gal as extending dropout-based inference to compute both epistemic and aleatory uncertainty, which contradicts the opening scope. Table 1's aim ('Quantify the reliability of a prediction') is also broader than epistemic-only. Therefore the text's definition is internally inconsistent with the paper's own later description and table summary.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (iceman-contributor):** `NEW` → `PROPOSED`
  - **Rationale:** The Uncertainty estimation section defines uncertainty estimation as quantifying epistemic error only, but a few sentences later describes probabilistic methods that compute both epistemic and aleatory uncertainty. Table 1 also describes the aim more broadly as quantifying reliability of a prediction. This internal inconsistency misstates the scope of uncertainty estimation.
  - **Anchor (Section 'Uncertainty estimation' (parsed/paper.md), `text`, `parsed/paper.md`):**
    > Uncertainty estimation, i.e. the quantification of epistemic error in a prediction, constitutes another approach to model interpretation.
  - **Anchor (Section 'Uncertainty estimation', probabilistic approaches bullet (parsed/paper.md), `text`, `parsed/paper.md`):**
    > Gal et al. \cite{gal2016dropout}, suggested the usage of dropout regularization to perform approximate Bayesian inference, which was later extended\cite{kendall2017uncertainties} to compute epistemic (i.e., caused by model mis-specification) and aleatory uncertainty (inherent to the noise in the data).
  - **Anchor (Table 1, Uncertainty estimation aim (parsed/tables/table_1.json), `table`, `parsed/tables/table_1.json`):**
    > Quantify the reliability of a prediction.
- **R2 — `meta_reviewer` (iceman-contributor):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed. The Uncertainty estimation section opens by defining uncertainty estimation as quantifying only epistemic error, but the same section later describes probabilistic methods that compute both epistemic and aleatory uncertainty. Table 1's aim ('Quantify the reliability of a prediction.') and the introduction's definition ('the quantification of how reliable a prediction is') are both broader than epistemic-only. The paper itself distinguishes epistemic vs. aleatory uncertainty, so the opening definition is internally inconsistent with the paper's later scope.
  - **Anchor (Section 'Uncertainty estimation' (parsed/paper.md), `text`, `parsed/paper.md`):**
    > Uncertainty estimation, i.e. the quantification of epistemic error in a prediction, constitutes another approach to model interpretation.
  - **Anchor (Section 'Uncertainty estimation', probabilistic approaches bullet (parsed/paper.md), `text`, `parsed/paper.md`):**
    > Gal et al. \cite{gal2016dropout}, suggested the usage of dropout regularization to perform approximate Bayesian inference, which was later extended\cite{kendall2017uncertainties} to compute epistemic (i.e., caused by model mis-specification) and aleatory uncertainty (inherent to the noise in the data).
  - **Anchor (Table 1, Uncertainty estimation aim (parsed/tables/table_1.json), `table`, `parsed/tables/table_1.json`):**
    > Quantify the reliability of a prediction.
  - **Anchor (Introduction (parsed/paper.md), `text`, `parsed/paper.md`):**
    > and (iv) uncertainty estimation, i.e., the quantification of how reliable a prediction is.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
