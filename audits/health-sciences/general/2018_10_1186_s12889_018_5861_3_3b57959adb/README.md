# Audit Report: Stigma and intersectionality: a systematic review of systematic reviews across HIV/AIDS, mental illness, and physical disability

## Executive Summary

- **Paper ID:** `10_1186_s12889_018_5861_3_3b57959adb`
- **Status:** `completed`
- **Authors:** Fatimah Jackson-Best, Nancy C. Edwards
- **Year:** 2018
- **Venue:** BMC Public Health
- **Discipline:** Health Sciences
- **DOI:** `10.1186/s12889-018-5861-3`
- **PMCID:** `PMC6062983`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Systematic review of systematic reviews (Arksey & O'Malley framework adapted) searching 5 databases (MEDLINE, CINAHL, EMBASE, Cochrane, PsycINFO) from Jan 2005–Nov 2017 across HIV/AIDS, mental illness, and physical disability stigma.
- **Generated At:** 2026-12-28 22:22:24 UTC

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
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Results (sec:sec7, sec:sec10)] (Tables: tab1): Ninety-eight systematic reviews met inclusion criteria: 60 (61%) on mental illness, 34 (34%) on HIV/AIDS, 3 (3%) on physical disability, and 1 (1%) across all three conditions.
  > The majority of the reviews were disease specific, with the largest proportion found for mental illnesses (61%, n = 60), followed by HIV/AIDS (34%, n = 34); a smaller number of reviews were found for physical disability stigma (3%, n = 3). A single review (1%, n = 1) looked at stigma across all three health conditions [13] and included other stigmatized health conditions including leprosy, tuberculosis, and epilepsy.
- **`C2`** [Abstract; Results — Intersectionality (sec:sec13)]: Only 17% (n=13) of the 98 reviews used the concept and/or approach of intersectionality; 12 (92%) examined HIV/AIDS and 1 (8%) examined mental illness.
  > Our text search yielded 13 reviews (17%) whose authors had used an intersectional lens to analyze primary research studies. The majority of these reviews were found in the work on HIV/AIDS stigma (92%, n = 12); just one review of mental illness stigma (8%) used intersectionality.
- **`C3`** [Results — Sample characteristics (sec:sec11)]: PLWHA were the predominant population in HIV/AIDS stigma reviews (37%, n=22), and people with mental illness were predominant in mental illness reviews (50%, n=17).
  > For example, people living with HIV/AIDS (PLWHA) were most commonly included in primary research studies on HIV/AIDS stigma (37%, n = 22). In the reviews on mental illness stigma, the predominant study populations in the primary studies were people living with mental illness and mental healthcare consumers/users (50%, n = 17). There were three reviews in the physical disability stigma category: one examined people living with a physical disability (33%, n = 1), the second focused on those who interacted with people living with disabilities (33%, n = 1), and the third explored how disability has been considered in nursing and healthcare literature (33%, n = 1) [14].
