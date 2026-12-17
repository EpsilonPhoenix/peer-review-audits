# Audit Report: Explainable Artificial Intelligence (XAI): What we know and what is left to attain Trustworthy Artificial Intelligence

## Executive Summary

- **Paper ID:** `10_1016_j_inffus_2023_101805_86c3811e23`
- **Status:** `in_review`
- **Authors:** Sajid Ali, Tamer Abuhmed, Shaker El–Sappagh, Khan Muhammad, José M. Alonso, Roberto Confalonieri, Riccardo Guidotti, Javier Del Ser, Natalia Díaz-Rodríguez, Francisco Herrera
- **Year:** 2023
- **Venue:** Information Fusion
- **Discipline:** Physical Sciences
- **DOI:** `10.1016/j.inffus.2023.101805`
- **Paper Type:** `review_survey`
- **Identification Strategy:** No causal identification strategy. Systematic/narrative literature review and conceptual taxonomy paper: literature screened from multiple databases (Appendix A) plus a proposed four-axis framework and an illustrative UCI Adult income case study (Section 6.1, Figs. 6-8). No RCT, DiD, IV, RDD or regression-based causal design; downstream audit should focus on search reproducibility, corpus counts, taxonomy coherence, table mappings and the illustrative case study, not causal estimates.
- **Generated At:** 2026-12-17 23:03:16 UTC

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
| In Progress | 8 |
| Total Tickets | 11 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Section 1.3 Motivation; Section 4 Proposed XAI taxonomy (Fig. 5, Table 2); Section 13 Conclusion] (Tables: Table 2): XAI should be organised and tailored by pipeline stage and audience using four axes - data explainability, model explainability, post-hoc explainability, and assessment of explanations - rather than a one-size-fits-all explanation; considering only one axis leaves the audience with an inadequate understanding.
  > four axes using a hierarchical categorization system: (i) data explainability, (ii) model explainability, (iii) post-hoc explainability, and (iv) assessment of explanations.
- **`C2`** [Abstract; Appendix A Literature search strategy (Figs. 30-31)] (Tables: Table 1): The review's evidence base is an examination of 410 critical articles on XAI techniques and evaluation published between January 2016 and October 2022 from a wide range of research databases; Appendix A describes the search identifying about 3790 peer-reviewed articles before screening.
  > and evaluation was conducted by looking at 410 critical articles, published between January 2016 and October
- **`C3`** [Abstract; Section 2.2 Related surveys (Table 1)] (Tables: Table 1, Table 16): Prior XAI surveys covered concepts, terms and post-hoc methods but (the authors claim) none had reviewed assessment methods, available tools, XAI datasets and related aspects together; Table 1 positions this review as covering all of those dimensions whereas earlier surveys cover only subsets.
  > methods, available tools, XAI datasets, and other related aspects. Therefore, in this comprehensive study, we
- **`C4`** [Section 1.3 contributions; Section 8 Post-hoc explainability (Sections 8.1-8.6)] (Tables: Table 7, Table 8, Table 9, Table 10, Table 12, Table 13): The paper compares major post-hoc explainability methods - including attribution, visualisation, example-based, game-theoretic (Shapley/SHAP), knowledge-extraction and neural/concept methods - discussing each method's advantages, disadvantages and underlying principles, with mathematical formulations and visualisations.
  > present a comparison between different post-hoc methods including a discussion of their advantages, disadvantages, and underlying principles.
