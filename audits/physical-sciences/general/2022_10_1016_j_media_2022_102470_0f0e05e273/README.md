# Audit Report: Explainable artificial intelligence (XAI) in deep learning-based medical image analysis

## Executive Summary

- **Paper ID:** `10_1016_j_media_2022_102470_0f0e05e273`
- **Status:** `in_review`
- **Authors:** Bas H. M. van der Velden, Hugo J. Kuijf, Kenneth G. A. Gilhuijs, Max A. Viergever
- **Year:** 2022
- **Venue:** Medical Image Analysis
- **Discipline:** Physical Sciences
- **DOI:** `10.1016/j.media.2022.102470`
- **arXiv ID:** `2107.10912`
- **Paper Type:** `review_survey`
- **Identification Strategy:** No causal identification strategy; systematic/narrative survey with framework-based classification of included papers (SCOPUS search, active-learning screening, discussion with colleagues, and snowballing)
- **Generated At:** 2026-12-18 00:56:24 UTC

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
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 3 |
| Total Tickets | 9 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Section 2 (XAI framework) and Figure 1; Table 1] (Tables: Table 1): The paper introduces a framework classifying XAI techniques by three criteria: model-based versus post hoc, model-specific versus model-agnostic, and global versus local explanation.
  > framework of XAI criteria is introduced to classify deep learning-based medical image analysis methods.
- **`C2`** [Section 1 (Introduction); Section 4 (Discussion, Overview); Section 5 (Conclusion); Section 7 Appendix] (Tables: Table 1, Table 2, Table 3, Table 4): The survey discusses 223 papers on XAI for deep learning in medical image analysis, categorized by the XAI framework and by anatomical location/modality, with papers included up to October 2020 via a SCOPUS search, active-learning screening, colleague discussion, and snowballing.
  > We have discussed 223 papers on eXplainable Artificial Intelligence (XAI) for deep learning in medical
- **`C3`** [Section 4 Discussion, Overview] (Tables: Table 1, Table 2, Table 3, Table 4): Among the surveyed papers, the majority used post hoc rather than model-based explanation, both model-specific and model-agnostic methods were used, and most provided local (per-case) rather than global explanation.
  > used. Furthermore, most of the papers investigated provided local explanation rather than global
- **`C4`** [Section 4 Discussion, Overview; Figure 3] (Tables: Figure 3, Table 2, Table 3, Table 4): Most surveyed papers focus on chest or brain anatomy and on X-ray or MRI modalities (Figure 3), comparable to Litjens et al. (2017) for deep learning in medical imaging in general.
  > most papers focus on chest or brain and on X-ray or MRI (Figure 3). This is comparable to what Litjens et
- **`C5`** [Section 3 (XAI in medical image analysis), Section 3.1 Visual explanation; Figure 2; Table 2] (Tables: Table 1, Table 2, Figure 2): Visual explanation (saliency mapping) is the most common form of XAI in medical image analysis, with most saliency-mapping techniques using backpropagation-based approaches.
  > Visual explanation, also called saliency mapping, is the most common form of XAI in medical image

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 6)

### [HIGH] Largest example-based category and the residual textual category have no framework classification in Table 1 (`tkt_8f6162d90728`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3 says each method will be classified with the three framework criteria and that Table 1 overviews the most frequently used techniques, yet Table 1 has no row for Section 3.3.4, Examples from the latent space, or for Section 3.2.4, Other textual explanation techniques. Those two missing categories cover 8 of the 15 papers in Table 4 (53.3%) and 2 of the 30 papers in Table 3, i.e. 10 of the 45 textual and example-based papers (22.2%). A reader therefore cannot look up whether the largest example-based group is built-in or added afterwards, tied to one model type or not, or aimed at a single case or a whole dataset, and cannot reproduce the survey-wide trend statements for that group from the paper's own classification chart.

**Evidence Anchors:**
- **Location:** Section 3 introduction, paragraph before Table 1 (`text`, file `parsed/paper.md`)
> Table 1 provides an overview of the most frequently used techniques,
- **Location:** Section 3 introduction (`text`, file `parsed/paper.md`)
> methods into three types: visual, textual, and example-based; and we will classify each method according
- **Location:** Section 3.3.4 heading (`text`, file `parsed/paper.md`)
> #### 3.3.4. Examples from the latent space
- **Location:** Section 3.2.4 heading (`text`, file `parsed/paper.md`)
> #### 3.2.4. Other textual explanation techniques
- **Location:** Table 1, last example-based row (Prototypes, Section 3.3.3) (`table`, file `parsed/paper.md`)
> | Prototypes | 3.3.3 | C. Chen et al. (2019) | ✓ |  | ✓ |  |  | ✓ |
- **Location:** Table 4, first row (`table`, file `parsed/paper.md`)
> | Brain | Y. Li et al. (2019) | MRI | Examples from the latent space |
- **Location:** Table 3, Chest rows (`table`, file `parsed/paper.md`)
> |  | Shen et al. (2019) | CT | Other textual explanation |

**Math / Logic Trace:**

