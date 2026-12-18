# Audit Report: What is an adequate sample size? Operationalising data saturation for theory-based interview studies

## Executive Summary

- **Paper ID:** `10_1080_08870440903194015_85383c5311`
- **Status:** `in_review`
- **Authors:** Jill Francis, Marie Johnston, Clare Robertson, Liz Glidewell, Vikki Ann Entwistle, Martin Eccles, Jeremy Grimshaw
- **Year:** 2009
- **Venue:** Psychology and Health
- **Discipline:** Social Sciences
- **DOI:** `10.1080/08870440903194015`
- **Paper Type:** `methodological`
- **Identification Strategy:** No causal identification strategy; theory-based qualitative content analysis using purposive diversity sampling, a prespecified minimum analysis sample of 10 and a stopping criterion of 3 consecutive interviews with no new shared beliefs, assessed by cumulative frequency graphs at construct level and study-wise. Study 1 is a retrospective re-analysis; Study 2 applies the rule prospectively.
- **Generated At:** 2026-12-18 01:17:49 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 5 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 4 |
| Total Tickets | 9 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Background - Principles for specifying data saturation] (Tables: Figure 1, Figure 2): Theory-based interview studies should prespecify a minimum analysis sample (illustrated as 10 interviews with purposive diversity sampling) and a stopping criterion (3 further consecutive interviews with no new shared beliefs), assessed separately for Behavioural, Normative and Control beliefs and study-wise.
  > Stopping criterion: After 10 interviews, when three further interviews have been
conducted with no new themes emerging, we will define this as the point of data
saturation.
- **`C2`** [Background; Table 1] (Tables: Table 1): In a review of Social Science and Medicine (June 2006 to September 2007), 18 papers mentioned data saturation and 15 claimed to have achieved it; definitions were consistent (no new themes/findings/concepts) but it was not clear how saturation was decided.
  > in 18 papers, of which 15 claimed to have achieved data saturation. The definitions were
- **`C3`** [Study 1 - Results; Figure 1] (Tables: Figure 1): Study 1 (retrospective, GPs managing upper respiratory tract infection without prescribing antibiotics, n=14): applying the 10+3 rule, saturation was reached only for Normative beliefs (after 14 interviews), not for Behavioural beliefs, Control beliefs, or study-wise saturation, because new shared beliefs appeared at interview 13.
  > three interviews with no new shared beliefs) indicates that saturation was not achieved.
- **`C4`** [Study 2 - Results; Figure 2] (Tables: Figure 2): Study 2 (prospective, relatives of people with Paget's disease of the bone considering genetic testing, n=17): study-wise saturation was achieved after 17 interviews with 35 shared beliefs in total; construct-level saturation was reported for Behavioural beliefs after 15 interviews, Normative after 14, and Control after 13 (with one further Control belief at interview 14).
  > Study-wise data saturation was achieved after 17 interviews, and so interviewing ceased
at that point. The total number of shared beliefs elicited in the study was 35.
- **`C5`** [General Discussion] (Tables: Figure 1, Figure 2): The authors conclude the 10+3 criterion is a fairly effective (though imperfect and in need of further testing) guide: in Study 2, stopping at the construct-level points would have missed only 1 of 35 shared beliefs (3%), consistent with Guest et al.'s cited 97% of important codes within 12 interviews; evidence is limited to Theory of Planned Behaviour interview studies.
  > Thus, although the 10+3 criterion is not perfect, it appears to be a fairly effective guide

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 5)

### [HIGH] Discussion swaps the Normative and Control stopping interviews for Study 2 (`tkt_473820db118a`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the Study 2 Results, Normative beliefs reached saturation after 14 interviews (a new belief at interview 11, then none in 12-14) and Control beliefs met the criterion after 13 interviews before a further Control belief appeared at interview 14. The General Discussion reverses these two points, saying Normative would have stopped after 13 and Control after 14. A stop after 13 for Normative is impossible under the stated rule because only interviews 12 and 13 followed the new belief at 11. The Discussion stops also imply that no beliefs would have been missed, yet the same paragraph claims one belief would have been missed.

**Evidence Anchors:**
- **Location:** Study 2 Results (`text`, file `parsed/paper.md`)
> shared Normative beliefs. One additional belief was elicited at interview 11. Application
> of the stopping criterion thus suggests that construct saturation was reached after 14
> interviews and, if interviewing had ceased at that point, no further Normative beliefs
- **Location:** Study 2 Results (`text`, file `parsed/paper.md`)
> analysis sample had yielded 11 shared Control beliefs. The criteria for saturation were
> met after 13 interviews, but if interviewing had ceased at that point, one further Control
> belief would have been missed (at interview 14).
- **Location:** General Discussion (`text`, file `parsed/paper.md`)
> would have ceased sampling after 13 interviews; and a study to investigate only Control
> beliefs would have ceased sampling after 14 interviews. If this had occurred, one shared

**Math / Logic Trace:**

