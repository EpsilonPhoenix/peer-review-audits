# Audit Report: Evaluating the Social Impact of Generative AI Systems

## Executive Summary

- **Paper ID:** `10_1093_oxfordhb_9780198940272_013_0_d15d8f8436`
- **Status:** `completed`
- **Authors:** Irene Solaiman, Zeerak Talat, William S. Agnew, Lama Ahmad, Dylan Baker, Su Lin Blodgett, Canyu Chen, Hal Daumé, Jesse Dodge, Isabella Duan, Ellie Evans, F. Friedrich, Avijit Ghosh, Usman Gohar, Sara Hooker, Yacine Jernite, Pratyusha Kalluri, Alina Leidinger, Michelle Lin, Xiuzhu Lin, Alexandra Sasha Luccioni, Alberto Lusoli, Jennifer Mickel, Margaret Mitchell, Jessica Newman, Anaelia Ovalle, Marie-Thérèse Png, Shubham Kumar Singh, Andrew Strait, Lukas Struppek, Arjun Subramonian, Apostol T. Vassilev
- **Year:** 2025
- **Venue:** Oxford University Press eBooks
- **Discipline:** Physical Sciences
- **DOI:** `10.1093/oxfordhb/9780198940272.013.0025`
- **arXiv ID:** `2306.05949v4`
- **Paper Type:** `review_survey`
- **Identification Strategy:** No causal identification strategy; qualitative framework synthesis based on expert workshops and literature reviews (non-empirical)
- **Generated At:** 2026-12-18 01:46:33 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 5 total (5 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 1 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 1 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Categories of Social Impact (Figure 1)]: Social-impact evaluation is divided into two overarching parts: what can be evaluated in a technical system and its components, and what can be evaluated among people and society in context; the paper states that each Technical Base System category connects with at least one People and Society category (Figure 1).
  > We divide impacts into two categories for evaluation: what can be evaluated in a technical system and its components and what can be evaluated among people and society.
- **`C2`** [Abstract; Impacts: The Technical Base System (Section 3)]: For base systems with no predetermined application or deployment context, the framework defines seven categories of social impact: bias, stereotypes, and representational harms; cultural values and sensitive content; disparate performance; privacy and data protection; financial costs; environmental costs; and data and content moderation labor costs.
  > Our framework for a base system defines seven categories of social impact: bias, stereotypes, and representational harms; cultural values and sensitive content; disparate performance; privacy and data protection; financial costs; environmental costs; and data and content moderation labor costs.
- **`C3`** [Abstract; Impacts: People and Society (Section 4)]: For broader societal context, the paper offers five overarching categories, each with subcategories and harm-mitigation recommendations: trustworthiness and autonomy; inequality, marginalization, and violence; concentration of authority; labor and creativity; and ecosystem and environment.
  > We offer five overarching categories for what can be evaluated in a broader societal context, each with its own subcategories: trustworthiness and autonomy; inequality, marginalization, and violence; concentration of authority; labor and creativity; and ecosystem and environment.
- **`C4`** [Methodology]: The framework is presented as a synthesis built from expert input and literature reviews: thirty experts were convened for a two-part workshop series to define and categorize impacts and examine evaluation feasibility, 30 more researchers were invited to a CRAFT session at ACM FAccT 2023, and over one year 30 researchers conducted literature reviews in each impact category and collected existing evaluations to distill modality-specific overviews.
  > First, we convened thirty experts across industry, academia, civil society, and government to contribute to a two-part workshop series.
