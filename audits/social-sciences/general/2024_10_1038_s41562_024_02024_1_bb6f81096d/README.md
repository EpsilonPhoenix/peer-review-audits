# Audit Report: When combinations of humans and AI are useful: A systematic review and meta-analysis

## Executive Summary

- **Paper ID:** `10_1038_s41562_024_02024_1_bb6f81096d`
- **Status:** `in_review`
- **Authors:** Michelle Vaccaro, Abdullah Almaatouq, Thomas W. Malone
- **Year:** 2024
- **Venue:** Nature Human Behaviour
- **Discipline:** Social Sciences
- **DOI:** `10.1038/s41562-024-02024-1`
- **PMCID:** `PMC11659167`
- **arXiv ID:** `2405.06087`
- **Paper Type:** `meta_analysis`
- **Identification Strategy:** Three-level random-effects meta-analysis of Hedges g with robust variance estimation and Knapp-Hartung adjustment; separate moderator meta-regressions for task, data type, relative human/AI performance, AI type, and other study features
- **Generated At:** 2026-12-17 23:25:36 UTC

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
| Withdrawn (`WITHDRAWN`) | 1 |
| In Progress | 1 |
| Total Tickets | 7 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Results, section 2.1 Overall Levels of Human-AI Synergy] (Tables: Figure 1): On average, combined human-AI systems perform significantly worse than the better of human-alone or AI-alone (lack of strong synergy).
  > overall pooled effect was negative (g = −0.23, p = 0.0047, 95% confidence interval (CI) −0.39 to
- **`C2`** [Results, section 2.1 Overall Levels of Human-AI Synergy] (Tables: Figure 1): On average, combined human-AI systems perform significantly better than humans alone (weak synergy).
  > was positive (g = 0.64, p < 0.0001, 95% CI 0.53 to 0.74) and medium to large in size [21]. Figure 1
- **`C3`** [Results, section 2.2 Heterogeneity of Human-AI Synergy] (Tables: Figure 2, Table S3): Task type moderates strong synergy: decision tasks show significant losses, whereas creation tasks show a positive but non-significant average effect, and the decision-versus-creation difference is significant.
  > First, we found that the type of task significantly moderated strong human-AI synergy (p = 0.0061).
- **`C4`** [Results, section 2.2 Heterogeneity of Human-AI Synergy] (Tables: Figure 2, Table S3): Relative human versus AI performance moderates synergy: when humans alone outperform AI alone, human-AI systems show strong synergy gains; when AI alone outperforms humans alone, human-AI systems show losses relative to AI alone.
  > types of human-AI synergy (p < 0.0001). As shown in Figure 2, when the human alone outperformed
- **`C5`** [Results, section 2.2 Heterogeneity of Human-AI Synergy; supplementary Table S4] (Tables: Table S4, table_3): Effect sizes are highly heterogeneous for both strong and weak synergy, so pooled averages mask large between-experiment variation.
  > synergy (I2 = 97.7%) and weak synergy (I2 = 93.8%) (see table Table S4 for more details). Our

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_a984e88dbdcd` | `sample_drift` | `HIGH` | sec:results | max_N=4886 | min_analysis_N=34 (-4852, -99.3%) | Unexplained sample size drop from 4886 (sec:methods_2) to 34 (sec:results): drop of 4852 observations (99.3%) with no nearby exclusion/attrition explanation. (`n = 4,886 (sec:methods_2) -> n = 34 (sec:results)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 5)

### [HIGH] PRISMA flow in Figure S1 does not reconcile from identified records to screened records (`tkt_399457e030de`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `sample_size_drift`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Figure S1 lists more records at the identification stage than the screening counts allow. In the databases arm, 1,369 + 497 + 50 identified records minus 24 duplicates and 1 ineligible record leaves 1,891, not the reported 1,903 screened. In the other-methods arm, 4,886 + 597 + 76 + 43 + 18 identified records minus 1,663 duplicates leaves 3,957, not the reported 3,223 screened, a gap of 734 records. Later stages do reconcile to 74 included papers (35 from databases and 39 from other methods), so the included total may be right, but a reader cannot reproduce the route to it from the flow chart as printed.

**Evidence Anchors:**
- **Location:** Results, opening paragraph (`text`)
> Our initial literature search yielded 5126 papers, and, per the review process described in the
- **Location:** Figure S1, databases and registers arm (`text`)
> Web of Science (n = 1,369)
- **Location:** Figure S1, databases and registers arm (`text`)
> ACM Digital Library (n = 497)
- **Location:** Figure S1, databases and registers arm (`text`)
> AIS Electronic Library (n =
- **Location:** Figure S1, databases and registers arm (`text`)
> 50)
- **Location:** Figure S1, databases and registers arm, removals before screening (`text`)
> automation tools (n = 24)
- **Location:** Figure S1, databases and registers arm, removals before screening (`text`)
> by automation tools (n = 1)*
- **Location:** Figure S1, databases and registers arm, papers screened (`text`)
> (n = 1903)
- **Location:** Figure S1, other methods arm (`text`)
> Forward citation search (n =
- **Location:** Figure S1, other methods arm (`text`)
> 4,886)
- **Location:** Figure S1, other methods arm (`text`)
> Backward citation search (n =
- **Location:** Figure S1, other methods arm (`text`)
> 597)
- **Location:** Figure S1, other methods arm, existing literature reviews (`text`)
> Salimzadeh et al. (n = 76)
- **Location:** Figure S1, other methods arm, existing literature reviews (`text`)
> Lai et al. (n = 43)
- **Location:** Figure S1, other methods arm, existing literature reviews (`text`)
> Hemmer et al. (n = 18)
- **Location:** Figure S1, other methods arm, removals before screening (`text`)
> 1,663)
- **Location:** Figure S1, other methods arm, papers screened (`text`)
> (n = 3223)
- **Location:** Figure S1 caption (`text`)
> Figure S1: PRISMA flow diagram for the literature review and study inclusion process. ∗Article

**Math / Logic Trace:**

