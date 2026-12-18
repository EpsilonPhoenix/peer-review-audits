# Audit Report: From Anecdotal Evidence to Quantitative Evaluation Methods: A Systematic Review on Evaluating Explainable AI

## Executive Summary

- **Paper ID:** `10_1145_3583558_5e563fd47d`
- **Status:** `completed`
- **Authors:** Meike Nauta, Jan Trienes, Shreyasi Pathak, Elisa Nguyen, Michelle Peters, Yasmin Alyssa Schmitt, Jörg Schlötterer, Maurice van Keulen, Christin Seifert
- **Year:** 2023
- **Venue:** ACM Computing Surveys
- **Discipline:** Physical Sciences
- **DOI:** `10.1145/3583558`
- **arXiv ID:** `2201.08164`
- **Paper Type:** `review_survey`
- **Identification Strategy:** No causal identification strategy; systematic literature review with structured descriptive content analysis and frequency statistics. Papers were collected via a DBLP title-keyword search at 12 conferences for 2014-2020, screened by manual inclusion criteria, and manually coded along six XAI dimensions and evaluation practices.
- **Generated At:** 2026-12-18 01:13:27 UTC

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
| Total Tickets | 3 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Section 5, Figure 6a and summary statistics]: Among the 312 papers that introduce an XAI method, 33% evaluate exclusively with anecdotal evidence (about 1 in 3), 58% apply quantitative evaluation, and 22% evaluate with human subjects in a user study (about 1 in 5), of which 23% of those user-study papers use domain experts in application-grounded evaluation.
  > 22% evaluated with human subjects in a user study, of which 23% evaluated with domain experts, i.e. applicationgrounded [66].
- **`C2`** [Section 3.1 Paper Selection; Figure 1; Supplementary Section 7.3.1-7.3.2]: The structured corpus contained 606 initially retrieved papers; after manually excluding companion papers 494 remained, applying the inclusion criterion (original work introducing, applying and/or evaluating a method for explaining a machine learning model) left 361 included papers, of which 312 introduce an XAI method and 49 only apply and/or evaluate an existing XAI method.
  > This search, conducted on 4th of May 2021, resulted in 606 papers.
- **`C3`** [Abstract; Section 3.3 and Table 2; Sections 6.1-6.12] (Tables: Table 2): Explainability is presented as a multi-faceted, non-binary concept decomposed into 12 conceptual explanation-quality properties (the Co-12: Correctness, Completeness, Consistency, Continuity, Contrastivity, Covariate complexity, Compactness, Composition, Confidence, Context, Coherence, Controllability), which form the categorization scheme for reviewing evaluation methods.
  > Table 2. Our Co-12 explanation quality properties, grouped by their most prominent dimension: Content, Presentation or User.
- **`C4`** [Section 5, Figure 6b and discussion of number of unique Co-12 properties per paper; Section 7 Implications]: Most papers that introduce an XAI method and quantitatively evaluate it evaluate only one or two Co-12 properties: 73 papers quantitatively evaluated exactly one Co-12 property (often Coherence), and Coherence and Output-completeness are the properties evaluated most often, followed by Correctness, Compactness and Covariate complexity.
  > 73 papers in our set quantitatively evaluated exactly one Co-12 property, which was often Coherence.