- **`C5`** [Section 9 Assessment of explanations (Sections 9.1-9.5, Tables 14-15 in paper numbering)] (Tables: Table 14, Table 15): Explanation quality should be assessed against desirable qualities (for methods, individual explanations and human-friendly explanations) and, because end-users are generally the final decision-makers, assessment should involve end-users in human-in-the-loop evaluation with real tasks and data, measuring user performance such as accuracy or speed of judgements.
  > Accordingly, end-users must be involved in the review process, preferably in a setting with real tasks and data. Furthermore, measurements

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [HIGH] Claim that no prior review covered assessment or tools is contradicted by Table 1 (`tkt_b96f0efeafbd`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Abstract states that no earlier reviews looked at assessment methods or available tools. Table 1 nevertheless ticks 11 of the 39 prior surveys for assessment methods, 3 prior surveys for XAI tools, and 2 prior surveys for both assessment methods and XAI tools. Section 2.2 also excepts reference 82, a systematic review on evaluating explainable AI, from its statement about a lack of thorough surveys, yet that assessment review is not a Table 1 row. A narrower claim that this review is the only row ticking every Table 1 dimension would be supported; the blanket no-prior-review claim in the Abstract is not.

**Evidence Anchors:**
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> and post-hoc explainability methods but there have not been any reviews that have looked at the assessment
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> methods, available tools, XAI datasets, and other related aspects. Therefore, in this comprehensive study, we
- **Location:** Table 1 (`table`, file `parsed/paper.md`)
> | Reference | Published year | Number of reviewed papers | Literature coverage range | Analyzed research trend | Existing surveys are reviewed | Concepts of XAI | Terms related to XAI | Concern of XAI | Experimental analysis | XAI tools | Detailed recommendation of future direction | Data explainability | Model explainability | Post-hoc explainability | Assessment methods | Main theme |
- **Location:** Table 1, row for reference [72] (`table`, file `parsed/paper.md`)
> | [72] | 2021 | 113 | 1991–2020 | ■ | ■ |  |  |  | ■ | ■ |  |  | ■ | ■ | ■ | Contrastive and Counterfactual XAI |
- **Location:** Table 1, row for reference [26] (`table`, file `parsed/paper.md`)
> | [26] | 2021 | 123 | 2016–2020 |  |  | ■ | ■ |  |  | ■ |  |  | ■ | ■ | ■ | XAI methods classification |
- **Location:** Section 2.2 Related surveys (`text`, file `parsed/paper.md`)
> classification of these studies, except [82]. There are numerous review
- **Location:** References, reference [82] (`text`, file `parsed/paper.md`)
> methods: a systematic review on evaluating explainable AI, ACM Comput. Surv.

**Math / Logic Trace:**

Counting the Table 1 tick columns over the 39 prior-survey rows (excluding the Ours row): assessment methods ticked for 11 prior surveys, XAI tools ticked for 3 prior surveys, and both ticked for 2 prior surveys ([26] and [72] in the paper's reference numbering). Both counts are greater than zero, contradicting the Abstract claim of zero prior reviews looking at assessment methods and available tools.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Abstract states that no earlier reviews looked at assessment methods or available tools. Table 1 nevertheless ticks 11 of the 39 prior surveys for assessment methods, 3 prior surveys for XAI tools, and 2 prior surveys for both assessment methods and XAI tools. Section 2.2 also excepts reference 82, a systematic review on evaluating explainable AI, from its statement about a lack of thorough surveys, yet that assessment review is not a Table 1 row. A narrower claim that this review is the only row ticking every Table 1 dimension would be supported; the blanket no-prior-review claim in the Abstract is not.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > and post-hoc explainability methods but there have not been any reviews that have looked at the assessment
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > methods, available tools, XAI datasets, and other related aspects. Therefore, in this comprehensive study, we
  - **Anchor (Table 1, `table`, `parsed/paper.md`):**
    > | Reference | Published year | Number of reviewed papers | Literature coverage range | Analyzed research trend | Existing surveys are reviewed | Concepts of XAI | Terms related to XAI | Concern of XAI | Experimental analysis | XAI tools | Detailed recommendation of future direction | Data explainability | Model explainability | Post-hoc explainability | Assessment methods | Main theme |
  - **Anchor (Table 1, row for reference [72], `table`, `parsed/paper.md`):**
    > | [72] | 2021 | 113 | 1991–2020 | ■ | ■ |  |  |  | ■ | ■ |  |  | ■ | ■ | ■ | Contrastive and Counterfactual XAI |
  - **Anchor (Table 1, row for reference [26], `table`, `parsed/paper.md`):**
    > | [26] | 2021 | 123 | 2016–2020 |  |  | ■ | ■ |  |  | ■ |  |  | ■ | ■ | ■ | XAI methods classification |
  - **Anchor (Section 2.2 Related surveys, `text`, `parsed/paper.md`):**
    > classification of these studies, except [82]. There are numerous review
  - **Anchor (References, reference [82], `text`, `parsed/paper.md`):**
    > methods: a systematic review on evaluating explainable AI, ACM Comput. Surv.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** The ticket's Table 1 counts are correct (independently re-counted from parsed/tables/table_1.json: 39 prior surveys, 11 ticked for Assessment methods, 3 for XAI tools, 2 for both), but its logic overstates the Abstract claim. In context the Abstract sentence ends 'Therefore, in this comprehensive study, we', and Section 2.2 frames the gap as a 'lack of thorough surveys', i.e. a claim about joint/comprehensive coverage together, not a disjunctive claim that no prior review ever touched assessment or tools in isolation. The two prior rows ticked for both assessment and tools ([72] and [26]) still leave multiple Table 1 dimensions blank and no prior row ticks all 12 dimensions, whereas the Ours row ticks all 12 — exactly the narrower comprehensive-coverage claim the ticket itself concedes would be supported. Partial/subset ticks in Table 1 therefore do not refute the comprehensive claim as framed; at most the Abstract wording is ambiguous, which does not sustain this ticket as a major contradiction.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > methods, available tools, XAI datasets, and other related aspects. Therefore, in this comprehensive study, we
  - **Anchor (Section 2.2 Related surveys, `text`, `parsed/paper.md`):**
    > (see Table 1), there is still a lack of thorough surveys and a systematic
  - **Anchor (Section 2.2 Related surveys, `text`, `parsed/paper.md`):**
    > classification of these studies, except [82]. There are numerous review
  - **Anchor (Table 1, `table`, `parsed/paper.md`):**
    > | Reference | Published year | Number of reviewed papers | Literature coverage range | Analyzed research trend | Existing surveys are reviewed | Concepts of XAI | Terms related to XAI | Concern of XAI | Experimental analysis | XAI tools | Detailed recommendation of future direction | Data explainability | Model explainability | Post-hoc explainability | Assessment methods | Main theme |
  - **Anchor (Table 1, Ours row, `table`, `parsed/paper.md`):**
    > | Ours | 2022 | 410 | 2016–2022 | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ | Model’s trustworthiness |
  - **Anchor (Table 1, row for reference [72], `table`, `parsed/paper.md`):**
    > | [72] | 2021 | 113 | 1991–2020 | ■ | ■ |  |  |  | ■ | ■ |  |  | ■ | ■ | ■ | Contrastive and Counterfactual XAI |
  - **Anchor (Table 1, row for reference [26], `table`, `parsed/paper.md`):**
    > | [26] | 2021 | 123 | 2016–2020 |  |  | ■ | ■ |  |  | ■ |  |  | ■ | ■ | ■ | XAI methods classification |
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `DEFENDED`
  - **Rationale:** Defended on new grounds rather than tick marks alone. The meta response correctly counts the table but rescues the abstract by substituting a different test: ticking all twelve Table 1 columns. That test is not the proposition in the sentence under audit, which names assessment methods, available tools, XAI datasets and other related aspects, and does not name trends, concepts, terms, concerns, experimental analysis, future-direction advice, or the data, model and post-hoc axes. Table 1 contains no datasets column, so the twelve-column test adds requirements while dropping a named topic. On either natural reading for the two topics the table does measure, the categorical wording fails: separately, 11 earlier rows tick assessment and 3 tick tools; jointly for assessment plus tools, references [26] and [72] tick both, with only 6 and 7 of the twelve columns ticked respectively. I accept that no earlier row ticks all twelve and that the authors could have written that narrower novelty claim, but they did not write it in the abstract, and a softer lack-of-thorough-surveys sentence in Section 2.2, plus the word comprehensive describing their own study, does not retrospectively rewrite the earlier categorical clause. Fresh narrative evidence, not used in Round 1, also confirms these ticks were substantive: the paragraph before Section 2.2 says earlier surveys looked at methods, software tools and challenges; Section 2.2 describes Linardatos et al. [73] examining links to programming implementations and Li et al. [26] going beyond comprehension to examine performance metrics for evaluating interpretation algorithms; and the Section 2.2 summary lists prior researchers identifying a lack of XAI tools and the need for evaluation using automatic metrics and human evaluation. The abstract claim as written therefore still needs correction to the narrower comprehensive-coverage wording, so withdrawal is not warranted.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > and post-hoc explainability methods but there have not been any reviews that have looked at the assessment
  - **Anchor (Section 2.1, paragraph immediately before Section 2.2, `text`, `parsed/paper.md`):**
    > methods, software tools, and challenges. For instance, Arrieta et al. [63]
  - **Anchor (Section 2.2 Related surveys, Linardatos et al. [73] passage, `text`, `parsed/paper.md`):**
    > explainability. Linardatos et al. [73] carried out research that focused
  - **Anchor (Section 2.2 Related surveys, Linardatos et al. [73] passage, `text`, `parsed/paper.md`):**
    > the taxonomy of interpretability methods, as well as looked at links to
  - **Anchor (Section 2.2 Related surveys, Linardatos et al. [73] and Li et al. [26] passage, `text`, `parsed/paper.md`):**
    > programming implementations. In addition, Li et al. [26] described and
  - **Anchor (Section 2.2 Related surveys, Li et al. [26] passage, `text`, `parsed/paper.md`):**
    > they went beyond to examine certain performance metrics for evaluating the interpretation algorithms. Langer
  - **Anchor (Section 2.2 concluding summary paragraph, `text`, `parsed/paper.md`):**
    > with XAI: (i) lack of XAI tools, (ii) different axes or dimensions of
  - **Anchor (Section 2.2 concluding summary paragraph, `text`, `parsed/paper.md`):**
    > evaluation (both automatic metrics and human evaluation) in future
  - **Anchor (Table 1, Ours row, `table`, `parsed/paper.md`):**
    > | Ours | 2022 | 410 | 2016–2022 | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ | Model’s trustworthiness |
  - **Verification Command (`analysis`):** `python3 - << 'PY'
headers = ["Reference", "Published year", "Number of reviewed papers", "Literature coverage range", "Analyzed research trend", "Existing surveys are reviewed", "Concepts of XAI", "Terms related to XAI", "Concern of XAI", "Experimental analysis", "XAI tools", "Detailed recommendation of future direction", "Data explainability", "Model explainability", "Post-hoc explainability", "Assessment methods", "Main theme"]
refs = ['[65]', '[66]', '[67]', '[68]', '[69]', '[70]', '[71]', '[72]', '[14]', '[50]', '[73]', '[51]', '[53]', '[61]', '[62]', '[54]', '[74]', '[26]', '[60]', '[75]', '[63]', '[76]', '[49]', '[52]', '[77]', '[78]', '[32]', '[58]', '[79]', '[18]', '[21]', '[57]', '[64]', '[28]', '[80]', '[56]', '[81]', '[15]', '[55]']
bits = ['101000000110', '101000010000', '111100000000', '100000000110', '110101000011', '111000010011', '111101000010', '110001100111', '111100000001', '001100000000', '101000100100', '011001000010', '111100000000', '001110001011', '001110000000', '101010000000', '000110000000', '001100100111', '001110000010', '111100000011', '111110010010', '110000000011', '101011000010', '101100000000', '111110000101', '101000000010', '111110000001', '001101000010', '101000010000', '001010000110', '101110010010', '000010000000', '001000000010', '001100000010', '001001000010', '101000000100', '100100010000', '001100000001', '100000011100']
ours_bits = '111111111111'
tools_pos = 6
assessment_pos = 11
assessment = [r for r, b in zip(refs, bits) if b[assessment_pos] == '1']
tools = [r for r, b in zip(refs, bits) if b[tools_pos] == '1']
both = sorted(set(assessment) & set(tools))
all12_prior = [r for r, b in zip(refs, bits) if b.count('1') == 12]
tick_counts = {r: b.count('1') for r, b in zip(refs, bits)}
print(f"prior_surveys={len(refs)}")
print(f"assessment_prior={len(assessment)} {assessment}")
print(f"tools_prior={len(tools)} {tools}")
print(f"both_assessment_and_tools={len(both)} {both}")
print(f"tick_counts_both_rows={[tick_counts[r] for r in both]}")
print(f"all12_prior={len(all12_prior)} {all12_prior} ours_ticks={ours_bits.count('1')}")
print(f"datasets_column_present={'XAI datasets' in headers}")
print(f"distributive_reading_falsified={len(assessment) > 0 and len(tools) > 0}")
print(f"assessment_plus_tools_conjunctive_reading_falsified={len(both) > 0}")
assert len(refs) == 39 and len(assessment) == 11 and len(tools) == 3 and both == ['[26]', '[72]']
assert all12_prior == [] and ours_bits.count('1') == 12
assert 'XAI datasets' not in headers
PY` (exit `0` — prior_surveys=39; assessment_prior=11 ['[69]', '[70]', '[72]', '[14]', '[61]', '[26]', '[75]', '[76]', '[77]', '[32]', '[15]']; tools_prior=3 ['[72]', '[73]', '[26]']; both_assessment_and_tools=2 ['[26]', '[72]']; tick_counts_both_rows=[6, 7]; all12_prior=0 [] ours_ticks=12; datasets_column_present=False; distributive_reading_falsified=True; assessment_plus_tools_conjunctive_reading_falsified=True)
- **R4 — `meta_reviewer` (muse-ember-1.1-max):** `DEFENDED` → `CONSENSUS_FLAW`
  - **Rationale:** CONSENSUS_FLAW. The counts are undisputed by both sides and were independently re-verified from Table 1: of 39 prior surveys, 11 are ticked for Assessment methods, 3 for XAI tools, and 2 ([26] and [72]) are ticked for both, while no prior row ticks all 12 Table 1 dimensions and the Ours row ticks all 12. The Round 2 challenge correctly identified that narrower all-12-columns claim would be defensible, but rescuing the Abstract by that test changes the proposition under audit. As written, the Abstract says 'there have not been any reviews that have looked at the assessment methods, available tools, XAI datasets, and other related aspects' - it names assessment and tools (and datasets, for which Table 1 has no column), not trends, concepts, terms, concerns, experimental analysis, future-direction advice, or the data/model/post-hoc axes that the all-12 test adds. On the distributive reading (no prior review looked at assessment, and none at tools) the claim is falsified by 11 and 3 prior rows respectively. On the conjunctive reading for the two named topics the table measures (no prior review looked at assessment and tools together) it is falsified by [26] and [72], ticked for both. The softer Section 2.2 wording ('lack of thorough surveys', excepting [82]) and calling this study 'comprehensive' do not retrospectively rewrite the earlier categorical Abstract clause. The paper's own narrative corroborates that the ticks were substantive: earlier surveys are described as looking at 'software tools', Linardatos et al. [73] as looking at 'links to programming implementations', and Li et al. [26] as going beyond comprehension to 'examine certain performance metrics for evaluating the interpretation algorithms'. Therefore the Abstract novelty claim as written is contradicted by the authors' own Table 1 and text. The defensible correction is the narrower claim that this review is the only Table 1 row ticking every dimension, not that no prior review had looked at assessment methods or available tools. This is a conclusively established, major misstatement of prior-work coverage (claim C3), not a deadlock: both interpretive readings of the named topics fail on grounded evidence.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > and post-hoc explainability methods but there have not been any reviews that have looked at the assessment
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > methods, available tools, XAI datasets, and other related aspects. Therefore, in this comprehensive study, we
  - **Anchor (Table 1, `table`, `parsed/paper.md`):**
    > | Reference | Published year | Number of reviewed papers | Literature coverage range | Analyzed research trend | Existing surveys are reviewed | Concepts of XAI | Terms related to XAI | Concern of XAI | Experimental analysis | XAI tools | Detailed recommendation of future direction | Data explainability | Model explainability | Post-hoc explainability | Assessment methods | Main theme |
  - **Anchor (Table 1, row for reference [72], `table`, `parsed/paper.md`):**
    > | [72] | 2021 | 113 | 1991–2020 | ■ | ■ |  |  |  | ■ | ■ |  |  | ■ | ■ | ■ | Contrastive and Counterfactual XAI |
  - **Anchor (Table 1, row for reference [26], `table`, `parsed/paper.md`):**
    > | [26] | 2021 | 123 | 2016–2020 |  |  | ■ | ■ |  |  | ■ |  |  | ■ | ■ | ■ | XAI methods classification |
  - **Anchor (Table 1, Ours row, `table`, `parsed/paper.md`):**
    > | Ours | 2022 | 410 | 2016–2022 | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ | ■ | Model’s trustworthiness |
  - **Anchor (Section 2.2 Related surveys, `text`, `parsed/paper.md`):**
    > (see Table 1), there is still a lack of thorough surveys and a systematic
  - **Anchor (Section 2.2 Related surveys, `text`, `parsed/paper.md`):**
    > classification of these studies, except [82]. There are numerous review
  - **Anchor (References, reference [82], `text`, `parsed/paper.md`):**
    > methods: a systematic review on evaluating explainable AI, ACM Comput. Surv.
  - **Anchor (Section 2.1, paragraph immediately before Section 2.2, `text`, `parsed/paper.md`):**
    > methods, software tools, and challenges. For instance, Arrieta et al. [63]
  - **Anchor (Section 2.2 Related surveys, Linardatos et al. [73] passage, `text`, `parsed/paper.md`):**
    > explainability. Linardatos et al. [73] carried out research that focused
  - **Anchor (Section 2.2 Related surveys, Linardatos et al. [73] and Li et al. [26] passage, `text`, `parsed/paper.md`):**
    > programming implementations. In addition, Li et al. [26] described and
  - **Anchor (Section 2.2 Related surveys, Li et al. [26] passage, `text`, `parsed/paper.md`):**
    > they went beyond to examine certain performance metrics for evaluating the interpretation algorithms. Langer
  - **Anchor (Section 2.2 concluding summary paragraph, `text`, `parsed/paper.md`):**
    > with XAI: (i) lack of XAI tools, (ii) different axes or dimensions of
  - **Anchor (Section 2.2 concluding summary paragraph, `text`, `parsed/paper.md`):**
    > evaluation (both automatic metrics and human evaluation) in future
  - **Verification Command (`analysis`):** `python3 - << 'PY'
headers = ["Reference", "Published year", "Number of reviewed papers", "Literature coverage range", "Analyzed research trend", "Existing surveys are reviewed", "Concepts of XAI", "Terms related to XAI", "Concern of XAI", "Experimental analysis", "XAI tools", "Detailed recommendation of future direction", "Data explainability", "Model explainability", "Post-hoc explainability", "Assessment methods", "Main theme"]
refs = ['[65]', '[66]', '[67]', '[68]', '[69]', '[70]', '[71]', '[72]', '[14]', '[50]', '[73]', '[51]', '[53]', '[61]', '[62]', '[54]', '[74]', '[26]', '[60]', '[75]', '[63]', '[76]', '[49]', '[52]', '[77]', '[78]', '[32]', '[58]', '[79]', '[18]', '[21]', '[57]', '[64]', '[28]', '[80]', '[56]', '[81]', '[15]', '[55]']
bits = ['101000000110', '101000010000', '111100000000', '100000000110', '110101000011', '111000010011', '111101000010', '110001100111', '111100000001', '001100000000', '101000100100', '011001000010', '111100000000', '001110001011', '001110000000', '101010000000', '000110000000', '001100100111', '001110000010', '111100000011', '111110010010', '110000000011', '101011000010', '101100000000', '111110000101', '101000000010', '111110000001', '001101000010', '101000010000', '001010000110', '101110010010', '000010000000', '001000000010', '001100000010', '001001000010', '101000000100', '100100010000', '001100000001', '100000011100']
ours_bits = '111111111111'
tools_pos = 6
assessment_pos = 11
assessment = [r for r, b in zip(refs, bits) if b[assessment_pos] == '1']
tools = [r for r, b in zip(refs, bits) if b[tools_pos] == '1']
both = sorted(set(assessment) & set(tools))
all12_prior = [r for r, b in zip(refs, bits) if b.count('1') == 12]
tick_counts = {r: b.count('1') for r, b in zip(refs, bits)}
print(f"prior_surveys={len(refs)}")
print(f"assessment_prior={len(assessment)} {assessment}")
print(f"tools_prior={len(tools)} {tools}")
print(f"both_assessment_and_tools={len(both)} {both}")
print(f"tick_counts_both_rows={[tick_counts[r] for r in both]}")
print(f"all12_prior={len(all12_prior)} {all12_prior} ours_ticks={ours_bits.count('1')}")
print(f"datasets_column_present={'XAI datasets' in headers}")
print(f"distributive_reading_falsified={len(assessment) > 0 and len(tools) > 0}")
print(f"assessment_plus_tools_conjunctive_reading_falsified={len(both) > 0}")
assert len(refs) == 39 and len(assessment) == 11 and len(tools) == 3 and both == ['[26]', '[72]']
assert all12_prior == [] and ours_bits.count('1') == 12
assert 'XAI datasets' not in headers
PY` (exit `0` — prior_surveys=39; assessment_prior=11 ['[69]', '[70]', '[72]', '[14]', '[61]', '[26]', '[75]', '[76]', '[77]', '[32]', '[15]']; tools_prior=3 ['[72]', '[73]', '[26]']; both_assessment_and_tools=2 ['[26]', '[72]']; tick_counts_both_rows=[6, 7]; all12_prior=0 [] ours_ticks=12; datasets_column_present=False; distributive_reading_falsified=True; assessment_plus_tools_conjunctive_reading_falsified=True)

### [MEDIUM] Corpus date window differs between Abstract and Appendix A (`tkt_a49876793285`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `sample_size_drift`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Abstract describes 410 articles published between January 2016 and October 2022. Appendix A instead says the selected articles were published between January 2016 and June 2022, and that the publication-trend statistics were retrieved in June 2022. The closing dates differ by four months (an 82-month versus a 78-month inclusive window from January 2016). As written, the October 2022 corpus described in the Abstract cannot be reproduced from the June 2022 search described in Appendix A, and no step in Appendix A explains an extension to October.

**Evidence Anchors:**
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> and evaluation was conducted by looking at 410 critical articles, published between January 2016 and October
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> 2022, in reputed journals and using a wide range of research databases as a source of information. The article
- **Location:** Appendix A. Literature search strategy (`appendix`, file `parsed/paper.md`)
> between January 2016 and June 2022, and as shown in Fig. 30,
- **Location:** Appendix A, Fig. 30 caption (`appendix`, file `parsed/paper.md`)
> were retrieved from the Scopus database in June 2022.

**Math / Logic Trace:**

October 2022 minus June 2022 = 4 months. Inclusive window January 2016-October 2022 = 82 months; January 2016-June 2022 = 78 months. The Abstract window and the Appendix A window therefore describe different eligibility periods for the same claimed 410-article corpus, with no reconciliation in the text.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Abstract describes 410 articles published between January 2016 and October 2022. Appendix A instead says the selected articles were published between January 2016 and June 2022, and that the publication-trend statistics were retrieved in June 2022. The closing dates differ by four months (an 82-month versus a 78-month inclusive window from January 2016). As written, the October 2022 corpus described in the Abstract cannot be reproduced from the June 2022 search described in Appendix A, and no step in Appendix A explains an extension to October.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > and evaluation was conducted by looking at 410 critical articles, published between January 2016 and October
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > 2022, in reputed journals and using a wide range of research databases as a source of information. The article
  - **Anchor (Appendix A. Literature search strategy, `appendix`, `parsed/paper.md`):**
    > between January 2016 and June 2022, and as shown in Fig. 30,
  - **Anchor (Appendix A, Fig. 30 caption, `appendix`, `parsed/paper.md`):**
    > were retrieved from the Scopus database in June 2022.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in the full text: the Abstract gives the 410-article corpus as January 2016 to October 2022, while Appendix A gives the selected articles as January 2016 to June 2022 and dates the Fig. 30 Scopus retrieval to June 2022. A full-text search finds no statement extending the search to October 2022 and no reconciliation in the appendices, footnotes, discussion or conclusion. The windows differ by 4 months (82 vs 78 inclusive months), so the October 2022 corpus as described in the Abstract cannot be reproduced from the June 2022 search described in Appendix A. No valid defence was found.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > and evaluation was conducted by looking at 410 critical articles, published between January 2016 and October
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > 2022, in reputed journals and using a wide range of research databases as a source of information. The article
  - **Anchor (Appendix A. Literature search strategy, `appendix`, `parsed/paper.md`):**
    > between January 2016 and June 2022, and as shown in Fig. 30,
  - **Anchor (Appendix A, Fig. 30 caption, `appendix`, `parsed/paper.md`):**
    > were retrieved from the Scopus database in June 2022.

### [MEDIUM] Table 16 labels interpretable-by-design models as black-box only (`tkt_7c3161f9696d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 10 defines interpretable-by-design methods as including logistic regression, decision trees, and decision rules. In Table 16, the rows for Decision Tree, Decision Rule List, and Linear/Logistic Regression leave the Glass box column blank and tick only Black-box; Explainable Boosting shows the same pattern. That coding contradicts the paper's own Section 10 definition and its introduction of simple models such as decision trees as glass-box models, and it distorts the tool-selection comparison in Table 16.

**Evidence Anchors:**
- **Location:** Section 10, interpretable-by-design methods (`text`, file `parsed/paper.md`)
> LR, DT, decision rules, or kNN models, among others. Careful model
- **Location:** Table 16 column headings (`table`, file `parsed/paper.md`)
> |  |  | Tabular | Text | Image | Data | Model | Post-hoc | Global | Local | Glass box | Black-box | Metrics |
- **Location:** Table 16, Decision Tree row (`table`, file `parsed/paper.md`)
> |  | Decision Tree | ■ |  |  |  | ■ | ■ | ■ | ■ |  | ■ |  |
- **Location:** Table 16, Decision Rule List row (`table`, file `parsed/paper.md`)
> |  | Decision Rule List | ■ |  |  |  | ■ | ■ | ■ | ■ |  | ■ |  |
- **Location:** Table 16, Linear/Logistic Regression row (`table`, file `parsed/paper.md`)
> | InterpretML | Linear/Logistic Regression | ■ |  |  |  | ■ | ■ | ■ | ■ |  | ■ |  |
- **Location:** Table 16, Explainable Boosting row (`table`, file `parsed/paper.md`)
> |  | Explainable Boosting | ■ |  |  |  | ■ | ■ | ■ | ■ |  | ■ |  |

**Math / Logic Trace:**

Section 10 named interpretable-by-design set includes LR, DT, and decision rules. Table 16 ticks for Decision Tree, Decision Rule List, and Linear/Logistic Regression are Glass box = blank and Black-box = ticked in every case: 3 of 3 named methods contradict the definition (Explainable Boosting has the same blank/ticked pattern).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 10 defines interpretable-by-design methods as including logistic regression, decision trees, and decision rules. In Table 16, the rows for Decision Tree, Decision Rule List, and Linear/Logistic Regression leave the Glass box column blank and tick only Black-box; Explainable Boosting shows the same pattern. That coding contradicts the paper's own Section 10 definition and its introduction of simple models such as decision trees as glass-box models, and it distorts the tool-selection comparison in Table 16.
  - **Anchor (Section 10, interpretable-by-design methods, `text`, `parsed/paper.md`):**
    > LR, DT, decision rules, or kNN models, among others. Careful model
  - **Anchor (Table 16 column headings, `table`, `parsed/paper.md`):**
    > |  |  | Tabular | Text | Image | Data | Model | Post-hoc | Global | Local | Glass box | Black-box | Metrics |
  - **Anchor (Table 16, Decision Tree row, `table`, `parsed/paper.md`):**
    > |  | Decision Tree | ■ |  |  |  | ■ | ■ | ■ | ■ |  | ■ |  |
  - **Anchor (Table 16, Decision Rule List row, `table`, `parsed/paper.md`):**
    > |  | Decision Rule List | ■ |  |  |  | ■ | ■ | ■ | ■ |  | ■ |  |
  - **Anchor (Table 16, Linear/Logistic Regression row, `table`, `parsed/paper.md`):**
    > | InterpretML | Linear/Logistic Regression | ■ |  |  |  | ■ | ■ | ■ | ■ |  | ■ |  |
  - **Anchor (Table 16, Explainable Boosting row, `table`, `parsed/paper.md`):**
    > |  | Explainable Boosting | ■ |  |  |  | ■ | ■ | ■ | ■ |  | ■ |  |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified: Section 10 defines interpretable-by-design methods as including LR, DT and decision rules, and the Introduction defines simpler models such as decision trees as white-box/glass-box models (unlike black-box systems). In Table 16 the Decision Tree, Decision Rule List and Linear/Logistic Regression rows (and Explainable Boosting) nevertheless leave the Glass box column blank and tick only Black-box, contradicting the paper's own definitions with no footnote or table note redefining the columns. The coding therefore distorts the tool-selection comparison in Table 16. No valid defence was found in the text, footnotes or appendices.
  - **Anchor (Section 10, interpretable-by-design methods, `text`, `parsed/paper.md`):**
    > LR, DT, decision rules, or kNN models, among others. Careful model
  - **Anchor (Section 1 Introduction, `text`, `parsed/paper.md`):**
    > The simpler ML models, such as DT, are easier to comprehend and
  - **Anchor (Section 1 Introduction, `text`, `parsed/paper.md`):**
    > provide an explanation. We refer as a white-box or a glass-box model. In
  - **Anchor (Table 16 column headings, `table`, `parsed/paper.md`):**
    > |  |  | Tabular | Text | Image | Data | Model | Post-hoc | Global | Local | Glass box | Black-box | Metrics |
  - **Anchor (Table 16, Decision Tree row, `table`, `parsed/paper.md`):**
    > |  | Decision Tree | ■ |  |  |  | ■ | ■ | ■ | ■ |  | ■ |  |
  - **Anchor (Table 16, Decision Rule List row, `table`, `parsed/paper.md`):**
    > |  | Decision Rule List | ■ |  |  |  | ■ | ■ | ■ | ■ |  | ■ |  |
  - **Anchor (Table 16, Linear/Logistic Regression row, `table`, `parsed/paper.md`):**
    > | InterpretML | Linear/Logistic Regression | ■ |  |  |  | ■ | ■ | ■ | ■ |  | ■ |  |
  - **Anchor (Table 16, Explainable Boosting row, `table`, `parsed/paper.md`):**
    > |  | Explainable Boosting | ■ |  |  |  | ■ | ■ | ■ | ■ |  | ■ |  |


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (8)

### [MEDIUM] The stated search end date differs between the Abstract and Appendix A (`tkt_bb58be23a1c9`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `sample_size_drift`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Abstract says the 410 articles were published between January 2016 and October 2022. Appendix A says the selected articles were published between January 2016 and June 2022, and that the publication counts in Fig. 30 were retrieved from Scopus in June 2022. Those end dates are four months apart, and Appendix A describes no later update that would extend the search to October 2022. A reader therefore cannot tell whether papers from July to October 2022 belong in the claimed set of 410, and cannot rebuild that set from the search description as written.

**Evidence Anchors:**
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> and evaluation was conducted by looking at 410 critical articles, published between January 2016 and October
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> 2022, in reputed journals and using a wide range of research databases as a source of information. The article
- **Location:** Appendix A. Literature search strategy (`appendix`, file `parsed/paper.md`)
> between January 2016 and June 2022, and as shown in Fig. 30,
- **Location:** Appendix A, Fig. 30 caption (`appendix`, file `parsed/paper.md`)
> were retrieved from the Scopus database in June 2022.

**Math / Logic Trace:**

October 2022 minus June 2022 is 4 months. Counting both end months, January 2016 to October 2022 is 82 months, while January 2016 to June 2022 is 78 months. The two stated windows for the same claimed 410-article set differ, with no reconciliation in the text.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Abstract says the 410 articles were published between January 2016 and October 2022. Appendix A says the selected articles were published between January 2016 and June 2022, and that the publication counts in Fig. 30 were retrieved from Scopus in June 2022. Those end dates are four months apart, and Appendix A describes no later update that would extend the search to October 2022. A reader therefore cannot tell whether papers from July to October 2022 belong in the claimed set of 410, and cannot rebuild that set from the search description as written.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > and evaluation was conducted by looking at 410 critical articles, published between January 2016 and October
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > 2022, in reputed journals and using a wide range of research databases as a source of information. The article
  - **Anchor (Appendix A. Literature search strategy, `appendix`, `parsed/paper.md`):**
    > between January 2016 and June 2022, and as shown in Fig. 30,
  - **Anchor (Appendix A, Fig. 30 caption, `appendix`, `parsed/paper.md`):**
    > were retrieved from the Scopus database in June 2022.

### [MEDIUM] Tables 3 and 4 include papers from before 2016 despite the stated exclusion of pre-2016 papers (`tkt_1176e07ec764`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `undisclosed_exclusion`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Appendix A lists as an exclusion: papers published before January 2016, and the Abstract describes the set as starting in January 2016. Yet Table 3 lists five papers dated 2011, 2011, 2008, 2008 and 2002 (5 of its 16 rows), and Table 4 lists one paper dated 2015 (1 of its 20 rows). Together that is 6 of the 36 mapped papers, about one in six, falling before the stated start date. Appendix A says the limitation criteria were applied step by step, and it states no exception for older foundational papers found by snowballing, so readers cannot tell whether these six papers are part of the claimed 410 or were added afterwards.

**Evidence Anchors:**
- **Location:** Appendix A. Literature search strategy, exclusion list (`appendix`, file `parsed/paper.md`)
> • Papers that are published before January 2016.
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> and evaluation was conducted by looking at 410 critical articles, published between January 2016 and October
- **Location:** Table 3, row for reference [159] (`table`, file `parsed/tables/table_3.json`)
> [159] | 2011 | ■ | ■ |  |  | ■ | ■
- **Location:** Table 3, row for reference [163] (`table`, file `parsed/tables/table_3.json`)
> [163] | 2002 | ■ |  |  | ■ | ■ | ■
- **Location:** Table 4, row for reference [201] (`table`, file `parsed/tables/table_4.json`)
> [201] | 2015 | ■ | ■ | ■ |  | ■ |  | ■

**Math / Logic Trace:**

Table 3 has 16 rows and 5 rows dated before 2016 (2011, 2011, 2008, 2008, 2002), i.e. 31.25%. Table 4 has 20 rows and 1 row dated 2015, i.e. 5.00%. Combined, 6 of 36 rows (16.67%) predate the January 2016 start that Appendix A says was an exclusion rule.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Appendix A lists as an exclusion: papers published before January 2016, and the Abstract describes the set as starting in January 2016. Yet Table 3 lists five papers dated 2011, 2011, 2008, 2008 and 2002 (5 of its 16 rows), and Table 4 lists one paper dated 2015 (1 of its 20 rows). Together that is 6 of the 36 mapped papers, about one in six, falling before the stated start date. Appendix A says the limitation criteria were applied step by step, and it states no exception for older foundational papers found by snowballing, so readers cannot tell whether these six papers are part of the claimed 410 or were added afterwards.
  - **Anchor (Appendix A. Literature search strategy, exclusion list, `appendix`, `parsed/paper.md`):**
    > • Papers that are published before January 2016.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > and evaluation was conducted by looking at 410 critical articles, published between January 2016 and October
  - **Anchor (Table 3, row for reference [159], `table`, `parsed/tables/table_3.json`):**
    > [159] | 2011 | ■ | ■ |  |  | ■ | ■
  - **Anchor (Table 3, row for reference [163], `table`, `parsed/tables/table_3.json`):**
    > [163] | 2002 | ■ |  |  | ■ | ■ | ■
  - **Anchor (Table 4, row for reference [201], `table`, `parsed/tables/table_4.json`):**
    > [201] | 2015 | ■ | ■ | ■ |  | ■ |  | ■

### [MEDIUM] Tables 3 and 4 omit most of the references discussed in Sections 6 and 7 (`tkt_283a30d64d8e`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 3 is introduced as listing the main publications on data explanations and going through each aspect in the following subsections, and Table 4 is introduced as covering the most relevant papers for the model-explanation subsections that follow. In practice Table 3 stops at reference [163]: the papers discussed for dataset descriptions in Section 6.3 (references [166]-[168]), for knowledge graphs in Section 6.5 (references such as [172] and [173]) and for physics-informed networks in Section 6.6 (references [179]-[182]) are never mapped to the D1-D6 questions. Table 4 likewise stops at reference [201] (plus [118]): the interpretable-model examples in Section 7.1 such as [202] and [203], and the later hybrid and neural-symbolic papers such as [212] and [213], are discussed but never mapped to M1-M7. The two tables together map only 36 distinct papers, under 9 percent of the claimed 410, with no stated rule for why these papers were chosen as the main or most relevant ones. A reader therefore cannot see which guiding questions the unmapped subsections answer.

**Evidence Anchors:**
- **Location:** Section 6, introduction (`text`, file `parsed/paper.md`)
> The main publications related to data explainability are listed in
- **Location:** Section 6, introduction (`text`, file `parsed/paper.md`)
> Table 3. This table goes through each of the aspects of data explainability that make up the following subsections. As we will discuss below,
- **Location:** Section 6.3 Dataset description standardization (`text`, file `parsed/paper.md`)
> of suggestions for standard dataset descriptions have been made, including Datasheets for Datasets [166], Dataset Nutrition Labels [167],
- **Location:** Section 6.5 Knowledge graphs (`text`, file `parsed/paper.md`)
> Doctor XAI [172] creates an agnostic XAI approach for ontology-linked
- **Location:** Section 7, introduction (`text`, file `parsed/paper.md`)
> Table 4 includes some of the most relevant papers regarding the
- **Location:** Section 7, introduction (`text`, file `parsed/paper.md`)
> model explainability issues to be discussed in the following subsections.
- **Location:** Section 7.1 Family of inherently interpretable models (`text`, file `parsed/paper.md`)
> Simulatability, and (iii) Decomposability. LR [202], DT [203], Decision
- **Location:** Section 7.2 Hybrid explainable models (`text`, file `parsed/paper.md`)
> Memory networks [212] also combine the learning capabilities of

**Math / Logic Trace:**

Table 3 lists references 148-163 (16 papers) and Table 4 lists 20 papers, 36 distinct in total, which is 8.78% of the claimed 410. Every sequential reference from 166 to 182 discussed in Sections 6.3-6.6 (17 papers) is absent from Table 3, and every sequential reference from 202 to 226 discussed in Section 7 (25 papers) is absent from Table 4. Whole subsections therefore have no tick-mark mapping at all.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 3 is introduced as listing the main publications on data explanations and going through each aspect in the following subsections, and Table 4 is introduced as covering the most relevant papers for the model-explanation subsections that follow. In practice Table 3 stops at reference [163]: the papers discussed for dataset descriptions in Section 6.3 (references [166]-[168]), for knowledge graphs in Section 6.5 (references such as [172] and [173]) and for physics-informed networks in Section 6.6 (references [179]-[182]) are never mapped to the D1-D6 questions. Table 4 likewise stops at reference [201] (plus [118]): the interpretable-model examples in Section 7.1 such as [202] and [203], and the later hybrid and neural-symbolic papers such as [212] and [213], are discussed but never mapped to M1-M7. The two tables together map only 36 distinct papers, under 9 percent of the claimed 410, with no stated rule for why these papers were chosen as the main or most relevant ones. A reader therefore cannot see which guiding questions the unmapped subsections answer.
  - **Anchor (Section 6, introduction, `text`, `parsed/paper.md`):**
    > The main publications related to data explainability are listed in
  - **Anchor (Section 6, introduction, `text`, `parsed/paper.md`):**
    > Table 3. This table goes through each of the aspects of data explainability that make up the following subsections. As we will discuss below,
  - **Anchor (Section 6.3 Dataset description standardization, `text`, `parsed/paper.md`):**
    > of suggestions for standard dataset descriptions have been made, including Datasheets for Datasets [166], Dataset Nutrition Labels [167],
  - **Anchor (Section 6.5 Knowledge graphs, `text`, `parsed/paper.md`):**
    > Doctor XAI [172] creates an agnostic XAI approach for ontology-linked
  - **Anchor (Section 7, introduction, `text`, `parsed/paper.md`):**
    > Table 4 includes some of the most relevant papers regarding the
  - **Anchor (Section 7, introduction, `text`, `parsed/paper.md`):**
    > model explainability issues to be discussed in the following subsections.
  - **Anchor (Section 7.1 Family of inherently interpretable models, `text`, `parsed/paper.md`):**
    > Simulatability, and (iii) Decomposability. LR [202], DT [203], Decision
  - **Anchor (Section 7.2 Hybrid explainable models, `text`, `parsed/paper.md`):**
    > Memory networks [212] also combine the learning capabilities of

### [MEDIUM] The UCI Adult example in Fig. 6 is described with the wrong number of training records and features (`tkt_8f12587721d7`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Fig. 6 caption says it displays all 16282 training data points and describes a feature as one out of the nine features in the UCI Census dataset. The dataset the paper itself cites for this example (reference [164], the UCI Adult dataset) contains 48842 records with 14 features, split into 32561 training records and 16281 test records. The caption figure of 16282 is therefore neither the full training set (it is short by 16279 records, almost exactly half) nor the test set (it is one more than 16281), and nine understates the 14 features by five. If a half-size subsample was intended, the caption does not say so. This does not change the paper's overall taxonomy, but the flagship data example misdescribes the data it is supposed to help readers understand.

**Evidence Anchors:**
- **Location:** Section 6.1, Fig. 6 caption (`text`, file `parsed/paper.md`)
> of an adult as over 50K a year or not. (a) Display all 16282 training data points that
- **Location:** Section 6.1, Fig. 6 caption (`text`, file `parsed/paper.md`)
> (c) The table displays one categorical (string) type feature out of the nine features in
- **Location:** Section 6.1, Fig. 6 caption (`text`, file `parsed/paper.md`)
> the UCI Census dataset. Distribution distance is used to group the features. The label
- **Location:** References, reference [164] (`text`, file `parsed/paper.md`)
> [164] R. Kohavi, B. Becker, UCI machine learning repository: Adult data set, 1996,
- **Location:** References, reference [164] (`text`, file `parsed/paper.md`)
> URL https://archive.ics.uci.edu/ml/datasets/Adult.

**Math / Logic Trace:**

Source dataset cited in the paper: 32561 training + 16281 test = 48842 records, 14 features. Paper caption: 16282 training points and 9 features. 32561 - 16282 = 16279, and 16282 is 50.00% of 32561, so the caption matches neither the training set nor (being 1 more than) the test set. 14 - 9 = 5 features are missing from the caption count.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Fig. 6 caption says it displays all 16282 training data points and describes a feature as one out of the nine features in the UCI Census dataset. The dataset the paper itself cites for this example (reference [164], the UCI Adult dataset) contains 48842 records with 14 features, split into 32561 training records and 16281 test records. The caption figure of 16282 is therefore neither the full training set (it is short by 16279 records, almost exactly half) nor the test set (it is one more than 16281), and nine understates the 14 features by five. If a half-size subsample was intended, the caption does not say so. This does not change the paper's overall taxonomy, but the flagship data example misdescribes the data it is supposed to help readers understand.
  - **Anchor (Section 6.1, Fig. 6 caption, `text`, `parsed/paper.md`):**
    > of an adult as over 50K a year or not. (a) Display all 16282 training data points that
  - **Anchor (Section 6.1, Fig. 6 caption, `text`, `parsed/paper.md`):**
    > (c) The table displays one categorical (string) type feature out of the nine features in
  - **Anchor (Section 6.1, Fig. 6 caption, `text`, `parsed/paper.md`):**
    > the UCI Census dataset. Distribution distance is used to group the features. The label
  - **Anchor (References, reference [164], `text`, `parsed/paper.md`):**
    > [164] R. Kohavi, B. Becker, UCI machine learning repository: Adult data set, 1996,
  - **Anchor (References, reference [164], `text`, `parsed/paper.md`):**
    > URL https://archive.ics.uci.edu/ml/datasets/Adult.

### [MEDIUM] The Fig. 7 suggestion to drop capital gain contradicts the separation in the cited training data (`tkt_df86d20a3709`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Discussing the parallel-coordinates plot in Fig. 7, the paper says capital gain does not create separation boundaries in predicting the class and that this feature may be left out of the classification task. In the UCI Adult training data the paper cites for this example, people with capital gain above zero have income over 50K in 61.84 percent of cases, compared with 20.65 percent when capital gain is zero, almost a threefold difference. The reason the plot looks flat is that about 92 percent of records have capital gain exactly zero, so the mass of overlapping lines at zero hides the small nonzero group where the feature separates the classes well. Dropping the feature on the basis of that visual impression would discard real predictive information, which is the opposite of the careful data checking Section 6.1 recommends.

**Evidence Anchors:**
- **Location:** Section 6.1, Fig. 7 caption (`text`, file `parsed/paper.md`)
> a significant role in determining a given class. In the class prediction, the capital gain,
- **Location:** Section 6.1, Fig. 7 caption (`text`, file `parsed/paper.md`)
> on the other hand, does not create separation boundaries. Thus, this feature may be
- **Location:** Section 6.1, Fig. 7 caption (`text`, file `parsed/paper.md`)
> left out of the classification task. The green line represents the target value > 50K, and

**Math / Logic Trace:**

From the cited UCI Adult training file (32561 records): capital gain above zero occurs in 2712 records (8.33%), of which 1677 (61.84%) are over 50K; capital gain equal to zero occurs in 29849 records, of which 6164 (20.65%) are over 50K. The rates differ by 41.19 percentage points (ratio 2.99), so the feature does separate the classes once the dominant zero group is accounted for.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Discussing the parallel-coordinates plot in Fig. 7, the paper says capital gain does not create separation boundaries in predicting the class and that this feature may be left out of the classification task. In the UCI Adult training data the paper cites for this example, people with capital gain above zero have income over 50K in 61.84 percent of cases, compared with 20.65 percent when capital gain is zero, almost a threefold difference. The reason the plot looks flat is that about 92 percent of records have capital gain exactly zero, so the mass of overlapping lines at zero hides the small nonzero group where the feature separates the classes well. Dropping the feature on the basis of that visual impression would discard real predictive information, which is the opposite of the careful data checking Section 6.1 recommends.
  - **Anchor (Section 6.1, Fig. 7 caption, `text`, `parsed/paper.md`):**
    > a significant role in determining a given class. In the class prediction, the capital gain,
  - **Anchor (Section 6.1, Fig. 7 caption, `text`, `parsed/paper.md`):**
    > on the other hand, does not create separation boundaries. Thus, this feature may be
  - **Anchor (Section 6.1, Fig. 7 caption, `text`, `parsed/paper.md`):**
    > left out of the classification task. The green line represents the target value > 50K, and

### [MEDIUM] Table 2 gives guiding questions for only three of the four proposed parts (`tkt_537eaec3ffd5`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 4 proposes four parts (data, model, post-hoc, and assessment of explanations) and says considering only one may leave the audience with an inadequate understanding. Table 2 then operationalizes that framework with numbered guiding questions D1-D6, M1-M7 and P1-P7 for the first three parts, and the text confirms Table 2 summarizes questions for the first three axes only, deferring the fourth to Section 9. Section 9 discusses assessment qualities and methods, but it never supplies a parallel numbered set of assessment questions or a tick-mark mapping table like Tables 3, 4 and 6 for the other parts. The four-part framework is therefore applied unevenly: three parts get questions that papers can be mapped against, the fourth does not.

**Evidence Anchors:**
- **Location:** Section 4 Proposed XAI taxonomy (`text`, file `parsed/paper.md`)
> considering four axes in the typical AI pipeline: (i) data explainability,
- **Location:** Section 4 Proposed XAI taxonomy (`text`, file `parsed/paper.md`)
> (ii) model explainability, (iii) post-hoc explainability, and (iv) assessment of explainability. Considering only one of the above may leave the
- **Location:** Table 2 caption (`table`, file `parsed/paper.md`)
> A list of research questions that address several levels/axes of explanation.
- **Location:** Section 4, paragraph following Table 2 (`text`, file `parsed/paper.md`)
> research. Table 2 summarizes the research questions for the first three
- **Location:** Section 4, paragraph following Table 2 (`text`, file `parsed/paper.md`)
> axes of explainability. The fourth axis is distinct from the others yet

**Math / Logic Trace:**

Table 2 lists 6 data questions (D1-D6), 7 model questions (M1-M7) and 7 post-hoc questions (P1-P7), 20 in total, and 0 numbered assessment questions. The surrounding text confirms the table covers the first three of the four proposed parts only.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 4 proposes four parts (data, model, post-hoc, and assessment of explanations) and says considering only one may leave the audience with an inadequate understanding. Table 2 then operationalizes that framework with numbered guiding questions D1-D6, M1-M7 and P1-P7 for the first three parts, and the text confirms Table 2 summarizes questions for the first three axes only, deferring the fourth to Section 9. Section 9 discusses assessment qualities and methods, but it never supplies a parallel numbered set of assessment questions or a tick-mark mapping table like Tables 3, 4 and 6 for the other parts. The four-part framework is therefore applied unevenly: three parts get questions that papers can be mapped against, the fourth does not.
  - **Anchor (Section 4 Proposed XAI taxonomy, `text`, `parsed/paper.md`):**
    > considering four axes in the typical AI pipeline: (i) data explainability,
  - **Anchor (Section 4 Proposed XAI taxonomy, `text`, `parsed/paper.md`):**
    > (ii) model explainability, (iii) post-hoc explainability, and (iv) assessment of explainability. Considering only one of the above may leave the
  - **Anchor (Table 2 caption, `table`, `parsed/paper.md`):**
    > A list of research questions that address several levels/axes of explanation.
  - **Anchor (Section 4, paragraph following Table 2, `text`, `parsed/paper.md`):**
    > research. Table 2 summarizes the research questions for the first three
  - **Anchor (Section 4, paragraph following Table 2, `text`, `parsed/paper.md`):**
    > axes of explainability. The fourth axis is distinct from the others yet

### [MEDIUM] Section 6.6 on physics-informed networks is absent from the Section 6 introduction and sits under the wrong heading (`tkt_a57550281e5c`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The introduction to Section 6 names five aspects of data explainability, ending with knowledge graphs, and Sections 6.1 to 6.5 follow that list. Section 6.6, on physics-informed neural networks, appears afterwards under the same data-explainability heading, is not in the introductory list, and describes incorporating physical rules and constraints into the architecture of a neural network, which is a model-design topic of the kind Section 7.4 treats under architectural adjustments. Its papers (references [179]-[182]) are also absent from Table 3. A reader following the proposed four-part framework cannot tell whether this material belongs with data explanations or with model explanations, which undercuts the taxonomy's purpose of placing each topic in its proper part.

**Evidence Anchors:**
- **Location:** Section 6, introduction (`text`, file `parsed/paper.md`)
> The main aspects to consider are: Exploratory Data Analysis (EDA),
- **Location:** Section 6, introduction (`text`, file `parsed/paper.md`)
> explainable feature engineering, dataset description standardization,
- **Location:** Section 6, introduction (`text`, file `parsed/paper.md`)
> dataset summarizing methodologies, and knowledge graphs.
- **Location:** Section 6.6 heading (`text`, file `parsed/paper.md`)
> ### 6.6. Physics-informed neural network
- **Location:** Section 6.6, first paragraph (`text`, file `parsed/paper.md`)
> A class of neural networks known as physics-informed neural network incorporates physical rules and constraints into the architecture
- **Location:** Section 7.4 heading (`text`, file `parsed/paper.md`)
> ### 7.4. Explainability through architectural adjustments

**Math / Logic Trace:**

The Section 6 introduction lists 5 aspects and Sections 6.1-6.5 match them one-for-one. Section 6.6 adds a 6th subsection that is in neither the list nor Table 3 (which ends at reference [163], before the Section 6.6 references [179]-[182]), and its opening sentence describes changing network architecture, the topic of Section 7.4, rather than explaining training data.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The introduction to Section 6 names five aspects of data explainability, ending with knowledge graphs, and Sections 6.1 to 6.5 follow that list. Section 6.6, on physics-informed neural networks, appears afterwards under the same data-explainability heading, is not in the introductory list, and describes incorporating physical rules and constraints into the architecture of a neural network, which is a model-design topic of the kind Section 7.4 treats under architectural adjustments. Its papers (references [179]-[182]) are also absent from Table 3. A reader following the proposed four-part framework cannot tell whether this material belongs with data explanations or with model explanations, which undercuts the taxonomy's purpose of placing each topic in its proper part.
  - **Anchor (Section 6, introduction, `text`, `parsed/paper.md`):**
    > The main aspects to consider are: Exploratory Data Analysis (EDA),
  - **Anchor (Section 6, introduction, `text`, `parsed/paper.md`):**
    > explainable feature engineering, dataset description standardization,
  - **Anchor (Section 6, introduction, `text`, `parsed/paper.md`):**
    > dataset summarizing methodologies, and knowledge graphs.
  - **Anchor (Section 6.6 heading, `text`, `parsed/paper.md`):**
    > ### 6.6. Physics-informed neural network
  - **Anchor (Section 6.6, first paragraph, `text`, `parsed/paper.md`):**
    > A class of neural networks known as physics-informed neural network incorporates physical rules and constraints into the architecture
  - **Anchor (Section 7.4 heading, `text`, `parsed/paper.md`):**
    > ### 7.4. Explainability through architectural adjustments

### [LOW] The Table 3 caption calls the data questions model-explainability questions (`tkt_142f8a309842`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The caption of Table 3 describes its columns as questions D1 to D6 about model explainability. In Table 2 the D questions are the data-explainability questions, and Section 6 introduces Table 3 as listing publications on data explainability and going through the aspects of data explainability. The column headings D1-D6 make the intended meaning recoverable, so this is a localized labelling error, but in a paper whose central contribution is separating data explanations from model explanations, mislabelling the data table as the model table in its caption is confusing.

**Evidence Anchors:**
- **Location:** Table 3 caption (`table`, file `parsed/paper.md`)
> Publications in the literature regarding questions {D1, ... , D6} about model explainability, as described in Table 2.
- **Location:** Section 6, introduction (`text`, file `parsed/paper.md`)
> The main publications related to data explainability are listed in
- **Location:** Section 6, introduction (`text`, file `parsed/paper.md`)
> Table 3. This table goes through each of the aspects of data explainability that make up the following subsections. As we will discuss below,

**Math / Logic Trace:**

Table 2 defines D1-D6 under data explainability, M1-M7 under model explainability and P1-P7 under post-hoc explainability. The Table 3 caption pairs the D labels with the words model explainability, while the Section 6 text that introduces the same table pairs it with data explainability. One of the two descriptions must be wrong, and the D/M/P labelling in Table 2 shows it is the caption wording that is wrong.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The caption of Table 3 describes its columns as questions D1 to D6 about model explainability. In Table 2 the D questions are the data-explainability questions, and Section 6 introduces Table 3 as listing publications on data explainability and going through the aspects of data explainability. The column headings D1-D6 make the intended meaning recoverable, so this is a localized labelling error, but in a paper whose central contribution is separating data explanations from model explanations, mislabelling the data table as the model table in its caption is confusing.
  - **Anchor (Table 3 caption, `table`, `parsed/paper.md`):**
    > Publications in the literature regarding questions {D1, ... , D6} about model explainability, as described in Table 2.
  - **Anchor (Section 6, introduction, `text`, `parsed/paper.md`):**
    > The main publications related to data explainability are listed in
  - **Anchor (Section 6, introduction, `text`, `parsed/paper.md`):**
    > Table 3. This table goes through each of the aspects of data explainability that make up the following subsections. As we will discuss below,


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