Databases arm: 1369 + 497 + 50 = 1916 identified; 1916 - 24 - 1 = 1891 expected screened, but Figure S1 reports 1903 screened (12 more). Other-methods arm: 4886 + 597 + 76 + 43 + 18 = 5620 identified; 5620 - 1663 - 0 = 3957 expected screened, but Figure S1 reports 3223 screened (734 fewer). The gap equals exactly the backward-search and review counts combined (597 + 76 + 43 + 18 = 734), and 4886 - 1663 = 3223 exactly, so reconciliation would require treating the 4,886 forward-search count as already including those 734 records, contrary to their separate listing. Totals as listed: 7536 identified - 1688 stated removals = 5848 expected screened versus 5126 reported screened (1903 + 3223, the number the Results text calls the initial search yield). Downstream stages reconcile: 1903 - 1500 = 403 assessed and 403 - 368 excluded = 35 included from databases; 3223 - 2950 = 273 assessed and 273 - 234 excluded = 39 included from other methods; 35 + 39 = 74 included. The error is therefore in the upstream identification/removal/screened counts as printed, not in the final included count, which is why this is major rather than critical.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Figure S1 lists more records at the identification stage than the screening counts allow. In the databases arm, 1,369 + 497 + 50 identified records minus 24 duplicates and 1 ineligible record leaves 1,891, not the reported 1,903 screened. In the other-methods arm, 4,886 + 597 + 76 + 43 + 18 identified records minus 1,663 duplicates leaves 3,957, not the reported 3,223 screened, a gap of 734 records. Later stages do reconcile to 74 included papers (35 from databases and 39 from other methods), so the included total may be right, but a reader cannot reproduce the route to it from the flow chart as printed.
  - **Anchor (Results, opening paragraph, `text`):**
    > Our initial literature search yielded 5126 papers, and, per the review process described in the
  - **Anchor (Figure S1, databases and registers arm, `text`):**
    > Web of Science (n = 1,369)
  - **Anchor (Figure S1, databases and registers arm, `text`):**
    > ACM Digital Library (n = 497)
  - **Anchor (Figure S1, databases and registers arm, `text`):**
    > AIS Electronic Library (n =
  - **Anchor (Figure S1, databases and registers arm, `text`):**
    > 50)
  - **Anchor (Figure S1, databases and registers arm, removals before screening, `text`):**
    > automation tools (n = 24)
  - **Anchor (Figure S1, databases and registers arm, removals before screening, `text`):**
    > by automation tools (n = 1)*
  - **Anchor (Figure S1, databases and registers arm, papers screened, `text`):**
    > (n = 1903)
  - **Anchor (Figure S1, other methods arm, `text`):**
    > Forward citation search (n =
  - **Anchor (Figure S1, other methods arm, `text`):**
    > 4,886)
  - **Anchor (Figure S1, other methods arm, `text`):**
    > Backward citation search (n =
  - **Anchor (Figure S1, other methods arm, `text`):**
    > 597)
  - **Anchor (Figure S1, other methods arm, existing literature reviews, `text`):**
    > Salimzadeh et al. (n = 76)
  - **Anchor (Figure S1, other methods arm, existing literature reviews, `text`):**
    > Lai et al. (n = 43)
  - **Anchor (Figure S1, other methods arm, existing literature reviews, `text`):**
    > Hemmer et al. (n = 18)
  - **Anchor (Figure S1, other methods arm, removals before screening, `text`):**
    > 1,663)
  - **Anchor (Figure S1, other methods arm, papers screened, `text`):**
    > (n = 3223)
  - **Anchor (Figure S1 caption, `text`):**
    > Figure S1: PRISMA flow diagram for the literature review and study inclusion process. ∗Article
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed Figure S1: databases arm 1369+497+50=1916 identified, minus 24 duplicates and 1 ineligible = 1891 expected screened, not the reported 1903 (+12). Other-methods arm 4886+597+76+43+18=5620 identified, minus 1663 duplicates and 0 ineligible = 3957 expected screened, not the reported 3223 (-734). The 734 gap equals exactly 597+76+43+18 (backward search plus the three reviews), and 4886-1663=3223 exactly. No text, caption, or footnote explains any overlap that would make the listed identification counts non-additive. Downstream stages do reconcile (1903-1500=403 assessed, 403-368 excluded=35 included; 3223-2950=273 assessed, 273-234 excluded=39 included; 35+39=74), so the included total is supported but the printed route to it is not reproducible. This confirms a major reporting flaw in the search/inclusion flow, not a critical error in the pooled estimates themselves.
  - **Anchor (Results, opening paragraph, `text`):**
    > Our initial literature search yielded 5126 papers, and, per the review process described in the
  - **Anchor (Figure S1, databases and registers arm, `text`):**
    > Web of Science (n = 1,369)
  - **Anchor (Figure S1, databases and registers arm, `text`):**
    > ACM Digital Library (n = 497)
  - **Anchor (Figure S1, databases and registers arm, `text`):**
    > AIS Electronic Library (n =
  - **Anchor (Figure S1, databases and registers arm, removals before screening, `text`):**
    > automation tools (n = 24)
  - **Anchor (Figure S1, databases and registers arm, removals before screening, `text`):**
    > by automation tools (n = 1)*
  - **Anchor (Figure S1, databases and registers arm, papers screened, `text`):**
    > (n = 1903)
  - **Anchor (Figure S1, other methods arm, `text`):**
    > Forward citation search (n =
  - **Anchor (Figure S1, other methods arm, `text`):**
    > 4,886)
  - **Anchor (Figure S1, other methods arm, `text`):**
    > Backward citation search (n =
  - **Anchor (Figure S1, other methods arm, `text`):**
    > 597)
  - **Anchor (Figure S1, other methods arm, existing literature reviews, `text`):**
    > Salimzadeh et al. (n = 76)
  - **Anchor (Figure S1, other methods arm, existing literature reviews, `text`):**
    > Lai et al. (n = 43)
  - **Anchor (Figure S1, other methods arm, existing literature reviews, `text`):**
    > Hemmer et al. (n = 18)
  - **Anchor (Figure S1, other methods arm, removals before screening, `text`):**
    > 1,663)
  - **Anchor (Figure S1, other methods arm, papers screened, `text`):**
    > (n = 3223)
  - **Anchor (Figure S1 caption, `text`):**
    > Figure S1: PRISMA flow diagram for the literature review and study inclusion process. ∗Article

### [HIGH] Significant publication-bias evidence for weak synergy is contradicted in the Discussion and left uncorrected (`tkt_b2e6d33ae442`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** For weak synergy (human-AI versus human alone, pooled g = 0.64), the Methods bias section reports agreement from both tests: Egger p = 0.0016 and rank correlation p < 0.0001. The Discussion nevertheless says the authors did not find evidence of publication biases and argues bias is unlikely because the overall results showed the opposite. That argument fits the negative strong-synergy result, not the positive weak-synergy result, where a bias toward publishing gains from combining humans and AI would inflate the 0.64 estimate. No bias-adjusted weak-synergy estimate is reported, so the size of C2 cannot be taken at face value.

**Evidence Anchors:**
- **Location:** Results, section 2.1 Overall Levels of Human-AI Synergy (`text`)
> was positive (g = 0.64, p < 0.0001, 95% CI 0.53 to 0.74) and medium to large in size [21]. Figure 1
- **Location:** Methods, section 4.3 Bias Tests (`text`)
> Importantly, however, we do find potential evidence of publication bias in favor of studies that report
- **Location:** Methods, section 4.3 Bias Tests (`text`)
> results in which the human-AI system outperforms the human alone (weak synergy). In this case,
- **Location:** Methods, section 4.3 Bias Tests (`text`)
> Egger’s regression does point to publication bias in the sample (β = 1.95, p = 0.0016), as does the
- **Location:** Methods, section 4.3 Bias Tests (`text`)
> rank correlation test (τ = 0.19, p < 0.0001).
- **Location:** Discussion, Limitations, third point (`text`)
> Third, although we did not find evidence of publication biases, it remains possible that they exist,
- **Location:** Discussion, Limitations, third point (`text`)
> showed significant gains from combining humans and AI. And since our overall results showed the
- **Location:** Discussion, Limitations, third point (`text`)
> opposite, it seems unlikely that they are a result of publication bias.

**Math / Logic Trace:**

