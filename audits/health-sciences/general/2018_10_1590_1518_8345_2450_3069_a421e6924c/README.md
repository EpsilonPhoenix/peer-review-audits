# Audit Report: Obstetric violence in the daily routine of care and its characteristics

## Executive Summary

- **Paper ID:** `10_1590_1518_8345_2450_3069_a421e6924c`
- **Status:** `completed`
- **Authors:** Danúbia Mariane Barbosa Jardim, Celina Maria Módena
- **Year:** 2018
- **Venue:** Revista Latino-Americana de Enfermagem
- **Discipline:** Health Sciences
- **DOI:** `10.1590/1518-8345.2450.3069`
- **PMCID:** `PMC6280177`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Integrative literature review of 24 publications (2007-2017) across SciELO, VHL, CINAHL, MEDLINE, Scopus, and Web of Science with descriptive frequency synthesis.
- **Generated At:** 2026-12-28 22:17:39 UTC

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

- **`C1`** [Abstract; Method (sec:sec6)]: The final integrative review sample consists of 24 publications retained from 861 initially identified records (801 excluded on title/abstract screening, 60 full-text reviewed).
  > After the pre-selection and selection of
the material, 24 publications were retained and composed the final sample of this
review (Figure 1).
- **`C2`** [Results (sec:sec7)]: Of the 24 included publications, 80% were published in the last three years (2015: 40%, 2016: 28%, 2017: 12%), and 36% were in English, 28% in Spanish, and 36% in Portuguese.
  > The analysis of the data of the 24 publications included in this article revealed
that 80% of them had been published in the last three years - 2015 (40%); 2016
(28%); 2017 (12%) -, reflecting the contemporaneousness of OV and the emerging need
for this subject to be discussed on the world scenario. Regarding the language of
publication, 36% were published in English, 28% in Spanish and 36% in
Portuguese.
- **`C3`** [Results (sec:sec7)]: Geographically, 75% (18/24) were from Latin America, 4.2% (1/24) from Europe, 8.3% (2/24) from Africa, and 12.5% (3/24) from North America; 62.5% (15/24) were Level VI evidence and 37.5% (9/24) Level VII.
  > There was diversity as to the place of origin of the studies. It is noteworthy that
75% studies were from Latin American countries, with nine from Brazil, four from
Argentina, four from Venezuela and one from Mexico; 4.2% were carried out in Europe
(one study included six countries - Belgium, Iceland, Denmark, Estonia, Norway and
Sweden); 8.3% in Africa (one in Kenya and one in the Republic of South Africa); and
12.5% ​​in North America (three studies in the United States).
- **`C4`** [Results (sec:sec7)]: Study designs were reported as 32% quantitative, 32% qualitative, and 36% narrative-discursive.
  > Regarding the distribution of designs, 32% studies had a quantitative nature, 32% had
