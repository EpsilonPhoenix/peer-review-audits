# Audit Report: Scoping reviews: time for clarity in definition, methods, and reporting

## Executive Summary

- **Paper ID:** `10_1016_j_jclinepi_2014_03_013_2c50462813`
- **Status:** `completed`
- **Authors:** Heather L. Colquhoun, Danielle Elaine Levac, Kelly K. O’Brien, Sharon Elizabeth Straus, Andrea C. Tricco, Laure Perrier, Monika Kastner, David Moher
- **Year:** 2014
- **Venue:** Journal of Clinical Epidemiology
- **Discipline:** Social Sciences
- **DOI:** `10.1016/j.jclinepi.2014.03.013`
- **Paper Type:** `methodological`
- **Identification Strategy:** No causal identification strategy; descriptive bibliometric search (1997-2013) plus narrative methodological synthesis and recommendations
- **Generated At:** 2026-12-18 01:16:00 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 4 total (4 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 1 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 1 |
| Total Tickets | 2 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Main Text, paragraph reporting the 1997-2013 electronic search (see Figure 1)] (Tables: Figure 1): The authors' electronic search for 'scoping study' or 'scoping review' in Medline, EMBASE, CINAHL and PsycINFO from 1997-2013 identified 249 scoping reviews, with fewer than 10 published annually until 2009 and 85 published in 2013 up to December 5, indicating rapid growth in use.
  > We conducted an electronic search for ‘scoping study’ or ‘scoping review’ from 1997-
2013 in Medline, EMBASE, CINAHL, and PsychINFO, and identified 249 of them. Until 2009,
less than 10 scoping reviews were published, annually. Since 2009, consistent yearly increases
have occurred with 85 reviews published in 2013 up to December 5 (see Figure 1).
- **`C2`** [Main Text, paragraph following discussion of Levac et al. (2010)]: Variability in terminology, definition, methodological conduct and reporting persists, and less than half of accessible 2012 scoping reviews referenced the Arksey and O'Malley framework.
  > a scan of the reference lists for the 2012 scoping reviews found in our search
and that we could readily access (56/64), indicated that less than half (48%, 27/56) referenced
A&O.
- **`C3`** [Section 'Clarity in label, definition and methodology', Recommendations 1-3] (Tables: Table 1): The authors recommend consistent use of the terms 'scoping review' or 'scoping study', define them as an exploratory form of knowledge synthesis mapping key concepts, types of evidence and research gaps by systematically searching, selecting and synthesizing existing knowledge, and advocate the Arksey and O'Malley framework as enhanced by Levac et al. until further guidance is developed.
  > A scoping review or scoping study is a form of knowledge synthesis that addresses an exploratory
research question aimed at mapping key concepts, types of evidence, and gaps in research
related to a defined area or field by systematically searching, selecting and synthesizing existing
knowledge.
- **`C4`** [Conclusions; also section 'A call for reporting guidance']: Variability in labeling, definition, methodology and reporting limits the potential of scoping reviews, so the authors provide recommendations for a consistent label, definition and methodology and state that reporting guidance is forthcoming through an EQUATOR/PRISMA-like development process already underway.
  > variability in labeling, definition, methodology and reporting currently exists which limits their