Table 1 textual rows are only Image captioning (3.2.1), Image captioning with visual explanation (3.2.2) and TCAV (3.2.3); its example-based rows are only Triplet networks (3.3.1), Influence functions (3.3.2) and Prototypes (3.3.3). Table 3 technique counts are Image captioning 12, Image captioning with visual explanation 12, TCAV 4, Other textual explanation 2 (total 30). Table 4 counts are Examples from the latent space 7 plus Examples from the latent space with visual explanation 1, Triplet network 4, Prototypes 2, Influence functions 1 (total 15). Hence latent-space papers are 8/15 = 53.3% of Table 4, larger than any Table 1 example-based row, and papers in categories absent from Table 1 total 8 + 2 = 10 out of 30 + 15 = 45, i.e. 22.2%. The verification script hard-codes exactly these Table 3 and Table 4 technique lists and the six Table 1 textual/example technique names, then prints the three counts above.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3 says each method will be classified with the three framework criteria and that Table 1 overviews the most frequently used techniques, yet Table 1 has no row for Section 3.3.4, Examples from the latent space, or for Section 3.2.4, Other textual explanation techniques. Those two missing categories cover 8 of the 15 papers in Table 4 (53.3%) and 2 of the 30 papers in Table 3, i.e. 10 of the 45 textual and example-based papers (22.2%). A reader therefore cannot look up whether the largest example-based group is built-in or added afterwards, tied to one model type or not, or aimed at a single case or a whole dataset, and cannot reproduce the survey-wide trend statements for that group from the paper's own classification chart.
  - **Anchor (Section 3 introduction, paragraph before Table 1, `text`, `parsed/paper.md`):**
    > Table 1 provides an overview of the most frequently used techniques,
  - **Anchor (Section 3 introduction, `text`, `parsed/paper.md`):**
    > methods into three types: visual, textual, and example-based; and we will classify each method according
  - **Anchor (Section 3.3.4 heading, `text`, `parsed/paper.md`):**
    > #### 3.3.4. Examples from the latent space
  - **Anchor (Section 3.2.4 heading, `text`, `parsed/paper.md`):**
    > #### 3.2.4. Other textual explanation techniques
  - **Anchor (Table 1, last example-based row (Prototypes, Section 3.3.3), `table`, `parsed/paper.md`):**
    > | Prototypes | 3.3.3 | C. Chen et al. (2019) | ✓ |  | ✓ |  |  | ✓ |
  - **Anchor (Table 4, first row, `table`, `parsed/paper.md`):**
    > | Brain | Y. Li et al. (2019) | MRI | Examples from the latent space |
  - **Anchor (Table 3, Chest rows, `table`, `parsed/paper.md`):**
    > |  | Shen et al. (2019) | CT | Other textual explanation |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed from Tables 3 and 4: Table 4 has 7 plain latent-space papers plus 1 latent-space-with-visual paper (8/15 = 53.3%, the largest example-based category), Table 3 has 2 Other textual papers (2/30), for 10/45 = 22.2% combined in categories with no Table 1 row. Table 1's example-based rows end at Prototypes (3.3.3) and its textual rows end at TCAV (3.2.3), despite Section 3 promising to classify each method and calling Table 1 an overview of the most frequently used techniques. The 'most frequently used' / rough-overview reading is not a valid defense: Table 1 does include Influence functions (1 Table 4 paper) and Prototypes (2 papers) while omitting the largest category, and the Discussion, Limitations (which mention latent distributions only to decline a pre-model distinction), footnotes, and Appendix contain no explanation for excluding Sections 3.3.4 or 3.2.4. A reader therefore cannot look up the framework classification for these papers from the paper's own chart.
  - **Anchor (Section 3 introduction, paragraph before Table 1, `text`, `parsed/paper.md`):**
    > Table 1 provides an overview of the most frequently used techniques,
  - **Anchor (Section 3 introduction, `text`, `parsed/paper.md`):**
    > methods into three types: visual, textual, and example-based; and we will classify each method according
  - **Anchor (Section 3.3.4 heading, `text`, `parsed/paper.md`):**
    > #### 3.3.4. Examples from the latent space
  - **Anchor (Section 3.2.4 heading, `text`, `parsed/paper.md`):**
    > #### 3.2.4. Other textual explanation techniques
  - **Anchor (Table 1, last example-based row (Prototypes, Section 3.3.3), `table`, `parsed/paper.md`):**
    > | Prototypes | 3.3.3 | C. Chen et al. (2019) | ✓ |  | ✓ |  |  | ✓ |
  - **Anchor (Table 4, first row, `table`, `parsed/paper.md`):**
    > | Brain | Y. Li et al. (2019) | MRI | Examples from the latent space |
  - **Anchor (Table 3, Chest rows, `table`, `parsed/paper.md`):**
    > |  | Shen et al. (2019) | CT | Other textual explanation |

### [MEDIUM] Main classification chart omits multiple instance learning and integrated gradient (`tkt_729c5c10b5b1`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3 promises to classify each method with the framework in Table 1, and Table 1 is described as an overview of the most frequently used techniques. Yet Table 1 has no row for multiple instance learning (Section 3.1.3), even though Table 2 lists seven papers using it, and no row for the integrated gradient label used for one Table 2 paper. Table 1 does include rarer categories with only one or two Table 2 papers, such as meaningful perturbation (one paper). A reader therefore cannot look up whether those eight papers are post hoc or model-based, or local or global, from the paper's own chart. The paper's broad trends still hold after recounting, so this is a localized completeness error rather than a reversal of the main conclusion.

**Evidence Anchors:**
- **Location:** Section 3 introduction, sentence introducing Table 1 (`text`, file `parsed/paper.md`)
> versus local explanation (Figure 1). Table 1 provides an overview of the most frequently used techniques,
- **Location:** Section 3.1.3 heading (`text`, file `parsed/paper.md`)
> #### 3.1.3. Multiple instance learning-based approaches
- **Location:** Table 2, Brain rows (Saab et al. 2019, multiple instance learning) (`table`, file `parsed/paper.md`)
> |  | Saab et al. (2019) | CT | Multiple instance learning |
- **Location:** Table 2, Breast rows (Papanastasopoulos et al. 2020, integrated gradient) (`table`, file `parsed/paper.md`)
> |  | Papanastasopoulos et al. (2020) | MRI | Integrated gradient |
- **Location:** Table 1, first row after the visual-explanation rows (Textual explanation, Section 3.2) (`table`, file `parsed/paper.md`)
> | Textual explanation | 3.2. |  |  |  |  |  |  |  |

**Math / Logic Trace:**

