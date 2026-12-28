# Audit Report: An effective blended online teaching and learning strategy during the COVID-19 pandemic

## Executive Summary

- **Paper ID:** `10_1016_j_ece_2021_01_012_091f998237`
- **Status:** `completed`
- **Authors:** Lorico DS. Lapitan, Cristina E. Tiangco, Divine Angela G. Sumalinog, Noel S. Sabarillo, Joey Mark S. Diaz
- **Year:** 2021
- **Venue:** Education for Chemical Engineers
- **Discipline:** Social Sciences
- **DOI:** `10.1016/j.ece.2021.01.012`
- **PMCID:** `PMC7847201`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Post-course Likert survey (N=91 CHE 211, N=77 CHE 216) and historical cohort grade comparison (online n=98 vs face-to-face n=121) using Welch t-test and ANOVA
- **Generated At:** 2026-12-28 21:53:24 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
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

- **`C1`** [Section 3.2.2 (Asynchronous teaching and learning), Table 3] (Tables: tbl0015): Pre-recorded lecture videos in the DLPCA strategy were rated positively on 5-point Likert items (entries 3.1–3.10), with overall means of 4.00 for CHE 211 (N=91) and 4.24 for CHE 216 (N=77).
  > The mean of entries from 3.1–3.10 for CHE 211 and CHE 216 were calculated as 4.00 and 4.24, respectively.
- **`C2`** [Section 3.2.4.2 (Student survey on assessment and learning outcomes), Table 6] (Tables: tbl0030): Students agreed (CHE 211 mean=3.88) and strongly agreed (CHE 216 mean=4.48) that the adjusted SAQs and online exam strategy effectively assessed learning.
  > Overall, the majority of students in CHE 211(Mean = 3.88) students agree and CHE 216 (Mean = 4.48) students strongly agree that our self-assessment questions SAQs and exam strategy is sufficient and effective
- **`C3`** [Section 4.1 (Impact on student learning experience), Table 7] (Tables: tbl0035): Overall student satisfaction and DLPCA structure ratings (entries 7.1–7.7) averaged 4.23 for CHE 211 and 4.53 for CHE 216.
  > The overall mean of entries from 7.1–7.7 for CHE 211 and CHE 216 were calculated as 4.23 and 4.53, respectively.