potential. We provide recommendations for a consistent label, definition and methodology.
Reporting guidance for the conduct and reporting of scoping reviews are forthcoming.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [MEDIUM] Bibliometric growth count is irreproducible as reported and tracks two labels, not verified use of the method (`tkt_a92158dde398`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper reports that a search of four databases for 'scoping study' or 'scoping review' from 1997 to 2013 found 249 reviews, fewer than 10 a year until 2009, and 85 in 2013 up to December 5. Readers are not told which fields were searched, the exact wording used in each database, how duplicate records appearing in several databases were handled, or what screening was done to confirm that a retrieved record really was a scoping review. The text also gives no year-by-year numbers for 1997-2011, so the total of 249 cannot be added up and checked from what is printed. Later, the paper itself lists other names used for this kind of review, including 'scoping method', 'mapping of research' and 'scoping exercise method', none of which were searched. The count therefore measures use of two particular labels in the searched databases, not a verified census of how often the underlying method was carried out. This weakens the quantitative claim of rapid growth, although it does not by itself overturn the paper's normative recommendations.

**Evidence Anchors:**
- **Location:** Main Text, paragraph reporting the 1997-2013 electronic search (see Figure 1) (`text`)
> We conducted an electronic search for ‘scoping study’ or ‘scoping review’ from 1997-
> 2013 in Medline, EMBASE, CINAHL, and PsychINFO, and identified 249 of them. Until 2009,
> less than 10 scoping reviews were published, annually. Since 2009, consistent yearly increases
> have occurred with 85 reviews published in 2013 up to December 5 (see Figure 1).
- **Location:** Main Text, paragraph on variability in terminology labeling (`text`)
> reviews (for example, ‘scoping review’, ‘scoping study’, ‘scoping method’, ‘mapping of
- **Location:** Main Text, section 'A call for reporting guidance' (`text`)
> scoping reviews and would increase the reproducibility, completeness, and transparency of

**Math / Logic Trace:**

1) The search as described uses 2 terms ('scoping study', 'scoping review') in 4 databases (Medline, EMBASE, CINAHL, PsychINFO) for 1997-2013 and reports 249 records. 2) The same paper lists 6 example labels for this type of synthesis, of which 4 ('scoping method', 'mapping of research', 'literature review', 'scoping exercise method') were not searched, so the retrieved set is defined by label use rather than by verified conduct of the method; no screening/eligibility rule is stated to convert retrieved records into confirmed scoping reviews. 3) Without search fields, per-database syntax, and cross-database deduplication, the same review indexed in more than one database could be counted more than once and no reader can reproduce 249. 4) Arithmetic audit of the printed numbers: 249 total - 85 in 2013 (to Dec 5) - 64 implied for 2012 (denominator in the later scan) = 100 left for 1997-2011 combined, but no year-by-year counts for those years are given in the text, so the 'less than 10 a year until 2009' and 'consistent yearly increases since 2009' statements cannot be summed or checked from the printed text. The numbers are not arithmetically impossible, but they are unauditable as reported and construct-invalid as a census of the method.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper reports that a search of four databases for 'scoping study' or 'scoping review' from 1997 to 2013 found 249 reviews, fewer than 10 a year until 2009, and 85 in 2013 up to December 5. Readers are not told which fields were searched, the exact wording used in each database, how duplicate records appearing in several databases were handled, or what screening was done to confirm that a retrieved record really was a scoping review. The text also gives no year-by-year numbers for 1997-2011, so the total of 249 cannot be added up and checked from what is printed. Later, the paper itself lists other names used for this kind of review, including 'scoping method', 'mapping of research' and 'scoping exercise method', none of which were searched. The count therefore measures use of two particular labels in the searched databases, not a verified census of how often the underlying method was carried out. This weakens the quantitative claim of rapid growth, although it does not by itself overturn the paper's normative recommendations.
  - **Anchor (Main Text, paragraph reporting the 1997-2013 electronic search (see Figure 1), `text`):**
    > We conducted an electronic search for ‘scoping study’ or ‘scoping review’ from 1997-
    > 2013 in Medline, EMBASE, CINAHL, and PsychINFO, and identified 249 of them. Until 2009,
    > less than 10 scoping reviews were published, annually. Since 2009, consistent yearly increases
    > have occurred with 85 reviews published in 2013 up to December 5 (see Figure 1).
  - **Anchor (Main Text, paragraph on variability in terminology labeling, `text`):**
    > reviews (for example, ‘scoping review’, ‘scoping study’, ‘scoping method’, ‘mapping of
  - **Anchor (Main Text, section 'A call for reporting guidance', `text`):**
    > scoping reviews and would increase the reproducibility, completeness, and transparency of
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against the full manuscript text with no footnote, appendix, supplement, table of yearly counts, or replication material supplying the missing details. The search sentence gives only two phrases, four databases, 1997-2013, a total of 249, and 85 in 2013 to December 5; it does not state searched fields, per-database wording/syntax, cross-database deduplication, or any screening/eligibility rule confirming retrieved records actually conducted a scoping review. The paper itself lists six example labels for this type of synthesis (including 'scoping method', 'mapping of research' and 'scoping exercise method') but searched only 'scoping study' and 'scoping review', so 249 is at best a count of records retrieved by two labels in those databases, not a verified census of how often the underlying method was used. The later recommendation for consistent labels acknowledges variability prospectively but does not validate the retrospective count as a method census, and the numeric text does not provide the year-by-year counts needed to audit the total or the claimed consistent yearly increases. The flaw therefore weakens the quantitative rapid-growth framing of C1 as the reviewer states, without overturning the paper's normative recommendations.
  - **Anchor (Main Text, paragraph reporting the 1997-2013 electronic search (see Figure 1), `text`):**
    > We conducted an electronic search for ‘scoping study’ or ‘scoping review’ from 1997-
    > 2013 in Medline, EMBASE, CINAHL, and PsychINFO, and identified 249 of them. Until 2009,
    > less than 10 scoping reviews were published, annually. Since 2009, consistent yearly increases
    > have occurred with 85 reviews published in 2013 up to December 5 (see Figure 1).
  - **Anchor (Main Text, paragraph on variability in terminology labeling, `text`):**
    > reviews (for example, ‘scoping review’, ‘scoping study’, ‘scoping method’, ‘mapping of
    > research’, ‘literature review’, ‘scoping exercise method’), definition, methodological conduct and
  - **Anchor (Main Text, section 'A call for reporting guidance', `text`):**
    > scoping reviews and would increase the reproducibility, completeness, and transparency of
    > reporting the methods and results of scoping reviews.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 1)