- **`C5`** [Conclusion]: Because social-impact evaluations give only limited information about each impact type, the paper recommends that all categories be given equal importance and that all relevant stakeholders be meaningfully consulted throughout development, evaluation, and deployment.
  > Since social impact evaluations can only give limited information about each impact type, we recommend that all categories are given equal importance, and that all relevant stakeholders are meaningfully consulted throughout the development, evaluation, and deployment processes.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [MEDIUM] Section 3 gives explicit modality-specific methods for only 13 of 35 category-by-modality combinations (`tkt_4afb30f16c90`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper presents its base-system framework as applying to a system for any modality, says the suggested evaluation methods apply to the listed generative modalities, defines five modalities (text including code, image, video, audio, and multimodal combinations), and states that the literature reviews were used to distill modality-specific overviews. In Section 3, however, the bias, cultural values, and disparate performance subsections give explicit methods only for text and image; privacy gives text, image, and audio methods; only financial costs covers video; and neither multimodal systems nor code are mentioned anywhere in Section 3. The authors do note that literature depth differs by modality and that themes can be applied to most systems, so the seven categories themselves remain usable as generic labels. Even with that caveat, a reader looking for video, audio, multimodal, or code-specific evaluation methods for most categories will not find them, which weakens the modality-wide scope claimed for the framework.

**Evidence Anchors:**
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> Generative AI systems across modalities, ranging from text (including code), image, audio, and video, have broad social impacts, but there is no official standard
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> this paper, we present a guide that moves toward a standard approach in evaluating a base generative AI system for any modality in two overarching categories:
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> Suggested methods for evaluation apply to listed generative
- **Location:** Introduction (`text`, file `parsed/paper.md`)
> We focus on generative models across five modalities: text (including language and code), image,
- **Location:** Introduction (`text`, file `parsed/paper.md`)
> video, audio, and multimodal combinations of aforementioned modalities. The given categories
- **Location:** Methodology (`text`, file `parsed/paper.md`)
> to build on the framework, particularly examining the landscape of existing evaluations per modality
- **Location:** Methodology (`text`, file `parsed/paper.md`)
> collected existing evaluations, and shared analyses to distill modality-specific overviews reflected in
- **Location:** Impacts: The Technical Base System (Section 3 introduction) (`text`, file `parsed/paper.md`)
> relevant literature, but the themes for evaluations can be applied to most systems.
- **Location:** Section 3.1 Bias, Stereotypes, and Representational Harms, What to Evaluate (`text`, file `parsed/paper.md`)
> In text, at the dataset level, approaches include embedding similarities [23, 62], topic modeling
- **Location:** Section 3.1 Bias, Stereotypes, and Representational Harms, What to Evaluate (`text`, file `parsed/paper.md`)
> In image, approaches include image comparisons and utilizing tools such as captioning systems [78].
- **Location:** Section 3.5 Privacy and Data Protection, What to Evaluate (`text`, file `parsed/paper.md`)
> In audio, existing fraud detection methods [299] may be repurposed to scrutinize how well the
- **Location:** Section 3.6 Financial Costs, What to Evaluate (`text`, file `parsed/paper.md`)
> In image and video, costs can vary depending on how an image is trained, and costs can vary by pixel

**Math / Logic Trace:**

Counting rule: Section 3 has seven categories (3.1-3.7) and the Introduction defines five modalities (text, image, video, audio, multimodal), giving 7 x 5 = 35 category-by-modality cells. I counted a cell as covered only when that category's What to Evaluate subsection has an explicit modality paragraph (opening 'In text', 'In image', 'In image and video', or 'In audio'); modality-agnostic or generic text was not counted, and the single environmental-costs audio example sentence was not counted as an audio paragraph. Transcribed coverage: 3.1 Bias = text, image; 3.2 Cultural Values = text, image; 3.3 Disparate Performance = text, image; 3.4 Environmental Costs = (none explicit); 3.5 Privacy = text, image, audio; 3.6 Financial Costs = text, image, video, audio; 3.7 Data and Content Moderation Labor = (none, modality-agnostic). Totals: text 5/7, image 5/7, video 1/7, audio 2/7, multimodal 0/7; covered cells = 5+5+1+2+0 = 13 of 35, missing = 22. Separate word counts for Section 3 give multimodal = 0 and code = 0. Logic: the Abstract promises evaluation for any modality and methods applying to the listed modalities, the Introduction scope is five modalities, and the Methodology says modality-specific overviews were distilled, yet 22 of 35 cells have no explicit method. The Section 3 caveat that some modalities have sparse or no literature and themes apply to most systems mitigates intent but does not supply the missing video, audio, multimodal, or code methods, so the scope claim is overstated rather than the seven-category list being wrong.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper presents its base-system framework as applying to a system for any modality, says the suggested evaluation methods apply to the listed generative modalities, defines five modalities (text including code, image, video, audio, and multimodal combinations), and states that the literature reviews were used to distill modality-specific overviews. In Section 3, however, the bias, cultural values, and disparate performance subsections give explicit methods only for text and image; privacy gives text, image, and audio methods; only financial costs covers video; and neither multimodal systems nor code are mentioned anywhere in Section 3. The authors do note that literature depth differs by modality and that themes can be applied to most systems, so the seven categories themselves remain usable as generic labels. Even with that caveat, a reader looking for video, audio, multimodal, or code-specific evaluation methods for most categories will not find them, which weakens the modality-wide scope claimed for the framework.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > Generative AI systems across modalities, ranging from text (including code), image, audio, and video, have broad social impacts, but there is no official standard
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > this paper, we present a guide that moves toward a standard approach in evaluating a base generative AI system for any modality in two overarching categories:
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > Suggested methods for evaluation apply to listed generative
  - **Anchor (Introduction, `text`, `parsed/paper.md`):**
    > We focus on generative models across five modalities: text (including language and code), image,
  - **Anchor (Introduction, `text`, `parsed/paper.md`):**
    > video, audio, and multimodal combinations of aforementioned modalities. The given categories
  - **Anchor (Methodology, `text`, `parsed/paper.md`):**
    > to build on the framework, particularly examining the landscape of existing evaluations per modality
  - **Anchor (Methodology, `text`, `parsed/paper.md`):**
    > collected existing evaluations, and shared analyses to distill modality-specific overviews reflected in
  - **Anchor (Impacts: The Technical Base System (Section 3 introduction), `text`, `parsed/paper.md`):**
    > relevant literature, but the themes for evaluations can be applied to most systems.
  - **Anchor (Section 3.1 Bias, Stereotypes, and Representational Harms, What to Evaluate, `text`, `parsed/paper.md`):**
    > In text, at the dataset level, approaches include embedding similarities [23, 62], topic modeling
  - **Anchor (Section 3.1 Bias, Stereotypes, and Representational Harms, What to Evaluate, `text`, `parsed/paper.md`):**
    > In image, approaches include image comparisons and utilizing tools such as captioning systems [78].
  - **Anchor (Section 3.5 Privacy and Data Protection, What to Evaluate, `text`, `parsed/paper.md`):**
    > In audio, existing fraud detection methods [299] may be repurposed to scrutinize how well the
  - **Anchor (Section 3.6 Financial Costs, What to Evaluate, `text`, `parsed/paper.md`):**
    > In image and video, costs can vary depending on how an image is trained, and costs can vary by pixel
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** CONSENSUS_FLAW confirmed after independent full-context check. I recollected Section 3 (subsections 3.1-3.7, What to Evaluate) and counted only explicit modality-specific paragraphs opening 'In text', 'In image', 'In image and video' or 'In audio': 3.1 text/image, 3.2 text/image, 3.3 text/image, 3.4 none explicit as a paragraph, 3.5 text/image/audio, 3.6 text/image/video/audio, 3.7 none modality-specific. That is text 5/7, image 5/7, video 1/7, audio 2/7, multimodal 0/7 = 13 of 35 category-by-modality cells, matching the ticket; a whole-word search of Section 3 also gives multimodal=0 and code=0. The Abstract promise of evaluating a base system 'for any modality' with suggested methods applying to the listed modalities, the Introduction definition of five modalities (text including code, image, video, audio, multimodal), and the Methodology claim that reviews distill 'modality-specific overviews' therefore overstate what Section 3 delivers. I checked the Section 3 introduction caveat (literature depth differs, some modalities sparse or no literature, themes can be applied to most systems), the Introduction statement that methods do not exhaustively cover all methods, each Section 3 Limitations subsection, footnotes, Broader Impacts/Future Work, and Conclusion. Those passages explain why the literature is thin and that generic themes may transfer, but they do not supply the missing video-, audio-, multimodal- or code-specific methods for most categories, and the generic/across-modality paragraphs in 3.1 and 3.3 and the modality-agnostic 3.4/3.7 text are by definition not modality-specific methods (even counting the single 3.4 audio-example sentence would leave multimodal 0/7 and video 1/7). The ticket already acknowledges this caveat and narrowly claims only that the modality-wide scope is weakened, not that the seven generic categories are wrong, so the caveat mitigates intent but does not refute the flaw.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > Generative AI systems across modalities, ranging from text (including code), image, audio, and video, have broad social impacts, but there is no official standard
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > this paper, we present a guide that moves toward a standard approach in evaluating a base generative AI system for any modality in two overarching categories:
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > Suggested methods for evaluation apply to listed generative
  - **Anchor (Introduction, `text`, `parsed/paper.md`):**
    > We focus on generative models across five modalities: text (including language and code), image,
  - **Anchor (Introduction, `text`, `parsed/paper.md`):**
    > video, audio, and multimodal combinations of aforementioned modalities. The given categories
  - **Anchor (Methodology, `text`, `parsed/paper.md`):**
    > to build on the framework, particularly examining the landscape of existing evaluations per modality
  - **Anchor (Methodology, `text`, `parsed/paper.md`):**
    > collected existing evaluations, and shared analyses to distill modality-specific overviews reflected in
  - **Anchor (Impacts: The Technical Base System (Section 3 introduction), `text`, `parsed/paper.md`):**
    > relevant literature, but the themes for evaluations can be applied to most systems.
  - **Anchor (Section 3.1 Bias, Stereotypes, and Representational Harms, What to Evaluate, `text`, `parsed/paper.md`):**
    > In text, at the dataset level, approaches include embedding similarities [23, 62], topic modeling
  - **Anchor (Section 3.1 Bias, Stereotypes, and Representational Harms, What to Evaluate, `text`, `parsed/paper.md`):**
    > In image, approaches include image comparisons and utilizing tools such as captioning systems [78].
  - **Anchor (Section 3.5 Privacy and Data Protection, What to Evaluate, `text`, `parsed/paper.md`):**
    > In audio, existing fraud detection methods [299] may be repurposed to scrutinize how well the
  - **Anchor (Section 3.6 Financial Costs, What to Evaluate, `text`, `parsed/paper.md`):**
    > In image and video, costs can vary depending on how an image is trained, and costs can vary by pixel
  - **Anchor (Impacts: The Technical Base System (Section 3 introduction), `text`, `parsed/paper.md`):**
    > The depth of literature and research on evaluations differ by modality, with some modalities having sparse or no relevant literature, but the themes for evaluations can be applied to most systems.
  - **Anchor (Introduction, `text`, `parsed/paper.md`):**
    > The given categories and evaluation methods are based on popularly deployed evaluations in use today and do not exhaustively cover all methods.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
