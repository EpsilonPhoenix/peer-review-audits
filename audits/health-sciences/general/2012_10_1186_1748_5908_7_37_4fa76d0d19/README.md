# Audit Report: Validation of the theoretical domains framework for use in behaviour change and implementation research

## Executive Summary

- **Paper ID:** `10_1186_1748_5908_7_37_4fa76d0d19`
- **Status:** `completed`
- **Authors:** James E. Cane, Denise A O’Connor, Susan Michie
- **Year:** 2012
- **Venue:** Implementation Science
- **Discipline:** Health Sciences
- **DOI:** `10.1186/1748-5908-7-37`
- **PMCID:** `PMC3483008`
- **Paper Type:** `methodological`
- **Identification Strategy:** No causal identification; cross-sectional expert card-sorting validation: open sort analysed with Fuzzy Cluster Analysis (FANNY) and silhouette values, closed sort analysed with Discriminant Content Validation (one-sample t-tests against zero with Hochberg correction) and intraclass correlation coefficients
- **Generated At:** 2026-12-18 01:27:41 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 5 total (5 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 5 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 5 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract (Results) and Results, Step one: identify domains] (Tables: Table 1, Table 2): The original 12-domain Theoretical Domains Framework is refined to 14 domains, based on a 13-cluster open-sort solution with the highest overall average silhouette value of 0.29 plus Knowledge retained from the closed sort.
  > There was good support for a refinement of the framework comprising 14 domains of theoretical
- **`C2`** [Results, Step one: identify domains; Discussion] (Tables: Table 1, Table 2): Beliefs about Capabilities, Beliefs about Consequences, and Motivation and Goals are retained but divided into six new clusters/domains, creating the new domains Optimism, Reinforcement, Intentions, and Goals (marked * in Table 1).
  > into two domains of ‘Intentions’ and ‘Goals’ was indicated by both the closed and open sort task results and
- **`C3`** [Results, Step one: identify domains; Discussion] (Tables: Table 1, Table 2): The original Nature of the Behaviours domain is dropped from the refined framework because it was not represented by any single open-sort cluster and only one construct was assigned to it in the closed sort.
  > was removed because it was not represented in the open
- **`C4`** [Results, Step one: identify domains] (Tables: Table 1): Knowledge is retained despite no open-sort cluster representing it, and the three clusters remaining below 0.25 silhouette (Environmental Context and Resources, Memory, Attention and Decision Processes, Behavioural Regulation) are retained because closed-sort confidence ratings when labels were shown were sufficient to form domains; knowledge constructs had closed-sort confidence ratings >6.32.
  > there was no cluster indicative of the domain of ‘Knowledge’ in the 13 cluster solution, with all constructs from
- **`C5`** [Results, The refined framework; Discussion; Conclusions] (Tables: Table 1, Table 2): The refined framework contains 84 component constructs across the 14 domains (Knowledge 3, Skills 7, Social/Professional Role and Identity 9, Beliefs about Capabilities 8, Optimism 4, Beliefs about Consequences 5, Reinforcement 7, Intentions 3, Goals 6, Memory, Attention and Decision Processes 5, Environmental Context and Resources 6, Social Influences 11, Emotions 7, Behavioural Regulation 3), reduced from 112 unique constructs with 34 removed and six constructs allocated to more than one domain.
  > The refined framework contains 14 domains and 84

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 5)

### [HIGH] Average silhouette of 0.29 is weak by the paper's own cutoffs but is presented as good support (`tkt_2d850c54ef2b`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The abstract describes good support for the refined framework and cites an average silhouette value of 0.29, and the Results call the 13-cluster solution the most appropriate fit at that value. Yet the Methods section explains that values above 0.70 show a strong structure, values below 0.50 show a weak structure, and values below 0.25 show little evidence for a reliable structure. By those stated standards, 0.29 is weak. Four of the 13 clusters were initially below 0.25 and three remained below 0.25 after low-scoring items were removed, yet those domains were retained. The closed-sort results may still point the same way, but the silhouette result alone is weak evidence, not good support.