Preserved for precision auditing, false-positive analysis, and prompt tuning.

<details>
<summary>Expand 1 withdrawn ticket(s)</summary>

### [MEDIUM] 2012 Arksey and O'Malley uptake scan drops 12.5% of identified reviews with no sensitivity analysis (`tkt_f36252150a71`)

- **Verdict:** `WITHDRAWN`
- **Violation Type:** `sample_size_drift`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper says that, of the 2012 scoping reviews found in its search, the authors could readily access 56 out of 64, and that 27 of those 56 (48%) referenced the Arksey and O'Malley framework, described as 'less than half'. The percentage is arithmetically correct for the 56 reviews actually scanned, and the smaller denominator is stated in the sentence. However, 8 reviews (12.5% of the 2012 set) were left out simply because they could not readily be accessed, with no reasons given and no check of how much the answer could change. If none of the 8 missing reviews cited the framework, the share for all 64 would be 42.2%; if all 8 did, it would be 54.7%. Only 5 of the 8 citing it would bring the full-set share to exactly half, and 6 would push it above half. So the printed evidence establishes 'less than half' only for the accessible subset, not for the full set of 2012 reviews the search identified, and the paper offers no sensitivity analysis for the missing eighth.

**Evidence Anchors:**
- **Location:** Main Text, paragraph following discussion of Levac et al. (2010) (`text`)
> a scan of the reference lists for the 2012 scoping reviews found in our search
> and that we could readily access (56/64), indicated that less than half (48%, 27/56) referenced
> A&O.
- **Location:** Main Text, paragraph following discussion of Levac et al. (2010) (`text`)
> and that we could readily access (56/64), indicated that less than half (48%, 27/56) referenced

**Math / Logic Trace:**