- **`C4`** [Section 4.5 (Impact on student performance), Table 4, Figure 6] (Tables: tbl0020): In CHE 211, online grades (n=98) were significantly higher than prior face-to-face grades (n=121; failing rate 4.1% vs 18.2%, Welch t-test p=0.0002962 and p=0.00306), despite changed grading weights (SAQs 10%->30%, cumulative prelim/final removed) and dropping LO6.
  > To further verify the observed changes from the grade distributions between online and face-to-face, Welch t-test was used to analyse the data. Results (p = 0.0002962 and p = 0.00306) showed that online grades are indeed higher than face-to-face grades

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [MEDIUM] Online vs face-to-face grade comparison is confounded by altered grading weights, dropped LO6, and missing t-test details (`tkt_6a7a35a997d2`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Section 4.5 attributes improved CHE 211 grade distributions (online n=98 vs prior-year face-to-face n=121; failing rate 4.1% vs 18.2%) to the DLPCA strategy and cites two Welch t-test p-values (p=0.0002962 and p=0.00306). However, Section 3.2.4.1 and Table 4 show major concurrent changes in assessment design: SAQs tripled from 10% to 30% of the final grade, cumulative preliminary (25%) and final (25%) exams were eliminated, and LO6 (instrumental methods of analysis) was not delivered or assessed during the online term. In addition, the main text omits Welch t-test statistics (t, df, means/SDs) and does not specify which comparison each p-value corresponds to.

**Evidence Anchors:**
- **Location:** Section 4.5 (Impact on student performance) (`text`, file `parsed/paper.md`)
> To further verify the observed changes from the grade distributions between online and face-to-face, Welch t-test was used to analyse the data. Results (p = 0.0002962 and p = 0.00306) showed that online grades are indeed higher than face-to-face grades (Supplemental Information 10, SI-10).
- **Location:** Section 3.2.4.1 (Change in course assessments and alignment with LOs) (`text`, file `parsed/paper.md`)
> The assessments with their corresponding weightings to the final grade before COVID-19 special term (AY 2018–2019) include quizzes (40 %), SAQs (10 %), preliminary exam (25 %) and final exam (25 %). However, assessments during COVID-19 special term (AY of 2019–2020) only included exams (70 %) and SAQs (30 %).
- **Location:** Table 4 (CHE 211 LO Alignment) (`table`, file `parsed/tables/tbl0020.json`)
> LO6. Differentiate and describe the operation of some instrumental methods of analysis.

**Math / Logic Trace:**

1. Assessment weightings shifted from 40% quizzes + 10% SAQs + 25% prelim + 25% final (pre-COVID) to 70% module exams + 30% SAQs (online), eliminating high-stakes cumulative exams and tripling the weight of take-home SAQs (which Section 4.6 notes 'all students completed... properly'). 2. Table 4 shows LO6 was delivered and assessed in Quiz 4/Final Exam pre-COVID, but marked 'not delivered' (⊘) and unassessed online. 3. Grade shifts between cohorts (AY 2018–2019 vs 2019–2020) are therefore severely confounded and cannot isolate the causal effect of DLPCA. 4. Reporting two p-values without t-statistics, degrees of freedom, group means/SDs, or labels prevents independent verification in the main text.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Section 4.5 attributes improved CHE 211 grade distributions (online n=98 vs prior-year face-to-face n=121; failing rate 4.1% vs 18.2%) to the DLPCA strategy and cites two Welch t-test p-values (p=0.0002962 and p=0.00306). However, Section 3.2.4.1 and Table 4 show major concurrent changes in assessment design: SAQs tripled from 10% to 30% of the final grade, cumulative preliminary (25%) and final (25%) exams were eliminated, and LO6 (instrumental methods of analysis) was not delivered or assessed during the online term. In addition, the main text omits Welch t-test statistics (t, df, means/SDs) and does not specify which comparison each p-value corresponds to.
  - **Anchor (Section 4.5 (Impact on student performance), `text`, `parsed/paper.md`):**
    > To further verify the observed changes from the grade distributions between online and face-to-face, Welch t-test was used to analyse the data. Results (p = 0.0002962 and p = 0.00306) showed that online grades are indeed higher than face-to-face grades (Supplemental Information 10, SI-10).
  - **Anchor (Section 3.2.4.1 (Change in course assessments and alignment with LOs), `text`, `parsed/paper.md`):**
    > The assessments with their corresponding weightings to the final grade before COVID-19 special term (AY 2018–2019) include quizzes (40 %), SAQs (10 %), preliminary exam (25 %) and final exam (25 %). However, assessments during COVID-19 special term (AY of 2019–2020) only included exams (70 %) and SAQs (30 %).
  - **Anchor (Table 4 (CHE 211 LO Alignment), `table`, `parsed/tables/tbl0020.json`):**
    > LO6. Differentiate and describe the operation of some instrumental methods of analysis.
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in Section 3.2.4.1, Table 4, and Section 4.5: although the authors briefly acknowledge that 'the assessment weightings were different in the face-to-face and online semester', they immediately conclude from two unlabeled Welch t-test p-values (no t, df, means, or SDs in text) that 'online grades are indeed higher than face-to-face grades' and attribute the lower failing rate (4.1% vs 18.2%) to DLPCA. Tripling SAQ weight (10% -> 30%), eliminating cumulative prelim/final exams (50% combined), and dropping LO6 severely confound this historical cohort comparison.
  - **Anchor (Section 4.5 (Impact on student performance), `text`, `parsed/paper.md`):**
    > To further verify the observed changes from the grade distributions between online and face-to-face, Welch t-test was used to analyse the data. Results (p = 0.0002962 and p = 0.00306) showed that online grades are indeed higher than face-to-face grades (Supplemental Information 10, SI-10).

### [LOW] Reported Table 7 overall means (4.23 and 4.53) disagree with arithmetic means of entries 7.1–7.7 (4.30 and 4.51) (`tkt_a00816800f57`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Section 4.1 reports individual means for Table 7 entries 7.1–7.7 for CHE 211 ([4.47, 4.63, 4.11, 4.32, 4.27, 4.42, 3.91]) and CHE 216 ([4.70, 4.65, 4.65, 4.48, 4.29, 4.35, 4.48]), then reports overall means of 4.23 and 4.53. The exact arithmetic means are 4.304 (4.30, shifting CHE 211 across Table 1's 4.20 threshold into 'Strongly agree') and 4.514 (4.51). By contrast, Table 6 overall means match the text exactly (3.885 -> 3.88; 4.482 -> 4.48).

**Evidence Anchors:**
- **Location:** Section 4.1 (Impact on student learning experience), Table 7 (`text`, file `parsed/paper.md`)
> The overall mean of entries from 7.1–7.7 for CHE 211 and CHE 216 were calculated as 4.23 and 4.53, respectively.

**Math / Logic Trace:**

CHE 211: (4.47+4.63+4.11+4.32+4.27+4.42+3.91)/7 = 30.13/7 = 4.3043 (rounds to 4.30) vs reported 4.23 (diff = -0.0743). CHE 216: (4.70+4.65+4.65+4.48+4.29+4.35+4.48)/7 = 31.60/7 = 4.5143 (rounds to 4.51) vs reported 4.53 (diff = +0.0157). Note Table 7 is embedded as an image in the XML, and the text also mislabels entry 7.2 as 'entry 5.2'.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_lapitan.py
```
- **Observed Summary:** CHE 211 Table 7 mean is 4.3043 vs reported 4.23 (-0.0743); CHE 216 is 4.5143 vs reported 4.53 (+0.0157).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Section 4.1 reports individual means for Table 7 entries 7.1–7.7 for CHE 211 ([4.47, 4.63, 4.11, 4.32, 4.27, 4.42, 3.91]) and CHE 216 ([4.70, 4.65, 4.65, 4.48, 4.29, 4.35, 4.48]), then reports overall means of 4.23 and 4.53. The exact arithmetic means are 4.304 (4.30, shifting CHE 211 across Table 1's 4.20 threshold into 'Strongly agree') and 4.514 (4.51). By contrast, Table 6 overall means match the text exactly (3.885 -> 3.88; 4.482 -> 4.48).
  - **Anchor (Section 4.1 (Impact on student learning experience), Table 7, `text`, `parsed/paper.md`):**
    > The overall mean of entries from 7.1–7.7 for CHE 211 and CHE 216 were calculated as 4.23 and 4.53, respectively.
  - **Verification Command (`analysis`):** `python3 verify_lapitan.py` (exit `0` — CHE 211 Table 7 mean is 4.3043 vs reported 4.23 (-0.0743); CHE 216 is 4.5143 vs reported 4.53 (+0.0157).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified from the seven item means reported in Section 4.1: CHE 211 entries 7.1–7.7 average to 4.3043 (4.30) vs reported 4.23 (-0.0743 discrepancy), and CHE 216 averages to 4.5143 (4.51) vs reported 4.53 (+0.0157). By contrast, Table 6's overall means reproduce exactly (3.885 -> 3.88; 4.482 -> 4.48). Confirmed minor arithmetic/reporting inconsistency.
  - **Anchor (Section 4.1 (Impact on student learning experience), Table 7, `text`, `parsed/paper.md`):**
    > The overall mean of entries from 7.1–7.7 for CHE 211 and CHE 216 were calculated as 4.23 and 4.53, respectively.
  - **Verification Command (`analysis`):** `python3 verify_lapitan.py` (exit `0` — CHE 211 Table 7 mean = 4.3043 vs 4.23; CHE 216 = 4.5143 vs 4.53.)

### [LOW] Two reported agreement percentages (83.81% at N=77; 86% at N=91) are impossible for integer counts (`tkt_f343ff947090`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** With N=77 for CHE 216, adjacent integer percentages around 83.81% are 64/77=83.12% and 65/77=84.42% (minimum gap 0.61 percentage points). With N=91 for CHE 211, adjacent integer percentages around 86% are 78/91=85.71% and 79/91=86.81% (minimum gap 0.29 percentage points). Neither discrepancy can be explained by summing two 1-decimal rounded sub-percentages (max error ±0.10 pp).

**Evidence Anchors:**
- **Location:** Section 3.2.2 (Asynchronous teaching and learning) (`text`, file `parsed/paper.md`)
> The students in CHE 211 (73.7 %7) and CHE 216 (83.81 %) also agree that they can give an overview of the topic after watching the lecture video (entry 3.8).
- **Location:** Section 3.2.2 (Asynchronous teaching and learning) (`text`, file `parsed/paper.md`)
> Majority of respondents in CHE 211 (86 %) and CHE 216 (92.2 %) also agree that theories and concepts in the lecture videos were clearly presented in the video (entry 3.4).

**Math / Logic Trace:**

For N=77, 64/77=83.117% and 65/77=84.416%, so 83.81% is 0.61 pp away from the nearest integer ratio. For N=91, 78/91=85.714% and 79/91=86.813%, so 86.0% is 0.29 pp away from the nearest integer ratio. Note that 86% rounded to integer could represent 78/91=85.71% rounded to nearest whole percent, whereas 83.81% (2 decimal places) cannot.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_lapitan.py
```
- **Observed Summary:** Confirmed minimum gap of 0.61 pp for 83.81% (N=77) and 0.29 pp for 86.0% (N=91).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** With N=77 for CHE 216, adjacent integer percentages around 83.81% are 64/77=83.12% and 65/77=84.42% (minimum gap 0.61 percentage points). With N=91 for CHE 211, adjacent integer percentages around 86% are 78/91=85.71% and 79/91=86.81% (minimum gap 0.29 percentage points). Neither discrepancy can be explained by summing two 1-decimal rounded sub-percentages (max error ±0.10 pp).
  - **Anchor (Section 3.2.2 (Asynchronous teaching and learning), `text`, `parsed/paper.md`):**
    > The students in CHE 211 (73.7 %7) and CHE 216 (83.81 %) also agree that they can give an overview of the topic after watching the lecture video (entry 3.8).
  - **Anchor (Section 3.2.2 (Asynchronous teaching and learning), `text`, `parsed/paper.md`):**
    > Majority of respondents in CHE 211 (86 %) and CHE 216 (92.2 %) also agree that theories and concepts in the lecture videos were clearly presented in the video (entry 3.4).
  - **Verification Command (`analysis`):** `python3 verify_lapitan.py` (exit `0` — Confirmed minimum gap of 0.61 pp for 83.81% (N=77) and 0.29 pp for 86.0% (N=91).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified: 83.81% at N=77 (reported to 2 decimal places for CHE 216 entry 3.8) is mathematically impossible for any integer numerator (64/77=83.12%, 65/77=84.42%; min gap 0.61 pp, well beyond any rounding of sub-percentages). Note that '86 %' at N=91 for CHE 211 entry 3.4 could reflect 78/91=85.71% rounded to the nearest integer, so 83.81% is the unambiguous error. Confirmed minor error.
  - **Anchor (Section 3.2.2 (Asynchronous teaching and learning), `text`, `parsed/paper.md`):**
    > The students in CHE 211 (73.7 %7) and CHE 216 (83.81 %) also agree that they can give an overview of the topic after watching the lecture video (entry 3.8).
  - **Verification Command (`analysis`):** `python3 verify_lapitan.py` (exit `0` — 83.81% at N=77 has min gap 0.61 pp to nearest integer ratio (64/77=83.12%, 65/77=84.42%).)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
