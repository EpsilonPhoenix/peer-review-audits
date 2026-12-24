# Audit Report: Opportunities and Challenges in Explainable Artificial Intelligence (XAI): A Survey

## Executive Summary

- **Paper ID:** `arxiv_2006_11371_446013bd25`
- **Status:** `completed`
- **Authors:** Arun Das, Paul Rad
- **Year:** 2020
- **Venue:** arXiv
- **Discipline:** Physical Sciences
- **DOI:** `10.48550/arxiv.2006.11371`
- **arXiv ID:** `2006.11371`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Narrative literature survey with taxonomy synthesis and qualitative case-study comparison of explanation maps
- **Generated At:** 2026-12-24 00:28:56 UTC

### Models & Submissions

- **`extractor`:** `iceman-contributor`
- **`reviewer`:** `iceman-contributor`
- **`meta_reviewer`:** `iceman-contributor`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 3 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 3 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Section II (Taxonomies and Organization); Figure 1 caption] (Tables: table_3, table_4, table_5): The paper proposes a three-axis taxonomy for XAI methods in deep learning, categorizing techniques by scope (local/global), methodology (backpropagation/perturbation), and usage (intrinsic/post-hoc).
  > We start by proposing a taxonomy and categorizing the XAI techniques based on their scope of explanations, methodology behind the algorithms, and explanation level or usage which helps build trustworthy, interpretable, and self-explanatory deep learning models.
- **`C2`** [Introduction (final paragraph); Figure 5 caption; Section VII; Table V (summary of published research)] (Tables: table_5): The survey synthesizes XAI literature published from 2007 to 2020 and organizes seminal methods into a timeline/summary table covering scope, methodology, and usage attributes.
  > Our survey is based on published research, from the year 2007 to 2020, from various search sources including Google Scholar, ACM Digital Library, IEEEXplore, ScienceDirect, Spinger, and preprints from arXiv.
- **`C3`** [Section VII-C (A Case-study on Understanding Explanation Maps); Figure 8 caption]: The paper conducts a qualitative case study comparing explanation maps from eight XAI methods (six gradient-based and two perturbation-based) on four ImageNet images using a pretrained InceptionV3 model, reporting per-image predictions and confidences.
  > Original image column of row (a) in Figure \ref{fig:evaluatioxai} indicates a correct prediction of an image of a Koala with $94.5%$ prediction accuracy, row (b) indicates a correct prediction of a sandbar image with $38.0%$ accuracy, row (c) indicates an incorrect prediction of a horse as an arabian camel with $17.4%$ accuracy, and row (d) indicates correct prediction of a leaf beetle with $95.5%$ percentage accuracy.
