# Audit Report: Systematic review or scoping review? Guidance for authors when choosing between a systematic or scoping review approach

## Executive Summary

- **Paper ID:** `10_1186_s12874_018_0611_x_3e5f873bb1`
- **Status:** `completed`
- **Authors:** Zachary Munn, Micah D.J. Peters, Cindy Stern, Cătălin Tufănaru, Alexa McArthur, Edoardo Aromataris
- **Year:** 2018
- **Venue:** BMC Medical Research Methodology
- **Discipline:** Social Sciences
- **DOI:** `10.1186/s12874-018-0611-x`
- **PMCID:** `PMC6245623`
- **Paper Type:** `methodological`
- **Identification Strategy:** Not applicable: methodological guidance / narrative review with illustrative exemplars of prior scoping reviews; no causal identification strategy, no primary empirical analysis
- **Generated At:** 2026-12-16 05:39:07 UTC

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

- **`C1`** [Abstract, Background]: The article's purpose is to describe the differing indications for scoping versus systematic reviews and to guide authors on when a scoping review is and is not appropriate.
  > The purpose of this article is to clearly describe the differences in indications between scoping reviews and systematic reviews and to provide guidance for when a scoping review is (and is not) appropriate.
- **`C2`** [Abstract, Results; Indications for scoping reviews]: Scoping reviews are appropriate instead of systematic reviews to identify knowledge gaps, scope a body of literature, clarify concepts, or investigate research conduct, and may serve as precursors to systematic reviews to confirm inclusion criteria and questions.
  > Researchers may conduct scoping reviews instead of systematic reviews where the purpose of the review is to identify knowledge gaps, scope a body of literature, clarify concepts or to investigate research conduct.
- **`C3`** [Deciding between a systematic review and a scoping review approach]: A systematic review is likely the most valid approach when the question addresses feasibility, appropriateness, meaningfulness, or effectiveness of a treatment or practice intended to inform practice; mapping characteristics/concepts favours a scoping review.
  > If the authors have a question addressing the feasibility, appropriateness, meaningfulness or effectiveness of a certain treatment or practice, then a systematic review is likely the most valid approach [11, 23].
- **`C4`** [Deciding between a systematic review and a scoping review approach] (Tables: Table 1): Scoping reviews generally do not critically appraise methodological limitations or risk of bias (unless specifically required), so their implications for clinical or policy practice are more limited than those of systematic reviews.
  > Due to this, an assessment of methodological limitations or risk of bias of the evidence included within a scoping review is generally not performed (unless there is a specific requirement due to the nature of the scoping review aim) [6].
