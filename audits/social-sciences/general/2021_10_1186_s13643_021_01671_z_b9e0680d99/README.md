# Audit Report: How to properly use the PRISMA Statement

## Executive Summary

- **Paper ID:** `10_1186_s13643_021_01671_z_b9e0680d99`
- **Status:** `completed`
- **Authors:** Rafael Sarkis‐Onofre, Ferrán Catalá-López, Edoardo Aromataris, Craig S. Lockwood
- **Year:** 2021
- **Venue:** Systematic Reviews
- **Discipline:** Social Sciences
- **DOI:** `10.1186/s13643-021-01671-z`
- **PMCID:** `PMC8056687`
- **Paper Type:** `other`
- **Identification Strategy:** None applicable - non-empirical editorial guidance article with no sampling, intervention, comparison group, or causal identification strategy; arguments rest on cited reporting guidelines and illustrative examples
- **Generated At:** 2026-12-18 02:21:23 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 1 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 1 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Main Text (Editorial), p.1, paragraph defining the purpose of the PRISMA Statement and its extensions]: The PRISMA Statement and its extensions are a minimum set of recommendations primarily designed to encourage transparent and complete reporting of systematic reviews, i.e. a reporting road map, not a guideline for how to conduct a review.
  > The PRISMA Statement and its extensions are an
evidence-based, minimum set of recommendations designed primarily to encourage transparent and complete
reporting of SRs.
- **`C2`** [Main Text (Editorial), p.1, paragraph beginning 'Despite this clear and well-articulated intention' and the three following example quotations]: Inappropriate use of PRISMA is common in manuscripts received by Systematic Reviews, most frequently by using PRISMA as a methodological guideline for designing/conducting reviews and as a tool to assess methodological quality; three improper-use example phrases for PRISMA-ScR, PRISMA-P and quality assessment are given.
  > Despite this clear and well-articulated intention [2–5],
it is common for Systematic Reviews to receive manuscripts detailing the inappropriate use of the PRISMA
Statement and its extensions. Most frequently, improper
use appears with authors attempting to use the PRISMA
statement as a methodological guideline for the design
- **`C3`** [Main Text (Editorial), p.1-2, paragraph beginning 'Differences between the role of the PRISMA Statement to guide reporting versus guidelines detailing methodological conduct']: Reporting is distinguished from methodological conduct by example: PRISMA recommends reporting complete search strategies for all sources including filters and limits, but does not include recommendations for designing and conducting literature searches, for which Cochrane/JBI methodological guidelines should be used.
  > PRISMA Statement to guide reporting versus guidelines
detailing methodological conduct is readily illustrated
with the following example: the PRISMA Statement recommends that authors report their complete search
strategies for all databases, registers, and websites (including any filters and limits used), but it does not include recommendations for designing and conducting
literature searches [8].
- **`C4`** [Main Text (Editorial), p.2, paragraph beginning 'Systematic Reviews supports the complete and transparent reporting of research']: Systematic Reviews editors require submission of a populated checklist from the relevant reporting guideline (PRISMA or the most appropriate extension), and using PRISMA/checklists for protocols and completed reports is likely to show readers/reviewers what was done and found, optimize reporting quality and make peer review more efficient.
  > Systematic Reviews supports the complete and transparent reporting of research. The Editors require the
submission of a populated checklist from the relevant
reporting guidelines, including the PRISMA checklist or
the most appropriate PRISMA extension. Using the
PRISMA statement and its extensions to write protocols
or the completed review report, and completing the
PRISMA checklists are likely to let reviewers and readers
know what authors did and found, but also to optimize
the quality of reporting and make the peer review
process more efficient.
- **`C5`** [Main Text (Editorial), p.2, closing paragraph beginning 'With the release of a major update to PRISMA in 2021']: With the major PRISMA update released in 2021 (PRISMA 2020 and extensions as updated), appropriate use of the updated statement will be an essential requirement for review-based submissions to the journal.
  > With the release of a major update to PRISMA in