Results stops: Behavioural 15, Normative 14, Control 13. Discussion stops: Behavioural 15, Normative 13, Control 14, so Normative and Control are transposed. Normative last new belief was at interview 11, so the earliest point with three subsequent no-new interviews is 14 (12, 13, 14); the Discussion stop at 13 provides only two no-new interviews. Final totals were reached by interview 12 for Behavioural, 11 for Normative and 14 for Control. Under the Results stops only Control is missed (1 of 35 = 2.857%, rounded to 3%). Under the Discussion stops none is missed (0 of 35), contradicting the Discussion claim of one missed belief.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the Study 2 Results, Normative beliefs reached saturation after 14 interviews (a new belief at interview 11, then none in 12-14) and Control beliefs met the criterion after 13 interviews before a further Control belief appeared at interview 14. The General Discussion reverses these two points, saying Normative would have stopped after 13 and Control after 14. A stop after 13 for Normative is impossible under the stated rule because only interviews 12 and 13 followed the new belief at 11. The Discussion stops also imply that no beliefs would have been missed, yet the same paragraph claims one belief would have been missed.
  - **Anchor (Study 2 Results, `text`, `parsed/paper.md`):**
    > shared Normative beliefs. One additional belief was elicited at interview 11. Application
    > of the stopping criterion thus suggests that construct saturation was reached after 14
    > interviews and, if interviewing had ceased at that point, no further Normative beliefs
  - **Anchor (Study 2 Results, `text`, `parsed/paper.md`):**
    > analysis sample had yielded 11 shared Control beliefs. The criteria for saturation were
    > met after 13 interviews, but if interviewing had ceased at that point, one further Control
    > belief would have been missed (at interview 14).
  - **Anchor (General Discussion, `text`, `parsed/paper.md`):**
    > would have ceased sampling after 13 interviews; and a study to investigate only Control
    > beliefs would have ceased sampling after 14 interviews. If this had occurred, one shared
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in the Study 2 Results and General Discussion, with no reconciling footnote, limitation, appendix, table note or Figure 2 note. Results: Normative had a new belief at interview 11, so three later interviews with no new belief (12, 13 and 14) give saturation after 14; Control met the criterion after 13 and a further Control belief appeared at interview 14. Discussion reverses these two points, stating Normative would have stopped after 13 and Control after 14. A Normative stop at 13 is impossible under the stated 10+3 rule because only interviews 12 and 13 followed the new belief at 11. The Discussion stops also imply no misses (Behavioural final total reached by interview 12, Normative by 11, Control by 14; stops 15, 13 and 14 respectively), contradicting the same paragraph's claim that one shared belief out of 35 would have been missed. Under the Results stops, exactly one belief (Control at interview 14) is missed, 1/35 = 2.857%, rounded to 3%.
  - **Anchor (Study 2 Results, `text`, `parsed/paper.md`):**
    > shared Normative beliefs. One additional belief was elicited at interview 11. Application
    > of the stopping criterion thus suggests that construct saturation was reached after 14
    > interviews and, if interviewing had ceased at that point, no further Normative beliefs
  - **Anchor (Study 2 Results, `text`, `parsed/paper.md`):**
    > analysis sample had yielded 11 shared Control beliefs. The criteria for saturation were
    > met after 13 interviews, but if interviewing had ceased at that point, one further Control
    > belief would have been missed (at interview 14).
  - **Anchor (General Discussion, `text`, `parsed/paper.md`):**
    > would
    > have ceased sampling after 15 interviews; a study to investigate only Normative beliefs
    > would have ceased sampling after 13 interviews; and a study to investigate only Control
  - **Anchor (General Discussion, `text`, `parsed/paper.md`):**
    > would have ceased sampling after 13 interviews; and a study to investigate only Control
    > beliefs would have ceased sampling after 14 interviews. If this had occurred, one shared
  - **Anchor (General Discussion, `text`, `parsed/paper.md`):**
    > belief from the sample interviewed (out of the total of 35), or 3%, would have been
    > missed.

### [MEDIUM] Abstract mislabels all 84 coded beliefs as shared beliefs (`tkt_992b4da7fd66`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The abstract says Study 1 identified 84 shared beliefs. The Study 1 Results say something different: 84 summary beliefs were coded in total, counting both shared beliefs and one-person (idiosyncratic) beliefs together. The shared beliefs by category add up to 59 in total (37 Behavioural, 12 Normative and 10 Control), which matches the study-wise path of 57 shared beliefs after 10 interviews plus 2 new ones at interview 13. So 25 of the 84 beliefs in the abstract's wording were not shared beliefs at all. A reader of the abstract is given a shared-belief total about 42% higher than the study actually found, even though the saturation timing conclusion does not depend on this total.

**Evidence Anchors:**
- **Location:** Abstract, Study 1 description (`text`)
> identified 84 shared beliefs of 14 general medical practitioners
- **Location:** Study 1 Results, inter-rater reliability paragraph (`text`)
> Eighty-four summary beliefs (both shared and idiosyncratic) were
- **Location:** Study 1 Results, Behavioural beliefs paragraph (`text`)
> No new shared Behavioural beliefs were elicited at Interview 14 and there were 37 in
- **Location:** Study 1 Results, Normative beliefs paragraph (`text`)
> the initial analysis sample had yielded 11 shared beliefs. There was one new
- **Location:** Study 1 Results, Normative beliefs paragraph (`text`)
> shared belief in Interview 11 but no new shared beliefs in Interviews 12, 13 or 14.
- **Location:** Study 1 Results, Control beliefs paragraph (`text`)
> No new shared Control beliefs were elicited at Interview 14 and there were 10
- **Location:** Study 1 Results, study-wise saturation paragraph (`text`)
> However, there were two new shared beliefs at interview 13.

