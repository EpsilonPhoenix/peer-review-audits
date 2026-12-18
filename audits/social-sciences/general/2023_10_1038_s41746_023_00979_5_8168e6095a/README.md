# Audit Report: Systematic review and meta-analysis of AI-based conversational agents for promoting mental health and well-being

## Executive Summary

- **Paper ID:** `10_1038_s41746_023_00979_5_8168e6095a`
- **Status:** `in_review`
- **Authors:** Han Zao Li, Renwen Zhang, Yi‐Chieh Lee, Robert E. Kraut, David C. Mohr
- **Year:** 2023
- **Venue:** npj Digital Medicine
- **Discipline:** Social Sciences
- **DOI:** `10.1038/s41746-023-00979-5`
- **PMCID:** `PMC10730549`
- **Paper Type:** `meta_analysis`
- **Identification Strategy:** Systematic review and three-level random-effects meta-analysis of randomized controlled trials (Hedges' g from post-intervention means/SDs), with mixed-effects subgroup analyses and meta-regression for moderators; no additional causal identification beyond pooling RCT contrasts against varied control conditions
- **Generated At:** 2026-12-18 01:42:22 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 6 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 4 |
| Total Tickets | 10 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | medium: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Results of Meta-analysis] (Tables: Table 1, Fig. 3): AI-based conversational agents significantly reduce overall psychological distress versus control conditions (Hedges' g=0.7, 95% CI 0.18-1.22), based on 13 trials examining distress among 15 RCTs totalling 1,744 participants, with leave-one-out estimates ranging from 0.529 to 0.787 but very high heterogeneity (Q=267.98, p<0.001, I2=95.3%).
  > psychological distress, with an effect size of g=0.7 (95% CI 0.18-1.22). The “leave-one-out”
- **`C2`** [Abstract; Results of Meta-analysis (Supplementary Fig. 1-4)] (Tables: Table 1, Supplementary Fig. 1-4): For specific outcomes, AI-based CAs significantly improve depression (g=0.644, 95% CI 0.17-1.12) but do not significantly affect anxiety (g=0.65, 95% CI -0.46 to 1.77), positive affect (g=0.07, 95% CI -0.43 to 0.57), or negative affect (g=0.52, 95% CI -0.67 to 1.71).
  > depression (g=0.644, 95% CI 0.17-1.12). However, they did not significantly impact anxiety
- **`C3`** [Abstract; Results of Meta-analysis] (Tables: Table 1, Fig. 4, Supplementary Table 5): AI-based CAs do not significantly improve overall psychological well-being (g=0.32, 95% CI -0.13 to 0.78), based on only eight trials versus 13 for psychological distress, with high heterogeneity (Q=85.7, p<0.001, I2=91.3%) and GRADE evidence rated low.
  > (g=0.32; 95% CI -0.13-0.78), perhaps because of insufficient power. Only eight trials
- **`C4`** [Abstract; Results of Meta-analysis, subgroup analyses; Discussion] (Tables: Table 1, Table 2, Table 4, Supplementary Table 6): Reductions in psychological distress are moderated by CA and participant features: generative CAs (g=1.244) outperform retrieval-based CAs (g=0.523, p=0.019), multimodal/voice-based CAs (g=0.828) outperform text-based CAs (g=0.665, p=0.045), smartphone/tablet apps (g=0.963) and instant messengers (g=0.751) outperform web-based platforms (g=-0.075, p=0.046), middle-aged/older adults (g=0.846) benefit more than adolescents/young adults (g=0.64, p=0.044), and clinical/subclinical populations (g=1.069) benefit far more than non-clinical populations (g=0.107, p=0.005); female percentage and control-group type do not significantly moderate distress effects.
  > generative CAs (g=1.244) in contrast to retrieval-based ones (g=0.523, F(2, 19)=4.883, p=0.019),
- **`C5`** [Abstract; Narrative synthesis of user engagement and experience; Table 3; Discussion] (Tables: Table 3): User experience with AI-based CAs is shaped by the human-AI therapeutic relationship and empathic communication, content quality/engagement, and effective communication, while communication breakdowns are the predominant negative experience; this rests on a narrative/thematic synthesis of open-ended feedback from 10 studies, with therapeutic-relationship factors reported in eight studies and communication breakdowns in eight studies.
  > largely shaped by the quality of human-AI therapeutic relationships, content engagement, and

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_ede98cc7ad4b` | `p_density` | `MEDIUM` | document | near_05=3/5 (60.0%) | caliper_binom_p=0.0611 | Disproportionate clustering of borderline p-values near 0.05: 3 of 5 p-values in [0.001, 0.050] fall in [0.040, 0.050] (60.0% vs 20.4% uniform). (`p in [0.040,0.050]: 3/5; \|z\| in [1.96,2.05]: 3/5`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 6)

### [CRITICAL] Distress moderator F-tests have the wrong degrees of freedom and test the wrong null hypothesis (`tkt_6ea27cb02217`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper says generative, multimodal, older and clinical subgroups beat their counterparts, citing F tests. But a two-group comparison should have 1 numerator degree of freedom, not 2, and the platform test should have 2, not 3. The degrees of freedom follow the number of subgroups exactly, which is the signature of a test asking whether these subgroup effects differ from zero at all, rather than whether the subgroups differ from each other. Recomputing the p-values from the printed F values and degrees of freedom reproduces the reported p-values exactly, confirming they belong to that wrong test. The multimodal claim also fails a basic arithmetic bound: a difference of only 0.163 cannot yield p=0.045 given how imprecise the subgroup estimates must be. As reported, none of the five claimed distress moderations is actually demonstrated.

**Evidence Anchors:**
- **Location:** Results of Meta-analysis, subgroup analyses for psychological distress (`text`, file `parsed/paper.md`)
> generative CAs (g=1.244) in contrast to retrieval-based ones (g=0.523, F(2, 19)=4.883, p=0.019),
- **Location:** Results of Meta-analysis, subgroup analyses for psychological distress (`text`, file `parsed/paper.md`)
> (g=0.665, F (2, 19) = 3.655, p = 0.045). Additionally, the effect was stronger when the
- **Location:** Results of Meta-analysis, subgroup analyses for psychological distress (`text`, file `parsed/paper.md`)
> (g=0.751), than that observed for web-based platforms (g=-0.075, F (3,18) =3.261, p=0.046). As
- **Location:** Results of Meta-analysis, subgroup analyses for psychological distress (`text`, file `parsed/paper.md`)
> (g=0.846) in comparison with adolescents/young adults (g=0.64, F (2, 19) =3.691, p=0.044).
- **Location:** Results of Meta-analysis, subgroup analyses for psychological distress (`text`, file `parsed/paper.md`)
> clinical/subclinical population (g=1.069) compared to non-clinical population (g=0.107, F (2,19)
- **Location:** Results of Meta-analysis, gender meta-regression for psychological distress (`text`, file `parsed/paper.md`)
> psychological distress (g=-0.47, F (1, 19) =0.105, p=0.749). Similarly, CA intervention effects
- **Location:** Results of Meta-analysis, distress heterogeneity (Fig. 3) (`text`, file `parsed/paper.md`)
> (Q = 267.98, df = 20, p = 0.00, I2=95.3%)
- **Location:** Results of Meta-analysis, well-being heterogeneity (Fig. 4) (`text`, file `parsed/paper.md`)
> (Q = 85.70, df = 13, p = 0.00, I2=91.3%)
- **Location:** Results of Meta-analysis, subgroup analyses for psychological well-being (`text`, file `parsed/paper.md`)
> p=0.51), health status (F(2, 12)=1.624, p=0.238), the response generation approach (F(2, 12)
- **Location:** Meta-analysis methods, subgroup analyses (`text`, file `parsed/paper.md`)
> mixed-effects models for the subgroup analyses, while a meta-regression approach was employed

**Math / Logic Trace:**

A test that subgroup means differ must have numerator df = number of subgroups minus 1: 1 for every two-subgroup moderator (generation, interaction mode, age, health status) and 2 for the three delivery platforms actually present in each outcome. Every categorical moderator is instead reported with numerator df equal to the number of subgroups: F(2,19) for all binary distress moderators, F(3,18) for distress platform, F(2,12) for binary well-being moderators and F(3,11) for well-being platform. The denominator pattern confirms one coefficient per subgroup was fitted (no overall intercept): distress has 21 effect sizes (Q df=20), so binary models have residual df 19=21-2 and platform 18=21-3; well-being has 14 effect sizes (Q df=13), giving 12=14-2 and 11=14-3. The omnibus test of all subgroup coefficients jointly equals zero ('all subgroup effects are zero') is not a test that the subgroups differ from each other. The continuous gender moderator is correctly reported with 1 numerator df, showing the 2-df binary tests are not a reporting convention. Recomputing p from F with the printed dfs reproduces every reported p to rounding (script), proving the p-values belong to the wrong (joint) test. The correct difference test cannot be recovered from a joint F, so none of the five claimed distress moderations is established by the reported tests. Independently, the multimodal claim is impossible as a difference test: the reported difference is |0.828-0.665|=0.163, but even with zero heterogeneity and treating all effect sizes as independent, the fixed-effect lower bound on the SE of the difference (from the Fig. 3 confidence intervals) is 0.137, capping |z| at 1.19 and forcing p>=0.234, not p=0.045 (script).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper says generative, multimodal, older and clinical subgroups beat their counterparts, citing F tests. But a two-group comparison should have 1 numerator degree of freedom, not 2, and the platform test should have 2, not 3. The degrees of freedom follow the number of subgroups exactly, which is the signature of a test asking whether these subgroup effects differ from zero at all, rather than whether the subgroups differ from each other. Recomputing the p-values from the printed F values and degrees of freedom reproduces the reported p-values exactly, confirming they belong to that wrong test. The multimodal claim also fails a basic arithmetic bound: a difference of only 0.163 cannot yield p=0.045 given how imprecise the subgroup estimates must be. As reported, none of the five claimed distress moderations is actually demonstrated.
  - **Anchor (Results of Meta-analysis, subgroup analyses for psychological distress, `text`, `parsed/paper.md`):**
    > generative CAs (g=1.244) in contrast to retrieval-based ones (g=0.523, F(2, 19)=4.883, p=0.019),
  - **Anchor (Results of Meta-analysis, subgroup analyses for psychological distress, `text`, `parsed/paper.md`):**
    > (g=0.665, F (2, 19) = 3.655, p = 0.045). Additionally, the effect was stronger when the
  - **Anchor (Results of Meta-analysis, subgroup analyses for psychological distress, `text`, `parsed/paper.md`):**
    > (g=0.751), than that observed for web-based platforms (g=-0.075, F (3,18) =3.261, p=0.046). As
  - **Anchor (Results of Meta-analysis, subgroup analyses for psychological distress, `text`, `parsed/paper.md`):**
    > (g=0.846) in comparison with adolescents/young adults (g=0.64, F (2, 19) =3.691, p=0.044).
  - **Anchor (Results of Meta-analysis, subgroup analyses for psychological distress, `text`, `parsed/paper.md`):**
    > clinical/subclinical population (g=1.069) compared to non-clinical population (g=0.107, F (2,19)
  - **Anchor (Results of Meta-analysis, gender meta-regression for psychological distress, `text`, `parsed/paper.md`):**
    > psychological distress (g=-0.47, F (1, 19) =0.105, p=0.749). Similarly, CA intervention effects
  - **Anchor (Results of Meta-analysis, distress heterogeneity (Fig. 3), `text`, `parsed/paper.md`):**
    > (Q = 267.98, df = 20, p = 0.00, I2=95.3%)
  - **Anchor (Results of Meta-analysis, well-being heterogeneity (Fig. 4), `text`, `parsed/paper.md`):**
    > (Q = 85.70, df = 13, p = 0.00, I2=91.3%)
  - **Anchor (Results of Meta-analysis, subgroup analyses for psychological well-being, `text`, `parsed/paper.md`):**
    > p=0.51), health status (F(2, 12)=1.624, p=0.238), the response generation approach (F(2, 12)
  - **Anchor (Meta-analysis methods, subgroup analyses, `text`, `parsed/paper.md`):**
    > mixed-effects models for the subgroup analyses, while a meta-regression approach was employed
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Affirmed after independent recomputation. A test that subgroup means differ has 1 numerator df for a two-subgroup moderator (platform: 2 for the three platforms named in the sentence - smartphone/tablet, instant messenger, web-based), yet every binary distress moderator is reported as F(2,19) and platform as F(3,18), with the same groups-count pattern for well-being, F(2,12)/F(3,11): the numerator df equals the number of subgroups. The continuous gender slope is correctly reported with 1 numerator df, F(1,19), so this is not a house convention. Recomputing p from the printed F and dfs reproduces every reported p to rounding (e.g. generative F=4.883 on (2,19): p=0.0194 vs 0.019; multimodal F=3.655: p=0.0454 vs 0.045; platform F=3.261 on (3,18): p=0.0457 vs 0.046), confirming the p-values belong to a joint test that all subgroup coefficients are zero, not that subgroups differ from each other. Independently, the multimodal difference is only |0.828-0.665|=0.163, while the fixed-effect lower bound on SE(difference) from the Fig.3 confidence intervals is 0.137 (SE text >=0.047, SE multimodal >=0.129), capping |z| at 1.19 and forcing two-sided p>=0.234, not p=0.045. Methods state only that mixed-effects models were used for subgroup analyses; Discussion/Limitations give no alternative pairwise difference test for these contrasts, and no Supplementary Table 6 or replication code is present in the workspace to rescue them. As reported, none of the five claimed distress moderations is demonstrated by the cited tests.
  - **Anchor (Results of Meta-analysis, subgroup analyses for psychological distress, `text`, `parsed/paper.md`):**
    > generative CAs (g=1.244) in contrast to retrieval-based ones (g=0.523, F(2, 19)=4.883, p=0.019),
  - **Anchor (Results of Meta-analysis, subgroup analyses for psychological distress, `text`, `parsed/paper.md`):**
    > (g=0.665, F (2, 19) = 3.655, p = 0.045). Additionally, the effect was stronger when the
  - **Anchor (Results of Meta-analysis, subgroup analyses for psychological distress, `text`, `parsed/paper.md`):**
    > (g=0.751), than that observed for web-based platforms (g=-0.075, F (3,18) =3.261, p=0.046). As
  - **Anchor (Results of Meta-analysis, subgroup analyses for psychological distress, `text`, `parsed/paper.md`):**
    > (g=0.846) in comparison with adolescents/young adults (g=0.64, F (2, 19) =3.691, p=0.044).
  - **Anchor (Results of Meta-analysis, subgroup analyses for psychological distress, `text`, `parsed/paper.md`):**
    > clinical/subclinical population (g=1.069) compared to non-clinical population (g=0.107, F (2,19)
  - **Anchor (Results of Meta-analysis, gender meta-regression for psychological distress, `text`, `parsed/paper.md`):**
    > psychological distress (g=-0.47, F (1, 19) =0.105, p=0.749). Similarly, CA intervention effects
  - **Anchor (Results of Meta-analysis, distress heterogeneity (Fig. 3), `text`, `parsed/paper.md`):**
    > (Q = 267.98, df = 20, p = 0.00, I2=95.3%)
  - **Anchor (Results of Meta-analysis, well-being heterogeneity (Fig. 4), `text`, `parsed/paper.md`):**
    > (Q = 85.70, df = 13, p = 0.00, I2=91.3%)
  - **Anchor (Results of Meta-analysis, subgroup analyses for psychological well-being, `text`, `parsed/paper.md`):**
    > p=0.51), health status (F(2, 12)=1.624, p=0.238), the response generation approach (F(2, 12)
  - **Anchor (Meta-analysis methods, subgroup analyses, `text`, `parsed/paper.md`):**
    > mixed-effects models for the subgroup analyses, while a meta-regression approach was employed

### [HIGH] Table 3 gives tiny non-randomised studies the same weight as randomised trials in the positive-theme counts (`tkt_bd737076b8d4`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 3 counts each study once, regardless of design or size, for the 10 studies with open-ended feedback. The headline positive theme, therapeutic alliance support in 8 studies, includes 4 quasi-experimental studies of only 13 to 25 people (67 people in total) and 1 randomised trial that was excluded from the pooled analysis, leaving only 3 randomised trials from the pooled analysis. The positive content theme falls from 6 studies to 2 under the same restriction, and the non-judgmental sub-theme rests only on the small quasi-experimental studies. The abstract and Discussion present the therapeutic relationship and content as main shaping factors without telling readers that these counts depend heavily on very small non-randomised studies. Communication breakdowns are more robust: they appear in all 5 pooled randomised trials among the 10.

**Evidence Anchors:**
- **Location:** Narrative synthesis of user engagement and experience (`text`)
> therapeutic relationships were frequently identified as positive experiences in eight studies, with
- **Location:** Table 3 (`table`)
> Therapeutic alliance support (n=8):
- **Location:** Table 3 (`table`)
> Content (n=6):
- **Location:** Table 1, Bassi et al. row (`table`)
> | Bassi et Quasi- Clinical 13
- **Location:** Table 1, De Nieva et al. row (`table`)
> | De Nieva Quasi- Nonclinical 25
- **Location:** Table 1, Demirci row (`table`)
> | DEMİRC Quasi- Nonclinical 16
- **Location:** Table 1, Wrightson-Hester et al. row (`table`)
> | Wrightso Quasi- Subclinical 13
- **Location:** Table 3 (`table`)
> Communication breakdowns17,20,23,26,29,32,43,49 (n=8)

**Math / Logic Trace:**

Recounted the study lists printed in Table 3 and matched each study number to its design, size and pooled-analysis status in Table 1. Therapeutic alliance support = {17,23,26,29,38,43,47,49} = 8 studies: 4 quasi-experimental {38 n=13, 43 n=25, 47 n=16, 49 n=13; 67 participants}, 1 randomised trial not in the pooled analysis {17}, and only 3 pooled randomised trials {23,26,29}. Positive content = {17,23,29,38,43,47} = 6 studies, but only {23,29} are pooled randomised trials. Non-judgmental = {47,49} = 2 quasi-experimental studies and 0 pooled randomised trials. By contrast communication breakdowns = {17,20,23,26,29,32,43,49} includes all 5 pooled randomised trials in the set {20,23,26,29,32}. Equal study-counting therefore inflates the positive themes relative to their randomised-trial support, while the main negative theme survives the restriction.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 3 counts each study once, regardless of design or size, for the 10 studies with open-ended feedback. The headline positive theme, therapeutic alliance support in 8 studies, includes 4 quasi-experimental studies of only 13 to 25 people (67 people in total) and 1 randomised trial that was excluded from the pooled analysis, leaving only 3 randomised trials from the pooled analysis. The positive content theme falls from 6 studies to 2 under the same restriction, and the non-judgmental sub-theme rests only on the small quasi-experimental studies. The abstract and Discussion present the therapeutic relationship and content as main shaping factors without telling readers that these counts depend heavily on very small non-randomised studies. Communication breakdowns are more robust: they appear in all 5 pooled randomised trials among the 10.
  - **Anchor (Narrative synthesis of user engagement and experience, `text`):**
    > therapeutic relationships were frequently identified as positive experiences in eight studies, with
  - **Anchor (Table 3, `table`):**
    > Therapeutic alliance support (n=8):
  - **Anchor (Table 3, `table`):**
    > Content (n=6):
  - **Anchor (Table 1, Bassi et al. row, `table`):**
    > | Bassi et Quasi- Clinical 13
  - **Anchor (Table 1, De Nieva et al. row, `table`):**
    > | De Nieva Quasi- Nonclinical 25
  - **Anchor (Table 1, Demirci row, `table`):**
    > | DEMİRC Quasi- Nonclinical 16
  - **Anchor (Table 1, Wrightson-Hester et al. row, `table`):**
    > | Wrightso Quasi- Subclinical 13
  - **Anchor (Table 3, `table`):**
    > Communication breakdowns17,20,23,26,29,32,43,49 (n=8)
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** I independently matched the Table 3 study lists to Table 1 design, size and meta-analysis status. Therapeutic alliance support (8 studies) consists of 4 tiny quasi-experimental studies (13, 25, 16 and 13 people; 67 total), Fulmer, a randomised trial excluded from the pooled analysis for insufficient data, and only 3 pooled randomised trials. Positive Content (6 studies) falls to 2 pooled randomised trials under the same restriction, and Non-judgmental (2 studies) falls to 0. Communication breakdowns are more robust, appearing in all 5 pooled randomised trials among the 10, as the ticket notes. Including quasi-experimental studies in the systematic review was allowed by the stated eligibility, and Table 1 labels study design, but neither the abstract, narrative synthesis, Discussion nor limitations gives a design- or size-stratified caveat for these headline counts while presenting the therapeutic relationship and content as shaping factors. The flaw is therefore the unqualified study-count presentation, not inclusion of quasi-experimental studies itself, and no defence in the text removes it.
  - **Anchor (Abstract, `text`):**
    > largely shaped by the quality of human-AI therapeutic relationships, content engagement, and
  - **Anchor (Narrative synthesis of user engagement and experience, `text`):**
    > therapeutic relationships were frequently identified as positive experiences in eight studies, with
  - **Anchor (Table 3, `table`):**
    > Therapeutic alliance support (n=8):
  - **Anchor (Table 3, `table`):**
    > Content (n=6):
  - **Anchor (Table 1, Bassi et al. row, `table`):**
    > | Bassi et Quasi- Clinical 13
  - **Anchor (Table 1, De Nieva et al. row, `table`):**
    > | De Nieva Quasi- Nonclinical 25
  - **Anchor (Table 1, Demirci row, `table`):**
    > | DEMİRC Quasi- Nonclinical 16
  - **Anchor (Table 1, Wrightson-Hester et al. row, `table`):**
    > | Wrightso Quasi- Subclinical 13
  - **Anchor (Table 3, `table`):**
    > Communication breakdowns17,20,23,26,29,32,43,49 (n=8)

### [HIGH] No agreement check is reported for the two-person coding that produced the Table 3 theme counts (`tkt_89f8846851d5`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Methods say two coders grouped the open-ended feedback into themes, and the paper then reports exact-sounding counts such as 8, 6, 5, 2 and 1 studies per theme. For study screening, by contrast, the paper reports a formal agreement statistic and explains how disagreements were resolved. No agreement statistic, consensus process, or third-person check is reported for the feedback coding itself. The limitations note depends on the reliability of the original studies, but does not address the review authors' own coding. Because 12 of the 18 counted themes rest on 2 or fewer studies and 6 rest on a single study, one coding disagreement could create or erase a small theme and shift the headline counts.

**Evidence Anchors:**
- **Location:** Methods, data extraction and narrative synthesis (`text`)
> interventions. To analyze user feedback, two coders performed an inductive thematic analysis to
- **Location:** Methods, data extraction and narrative synthesis (`text`)
> identify prevalent themes in user feedback and summarized these themes narratively.
- **Location:** Methods, search strategy and selection criteria (`text`)
> assessed using Cohen’s Kappa64, indicated near-perfect agreement for title/abstract screening (0.9)
- **Location:** Methods, search strategy and selection criteria (`text`)
> and full-text review (0.83).
- **Location:** Discussion, limitations (`text`)
> narrative synthesis of user experiences heavily depends on the interpretative reliability of the
- **Location:** Discussion, limitations (`text`)
> original studies, which may have methodological issues influencing their results. Lastly, the

**Math / Logic Trace:**

Full-text search found agreement/Kappa reporting only for title/abstract and full-text screening (0.9 and 0.83), with disagreement resolution by discussion and a third reviewer. The thematic-analysis sentence reports only that two coders performed the analysis and summarised themes narratively, with no agreement value or resolution process; the script check on the hardcoded excerpts returns True for reliability terms in the screening text and False for the thematic text. Separately, recounting Table 3 theme counts gives 18 themes/sub-themes, of which 12 have n<=2 and 6 have n=1, so the quantified theme list is highly sensitive to unreported coding agreement.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Methods say two coders grouped the open-ended feedback into themes, and the paper then reports exact-sounding counts such as 8, 6, 5, 2 and 1 studies per theme. For study screening, by contrast, the paper reports a formal agreement statistic and explains how disagreements were resolved. No agreement statistic, consensus process, or third-person check is reported for the feedback coding itself. The limitations note depends on the reliability of the original studies, but does not address the review authors' own coding. Because 12 of the 18 counted themes rest on 2 or fewer studies and 6 rest on a single study, one coding disagreement could create or erase a small theme and shift the headline counts.
  - **Anchor (Methods, data extraction and narrative synthesis, `text`):**
    > interventions. To analyze user feedback, two coders performed an inductive thematic analysis to
  - **Anchor (Methods, data extraction and narrative synthesis, `text`):**
    > identify prevalent themes in user feedback and summarized these themes narratively.
  - **Anchor (Methods, search strategy and selection criteria, `text`):**
    > assessed using Cohen’s Kappa64, indicated near-perfect agreement for title/abstract screening (0.9)
  - **Anchor (Methods, search strategy and selection criteria, `text`):**
    > and full-text review (0.83).
  - **Anchor (Discussion, limitations, `text`):**
    > narrative synthesis of user experiences heavily depends on the interpretative reliability of the
  - **Anchor (Discussion, limitations, `text`):**
    > original studies, which may have methodological issues influencing their results. Lastly, the
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** A full-text check confirms agreement reporting for screening only: Cohen's Kappa 0.9 for title/abstract screening and 0.83 for full-text review, with disagreements resolved by discussion and a third reviewer there. The thematic-analysis sentences say only that two coders performed an inductive thematic analysis and summarised themes narratively, with no agreement value, coding-consensus process or third-coder check reported for the feedback coding. The pilot-tested data-extraction form concerns that form on a subset of studies, not agreement on the emergent feedback themes, and the limitations sentence attributes interpretative reliability to the original studies rather than the review team's own coding. Recounting the Table 3 themes/sub-themes gives 18 counted items, of which 12 rest on 2 or fewer studies and 6 on a single study, so unreported coding agreement can create or erase small themes and shift headline counts. No footnote, appendix or table in the workspace supplies the missing check.
  - **Anchor (Methods, data extraction and narrative synthesis, `text`):**
    > interventions. To analyze user feedback, two coders performed an inductive thematic analysis to
  - **Anchor (Methods, data extraction and narrative synthesis, `text`):**
    > identify prevalent themes in user feedback and summarized these themes narratively.
  - **Anchor (Methods, search strategy and selection criteria, `text`):**
    > assessed using Cohen’s Kappa64, indicated near-perfect agreement for title/abstract screening (0.9)
  - **Anchor (Methods, search strategy and selection criteria, `text`):**
    > and full-text review (0.83).
  - **Anchor (Methods, data management and extraction, `text`):**
    > We developed a comprehensive data extraction form and pilot-tested it on a subset of included
  - **Anchor (Discussion, limitations, `text`):**
    > narrative synthesis of user experiences heavily depends on the interpretative reliability of the
  - **Anchor (Discussion, limitations, `text`):**
    > original studies, which may have methodological issues influencing their results. Lastly, the

### [HIGH] The Discussion generalises positive feedback from 10 reporting studies to most studies in the review (`tkt_7d7d0047a65c`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Open-ended feedback is documented for only 10 of the 35 studies, covering 870 of the stated 17,123 participants. Positive themes in Table 3 are documented in 8 studies, which is 22.9% of all reviewed studies and exactly half of the 16 studies that reported any user-experience measure. Twenty-five studies contributed no open-ended feedback to this synthesis and 19 reported no user-experience measure at all, so their absence cannot be read as positive feedback. Against those denominators, the Discussion claim that most studies in the review reported positive feedback, and the unqualified statements that the agents were generally well received and that these factors were key determinants, extend well beyond the feedback actually synthesised.

**Evidence Anchors:**
- **Location:** Narrative synthesis of user engagement and experience (`text`)
> (n=3), and likeability (n=1). A total of 10 studies 17,20,23,26,29,32,38,43,47,49 documented open-ended
- **Location:** Narrative synthesis of user engagement and experience (`text`)
> (n=11), as well as the usage of specific modules or features (n=5). User experiences with AIbased CAs were reported in 16 studies, primarily focusing on satisfaction (n=8), acceptability
- **Location:** Discussion, user evaluation paragraph (`text`)
> In terms of user evaluation, most studies included in our review reported positive
- **Location:** Results of systematic review (`text`)
> design, and 16 were randomized trials. The studies involved 17,123 participants from 15
- **Location:** Abstract (`text`)
> well-being (Hedge’s g 0.32 [95% CI -0.13 - 0.78]). User experience with AI-based CAs was

**Math / Logic Trace:**

Using the paper's own denominators: 10/35 = 28.6% of studies report open-ended feedback; Table 1 sizes for those 10 studies sum to 74+181+70+148+83+247+13+25+16+13 = 870, which is 870/17123 = 5.1% of stated participants. The union of studies with any positive Table 3 theme is {17,23,26,29,38,43,47,49} = 8 studies, i.e. 8/35 = 22.9% of the review and 8/16 = 50.0% of studies reporting any user-experience measure, not a majority of the 35. Hence 'most studies included in our review' is not substantiated by the counts presented for the qualitative synthesis.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Open-ended feedback is documented for only 10 of the 35 studies, covering 870 of the stated 17,123 participants. Positive themes in Table 3 are documented in 8 studies, which is 22.9% of all reviewed studies and exactly half of the 16 studies that reported any user-experience measure. Twenty-five studies contributed no open-ended feedback to this synthesis and 19 reported no user-experience measure at all, so their absence cannot be read as positive feedback. Against those denominators, the Discussion claim that most studies in the review reported positive feedback, and the unqualified statements that the agents were generally well received and that these factors were key determinants, extend well beyond the feedback actually synthesised.
  - **Anchor (Narrative synthesis of user engagement and experience, `text`):**
    > (n=3), and likeability (n=1). A total of 10 studies 17,20,23,26,29,32,38,43,47,49 documented open-ended
  - **Anchor (Narrative synthesis of user engagement and experience, `text`):**
    > (n=11), as well as the usage of specific modules or features (n=5). User experiences with AIbased CAs were reported in 16 studies, primarily focusing on satisfaction (n=8), acceptability
  - **Anchor (Discussion, user evaluation paragraph, `text`):**
    > In terms of user evaluation, most studies included in our review reported positive
  - **Anchor (Results of systematic review, `text`):**
    > design, and 16 were randomized trials. The studies involved 17,123 participants from 15
  - **Anchor (Abstract, `text`):**
    > well-being (Hedge’s g 0.32 [95% CI -0.13 - 0.78]). User experience with AI-based CAs was
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** The paper's own denominators defeat the literal Discussion claim. The review includes 35 studies and 17,123 participants; user experiences were reported in only 16 studies and open-ended feedback in only 10 studies, whose Table 1 sizes sum to 870 participants (5.1% of the stated total). The union of studies with any positive Table 3 theme is 8 studies: 22.9% of all 35 and 50.0% of the 16 reporting any user-experience measure, not a majority of the review. Even if all 16 user-experience studies were counted as positive, whose direction the paper does not tabulate, 16 of 35 would still not be most included studies. The later note that no included study empirically examined mediating or moderating effects does not cure the 'most studies included in our review reported positive feedback' wording or the unqualified 'generally well-received' summary. No footnote or table defence was found.
  - **Anchor (Narrative synthesis of user engagement and experience, `text`):**
    > (n=3), and likeability (n=1). A total of 10 studies 17,20,23,26,29,32,38,43,47,49 documented open-ended
  - **Anchor (Narrative synthesis of user engagement and experience, `text`):**
    > (n=11), as well as the usage of specific modules or features (n=5). User experiences with AIbased CAs were reported in 16 studies, primarily focusing on satisfaction (n=8), acceptability
  - **Anchor (Discussion, user evaluation paragraph, `text`):**
    > In terms of user evaluation, most studies included in our review reported positive
  - **Anchor (Discussion, opening paragraph, `text`):**
    > were generally well-received by the users; key determinants shaping user experiences included
  - **Anchor (Results of systematic review, `text`):**
    > design, and 16 were randomized trials. The studies involved 17,123 participants from 15

### [HIGH] Fourteen moderator tests are reported without any multiplicity adjustment (`tkt_fc6961a7a9e3`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `multiple_comparisons`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The authors tested seven possible moderators for distress and seven more for well-being, then highlighted every distress result below p=0.05 as a real pattern in the abstract and discussion. With that many tests, several small p-values are expected by chance alone, and no adjustment for repeated testing is reported anywhere in the paper. Applying standard Holm or Bonferroni adjustment to the reported p-values leaves at most the health-status result within the distress family, and nothing at all when both outcomes are counted together. The three borderline results at p=0.044 to 0.046 therefore cannot be presented as established findings.

**Evidence Anchors:**
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> These effects were more pronounced in CAs that are multimodal, generative AI-based, integrated
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> with mobile/instant messaging apps, and targeting clinical/subclinical and elderly populations.
- **Location:** Meta-analysis methods (`text`, file `parsed/paper.md`)
> To investigate potential sources of heterogeneity, we conducted a series of subgroup
- **Location:** Meta-analysis methods (`text`, file `parsed/paper.md`)
> analyses on the two primary psychological outcomes. In accordance with previous research, we
- **Location:** Results of Meta-analysis, subgroup analyses for psychological distress (`text`, file `parsed/paper.md`)
> (g=0.665, F (2, 19) = 3.655, p = 0.045). Additionally, the effect was stronger when the
- **Location:** Results of Meta-analysis, subgroup analyses for psychological distress (`text`, file `parsed/paper.md`)
> (g=0.751), than that observed for web-based platforms (g=-0.075, F (3,18) =3.261, p=0.046). As
- **Location:** Results of Meta-analysis, subgroup analyses for psychological distress (`text`, file `parsed/paper.md`)
> (g=0.846) in comparison with adolescents/young adults (g=0.64, F (2, 19) =3.691, p=0.044).
- **Location:** Results of Meta-analysis, subgroup analyses for psychological well-being (`text`, file `parsed/paper.md`)
> =1.253, p=0.32), interaction mode (F(2, 12) = 1.338, p = 0.299) and delivery platform (F(3,

**Math / Logic Trace:**

Seven moderators (gender, age, health status, generation approach, interaction mode, platform, control type) were each tested for two outcomes = 14 tests, with no adjustment mentioned in the Methods (script lists all 14 reported p-values). Taking the reported p-values at face value: within the 7-test distress family the Holm-adjusted p-values are health 0.005->0.035 (survives), generative 0.019->0.114, age 0.044->0.220, interaction 0.045->0.220, platform 0.046->0.220; across all 14 tests the smallest Holm-adjusted p is 0.070, so nothing survives. Under a global null, the chance of at least one p<0.05 among 14 tests is 51%. The three borderline distress results (p=0.044, 0.045, 0.046) are exactly the cluster flagged by the deterministic p-density check (3 of 5 p-values in [0.001,0.050] fall in [0.040,0.050]). The Abstract and Discussion nevertheless present five distress moderators as established 'more pronounced' effects with no exploratory or multiplicity caveat.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The authors tested seven possible moderators for distress and seven more for well-being, then highlighted every distress result below p=0.05 as a real pattern in the abstract and discussion. With that many tests, several small p-values are expected by chance alone, and no adjustment for repeated testing is reported anywhere in the paper. Applying standard Holm or Bonferroni adjustment to the reported p-values leaves at most the health-status result within the distress family, and nothing at all when both outcomes are counted together. The three borderline results at p=0.044 to 0.046 therefore cannot be presented as established findings.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > These effects were more pronounced in CAs that are multimodal, generative AI-based, integrated
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > with mobile/instant messaging apps, and targeting clinical/subclinical and elderly populations.
  - **Anchor (Meta-analysis methods, `text`, `parsed/paper.md`):**
    > To investigate potential sources of heterogeneity, we conducted a series of subgroup
  - **Anchor (Meta-analysis methods, `text`, `parsed/paper.md`):**
    > analyses on the two primary psychological outcomes. In accordance with previous research, we
  - **Anchor (Results of Meta-analysis, subgroup analyses for psychological distress, `text`, `parsed/paper.md`):**
    > (g=0.665, F (2, 19) = 3.655, p = 0.045). Additionally, the effect was stronger when the
  - **Anchor (Results of Meta-analysis, subgroup analyses for psychological distress, `text`, `parsed/paper.md`):**
    > (g=0.751), than that observed for web-based platforms (g=-0.075, F (3,18) =3.261, p=0.046). As
  - **Anchor (Results of Meta-analysis, subgroup analyses for psychological distress, `text`, `parsed/paper.md`):**
    > (g=0.846) in comparison with adolescents/young adults (g=0.64, F (2, 19) =3.691, p=0.044).
  - **Anchor (Results of Meta-analysis, subgroup analyses for psychological well-being, `text`, `parsed/paper.md`):**
    > =1.253, p=0.32), interaction mode (F(2, 12) = 1.338, p = 0.299) and delivery platform (F(3,
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Affirmed. Seven moderators (generation approach, interaction mode, delivery platform, age, health status, gender, control type) were each tested for psychological distress and for psychological well-being - 14 tests in total - and a full-text search of Methods, Results, Discussion and Limitations finds no Bonferroni, Holm, false-discovery or other multiplicity adjustment and no exploratory caveat for these claims. Taking the reported p-values at face value (the ticket's stated basis; they are in fact wrong-test values per tkt_6ea27cb02217, which only weakens the claims further): within the 7-test distress family Holm gives health 0.005->0.035 (survives), generative 0.019->0.114, and age/interaction/platform 0.044/0.045/0.046->0.220 (do not survive); across all 14 tests the smallest Holm-adjusted p is 0.070, so nothing survives, and 1-0.95^14=0.512 is the chance of at least one p<0.05 under a global null. The Abstract nevertheless presents the multimodal, generative, mobile/instant-messaging and clinical/elderly patterns as established 'more pronounced' effects. Prior research motivating the candidate moderators does not remove repeated-testing inflation for definitive presentation, so the three borderline p=0.044-0.046 results (and generative p=0.019) cannot be presented as established findings.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > These effects were more pronounced in CAs that are multimodal, generative AI-based, integrated
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > with mobile/instant messaging apps, and targeting clinical/subclinical and elderly populations.
  - **Anchor (Meta-analysis methods, `text`, `parsed/paper.md`):**
    > To investigate potential sources of heterogeneity, we conducted a series of subgroup
  - **Anchor (Meta-analysis methods, `text`, `parsed/paper.md`):**
    > analyses on the two primary psychological outcomes. In accordance with previous research, we
  - **Anchor (Results of Meta-analysis, subgroup analyses for psychological distress, `text`, `parsed/paper.md`):**
    > (g=0.665, F (2, 19) = 3.655, p = 0.045). Additionally, the effect was stronger when the
  - **Anchor (Results of Meta-analysis, subgroup analyses for psychological distress, `text`, `parsed/paper.md`):**
    > (g=0.751), than that observed for web-based platforms (g=-0.075, F (3,18) =3.261, p=0.046). As
  - **Anchor (Results of Meta-analysis, subgroup analyses for psychological distress, `text`, `parsed/paper.md`):**
    > (g=0.846) in comparison with adolescents/young adults (g=0.64, F (2, 19) =3.691, p=0.044).
  - **Anchor (Results of Meta-analysis, subgroup analyses for psychological well-being, `text`, `parsed/paper.md`):**
    > =1.253, p=0.32), interaction mode (F(2, 12) = 1.338, p = 0.299) and delivery platform (F(3,

### [MEDIUM] Headline distress subgroup comparisons rest on two or three trials, fewer than the Table 4 counts suggest (`tkt_a62fb594ca26`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 4 counts subgroups across all 15 trials, but the distress results come from only 13 trials. Recounting those 13 trials shows the generative and multimodal/voice comparisons each rest on just 3 trials, the web-based platform comparison on 2 trials, and there is no robot trial in the distress analysis at all. Against a background of 95% heterogeneity, means based on two or three trials swing easily, yet the abstract presents these subgroup patterns as firm conclusions. The paper only acknowledges the small generative sample when discussing individual AI models, not for its headline subgroup claims.

**Evidence Anchors:**
- **Location:** Results of Meta-analysis (`text`, file `parsed/paper.md`)
> A total of 15 studies, involving 1744 participants, were eligible for inclusion in our meta-analysis. Among these, 13 trials examined indicators of psychological distress (Fig. 3), and eight
- **Location:** Table 4, response generation approach subgroups (`text`, file `parsed/paper.md`)
> Generative (n=4)
- **Location:** Table 4, interaction mode subgroups (`text`, file `parsed/paper.md`)
> Multimodal/voicebased (n=5)
- **Location:** Table 4, delivery platform subgroups (`text`, file `parsed/paper.md`)
> platform (n=2)
- **Location:** Table 4, delivery platform subgroups (`text`, file `parsed/paper.md`)
> Robot (n=1)
- **Location:** Results of Meta-analysis, heterogeneity (`text`, file `parsed/paper.md`)
> p<0.001, I2=95.3%) and psychological well-being (Q=85.7, p<0.001, I2=91.3%). Egger’s
- **Location:** Discussion, limitations (`text`, file `parsed/paper.md`)
> were unable to examine the effect of specific AI models on outcomes due to the limited sample

**Math / Logic Trace:**

Table 4 subgroup counts cover all 15 meta-analysis RCTs, but the distress analyses cover only the 13 trials in Fig. 3 (script recounts them with their Table 1 classifications). The two RCTs absent from distress are the generative/multimodal desktop trial and the voice/robot trial in the well-being figure, so in the distress analyses generative rests on 3 trials (not 4), multimodal/voice on 3 trials (not 5), the web-based platform on 2 trials (Bird, Bennion; not a robust subgroup), and robot on 0 trials. With overall distress heterogeneity I2=95.3%, subgroup means estimated from 2-3 trials are highly unstable, yet the Abstract and Discussion state the pronounced-effect conclusions ('more pronounced in multimodal, generative... targeting clinical/subclinical and elderly populations') without conveying how few distress trials sit behind the generative, multimodal and web-based comparisons. The Discussion acknowledges the limited generative sample only for model-specific effects, not for the headline subgroup claims.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 4 counts subgroups across all 15 trials, but the distress results come from only 13 trials. Recounting those 13 trials shows the generative and multimodal/voice comparisons each rest on just 3 trials, the web-based platform comparison on 2 trials, and there is no robot trial in the distress analysis at all. Against a background of 95% heterogeneity, means based on two or three trials swing easily, yet the abstract presents these subgroup patterns as firm conclusions. The paper only acknowledges the small generative sample when discussing individual AI models, not for its headline subgroup claims.
  - **Anchor (Results of Meta-analysis, `text`, `parsed/paper.md`):**
    > A total of 15 studies, involving 1744 participants, were eligible for inclusion in our meta-analysis. Among these, 13 trials examined indicators of psychological distress (Fig. 3), and eight
  - **Anchor (Table 4, response generation approach subgroups, `text`, `parsed/paper.md`):**
    > Generative (n=4)
  - **Anchor (Table 4, interaction mode subgroups, `text`, `parsed/paper.md`):**
    > Multimodal/voicebased (n=5)
  - **Anchor (Table 4, delivery platform subgroups, `text`, `parsed/paper.md`):**
    > platform (n=2)
  - **Anchor (Table 4, delivery platform subgroups, `text`, `parsed/paper.md`):**
    > Robot (n=1)
  - **Anchor (Results of Meta-analysis, heterogeneity, `text`, `parsed/paper.md`):**
    > p<0.001, I2=95.3%) and psychological well-being (Q=85.7, p<0.001, I2=91.3%). Egger’s
  - **Anchor (Discussion, limitations, `text`, `parsed/paper.md`):**
    > were unable to examine the effect of specific AI models on outcomes due to the limited sample
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Affirmed by independently recounting the 13 distress trials listed in Fig.3 against their Table 1 classifications. Generative distress trials are Sabour, He and Romanovsky only (3, not Table 4's n=4 across all 15 RCTs; the fourth generative trial, Drouin, appears only in the well-being Fig.4). Multimodal/voice distress trials are Liu, He and Ogawa only (3, not Table 4's n=5; Drouin and Papadopoulos appear only in Fig.4). Web-based distress trials are Bird and Bennion (2, matching Table 4), and there is no robot trial in the distress analysis (Table 4 lists robot n=1 across all 15). Against distress heterogeneity I2=95.3%, subgroup means resting on 2-3 trials are highly unstable, yet the Abstract and Discussion present these patterns firmly. The paper's only small-sample acknowledgement concerns examining effects of specific AI models, not its headline generative/multimodal/platform subgroup claims, and its generic heterogeneity caveat does not disclose the 2-3 trial basis. The web count itself matches Table 4; the flaw is the tiny, unstable distress subgroups and the non-distress-specific Table 4 counts for generative, multimodal and robot.
  - **Anchor (Results of Meta-analysis, `text`, `parsed/paper.md`):**
    > A total of 15 studies, involving 1744 participants, were eligible for inclusion in our meta-analysis. Among these, 13 trials examined indicators of psychological distress (Fig. 3), and eight
  - **Anchor (Table 4, response generation approach subgroups, `text`, `parsed/paper.md`):**
    > Generative (n=4)
  - **Anchor (Table 4, interaction mode subgroups, `text`, `parsed/paper.md`):**
    > Multimodal/voicebased (n=5)
  - **Anchor (Table 4, delivery platform subgroups, `text`, `parsed/paper.md`):**
    > platform (n=2)
  - **Anchor (Table 4, delivery platform subgroups, `text`, `parsed/paper.md`):**
    > Robot (n=1)
  - **Anchor (Results of Meta-analysis, heterogeneity, `text`, `parsed/paper.md`):**
    > p<0.001, I2=95.3%) and psychological well-being (Q=85.7, p<0.001, I2=91.3%). Egger’s
  - **Anchor (Discussion, limitations, `text`, `parsed/paper.md`):**
    > were unable to examine the effect of specific AI models on outcomes due to the limited sample
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > These effects were more pronounced in CAs that are multimodal, generative AI-based, integrated


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (4)

### [HIGH] GRADE rating for psychological distress is inconsistent with the two stated downgrades (`tkt_861d88a65f75`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Readers are told that certainty for psychological distress is moderate, based on substantial heterogeneity and a wide confidence interval. Those are two separate reasons to lower certainty, which from high-certainty randomised-trial evidence would give low certainty — the rating the authors themselves give to psychological well-being, which has the same two problems. Supplementary Table 5 likewise flags both a wide interval and substantial heterogeneity for distress while still showing a moderate rating. The pooled effect estimate is unchanged, but its certainty is overstated by one level.

**Evidence Anchors:**
- **Location:** Results of Meta-analysis (`text`, file `parsed/paper.md`)
> of evidence as moderate. This decision was driven by the substantial heterogeneity observed
- **Location:** Results of Meta-analysis (`text`, file `parsed/paper.md`)
> across the studies and the wide confidence interval of the effect estimate, which cast doubts on
- **Location:** Meta-analysis methods (GRADE) (`text`, file `parsed/paper.md`)
> downgraded if any of these are not adequately met. Specifically, the five considerations focus on
- **Location:** Results of Meta-analysis (`text`, file `parsed/paper.md`)
> enhancing psychological well-being was rated as low (see Supplementary Table 5 for the

**Math / Logic Trace:**

Randomised-trial evidence starts at High. Moderate is exactly one level below High, i.e. one serious domain downgrade. The authors state the distress decision was driven by (i) substantial heterogeneity (inconsistency; I2=95.3%) and (ii) the wide confidence interval (imprecision; 0.18 to 1.22, width 1.04) — two distinct GRADE domains, each described in the Methods as a reason the quality 'may be downgraded'. Two downgrades give Low, not Moderate. The authors' own well-being rating confirms the arithmetic: well-being has the same two problems (I2=91.3%; 95% CI -0.13 to 0.78) and is rated Low. Supplementary Table 5 attaches both footnotes (wide 95% CI; substantial heterogeneity) to the distress Moderate rating, corroborating that two downgrades were recorded but the grade was only lowered once.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Readers are told that certainty for psychological distress is moderate, based on substantial heterogeneity and a wide confidence interval. Those are two separate reasons to lower certainty, which from high-certainty randomised-trial evidence would give low certainty — the rating the authors themselves give to psychological well-being, which has the same two problems. Supplementary Table 5 likewise flags both a wide interval and substantial heterogeneity for distress while still showing a moderate rating. The pooled effect estimate is unchanged, but its certainty is overstated by one level.
  - **Anchor (Results of Meta-analysis, `text`, `parsed/paper.md`):**
    > of evidence as moderate. This decision was driven by the substantial heterogeneity observed
  - **Anchor (Results of Meta-analysis, `text`, `parsed/paper.md`):**
    > across the studies and the wide confidence interval of the effect estimate, which cast doubts on
  - **Anchor (Meta-analysis methods (GRADE), `text`, `parsed/paper.md`):**
    > downgraded if any of these are not adequately met. Specifically, the five considerations focus on
  - **Anchor (Results of Meta-analysis, `text`, `parsed/paper.md`):**
    > enhancing psychological well-being was rated as low (see Supplementary Table 5 for the

### [MEDIUM] Well-being average collapses to zero without one trial; insufficient-power explanation omits this (`tkt_05aba151d802`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper reports a non-significant well-being average of 0.32 and suggests this may reflect too few trials to detect an effect. Re-fitting the Fig. 4 model shows the positive average depends on one trial: Romanovskyi et al. contributes the two largest well-being effects (0.80 and 2.28), and removing that study (82 participants) drops the pooled estimate to about 0.01, with a narrow interval around zero — the same leave-one-out value reported in Supplementary Table 3 but not mentioned in the main text. The other seven trials therefore pool to essentially no effect, rather than to a moderate effect that was merely underpowered. The 'not significant' verdict itself is unchanged, but the suggestion of a possible moderate benefit awaiting more power is not supported.

**Evidence Anchors:**
- **Location:** Results of Meta-analysis (`text`, file `parsed/paper.md`)
> (g=0.32; 95% CI -0.13-0.78), perhaps because of insufficient power. Only eight trials
- **Location:** Fig. 4 (Romanovskyi et al. effect) (`text`, file `parsed/paper.md`)
> 2.28 [ 1.72, 2.84]
- **Location:** Fig. 4 (Romanovskyi et al. effect) (`text`, file `parsed/paper.md`)
> 0.80 [ 0.35, 1.25]
- **Location:** Meta-analysis methods (`text`, file `parsed/paper.md`)
> to identify influential studies and assess the robustness of

**Math / Logic Trace:**

Refitting the stated three-level REML model (effects nested in studies, standard errors from the Fig. 4 intervals) reproduces the full well-being pooled estimate (g=0.323, SE=0.211), matching Supplementary Table 3. Removing Romanovskyi et al.'s two effects (0.80 and 2.28) gives g=0.008, SE=0.051, 95% CI about -0.10 to 0.12 (Supplementary Table 3 reports 0.008, SE 0.051, CI -0.103 to 0.120, p=0.871). The change (-0.315) is about 97% of the full estimate: a single 82-participant trial accounts for essentially the whole positive point estimate, and the remaining seven trials pool to a precise near-zero. An 'insufficient power' account presupposes a moderate underlying effect obscured by noise; the leave-one-out result instead shows the moderate point estimate itself is single-study dependent.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper reports a non-significant well-being average of 0.32 and suggests this may reflect too few trials to detect an effect. Re-fitting the Fig. 4 model shows the positive average depends on one trial: Romanovskyi et al. contributes the two largest well-being effects (0.80 and 2.28), and removing that study (82 participants) drops the pooled estimate to about 0.01, with a narrow interval around zero — the same leave-one-out value reported in Supplementary Table 3 but not mentioned in the main text. The other seven trials therefore pool to essentially no effect, rather than to a moderate effect that was merely underpowered. The 'not significant' verdict itself is unchanged, but the suggestion of a possible moderate benefit awaiting more power is not supported.
  - **Anchor (Results of Meta-analysis, `text`, `parsed/paper.md`):**
    > (g=0.32; 95% CI -0.13-0.78), perhaps because of insufficient power. Only eight trials
  - **Anchor (Fig. 4 (Romanovskyi et al. effect), `text`, `parsed/paper.md`):**
    > 2.28 [ 1.72, 2.84]
  - **Anchor (Fig. 4 (Romanovskyi et al. effect), `text`, `parsed/paper.md`):**
    > 0.80 [ 0.35, 1.25]
  - **Anchor (Meta-analysis methods, `text`, `parsed/paper.md`):**
    > to identify influential studies and assess the robustness of

### [LOW] Printed weights in Fig. 3 and Fig. 4 cannot reproduce the pooled estimates (`tkt_07d22c218652`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Fig. 3 the printed percentages weight the effects to an average of 0.54, not the pooled 0.70 shown; in Fig. 4 they average to 0.24, not 0.32. The percentages mainly reflect how many effects a study contributed: in Fig. 3 single-effect studies get roughly 2.3-2.9% each (including Terblanche et al., whose interval is among the narrowest), two-effect studies get about 5-6% each, and Bird et al.'s three effects get 7.38% each (22% in total), even though their precisions are similar. Re-fitting the stated three-level model from the same printed effects does reproduce 0.70 and 0.32, so the pooled estimates stand, but the displayed weights misstate each study's influence.

**Evidence Anchors:**
- **Location:** Fig. 3 (Bird et al. row) (`text`, file `parsed/paper.md`)
> 7.38% −0.15 [−0.46, 0.16]
- **Location:** Fig. 3 (Terblanche et al. row) (`text`, file `parsed/paper.md`)
> 0.11 [−0.16, 0.38]
- **Location:** Fig. 3 (pooled effect) (`text`, file `parsed/paper.md`)
> 0.70 [ 0.18, 1.22]
- **Location:** Fig. 4 (pooled effect) (`text`, file `parsed/paper.md`)
> 0.32 [−0.13, 0.78]

**Math / Logic Trace:**

The printed weights sum to 99.99% (Fig. 3) and 99.98% (Fig. 4), so they are meant to be read as percentage weights. Their weighted means are sum(w_i*g_i)/sum(w_i) = 0.538 for Fig. 3 (pooled diamond 0.70; difference -0.162) and 0.244 for Fig. 4 (diamond 0.32; difference -0.076). Mean printed weight in Fig. 3 rises systematically with the number of effects per study (1 effect: 2.74%; 2 effects: 5.12%; 3 effects: 7.38%). Terblanche et al. (SE 0.138 from its interval, one effect) is assigned 2.91%, while each Bird et al. effect (SE about 0.16) is assigned 7.38%. Under inverse-variance weighting — marginal or generalised-least-squares — per-effect weights for equally precise effects cannot differ 2.5-fold purely because a study contributed more effects (GLS would if anything down-weight each effect of a multi-effect study). A three-level REML refit from the same effects reproduces the pooled 0.70/0.32, isolating the error to the displayed weights.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Fig. 3 the printed percentages weight the effects to an average of 0.54, not the pooled 0.70 shown; in Fig. 4 they average to 0.24, not 0.32. The percentages mainly reflect how many effects a study contributed: in Fig. 3 single-effect studies get roughly 2.3-2.9% each (including Terblanche et al., whose interval is among the narrowest), two-effect studies get about 5-6% each, and Bird et al.'s three effects get 7.38% each (22% in total), even though their precisions are similar. Re-fitting the stated three-level model from the same printed effects does reproduce 0.70 and 0.32, so the pooled estimates stand, but the displayed weights misstate each study's influence.
  - **Anchor (Fig. 3 (Bird et al. row), `text`, `parsed/paper.md`):**
    > 7.38% −0.15 [−0.46, 0.16]
  - **Anchor (Fig. 3 (Terblanche et al. row), `text`, `parsed/paper.md`):**
    > 0.11 [−0.16, 0.38]
  - **Anchor (Fig. 3 (pooled effect), `text`, `parsed/paper.md`):**
    > 0.70 [ 0.18, 1.22]
  - **Anchor (Fig. 4 (pooled effect), `text`, `parsed/paper.md`):**
    > 0.32 [−0.13, 0.78]

### [LOW] Egger publication-bias reassurance rests on a test with about two degrees of freedom (`tkt_eebd9b1d2408`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The main text says Egger's test suggested no clear publication bias. Supplementary Table 4 shows that test had only 2.76 residual degrees of freedom for distress and 1.98 for well-being, based on 13 and 8 studies with heterogeneity above 90%. A test with effectively two degrees of freedom cannot meaningfully rule out bias, and the well-being pool is below the usual minimum of ten studies for this kind of test. The justified conclusion is that publication bias could not be assessed reliably here, rather than that it was absent; this does not change the pooled estimates themselves.

**Evidence Anchors:**
- **Location:** Results of Meta-analysis (`text`, file `parsed/paper.md`)
> regression test suggested no clear publication bias (Supplementary Table 4). While AI-based
- **Location:** Results of Meta-analysis (`text`, file `parsed/paper.md`)
> Analyses revealed significant heterogeneity for both psychological distress (Q=267.98,
- **Location:** Results of Meta-analysis (`text`, file `parsed/paper.md`)
> psychological well-being (Q=85.7, p<0.001, I2=91.3%)

**Math / Logic Trace:**

Supplementary Table 4 reports, for distress, intercept 12.011 with SE 8.878 (t=1.353) on 2.76 df, p=0.276; and for well-being, intercept 5.102 with SE 3.651 (t=1.398) on 1.98 df, p=0.298. With about 2 df the 5% critical t-value is 3.34 (distress) and 4.34 (well-being) instead of 1.96, so the intercept would have to exceed roughly three-and-a-half to four-and-a-half standard errors before the test could reject — it had almost no ability to detect even large funnel asymmetry. The well-being analysis also has only 8 studies, below the conventional minimum of 10 for funnel-asymmetry tests, and both pools have I2 above 90% (95.3% and 91.3%), which further undermines the classic Egger regression. A non-significant result from such a test is uninformative, not evidence of no clear bias.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The main text says Egger's test suggested no clear publication bias. Supplementary Table 4 shows that test had only 2.76 residual degrees of freedom for distress and 1.98 for well-being, based on 13 and 8 studies with heterogeneity above 90%. A test with effectively two degrees of freedom cannot meaningfully rule out bias, and the well-being pool is below the usual minimum of ten studies for this kind of test. The justified conclusion is that publication bias could not be assessed reliably here, rather than that it was absent; this does not change the pooled estimates themselves.
  - **Anchor (Results of Meta-analysis, `text`, `parsed/paper.md`):**
    > regression test suggested no clear publication bias (Supplementary Table 4). While AI-based
  - **Anchor (Results of Meta-analysis, `text`, `parsed/paper.md`):**
    > Analyses revealed significant heterogeneity for both psychological distress (Q=267.98,
  - **Anchor (Results of Meta-analysis, `text`, `parsed/paper.md`):**
    > psychological well-being (Q=85.7, p<0.001, I2=91.3%)


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