- **`C4`** [Results — Types of systematic reviews (sec:sec9); Table 2] (Tables: tab2): Eight types of systematic reviews were found, led by integrative reviews (38%, n=37), quantitative without quality assessment (17%, n=17), meta-analysis (20%, n=20), and quantitative with quality assessment (19%, n=19).
  > In total, eight types of reviews were found (Table 2). The most frequent types were integrative reviews (38%, n = 37), followed by quantitative systematic reviews with no assessment of methodological quality (17%, n = 17), meta-analysis (20%, n = 20), and quantitative systematic reviews with an assessment of methodological quality (19%, n = 19). There were fewer than five reviews for each of the following categories: meta-ethnography (4%, n = 4), qualitative systematic reviews with an assessment of methodological quality (4%, n = 4), qualitative systematic reviews with no assessment of methodological quality (1%, n = 1), critical synthesis (1%, n = 1), scoping review (1%, n = 1), meta-study (1%, n = 1), and meta-ethnography combined with mixed methods review

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_47368cfd8690` | `sample_drift` | `HIGH` | sec:sec13 | max_N=22 | min_analysis_N=12 (-10, -45.5%) | Unexplained sample size drop from 22 (sec:sec11) to 12 (sec:sec13): drop of 10 observations (45.5%) with no nearby exclusion/attrition explanation. (`n = 22 (sec:sec11) -> n = 12 (sec:sec13)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [HIGH] Swapped denominators between HIV/AIDS (n=34) and mental illness (n=60) in sample characteristics (`tkt_ff420d51c67f`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Section sec:sec10 establishes that the review includes 60 mental illness reviews and 34 HIV/AIDS reviews. In the very next section (sec:sec11), the authors report 'people living with HIV/AIDS (PLWHA) were most commonly included in primary research studies on HIV/AIDS stigma (37%, n = 22)'—but 22/34 = 64.7%, whereas 22/60 = 36.7% (~37%). Immediately afterward, they report 'In the reviews on mental illness stigma, the predominant study populations ... (50%, n = 17)'—but 17/60 = 28.3%, whereas 17/34 = 50.0%. Both percentages were clearly divided by the other condition's denominator.

**Evidence Anchors:**
- **Location:** Results — Disease/condition focus (sec:sec10) (`text`, file `parsed/paper.md`)
> The majority of the reviews were disease specific, with the largest proportion found for mental illnesses (61%, n = 60), followed by HIV/AIDS (34%, n = 34); a smaller number of reviews were found for physical disability stigma (3%, n = 3). A single review (1%, n = 1) looked at stigma across all three health conditions [13] and included other stigmatized health conditions including leprosy, tuberculosis, and epilepsy.
- **Location:** Results — Sample characteristics (sec:sec11) (`text`, file `parsed/paper.md`)
> For example, people living with HIV/AIDS (PLWHA) were most commonly included in primary research studies on HIV/AIDS stigma (37%, n = 22). In the reviews on mental illness stigma, the predominant study populations in the primary studies were people living with mental illness and mental healthcare consumers/users (50%, n = 17). There were three reviews in the physical disability stigma category: one examined people living with a physical disability (33%, n = 1), the second focused on those who interacted with people living with disabilities (33%, n = 1), and the third explored how disability has been considered in nursing and healthcare literature (33%, n = 1) [14].

**Math / Logic Trace:**

HIV/AIDS reviews N=34: 22/34 = 64.71% (reported 37% = 22/60). Mental illness reviews N=60: 17/60 = 28.33% (reported 50% = 17/34). Absolute errors: -27.7 pp and +21.7 pp.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_stigma_math.py
```
- **Observed Summary:** Confirmed exact denominator swap between n=34 (HIV/AIDS) and n=60 (mental illness).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Section sec:sec10 establishes that the review includes 60 mental illness reviews and 34 HIV/AIDS reviews. In the very next section (sec:sec11), the authors report 'people living with HIV/AIDS (PLWHA) were most commonly included in primary research studies on HIV/AIDS stigma (37%, n = 22)'—but 22/34 = 64.7%, whereas 22/60 = 36.7% (~37%). Immediately afterward, they report 'In the reviews on mental illness stigma, the predominant study populations ... (50%, n = 17)'—but 17/60 = 28.3%, whereas 17/34 = 50.0%. Both percentages were clearly divided by the other condition's denominator.
  - **Anchor (Results — Disease/condition focus (sec:sec10), `text`, `parsed/paper.md`):**
    > The majority of the reviews were disease specific, with the largest proportion found for mental illnesses (61%, n = 60), followed by HIV/AIDS (34%, n = 34); a smaller number of reviews were found for physical disability stigma (3%, n = 3). A single review (1%, n = 1) looked at stigma across all three health conditions [13] and included other stigmatized health conditions including leprosy, tuberculosis, and epilepsy.
  - **Anchor (Results — Sample characteristics (sec:sec11), `text`, `parsed/paper.md`):**
    > For example, people living with HIV/AIDS (PLWHA) were most commonly included in primary research studies on HIV/AIDS stigma (37%, n = 22). In the reviews on mental illness stigma, the predominant study populations in the primary studies were people living with mental illness and mental healthcare consumers/users (50%, n = 17). There were three reviews in the physical disability stigma category: one examined people living with a physical disability (33%, n = 1), the second focused on those who interacted with people living with disabilities (33%, n = 1), and the third explored how disability has been considered in nursing and healthcare literature (33%, n = 1) [14].
  - **Verification Command (`analysis`):** `python3 verify_stigma_math.py` (exit `0` — Confirmed exact denominator swap between n=34 (HIV/AIDS) and n=60 (mental illness).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified with verify_stigma_math.py against the Abstract and Results. All three errors are indisputable mathematical discrepancies (two major affecting headline/subgroup proportions, one minor review-type double-count). Forensics sample_drift flag correctly dismissed.

### [MEDIUM] Headline intersectionality prevalence miscalculated: 13/98 is 13.3%, not 17% (`tkt_95dfd33c7c6b`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The Abstract highlights that 'Only 17% of reviews used the concept and/or approach of intersectionality', and Results explicitly writes '13 reviews (17%)'. Dividing 13 by the total sample of 98 gives 13.27% (rounds to 13%), not 17% (which would require ~17 reviews). This overstates one of the review's headline quantitative findings by 3.73 percentage points.

**Evidence Anchors:**
- **Location:** Abstract — Results (`text`, file `parsed/paper.md`)
> Only 17% of reviews used the concept and/or approach of intersectionality; all but one of these reviews examined HIV/AIDS.
- **Location:** Results — Intersectionality (sec:sec13) (`text`, file `parsed/paper.md`)
> Our text search yielded 13 reviews (17%) whose authors had used an intersectional lens to analyze primary research studies. The majority of these reviews were found in the work on HIV/AIDS stigma (92%, n = 12); just one review of mental illness stigma (8%) used intersectionality.

**Math / Logic Trace:**

13 / 98 = 0.132653 -> 13.27% (rounds to 13%). Reported: 17%. Difference: +3.73 percentage points.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_stigma_math.py
```
- **Observed Summary:** Confirmed 13/98 = 13.27% vs reported 17% (error = +3.73 pp).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The Abstract highlights that 'Only 17% of reviews used the concept and/or approach of intersectionality', and Results explicitly writes '13 reviews (17%)'. Dividing 13 by the total sample of 98 gives 13.27% (rounds to 13%), not 17% (which would require ~17 reviews). This overstates one of the review's headline quantitative findings by 3.73 percentage points.
  - **Anchor (Abstract — Results, `text`, `parsed/paper.md`):**
    > Only 17% of reviews used the concept and/or approach of intersectionality; all but one of these reviews examined HIV/AIDS.
  - **Anchor (Results — Intersectionality (sec:sec13), `text`, `parsed/paper.md`):**
    > Our text search yielded 13 reviews (17%) whose authors had used an intersectional lens to analyze primary research studies. The majority of these reviews were found in the work on HIV/AIDS stigma (92%, n = 12); just one review of mental illness stigma (8%) used intersectionality.
  - **Verification Command (`analysis`):** `python3 verify_stigma_math.py` (exit `0` — Confirmed 13/98 = 13.27% vs reported 17% (error = +3.73 pp).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified with verify_stigma_math.py against the Abstract and Results. All three errors are indisputable mathematical discrepancies (two major affecting headline/subgroup proportions, one minor review-type double-count). Forensics sample_drift flag correctly dismissed.

### [LOW] Review-type counts sum to 106 (not 98) across 11 listed subcategories despite stating 'eight types' (`tkt_195b42ce2cfc`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In sec:sec9, the counts for the listed review categories are 37 + 17 + 20 + 19 + 4 + 4 + 1 + 1 + 1 + 1 + 1 = 106 (exceeding N=98 by 8, likely because combined systematic review + meta-analysis papers were double-counted without disclosure). Minor reporting discrepancy.

**Evidence Anchors:**
- **Location:** Results — Types of systematic reviews (sec:sec9) (`text`, file `parsed/paper.md`)
> In total, eight types of reviews were found (Table 2). The most frequent types were integrative reviews (38%, n = 37), followed by quantitative systematic reviews with no assessment of methodological quality (17%, n = 17), meta-analysis (20%, n = 20), and quantitative systematic reviews with an assessment of methodological quality (19%, n = 19). There were fewer than five reviews for each of the following categories: meta-ethnography (4%, n = 4), qualitative systematic reviews with an assessment of methodological quality (4%, n = 4), qualitative systematic reviews with no assessment of methodological quality (1%, n = 1), critical synthesis (1%, n = 1), scoping review (1%, n = 1), meta-study (1%, n = 1), and meta-ethnography combined with mixed methods review

**Math / Logic Trace:**

Sum of listed counts: 37+17+20+19+4+4+1+1+1+1+1 = 106. 106 - 98 = +8. Number of categories listed: 11 != 8.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_stigma_math.py
```
- **Observed Summary:** Confirmed 11 categories summing to 106 vs 98 total reviews.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In sec:sec9, the counts for the listed review categories are 37 + 17 + 20 + 19 + 4 + 4 + 1 + 1 + 1 + 1 + 1 = 106 (exceeding N=98 by 8, likely because combined systematic review + meta-analysis papers were double-counted without disclosure). Minor reporting discrepancy.
  - **Anchor (Results — Types of systematic reviews (sec:sec9), `text`, `parsed/paper.md`):**
    > In total, eight types of reviews were found (Table 2). The most frequent types were integrative reviews (38%, n = 37), followed by quantitative systematic reviews with no assessment of methodological quality (17%, n = 17), meta-analysis (20%, n = 20), and quantitative systematic reviews with an assessment of methodological quality (19%, n = 19). There were fewer than five reviews for each of the following categories: meta-ethnography (4%, n = 4), qualitative systematic reviews with an assessment of methodological quality (4%, n = 4), qualitative systematic reviews with no assessment of methodological quality (1%, n = 1), critical synthesis (1%, n = 1), scoping review (1%, n = 1), meta-study (1%, n = 1), and meta-ethnography combined with mixed methods review
  - **Verification Command (`analysis`):** `python3 verify_stigma_math.py` (exit `0` — Confirmed 11 categories summing to 106 vs 98 total reviews.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified with verify_stigma_math.py against the Abstract and Results. All three errors are indisputable mathematical discrepancies (two major affecting headline/subgroup proportions, one minor review-type double-count). Forensics sample_drift flag correctly dismissed.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