**Math / Logic Trace:**

Shared-belief definition in the paper: mentioned by at least two participants; idiosyncratic: mentioned by only one. Final shared totals by construct: Behavioural 37 (stated total) + Normative 12 (11 after interview 10 plus 1 new at interview 11) + Control 10 (stated total) = 59. Independently, the study-wise path printed in the Results gives 57 after interview 10 + 2 new at interview 13 = 59. Both printed paths therefore give 59 shared beliefs at the end of Study 1. The abstract instead calls 84 beliefs shared: 84 - 59 = 25 too many, i.e. 25/59 = 42.4% above the shared total. The Results explicitly define those 84 as shared and idiosyncratic combined, so the abstract conflates the combined coded total with the shared-only total. This distorts the headline evidence count without changing which interviews produced new shared beliefs, hence major rather than critical.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The abstract says Study 1 identified 84 shared beliefs. The Study 1 Results say something different: 84 summary beliefs were coded in total, counting both shared beliefs and one-person (idiosyncratic) beliefs together. The shared beliefs by category add up to 59 in total (37 Behavioural, 12 Normative and 10 Control), which matches the study-wise path of 57 shared beliefs after 10 interviews plus 2 new ones at interview 13. So 25 of the 84 beliefs in the abstract's wording were not shared beliefs at all. A reader of the abstract is given a shared-belief total about 42% higher than the study actually found, even though the saturation timing conclusion does not depend on this total.
  - **Anchor (Abstract, Study 1 description, `text`):**
    > identified 84 shared beliefs of 14 general medical practitioners
  - **Anchor (Study 1 Results, inter-rater reliability paragraph, `text`):**
    > Eighty-four summary beliefs (both shared and idiosyncratic) were
  - **Anchor (Study 1 Results, Behavioural beliefs paragraph, `text`):**
    > No new shared Behavioural beliefs were elicited at Interview 14 and there were 37 in
  - **Anchor (Study 1 Results, Normative beliefs paragraph, `text`):**
    > the initial analysis sample had yielded 11 shared beliefs. There was one new
  - **Anchor (Study 1 Results, Normative beliefs paragraph, `text`):**
    > shared belief in Interview 11 but no new shared beliefs in Interviews 12, 13 or 14.
  - **Anchor (Study 1 Results, Control beliefs paragraph, `text`):**
    > No new shared Control beliefs were elicited at Interview 14 and there were 10
  - **Anchor (Study 1 Results, study-wise saturation paragraph, `text`):**
    > However, there were two new shared beliefs at interview 13.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** The abstract calls the Study 1 yield '84 shared beliefs', but the Results define the 84 as summary beliefs 'both shared and idiosyncratic' combined, and the paper defines shared as mentioned by two or more participants versus idiosyncratic as mentioned by only one. The shared-only total is 59 by two independent printed paths: 37 Behavioural + 12 Normative (11 plus one new at interview 11) + 10 Control, and 57 study-wise after interview 10 plus two new at interview 13. The abstract therefore overstates shared beliefs by 25 (about 42% above 59). No passage in the Discussion or elsewhere redefines the 84 as shared-only, so this is a genuine major reporting flaw that does not change the saturation timing conclusion.
  - **Anchor (Abstract, Study 1 description, `text`):**
    > identified 84 shared beliefs of 14 general medical practitioners
  - **Anchor (Study 1 Results, inter-rater reliability paragraph, `text`):**
    > Eighty-four summary beliefs (both shared and idiosyncratic) were
  - **Anchor (Background, shared versus idiosyncratic beliefs definition, `text`):**
    > saturation for shared beliefs (i.e., mentioned by two or more participants), as
  - **Anchor (Study 1 Results, Behavioural beliefs paragraph, `text`):**
    > No new shared Behavioural beliefs were elicited at Interview 14 and there were 37 in
  - **Anchor (Study 1 Results, Normative beliefs paragraph, `text`):**
    > the initial analysis sample had yielded 11 shared beliefs. There was one new
  - **Anchor (Study 1 Results, Normative beliefs paragraph, `text`):**
    > shared belief in Interview 11 but no new shared beliefs in Interviews 12, 13 or 14.
  - **Anchor (Study 1 Results, Control beliefs paragraph, `text`):**
    > No new shared Control beliefs were elicited at Interview 14 and there were 10
  - **Anchor (Study 1 Results, study-wise saturation paragraph, `text`):**
    > However, there were two new shared beliefs at interview 13.

### [MEDIUM] Control and Behavioural coding reliability is too low to support separate construct-level saturation verdicts (`tkt_3db116418e95`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Study 1 sorted every belief into Behavioural, Normative or Control using two independent coders. Their agreement was strong for Normative beliefs (0.93) but weak for the other two categories: 0.67 for Behavioural and 0.63 for Control. In the framework the paper cites, 0.800 is the level for satisfactory reliability and 0.667 is the lowest level at which even tentative conclusions are supported. Control beliefs fall below even that tentative floor, and Behavioural beliefs sit essentially on it. Despite this, the paper presents firm separate verdicts for Behavioural and Control saturation. If coders disagreed about which category a belief belonged to, a new belief at interview 13 could move between those two categories, so the separate Behavioural and Control saturation calls are shaky. The Normative verdict and the overall study-wise verdict (a new belief appeared at interview 13 in some category) are not directly undermined, so this weakens rather than destroys the main conclusion.