- **`C5`** [Conclusion; Table 1 (Discussion)] (Tables: Table 1): Despite different purposes from systematic reviews, scoping reviews still require rigorous and transparent methods to ensure trustworthy results; Table 1 contrasts traditional literature, scoping, and systematic reviews on protocol, registration, search, extraction, critical appraisal, and synthesis of summary findings.
  > Although conducted for different purposes compared to systematic reviews, scoping reviews still require rigorous and transparent methods in their conduct to ensure that the results are trustworthy.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] One study description points to the wrong reference number (`tkt_be7ec1f26e51`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the section 'To examine how research is conducted on a certain topic', the paper describes a Tricco scoping review of rapid review methods but labels it with citation 30. Reference 30 in the reference list is Davy et al. on access to primary health care services for Indigenous peoples, a different topic with different authors. The Tricco rapid-review paper described in the text is actually Reference 43, which the Discussion also cites first in its rapid-review citations [43-47]. Readers following citation 30 therefore reach the wrong source, although the description itself matches Reference 43 and the paper's main guidance is unchanged.

**Evidence Anchors:**
- **Location:** Section: To examine how research is conducted on a certain topic (`text`, file `parsed/paper.md`)
> a scoping review investigating methodology was conducted by Tricco and colleagues30 on rapid review methods
- **Location:** References, reference 30 (`text`, file `parsed/paper.md`)
> 30.Davy C, Harfield S, McArthur A, Munn Z, Brown A. Access to primary health care services for indigenous peoples: a framework synthesis. Int J Equity Health. 2016;15(1):163.
- **Location:** References, reference 43 (`text`, file `parsed/paper.md`)
> 43.Tricco AC, Antony J, Zarin W, et al. A scoping review of rapid review methods. BMC Med. 2015;13:224.
- **Location:** Discussion, paragraph beginning 'Rapid reviews are another emerging type of evidence synthesis' (`text`, file `parsed/paper.md`)
> Rapid reviews are another emerging type of evidence synthesis and a substantial amount of literature have addressed these types of reviews [43–47].

**Math / Logic Trace:**

Trace: (1) The in-text label for the Tricco rapid-review exemplar is 30. (2) Reference-list entry 30 is Davy et al., 'Access to primary health care services for indigenous peoples: a framework synthesis' - neither the author Tricco nor the topic rapid review methods. (3) Reference-list entry 43 is Tricco et al., 'A scoping review of rapid review methods' - matching both the author and topic named in the sentence. (4) The Discussion cites the rapid-review literature as [43-47], confirming that 43 is the intended Tricco rapid-review reference. Therefore citation 30 does not resolve to the described source; the correction is to cite 43 at that mention. Impact is minor because the exemplar description itself matches Reference 43 and the main six-indication guidance does not change.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the section 'To examine how research is conducted on a certain topic', the paper describes a Tricco scoping review of rapid review methods but labels it with citation 30. Reference 30 in the reference list is Davy et al. on access to primary health care services for Indigenous peoples, a different topic with different authors. The Tricco rapid-review paper described in the text is actually Reference 43, which the Discussion also cites first in its rapid-review citations [43-47]. Readers following citation 30 therefore reach the wrong source, although the description itself matches Reference 43 and the paper's main guidance is unchanged.
  - **Anchor (Section: To examine how research is conducted on a certain topic, `text`, `parsed/paper.md`):**
    > a scoping review investigating methodology was conducted by Tricco and colleagues30 on rapid review methods
  - **Anchor (References, reference 30, `text`, `parsed/paper.md`):**
    > 30.Davy C, Harfield S, McArthur A, Munn Z, Brown A. Access to primary health care services for indigenous peoples: a framework synthesis. Int J Equity Health. 2016;15(1):163.
  - **Anchor (References, reference 43, `text`, `parsed/paper.md`):**
    > 43.Tricco AC, Antony J, Zarin W, et al. A scoping review of rapid review methods. BMC Med. 2015;13:224.
  - **Anchor (Discussion, paragraph beginning 'Rapid reviews are another emerging type of evidence synthesis', `text`, `parsed/paper.md`):**
    > Rapid reviews are another emerging type of evidence synthesis and a substantial amount of literature have addressed these types of reviews [43–47].
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in the full paper. The section on examining how research is conducted describes a Tricco scoping review on rapid review methods but labels it with citation 30. Reference 30 in the list is Davy et al. on access to primary health care services for indigenous peoples, which matches neither the Tricco author nor the rapid-review topic. The paper that matches both is reference 43, Tricco et al., a scoping review of rapid review methods, and the Discussion likewise cites the rapid-review literature starting at 43. I found no footnote, table note, appendix or other passage explaining or correcting the number 30 at that mention, so readers following it reach the wrong source. The error is minor because the description itself matches reference 43 and the paper's main guidance is unchanged.
  - **Anchor (Section: To examine how research is conducted on a certain topic, `text`, `parsed/paper.md`):**
    > a scoping review investigating methodology was conducted by Tricco and colleagues30 on rapid review methods
  - **Anchor (References, reference 30, `text`, `parsed/paper.md`):**
    > 30.Davy C, Harfield S, McArthur A, Munn Z, Brown A. Access to primary health care services for indigenous peoples: a framework synthesis. Int J Equity Health. 2016;15(1):163.
  - **Anchor (References, reference 43, `text`, `parsed/paper.md`):**
    > 43.Tricco AC, Antony J, Zarin W, et al. A scoping review of rapid review methods. BMC Med. 2015;13:224.
  - **Anchor (Discussion, paragraph beginning 'Rapid reviews are another emerging type of evidence synthesis', `text`, `parsed/paper.md`):**
    > Rapid reviews are another emerging type of evidence synthesis and a substantial amount of literature have addressed these types of reviews [43–47].


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