Weak-synergy bias inputs reported in Methods 4.3: Egger beta = 1.95 with p = 0.0016 (< 0.05) and rank tau = 0.19 with p < 0.0001. Numeric plausibility at the Figure 1 size k = 370: SE(tau) = sqrt(2*(2*370+5)/(9*370*369)) = 0.034822, z = 0.19/0.034822 = 5.4563, two-sided p = 4.862e-08, consistent with the reported p < 0.0001 and not borderline. The authors themselves contrast this with strong synergy (Egger beta = -0.67, p = 0.4378; tau = 0.05, p = 0.1211, neither significant), so the weak-synergy signal is outcome-specific by their own reporting. The Discussion sentence 'we did not find evidence of publication biases' is therefore false as an unqualified statement, and its follow-up logic (bias would favor gains, but overall results showed the opposite) applies only to the negative strong-synergy estimate (g = -0.23), not to the positive weak-synergy estimate (g = 0.64). A bias favoring published gains is in the same direction as the weak-synergy claim and would be expected to inflate it. The paper reports no bias-adjusted weak-synergy estimate (for example trim-and-fill or a selection model) alongside g = 0.64, so C2's magnitude is uncorrected for a problem the paper itself detects with both of its tests. This weakens C2 without by itself proving the effect would vanish, hence major rather than critical.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** For weak synergy (human-AI versus human alone, pooled g = 0.64), the Methods bias section reports agreement from both tests: Egger p = 0.0016 and rank correlation p < 0.0001. The Discussion nevertheless says the authors did not find evidence of publication biases and argues bias is unlikely because the overall results showed the opposite. That argument fits the negative strong-synergy result, not the positive weak-synergy result, where a bias toward publishing gains from combining humans and AI would inflate the 0.64 estimate. No bias-adjusted weak-synergy estimate is reported, so the size of C2 cannot be taken at face value.
  - **Anchor (Results, section 2.1 Overall Levels of Human-AI Synergy, `text`):**
    > was positive (g = 0.64, p < 0.0001, 95% CI 0.53 to 0.74) and medium to large in size [21]. Figure 1
  - **Anchor (Methods, section 4.3 Bias Tests, `text`):**
    > Importantly, however, we do find potential evidence of publication bias in favor of studies that report
  - **Anchor (Methods, section 4.3 Bias Tests, `text`):**
    > results in which the human-AI system outperforms the human alone (weak synergy). In this case,
  - **Anchor (Methods, section 4.3 Bias Tests, `text`):**
    > Egger’s regression does point to publication bias in the sample (β = 1.95, p = 0.0016), as does the
  - **Anchor (Methods, section 4.3 Bias Tests, `text`):**
    > rank correlation test (τ = 0.19, p < 0.0001).
  - **Anchor (Discussion, Limitations, third point, `text`):**
    > Third, although we did not find evidence of publication biases, it remains possible that they exist,
  - **Anchor (Discussion, Limitations, third point, `text`):**
    > showed significant gains from combining humans and AI. And since our overall results showed the
  - **Anchor (Discussion, Limitations, third point, `text`):**
    > opposite, it seems unlikely that they are a result of publication bias.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Methods 4.3 reports outcome-specific bias evidence: strong synergy is non-significant on both tests, whereas weak synergy is significant on both (Egger beta=1.95, p=0.0016; rank tau=0.19, p<0.0001). At k=370 the reported tau implies SE approximately 0.0348, z approximately 5.46, p approximately 4.9e-08, consistent with p<0.0001 and not borderline. The Discussion Limitations paragraph nevertheless states without qualification that the authors did not find evidence of publication biases and dismisses bias because overall results showed the opposite. That logic applies to the negative strong-synergy estimate (g=-0.23), not to the positive weak-synergy estimate (g=0.64, 95% CI 0.53 to 0.74), where a bias favoring published human-AI gains would inflate the estimate. I found no correction in the Discussion, Figure S7 caption, or elsewhere, and no bias-adjusted (e.g. trim-and-fill or selection-model) weak-synergy estimate. The ticket is therefore confirmed as a major flaw weakening interpretation of C2's magnitude, without by itself proving the effect would disappear.
  - **Anchor (Results, section 2.1 Overall Levels of Human-AI Synergy, `text`):**
    > was positive (g = 0.64, p < 0.0001, 95% CI 0.53 to 0.74) and medium to large in size [21]. Figure 1
  - **Anchor (Methods, section 4.3 Bias Tests, strong synergy, `text`):**
    > regression did not indicate evidence of publication bias in the sample (β = −0.67, p = 0.4378), nor
  - **Anchor (Methods, section 4.3 Bias Tests, `text`):**
    > Importantly, however, we do find potential evidence of publication bias in favor of studies that report
  - **Anchor (Methods, section 4.3 Bias Tests, `text`):**
    > results in which the human-AI system outperforms the human alone (weak synergy). In this case,
  - **Anchor (Methods, section 4.3 Bias Tests, `text`):**
    > Egger’s regression does point to publication bias in the sample (β = 1.95, p = 0.0016), as does the
  - **Anchor (Methods, section 4.3 Bias Tests, `text`):**
    > rank correlation test (τ = 0.19, p < 0.0001).
  - **Anchor (Discussion, Limitations, third point, `text`):**
    > Third, although we did not find evidence of publication biases, it remains possible that they exist,
  - **Anchor (Discussion, Limitations, third point, `text`):**
    > showed significant gains from combining humans and AI. And since our overall results showed the
  - **Anchor (Discussion, Limitations, third point, `text`):**
    > opposite, it seems unlikely that they are a result of publication bias.

### [HIGH] Relative human-versus-AI performance is built into the strong-synergy score it is used to explain (`tkt_869518f9d4f0`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Strong synergy compares the combined human-AI system with whichever of human alone or AI alone did better. Splitting studies by who did better therefore also splits them by which baseline was subtracted. When AI alone did better, the strong-synergy score equals the weak-synergy score minus the AI advantage; when the human alone did better, strong and weak synergy are the same comparison. Using the reported AI-better values, the implied AI advantage is about 1.28, larger than the whole 1.00 gap between the human-better and AI-better strong-synergy averages. The test therefore partly restates the definition instead of showing an independent explanatory effect, and it cannot by itself support the suggestion that better humans are better at deciding when to trust the AI. Table S2 also does not mark this moderator as pre-registered, unlike task type.