Table 2 technique counts (178 visual papers): multiple instance learning = Saab 2019, Maicas 2019, Z. Li 2019, Schwab 2020, Araujo 2020, Costa 2019, Shapira 2020 = 7 papers. Integrated gradient = Papanastasopoulos 2020 = 1 paper. Table 1 visual rows cover Sections 3.1.1.1-3.1.1.6 and 3.1.2.1-3.1.2.4, with no 3.1.3 row and no integrated-gradient row. Uncharted papers = 7+1 = 8 of 178 = 4.49%. By comparison Table 2 has only 1 meaningful-perturbation paper and 2 deconvolution papers, both of which do have Table 1 rows, so the omission is not explained by frequency.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3 promises to classify each method with the framework in Table 1, and Table 1 is described as an overview of the most frequently used techniques. Yet Table 1 has no row for multiple instance learning (Section 3.1.3), even though Table 2 lists seven papers using it, and no row for the integrated gradient label used for one Table 2 paper. Table 1 does include rarer categories with only one or two Table 2 papers, such as meaningful perturbation (one paper). A reader therefore cannot look up whether those eight papers are post hoc or model-based, or local or global, from the paper's own chart. The paper's broad trends still hold after recounting, so this is a localized completeness error rather than a reversal of the main conclusion.
  - **Anchor (Section 3 introduction, sentence introducing Table 1, `text`, `parsed/paper.md`):**
    > versus local explanation (Figure 1). Table 1 provides an overview of the most frequently used techniques,
  - **Anchor (Section 3.1.3 heading, `text`, `parsed/paper.md`):**
    > #### 3.1.3. Multiple instance learning-based approaches
  - **Anchor (Table 2, Brain rows (Saab et al. 2019, multiple instance learning), `table`, `parsed/paper.md`):**
    > |  | Saab et al. (2019) | CT | Multiple instance learning |
  - **Anchor (Table 2, Breast rows (Papanastasopoulos et al. 2020, integrated gradient), `table`, `parsed/paper.md`):**
    > |  | Papanastasopoulos et al. (2020) | MRI | Integrated gradient |
  - **Anchor (Table 1, first row after the visual-explanation rows (Textual explanation, Section 3.2), `table`, `parsed/paper.md`):**
    > | Textual explanation | 3.2. |  |  |  |  |  |  |  |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. Section 3 promises to classify each method with the framework, and Table 1 is introduced as an overview of the most frequently used techniques. Recounting the main Table 2 listing in the paper text (178 visual-explanation entries) gives 7 multiple instance learning papers (Saab 2019, Maicas 2019, Z. Li 2019, Schwab 2020, Araujo 2020, Costa 2019, Shapira 2020) and 1 integrated gradient paper (Papanastasopoulos 2020), for 8 uncharted papers (8/178 = 4.49%). Table 1's visual rows cover the backpropagation-based subsections 3.1.1.1-3.1.1.6 and perturbation-based subsections 3.1.2.1-3.1.2.4, then jump to Textual explanation (3.2), with no 3.1.3 multiple instance learning group row and no integrated-gradient row. Section 3.1.3 itself states no model-based/post hoc or global/local classification for multiple instance learning, and integrated gradient is named only as a Table 2 label. A frequency defense fails: Table 1 includes meaningful perturbation (1 Table 2 paper) and deconvolution (2 papers). I checked the Discussion, Limitations, footnotes and Appendix and found no explanation for the omission; the generic limitations caveat about coverage does not supply the missing chart classification. Guided Grad-CAM (introduced in the text as a Grad-CAM variant) and SHAP (covered by the Deep SHAP row) are properly distinguished from these two uncharted labels, so the ticket is not overstated. The effect is minor: adding the 8 papers to neither side at the chart level does not reverse the post hoc/local or backpropagation-dominance trends, which hold by a wide margin on recount (CAM 67 + Grad-CAM 54 alone are 121/178).
  - **Anchor (Section 3 introduction, sentence introducing Table 1, `text`, `parsed/paper.md`):**
    > versus local explanation (Figure 1). Table 1 provides an overview of the most frequently used techniques,
  - **Anchor (Section 3.1.3 heading, `text`, `parsed/paper.md`):**
    > #### 3.1.3. Multiple instance learning-based approaches
  - **Anchor (Table 2, Brain rows (Saab et al. 2019, multiple instance learning), `table`, `parsed/paper.md`):**
    > |  | Saab et al. (2019) | CT | Multiple instance learning |
  - **Anchor (Table 2, Breast rows (Papanastasopoulos et al. 2020, integrated gradient), `table`, `parsed/paper.md`):**
    > |  | Papanastasopoulos et al. (2020) | MRI | Integrated gradient |
  - **Anchor (Table 1, first row after the visual-explanation rows (Textual explanation, Section 3.2), `table`, `parsed/paper.md`):**
    > | Textual explanation | 3.2. |  |  |  |  |  |  |  |

### [MEDIUM] Two medical meaningful-perturbation papers discussed in Section 3.1.2.3 are absent from Table 2 (`tkt_99d26c288a66`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.1.2.3 discusses two medical imaging papers that replace unhealthy regions with healthy-looking tissue to pinpoint pathology: Uzunova et al. (2019), tested on eye OCT and brain MRI, and Lenis et al. (2020), tested on breast mammography and chest X-rays using heatmaps derived from saliency maps. Neither paper appears in Table 2, which the text introduces as the overview of papers using saliency maps. Table 2's meaningful-perturbation row therefore lists only Akselrod-Ballin et al. (2019), understating that subcategory by two of the three medical papers the section itself describes. Adding the two papers raises the perturbation-based count from 10 to 12 and does not overturn the finding that backpropagation-based labels dominate, so the effect is localized.

**Evidence Anchors:**
- **Location:** Section 3.1.2.3, Uzunova et al. discussion opening (`text`, file `parsed/paper.md`)
> Uzunova et al. (2019) stated that the perturbations proposed by Fong and Vedaldi (2017) were not suited
- **Location:** Section 3.1.2.3, Uzunova et al. medical imaging examples (eye OCT) (`text`, file `parsed/paper.md`)
> pinpoint pathological regions in diverse imaging studies as optical coherence tomography images of the
- **Location:** Section 3.1.2.3, Lenis et al. discussion opening (`text`, file `parsed/paper.md`)
> Lenis et al. (2020) used similar reasoning as Uzunova et al. (2019), and used inpainting to replace
- **Location:** Section 3.1.2.3, Lenis et al. saliency-map heatmaps (`text`, file `parsed/paper.md`)
> derived from the saliency maps and the ground truth labels at pixel level.
- **Location:** Section 3.1 introduction, sentence pointing to Table 2 (`text`, file `parsed/paper.md`)
> using saliency maps in medical imaging is shown in Table 2.
- **Location:** Table 2, Breast rows (only meaningful-perturbation entry) (`table`, file `parsed/paper.md`)
> | Breast | Akselrod-Ballin et al. (2019) | X-ray | Meaningful perturbation |

**Math / Logic Trace:**