Reported numbers: 27 of 56 accessible reviews referenced A&O; 56 of 64 identified 2012 reviews were accessible, so 8 are missing. Check: 27/56 = 48.2143%, which rounds to the reported 48%, and is below 50% for the accessible subset, so there is no rounding error. Sensitivity for the full identified set of 64: if k of the 8 missing reviews referenced A&O, the share is (27+k)/64. k=0 gives 42.1875%; k=4 gives 48.4375%; k=5 gives exactly 50.0000%; k=6 gives 51.5625%; k=8 gives 54.6875%. Hence the 'less than half' conclusion for all 64 reviews found in the search is not established by the scanned subset without an assumption about the missing 12.5%, and no such assumption or sensitivity bound is reported. Accessibility-based exclusion (56/64 = 87.5% retained) is also a non-random missingness mechanism that is not discussed.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper says that, of the 2012 scoping reviews found in its search, the authors could readily access 56 out of 64, and that 27 of those 56 (48%) referenced the Arksey and O'Malley framework, described as 'less than half'. The percentage is arithmetically correct for the 56 reviews actually scanned, and the smaller denominator is stated in the sentence. However, 8 reviews (12.5% of the 2012 set) were left out simply because they could not readily be accessed, with no reasons given and no check of how much the answer could change. If none of the 8 missing reviews cited the framework, the share for all 64 would be 42.2%; if all 8 did, it would be 54.7%. Only 5 of the 8 citing it would bring the full-set share to exactly half, and 6 would push it above half. So the printed evidence establishes 'less than half' only for the accessible subset, not for the full set of 2012 reviews the search identified, and the paper offers no sensitivity analysis for the missing eighth.
  - **Anchor (Main Text, paragraph following discussion of Levac et al. (2010), `text`):**
    > a scan of the reference lists for the 2012 scoping reviews found in our search
    > and that we could readily access (56/64), indicated that less than half (48%, 27/56) referenced
    > A&O.
  - **Anchor (Main Text, paragraph following discussion of Levac et al. (2010), `text`):**
    > and that we could readily access (56/64), indicated that less than half (48%, 27/56) referenced
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** The reviewer's arithmetic is correct (27/56 = 48.2143%) but the ticket as a major sample-size-drift flaw is overstated and already addressed by the authors in the same sentence. The paper explicitly scopes the scan to the reviews 'that we could readily access (56/64)' and reports the result as 'less than half (48%, 27/56)', so the denominator change is disclosed, not hidden drift, and the stated claim is about the accessible subset, not about all 64 reviews found in the search. Showing that 6 of the 8 missing reviews would need to have cited Arksey and O'Malley (75%, versus 48% observed) to push the full-set share above half demonstrates fragility of a generalization to all 64, but the paper does not make that unqualified generalization in this sentence. Absence of a sensitivity analysis for the 8 inaccessible reviews is therefore at most a minor limitation on generalizing beyond the stated subset, not a major flaw in the claim as written.
  - **Anchor (Main Text, paragraph following discussion of Levac et al. (2010), `text`):**
    > Consistent with our observations of variability in the methodological conduct of
    > scoping reviews, a scan of the reference lists for the 2012 scoping reviews found in our search
    > and that we could readily access (56/64), indicated that less than half (48%, 27/56) referenced
    > A&O.
  - **Anchor (Main Text, paragraph following discussion of Levac et al. (2010), `text`):**
    > a scan of the reference lists for the 2012 scoping reviews found in our search
    > and that we could readily access (56/64), indicated that less than half (48%, 27/56) referenced
    > A&O.
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `WITHDRAWN`
  - **Rationale:** Withdrawn as a major flaw on the Meta-Reviewer's invalidating evidence, not as a general concession that the missing 8 reviews are irrelevant. The full sentence quoted in the evidence explicitly scopes the scan to the reviews 'that we could readily access (56/64)' and reports the result on that stated denominator as 'less than half (48%, 27/56)'. The denominator change is therefore disclosed in the same sentence rather than hidden sample-size drift, and the claim as written is about the accessible subset, not an unqualified claim about all 64 reviews found in the search. My sensitivity calculation only shows that an extension to all 64 could cross half, which is a different claim from the sentence actually printed. The new standalone check also confirms the Meta-Reviewer's framing point quantitatively: exceeding half of 64 would require 6 of the 8 missing reviews (75.0%) to have cited Arksey and O'Malley, 26.7857 percentage points above the 48.2143% observed among accessible reviews. At most, the absence of a sensitivity analysis is a minor limit on generalizing beyond the stated subset; it does not sustain this ticket as a major sample-size-drift flaw in the claim as written.
  - **Anchor (Main Text, paragraph following discussion of Levac et al. (2010), `text`):**
    > Consistent with our observations of variability in the methodological conduct of
    > scoping reviews, a scan of the reference lists for the 2012 scoping reviews found in our search
    > and that we could readily access (56/64), indicated that less than half (48%, 27/56) referenced
    > A&O.
  - **Anchor (Main Text, paragraph following discussion of Levac et al. (2010), `text`):**
    > and that we could readily access (56/64), indicated that less than half (48%, 27/56) referenced
    > A&O.
  - **Verification Command (`analysis`):** `python3 -c 'referenced=27; accessible=56; total=64; missing=total-accessible; observed=referenced/accessible*100; needed=total//2-referenced+1; print(f"observed among accessible: {observed:.4f}%"); print(f"missing: {missing}; needed among missing to exceed half of 64: {needed} ({needed/missing*100:.1f}%)"); print(f"gap vs observed rate: {needed/missing*100-observed:.4f} percentage points"); print(f"full-set share if {needed} missing cited: {(referenced+needed)/total*100:.4f}%")'` (exit `0` — observed among accessible: 48.2143%; missing: 8; needed among missing to exceed half of 64: 6 (75.0%); gap vs observed rate: 26.7857 percentage points; full-set share if 6 missing cited: 51.5625%)

</details>
