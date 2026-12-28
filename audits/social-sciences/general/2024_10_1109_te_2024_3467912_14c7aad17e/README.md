# Audit Report: An LLM-Driven Chatbot in Higher Education for Databases and Information Systems

## Executive Summary

- **Paper ID:** `10_1109_te_2024_3467912_14c7aad17e`
- **Status:** `completed`
- **Authors:** Alexander Tobias Neumann, Yue Yin, Sulayman K. Sowe, Stefan Decker, Matthias Jarke
- **Year:** 2024
- **Venue:** IEEE Transactions on Education
- **Discipline:** Social Sciences
- **DOI:** `10.1109/te.2024.3467912`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Uncontrolled descriptive evaluation / survey of an LLM-RAG chatbot (MoodleBot) with no reported raw data, confusion matrix, or statistical tests
- **Generated At:** 2026-12-28 21:55:12 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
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

- **`C1`** [Abstract]: The Abstract reports an 88% success rate/accuracy in helping with course-related tasks, with 46 participants and 30 completing the TAM questionnaire.
  > The study included 46 participants and 30 of them filled out the TAM questionnaire. Results: LLM-based chatbots such as MoodleBot can improve the teaching and learning experience significantly. The success rate of help with course-related tasks (88%) was high in this study.
- **`C2`** [Section A. Experimental Results (Percentage-Based Analysis)]: Section A (Experimental Results) reports 91% overall response accuracy, 87% recall, 90% precision, 85% student satisfaction, and a 40% reduction in instructor burden.
  > The overall response accuracy is 91% which suggests the Retrieval-Augmented Generation architecture provides a grounded answer in the course material. The high recall (87%) and precision (90%) indicate good retrieval performance. The chatbot was well received, with an 85% student satisfaction percentage. Also the technology reduced the burden on the instructors by 40% showing its capability of automating the repetitive questions.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [CRITICAL] Abstract claims 88% task accuracy while Results claims 91% overall accuracy with zero denominators or TAM results (`tkt_580be5abf8aa`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The Abstract reports a 'success rate of help with course-related tasks (88%)' and states that 46 students participated with 30 completing the TAM questionnaire. However, Section A (Experimental Results) reports 'overall response accuracy is 91%', 87% recall, 90% precision, 85% student satisfaction, and a 40% reduction in instructor burden, with zero tables, zero counts/denominators, zero mention of the 46 participants or 30 TAM responses, and no explanation reconciling 88% vs 91%.

**Evidence Anchors:**
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> The study included 46 participants and 30 of them filled out the TAM questionnaire. Results: LLM-based chatbots such as MoodleBot can improve the teaching and learning experience significantly. The success rate of help with course-related tasks (88%) was high in this study.
- **Location:** Section A. Experimental Results (Percentage-Based Analysis) (`text`, file `parsed/paper.md`)
> The overall response accuracy is 91% which suggests the Retrieval-Augmented Generation architecture provides a grounded answer in the course material. The high recall (87%) and precision (90%) indicate good retrieval performance. The chatbot was well received, with an 85% student satisfaction percentage. Also the technology reduced the burden on the instructors by 40% showing its capability of automating the repetitive questions.

**Math / Logic Trace:**

The Abstract reports 88% accuracy while Section A reports 91% overall response accuracy (a 3-percentage-point discrepancy) without defining a separate metric or task subset. Moreover, Section A provides no numerator/denominator, no confusion matrix, no F1-score despite listing F1 as a metric in Section V.D, and zero data from the 46 participants / 30 TAM respondents promised in the Abstract.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The Abstract reports a 'success rate of help with course-related tasks (88%)' and states that 46 students participated with 30 completing the TAM questionnaire. However, Section A (Experimental Results) reports 'overall response accuracy is 91%', 87% recall, 90% precision, 85% student satisfaction, and a 40% reduction in instructor burden, with zero tables, zero counts/denominators, zero mention of the 46 participants or 30 TAM responses, and no explanation reconciling 88% vs 91%.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > The study included 46 participants and 30 of them filled out the TAM questionnaire. Results: LLM-based chatbots such as MoodleBot can improve the teaching and learning experience significantly. The success rate of help with course-related tasks (88%) was high in this study.
  - **Anchor (Section A. Experimental Results (Percentage-Based Analysis), `text`, `parsed/paper.md`):**
    > The overall response accuracy is 91% which suggests the Retrieval-Augmented Generation architecture provides a grounded answer in the course material. The high recall (87%) and precision (90%) indicate good retrieval performance. The chatbot was well received, with an 85% student satisfaction percentage. Also the technology reduced the burden on the instructors by 40% showing its capability of automating the repetitive questions.
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed verbatim. The Abstract states an 88% success rate with 46 participants and 30 TAM respondents, while Section A reports 91% accuracy, 87% recall, 90% precision, 85% satisfaction, and 40% workload reduction with zero denominators, zero tables, no F1-score, and no TAM results.

### [HIGH] Fetched PDF (IJCRT2606744.pdf) has completely different authors and institution than DOI metadata (`tkt_0a492d5db63e`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The paper metadata attributes this work to Alexander Tobias Neumann, Yue Yin, Sulayman K. Sowe, Stefan Decker, and Matthias Jarke (IEEE Transactions on Education, 2024). However, the downloaded PDF (from ijcrt.org, IJCRT2606744.pdf) lists five completely different authors at Avanthi Institute of Engineering and Technology, while paraphrasing the exact IEEE Abstract (including 'MoodleBot', '46 participants', '30 TAM', and '88% accuracy').

**Evidence Anchors:**
- **Location:** Title header / Author block (`text`, file `parsed/paper.md`)
> 1Dr. N. RAMANA REDDY, 2BILLINGI PRAVEEN KUMAR, 3DAMMALAPATI AJAY,
> 4AERRAM ABHIVARDHANREDDY, 5GAJJALA VAISHNAVI
> 1Associate Professor, 2,3,4,5UG STUDENT
> 1,2,3,4,5DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING(AI&ML)
> 1,2,3,4,5AVANTHI INSTITUTE OF ENGINEERING AND TECHNOLOGY

**Math / Logic Trace:**

Canonical metadata lists Neumann et al. (IEEE Transactions on Education, 2024), whereas the fetched PDF lists Dr. N. Ramana Reddy et al. (Avanthi Institute of Engineering and Technology, IJCRT). This mismatch prevents treating the PDF as an authoritative copy of the IEEE paper and is consistent with a paraphrased duplicate/plagiarized repost containing fabricated/unsupported summary percentages in Section A.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The paper metadata attributes this work to Alexander Tobias Neumann, Yue Yin, Sulayman K. Sowe, Stefan Decker, and Matthias Jarke (IEEE Transactions on Education, 2024). However, the downloaded PDF (from ijcrt.org, IJCRT2606744.pdf) lists five completely different authors at Avanthi Institute of Engineering and Technology, while paraphrasing the exact IEEE Abstract (including 'MoodleBot', '46 participants', '30 TAM', and '88% accuracy').
  - **Anchor (Title header / Author block, `text`, `parsed/paper.md`):**
    > 1Dr. N. RAMANA REDDY, 2BILLINGI PRAVEEN KUMAR, 3DAMMALAPATI AJAY,
    > 4AERRAM ABHIVARDHANREDDY, 5GAJJALA VAISHNAVI
    > 1Associate Professor, 2,3,4,5UG STUDENT
    > 1,2,3,4,5DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING(AI&ML)
    > 1,2,3,4,5AVANTHI INSTITUTE OF ENGINEERING AND TECHNOLOGY
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed verbatim. The fetched PDF (IJCRT2606744.pdf) lists completely different authors and institution from the DOI metadata (Neumann et al., IEEE Transactions on Education, 2024), while paraphrasing the exact IEEE Abstract.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