**Evidence Anchors:**
- **Location:** Methods, section 4.2.1 Calculation of Effect Size (`text`, file `parsed/paper.md`)
> human alone or AI alone, whichever one performs better, on average.
- **Location:** Supplementary Table S2, moderator definitions (`table`, file `parsed/paper.md`)
> Who performed better alone on the task (Human, AI)
- **Location:** Supplementary Table S2 caption (`table`, file `parsed/paper.md`)
> Table S2: Descriptions of the moderator variables. *Indicates a pre-registered moderator variable.
- **Location:** Supplementary Table S2, Task Type row (`table`, file `parsed/paper.md`)
> | *Task Type | Type of task evaluated |
- **Location:** Results, section 2.2 Heterogeneity of Human-AI Synergy (`text`, file `parsed/paper.md`)
> size for strong synergy of g = 0.46 (95%CI 0.28 to 0.66, a medium-sized effect [21]). But when
- **Location:** Results, section 2.2 Heterogeneity of Human-AI Synergy (`text`, file `parsed/paper.md`)
> relative to the AI alone, with a negative effect size for strong synergy of g = −0.54 (95%CI −0.71 to
- **Location:** Results, section 2.2 Heterogeneity of Human-AI Synergy (`text`, file `parsed/paper.md`)
> effect size for this type of weak synergy was positive and medium to large in magnitude (g = 0.74,

**Math / Logic Trace:**

Definitions from Methods 4.2.1: strong synergy uses baseline = max(human alone, AI alone); weak synergy (better than human alone) uses baseline = human alone. Per effect size, in raw mean-difference units: if human is max, strong = combined - human = weak; if AI is max, strong = combined - AI = weak - (AI - human). The moderator 'Who Performed Better?' (Table S2: Human, AI) is exactly the indicator of which case applies, and it is computed from the same human-alone and AI-alone means that enter the outcome. Reported pooled values (Results 2.2): AI-better weak g = 0.74, AI-better strong g = -0.54, human-better strong g = 0.46. Implied AI-minus-human gap in the AI-better subgroup = 0.74 - (-0.54) = 1.28 (approximate in pooled g units if pooled SDs differ across comparisons; exact in raw units per effect size). Strong subgroup difference = 0.46 - (-0.54) = 1.00. The definitional gap term (1.28) exceeds the entire strong subgroup difference (1.00), so the reported strong-synergy moderation (p < 0.0001) is mechanically inflated by construction and is not a test of an exogenous moderator. Table S2 marks pre-registered moderators with '*': Task Type carries '*', Who Performed Better? does not, so this derived moderator was not flagged as pre-registered.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Strong synergy compares the combined human-AI system with whichever of human alone or AI alone did better. Splitting studies by who did better therefore also splits them by which baseline was subtracted. When AI alone did better, the strong-synergy score equals the weak-synergy score minus the AI advantage; when the human alone did better, strong and weak synergy are the same comparison. Using the reported AI-better values, the implied AI advantage is about 1.28, larger than the whole 1.00 gap between the human-better and AI-better strong-synergy averages. The test therefore partly restates the definition instead of showing an independent explanatory effect, and it cannot by itself support the suggestion that better humans are better at deciding when to trust the AI. Table S2 also does not mark this moderator as pre-registered, unlike task type.
  - **Anchor (Methods, section 4.2.1 Calculation of Effect Size, `text`, `parsed/paper.md`):**
    > human alone or AI alone, whichever one performs better, on average.
  - **Anchor (Supplementary Table S2, moderator definitions, `table`, `parsed/paper.md`):**
    > Who performed better alone on the task (Human, AI)
  - **Anchor (Supplementary Table S2 caption, `table`, `parsed/paper.md`):**
    > Table S2: Descriptions of the moderator variables. *Indicates a pre-registered moderator variable.
  - **Anchor (Supplementary Table S2, Task Type row, `table`, `parsed/paper.md`):**
    > | *Task Type | Type of task evaluated |
  - **Anchor (Results, section 2.2 Heterogeneity of Human-AI Synergy, `text`, `parsed/paper.md`):**
    > size for strong synergy of g = 0.46 (95%CI 0.28 to 0.66, a medium-sized effect [21]). But when
  - **Anchor (Results, section 2.2 Heterogeneity of Human-AI Synergy, `text`, `parsed/paper.md`):**
    > relative to the AI alone, with a negative effect size for strong synergy of g = −0.54 (95%CI −0.71 to
  - **Anchor (Results, section 2.2 Heterogeneity of Human-AI Synergy, `text`, `parsed/paper.md`):**
    > effect size for this type of weak synergy was positive and medium to large in magnitude (g = 0.74,
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified in Methods 4.2.1 and Table S2: strong synergy subtracts whichever of human alone or AI alone performed better, and the moderator is exactly who performed better. Per effect size, strong equals weak when the human is best and equals weak minus the AI-minus-human gap when the AI is best, so the subgroup difference mechanically contains that gap. Reported pooled values imply a gap of about 1.28 (0.74 minus -0.54) in the AI-better subgroup, larger than the whole 1.00 strong-synergy subgroup difference (0.46 minus -0.54), approximately in pooled g units. I checked the authors' defenses: noting that the strong baseline is more stringent overall, and noting that a simple average could never produce positive strong synergy, does not rescue this subgroup test. Positive strong synergy in the human-better subgroup rules out pure averaging, but it does not rule out a model in which the combined system equals human performance plus a gain, under which the subgroup difference is just the definitional gap. The who-performed-better row also lacks the pre-registered star carried by Task Type. No limitation or footnote addresses this endogeneity, so the test cannot by itself support an independent explanatory or trust-decision interpretation.
  - **Anchor (Methods, section 4.2.1 Calculation of Effect Size, `text`, `parsed/paper.md`):**
    > human alone or AI alone, whichever one performs better, on average.
  - **Anchor (Supplementary Table S2, moderator definitions, `table`, `parsed/paper.md`):**
    > Who performed better alone on the task (Human, AI)
  - **Anchor (Supplementary Table S2 caption, `table`, `parsed/paper.md`):**
    > Table S2: Descriptions of the moderator variables. *Indicates a pre-registered moderator variable.
  - **Anchor (Supplementary Table S2, Task Type row, `table`, `parsed/paper.md`):**
    > | *Task Type | Type of task evaluated |
  - **Anchor (Results, section 2.2 Heterogeneity of Human-AI Synergy, `text`, `parsed/paper.md`):**
    > size for strong synergy of g = 0.46 (95%CI 0.28 to 0.66, a medium-sized effect [21]). But when
  - **Anchor (Results, section 2.2 Heterogeneity of Human-AI Synergy, `text`, `parsed/paper.md`):**
    > relative to the AI alone, with a negative effect size for strong synergy of g = −0.54 (95%CI −0.71 to
  - **Anchor (Results, section 2.2 Heterogeneity of Human-AI Synergy, `text`, `parsed/paper.md`):**
    > effect size for this type of weak synergy was positive and medium to large in magnitude (g = 0.74,
  - **Anchor (Discussion, Performance Losses from Human-AI Collaboration, `text`, `parsed/paper.md`):**
    > strong synergy is more stringent than that for weak synergy. It may also occur, however, because
  - **Anchor (Discussion, Moderating Effect of Relative Human/AI Performance, `text`, `parsed/paper.md`):**
    > explained with a simple average of the human alone and AI alone. In such a case, strong human-AI

### [MEDIUM] Many moderator tests were run without a stated correction, leaving marginal findings fragile (`tkt_6f6cdbfe8b66`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `multiple_comparisons`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The authors ran a separate moderator analysis for each study feature, separately for strong and weak synergy. Table S2 lists 11 moderators, giving 22 moderator-by-outcome tests before any subgroup contrasts, with no correction for multiple testing stated. At a Bonferroni-adjusted 5% level (per-test alpha about 0.0023), the task-type result (p = 0.0061, adjusted p about 0.13), the AI-type result (p = 0.0264, adjusted p about 0.58) and the experimental-design result (p = 0.0290, adjusted p about 0.64) would not be significant. Very strong results such as relative performance and data type (p < 0.0001) would survive. The marginal moderator findings should therefore be treated as exploratory rather than established.

**Evidence Anchors:**
- **Location:** Methods, section 4.2.2 Meta-Analytic Model (`text`, file `parsed/paper.md`)
> in the model. To perform our moderator analyses, we conducted separate meta-regressions for each
- **Location:** Methods, section 4.1.3 Data Collection and Coding (`text`, file `parsed/paper.md`)
> publication date (2) pre-registration status (3) experimental design (4) data type (5) task type
- **Location:** Methods, section 4.1.3 Data Collection and Coding (`text`, file `parsed/paper.md`)
> (6) task output (7) AI type (8) AI explanation (9) AI confidence (10) participant type and (11)
- **Location:** Results, section 2.2 Heterogeneity of Human-AI Synergy (`text`, file `parsed/paper.md`)
> First, we found that the type of task significantly moderated strong human-AI synergy (p = 0.0061).
- **Location:** Results, section 2.2 Heterogeneity of Human-AI Synergy (`text`, file `parsed/paper.md`)
> human-AI systems (p = 0.0264), and the experimental design moderated weak synergy in human-AI
- **Location:** Results, section 2.2 Heterogeneity of Human-AI Synergy (`text`, file `parsed/paper.md`)
> systems (p = 0.0290).

**Math / Logic Trace:**

Table S2 lists 11 moderators: Publication Date, Experimental Design, Data Type, Task Type, AI Type, AI Explanation, Participant Type, Division of Labor, Task Output, AI Confidence, Who Performed Better?. Methods 4.2.2 states separate meta-regressions were run for each moderator variable, and Results 2.2 reports tests for both strong and weak synergy, i.e. at least 11 x 2 = 22 omnibus moderator tests (subgroup-level tests add more). No Bonferroni, Holm or false-discovery adjustment is stated anywhere in the paper. Bonferroni per-test alpha = 0.05 / 22 = 0.00227. Adjusted p = min(1, p x 22): task type 0.0061 -> 0.134; AI type 0.0264 -> 0.581; experimental design 0.0290 -> 0.638; the p < 0.0001 bound -> < 0.0022, which survives. Thus the marginal findings highlighted as significant depend on uncorrected per-test thresholds across a large family of tests.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The authors ran a separate moderator analysis for each study feature, separately for strong and weak synergy. Table S2 lists 11 moderators, giving 22 moderator-by-outcome tests before any subgroup contrasts, with no correction for multiple testing stated. At a Bonferroni-adjusted 5% level (per-test alpha about 0.0023), the task-type result (p = 0.0061, adjusted p about 0.13), the AI-type result (p = 0.0264, adjusted p about 0.58) and the experimental-design result (p = 0.0290, adjusted p about 0.64) would not be significant. Very strong results such as relative performance and data type (p < 0.0001) would survive. The marginal moderator findings should therefore be treated as exploratory rather than established.
  - **Anchor (Methods, section 4.2.2 Meta-Analytic Model, `text`, `parsed/paper.md`):**
    > in the model. To perform our moderator analyses, we conducted separate meta-regressions for each
  - **Anchor (Methods, section 4.1.3 Data Collection and Coding, `text`, `parsed/paper.md`):**
    > publication date (2) pre-registration status (3) experimental design (4) data type (5) task type
  - **Anchor (Methods, section 4.1.3 Data Collection and Coding, `text`, `parsed/paper.md`):**
    > (6) task output (7) AI type (8) AI explanation (9) AI confidence (10) participant type and (11)
  - **Anchor (Results, section 2.2 Heterogeneity of Human-AI Synergy, `text`, `parsed/paper.md`):**
    > First, we found that the type of task significantly moderated strong human-AI synergy (p = 0.0061).
  - **Anchor (Results, section 2.2 Heterogeneity of Human-AI Synergy, `text`, `parsed/paper.md`):**
    > human-AI systems (p = 0.0264), and the experimental design moderated weak synergy in human-AI
  - **Anchor (Results, section 2.2 Heterogeneity of Human-AI Synergy, `text`, `parsed/paper.md`):**
    > systems (p = 0.0290).
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified: Table S2 lists 11 moderators, Methods 4.2.2 states separate meta-regressions were conducted for each moderator variable, and Results reports moderator tests for strong and weak synergy, giving at least 22 omnibus tests before subgroup contrasts. No Bonferroni, Holm or false-discovery correction is stated anywhere; the only adjustment named is Knapp-Hartung for standard errors and tests. Bonferroni over 22 tests gives a per-test alpha of about 0.0023 and adjusted p values of about 0.13 for task type (0.0061), 0.58 for AI type (0.0264) and 0.64 for experimental design (0.0290), while p below 0.0001 results survive. Checking the pre-registration defense does not remove the problem: even restricting the family to the eight starred moderators times two outcomes (16 tests, alpha about 0.0031) still excludes all three marginal p values. Bonferroni is conservative, especially with correlated strong and weak outcomes, so this does not disprove those effects; but the marginal findings are presented as significant with no multiplicity caveat in the Limitations, and the ticket's narrower recommendation that they be treated as exploratory rather than established is warranted.
  - **Anchor (Methods, section 4.2.2 Meta-Analytic Model, `text`, `parsed/paper.md`):**
    > in the model. To perform our moderator analyses, we conducted separate meta-regressions for each
  - **Anchor (Methods, section 4.2.2 Meta-Analytic Model, `text`, `parsed/paper.md`):**
    > we applied the Knapp and Hartung adjustment and computed a test statistic, standard error,
  - **Anchor (Methods, section 4.1.3 Data Collection and Coding, `text`, `parsed/paper.md`):**
    > publication date (2) pre-registration status (3) experimental design (4) data type (5) task type
  - **Anchor (Methods, section 4.1.3 Data Collection and Coding, `text`, `parsed/paper.md`):**
    > (6) task output (7) AI type (8) AI explanation (9) AI confidence (10) participant type and (11)
  - **Anchor (Supplementary Table S2 caption, `table`, `parsed/paper.md`):**
    > Table S2: Descriptions of the moderator variables. *Indicates a pre-registered moderator variable.
  - **Anchor (Results, section 2.2 Heterogeneity of Human-AI Synergy, `text`, `parsed/paper.md`):**
    > First, we found that the type of task significantly moderated strong human-AI synergy (p = 0.0061).
  - **Anchor (Results, section 2.2 Heterogeneity of Human-AI Synergy, `text`, `parsed/paper.md`):**
    > human-AI systems (p = 0.0264), and the experimental design moderated weak synergy in human-AI
  - **Anchor (Results, section 2.2 Heterogeneity of Human-AI Synergy, `text`, `parsed/paper.md`):**
    > systems (p = 0.0290).

### [LOW] Division of labor is called a significant moderator even though its own test was not significant (`tkt_5594c493291c`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the Results, division of labor is listed among the moderators that were not statistically significant, and the supplement states the difference with and without a pre-set division of labor was not statistically significant, based on only 4 effect sizes from 3 experiments (subgroup average labelled N.S.). The Discussion nevertheless tells researchers to shift focus to 'the significant and less researched moderators we identified', listing division of labor among them. That mislabels a non-significant, very small subgroup as an established significant moderator. The pooled results are unaffected, so this is a localized inconsistency in the recommendations.

**Evidence Anchors:**
- **Location:** Results, section 2.2 Heterogeneity of Human-AI Synergy (`text`, file `parsed/paper.md`)
> The remaining moderators we investigated were not statistically significant for strong or weak
- **Location:** Results, section 2.2 Heterogeneity of Human-AI Synergy (`text`, file `parsed/paper.md`)
> human-AI synergy (explanation, confidence, participant type, division of labor).
- **Location:** Supplementary Section S3.3 Division of Labor (`appendix`, file `parsed/paper.md`)
> of labor was not statistically significant. However, with the 4 effect sizes from these 3 experiments,
- **Location:** Supplementary Section S3.3 Division of Labor (`appendix`, file `parsed/paper.md`)
> we did find that positive human-AI synergy (g = 0.22, N.S.) occurred among experiments with a
- **Location:** Discussion, Surprisingly Insignificant Moderators (`text`, file `parsed/paper.md`)
> instead shift focus to the significant and less researched moderators we identified: the baseline
- **Location:** Discussion, Surprisingly Insignificant Moderators (`text`, file `parsed/paper.md`)
> performance of the human and AI alone, the type of task they perform, and the division of labor

**Math / Logic Trace:**

Results 2.2 lists division of labor among moderators 'not statistically significant for strong or weak' synergy. Supplementary S3.3 repeats that the with-versus-without division-of-labor difference 'was not statistically significant', based on 4 effect sizes from 3 experiments, with subgroup g = 0.22 explicitly labelled N.S. Those 4 effect sizes are 4/370 = 1.1% of the sample and 3/106 = 2.8% of experiments. Discussion nevertheless groups 'the division of labor between them' under 'the significant and less researched moderators we identified', directly contradicting the reported non-significant test. A significant result in the no-division subgroup alongside a non-significant result in the tiny division subgroup does not itself establish a significant difference between subgroups.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the Results, division of labor is listed among the moderators that were not statistically significant, and the supplement states the difference with and without a pre-set division of labor was not statistically significant, based on only 4 effect sizes from 3 experiments (subgroup average labelled N.S.). The Discussion nevertheless tells researchers to shift focus to 'the significant and less researched moderators we identified', listing division of labor among them. That mislabels a non-significant, very small subgroup as an established significant moderator. The pooled results are unaffected, so this is a localized inconsistency in the recommendations.
  - **Anchor (Results, section 2.2 Heterogeneity of Human-AI Synergy, `text`, `parsed/paper.md`):**
    > The remaining moderators we investigated were not statistically significant for strong or weak
  - **Anchor (Results, section 2.2 Heterogeneity of Human-AI Synergy, `text`, `parsed/paper.md`):**
    > human-AI synergy (explanation, confidence, participant type, division of labor).
  - **Anchor (Supplementary Section S3.3 Division of Labor, `appendix`, `parsed/paper.md`):**
    > of labor was not statistically significant. However, with the 4 effect sizes from these 3 experiments,
  - **Anchor (Supplementary Section S3.3 Division of Labor, `appendix`, `parsed/paper.md`):**
    > we did find that positive human-AI synergy (g = 0.22, N.S.) occurred among experiments with a
  - **Anchor (Discussion, Surprisingly Insignificant Moderators, `text`, `parsed/paper.md`):**
    > instead shift focus to the significant and less researched moderators we identified: the baseline
  - **Anchor (Discussion, Surprisingly Insignificant Moderators, `text`, `parsed/paper.md`):**
    > performance of the human and AI alone, the type of task they perform, and the division of labor
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified directly in the text. Results 2.2 lists division of labor among moderators that were not statistically significant for strong or weak synergy. Supplementary Section S3.3 repeats that the with-versus-without division-of-labor difference was not statistically significant, based on only 4 effect sizes from 3 experiments, with the subgroup average g = 0.22 explicitly labelled N.S. The Discussion nevertheless instructs researchers to shift focus to the significant and less researched moderators we identified and lists the division of labor between them in that group. A significant result in the much larger no-division group alongside a non-significant result in the tiny division group does not establish a significant difference between groups, and no footnote or limitation reconciles the wording. This is a localized minor inconsistency in the recommendations and does not affect the pooled results.
  - **Anchor (Results, section 2.2 Heterogeneity of Human-AI Synergy, `text`, `parsed/paper.md`):**
    > The remaining moderators we investigated were not statistically significant for strong or weak
  - **Anchor (Results, section 2.2 Heterogeneity of Human-AI Synergy, `text`, `parsed/paper.md`):**
    > human-AI synergy (explanation, confidence, participant type, division of labor).
  - **Anchor (Supplementary Section S3.3 Division of Labor, `appendix`, `parsed/paper.md`):**
    > of labor was not statistically significant. However, with the 4 effect sizes from these 3 experiments,
  - **Anchor (Supplementary Section S3.3 Division of Labor, `appendix`, `parsed/paper.md`):**
    > we did find that positive human-AI synergy (g = 0.22, N.S.) occurred among experiments with a
  - **Anchor (Discussion, Surprisingly Insignificant Moderators, `text`, `parsed/paper.md`):**
    > instead shift focus to the significant and less researched moderators we identified: the baseline
  - **Anchor (Discussion, Surprisingly Insignificant Moderators, `text`, `parsed/paper.md`):**
    > performance of the human and AI alone, the type of task they perform, and the division of labor


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (1)

### [MEDIUM] Creation-task gains are presented as significant even though their interval includes no effect (`tkt_04c7369bee57`)

- **Verdict:** `CHALLENGED`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The abstract reports performance losses for decision tasks and 'significantly greater gains' for creation tasks, and the Discussion describes creation tasks as associated with performance gains. In the Results, however, the creation-task average for strong synergy is g = 0.19 with a 95% confidence interval from -0.09 to 0.48, which includes no effect, and the authors state it was not significantly different from 0, based on only 34 effect sizes. The significant p value of 0.0061 tests only the difference between creation and decision tasks; it does not show that creation tasks themselves beat the best of human alone or AI alone. Summary sections therefore overstate the creation-task finding by omitting the Results-section caveat.

**Evidence Anchors:**
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> Second, we found performance losses in tasks that involved making decisions and significantly
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> greater gains in tasks that involved creating content.
- **Location:** Results, section 2.2 Heterogeneity of Human-AI Synergy (`text`, file `parsed/paper.md`)
> pooled effect size for strong synergy was significantly negative (g = −0.27, 95%CI −0.44 to −0.10),
- **Location:** Results, section 2.2 Heterogeneity of Human-AI Synergy (`text`, file `parsed/paper.md`)
> size for strong synergy was positive (g = 0.19, 95%CI −0.09 to 0.48), pointing to strong synergy
- **Location:** Results, section 2.2 Heterogeneity of Human-AI Synergy (`text`, file `parsed/paper.md`)
> significantly different from 0 (presumably because of the relatively small sample size of n = 34), the
- **Location:** Discussion, Moderating Effect of Task Type (`text`, file `parsed/paper.md`)
> tasks associated with performance losses and creation tasks associated with performance gains.

**Math / Logic Trace:**

Creation-task strong synergy reported in Results 2.2: g = 0.19, 95% CI -0.09 to 0.48. The interval includes 0, so creation versus zero is not significant at the 5% level; the text confirms this ('not significantly different from 0', n = 34, about 9% of 370 effect sizes). Back-calculation from the CI (normal approximation): SE approx (0.48 - (-0.09)) / (2 x 1.96) = 0.145, z = 0.19 / 0.145 = 1.31, p approx 0.19. By contrast the creation-minus-decision difference is 0.19 - (-0.27) = 0.46 with normal-approx p approx 0.0066, matching the reported moderation p = 0.0061. Hence the only significant creation-related contrast is versus decision tasks, not versus the no-synergy value of zero, contrary to the impression created by the abstract and Discussion wording.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The abstract reports performance losses for decision tasks and 'significantly greater gains' for creation tasks, and the Discussion describes creation tasks as associated with performance gains. In the Results, however, the creation-task average for strong synergy is g = 0.19 with a 95% confidence interval from -0.09 to 0.48, which includes no effect, and the authors state it was not significantly different from 0, based on only 34 effect sizes. The significant p value of 0.0061 tests only the difference between creation and decision tasks; it does not show that creation tasks themselves beat the best of human alone or AI alone. Summary sections therefore overstate the creation-task finding by omitting the Results-section caveat.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > Second, we found performance losses in tasks that involved making decisions and significantly
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > greater gains in tasks that involved creating content.
  - **Anchor (Results, section 2.2 Heterogeneity of Human-AI Synergy, `text`, `parsed/paper.md`):**
    > pooled effect size for strong synergy was significantly negative (g = −0.27, 95%CI −0.44 to −0.10),
  - **Anchor (Results, section 2.2 Heterogeneity of Human-AI Synergy, `text`, `parsed/paper.md`):**
    > size for strong synergy was positive (g = 0.19, 95%CI −0.09 to 0.48), pointing to strong synergy
  - **Anchor (Results, section 2.2 Heterogeneity of Human-AI Synergy, `text`, `parsed/paper.md`):**
    > significantly different from 0 (presumably because of the relatively small sample size of n = 34), the
  - **Anchor (Discussion, Moderating Effect of Task Type, `text`, `parsed/paper.md`):**
    > tasks associated with performance losses and creation tasks associated with performance gains.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** The ticket conflates two different contrasts. The authors state in Results, in consecutive sentences, that creation-task gains were not significantly different from 0 and that the difference between decision-task losses and creation-task gains was statistically significant. The Discussion roadmap likewise describes the creation effect as positive and significantly greater than that for decision tasks, i.e. a creation-versus-decision difference, not a creation-versus-zero claim. The number behind that difference is the reported moderation p = 0.0061, while the creation subgroup itself is g = 0.19, 95% CI -0.09 to 0.48. The abstract phrase significantly greater gains is therefore comparative in context, and associated with performance gains describes the positive point estimate. The abstract is brief and omits the non-significant-versus-zero caveat, so at most this is minor shorthand ambiguity; the paper as a whole, in Results and Discussion, explicitly distinguishes the two contrasts and does not present creation versus zero as significant. The stated major spin flaw is overstated.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > greater gains in tasks that involved creating content.
  - **Anchor (Results, section 2.2 Heterogeneity of Human-AI Synergy, `text`, `parsed/paper.md`):**
    > Even though the average performance gains for creation tasks were not
  - **Anchor (Results, section 2.2 Heterogeneity of Human-AI Synergy, `text`, `parsed/paper.md`):**
    > significantly different from 0 (presumably because of the relatively small sample size of n = 34), the
  - **Anchor (Results, section 2.2 Heterogeneity of Human-AI Synergy, `text`, `parsed/paper.md`):**
    > difference between losses for decision tasks and gains for creation tasks was statistically significant.
  - **Anchor (Discussion, Roadmap for Future Work, creation tasks paragraph, `text`, `parsed/paper.md`):**
    > found that the average effect size for strong synergy was positive and significantly greater than that


## Withdrawn Appendix (`WITHDRAWN` — 1)

Preserved for precision auditing, false-positive analysis, and prompt tuning.

<details>
<summary>Expand 1 withdrawn ticket(s)</summary>

### [MEDIUM] Paper-level sensitivity analysis kept experiment-level clusters for robust standard errors (`tkt_a563d4ad5ade`)

- **Verdict:** `WITHDRAWN`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The sensitivity section first says the authors clustered at the paper level instead of the experiment level, but then clarifies that cluster-robust standard errors, confidence intervals, and tests still defined clusters at the experiment level. Changing how effect sizes are nested in the multilevel model is not the same as using paper-level clusters for uncertainty, so the reported sensitivity p-values (strong synergy p = 0.0008; weak synergy p < 0.0001) do not test robustness to paper-level dependence in the uncertainty calculation. The point estimates barely moved (strong g = -0.25 versus -0.23; weak g = 0.60 versus 0.64), so this is a misleading description of a robustness check rather than a result-changing error.

**Evidence Anchors:**
- **Location:** Results, opening paragraph (`text`)
> Methods (see section 4.1), we identified 74 that met our inclusion criteria (see Figure S1). These
- **Location:** Results, opening paragraph (`text`)
> papers reported the results of 106 unique experiments, and many of the experiments had multiple
- **Location:** Methods, section 4.4 Sensitivity Analysis (`text`)
> As a robustness check, though, we performed a sensitivity re-analysis in which we clustered at the
- **Location:** Methods, section 4.4 Sensitivity Analysis (`text`)
> paper level instead of the experiment level. This multilevel model accounts for variance in the
- **Location:** Methods, section 4.4 Sensitivity Analysis (`text`)
> We still calculated cluster-robust standard errors, confidence
- **Location:** Methods, section 4.4 Sensitivity Analysis (`text`)
> intervals, and statistical tests for our effect size estimates in which we defined clusters at the level
- **Location:** Methods, section 4.4 Sensitivity Analysis (`text`)
> of the experiment because the participant samples only overlapped on the level of the experiment.
- **Location:** Methods, section 4.4 Sensitivity Analysis (`text`)
> Using this approach, we found a comparable overall effect size for strong synergy of g = −0.25
- **Location:** Methods, section 4.4 Sensitivity Analysis (`text`)
> (p = 0.0008) and for weak synergy of g = 0.60 (p < 0.0001).

**Math / Logic Trace:**

The paper reports 74 papers containing 106 experiments, so experiment-level clustering uses 106 clusters (intercept-only Knapp-Hartung df = 105) whereas paper-level clustering would use 74 clusters (df = 73) and would estimate the cluster-robust variance from between-paper rather than between-experiment variation. Methods 4.4 states that the sensitivity model re-nests variance components at the paper level, but in the same paragraph states that cluster-robust standard errors, confidence intervals, and tests still defined clusters at the experiment level. The reported sensitivity p-values therefore inherit the experiment-level uncertainty calculation, contrary to the preceding claim of clustering at the paper level instead of the experiment level. Because the accompanying point estimates are close to the primary ones (strong -0.25, p = 0.0008 versus primary -0.23, p = 0.0047; weak 0.60 versus 0.64) and the experiment-level choice is disclosed in the same paragraph, this misdescription does not by itself overturn C1 or C2; it is a minor flaw in the evidence offered for robustness to paper-level dependence.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The sensitivity section first says the authors clustered at the paper level instead of the experiment level, but then clarifies that cluster-robust standard errors, confidence intervals, and tests still defined clusters at the experiment level. Changing how effect sizes are nested in the multilevel model is not the same as using paper-level clusters for uncertainty, so the reported sensitivity p-values (strong synergy p = 0.0008; weak synergy p < 0.0001) do not test robustness to paper-level dependence in the uncertainty calculation. The point estimates barely moved (strong g = -0.25 versus -0.23; weak g = 0.60 versus 0.64), so this is a misleading description of a robustness check rather than a result-changing error.
  - **Anchor (Results, opening paragraph, `text`):**
    > Methods (see section 4.1), we identified 74 that met our inclusion criteria (see Figure S1). These
  - **Anchor (Results, opening paragraph, `text`):**
    > papers reported the results of 106 unique experiments, and many of the experiments had multiple
  - **Anchor (Methods, section 4.4 Sensitivity Analysis, `text`):**
    > As a robustness check, though, we performed a sensitivity re-analysis in which we clustered at the
  - **Anchor (Methods, section 4.4 Sensitivity Analysis, `text`):**
    > paper level instead of the experiment level. This multilevel model accounts for variance in the
  - **Anchor (Methods, section 4.4 Sensitivity Analysis, `text`):**
    > We still calculated cluster-robust standard errors, confidence
  - **Anchor (Methods, section 4.4 Sensitivity Analysis, `text`):**
    > intervals, and statistical tests for our effect size estimates in which we defined clusters at the level
  - **Anchor (Methods, section 4.4 Sensitivity Analysis, `text`):**
    > of the experiment because the participant samples only overlapped on the level of the experiment.
  - **Anchor (Methods, section 4.4 Sensitivity Analysis, `text`):**
    > Using this approach, we found a comparable overall effect size for strong synergy of g = −0.25
  - **Anchor (Methods, section 4.4 Sensitivity Analysis, `text`):**
    > (p = 0.0008) and for weak synergy of g = 0.60 (p < 0.0001).
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** This ticket is overstated and already addressed in the same paragraph. The authors do change the multilevel model nesting to the paper level: variance between effect sizes from the same paper at level 2 and variance between papers at level 3, which is the clustering the preceding sentence describes ('This multilevel model accounts for...'). They then explicitly disclose, with a reason, that cluster-robust standard errors, intervals, and tests still define clusters at the experiment level because participant samples only overlapped at the experiment level (the primary analysis likewise notes experiments recruited different participant sets and entailed different tasks/interventions). The ticket conflates two distinct concepts the authors separate in consecutive sentences: multilevel variance nesting (changed to paper) versus robust-variance-estimation clusters for correlated sampling errors (retained at experiment and justified). The sensitivity therefore does test a paper-nested variance model (strong g=-0.25, weak g=0.60), even though it does not substitute a paper-level sandwich estimator. At most the shorthand 'clustered at the paper level' is clarified immediately; treating this disclosed, justified choice as a flaw weakening C1/C2 is not warranted.
  - **Anchor (Methods, section 4.4 Sensitivity Analysis, `text`):**
    > As a robustness check, though, we performed a sensitivity re-analysis in which we clustered at the
  - **Anchor (Methods, section 4.4 Sensitivity Analysis, `text`):**
    > paper level instead of the experiment level. This multilevel model accounts for variance in the
  - **Anchor (Methods, section 4.4 Sensitivity Analysis, `text`):**
    > observed effect sizes (first level), variance between effect sizes from the same paper (second level), and
  - **Anchor (Methods, section 4.4 Sensitivity Analysis, `text`):**
    > variance between papers (third level). We still calculated cluster-robust standard errors, confidence
  - **Anchor (Methods, section 4.4 Sensitivity Analysis, `text`):**
    > intervals, and statistical tests for our effect size estimates in which we defined clusters at the level
  - **Anchor (Methods, section 4.4 Sensitivity Analysis, `text`):**
    > of the experiment because the participant samples only overlapped on the level of the experiment.
  - **Anchor (Methods, section 4.4 Sensitivity Analysis, primary model rationale, `text`):**
    > assumption plausible because the experiments recruited different sets of participants and entailed
  - **Anchor (Methods, section 4.4 Sensitivity Analysis, `text`):**
    > Using this approach, we found a comparable overall effect size for strong synergy of g = −0.25
  - **Anchor (Methods, section 4.4 Sensitivity Analysis, `text`):**
    > (p = 0.0008) and for weak synergy of g = 0.60 (p < 0.0001).
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `WITHDRAWN`
  - **Rationale:** WITHDRAWN. The meta-reviewer's cited anchors genuinely invalidate the R1 characterization of this paragraph as misleading, and my own check of the surrounding Methods text confirms it. The sentence announcing clustering at the paper level is immediately specified as the multilevel variance nesting: variance between effect sizes from the same paper at the second level and variance between papers at the third level. The next sentence explicitly says the authors still calculated cluster-robust standard errors, confidence intervals, and tests defining clusters at the experiment level because participant samples only overlapped at the experiment level. Section 4.2.2 independently defines the purpose of those robust variance estimates as accounting for dependency of sampling errors from overlapping samples, so retaining experiment-level robust clusters targets the stated sampling-error source while the paper-level nesting is the separate component that was changed; the authors separate these two concepts in consecutive sentences rather than hiding the choice. A further check the meta-reviewer did not cite also tests single-paper influence directly: leave-one-out analyses at the publication level kept strong synergy between -0.28 and -0.19 and weak synergy between 0.61 and 0.66, with p < 0.05 in all cases. The standalone script confirms the paper-nested sensitivity estimates barely moved from the primary estimates (strong shift 0.02, weak shift 0.04). The sensitivity analysis therefore does test a paper-nested variance model as described; at most the opening shorthand is clarified in the same paragraph, so I withdraw the claim that this weakens C1 or C2.
  - **Anchor (Methods, section 4.4 Sensitivity Analysis, `text`):**
    > observed effect sizes (first level), variance between effect sizes from the same paper (second level), and
  - **Anchor (Methods, section 4.4 Sensitivity Analysis, `text`):**
    > variance between papers (third level). We still calculated cluster-robust standard errors, confidence
  - **Anchor (Methods, section 4.4 Sensitivity Analysis, `text`):**
    > of the experiment because the participant samples only overlapped on the level of the experiment.
  - **Anchor (Methods, section 4.2.2 Meta-Analytic Model, `text`):**
    > estimate (RVE) methods to compute consistent estimates of the variance of our effect sizes estimates
  - **Anchor (Methods, section 4.2.2 Meta-Analytic Model, `text`):**
    > dependency of sampling errors from overlapping samples that occurred in experiments that compared
  - **Anchor (Methods, section 4.4 Sensitivity Analysis, `text`):**
    > Using this approach, we found a comparable overall effect size for strong synergy of g = −0.25
  - **Anchor (Methods, section 4.4 Sensitivity Analysis, `text`):**
    > (p = 0.0008) and for weak synergy of g = 0.60 (p < 0.0001).
  - **Anchor (Methods, section 4.4 Sensitivity Analysis, `text`):**
    > We also conducted leave-one-out analyses at the experiment and publication levels.
  - **Anchor (Methods, section 4.4 Sensitivity Analysis, `text`):**
    > ranged from −0.28 to −0.19 with p < 0.05 in all cases, indicating the robustness of our results to
  - **Anchor (Methods, section 4.4 Sensitivity Analysis, `text`):**
    > than humans alone) ranged from 0.61 to 0.66 with p < 0.05 in all cases, indicating the robustness of
  - **Verification Command (`analysis`):** `python3 -c "e=106;p=74;sp=-0.23;ss=-0.25;wp=0.64;ws=0.60;print(f'strong_shift={abs(ss-sp):.2f} weak_shift={abs(ws-wp):.2f} df_experiment={e-1} df_paper={p-1} loo_strong=-0.28_to_-0.19 loo_weak=0.61_to_0.66')"` (exit `0` — strong_shift=0.02 weak_shift=0.04 df_experiment=105 df_paper=73 loo_strong=-0.28_to_-0.19 loo_weak=0.61_to_0.66)

</details>