**Evidence Anchors:**
- **Location:** Abstract, Results (`text`)
> Results: There was good support for a refinement of the framework comprising 14 domains of theoretical
- **Location:** Methods, Data analysis (open sort) (`text`)
> structure, whilst average silhouette values below 0.50 indicate weak structures and silhouette values <0.25 indicate that there is little evidence for any reliable structure
- **Location:** Results, Step one: identify domains (`text`)
> revealed the 13-cluster solution to be the most appropriate fit, achieving the highest overall average silhouette value of 0.29 (Figure 2 shows the relative overall
- **Location:** Results, Step one: identify domains (`text`)
> each. Four of the 13 clusters showed low average silhouette values (<0.25), one of the clusters arising from the

**Math / Logic Trace:**

Chosen solution = 0.29. Paper's own thresholds: strong > 0.70; weak < 0.50; little evidence < 0.25. Since 0.29 < 0.50 and 0.29 is not > 0.70, the chosen solution falls in the weak band by the authors' cited criteria. The abstract's 'good support' framing and the retained clusters below 0.25 (four initially, three after item removal) are not reconciled with those cutoffs.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The abstract describes good support for the refined framework and cites an average silhouette value of 0.29, and the Results call the 13-cluster solution the most appropriate fit at that value. Yet the Methods section explains that values above 0.70 show a strong structure, values below 0.50 show a weak structure, and values below 0.25 show little evidence for a reliable structure. By those stated standards, 0.29 is weak. Four of the 13 clusters were initially below 0.25 and three remained below 0.25 after low-scoring items were removed, yet those domains were retained. The closed-sort results may still point the same way, but the silhouette result alone is weak evidence, not good support.
  - **Anchor (Abstract, Results, `text`):**
    > Results: There was good support for a refinement of the framework comprising 14 domains of theoretical
  - **Anchor (Methods, Data analysis (open sort), `text`):**
    > structure, whilst average silhouette values below 0.50 indicate weak structures and silhouette values <0.25 indicate that there is little evidence for any reliable structure
  - **Anchor (Results, Step one: identify domains, `text`):**
    > revealed the 13-cluster solution to be the most appropriate fit, achieving the highest overall average silhouette value of 0.29 (Figure 2 shows the relative overall
  - **Anchor (Results, Step one: identify domains, `text`):**
    > each. Four of the 13 clusters showed low average silhouette values (<0.25), one of the clusters arising from the
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** The numeric comparison is correct that 0.29 is below the cited 0.50 weak-structure cutoff, but the ticket's spin conclusion is overstated and omits qualifications already in the paper. The authors do not present 0.29 as a strong absolute structure: they call the 13-cluster solution the most appropriate only in the relative sense of achieving the highest value among the solutions examined, explicitly describe the retained low clusters as showing relatively weak formations in the open sort, and repeat in the Discussion that two domains showed weak clustering. Retention of those domains and of Knowledge is justified in the text by closed-sort results when domain labels were apparent, not by silhouette alone. In the Discussion the 'good support' sentence is explicitly based on using both open and closed sort tasks, whose results are stated to have generally replicated the original framework. By isolating the silhouette value from that combined-methods basis and from the authors' repeated weak-cluster caveats, the ticket overstates a transparently reported weak-but-relative result as misleading spin.
  - **Anchor (Results, Step one: identify domains, `text`):**
    > revealed the 13-cluster solution to be the most appropriate fit, achieving the highest overall average silhouette value of 0.29 (Figure 2 shows the relative overall
  - **Anchor (Results, Step one: identify domains, `text`):**
    > these clusters showed relatively weak cluster formations
  - **Anchor (Results, Step one: identify domains, `text`):**
    > in the open sort, the confidence ratings in the closed sort
  - **Anchor (Results, Step one: identify domains, `text`):**
    > indicated that when the domain labels were apparent the
  - **Anchor (Results, Step one: identify domains, `text`):**
    > confidence ratings of allocated constructs were sufficient
  - **Anchor (Discussion, `text`):**
    > tasks generally replicated the original framework, which
  - **Anchor (Discussion, `text`):**
    > Two domains showed weak clustering: ‘Environmental
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `DEFENDED`
  - **Rationale:** Defended on new grounds answering each meta-reviewer pillar, without repeating the R1 trace. (1) Abstract scope mismatch the challenge does not address: the abstract pairs '(average silhouette value 0.29)' directly with the 14-domain list beginning with Knowledge, yet the value came from a 13-cluster solution and Results state there was no Knowledge cluster, with all other knowledge-related constructs below 0.23, so 0.29 does not even cover the 14th domain as abstracted; Discussion caveats cited by the meta-reviewer do not cure that abstract pairing. (2) The caveat the challenge relies on is itself incomplete: Discussion lists only two weak-clustering domains (Environmental Context and Resources and Behavioural Regulation), whereas Results state three clusters remained below 0.25 after low items were removed, including Memory, Attention, and Decision Processes; the new verification also shows the selective post-removal average across the remaining 10 domains, 0.47, is still below the paper's 0.50 weak-structure cutoff. (3) The closed-sort justification is not uniform for the retained weak domains: for Behavioural Regulation the paper reports low congruence (<27%), low ICCs (0.07 to 0.25), and only two of the original ten constructs rated as belonging, which does not support a blanket sufficient/consistently-assigned justification. The relative-ranking point in the body is conceded, but it does not invalidate the abstract-level presentation, the omitted third weak cluster, or the weak closed-sort metrics for Behavioural Regulation.
  - **Anchor (Abstract, Results, `text`):**
    > (average silhouette value 0.29): ‘Knowledge’, ‘Skills’, ‘Social/Professional Role and Identity’
  - **Anchor (Results, Step one: identify domains, `text`):**
    > there was no cluster indicative of the domain of ‘Knowledge’ in the 13 cluster solution, with all constructs from
  - **Anchor (Results, Step one: identify domains, `text`):**
    > ‘Procedural Knowledge’ attained a silhouette value equal to or greater than 0.25 (all other knowledge-related constructs <0.23)
  - **Anchor (Methods, Data analysis (open sort), `text`):**
    > average cluster silhouette values greater than 0.70 indicate a strong structure, whilst average silhouette values below 0.50 indicate weak structures
  - **Anchor (Results, Step one: identify domains, `text`):**
    > with the average silhouette value across these 10 domains equal to 0.47
  - **Anchor (Results, Step one: identify domains, `text`):**
    > Three clusters remained with silhouettes below 0.25, ‘Environmental Context and Resources’, ‘Memory, Attention, and Decision Processes’, and ‘Behavioural Regulation’
  - **Anchor (Discussion, `text`):**
    > Two domains showed weak clustering: ‘Environmental Context and Resources’ and ‘Behavioural Regulation’
  - **Anchor (Results, Step two: establish domain content, `text`):**
    > showed both low congruence between the original constructs and those assigned to these domains (<27%) and low ICCs (0.07 to 0.25)
  - **Anchor (Results, Step two: establish domain content, `text`):**
    > ‘Behavioural Regulation’ only had two constructs out of the original ten (Self-monitoring, and Action planning) that were rated as belonging to the domain
  - **Verification Command (`analysis`):** `python3 -c 'chosen=0.29; post_removal_avg=0.47; weak=0.50; strong=0.70; print(f"chosen={chosen} below_weak_cutoff={chosen<weak} at_or_above_strong={chosen>=strong}"); print(f"post_removal_10_domain_avg={post_removal_avg} below_weak_cutoff={post_removal_avg<weak}"); results_below=["Environmental Context and Resources","Memory, Attention, and Decision Processes","Behavioural Regulation"]; discussion_weak=["Environmental Context and Resources","Behavioural Regulation"]; print(f"results_below_0.25_count={len(results_below)}"); print(f"discussion_weak_count={len(discussion_weak)}"); print(f"omitted_in_discussion={sorted(set(results_below)-set(discussion_weak))}")'` (exit `0` — chosen=0.29 below_weak_cutoff=True at_or_above_strong=False; post_removal_10_domain_avg=0.47 below_weak_cutoff=True; results_below_0.25_count=3; discussion_weak_count=2; omitted_in_discussion=['Memory, Attention, and Decision Processes'])
- **R4 — `meta_reviewer` (muse-ember-1.1-max):** `DEFENDED` → `CONSENSUS_FLAW`
  - **Rationale:** The numeric core is undisputed and now decisively reinforced. The chosen 13-cluster solution scored 0.29, and even the selective average after low-scoring items were removed across the remaining 10 domains was 0.47; both are below the paper's own 0.50 cutoff for a weak structure and well below 0.70 for a strong structure. The Round 2 challenge correctly notes that 0.29 was the highest relative value among the solutions examined and that the Results and Discussion mention weak clusters, but those points do not cure the presentation flaw. First, the abstract pairs '(average silhouette value 0.29)' directly with the 14-domain list beginning with Knowledge, yet that value came from a 13-cluster solution, Results state there was no Knowledge cluster, and all other knowledge-related constructs were below 0.23, so the abstracted metric does not cover the 14th domain as presented. Second, the Discussion caveat relied on in Round 2 is incomplete: it lists only two weak-clustering domains, whereas Results state three clusters remained below 0.25 after removal, including Memory, Attention, and Decision Processes. Third, the closed-sort justification is not uniform for a retained weak domain: Behavioural Regulation is reported at low congruence (<27%) and low ICCs (0.07 to 0.25), with only two of the original ten constructs rated as belonging, contrary to a blanket claim of consistent assignment. The body caveats therefore do not reconcile the abstract's 'good support' framing with the paper's own cutoffs, the omitted third weak cluster, or the weak closed-sort metrics for Behavioural Regulation. The spin claim is conclusively established at the abstract/Discussion presentation level.
  - **Anchor (Abstract, Results, `text`):**
    > Results: There was good support for a refinement of the framework comprising 14 domains of theoretical
  - **Anchor (Abstract, Results, `text`):**
    > (average silhouette value 0.29): ‘Knowledge’, ‘Skills’, ‘Social/Professional Role and Identity’
  - **Anchor (Methods, Data analysis (open sort), `text`):**
    > average cluster silhouette values greater than 0.70 indicate a strong structure, whilst average silhouette values below 0.50 indicate weak structures
  - **Anchor (Results, Step one: identify domains, `text`):**
    > revealed the 13-cluster solution to be the most appropriate fit, achieving the highest overall average silhouette value of 0.29 (Figure 2 shows the relative overall
  - **Anchor (Results, Step one: identify domains, `text`):**
    > there was no cluster indicative of the domain of ‘Knowledge’ in the 13 cluster solution, with all constructs from
  - **Anchor (Results, Step one: identify domains, `text`):**
    > ‘Procedural Knowledge’ attained a silhouette value equal to or greater than 0.25 (all other knowledge-related constructs <0.23)
  - **Anchor (Results, Step one: identify domains, `text`):**
    > with the average silhouette value across these 10 domains equal to 0.47
  - **Anchor (Results, Step one: identify domains, `text`):**
    > Three clusters remained with silhouettes below 0.25, ‘Environmental Context and Resources’, ‘Memory, Attention, and Decision Processes’, and ‘Behavioural Regulation’
  - **Anchor (Discussion, `text`):**
    > Two domains showed weak clustering: ‘Environmental Context and Resources’ and ‘Behavioural Regulation’
  - **Anchor (Results, Step two: establish domain content, `text`):**
    > showed both low congruence between the original constructs and those assigned to these domains (<27%) and low ICCs (0.07 to 0.25)
  - **Anchor (Results, Step two: establish domain content, `text`):**
    > ‘Behavioural Regulation’ only had two constructs out of the original ten (Self-monitoring, and Action planning) that were rated as belonging to the domain
  - **Verification Command (`analysis`):** `python3 -c 'chosen=0.29; post_removal_avg=0.47; weak=0.50; strong=0.70; print(f"chosen={chosen} below_weak_cutoff={chosen<weak} at_or_above_strong={chosen>=strong}"); print(f"post_removal_10_domain_avg={post_removal_avg} below_weak_cutoff={post_removal_avg<weak}"); results_below=["Environmental Context and Resources","Memory, Attention, and Decision Processes","Behavioural Regulation"]; discussion_weak=["Environmental Context and Resources","Behavioural Regulation"]; print(f"results_below_0.25_count={len(results_below)}"); print(f"discussion_weak_count={len(discussion_weak)}"); print(f"omitted_in_discussion={sorted(set(results_below)-set(discussion_weak))}")'` (exit `0` — chosen=0.29 below_weak_cutoff=True at_or_above_strong=False; post_removal_10_domain_avg=0.47 below_weak_cutoff=True; results_below_0.25_count=3; discussion_weak_count=2; omitted_in_discussion=['Memory, Attention, and Decision Processes'])

### [HIGH] 82% power claim uses an uncorrected test, not the Hochberg-corrected decisions actually used (`tkt_dccc8590e77c`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `multiple_comparisons`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** To justify the closed-sort sample size, the paper reports sufficient post-hoc power (82%) with 18 participants to detect a mean confidence rating of 1.53 in a one-tailed test at the 0.05 level. But constructs were actually included only if they reached p < 0.05 after Hochberg correction within each domain, and Table 1 confirms that within-domain correction. Each domain tests the 112 constructs, so the first Hochberg threshold is much stricter than 0.05. For the same effect size, power at that first-step threshold is only about 15%, not 82%. Later Hochberg thresholds are less strict for larger ranked p-values, so 15% describes the hardest step rather than every item, but the quoted 82% does not describe the corrected procedure that was actually used to build the framework. The power figure was also calculated after seeing the pooled average rating.

**Evidence Anchors:**
- **Location:** Results, Sample size suitability and open sort pattern concordance (`text`)
> that there was sufficient power (82%) with the final sample size of 18 to detect a mean rating of 1.53 (SD = 2.42,
- **Location:** Results, Sample size suitability and open sort pattern concordance (`text`)
> t-test with α = 0.05. The mean rating used in the power
- **Location:** Methods, Data analysis (closed sort) (`text`)
> (p < 0.05) following the adoption of Hochberg’s correction [45] (see [29,35] for similar methods). Hochberg’s
- **Location:** Table 1 footnote (`text`)
> Key: a = after applying Hochberg’s correction for multiple comparisons within each domain, b - Chars. of outcome expect. = Characteristics of outcome

**Math / Logic Trace:**

d = 1.53/2.42 = 0.632. With n = 18, one-tailed noncentral-t power at alpha = 0.05 is 0.823, matching the claim. Inclusion, however, required Hochberg correction within each domain over 112 construct tests per domain; the smallest-p Hochberg threshold is 0.05/112 = 0.000446, at which power for d = 0.632 is 0.146. Hochberg thresholds increase with p-value rank, so this is the first-step value, but it proves the uncorrected 82% figure cannot be read as power for the corrected inclusion rule.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** To justify the closed-sort sample size, the paper reports sufficient post-hoc power (82%) with 18 participants to detect a mean confidence rating of 1.53 in a one-tailed test at the 0.05 level. But constructs were actually included only if they reached p < 0.05 after Hochberg correction within each domain, and Table 1 confirms that within-domain correction. Each domain tests the 112 constructs, so the first Hochberg threshold is much stricter than 0.05. For the same effect size, power at that first-step threshold is only about 15%, not 82%. Later Hochberg thresholds are less strict for larger ranked p-values, so 15% describes the hardest step rather than every item, but the quoted 82% does not describe the corrected procedure that was actually used to build the framework. The power figure was also calculated after seeing the pooled average rating.
  - **Anchor (Results, Sample size suitability and open sort pattern concordance, `text`):**
    > that there was sufficient power (82%) with the final sample size of 18 to detect a mean rating of 1.53 (SD = 2.42,
  - **Anchor (Results, Sample size suitability and open sort pattern concordance, `text`):**
    > t-test with α = 0.05. The mean rating used in the power
  - **Anchor (Methods, Data analysis (closed sort), `text`):**
    > (p < 0.05) following the adoption of Hochberg’s correction [45] (see [29,35] for similar methods). Hochberg’s
  - **Anchor (Table 1 footnote, `text`):**
    > Key: a = after applying Hochberg’s correction for multiple comparisons within each domain, b - Chars. of outcome expect. = Characteristics of outcome
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently reproduced the reviewer's calculation: with n = 18, mean 1.53 and SD 2.42, d = 0.632 and one-tailed power at uncorrected alpha = 0.05 is 0.823, matching the reported 82%. Actual construct inclusion, however, required p < 0.05 after Hochberg correction, applied within each domain, and Table 1 confirms that within-domain correction. Each domain family comprises the 112 construct-by-domain tests, so the first Hochberg threshold is 0.05/112 = 0.000446, at which power for the same effect is about 0.146. The ticket correctly caveats that later Hochberg ranks have less strict thresholds, so 15% is the hardest first-step value rather than the power for every ranked item; that caveat does not rescue the quoted 82%, which describes only the uncorrected test, not the corrected inclusion procedure used to build the framework. No Hochberg-based power calculation or defence appears in the Discussion or limitations, and the figure is also post-hoc, based on the pooled mean rating observed in the closed-sort data.
  - **Anchor (Results, Sample size suitability and open sort pattern concordance, `text`):**
    > Post-hoc power analysis for the closed sort task revealed
  - **Anchor (Results, Sample size suitability and open sort pattern concordance, `text`):**
    > that there was sufficient power (82%) with the final sample size of 18 to detect a mean rating of 1.53 (SD = 2.42,
  - **Anchor (Results, Sample size suitability and open sort pattern concordance, `text`):**
    > t-test with α = 0.05. The mean rating used in the power
  - **Anchor (Methods, Data analysis (closed sort), `text`):**
    > (p < 0.05) following the adoption of Hochberg’s correction [45] (see [29,35] for similar methods). Hochberg’s
  - **Anchor (Table 1 footnote, `text`):**
    > Key: a = after applying Hochberg’s correction for multiple comparisons within each domain, b - Chars. of outcome expect. = Characteristics of outcome

### [MEDIUM] Table 1 open-sort clusters list only 103 of the 112 constructs (`tkt_3adbe8efbcf9`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The study sorted 112 unique constructs, and Table 1 is said to present the full hard allocation from the 13-cluster solution, with each construct placed in only one cluster. Counting the entries in Table 1's open-sort cluster column gives 103 unique constructs across the 13 clusters (7 + 16 + 6 + 5 + 5 + 7 + 8 + 7 + 7 + 12 + 10 + 7 + 6). Nine constructs are missing, so their cluster assignments cannot be checked from Table 1. The final framework table itself adds up correctly, so this is a reporting gap rather than a change to the final list.

**Evidence Anchors:**
- **Location:** Methods, Materials (`text`)
> There were 112 unique constructs (see Additional file 1),
- **Location:** Results, Step one: identify domains (`text`)
> 13-cluster solution, whereby each construct is allocated
- **Location:** Results, Step one: identify domains (`text`)
> to only one domain, is presented in Table 1 next to
- **Location:** Table 1, open-sort clusters column (`table`)
> Open Sort Task construct clusters

**Math / Logic Trace:**

Table 1 open-sort clusters contain 7+16+6+5+5+7+8+7+7+12+10+7+6 = 103 entries, all unique. The paper states 112 unique constructs were sorted and the hard 13-cluster allocation in Table 1 allocates each construct to only one domain. 112 - 103 = 9 constructs are not listed in any open-sort cluster in Table 1.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The study sorted 112 unique constructs, and Table 1 is said to present the full hard allocation from the 13-cluster solution, with each construct placed in only one cluster. Counting the entries in Table 1's open-sort cluster column gives 103 unique constructs across the 13 clusters (7 + 16 + 6 + 5 + 5 + 7 + 8 + 7 + 7 + 12 + 10 + 7 + 6). Nine constructs are missing, so their cluster assignments cannot be checked from Table 1. The final framework table itself adds up correctly, so this is a reporting gap rather than a change to the final list.
  - **Anchor (Methods, Materials, `text`):**
    > There were 112 unique constructs (see Additional file 1),
  - **Anchor (Results, Step one: identify domains, `text`):**
    > 13-cluster solution, whereby each construct is allocated
  - **Anchor (Results, Step one: identify domains, `text`):**
    > to only one domain, is presented in Table 1 next to
  - **Anchor (Table 1, open-sort clusters column, `table`):**
    > Open Sort Task construct clusters
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently counted the open-sort column across the three parsed parts of Table 1: 103 unique constructs are listed across the 13 clusters (7 + 16 + 6 + 5 + 5 + 7 + 8 + 7 + 7 + 12 + 10 + 7 + 6). The paper states that 112 unique constructs were sorted and that the hard 13-cluster allocation, in which each construct is allocated to only one domain, is presented in Table 1. No text, footnote, or Discussion passage states that nine constructs were filtered out of that column. The refined-framework counts in Table 2 sum correctly to 84 placements, but that separate table does not cure the missing nine open-sort assignments in Table 1. The ticket is therefore confirmed as a minor reporting gap.
  - **Anchor (Methods, Materials, `text`):**
    > There were 112 unique constructs (see Additional file 1),
  - **Anchor (Results, Step one: identify domains, `text`):**
    > 13-cluster solution, whereby each construct is allocated
  - **Anchor (Results, Step one: identify domains, `text`):**
    > to only one domain, is presented in Table 1 next to
  - **Anchor (Table 1, open-sort clusters column, `table`):**
    > Open Sort Task construct clusters

### [LOW] Cluster-membership counts sum to 114 for 112 constructs (`tkt_25a7510b7e66`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper divides the 112 sorted constructs into 74 strongly tied to one cluster, a further 32 moderately tied to one cluster, and eight split across clusters. If those are separate groups they add to 114, two more than the 112 items sorted. If the eight split items were meant to be part of the 32, then only 106 of the 112 items are accounted for. Either way the printed breakdown does not add up, although this reporting error does not by itself change the final domain list.

**Evidence Anchors:**
- **Location:** Results, Step two: establish domain content (`text`)
> revealed that the majority of constructs (74/112) were
- **Location:** Results, Step two: establish domain content (`text`)
> Additional file 5). A further 32 constructs showed moderately high associations with one cluster (memberships
- **Location:** Results, Step two: establish domain content (`text`)
> other clusters. Only eight constructs had the greatest

**Math / Logic Trace:**

Disjoint reading: 74 + 32 + 8 = 114 > 112. Subset reading (eight split inside the 32): 74 + 32 = 106 < 112, leaving six constructs unclassified. The three counts as printed cannot partition the stated total of 112 constructs under either reading.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper divides the 112 sorted constructs into 74 strongly tied to one cluster, a further 32 moderately tied to one cluster, and eight split across clusters. If those are separate groups they add to 114, two more than the 112 items sorted. If the eight split items were meant to be part of the 32, then only 106 of the 112 items are accounted for. Either way the printed breakdown does not add up, although this reporting error does not by itself change the final domain list.
  - **Anchor (Results, Step two: establish domain content, `text`):**
    > revealed that the majority of constructs (74/112) were
  - **Anchor (Results, Step two: establish domain content, `text`):**
    > Additional file 5). A further 32 constructs showed moderately high associations with one cluster (memberships
  - **Anchor (Results, Step two: establish domain content, `text`):**
    > other clusters. Only eight constructs had the greatest
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in Results, Step two, with no overlapping-category or residual-category explanation in the surrounding text, Discussion, footnotes, or tables. As printed, the three membership groups cannot account for the 112 constructs: if they are separate groups, 74 + 32 + 8 = 114, two more than the total; if the eight split constructs are a subset of the further 32, then 74 + 32 = 106 are accounted for and six constructs are left unexplained, even though any unexplained low-membership remainder would itself be split across clusters, contradicting the 'only eight' split description. No valid defence reconciles the printed breakdown. This is a minor reporting inconsistency and does not by itself change the final domain list.
  - **Anchor (Results, Step two: establish domain content, `text`):**
    > revealed that the majority of constructs (74/112) were
  - **Anchor (Results, Step two: establish domain content, `text`):**
    > Additional file 5). A further 32 constructs showed moderately high associations with one cluster (memberships
  - **Anchor (Results, Step two: establish domain content, `text`):**
    > values between 28% to 79%), with the remaining proportion of memberships for these constructs spread over
  - **Anchor (Results, Step two: establish domain content, `text`):**
    > other clusters. Only eight constructs had the greatest

### [LOW] Mean number of groups per open-sort participant (13.59) is impossible for n = 19 whole-number counts (`tkt_e7ac79ee5c89`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `grim_failure`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Nineteen experts completed the open sort, and each person created a whole number of groups. The paper reports an average of 13.59 groups per person. That average would require 258.21 groups in total, which is impossible: 258 groups give an average of 13.58 and 259 groups give 13.63. This is a descriptive reporting error; it does not change the range of cluster solutions that was examined.

**Evidence Anchors:**
- **Location:** Results, participant numbers (`text`)
> 19 the open sort task. All participants indicated that they
- **Location:** Results, Step one: identify domains (`text`)
> 13.59 (SD = 3.61) groups. To identify the optimal fit for

**Math / Logic Trace:**

A mean reported as 13.59 to two decimal places must lie in [13.585, 13.595). Multiplied by n = 19 this is [258.115, 258.305), which contains no integer total. Group counts per participant are integers, so no dataset of 19 participants can produce the reported mean.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Nineteen experts completed the open sort, and each person created a whole number of groups. The paper reports an average of 13.59 groups per person. That average would require 258.21 groups in total, which is impossible: 258 groups give an average of 13.58 and 259 groups give 13.63. This is a descriptive reporting error; it does not change the range of cluster solutions that was examined.
  - **Anchor (Results, participant numbers, `text`):**
    > 19 the open sort task. All participants indicated that they
  - **Anchor (Results, Step one: identify domains, `text`):**
    > 13.59 (SD = 3.61) groups. To identify the optimal fit for
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** The number of groups created by each open-sort participant is a whole number of boxes/groups, and the text states that 19 participants completed the open sort and that matrices from all 19 were included in the final analysis. A mean reported as 13.59 must lie in [13.585, 13.595); multiplied by 19 this is [258.115, 258.305), which contains no whole-number total. In particular, 258 groups give 13.58 and 259 groups give 13.63 after rounding to two decimal places. No alternative denominator or weighting is stated in the text, Discussion, or footnotes. This is a genuine but minor descriptive reporting error.
  - **Anchor (Results, participant numbers, `text`):**
    > 19 the open sort task. All participants indicated that they
  - **Anchor (Results, Step one: identify domains, `text`):**
    > 13.59 (SD = 3.61) groups. To identify the optimal fit for
  - **Anchor (Results, Sample size suitability and open sort pattern concordance, `text`):**
    > from all 19 participants were included in the final analysis. The overall concordance of sorting patterns was


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