Medical meaningful-perturbation papers described in Section 3.1.2.3 and listed in Table 2: Akselrod-Ballin et al. (2019) is listed; Uzunova et al. (2019) and Lenis et al. (2020) are described as medical applications in the text but have no Table 2 row. Discussed = 3, listed = 1, missing = 2, i.e. 66.67% of the discussed subcategory. Table 2 perturbation-based total as printed = occlusion 4 + prediction difference 3 + LIME 2 + meaningful perturbation 1 = 10; corrected = 12. The backpropagation-based majority is unaffected in direction.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.1.2.3 discusses two medical imaging papers that replace unhealthy regions with healthy-looking tissue to pinpoint pathology: Uzunova et al. (2019), tested on eye OCT and brain MRI, and Lenis et al. (2020), tested on breast mammography and chest X-rays using heatmaps derived from saliency maps. Neither paper appears in Table 2, which the text introduces as the overview of papers using saliency maps. Table 2's meaningful-perturbation row therefore lists only Akselrod-Ballin et al. (2019), understating that subcategory by two of the three medical papers the section itself describes. Adding the two papers raises the perturbation-based count from 10 to 12 and does not overturn the finding that backpropagation-based labels dominate, so the effect is localized.
  - **Anchor (Section 3.1.2.3, Uzunova et al. discussion opening, `text`, `parsed/paper.md`):**
    > Uzunova et al. (2019) stated that the perturbations proposed by Fong and Vedaldi (2017) were not suited
  - **Anchor (Section 3.1.2.3, Uzunova et al. medical imaging examples (eye OCT), `text`, `parsed/paper.md`):**
    > pinpoint pathological regions in diverse imaging studies as optical coherence tomography images of the
  - **Anchor (Section 3.1.2.3, Lenis et al. discussion opening, `text`, `parsed/paper.md`):**
    > Lenis et al. (2020) used similar reasoning as Uzunova et al. (2019), and used inpainting to replace
  - **Anchor (Section 3.1.2.3, Lenis et al. saliency-map heatmaps, `text`, `parsed/paper.md`):**
    > derived from the saliency maps and the ground truth labels at pixel level.
  - **Anchor (Section 3.1 introduction, sentence pointing to Table 2, `text`, `parsed/paper.md`):**
    > using saliency maps in medical imaging is shown in Table 2.
  - **Anchor (Table 2, Breast rows (only meaningful-perturbation entry), `table`, `parsed/paper.md`):**
    > | Breast | Akselrod-Ballin et al. (2019) | X-ray | Meaningful perturbation |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. Section 3.1.2.3 describes Uzunova et al. (2019) replacing pathological regions with healthy-tissue equivalents (tested on eye OCT and brain MRI) and Lenis et al. (2020) using inpainting for breast mammography masses and chest X-ray tuberculosis, with heatmaps derived from saliency maps. A full-text search shows both names occur only in that section and in the reference list; neither appears in the 178-entry main Table 2 listing nor in the appendix Table 2 rows, whose only meaningful-perturbation entry is Akselrod-Ballin et al. (2019). Table 2 is introduced as the overview of papers using saliency maps, so these two text-discussed medical saliency papers belong in it under meaningful perturbation. The generic Limitations statement that the authors tried to be comprehensive but cannot guarantee covering all work does not defend this case, because both papers were in fact covered in the text and references; the Appendix inclusion rules (peer-reviewed, up to October 2020, duplicate-publication rule) also do not exclude a 2019 and a 2020 paper. Arithmetic checks out: perturbation-based labels as printed are occlusion 4 + prediction difference 3 + LIME 2 + meaningful perturbation 1 = 10, rising to 12 after adding the two missing papers (2 of the 3 medical meaningful-perturbation papers known to the authors, 66.67% of that subcategory). The correction does not overturn backpropagation dominance (CAM + Grad-CAM alone = 121/178), so the reviewer's minor, localized assessment is correct.
  - **Anchor (Section 3.1.2.3, Uzunova et al. discussion opening, `text`, `parsed/paper.md`):**
    > Uzunova et al. (2019) stated that the perturbations proposed by Fong and Vedaldi (2017) were not suited
  - **Anchor (Section 3.1.2.3, Uzunova et al. medical imaging examples (eye OCT), `text`, `parsed/paper.md`):**
    > pinpoint pathological regions in diverse imaging studies as optical coherence tomography images of the
  - **Anchor (Section 3.1.2.3, Lenis et al. discussion opening, `text`, `parsed/paper.md`):**
    > Lenis et al. (2020) used similar reasoning as Uzunova et al. (2019), and used inpainting to replace
  - **Anchor (Section 3.1.2.3, Lenis et al. saliency-map heatmaps, `text`, `parsed/paper.md`):**
    > derived from the saliency maps and the ground truth labels at pixel level.
  - **Anchor (Section 3.1 introduction, sentence pointing to Table 2, `text`, `parsed/paper.md`):**
    > using saliency maps in medical imaging is shown in Table 2.
  - **Anchor (Table 2, Breast rows (only meaningful-perturbation entry), `table`, `parsed/paper.md`):**
    > | Breast | Akselrod-Ballin et al. (2019) | X-ray | Meaningful perturbation |

### [LOW] Influence functions are marked global-only in Table 1 despite the per-decision definition in Section 3.3.2 (`tkt_879cf4c6fc03`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 1 ticks only the Global column for influence functions. But Section 2.3.2 defines a local explanation as an explanation of a single input or single output, and Section 3.3.2 introduces influence functions as a way to explain which training inputs a model based its decision on for a given input - exactly a single-decision, local use. The Wang et al. (2019) application described next aggregates those links across cases, which is a global use of the same method. Table 1 already handles this kind of spanning by ticking both Global and Local for TCAV and for triplet networks, so influence functions should likewise be shown as spanning both scopes rather than as global-only. This affects only 1 of the 15 Table 4 papers, so it does not overturn the survey-wide trend, but the scope coding in Table 1 is internally inconsistent.

**Evidence Anchors:**
- **Location:** Table 1, Influence functions row (Global ticked, Local blank) (`table`, file `parsed/paper.md`)
> | Influence functions | 3.3.2. | Wei Koh and Liang (2017) |  | ✓ |  | ✓ | ✓ |  |
- **Location:** Section 2.3.2, first sentence (`text`, file `parsed/paper.md`)
> Local explanation provides explanation of a single input.
- **Location:** Section 3.3.2, first paragraph (`text`, file `parsed/paper.md`)
> set the model based its decision. They did so by investigating what would happen in case an input from
- **Location:** Table 1, Triplet networks row (both Global and Local ticked) (`table`, file `parsed/paper.md`)
> | Triplet networks | 3.3.1. | Hoffer and Ailon (2015) | ✓ |  | ✓ |  | ✓ | ✓ |

**Math / Logic Trace:**