2021, the appropriate use of the updated PRISMA Statement (and its extensions as those updates progress) will
be an essential requirement for review based submissions, and we encourage authors, peer reviewers, and
readers of Systematic Reviews to use and disseminate
that initiative.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Search-guidance sentence cites the wrong references (`tkt_d11c02efdbcb`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the search-strategy example, the editorial tells readers who want to learn how to create search strategies to consult the methodological guidelines, but cites references 12 and 13. Reference 12 is a study of publication trends for systematic reviews and randomized trials, and reference 13 is a study of inappropriate use of reporting guidelines; neither is a methodological guideline for designing searches. The methodological guidelines named just above are the Cochrane Handbook (reference 14) and the JBI Manual (reference 15). Readers following this pointer are therefore sent to the wrong sources, although the editorial's main distinction between reporting and conduct is still correctly supported by references 14 and 15 earlier in the same section.

**Evidence Anchors:**
- **Location:** Main Text, search-strategy example distinguishing reporting from methodological conduct (`text`, file `parsed/paper.md`)
> they should refer to the methodological
- **Location:** Main Text, search-strategy example distinguishing reporting from methodological conduct (`text`, file `parsed/paper.md`)
> guidelines [12, 13].
- **Location:** Main Text, paragraph introducing Cochrane and JBI methodological guidelines (`text`, file `parsed/paper.md`)
> developed methodological guidelines that can help authors to design or conduct diverse types of knowledge
- **Location:** Main Text, paragraph introducing Cochrane and JBI methodological guidelines (`text`, file `parsed/paper.md`)
> synthesis rigorously [14, 15].
- **Location:** Reference list, reference 12 (`text`, file `parsed/document.json`)
> 12. Niforatos JD, Weaver M, Johansen ME. Assessment of Publication Trends of Systematic Reviews and Randomized Clinical Trials, 1995 to 2017.
- **Location:** Reference list, reference 13 (`text`, file `parsed/document.json`)
> 13. Caulley L, Catala-Lopez F, Whelan J, Khoury M, Ferraro J, Cheng W, et al. Reporting guidelines of health research studies are frequently used inappropriately.
- **Location:** Reference list, reference 14 (`text`, file `parsed/document.json`)
> 14. Higgins JPT, Thomas J, Chandler J, Cumpston M, Li T, Page MJ, Welch VA (editors). Cochrane Handbook for Systematic Reviews of Interventions.
- **Location:** Reference list, reference 15 (`text`, file `parsed/document.json`)
> 15. Aromataris E, Munn Z (Editors). JBI Manual for Evidence Synthesis.

**Math / Logic Trace:**

The search-strategy sentence cites [12, 13] for 'the methodological guidelines' on creating search strategies. The reference list identifies 12 as 'Assessment of Publication Trends of Systematic Reviews and Randomized Clinical Trials, 1995 to 2017' and 13 as 'Reporting guidelines of health research studies are frequently used inappropriately'. Neither title is a methodological guideline for conduct. In the preceding paragraph the same editorial cites [14, 15] for Cochrane and JBI methodological guidelines, and the reference list identifies 14 as the Cochrane Handbook and 15 as the JBI Manual. Hence the numbers cited for search-conduct guidance do not match the methodological guidelines described, which the standalone verification script confirms from hardcoded reference titles.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the search-strategy example, the editorial tells readers who want to learn how to create search strategies to consult the methodological guidelines, but cites references 12 and 13. Reference 12 is a study of publication trends for systematic reviews and randomized trials, and reference 13 is a study of inappropriate use of reporting guidelines; neither is a methodological guideline for designing searches. The methodological guidelines named just above are the Cochrane Handbook (reference 14) and the JBI Manual (reference 15). Readers following this pointer are therefore sent to the wrong sources, although the editorial's main distinction between reporting and conduct is still correctly supported by references 14 and 15 earlier in the same section.
  - **Anchor (Main Text, search-strategy example distinguishing reporting from methodological conduct, `text`, `parsed/paper.md`):**
    > they should refer to the methodological
  - **Anchor (Main Text, search-strategy example distinguishing reporting from methodological conduct, `text`, `parsed/paper.md`):**
    > guidelines [12, 13].
  - **Anchor (Main Text, paragraph introducing Cochrane and JBI methodological guidelines, `text`, `parsed/paper.md`):**
    > developed methodological guidelines that can help authors to design or conduct diverse types of knowledge
  - **Anchor (Main Text, paragraph introducing Cochrane and JBI methodological guidelines, `text`, `parsed/paper.md`):**
    > synthesis rigorously [14, 15].
  - **Anchor (Reference list, reference 12, `text`, `parsed/document.json`):**
    > 12. Niforatos JD, Weaver M, Johansen ME. Assessment of Publication Trends of Systematic Reviews and Randomized Clinical Trials, 1995 to 2017.
  - **Anchor (Reference list, reference 13, `text`, `parsed/document.json`):**
    > 13. Caulley L, Catala-Lopez F, Whelan J, Khoury M, Ferraro J, Cheng W, et al. Reporting guidelines of health research studies are frequently used inappropriately.
  - **Anchor (Reference list, reference 14, `text`, `parsed/document.json`):**
    > 14. Higgins JPT, Thomas J, Chandler J, Cumpston M, Li T, Page MJ, Welch VA (editors). Cochrane Handbook for Systematic Reviews of Interventions.
  - **Anchor (Reference list, reference 15, `text`, `parsed/document.json`):**
    > 15. Aromataris E, Munn Z (Editors). JBI Manual for Evidence Synthesis.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in the full text. The search-strategy example tells readers interested in how to create search strategies or which databases to include that they should refer to the methodological guidelines, citing [12, 13]. The reference list identifies 12 as a publication-trends study and 13 as a study of inappropriate use of reporting guidelines, neither of which is a methodological guideline for designing searches. In the preceding paragraph the editorial correctly cites the Cochrane and JBI methodological guidelines as [14, 15], which the reference list identifies as the Cochrane Handbook and the JBI Manual. I checked the complete paper including declarations, acknowledgements and references in parsed/paper.md and parsed/document.json; there is no footnote, appendix, table or later passage redefining references 12 and 13 as methodological guidelines or correcting this pointer. The flaw is therefore confirmed, although it is minor because the correct methodological guidelines are cited correctly earlier in the same discussion.
  - **Anchor (Main Text, search-strategy example distinguishing reporting from methodological conduct, `text`, `parsed/paper.md`):**
    > they should refer to the methodological
  - **Anchor (Main Text, search-strategy example distinguishing reporting from methodological conduct, `text`, `parsed/paper.md`):**
    > guidelines [12, 13].
  - **Anchor (Main Text, paragraph introducing Cochrane and JBI methodological guidelines, `text`, `parsed/paper.md`):**
    > developed methodological guidelines that can help authors to design or conduct diverse types of knowledge
  - **Anchor (Main Text, paragraph introducing Cochrane and JBI methodological guidelines, `text`, `parsed/paper.md`):**
    > synthesis rigorously [14, 15].
  - **Anchor (Reference list, reference 12, `text`, `parsed/document.json`):**
    > 12. Niforatos JD, Weaver M, Johansen ME. Assessment of Publication Trends of Systematic Reviews and Randomized Clinical Trials, 1995 to 2017.
  - **Anchor (Reference list, reference 13, `text`, `parsed/document.json`):**
    > 13. Caulley L, Catala-Lopez F, Whelan J, Khoury M, Ferraro J, Cheng W, et al. Reporting guidelines of health research studies are frequently used inappropriately.
  - **Anchor (Reference list, reference 14, `text`, `parsed/document.json`):**
    > 14. Higgins JPT, Thomas J, Chandler J, Cumpston M, Li T, Page MJ, Welch VA (editors). Cochrane Handbook for Systematic Reviews of Interventions.
  - **Anchor (Reference list, reference 15, `text`, `parsed/document.json`):**
    > 15. Aromataris E, Munn Z (Editors). JBI Manual for Evidence Synthesis.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