- **`C5`** [Introduction summary; Section 5, Figure 5; Supplementary Section 7.2] (Tables: Table 1): In the 312 papers introducing an XAI method, feature importance is the most common explanation type (27%; heatmaps and localization are next at about 21% each), (deep) neural networks are by far the most common model explained (75%), and outcome explanation of a single prediction is the dominant problem type (64%), ahead of model inspection (30%).
  > feature importance is the most common explanation type

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [HIGH] Main-text-only coding can inflate the anecdotal-only rate (`tkt_aa8cee9c8f52`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `meta_reviewer` / `muse-ember-1.1-max`

**Summary:** The review coded evaluation from the main content only and explicitly did not consider appendices or supplementary material, yet the headline result is stated without that qualification as the share of papers that evaluated exclusively with anecdotal evidence. Any paper whose quantitative check appears only in an appendix or supplement is therefore counted as anecdotal-only even though the paper as a whole contains quantitative evaluation. The bias is one-directional: it can only move papers from quantitative to anecdotal-only, so the reported 33% is an upper bound on the paper-level anecdotal-only share and no sensitivity check is provided.

**Evidence Anchors:**
- **Location:** Section 3.2, review protocol (`text`, file `parsed/paper.md`)
> do not consider appendices and supplementary material.
- **Location:** Section 5, summary statistics (`text`, file `parsed/paper.md`)
> 33% only evaluated with anecdotal evidence

**Math / Logic Trace:**

Logic: let a paper be coded quantitative if a quantitative evaluation is found in the searched material. Searching the main text only means a paper with quantitative evaluation only in an appendix/supplement is classified anecdotal-only, while no paper is misclassified in the opposite direction under this rule. Arithmetic with hardcoded paper numbers (312 introducing papers; 103 is the integer that rounds to the reported 33%, since 103/312 = 33.01%): each reclassified paper lowers the rate by 1/312 = 0.32 percentage points, so 10 appendix-only quantitative papers would move 33.01% to 29.81%, 20 to 26.60%, and 30 to 23.40%, as printed by the verification script. The script is a sensitivity bound, not a claim that any specific count is hidden in appendices; the flaw is coding on a narrower source than the unqualified headline claim with no sensitivity analysis. The same main-text-only rule also affects the Co-12 counts behind C4.

**Deliberation Transcript (R1–R4):**
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED_BY_META`
  - **Rationale:** The review coded evaluation from the main content only and explicitly did not consider appendices or supplementary material, yet the headline result is stated without that qualification as the share of papers that evaluated exclusively with anecdotal evidence. Any paper whose quantitative check appears only in an appendix or supplement is therefore counted as anecdotal-only even though the paper as a whole contains quantitative evaluation. The bias is one-directional: it can only move papers from quantitative to anecdotal-only, so the reported 33% is an upper bound on the paper-level anecdotal-only share and no sensitivity check is provided.
  - **Anchor (Section 3.2, review protocol, `text`, `parsed/paper.md`):**
    > do not consider appendices and supplementary material.
  - **Anchor (Section 5, summary statistics, `text`, `parsed/paper.md`):**
    > 33% only evaluated with anecdotal evidence
- **R3 — `reviewer` (muse-ember-1.1-max):** `PROPOSED_BY_META` → `CONSENSUS_FLAW`
  - **Rationale:** I agree, with this refinement: the problem is a scope mismatch, not a claim that a specific number of papers hid quantitative work in appendices. The protocol says each paper was reviewed from its main content only, with appendices and supplementary material not considered, but the abstract and summary present the 1-in-3 / 33% anecdotal-only result without that main-content qualification. Under this rule a paper whose quantitative check appears only in an appendix would be coded anecdotal-only, and the error can only inflate the anecdotal-only share (never deflate it). The sensitivity script uses hardcoded paper numbers: 312 introducing papers and 103 as the central count consistent with the rounded 33% (102-104 would also round to 33%). Each reclassified paper is 0.32 percentage points, so 10 such papers would move 33.01% to 29.81%, 20 to 26.60%, and 30 to 23.40%. Disclosing the main-content rule in the methods does not cure the unqualified headline, and no sensitivity count is provided.
  - **Anchor (Section 3.2, review protocol, `text`, `parsed/paper.md`):**
    > For each included paper, we review the main content and do not consider appendices and supplementary material.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > 1 in 3 papers evaluate exclusively with anecdotal evidence
  - **Anchor (Section 5, summary statistics, `text`, `parsed/paper.md`):**
    > 33% only evaluated with anecdotal evidence
  - **Verification Command (`analysis`):** `python3 -c "n=312; a=103; [print(f'k={k} corrected_anecdotal={a-k} rate_pct={100*(a-k)/n:.2f}') for k in (0,10,20,30)]; print(f'one_paper_pp={100/n:.2f}')"` (exit `0` — k=0 corrected_anecdotal=103 rate_pct=33.01; k=10 corrected_anecdotal=93 rate_pct=29.81; k=20 corrected_anecdotal=83 rate_pct=26.60; k=30 corrected_anecdotal=73 rate_pct=23.40; one_paper_pp=0.32)

### [HIGH] No independent reliability check for evaluation coding (`tkt_d049915fd82b`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `meta_reviewer` / `muse-ember-1.1-max`

**Summary:** Double review with reported agreement covers only the decision of whether a paper is included (68 of 81 papers in agreement). The subjective labels that generate every headline percentage in this scope - anecdotal-only versus quantitative evaluation, user-study and application-grounded status, explanation/model/problem types, and which Co-12 properties were evaluated - were not independently double-coded with any reported agreement statistic; the text describes individual coding with team discussion plus a re-check of evaluation categorization by the first author. Readers therefore cannot tell how much of the reported percentages reflects coder disagreement rather than differences between papers.

**Evidence Anchors:**
- **Location:** Supplementary Section 7.3.3, inclusion and reviewing process (`appendix`, file `parsed/paper.md`)
> The two reviewers were in agreement on the inclusion decision for 68 out of 81 papers
- **Location:** Supplementary Section 7.3.3, inclusion and reviewing process (`appendix`, file `parsed/paper.md`)
> the first author did an extra check regarding the categorization of evaluation methods of all included papers.
- **Location:** Section 5, summary statistics (`text`, file `parsed/paper.md`)
> 58% applied quantitative evaluation

**Math / Logic Trace:**

Scope check with hardcoded paper numbers: double-checked papers are 81 of 361 included papers (22.4%), with 68/81 = 84.0% agreement explicitly tied to the inclusion decision; the kappa and MCC values in the same paragraph likewise summarize inclusion agreement on a subset the authors note over-represents difficult, low-confidence papers. No agreement count or coefficient is reported for the evaluation labels, and a same-team re-check by the first author is not independent double coding. Stakes arithmetic from the script: one paper is 0.32 percentage points of the 312-paper denominator, so even a 5% label disagreement (about 16 papers) would shift a headline rate by 5.13 percentage points - larger than the whole-number rounding used in the summary bullets. The flaw is the absence of reliability evidence for the coded variables, not a claim that a specific error rate occurred.

**Deliberation Transcript (R1–R4):**
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED_BY_META`
  - **Rationale:** Double review with reported agreement covers only the decision of whether a paper is included (68 of 81 papers in agreement). The subjective labels that generate every headline percentage in this scope - anecdotal-only versus quantitative evaluation, user-study and application-grounded status, explanation/model/problem types, and which Co-12 properties were evaluated - were not independently double-coded with any reported agreement statistic; the text describes individual coding with team discussion plus a re-check of evaluation categorization by the first author. Readers therefore cannot tell how much of the reported percentages reflects coder disagreement rather than differences between papers.
  - **Anchor (Supplementary Section 7.3.3, inclusion and reviewing process, `appendix`, `parsed/paper.md`):**
    > The two reviewers were in agreement on the inclusion decision for 68 out of 81 papers
  - **Anchor (Supplementary Section 7.3.3, inclusion and reviewing process, `appendix`, `parsed/paper.md`):**
    > the first author did an extra check regarding the categorization of evaluation methods of all included papers.
  - **Anchor (Section 5, summary statistics, `text`, `parsed/paper.md`):**
    > 58% applied quantitative evaluation
- **R3 — `reviewer` (muse-ember-1.1-max):** `PROPOSED_BY_META` → `CONSENSUS_FLAW`
  - **Rationale:** I agree. The double-checking described in the paper is explicitly about inclusion criteria: for 81 papers the inclusion criteria were checked by two reviewers, and the 68-of-81 agreement (84.0%) and the kappa/MCC values in that paragraph summarize the inclusion decision. The labels that produce the headline percentages in this scope - anecdotal-only versus quantitative evaluation, user-study and application-grounded status, explanation/model/problem types, and which Co-12 properties were evaluated - were coded individually with team discussion, followed by a re-check of evaluation categorization by the first author. That re-check may reduce errors, but it is not independent double coding and it yields no agreement rate for the evaluation labels. The stakes are material at the reported precision: one paper is 0.32 percentage points of the 312-paper denominator, so about 16 disputed labels would shift a headline rate by 5.13 percentage points. I do not claim that a specific error rate occurred; the flaw is the absence of reliability evidence for the coded variables behind the percentages.
  - **Anchor (Supplementary Section 7.3.3, inclusion and reviewing process, `appendix`, `parsed/paper.md`):**
    > For 81 papers, the inclusion criteria were checked by two reviewers in order to measure the inter-rater agreement for quality assurance.
  - **Anchor (Supplementary Section 7.3.3, inclusion and reviewing process, `appendix`, `parsed/paper.md`):**
    > The two reviewers were in agreement on the inclusion decision for 68 out of 81 papers
  - **Anchor (Supplementary Section 7.3.3, inclusion and reviewing process, `appendix`, `parsed/paper.md`):**
    > the first author did an extra check regarding the categorization of evaluation methods of all included papers.
  - **Anchor (Section 5, summary statistics, `text`, `parsed/paper.md`):**
    > 58% applied quantitative evaluation
  - **Verification Command (`analysis`):** `python3 -c "print(f'inclusion_agreement_pct={100*68/81:.1f}'); print(f'one_paper_of_312_pp={100/312:.2f}'); print(f'16_papers_of_312_pct={100*16/312:.2f}')"` (exit `0` — inclusion_agreement_pct=84.0; one_paper_of_312_pp=0.32; 16_papers_of_312_pct=5.13)

### [HIGH] Headline evaluation accounting omits the residual qualitative group (`tkt_da1a16e1ad7f`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `meta_reviewer` / `muse-ember-1.1-max`

**Summary:** The Section 5 summary reports 33% anecdotal-only and 58% quantitative evaluation among the 312 papers introducing an XAI method, but those two groups sum to only about 91%. The review protocol itself distinguishes qualitative from quantitative measures for non-anecdotal evaluations, yet the residual group - roughly 28 papers with neither exclusively anecdotal nor quantitative evaluation - is never reported in the summary bullets or Figure 6a account. A reader naturally treating the bullets as a complete breakdown will overstate the quantitative share as the complement of 33%.

**Evidence Anchors:**
- **Location:** Section 5, summary statistics (`text`, file `parsed/paper.md`)
> 33% only evaluated with anecdotal evidence
- **Location:** Section 5, summary statistics (`text`, file `parsed/paper.md`)
> 58% applied quantitative evaluation
- **Location:** Section 3.3, review protocol for evaluation (`text`, file `parsed/paper.md`)
> whether the measure is qualitative or quantitative and which property is evaluated.
- **Location:** Section 5, Figure 6b discussion (`text`, file `parsed/paper.md`)
> 73 papers in our set quantitatively evaluated exactly one Co-12 property, which was often Coherence.

**Math / Logic Trace:**

Figure 6b bar labels for papers evaluating 1 to 6 Co-12 properties are 73, 56, 33, 16, 1 and 2 papers, summing to 181 quantitative papers; 181/312 = 58.01%, matching the reported 58%. The anecdotal-only count must be 102, 103 or 104 papers to round to 33% of 312. The residual neither-group is therefore 312 - 181 - 103 = 28 papers (8.97%) at the central value, and 27 to 29 papers (8.65% to 9.29%) across the rounding range, exactly as printed by the verification script. Because exclusively-anecdotal and quantitative are mutually exclusive by definition, this residual is real and corresponds to the qualitative-evaluation branch of the authors' own protocol, which the headline summary never quantifies.

**Deliberation Transcript (R1–R4):**
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED_BY_META`
  - **Rationale:** The Section 5 summary reports 33% anecdotal-only and 58% quantitative evaluation among the 312 papers introducing an XAI method, but those two groups sum to only about 91%. The review protocol itself distinguishes qualitative from quantitative measures for non-anecdotal evaluations, yet the residual group - roughly 28 papers with neither exclusively anecdotal nor quantitative evaluation - is never reported in the summary bullets or Figure 6a account. A reader naturally treating the bullets as a complete breakdown will overstate the quantitative share as the complement of 33%.
  - **Anchor (Section 5, summary statistics, `text`, `parsed/paper.md`):**
    > 33% only evaluated with anecdotal evidence
  - **Anchor (Section 5, summary statistics, `text`, `parsed/paper.md`):**
    > 58% applied quantitative evaluation
  - **Anchor (Section 3.3, review protocol for evaluation, `text`, `parsed/paper.md`):**
    > whether the measure is qualitative or quantitative and which property is evaluated.
  - **Anchor (Section 5, Figure 6b discussion, `text`, `parsed/paper.md`):**
    > 73 papers in our set quantitatively evaluated exactly one Co-12 property, which was often Coherence.
- **R3 — `reviewer` (muse-ember-1.1-max):** `PROPOSED_BY_META` → `CONSENSUS_FLAW`
  - **Rationale:** I agree, with one refinement on labelling: the arithmetic fact is an unreported remainder, and its most likely home is the qualitative branch of the authors' own protocol. Figure 6b bar labels for papers evaluating 1 to 6 Co-12 properties are 73, 56, 33, 16, 1 and 2 papers, summing to 181 quantitative papers; 181/312 = 58.01%, matching the reported 58%. A count of 102, 103 or 104 papers would each round to the reported 33% anecdotal-only. The residual neither-group is therefore 312 - 181 - (102 to 104) = 29 to 27 papers (9.29% to 8.65%), i.e. about 28 papers (8.97%) at the central value. Exclusively-anecdotal and quantitative are mutually exclusive, so this remainder is real; the protocol distinguishes qualitative from quantitative measures for non-anecdotal evaluations, yet the summary bullets never quantify the remainder. A reader treating 33% anecdotal-only as implying a 67% quantitative complement would overstate the quantitative share by about 9 percentage points. I agree the headline accounting is incomplete.
  - **Anchor (Section 5, summary statistics, `text`, `parsed/paper.md`):**
    > 33% only evaluated with anecdotal evidence
  - **Anchor (Section 5, summary statistics, `text`, `parsed/paper.md`):**
    > 58% applied quantitative evaluation
  - **Anchor (Section 3.3, review protocol for evaluation, `text`, `parsed/paper.md`):**
    > whether the measure is qualitative or quantitative and which property is evaluated.
  - **Anchor (Section 5, Figure 6b discussion, `text`, `parsed/paper.md`):**
    > 73 papers in our set quantitatively evaluated exactly one Co-12 property, which was often Coherence.
  - **Verification Command (`analysis`):** `python3 -c "bars=[73,56,33,16,1,2]; q=sum(bars); print(f'quantitative_total={q}'); print(f'quantitative_pct={100*q/312:.2f}'); [print(f'anecdotal={a} residual={312-q-a} residual_pct={100*(312-q-a)/312:.2f}') for a in (102,103,104)]"` (exit `0` — quantitative_total=181; quantitative_pct=58.01; anecdotal=102 residual=29 residual_pct=9.29; anecdotal=103 residual=28 residual_pct=8.97; anecdotal=104 residual=27 residual_pct=8.65)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