**Evidence Anchors:**
- **Location:** Study 1 Methods, Analysis paragraph (`text`)
> coded each belief for the presence/absence of three kinds of belief: Behavioural belief,
- **Location:** Study 1 Results, inter-rater reliability paragraph (`text`)
> Krippendorff’s alpha reliability estimates (1000 bootstrap
- **Location:** Study 1 Results, inter-rater reliability paragraph (`text`)
> were 0.67 for Behavioural beliefs, 0.93 for Normative beliefs and 0.63 for
- **Location:** Background, Principles for specifying data saturation, third principle (`text`)
> the analysis would ideally be conducted by at least two
- **Location:** Background, Principles for specifying data saturation, third principle (`text`)
> agreement levels reported to establish that the analysis is robust

**Math / Logic Trace:**

Reported alphas: Behavioural 0.67, Normative 0.93, Control 0.63. Against the Krippendorff (2004) benchmarks cited for this statistic (0.667 minimum for tentative conclusions; 0.800 for satisfactory reliability): Behavioural 0.67 is only +0.003 above the tentative floor and -0.130 below satisfactory; Control 0.63 is -0.037 below the tentative floor and -0.170 below satisfactory; Normative 0.93 is above both. Category membership is exactly what the construct-level saturation verdicts rest on (e.g. one new Behavioural belief and one new Control belief at interview 13), so disagreement between coders over Behavioural-versus-Control classification directly weakens those two construct-level verdicts. The study-wise verdict only requires a new shared belief in any category at interview 13, and the Normative verdict rests on the 0.93 category, so the main timing conclusion survives in weakened form; hence major, not critical.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Study 1 sorted every belief into Behavioural, Normative or Control using two independent coders. Their agreement was strong for Normative beliefs (0.93) but weak for the other two categories: 0.67 for Behavioural and 0.63 for Control. In the framework the paper cites, 0.800 is the level for satisfactory reliability and 0.667 is the lowest level at which even tentative conclusions are supported. Control beliefs fall below even that tentative floor, and Behavioural beliefs sit essentially on it. Despite this, the paper presents firm separate verdicts for Behavioural and Control saturation. If coders disagreed about which category a belief belonged to, a new belief at interview 13 could move between those two categories, so the separate Behavioural and Control saturation calls are shaky. The Normative verdict and the overall study-wise verdict (a new belief appeared at interview 13 in some category) are not directly undermined, so this weakens rather than destroys the main conclusion.
  - **Anchor (Study 1 Methods, Analysis paragraph, `text`):**
    > coded each belief for the presence/absence of three kinds of belief: Behavioural belief,
  - **Anchor (Study 1 Results, inter-rater reliability paragraph, `text`):**
    > Krippendorff’s alpha reliability estimates (1000 bootstrap
  - **Anchor (Study 1 Results, inter-rater reliability paragraph, `text`):**
    > were 0.67 for Behavioural beliefs, 0.93 for Normative beliefs and 0.63 for
  - **Anchor (Background, Principles for specifying data saturation, third principle, `text`):**
    > the analysis would ideally be conducted by at least two
  - **Anchor (Background, Principles for specifying data saturation, third principle, `text`):**
    > agreement levels reported to establish that the analysis is robust
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Study 1 classified every belief by construct using two independent judges coding presence/absence separately for Behavioural, Normative and Control beliefs, with reported Krippendorff alphas of 0.67, 0.93 and 0.63. Against the benchmarks of the cited Krippendorff (2004) framework (0.667 lowest for even tentative conclusions, 0.800 satisfactory), Behavioural sits essentially on the tentative floor and Control falls below it, while Normative passes. I checked the full text for a defence and found none that rehabilitates Study 1: no disagreement-resolution or consensus procedure is described, the Discussion's generic reliability caveat concerns the Study 2 application, and Study 2's later explicit decision rule 'to improve' Behavioural and Control reliability implicitly confirms the Study 1 weakness without retroactively fixing the Study 1 construct-level verdicts (which rest on the single new beliefs at interview 13 changing category). The ticket correctly limits the damage to the Behavioural and Control construct-level calls, leaving Normative and study-wise timing largely intact, hence major rather than critical.
  - **Anchor (Study 1 Methods, Analysis paragraph, `text`):**
    > coded each belief for the presence/absence of three kinds of belief: Behavioural belief,
  - **Anchor (Study 1 Results, inter-rater reliability paragraph, `text`):**
    > Krippendorff’s alpha reliability estimates (1000 bootstrap
  - **Anchor (Study 1 Results, inter-rater reliability paragraph, `text`):**
    > were 0.67 for Behavioural beliefs, 0.93 for Normative beliefs and 0.63 for
  - **Anchor (Background, Principles for specifying data saturation, third principle, `text`):**
    > the analysis would ideally be conducted by at least two
  - **Anchor (Background, Principles for specifying data saturation, third principle, `text`):**
    > agreement levels reported to establish that the analysis is robust
  - **Anchor (Study 2 Methods (decision rule added after Study 1), `text`):**
    > detail. In an attempt to improve the inter-rater reliabilities for Behavioural beliefs and

### [LOW] Study-wise total after 10 interviews exceeds the sum of the three construct totals by one (`tkt_c7dc14366e5e`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Study 1, the Results report 36 shared Behavioural beliefs, 11 shared Normative beliefs and 9 shared Control beliefs after the first 10 interviews. Those three numbers add up to 56, yet the study-wise result for all beliefs combined is given as 57. Figure 1 shows the same one-belief gap. At least one of the printed counts must therefore be wrong, or an extra unreported category has been included in the overall line. This does not change the timing conclusion, because a new shared belief still appeared at interview 13, but the exact cumulative counts in Figure 1 cannot all be correct.

**Evidence Anchors:**
- **Location:** Study 1 Results, Behavioural beliefs paragraph (`text`)
> After 10 interviews, the initial analysis sample yielded 36 shared Behavioural
- **Location:** Study 1 Results, Normative beliefs paragraph (`text`)
> the initial analysis sample had yielded 11 shared beliefs. There was one new
- **Location:** Study 1 Results, Control beliefs paragraph (`text`)
> the initial analysis sample had yielded nine shared beliefs and there were no new shared
- **Location:** Study 1 Results, study-wise saturation paragraph (`text`)
> yielded 57 shared beliefs and there were no new shared beliefs in interviews 11 or 12.

**Math / Logic Trace:**

After interview 10: Behavioural 36 + Normative 11 + Control 9 = 56 shared beliefs across the three categories. The reported all-beliefs (study-wise) total after interview 10 is 57. Difference = 57 - 56 = +1. A combined total made up of these three categories cannot exceed the sum of the category counts (it equals the sum if the categories are disjoint, and is smaller if any belief were counted in two categories). As presented in Figure 1, where the all-beliefs line is the combination of the Behavioural, Normative and Control lines, and with no extra category reported, at least one printed count is inconsistent. The saturation timing verdicts are nevertheless unchanged on the printed narrative, since new shared beliefs at interview 13 break the stopping criterion for Behavioural, Control and study-wise saturation regardless of whether the interview-10 overall total is 56 or 57; hence minor impact.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Study 1, the Results report 36 shared Behavioural beliefs, 11 shared Normative beliefs and 9 shared Control beliefs after the first 10 interviews. Those three numbers add up to 56, yet the study-wise result for all beliefs combined is given as 57. Figure 1 shows the same one-belief gap. At least one of the printed counts must therefore be wrong, or an extra unreported category has been included in the overall line. This does not change the timing conclusion, because a new shared belief still appeared at interview 13, but the exact cumulative counts in Figure 1 cannot all be correct.
  - **Anchor (Study 1 Results, Behavioural beliefs paragraph, `text`):**
    > After 10 interviews, the initial analysis sample yielded 36 shared Behavioural
  - **Anchor (Study 1 Results, Normative beliefs paragraph, `text`):**
    > the initial analysis sample had yielded 11 shared beliefs. There was one new
  - **Anchor (Study 1 Results, Control beliefs paragraph, `text`):**
    > the initial analysis sample had yielded nine shared beliefs and there were no new shared
  - **Anchor (Study 1 Results, study-wise saturation paragraph, `text`):**
    > yielded 57 shared beliefs and there were no new shared beliefs in interviews 11 or 12.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified from the Study 1 Results text: after interview 10 the three construct counts are 36 Behavioural + 11 Normative + 9 Control = 56, while the study-wise count for all beliefs combined is printed as 57, a one-belief excess that a combined total of those three categories cannot have. The Methods describe Figure 1 as exactly one line per construct type plus one 'All beliefs' line, with no fourth or extra category reported anywhere in the text, Discussion or figure notes that could explain the gap. The flaw is minor because the later narrative (new shared beliefs at interview 13) leaves every saturation timing verdict unchanged.
  - **Anchor (Study 1 Results, Behavioural beliefs paragraph, `text`):**
    > After 10 interviews, the initial analysis sample yielded 36 shared Behavioural
  - **Anchor (Study 1 Results, Normative beliefs paragraph, `text`):**
    > the initial analysis sample had yielded 11 shared beliefs. There was one new
  - **Anchor (Study 1 Results, Control beliefs paragraph, `text`):**
    > the initial analysis sample had yielded nine shared beliefs and there were no new shared
  - **Anchor (Study 1 Results, study-wise saturation paragraph, `text`):**
    > yielded 57 shared beliefs and there were no new shared beliefs in interviews 11 or 12.
  - **Anchor (Study 1 Methods, Analysis paragraph (Figure 1 construction), `text`):**
    > graphs, one for each type of belief (Behavioural, Normative and Control) and one line for

### [LOW] Abstract calls all 44 Study 2 beliefs shared, but only 35 were shared (`tkt_a6cf8d44d798`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The abstract says the 17 relatives reported 44 shared beliefs. The Study 2 Results say 44 summary beliefs were identified counting both shared and idiosyncratic beliefs, and that the total number of shared beliefs was 35. The abstract therefore labels the combined shared-plus-idiosyncratic total as shared, overstating the shared count by 9. The correct shared total of 35 is used in the Results and Discussion calculations, so the saturation timing itself is not changed by this abstract error.

**Evidence Anchors:**
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> of the bone reported 44 shared beliefs about taking genetic testing. Study-wise data
- **Location:** Study 2 Results (`text`, file `parsed/paper.md`)
> Inter-rater reliability. Forty-four summary beliefs (both shared and idiosyncratic) were
- **Location:** Study 2 Results (`text`, file `parsed/paper.md`)
> at that point. The total number of shared beliefs elicited in the study was 35.

**Math / Logic Trace:**

Abstract shared count = 44. Results combined summary beliefs (shared + idiosyncratic) = 44. Results shared total = 35. Implied idiosyncratic beliefs = 44 - 35 = 9. Overstatement = 44 - 35 = 9 beliefs, which is 9/35*100 = 25.714% above the reported shared total.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The abstract says the 17 relatives reported 44 shared beliefs. The Study 2 Results say 44 summary beliefs were identified counting both shared and idiosyncratic beliefs, and that the total number of shared beliefs was 35. The abstract therefore labels the combined shared-plus-idiosyncratic total as shared, overstating the shared count by 9. The correct shared total of 35 is used in the Results and Discussion calculations, so the saturation timing itself is not changed by this abstract error.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > of the bone reported 44 shared beliefs about taking genetic testing. Study-wise data
  - **Anchor (Study 2 Results, `text`, `parsed/paper.md`):**
    > Inter-rater reliability. Forty-four summary beliefs (both shared and idiosyncratic) were
  - **Anchor (Study 2 Results, `text`, `parsed/paper.md`):**
    > at that point. The total number of shared beliefs elicited in the study was 35.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. The Abstract calls the Study 2 total 44 shared beliefs, but the Results define 44 as summary beliefs counting both shared and idiosyncratic beliefs and separately state the total number of shared beliefs was 35. The paper defines shared beliefs as mentioned by at least two participants and idiosyncratic beliefs as mentioned by only one, so 44-35=9 beliefs were idiosyncratic, not shared. The Abstract therefore overstates the shared count by 9, which is 25.714% above the correct shared total of 35. No footnote, limitation, appendix or table note redefines these categories; the correct figure of 35 is used in the Results saturation calculations, so the timing conclusion is not changed.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > of the bone reported 44 shared beliefs about taking genetic testing. Study-wise data
  - **Anchor (Study 2 Results, `text`, `parsed/paper.md`):**
    > Inter-rater reliability. Forty-four summary beliefs (both shared and idiosyncratic) were
  - **Anchor (Study 2 Results, `text`, `parsed/paper.md`):**
    > at that point. The total number of shared beliefs elicited in the study was 35.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (4)

### [HIGH] Abstract mislabels all summary beliefs as shared beliefs in both studies (`tkt_dbf5e6c27b2d`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Abstract says Study 1 identified 84 shared beliefs and Study 2 reported 44 shared beliefs. The Results sections say 84 and 44 are the totals of all summary beliefs, shared and idiosyncratic combined, where an idiosyncratic belief was mentioned by only one participant. The shared totals are lower: Study 1 had 57 shared beliefs after 10 interviews plus 2 new at interview 13, for 59 in total, and Study 2 had 35 shared beliefs in total. Readers relying on the Abstract therefore get a shared-belief pool inflated by 25 beliefs in Study 1 and by 9 beliefs in Study 2.

**Evidence Anchors:**
- **Location:** Abstract (`text`)
> identified 84 shared beliefs of 14 general medical practitioners
- **Location:** Study 1 Results (`text`)
> Eighty-four summary beliefs (both shared and idiosyncratic) were
- **Location:** Abstract (`text`)
> reported 44 shared beliefs about taking genetic testing
- **Location:** Study 2 Results (`text`)
> Forty-four summary beliefs (both shared and idiosyncratic) were
- **Location:** Study 1 Results (`text`)
> yielded 57 shared beliefs and there were no new shared beliefs in interviews 11 or 12.
- **Location:** Study 1 Results (`text`)
> there were two new shared beliefs at interview 13
- **Location:** Study 2 Results (`text`)
> The total number of shared beliefs elicited in the study was 35.

**Math / Logic Trace:**

Study 1: shared total = 57 shared after 10 interviews + 2 new shared at interview 13 = 59. The Abstract figure of 84 exceeds this by 84 - 59 = 25 beliefs, i.e. 42.4% above the shared total, and equals the Results total that explicitly includes idiosyncratic beliefs mentioned by only one participant. Study 2: shared total is stated as 35 (cross-check from construct totals: 14 Behavioural + 9 Normative + 12 Control = 35). The Abstract figure of 44 exceeds this by 44 - 35 = 9 beliefs, i.e. 25.7% above the shared total, and again equals the Results total including idiosyncratic beliefs. The error is therefore a mislabelling of the belief category, repeated for both studies, not a rounding difference.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Abstract says Study 1 identified 84 shared beliefs and Study 2 reported 44 shared beliefs. The Results sections say 84 and 44 are the totals of all summary beliefs, shared and idiosyncratic combined, where an idiosyncratic belief was mentioned by only one participant. The shared totals are lower: Study 1 had 57 shared beliefs after 10 interviews plus 2 new at interview 13, for 59 in total, and Study 2 had 35 shared beliefs in total. Readers relying on the Abstract therefore get a shared-belief pool inflated by 25 beliefs in Study 1 and by 9 beliefs in Study 2.
  - **Anchor (Abstract, `text`):**
    > identified 84 shared beliefs of 14 general medical practitioners
  - **Anchor (Study 1 Results, `text`):**
    > Eighty-four summary beliefs (both shared and idiosyncratic) were
  - **Anchor (Abstract, `text`):**
    > reported 44 shared beliefs about taking genetic testing
  - **Anchor (Study 2 Results, `text`):**
    > Forty-four summary beliefs (both shared and idiosyncratic) were
  - **Anchor (Study 1 Results, `text`):**
    > yielded 57 shared beliefs and there were no new shared beliefs in interviews 11 or 12.
  - **Anchor (Study 1 Results, `text`):**
    > there were two new shared beliefs at interview 13
  - **Anchor (Study 2 Results, `text`):**
    > The total number of shared beliefs elicited in the study was 35.

### [MEDIUM] General Discussion transposes Study 2 Normative and Control stopping interviews (`tkt_e6097b4a9eb8`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the Study 2 Results, Normative saturation was reached after 14 interviews, while the Control criterion was met after 13 interviews and one further Control belief then appeared at interview 14. The General Discussion reverses these two stopping points, saying a Normative-only study would have stopped after 13 interviews and a Control-only study after 14 interviews. That reversed version also contradicts the next sentence in the Discussion, because stopping Control sampling after interview 14 would have included the interview-14 Control belief, so zero beliefs would have been missed on that account rather than one. The one-missed-belief statement matches the Results stopping points, not the Discussion stopping points.

**Evidence Anchors:**
- **Location:** Study 2 Results, Normative beliefs (`text`)
> of the stopping criterion thus suggests that construct saturation was reached after 14
- **Location:** Study 2 Results, Control beliefs (`text`)
> met after 13 interviews, but if interviewing had ceased at that point, one further Control
- **Location:** Study 2 Results, Control beliefs (`text`)
> belief would have been missed (at interview 14).
- **Location:** General Discussion (`text`)
> have ceased sampling after 15 interviews; a study to investigate only Normative beliefs
- **Location:** General Discussion (`text`)
> would have ceased sampling after 13 interviews; and a study to investigate only Control
- **Location:** General Discussion (`text`)
> beliefs would have ceased sampling after 14 interviews. If this had occurred, one shared

**Math / Logic Trace:**

Results stopping points: Behavioural 15, Normative 14, Control 13. Discussion stopping points: Behavioural 15, Normative 13, Control 14. The Normative and Control values are exactly transposed. The missed Control belief occurred at interview 14, so missed = 1 when the Control stop is 13 (Results) and missed = 0 when the Control stop is 14 (Discussion). No new Normative belief after interview 11 is reported, so the transposition does not create a Normative miss either way. Hence the Discussion paragraph is internally inconsistent: its stated stopping points imply 0 missed beliefs, while its stated result is 1 missed belief.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the Study 2 Results, Normative saturation was reached after 14 interviews, while the Control criterion was met after 13 interviews and one further Control belief then appeared at interview 14. The General Discussion reverses these two stopping points, saying a Normative-only study would have stopped after 13 interviews and a Control-only study after 14 interviews. That reversed version also contradicts the next sentence in the Discussion, because stopping Control sampling after interview 14 would have included the interview-14 Control belief, so zero beliefs would have been missed on that account rather than one. The one-missed-belief statement matches the Results stopping points, not the Discussion stopping points.
  - **Anchor (Study 2 Results, Normative beliefs, `text`):**
    > of the stopping criterion thus suggests that construct saturation was reached after 14
  - **Anchor (Study 2 Results, Control beliefs, `text`):**
    > met after 13 interviews, but if interviewing had ceased at that point, one further Control
  - **Anchor (Study 2 Results, Control beliefs, `text`):**
    > belief would have been missed (at interview 14).
  - **Anchor (General Discussion, `text`):**
    > have ceased sampling after 15 interviews; a study to investigate only Normative beliefs
  - **Anchor (General Discussion, `text`):**
    > would have ceased sampling after 13 interviews; and a study to investigate only Control
  - **Anchor (General Discussion, `text`):**
    > beliefs would have ceased sampling after 14 interviews. If this had occurred, one shared

### [MEDIUM] Table 1 review summary overstates consistency of saturation definitions (`tkt_c209073de442`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Background says the definitions in the reviewed papers were consistent and meant that no new themes, findings, concepts or problems were evident. Table 1 itself quotes exceptions to that summary. One entry defines saturation as a sufficient number of field observations for specific time periods and days, which is a coverage criterion rather than a no-new-themes criterion. A Table 1 footnote also describes a within-participant use of the term, where the interviewee had said all they wanted to say, and notes that this type does not relate to sample size. The blanket consistency statement therefore overgeneralises the very quotations presented as the review evidence, even though the broader point that stopping decisions were often unclear remains supported.

**Evidence Anchors:**
- **Location:** Background, review of Social Science and Medicine papers (`text`)
> consistent; data saturation meant that no new themes, findings, concepts or problems
- **Location:** Table 1, entry 8 (`table`)
> Saturation (i.e., a sufficient number of field observations) was reached for specific time periods of the
- **Location:** Table 1 footnote (`footnote`)
> a This paper appeared to use this term as a within-participant term, i.e., the interviewer felt that it was appropriate to end the interview because
- **Location:** Table 1 footnote (`footnote`)
> This type of saturation is important but, as it does not relate to sample size,

**Math / Logic Trace:**

The Background claim is universal in form: definitions were consistent and meant no new themes, findings, concepts or problems. A single quoted counterexample defeats a universal consistency claim, and Table 1 supplies two kinds of exception: entry 8 defines saturation by a sufficient number of field observations for time periods and days, and the Table 1 footnote describes a within-participant meaning that the authors themselves say does not relate to sample size. These exceptions do not change the count of papers mentioning saturation, but they mean the summarised definition does not accurately describe all of the quoted definitions.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Background says the definitions in the reviewed papers were consistent and meant that no new themes, findings, concepts or problems were evident. Table 1 itself quotes exceptions to that summary. One entry defines saturation as a sufficient number of field observations for specific time periods and days, which is a coverage criterion rather than a no-new-themes criterion. A Table 1 footnote also describes a within-participant use of the term, where the interviewee had said all they wanted to say, and notes that this type does not relate to sample size. The blanket consistency statement therefore overgeneralises the very quotations presented as the review evidence, even though the broader point that stopping decisions were often unclear remains supported.
  - **Anchor (Background, review of Social Science and Medicine papers, `text`):**
    > consistent; data saturation meant that no new themes, findings, concepts or problems
  - **Anchor (Table 1, entry 8, `table`):**
    > Saturation (i.e., a sufficient number of field observations) was reached for specific time periods of the
  - **Anchor (Table 1 footnote, `footnote`):**
    > a This paper appeared to use this term as a within-participant term, i.e., the interviewer felt that it was appropriate to end the interview because
  - **Anchor (Table 1 footnote, `footnote`):**
    > This type of saturation is important but, as it does not relate to sample size,

### [MEDIUM] Pooled 3 percent missed-belief figure masks the Control-only miss rate (`tkt_e99765e58d18`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The General Discussion assesses construct-level stopping using three single-construct hypothetical studies, then reports that one missed belief out of the total of 35 shared beliefs, or 3%, would have been missed. The one missed belief was a Control belief. In the Control-only hypothetical study that the paragraph itself poses, the relevant pool is the 12 shared Control beliefs in Study 2 (11 after 10 interviews plus the one at interview 14), so the miss rate for that hypothetical study is 1 of 12, or 8.3%, not 1 of 35. Pooling Behavioural and Normative beliefs that a Control-only study would not be investigating dilutes the miss rate nearly threefold. The paragraph then compares this pooled belief percentage with a per-study 5% significance criterion, which mixes a percentage of beliefs missed with a probability per study.

**Evidence Anchors:**
- **Location:** Study 2 Results, Control beliefs (`text`)
> analysis sample had yielded 11 shared Control beliefs. The criteria for saturation were
- **Location:** Study 2 Results, Control beliefs (`text`)
> belief would have been missed (at interview 14).
- **Location:** Study 2 Results, Behavioural beliefs (`text`)
> In all, 14 shared behavioural beliefs were elicited.
- **Location:** General Discussion (`text`)
> belief from the sample interviewed (out of the total of 35), or 3%, would have been
- **Location:** General Discussion (`text`)
> (in the same way that the 0.05 significance criterion for quantitative studies allows that a
- **Location:** General Discussion (`text`)
> Type 1 error may be made in approximately 5% of studies). We therefore suggest that

**Math / Logic Trace:**

Pooled calculation as printed: 1 missed / 35 total shared beliefs = 2.86%, rounded to 3%. Control-only calculation for the hypothetical Control study posed in the same paragraph: Control total = 11 shared Control beliefs after 10 interviews + 1 further Control belief at interview 14 = 12; missed rate = 1 / 12 = 8.33%. Ratio: 8.33 / 2.86 = 2.92, so pooling understates the affected construct miss rate by nearly a factor of three. Separately, 5% Type 1 error is a probability per study of a false positive decision, whereas 3% here is a share of beliefs missed; the two percentages have different denominators and are not directly comparable measures of stopping-rule error.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The General Discussion assesses construct-level stopping using three single-construct hypothetical studies, then reports that one missed belief out of the total of 35 shared beliefs, or 3%, would have been missed. The one missed belief was a Control belief. In the Control-only hypothetical study that the paragraph itself poses, the relevant pool is the 12 shared Control beliefs in Study 2 (11 after 10 interviews plus the one at interview 14), so the miss rate for that hypothetical study is 1 of 12, or 8.3%, not 1 of 35. Pooling Behavioural and Normative beliefs that a Control-only study would not be investigating dilutes the miss rate nearly threefold. The paragraph then compares this pooled belief percentage with a per-study 5% significance criterion, which mixes a percentage of beliefs missed with a probability per study.
  - **Anchor (Study 2 Results, Control beliefs, `text`):**
    > analysis sample had yielded 11 shared Control beliefs. The criteria for saturation were
  - **Anchor (Study 2 Results, Control beliefs, `text`):**
    > belief would have been missed (at interview 14).
  - **Anchor (Study 2 Results, Behavioural beliefs, `text`):**
    > In all, 14 shared behavioural beliefs were elicited.
  - **Anchor (General Discussion, `text`):**
    > belief from the sample interviewed (out of the total of 35), or 3%, would have been
  - **Anchor (General Discussion, `text`):**
    > (in the same way that the 0.05 significance criterion for quantitative studies allows that a
  - **Anchor (General Discussion, `text`):**
    > Type 1 error may be made in approximately 5% of studies). We therefore suggest that


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