a qualitative nature and 36% were characterized as narrative-discursive. Regarding
the level of evidence, 62.5% of the publications were classified as level VI
(evidence derived from a single descriptive or qualitative study) and 37.5% as level
VII (evidence from opinion of authorities and/or expert committee reports).

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [HIGH] Publication year, language, and study design percentages are impossible for N=24 (exact multiples of 4% = k/25) (`tkt_ff9fb87eb881`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `grim_failure`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The Abstract, Method, and Results all state the review includes 24 publications. In Results, the geographic distribution (18/24=75%, 1/24=4.2%, 2/24=8.3%, 3/24=12.5%) and evidence-level distribution (15/24=62.5%, 9/24=37.5%) are exact for N=24. However, three complete mutually exclusive breakdowns in the same section are mathematically impossible as integer counts out of 24: (1) year of publication (80% last 3 years -> 24*0.80=19.2; 2015: 40% -> 9.6; 2016: 28% -> 6.72; 2017: 12% -> 2.88); (2) language (36% English -> 8.64; 28% Spanish -> 6.72; 36% Portuguese -> 8.64); and (3) study design (32% quantitative -> 7.68; 32% qualitative -> 7.68; 36% narrative-discursive -> 8.64). Every single one of those 10 percentages is an exact multiple of 4% (k/25): 20/25=80%, 10/25=40%, 7/25=28%, 3/25=12%; 9/25=36%, 7/25=28%, 9/25=36%; 8/25=32%, 8/25=32%, 9/25=36%. This indicates a hidden denominator shift (N=25 vs N=24) in the descriptive results.

**Evidence Anchors:**
- **Location:** Results (sec:sec7) (`text`, file `parsed/paper.md`)
> The analysis of the data of the 24 publications included in this article revealed
> that 80% of them had been published in the last three years - 2015 (40%); 2016
> (28%); 2017 (12%) -, reflecting the contemporaneousness of OV and the emerging need
> for this subject to be discussed on the world scenario. Regarding the language of
> publication, 36% were published in English, 28% in Spanish and 36% in
> Portuguese.
- **Location:** Results (sec:sec7) (`text`, file `parsed/paper.md`)
> Regarding the distribution of designs, 32% studies had a quantitative nature, 32% had
> a qualitative nature and 36% were characterized as narrative-discursive. Regarding
> the level of evidence, 62.5% of the publications were classified as level VI
> (evidence derived from a single descriptive or qualitative study) and 37.5% as level
> VII (evidence from opinion of authorities and/or expert committee reports).
- **Location:** Results (sec:sec7) (`text`, file `parsed/paper.md`)
> There was diversity as to the place of origin of the studies. It is noteworthy that
> 75% studies were from Latin American countries, with nine from Brazil, four from
> Argentina, four from Venezuela and one from Mexico; 4.2% were carried out in Europe
> (one study included six countries - Belgium, Iceland, Denmark, Estonia, Norway and
> Sweden); 8.3% in Africa (one in Kenya and one in the Republic of South Africa); and
> 12.5% ​​in North America (three studies in the United States).

**Math / Logic Trace:**

For N=24, the nearest integer fractions cannot round to 80% (19/24=79.17%), 40% (10/24=41.67%), 28% (7/24=29.17%), 36% (9/24=37.50%), or 32% (8/24=33.33%). All 10 percentages are exact k/25 values (multiples of 4%). By contrast, region and evidence-level percentages in the exact same section use N=24 (1/24=4.2%, 2/24=8.3%, 3/24=12.5%, 15/24=62.5%, 9/24=37.5%).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_grim_n24.py
```
- **Observed Summary:** Confirmed 9 of 10 year/language/design percentages fail GRIM for N=24, while all 10 are exact k/25 integer percentages.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The Abstract, Method, and Results all state the review includes 24 publications. In Results, the geographic distribution (18/24=75%, 1/24=4.2%, 2/24=8.3%, 3/24=12.5%) and evidence-level distribution (15/24=62.5%, 9/24=37.5%) are exact for N=24. However, three complete mutually exclusive breakdowns in the same section are mathematically impossible as integer counts out of 24: (1) year of publication (80% last 3 years -> 24*0.80=19.2; 2015: 40% -> 9.6; 2016: 28% -> 6.72; 2017: 12% -> 2.88); (2) language (36% English -> 8.64; 28% Spanish -> 6.72; 36% Portuguese -> 8.64); and (3) study design (32% quantitative -> 7.68; 32% qualitative -> 7.68; 36% narrative-discursive -> 8.64). Every single one of those 10 percentages is an exact multiple of 4% (k/25): 20/25=80%, 10/25=40%, 7/25=28%, 3/25=12%; 9/25=36%, 7/25=28%, 9/25=36%; 8/25=32%, 8/25=32%, 9/25=36%. This indicates a hidden denominator shift (N=25 vs N=24) in the descriptive results.
  - **Anchor (Results (sec:sec7), `text`, `parsed/paper.md`):**
    > The analysis of the data of the 24 publications included in this article revealed
    > that 80% of them had been published in the last three years - 2015 (40%); 2016
    > (28%); 2017 (12%) -, reflecting the contemporaneousness of OV and the emerging need
    > for this subject to be discussed on the world scenario. Regarding the language of
    > publication, 36% were published in English, 28% in Spanish and 36% in
    > Portuguese.
  - **Anchor (Results (sec:sec7), `text`, `parsed/paper.md`):**
    > Regarding the distribution of designs, 32% studies had a quantitative nature, 32% had
    > a qualitative nature and 36% were characterized as narrative-discursive. Regarding
    > the level of evidence, 62.5% of the publications were classified as level VI
    > (evidence derived from a single descriptive or qualitative study) and 37.5% as level
    > VII (evidence from opinion of authorities and/or expert committee reports).
  - **Anchor (Results (sec:sec7), `text`, `parsed/paper.md`):**
    > There was diversity as to the place of origin of the studies. It is noteworthy that
    > 75% studies were from Latin American countries, with nine from Brazil, four from
    > Argentina, four from Venezuela and one from Mexico; 4.2% were carried out in Europe
    > (one study included six countries - Belgium, Iceland, Denmark, Estonia, Norway and
    > Sweden); 8.3% in Africa (one in Kenya and one in the Republic of South Africa); and
    > 12.5% ​​in North America (three studies in the United States).
  - **Verification Command (`analysis`):** `python3 verify_grim_n24.py` (exit `0` — Confirmed 9 of 10 year/language/design percentages fail GRIM for N=24, while all 10 are exact k/25 integer percentages.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified with verify_grim_n24.py. The N=25 vs N=24 mismatch across year, language, and study design is mathematically irrefutable and affects 3 core descriptive summaries of the review. The discipline-share ticket is properly graded minor with the author-level denominator caveat noted.

### [LOW] Health Sciences author discipline percentages (53% physicians, 14% nurses) are inconsistent with N=24 (`tkt_9ed9c704ff1f`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `grim_failure`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Results states that 75% (18/24) of publications were from Health Sciences, broken down as 53% physicians, 14% nurses, and 8% obstetrician nurses. For N=24, 13/24 = 54.17% (not 53%) and 3/24 = 12.50% (not 14%), though 2/24 = 8.33% rounds to 8%. (Note: if these proportions were computed over individual authors rather than the 24 publications, non-multiples of 1/24 would be possible; however, the text presents 75% + 25% = 100% directly alongside the other N=24/25 publication breakdowns without stating a separate author-count denominator.)

**Evidence Anchors:**
- **Location:** Results (sec:sec7) (`text`, file `parsed/paper.md`)
> The authors of the publications belonged to two different areas of knowledge: 75%
> were professionals from the Health Sciences (53% physicians, 14% nurses, 8%
> obstetrician nurses) and 25% from the Social Sciences and Humanities (8% lawyers,
> 17% anthropologists).

**Math / Logic Trace:**

For N=24: 24 * 0.53 = 12.72 (13/24 = 54.17%, 12/24 = 50.00%); 24 * 0.14 = 3.36 (3/24 = 12.50%, 4/24 = 16.67%). Note 53 + 14 + 8 = 75%.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_grim_n24.py
```
- **Observed Summary:** Confirmed 53% and 14% fail GRIM for N=24 (and N=25).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Results states that 75% (18/24) of publications were from Health Sciences, broken down as 53% physicians, 14% nurses, and 8% obstetrician nurses. For N=24, 13/24 = 54.17% (not 53%) and 3/24 = 12.50% (not 14%), though 2/24 = 8.33% rounds to 8%. (Note: if these proportions were computed over individual authors rather than the 24 publications, non-multiples of 1/24 would be possible; however, the text presents 75% + 25% = 100% directly alongside the other N=24/25 publication breakdowns without stating a separate author-count denominator.)
  - **Anchor (Results (sec:sec7), `text`, `parsed/paper.md`):**
    > The authors of the publications belonged to two different areas of knowledge: 75%
    > were professionals from the Health Sciences (53% physicians, 14% nurses, 8%
    > obstetrician nurses) and 25% from the Social Sciences and Humanities (8% lawyers,
    > 17% anthropologists).
  - **Verification Command (`analysis`):** `python3 verify_grim_n24.py` (exit `0` — Confirmed 53% and 14% fail GRIM for N=24 (and N=25).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified with verify_grim_n24.py. The N=25 vs N=24 mismatch across year, language, and study design is mathematically irrefutable and affects 3 core descriptive summaries of the review. The discipline-share ticket is properly graded minor with the author-level denominator caveat noted.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