- **`C4`** [Section VII (Evaluation Methodologies, Issues, and Future Directions); Section VII-D (Limitations); Conclusion]: The paper concludes that XAI evaluation is still immature and primarily human-in-the-loop, and it highlights limitations of explanation-map visualizations including susceptibility to adversarial perturbations and limited utility for human decision-making in some settings.
  > Our survey on evaluation techniques suggested that the field is still immature with primary focus on a human-in-the-loop evaluations.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [LOW] Table 5 mislabels SPDA domain as text instead of fMRI neuroimaging (`tkt_3f8255fae3f8`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `iceman-contributor`

**Summary:** In Table 5 (summary of published XAI/interpretability methods), the 'SPDA' row lists the domain as 'TXT' (text), but the paper's own method description states SPDA was introduced to improve interpretability and classification accuracy on Functional Magnetic Resonance Imaging (FMRI) data. This is an internal labeling inconsistency that can mislead readers about the method's application domain.

**Evidence Anchors:**
- **Location:** Table 5 (Summary of published research in explainability and interpretability of deep learning algorithms), SPDA row (`table`, file `parsed/paper.md`)
> | SPDA | Grosenick et al. \cite{Grosenick2008} | 2008 | GL | OT | IN | MS | TXT |
- **Location:** Section VI (Model Usage or Implementation Level), subsection Other Model Intrinsic Methods (`text`, file `parsed/paper.md`)
> Grosenick et al. \cite{Grosenick2008} introduced a method called Sparse Penalized Discriminant Analysis (SPDA) to improve the spatio-temporal interpretability and classification accuracy of learning algorithms on Functional Magnetic Resonance Imaging (FMRI) data.

**Math / Logic Trace:**

Table 5 encodes the SPDA domain as TXT (text, per the table legend), while the body text explicitly states SPDA was applied to Functional Magnetic Resonance Imaging (FMRI) data. These cannot both be correct as the method's domain in this summary; the table domain label is inconsistent with the paper's own description.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (iceman-contributor):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 5 (summary of published XAI/interpretability methods), the 'SPDA' row lists the domain as 'TXT' (text), but the paper's own method description states SPDA was introduced to improve interpretability and classification accuracy on Functional Magnetic Resonance Imaging (FMRI) data. This is an internal labeling inconsistency that can mislead readers about the method's application domain.
  - **Anchor (Table 5 (Summary of published research in explainability and interpretability of deep learning algorithms), SPDA row, `table`, `parsed/paper.md`):**
    > | SPDA | Grosenick et al. \cite{Grosenick2008} | 2008 | GL | OT | IN | MS | TXT |
  - **Anchor (Section VI (Model Usage or Implementation Level), subsection Other Model Intrinsic Methods, `text`, `parsed/paper.md`):**
    > Grosenick et al. \cite{Grosenick2008} introduced a method called Sparse Penalized Discriminant Analysis (SPDA) to improve the spatio-temporal interpretability and classification accuracy of learning algorithms on Functional Magnetic Resonance Imaging (FMRI) data.
- **R2 — `meta_reviewer` (iceman-contributor):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed. Table 5 labels SPDA's domain as TXT (text), but Section VI explicitly states SPDA was introduced for Functional Magnetic Resonance Imaging (FMRI) data. The table legend maps TXT to Text, so this is a direct domain-label mismatch. No footnote, appendix, limitation, or discussion text resolves or qualifies this inconsistency.
  - **Anchor (Table 5 (Summary of published research in explainability and interpretability of deep learning algorithms), SPDA row, `table`, `parsed/paper.md`):**
    > | SPDA | Grosenick et al. \cite{Grosenick2008} | 2008 | GL | OT | IN | MS | TXT |
  - **Anchor (Section VI (Model Usage or Implementation Level), subsection Other Model Intrinsic Methods, `text`, `parsed/paper.md`):**
    > Grosenick et al. \cite{Grosenick2008} introduced a method called Sparse Penalized Discriminant Analysis (SPDA) to improve the spatio-temporal interpretability and classification accuracy of learning algorithms on Functional Magnetic Resonance Imaging (FMRI) data.

### [LOW] DeConvolutional Nets publication year is inconsistent between Table 5 and the timeline (`tkt_0f8335a0faf3`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `iceman-contributor`

**Summary:** Table 5 lists DeConvolutional Nets (Zeiler et al.) as published in 2013, but the paper's timeline figure lists the same method as 2014 and the citation key is Zeiler2014. This internal inconsistency makes the publication year ambiguous in the survey's summary artifacts.

**Evidence Anchors:**
- **Location:** Table 5 (Summary of published research in explainability and interpretability of deep learning algorithms), DeConvolutional Nets row (`table`, file `parsed/paper.md`)
> | DeConvolutional Nets | Zeiler et al. \cite{Zeiler2014} | 2013 | LO | BP | PH | MA | IMG |
- **Location:** Figure 5 timeline (Historical timeline of seminal XAI algorithms) (`text`, file `parsed/paper.md`)
> \entry{2014}{DeConvolution Nets, 2014, \textit{\cite{Zeiler2014}} \scope{LO} \method{BP} \usage{PH}}

**Math / Logic Trace:**

The same method/citation (Zeiler et al., Zeiler2014) is assigned year 2013 in Table 5 but year 2014 in the timeline entry. A single cited work cannot have two different publication years in the survey's summary artifacts; the entries are inconsistent (the citation key also indicates 2014).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (iceman-contributor):** `NEW` → `PROPOSED`
  - **Rationale:** Table 5 lists DeConvolutional Nets (Zeiler et al.) as published in 2013, but the paper's timeline figure lists the same method as 2014 and the citation key is Zeiler2014. This internal inconsistency makes the publication year ambiguous in the survey's summary artifacts.
  - **Anchor (Table 5 (Summary of published research in explainability and interpretability of deep learning algorithms), DeConvolutional Nets row, `table`, `parsed/paper.md`):**
    > | DeConvolutional Nets | Zeiler et al. \cite{Zeiler2014} | 2013 | LO | BP | PH | MA | IMG |
  - **Anchor (Figure 5 timeline (Historical timeline of seminal XAI algorithms), `text`, `parsed/paper.md`):**
    > \entry{2014}{DeConvolution Nets, 2014, \textit{\cite{Zeiler2014}} \scope{LO} \method{BP} \usage{PH}}
- **R2 — `meta_reviewer` (iceman-contributor):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed. The same DeConvolutional Nets work (Zeiler et al., citation key Zeiler2014) is dated 2013 in Table 5 but 2014 in the Figure 5 timeline entry. The citation key itself indicates 2014, reinforcing the inconsistency. No footnote, appendix, limitation, or discussion text explains the differing years.
  - **Anchor (Table 5 (Summary of published research in explainability and interpretability of deep learning algorithms), DeConvolutional Nets row, `table`, `parsed/paper.md`):**
    > | DeConvolutional Nets | Zeiler et al. \cite{Zeiler2014} | 2013 | LO | BP | PH | MA | IMG |
  - **Anchor (Figure 5 timeline (Historical timeline of seminal XAI algorithms), `text`, `parsed/paper.md`):**
    > \entry{2014}{DeConvolution Nets, 2014, \textit{\cite{Zeiler2014}} \scope{LO} \method{BP} \usage{PH}}

### [LOW] Figure 8 row (c) mixes up the image label and the model's predicted label (`tkt_8ef24567668d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `iceman-contributor`

**Summary:** The Figure 8 caption lists row (c) as 'arabian camel, 17.4%' as if that were the image label, but the case-study text states row (c) is an image of a horse that was incorrectly predicted as an arabian camel with 17.4% confidence. This makes the figure caption internally inconsistent with the text and obscures which class is the ground truth versus the model prediction.

**Evidence Anchors:**
- **Location:** Figure 8 caption (case-study explanation maps) (`text`, file `parsed/paper.md`)
> Original prediction accuracies of a pre-trained InceptionV3 model on the images in each rows provided are as follows: (a) `koala', $94.5%$, (b) `sandbar', $38.0%$, (c) `arabian camel', $17.4%$, and (d) `leaf beetle', $95.5%$.
- **Location:** Section VII-C (A Case-study on Understanding Explanation Maps) (`text`, file `parsed/paper.md`)
> Original image column of row (a) in Figure \ref{fig:evaluatioxai} indicates a correct prediction of an image of a Koala with $94.5%$ prediction accuracy, row (b) indicates a correct prediction of a sandbar image with $38.0%$ accuracy, row (c) indicates an incorrect prediction of a horse as an arabian camel with $17.4%$ accuracy, and row (d) indicates correct prediction of a leaf beetle with $95.5%$ percentage accuracy.

**Math / Logic Trace:**

For row (c), the caption reports '(c) `arabian camel', $17.4%$' in the same list style used for correct predictions (koala, sandbar, leaf beetle), implying the image label is arabian camel. The body text instead states 'an incorrect prediction of a horse as an arabian camel with $17.4%$ accuracy', meaning the ground-truth image is a horse and the predicted label is arabian camel. The caption therefore omits the ground-truth label and conflicts with the text's description of the same row.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (iceman-contributor):** `NEW` → `PROPOSED`
  - **Rationale:** The Figure 8 caption lists row (c) as 'arabian camel, 17.4%' as if that were the image label, but the case-study text states row (c) is an image of a horse that was incorrectly predicted as an arabian camel with 17.4% confidence. This makes the figure caption internally inconsistent with the text and obscures which class is the ground truth versus the model prediction.
  - **Anchor (Figure 8 caption (case-study explanation maps), `text`, `parsed/paper.md`):**
    > Original prediction accuracies of a pre-trained InceptionV3 model on the images in each rows provided are as follows: (a) `koala', $94.5%$, (b) `sandbar', $38.0%$, (c) `arabian camel', $17.4%$, and (d) `leaf beetle', $95.5%$.
  - **Anchor (Section VII-C (A Case-study on Understanding Explanation Maps), `text`, `parsed/paper.md`):**
    > Original image column of row (a) in Figure \ref{fig:evaluatioxai} indicates a correct prediction of an image of a Koala with $94.5%$ prediction accuracy, row (b) indicates a correct prediction of a sandbar image with $38.0%$ accuracy, row (c) indicates an incorrect prediction of a horse as an arabian camel with $17.4%$ accuracy, and row (d) indicates correct prediction of a leaf beetle with $95.5%$ percentage accuracy.
- **R2 — `meta_reviewer` (iceman-contributor):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed. Figure 8 caption lists row (c) as 'arabian camel, 17.4%' in the same format used for correctly predicted image labels, but Section VII-C states row (c) is a horse image incorrectly predicted as an arabian camel with 17.4% accuracy. The caption therefore omits the ground-truth label (horse) and conflicts with the body text, making the ground truth vs. prediction ambiguous. No footnote, appendix, limitation, or discussion text clarifies this.
  - **Anchor (Figure 8 caption (case-study explanation maps), `text`, `parsed/paper.md`):**
    > Original prediction accuracies of a pre-trained InceptionV3 model on the images in each rows provided are as follows: (a) `koala', $94.5%$, (b) `sandbar', $38.0%$, (c) `arabian camel', $17.4%$, and (d) `leaf beetle', $95.5%$.
  - **Anchor (Section VII-C (A Case-study on Understanding Explanation Maps), `text`, `parsed/paper.md`):**
    > Original image column of row (a) in Figure \ref{fig:evaluatioxai} indicates a correct prediction of an image of a Koala with $94.5%$ prediction accuracy, row (b) indicates a correct prediction of a sandbar image with $38.0%$ accuracy, row (c) indicates an incorrect prediction of a horse as an arabian camel with $17.4%$ accuracy, and row (d) indicates correct prediction of a leaf beetle with $95.5%$ percentage accuracy.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