Premise 1 (Section 2.3.2): local = explanation of a single input / single output; global = whole model / dataset level. Premise 2 (Section 3.3.2, paragraph 1): influence functions explain which training inputs a model based its decision on, assessed per decision. Conclusion: the generic method as defined meets the paper's own local criterion. Premise 3 (Section 3.3.2, Wang et al. paragraph): aggregating associations such as class 'benign cyst' most often linked to 'thin-walled mass' is the described global use. Table 1 marks TCAV and Triplet networks in both scope columns, showing the authors' convention for techniques spanning both scopes, but marks Influence functions in Global only. The script hard-codes the Table 1 scope marks for the five Section 3.2-3.3 techniques and prints that exactly two of them (TCAV, Triplet networks) are marked both, while Influence functions is marked global only.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 1 ticks only the Global column for influence functions. But Section 2.3.2 defines a local explanation as an explanation of a single input or single output, and Section 3.3.2 introduces influence functions as a way to explain which training inputs a model based its decision on for a given input - exactly a single-decision, local use. The Wang et al. (2019) application described next aggregates those links across cases, which is a global use of the same method. Table 1 already handles this kind of spanning by ticking both Global and Local for TCAV and for triplet networks, so influence functions should likewise be shown as spanning both scopes rather than as global-only. This affects only 1 of the 15 Table 4 papers, so it does not overturn the survey-wide trend, but the scope coding in Table 1 is internally inconsistent.
  - **Anchor (Table 1, Influence functions row (Global ticked, Local blank), `table`, `parsed/paper.md`):**
    > | Influence functions | 3.3.2. | Wei Koh and Liang (2017) |  | ✓ |  | ✓ | ✓ |  |
  - **Anchor (Section 2.3.2, first sentence, `text`, `parsed/paper.md`):**
    > Local explanation provides explanation of a single input.
  - **Anchor (Section 3.3.2, first paragraph, `text`, `parsed/paper.md`):**
    > set the model based its decision. They did so by investigating what would happen in case an input from
  - **Anchor (Table 1, Triplet networks row (both Global and Local ticked), `table`, `parsed/paper.md`):**
    > | Triplet networks | 3.3.1. | Hoffer and Ailon (2015) | ✓ |  | ✓ |  | ✓ | ✓ |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Checked the strongest defense: the Wang et al. (2019) surveyed application is explicitly called a global explanation in Section 3.3.2, so a global tick is correct for that aggregate use. That defense does not refute the ticket, because the generic method as defined in the same section's first paragraph explains, for a model's decision on an input, which training inputs it was based on - meeting Section 2.3.2's own definition of local (explanation of a single input). Table 1 cites the founding Wei Koh and Liang (2017) technique, not only Wang's application, and the authors elsewhere mark spanning techniques in both scope columns (TCAV and Triplet networks, and Deep SHAP with a footnote), with no footnote restricting the Influence functions row to Wang's aggregate use. The global-only coding is therefore internally inconsistent, though minor because it concerns 1 of the 15 Table 4 papers.
  - **Anchor (Table 1, Influence functions row (Global ticked, Local blank), `table`, `parsed/paper.md`):**
    > | Influence functions | 3.3.2. | Wei Koh and Liang (2017) |  | ✓ |  | ✓ | ✓ |  |
  - **Anchor (Section 2.3.2, first sentence, `text`, `parsed/paper.md`):**
    > Local explanation provides explanation of a single input.
  - **Anchor (Section 3.3.2, first paragraph, `text`, `parsed/paper.md`):**
    > Wei Koh and Liang (2017) proposed to use influence functions to explain on which inputs from a training
  - **Anchor (Section 3.3.2, Wang et al. (2019) paragraph, `text`, `parsed/paper.md`):**
    > This global explanation provided
  - **Anchor (Table 1, Triplet networks row (both Global and Local ticked), `table`, `parsed/paper.md`):**
    > | Triplet networks | 3.3.1. | Hoffer and Ailon (2015) | ✓ |  | ✓ |  | ✓ | ✓ |

### [LOW] Hybrid example-plus-visual papers in Section 3.3 are not labelled consistently in Table 4 (`tkt_e36f4cec9582`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the text, Codella et al. (2018) combine a triplet network with activation maps, described in the paper as a visual explanation, and Silva et al. (2020) are said to have combined example-based explanation with saliency mapping. In Table 4, however, Codella et al. appear only as Triplet network and Silva et al. (2020) only as Examples from the latent space, with no visual marker. Table 4 itself does use an explicit with-visual-explanation suffix for P. Yang et al. (2020), and Table 3 likewise has a whole Image captioning with visual explanation category. So combined example-plus-visual approaches are recognised in some rows and hidden in others, which means a reader counting combined approaches from Table 4 will miss at least these two papers. The total paper counts are unaffected; only the hybrid labelling is inconsistent.

**Evidence Anchors:**
- **Location:** Section 3.3.4, Silva et al. (2020) paragraph (`text`, file `parsed/paper.md`)
> In later work, Silva et al. (2020) combined example-based explanation with saliency mapping. First, they
- **Location:** Section 3.3.1, Codella et al. (2018) paragraph (`text`, file `parsed/paper.md`)
> provided query activation maps and search result activation maps. In other words, a visual explanation
- **Location:** Table 4, Codella et al. (2018) row (`table`, file `parsed/paper.md`)
> | Skin | Codella et al. (2018) | Dermatoscopy | Triplet network |
- **Location:** Table 4, Silva et al. (2020) row (`table`, file `parsed/paper.md`)
> |  | Silva et al. (2020) | X-ray | Examples from the latent space |
- **Location:** Table 4, P. Yang et al. (2020) row (`table`, file `parsed/paper.md`)
> |  | P. Yang et al. (2020) | Histology | Examples from the latent space with visual explanation |

**Math / Logic Trace:**

Section 3.3.1 states Codella et al. provide activation maps and calls this a visual explanation; Section 3.3.4 states Silva et al. (2020) combined example-based explanation with saliency mapping. Table 4 labels those two papers only 'Triplet network' and 'Examples from the latent space' respectively (neither label contains 'visual'), while its P. Yang et al. (2020) label is 'Examples from the latent space with visual explanation'. Count check: 2 text-described hybrid papers lack a visual label in Table 4, versus 1 Table 4 row carrying an explicit visual suffix. The script hard-codes those three Table 4 labels and the two text descriptions and prints both counts.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the text, Codella et al. (2018) combine a triplet network with activation maps, described in the paper as a visual explanation, and Silva et al. (2020) are said to have combined example-based explanation with saliency mapping. In Table 4, however, Codella et al. appear only as Triplet network and Silva et al. (2020) only as Examples from the latent space, with no visual marker. Table 4 itself does use an explicit with-visual-explanation suffix for P. Yang et al. (2020), and Table 3 likewise has a whole Image captioning with visual explanation category. So combined example-plus-visual approaches are recognised in some rows and hidden in others, which means a reader counting combined approaches from Table 4 will miss at least these two papers. The total paper counts are unaffected; only the hybrid labelling is inconsistent.
  - **Anchor (Section 3.3.4, Silva et al. (2020) paragraph, `text`, `parsed/paper.md`):**
    > In later work, Silva et al. (2020) combined example-based explanation with saliency mapping. First, they
  - **Anchor (Section 3.3.1, Codella et al. (2018) paragraph, `text`, `parsed/paper.md`):**
    > provided query activation maps and search result activation maps. In other words, a visual explanation
  - **Anchor (Table 4, Codella et al. (2018) row, `table`, `parsed/paper.md`):**
    > | Skin | Codella et al. (2018) | Dermatoscopy | Triplet network |
  - **Anchor (Table 4, Silva et al. (2020) row, `table`, `parsed/paper.md`):**
    > |  | Silva et al. (2020) | X-ray | Examples from the latent space |
  - **Anchor (Table 4, P. Yang et al. (2020) row, `table`, `parsed/paper.md`):**
    > |  | P. Yang et al. (2020) | Histology | Examples from the latent space with visual explanation |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Checked the 'main technique' caption defense for Table 4. It does not explain the inconsistency: the text explicitly calls Codella et al.'s activation maps a visual explanation and states that Silva et al. (2020) combined example-based explanation with saliency mapping (which Section 3.1 equates with visual explanation), yet Table 4 labels both without any visual marker, while P. Yang et al. (2020) receives an explicit 'with visual explanation' suffix in the same column. No footnote or caption note distinguishes a main-versus-auxiliary threshold that would justify treating Yang's visual component as part of the label but not Codella's or Silva's. A reader counting combined example-plus-visual approaches from Table 4 would miss at least these two papers; total paper counts are unaffected, so this is a minor labelling inconsistency.
  - **Anchor (Section 3.3.4, Silva et al. (2020) paragraph, `text`, `parsed/paper.md`):**
    > In later work, Silva et al. (2020) combined example-based explanation with saliency mapping. First, they
  - **Anchor (Section 3.1, first paragraph, `text`, `parsed/paper.md`):**
    > Visual explanation, also called saliency mapping, is the most common form of XAI in medical image
  - **Anchor (Section 3.3.1, Codella et al. (2018) paragraph, `text`, `parsed/paper.md`):**
    > provided query activation maps and search result activation maps. In other words, a visual explanation
  - **Anchor (Table 4, Codella et al. (2018) row, `table`, `parsed/paper.md`):**
    > | Skin | Codella et al. (2018) | Dermatoscopy | Triplet network |
  - **Anchor (Table 4, Silva et al. (2020) row, `table`, `parsed/paper.md`):**
    > |  | Silva et al. (2020) | X-ray | Examples from the latent space |
  - **Anchor (Table 4, P. Yang et al. (2020) row, `table`, `parsed/paper.md`):**
    > |  | P. Yang et al. (2020) | Histology | Examples from the latent space with visual explanation |

### [LOW] Same brain MRI paper label appears twice in Table 2 with two different techniques (`tkt_68ea0d97fcde`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 2 lists 'H. Xu et al. (2019)', brain, MRI twice in consecutive rows, once as trainable attention and once as LRP, with no distinguishing suffix such as 2019a or 2019b (suffixes the paper uses elsewhere for same-author same-year papers). The reference list contains a single Xu, H. et al. (2019) entry. This also conflicts with Table 2's own caption rule that, when several visual techniques were applied, only the most recent technique based on Table 1 was noted, which implies one row per paper. As printed, the three tables contain 178 + 30 + 15 = 223 entries, matching the stated total only if the repeated row is counted as a separate paper; counting the Xu paper once gives 222. Removing one row does not change the visual-majority finding.

**Evidence Anchors:**
- **Location:** Table 2, Brain rows (first H. Xu et al. 2019 row) (`table`, file `parsed/paper.md`)
> |  | H. Xu et al. (2019) | MRI | Trainable attention |
- **Location:** Table 2, Brain rows (second H. Xu et al. 2019 row) (`table`, file `parsed/paper.md`)
> |  | H. Xu et al. (2019) | MRI | LRP |
- **Location:** Table 2 caption, rule for papers using multiple techniques (`text`, file `parsed/paper.md`)
> multiple visual explanation techniques have been applied, the most recent technique based on Table 1
- **Location:** Reference list entry for Xu, H. et al. (2019) (`text`, file `parsed/paper.md`)
> Xu, H., Dong, M., Lee, M.-H., O’Hara, N., Asano, E., Jeong, J.-W., 2019. Objective Detection of Eloquent
- **Location:** Section 4 opening, stated total of discussed papers (`text`, file `parsed/paper.md`)
> We have discussed 223 papers on eXplainable Artificial Intelligence (XAI) for deep learning in medical

**Math / Logic Trace:**

Table 2 has 178 entries, Table 3 has 30 and Table 4 has 15: 178+30+15 = 223, the stated total. The two Xu rows share author label, year, anatomical location (Brain) and modality (MRI) and differ only in technique label, with no 2019a/2019b suffix and one bibliography entry. Counting that paper once reduces the entry total by 1 to 222. The three bare 'Wang et al. (2020)' rows were checked separately and are not counted here, because the reference list shows three distinct Wang 2020 papers (J. Wang, L. Wang and R. Wang).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 2 lists 'H. Xu et al. (2019)', brain, MRI twice in consecutive rows, once as trainable attention and once as LRP, with no distinguishing suffix such as 2019a or 2019b (suffixes the paper uses elsewhere for same-author same-year papers). The reference list contains a single Xu, H. et al. (2019) entry. This also conflicts with Table 2's own caption rule that, when several visual techniques were applied, only the most recent technique based on Table 1 was noted, which implies one row per paper. As printed, the three tables contain 178 + 30 + 15 = 223 entries, matching the stated total only if the repeated row is counted as a separate paper; counting the Xu paper once gives 222. Removing one row does not change the visual-majority finding.
  - **Anchor (Table 2, Brain rows (first H. Xu et al. 2019 row), `table`, `parsed/paper.md`):**
    > |  | H. Xu et al. (2019) | MRI | Trainable attention |
  - **Anchor (Table 2, Brain rows (second H. Xu et al. 2019 row), `table`, `parsed/paper.md`):**
    > |  | H. Xu et al. (2019) | MRI | LRP |
  - **Anchor (Table 2 caption, rule for papers using multiple techniques, `text`, `parsed/paper.md`):**
    > multiple visual explanation techniques have been applied, the most recent technique based on Table 1
  - **Anchor (Reference list entry for Xu, H. et al. (2019), `text`, `parsed/paper.md`):**
    > Xu, H., Dong, M., Lee, M.-H., O’Hara, N., Asano, E., Jeong, J.-W., 2019. Objective Detection of Eloquent
  - **Anchor (Section 4 opening, stated total of discussed papers, `text`, `parsed/paper.md`):**
    > We have discussed 223 papers on eXplainable Artificial Intelligence (XAI) for deep learning in medical
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. Table 2 contains two consecutive, otherwise identical rows for H. Xu et al. (2019), Brain, MRI, once labelled Trainable attention and once LRP, with no 2019a/2019b suffix of the kind the paper uses elsewhere for same-author same-year papers (e.g. Dubost et al. 2019a vs 2019b). The reference list contains a single Xu, H. et al. (2019) entry, and the Appendix duplicate-publication rule (choose the journal or most recent conference version) supports one entry for one paper. This directly conflicts with Table 2's own caption rule that when multiple visual techniques were applied only the most recent technique based on Table 1 was noted, which implies one row per paper. Entry arithmetic confirms the impact: main-text label counts give Table 2 = 178 entries, Table 3 = 30 and Table 4 = 15, totalling 223 only if the repeated Xu row is counted as a separate paper; counting Xu once gives 222 against the stated total of 223 discussed papers. I checked the three bare Wang et al. (2020) rows separately and agree with the reviewer that they correspond to three distinct Wang 2020 references (J. Wang, L. Wang, R. Wang), so they are not part of this flaw. No defense appears in the Discussion, Limitations, footnotes or Appendix. Removing one duplicate row does not change the visual-majority finding, so the minor rating is correct.
  - **Anchor (Table 2, Brain rows (first H. Xu et al. 2019 row), `table`, `parsed/paper.md`):**
    > |  | H. Xu et al. (2019) | MRI | Trainable attention |
  - **Anchor (Table 2, Brain rows (second H. Xu et al. 2019 row), `table`, `parsed/paper.md`):**
    > |  | H. Xu et al. (2019) | MRI | LRP |
  - **Anchor (Table 2 caption, rule for papers using multiple techniques, `text`, `parsed/paper.md`):**
    > multiple visual explanation techniques have been applied, the most recent technique based on Table 1
  - **Anchor (Reference list entry for Xu, H. et al. (2019), `text`, `parsed/paper.md`):**
    > Xu, H., Dong, M., Lee, M.-H., O’Hara, N., Asano, E., Jeong, J.-W., 2019. Objective Detection of Eloquent
  - **Anchor (Section 4 opening, stated total of discussed papers, `text`, `parsed/paper.md`):**
    > We have discussed 223 papers on eXplainable Artificial Intelligence (XAI) for deep learning in medical
  - **Anchor (Table 2, Brain rows (Dubost et al. 2019b, showing the paper's a/b suffix convention), `table`, `parsed/paper.md`):**
    > |  | Dubost et al. (2019b) | MRI | Guided backpropagation |


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (3)

### [HIGH] Discussion 'most papers' chest/brain and X-ray/MRI claim is below a majority in Figure 3 and Tables 2-4 (`tkt_2c177741c408`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 4 says most papers focus on chest or brain and on X-ray or MRI, citing Figure 3. The paper's own counts do not reach a majority: Figure 3 and Tables 2-4 give 50 chest papers and 43 brain papers, together 93 of 223 (41.7%), and 51 X-ray papers and 48 MRI papers, together 99 of 223 (44.4%). Only 64 papers (28.7%) are in both a chest/brain location and an X-ray/MRI modality. Chest, brain, X-ray and MRI are the largest single categories, but the combined groups are minorities, so the wording overstates how concentrated the surveyed work is.

**Evidence Anchors:**
- **Location:** Section 4, Discussion, Overview paragraph citing Figure 3 (`text`, file `parsed/paper.md`)
> most papers focus on chest or brain and on X-ray or MRI (Figure 3). This is comparable to what Litjens et
- **Location:** Section 4, Discussion, opening sentence — 223 stated total (`text`, file `parsed/paper.md`)
> We have discussed 223 papers on eXplainable Artificial Intelligence (XAI) for deep learning in medical
- **Location:** Figure 3 caption (`text`, file `parsed/paper.md`)
> Figure 3: Papers included in this survey, categorized by modality (left) and anatomical location (right). Papers

**Math / Logic Trace:**

Figure 3 bar totals and the Tables 2-4 row recount agree: anatomy Chest 50 + Brain 43 = 93; 93/223 = 41.7%, below the majority threshold of more than 111.5 papers. Modality X-ray 51 + MRI 48 = 99; 99/223 = 44.4%, also below a majority. Counting rows that are both in the chest/brain pair and the X-ray/MRI pair gives 64/223 = 28.7%. In the same Discussion paragraph 'majority' and 'most' are used for the post hoc and local trends, so 'most papers' here naturally reads as a majority claim; on the paper's own numbers that majority claim fails under either the separate-pair or the joint reading, even though each named category is the largest in its panel.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 4 says most papers focus on chest or brain and on X-ray or MRI, citing Figure 3. The paper's own counts do not reach a majority: Figure 3 and Tables 2-4 give 50 chest papers and 43 brain papers, together 93 of 223 (41.7%), and 51 X-ray papers and 48 MRI papers, together 99 of 223 (44.4%). Only 64 papers (28.7%) are in both a chest/brain location and an X-ray/MRI modality. Chest, brain, X-ray and MRI are the largest single categories, but the combined groups are minorities, so the wording overstates how concentrated the surveyed work is.
  - **Anchor (Section 4, Discussion, Overview paragraph citing Figure 3, `text`, `parsed/paper.md`):**
    > most papers focus on chest or brain and on X-ray or MRI (Figure 3). This is comparable to what Litjens et
  - **Anchor (Section 4, Discussion, opening sentence — 223 stated total, `text`, `parsed/paper.md`):**
    > We have discussed 223 papers on eXplainable Artificial Intelligence (XAI) for deep learning in medical
  - **Anchor (Figure 3 caption, `text`, `parsed/paper.md`):**
    > Figure 3: Papers included in this survey, categorized by modality (left) and anatomical location (right). Papers

### [HIGH] Table 1 omits Sections 3.1.3, 3.2.4 and 3.3.4 despite the promise to classify each method (`tkt_c058d0d38ff1`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3 promises to classify each method with the three framework criteria, and Table 1 is described as an overview of the most frequently used techniques. Yet Table 1 has no row for multiple instance learning (Section 3.1.3, 7 papers in Table 2), for examples from the latent space (Section 3.3.4, 8 papers in Table 4, more than half of the example-based papers), or for other textual explanation (Section 3.2.4, 2 papers in Table 3). That leaves 17 of 223 papers (7.6%) with no built-in/after-training, model-specific/model-agnostic or global/local coding in the paper's own chart, even though Table 1 does include meaningful perturbation (1 paper in Table 2) and influence functions (1 paper in Table 4). The broad post hoc and local trends still hold on recount, so this does not reverse the main trend, but the framework table is incomplete for whole discussed groups.

**Evidence Anchors:**
- **Location:** Section 3 introduction, classification promise (`text`, file `parsed/paper.md`)
> methods into three types: visual, textual, and example-based; and we will classify each method according
- **Location:** Section 3 introduction, sentence introducing Table 1 (`text`, file `parsed/paper.md`)
> versus local explanation (Figure 1). Table 1 provides an overview of the most frequently used techniques,
- **Location:** Section 3.1.3 heading (`text`, file `parsed/paper.md`)
> #### 3.1.3. Multiple instance learning-based approaches
- **Location:** Section 3.3.4 heading (`text`, file `parsed/paper.md`)
> #### 3.3.4. Examples from the latent space
- **Location:** Section 3.2.4 heading (`text`, file `parsed/paper.md`)
> #### 3.2.4. Other textual explanation techniques
- **Location:** Table 1, row immediately after the visual-explanation rows (no Section 3.1.3 row in between) (`table`, file `parsed/paper.md`)
> | Textual explanation | 3.2. |  |  |  |  |  |  |  |
- **Location:** Table 2, Brain rows (multiple instance learning example) (`table`, file `parsed/paper.md`)
> |  | Saab et al. (2019) | CT | Multiple instance learning |
- **Location:** Table 4, first row (latent-space example) (`table`, file `parsed/paper.md`)
> | Brain | Y. Li et al. (2019) | MRI | Examples from the latent space |

**Math / Logic Trace:**

Table 2 technique recount: multiple instance learning = 7 papers (Saab 2019, Maicas 2019, Z. Li 2019, Schwab 2020, Araujo 2020, Costa 2019, Shapira 2020). Table 4 recount: examples from the latent space = 7 plain labels + 1 'with visual explanation' = 8 of 15 example-based papers (53.3%). Table 3 recount: other textual explanation = 2 (Shen 2019, K. Yan 2019). Table 1 visual rows stop at perturbation-based Sections 3.1.2.1-3.1.2.4 before Textual explanation 3.2, its textual rows are only 3.2.1-3.2.3, and its example-based rows are only 3.3.1-3.3.3. Omitted-category papers therefore total 7+8+2 = 17, i.e. 17/223 = 7.6%. Frequency does not explain the omissions: Table 1 includes meaningful perturbation (1 Table 2 paper) and influence functions (1 Table 4 paper), both fewer than the omitted groups.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3 promises to classify each method with the three framework criteria, and Table 1 is described as an overview of the most frequently used techniques. Yet Table 1 has no row for multiple instance learning (Section 3.1.3, 7 papers in Table 2), for examples from the latent space (Section 3.3.4, 8 papers in Table 4, more than half of the example-based papers), or for other textual explanation (Section 3.2.4, 2 papers in Table 3). That leaves 17 of 223 papers (7.6%) with no built-in/after-training, model-specific/model-agnostic or global/local coding in the paper's own chart, even though Table 1 does include meaningful perturbation (1 paper in Table 2) and influence functions (1 paper in Table 4). The broad post hoc and local trends still hold on recount, so this does not reverse the main trend, but the framework table is incomplete for whole discussed groups.
  - **Anchor (Section 3 introduction, classification promise, `text`, `parsed/paper.md`):**
    > methods into three types: visual, textual, and example-based; and we will classify each method according
  - **Anchor (Section 3 introduction, sentence introducing Table 1, `text`, `parsed/paper.md`):**
    > versus local explanation (Figure 1). Table 1 provides an overview of the most frequently used techniques,
  - **Anchor (Section 3.1.3 heading, `text`, `parsed/paper.md`):**
    > #### 3.1.3. Multiple instance learning-based approaches
  - **Anchor (Section 3.3.4 heading, `text`, `parsed/paper.md`):**
    > #### 3.3.4. Examples from the latent space
  - **Anchor (Section 3.2.4 heading, `text`, `parsed/paper.md`):**
    > #### 3.2.4. Other textual explanation techniques
  - **Anchor (Table 1, row immediately after the visual-explanation rows (no Section 3.1.3 row in between), `table`, `parsed/paper.md`):**
    > | Textual explanation | 3.2. |  |  |  |  |  |  |  |
  - **Anchor (Table 2, Brain rows (multiple instance learning example), `table`, `parsed/paper.md`):**
    > |  | Saab et al. (2019) | CT | Multiple instance learning |
  - **Anchor (Table 4, first row (latent-space example), `table`, `parsed/paper.md`):**
    > | Brain | Y. Li et al. (2019) | MRI | Examples from the latent space |

### [LOW] Table 2 lists H. Xu et al. (2019) twice with no distinguishing suffix and one reference entry (`tkt_31f15002af3c`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 2 lists 'H. Xu et al. (2019)', brain, MRI twice in consecutive rows, once as trainable attention and once as LRP, with no 2019a/2019b suffix of the kind the paper uses elsewhere for same-author same-year papers. The reference list contains a single Xu, H. et al. (2019) entry. This also sits uneasily with Table 2's caption rule that when multiple visual techniques were applied only the most recent technique was noted, which implies one row per paper. Either the same paper was entered twice, making the unique-paper total 222 rather than the stated 223, or a second distinct paper is missing its suffix and reference; either way the listing is inconsistent, although one row does not change the survey trends.

**Evidence Anchors:**
- **Location:** Table 2, Brain rows (first H. Xu et al. 2019 row) (`table`, file `parsed/paper.md`)
> |  | H. Xu et al. (2019) | MRI | Trainable attention |
- **Location:** Table 2, Brain rows (second H. Xu et al. 2019 row) (`table`, file `parsed/paper.md`)
> |  | H. Xu et al. (2019) | MRI | LRP |
- **Location:** Table 2 caption, rule for papers using multiple techniques (`text`, file `parsed/paper.md`)
> multiple visual explanation techniques have been applied, the most recent technique based on Table 1
- **Location:** Reference list, single Xu, H. et al. (2019) entry (`text`, file `parsed/paper.md`)
> Xu, H., Dong, M., Lee, M.-H., O’Hara, N., Asano, E., Jeong, J.-W., 2019. Objective Detection of Eloquent
- **Location:** Section 4, Discussion, stated total of discussed papers (`text`, file `parsed/paper.md`)
> We have discussed 223 papers on eXplainable Artificial Intelligence (XAI) for deep learning in medical

**Math / Logic Trace:**

As printed, Tables 2-4 contain 178 + 30 + 15 = 223 entries, matching the stated total only if both Xu rows are counted as separate papers. The two rows share author label, year, anatomical location (Brain) and modality (MRI) and differ only in technique label, there is no 2019a/2019b suffix, and the bibliography has one Xu, H. et al. (2019) entry. Counting that label once gives 222 papers. The three bare 'Wang et al. (2020)' rows were checked separately and are not counted here because the reference list shows three distinct Wang 2020 papers with different modalities.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 2 lists 'H. Xu et al. (2019)', brain, MRI twice in consecutive rows, once as trainable attention and once as LRP, with no 2019a/2019b suffix of the kind the paper uses elsewhere for same-author same-year papers. The reference list contains a single Xu, H. et al. (2019) entry. This also sits uneasily with Table 2's caption rule that when multiple visual techniques were applied only the most recent technique was noted, which implies one row per paper. Either the same paper was entered twice, making the unique-paper total 222 rather than the stated 223, or a second distinct paper is missing its suffix and reference; either way the listing is inconsistent, although one row does not change the survey trends.
  - **Anchor (Table 2, Brain rows (first H. Xu et al. 2019 row), `table`, `parsed/paper.md`):**
    > |  | H. Xu et al. (2019) | MRI | Trainable attention |
  - **Anchor (Table 2, Brain rows (second H. Xu et al. 2019 row), `table`, `parsed/paper.md`):**
    > |  | H. Xu et al. (2019) | MRI | LRP |
  - **Anchor (Table 2 caption, rule for papers using multiple techniques, `text`, `parsed/paper.md`):**
    > multiple visual explanation techniques have been applied, the most recent technique based on Table 1
  - **Anchor (Reference list, single Xu, H. et al. (2019) entry, `text`, `parsed/paper.md`):**
    > Xu, H., Dong, M., Lee, M.-H., O’Hara, N., Asano, E., Jeong, J.-W., 2019. Objective Detection of Eloquent
  - **Anchor (Section 4, Discussion, stated total of discussed papers, `text`, `parsed/paper.md`):**
    > We have discussed 223 papers on eXplainable Artificial Intelligence (XAI) for deep learning in medical


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
