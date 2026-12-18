# Audit Report: The Behavior Change Technique Taxonomy (v1) of 93 Hierarchically Clustered Techniques: Building an International Consensus for the Reporting of Behavior Change Interventions

## Executive Summary

- **Paper ID:** `10_1007_s12160_013_9486_6_ff2c39f52f`
- **Status:** `in_review`
- **Authors:** Susan Michie, Michelle Angela Richardson, Marie Johnston, Charles Abraham, Jill Francis, Wendy Hardeman, Martin Eccles, James E. Cane, Caroline E Wood
- **Year:** 2013
- **Venue:** Annals of Behavioral Medicine
- **Discipline:** Social Sciences
- **DOI:** `10.1007/s12160-013-9486-6`
- **Paper Type:** `methodological`
- **Identification Strategy:** No causal identification strategy; two-round Delphi-type expert consensus, open-sort grouping with hierarchical cluster analysis and bootstrap AU support, and inter-rater reliability testing using prevalence- and bias-adjusted kappa
- **Generated At:** 2026-12-18 00:19:11 UTC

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
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract Results; Results Step 8; Discussion] (Tables: Table 5, Electronic Supplementary Materials Table 3): BCT Taxonomy v1 contains 93 distinct behavior change techniques clustered into 16 groups.
  > This resulted in 93 BCTs clustered into 16 groups.
- **`C2`** [Abstract Results; Results Steps 5 and 7; Discussion] (Tables: Table 3): Of the 26 BCTs occurring at least five times and therefore assessable for reliability across the two rounds, 23 had adjusted kappas of 0.60 or above.
  > 23 had adjusted Kappas of 0.60 or above.
- **`C3`** [Results Step 6: Investigating hierarchical structure of the BCT list; Figure 1] (Tables: Table 5, Figure 1): The 16-cluster solution was optimal: it had the maximum Dunn Index internal validity (0.57) and greater Figure-of-Merit stability than 2-15 cluster solutions, with negligible gains beyond 16.
  > (.57) was for a 16-cluster solution using hierarchical cluster analysis (see Figure 1), with no
- **`C4`** [Results Step 6; Table 5] (Tables: Table 5): Seven of the 16 clusters (clusters 3, 4, 5, 8, 10, 15 and 16) had Approximately Unbiased (AU) bootstrap values above 95%, indicating strong support, while four clusters had AU values below 90%.
  > clusters (clusters 3, 4, 5, 8, 10, 15, and 16) showed AU values greater than 95%, indicating
- **`C5`** [Discussion; Methods Step 7 (reliability reported only for BCTs observed at least five times)] (Tables: Table 3): Reliability could not be assessed for 62 BCTs occurring with low frequency in the 85 coded intervention descriptions, so reliability evidence covers only the more frequent BCTs.
  > to assess reliability for the 62 BCTs occurring with low frequency in the 85 coded

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_6f7239e745aa` | `sample_drift` | `HIGH` | sec:discussion | max_N=37 | min_analysis_N=14 (-23, -62.2%) | Unexplained sample size drop from 37 (sec:methods_2) to 14 (sec:discussion): drop of 23 observations (62.2%) with no nearby exclusion/attrition explanation. (`n = 37 (sec:methods_2) -> 14 individuals (sec:discussion)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 5)

### [HIGH] Final 93 techniques were not all in the 85 techniques clustered in Figure 1 and Table 5 (`tkt_87d03d3cf560`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The abstract says the result was 93 techniques clustered into 16 groups, but the Figure 1 caption describes a dendrogram for 85 techniques partitioned across 16 clusters. Table 5 cross-references only 85 distinct final-taxonomy numbers and uses number 14.10 for two different clustered items in different clusters. Eight final numbers in the full taxonomy, 2.7, 10.5, 10.6, 10.7, 10.8, 10.10, 12.5 and 12.6, never appear in Table 5. Seven of them are the Step 8 additions and the split of Incentive into five items, which happened after the Step 6 clustering. Those final techniques were therefore not themselves items sorted by participants, and the Step 6 support values do not describe the expanded final group compositions.

**Evidence Anchors:**
- **Location:** Abstract, Results (`text`, file `parsed/paper.md`)
> This resulted in 93 BCTs clustered into 16 groups.
- **Location:** Figure 1 caption (`text`, file `parsed/paper.md`)
> Results of Hierarchical Cluster Analysis (step 6): Dendrogram for 85 Behavior Change
- **Location:** Figure 1 caption (`text`, file `parsed/paper.md`)
> Techniques (BCTs) partitioned across 16 clusters
- **Location:** Results Step 8 (`text`, file `parsed/paper.md`)
> Feedback from study team members, led to the addition of three BCTs, the division
- **Location:** Table 5, cluster 1 Scheduled Consequences (`text`, file `parsed/paper.md`)
> Negative reinforcement [14.10]
- **Location:** Table 5, cluster 2 Reward & Threat (`text`, file `parsed/paper.md`)
> Anticipation of future rewards or removal of punishment [14.10]
- **Location:** Electronic Supplementary Materials Table 2, Step 8 (`text`, file `parsed/paper.md`)
> Material reward (outcome)
- **Location:** Electronic Supplementary Materials Table 2, Step 8 (`text`, file `parsed/paper.md`)
> Feedback on outcome(s) of behavior
- **Location:** Electronic Supplementary Materials Table 2, Step 8 (`text`, file `parsed/paper.md`)
> Adding objects to environment
- **Location:** Electronic Supplementary Materials Table 2, Step 8, Incentive split (`text`, file `parsed/paper.md`)
> Split into Material

**Math / Logic Trace:**

Figure 1 is explicitly for 85 clustered techniques. Expanding the one Table 5 entry printed as '2.1 and 2.5' gives 86 bracket tokens from 85 entries, but 14.10 appears for both Negative reinforcement in cluster 1 and Anticipation of future rewards or removal of punishment in cluster 2, leaving 85 unique final-taxonomy numbers in Table 5. The final taxonomy group sizes in Electronic Supplementary Materials Table 3 sum to 93, and the final numbers absent from Table 5 are 2.7, 10.5, 10.6, 10.7, 10.8, 10.10, 12.5 and 12.6 (8 numbers). Step 8 in the supplementary table lists Material reward (outcome), Feedback on outcome(s) of behavior and Adding objects to environment as additions and Incentive as split into five items, i.e. 3 additions plus 4 net new incentive numbers = 7 of the 8 missing numbers, created after Step 6 clustering.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The abstract says the result was 93 techniques clustered into 16 groups, but the Figure 1 caption describes a dendrogram for 85 techniques partitioned across 16 clusters. Table 5 cross-references only 85 distinct final-taxonomy numbers and uses number 14.10 for two different clustered items in different clusters. Eight final numbers in the full taxonomy, 2.7, 10.5, 10.6, 10.7, 10.8, 10.10, 12.5 and 12.6, never appear in Table 5. Seven of them are the Step 8 additions and the split of Incentive into five items, which happened after the Step 6 clustering. Those final techniques were therefore not themselves items sorted by participants, and the Step 6 support values do not describe the expanded final group compositions.
  - **Anchor (Abstract, Results, `text`, `parsed/paper.md`):**
    > This resulted in 93 BCTs clustered into 16 groups.
  - **Anchor (Figure 1 caption, `text`, `parsed/paper.md`):**
    > Results of Hierarchical Cluster Analysis (step 6): Dendrogram for 85 Behavior Change
  - **Anchor (Figure 1 caption, `text`, `parsed/paper.md`):**
    > Techniques (BCTs) partitioned across 16 clusters
  - **Anchor (Results Step 8, `text`, `parsed/paper.md`):**
    > Feedback from study team members, led to the addition of three BCTs, the division
  - **Anchor (Table 5, cluster 1 Scheduled Consequences, `text`, `parsed/paper.md`):**
    > Negative reinforcement [14.10]
  - **Anchor (Table 5, cluster 2 Reward & Threat, `text`, `parsed/paper.md`):**
    > Anticipation of future rewards or removal of punishment [14.10]
  - **Anchor (Electronic Supplementary Materials Table 2, Step 8, `text`, `parsed/paper.md`):**
    > Material reward (outcome)
  - **Anchor (Electronic Supplementary Materials Table 2, Step 8, `text`, `parsed/paper.md`):**
    > Feedback on outcome(s) of behavior
  - **Anchor (Electronic Supplementary Materials Table 2, Step 8, `text`, `parsed/paper.md`):**
    > Adding objects to environment
  - **Anchor (Electronic Supplementary Materials Table 2, Step 8, Incentive split, `text`, `parsed/paper.md`):**
    > Split into Material
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. Figure 1 is explicitly a dendrogram for 85 BCTs partitioned across 16 clusters, and Table 5 contains 85 bracketed entries (86 number tokens after expanding '2.1 and 2.5') covering only 85 unique final-taxonomy numbers because 14.10 is used for both Negative reinforcement in cluster 1 and Anticipation of future rewards or removal of punishment in cluster 2. Eight final numbers (2.7, 10.5, 10.6, 10.7, 10.8, 10.10, 12.5, 12.6) never appear in Table 5, while the final group sizes sum to 93. The authors do disclose the sequence in the body and supplement (Step 6 clustering is reported before the Step 8 additions and Incentive split, and Electronic Supplementary Materials Table 2 tracks those Step 8 changes), which mitigates any suggestion of concealment. That disclosure does not cure the central claim, however: the title, abstract ('93 BCTs clustered into 16 groups') and Discussion present all 93 final techniques as the clustered product, although the Step 8 additions and split descendants were created after the open sort and were placed into pre-existing clusters by the study team rather than sorted by participants. The Step 6 AU values therefore describe the pre-expansion compositions, not the final expanded groups (notably Reward & Threat, Antecedents and Feedback & Monitoring). The duplicated 14.10 cross-reference also has no sequence-based explanation, since final 14.10 is Remove punishment, defined to include Negative reinforcement. The flaw is therefore confirmed as a major overstatement of what was empirically clustered, albeit one whose timing is visible in the full text and supplement.
  - **Anchor (Abstract, Results, `text`, `parsed/paper.md`):**
    > This resulted in 93 BCTs clustered into 16 groups.
  - **Anchor (Figure 1 caption, `text`, `parsed/paper.md`):**
    > Results of Hierarchical Cluster Analysis (step 6): Dendrogram for 85 Behavior Change
  - **Anchor (Figure 1 caption, `text`, `parsed/paper.md`):**
    > Techniques (BCTs) partitioned across 16 clusters
  - **Anchor (Results Step 8, `text`, `parsed/paper.md`):**
    > Feedback from study team members, led to the addition of three BCTs, the division
  - **Anchor (Table 5, cluster 1 Scheduled Consequences, `text`, `parsed/paper.md`):**
    > Negative reinforcement [14.10]
  - **Anchor (Table 5, cluster 2 Reward & Threat, `text`, `parsed/paper.md`):**
    > Anticipation of future rewards or removal of punishment [14.10]
  - **Anchor (Electronic Supplementary Materials Table 2, Step 8, `text`, `parsed/paper.md`):**
    > Material reward (outcome)
  - **Anchor (Electronic Supplementary Materials Table 2, Step 8, Incentive split, `text`, `parsed/paper.md`):**
    > Split into Material
  - **Anchor (Electronic Supplementary Materials Table 3, final BCT 14.10, `text`, `parsed/paper.md`):**
    > ### 14.10 Remove punishment

### [MEDIUM] First Delphi round: removing 4, splitting 4 techniques into pairs, and adding 1 to 73 should give 74, not the stated 70 (`tkt_be3109940968`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Results Step 2, 21 techniques were judged satisfactory and 73 required further consideration. The paper then says that of the 73, four were removed, four were divided, and one was added, 'giving 70 BCTs'. Dividing a technique into two (as shown for each of the four splits in Electronic Supplementary Materials Table 2, for example one technique split into 'Consequences' and 'Antecedents') increases the count by one each time, so the stated changes give 73 - 4 + 4 + 1 = 74, not 70. The gap is exactly four, as if the divisions contributed nothing to the count. This matters because 70 is then used as the size of the list rated in Delphi Round 2 (Table 2: 38 satisfactory + 32 requiring consideration), and the Step 3 total (63 + 21 = 84) and Step 4 total (84 + 2 - 4 = 82) are built on it. Applying the Step 2 changes as described instead gives 88 at the end of Step 3 and 86 after Step 4. Either the Step 2 operation counts, the Round 2 totals, or the stated result of 70 (and the dependent 84 and 82) is misstated, so the pre-clustering list size cannot be reconstructed from the paper as written. The final taxonomy is enumerated separately, so this does not by itself overturn the final list, but it breaks the reported audit trail for how that list was reached.

**Evidence Anchors:**
- **Location:** Results, Step 2: Delphi exercise first round (`text`)
> ‘satisfactory’ and 73 ‘requiring further consideration’. Of the 73 reconsidered BCTs, four
- **Location:** Results, Step 2: Delphi exercise first round (`text`)
> were removed, four were divided, and one BCT was added (see Electronic Supplementary
- **Location:** Results, Step 2: Delphi exercise first round (`text`)
> Materials Table 2 for more details of changes at each step), giving 70 BCTs. During this
- **Location:** Results, Step 3: Delphi exercise second round (`text`)
> to be ‘satisfactory’ and 32 ‘requiring further consideration’. Of the reconsidered BCTs, seven
- **Location:** Results, Step 3: Delphi exercise second round (`text`)
> BCTs judged to be ‘satisfactory’ in the first round, there were 84 BCTs at the end of the

**Math / Logic Trace:**

Expected: 73 reconsidered - 4 removed + 4 divisions x (2 offspring - 1 original) + 1 added = 73 - 4 + 4 + 1 = 74. Stated result: 70. Difference: 74 - 70 = 4, exactly the net gain from the four divisions. Downstream stated chain: Round 2 list 70 (Table 2: 38 + 32 = 70); Step 3: 70 - 7 removed + 21 first-round satisfactory = 84; Step 4: 84 + 2 added - 4 removed = 82. With the expected 74 the downstream totals would be 74 - 7 + 21 = 88 (Step 3) and 88 + 2 - 4 = 86 (Step 4), not 84 and 82. Each of the four Step 2 splits in Electronic Supplementary Materials Table 2 replaces one label with two offspring labels, so a division cannot be count-neutral.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Results Step 2, 21 techniques were judged satisfactory and 73 required further consideration. The paper then says that of the 73, four were removed, four were divided, and one was added, 'giving 70 BCTs'. Dividing a technique into two (as shown for each of the four splits in Electronic Supplementary Materials Table 2, for example one technique split into 'Consequences' and 'Antecedents') increases the count by one each time, so the stated changes give 73 - 4 + 4 + 1 = 74, not 70. The gap is exactly four, as if the divisions contributed nothing to the count. This matters because 70 is then used as the size of the list rated in Delphi Round 2 (Table 2: 38 satisfactory + 32 requiring consideration), and the Step 3 total (63 + 21 = 84) and Step 4 total (84 + 2 - 4 = 82) are built on it. Applying the Step 2 changes as described instead gives 88 at the end of Step 3 and 86 after Step 4. Either the Step 2 operation counts, the Round 2 totals, or the stated result of 70 (and the dependent 84 and 82) is misstated, so the pre-clustering list size cannot be reconstructed from the paper as written. The final taxonomy is enumerated separately, so this does not by itself overturn the final list, but it breaks the reported audit trail for how that list was reached.
  - **Anchor (Results, Step 2: Delphi exercise first round, `text`):**
    > ‘satisfactory’ and 73 ‘requiring further consideration’. Of the 73 reconsidered BCTs, four
  - **Anchor (Results, Step 2: Delphi exercise first round, `text`):**
    > were removed, four were divided, and one BCT was added (see Electronic Supplementary
  - **Anchor (Results, Step 2: Delphi exercise first round, `text`):**
    > Materials Table 2 for more details of changes at each step), giving 70 BCTs. During this
  - **Anchor (Results, Step 3: Delphi exercise second round, `text`):**
    > to be ‘satisfactory’ and 32 ‘requiring further consideration’. Of the reconsidered BCTs, seven
  - **Anchor (Results, Step 3: Delphi exercise second round, `text`):**
    > BCTs judged to be ‘satisfactory’ in the first round, there were 84 BCTs at the end of the
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed independently. Results Step 2 states that of 73 reconsidered techniques, four were removed, four were divided, and one was added, giving 70. Each division shown in Electronic Supplementary Materials Table 2 replaces one technique with two offspring techniques (for example Antecedents and consequences split into Consequences and Antecedents), so each division adds one to the count. The stated changes therefore give 73 - 4 + 4 + 1 = 74, not 70; the gap of four is exactly the net gain from the four divisions. The supplementary Step 2 entries likewise list four removals, four splits into pairs, and one addition (Time out), with no further Step 2 removals that could explain the difference, and I found no defence in the Discussion or elsewhere. The stated 70 is then used for Delphi Round 2 (Table 2: 38 + 32 = 70) and as the base for the Step 3 total of 84 and Step 4 total of 82; with 74 the downstream totals would be 88 and 86. Steps 3 and 4 are internally consistent given 70, so the break in the audit trail originates at Step 2.
  - **Anchor (Results, Step 2: Delphi exercise first round, `text`):**
    > ‘satisfactory’ and 73 ‘requiring further consideration’. Of the 73 reconsidered BCTs, four
  - **Anchor (Results, Step 2: Delphi exercise first round, `text`):**
    > were removed, four were divided, and one BCT was added (see Electronic Supplementary
  - **Anchor (Results, Step 2: Delphi exercise first round, `text`):**
    > Materials Table 2 for more details of changes at each step), giving 70 BCTs. During this
  - **Anchor (Results, Step 3: Delphi exercise second round, `text`):**
    > to be ‘satisfactory’ and 32 ‘requiring further consideration’. Of the reconsidered BCTs, seven
  - **Anchor (Results, Step 3: Delphi exercise second round, `text`):**
    > BCTs judged to be ‘satisfactory’ in the first round, there were 84 BCTs at the end of the

### [LOW] Cluster 15 listed at 95% in Table 5 but counted in text as above 95% (`tkt_5a8714906616`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Results Step 6 the paper says seven clusters, including cluster 15, showed support greater than 95%. Table 5 lists cluster 15, Shaping Knowledge, at 95%, not above 95% as printed. Counting the printed Table 5 values strictly, six clusters are above 95%, six are from 90% to 95% inclusive, and four are below 90%. This overstates the number of strongly supported clusters by one as printed, although it does not change the 16-cluster taxonomy itself.

**Evidence Anchors:**
- **Location:** Results Step 6, paragraph on Table 5 AU values (`text`, file `parsed/paper.md`)
> The final results of the cluster analysis are shown in Table 5. Seven of the 16
- **Location:** Results Step 6, paragraph on Table 5 AU values (`text`, file `parsed/paper.md`)
> clusters (clusters 3, 4, 5, 8, 10, 15, and 16) showed AU values greater than 95%, indicating
- **Location:** Table 5, cluster 15 Shaping Knowledge (`table`, file `parsed/tables/table_7.json`)
> 15. SHAPING KNOWLEDGE | 95 (.003)

**Math / Logic Trace:**

Printed Table 5 AU values for clusters 1-16 are 91, 90, 97, 96, 97, 73, 85, 97, 90, 100, 83, 92, 90, 86, 95, 98. Values strictly greater than 95 as printed are clusters 3, 4, 5, 8, 10 and 16 (6 clusters). Cluster 15 is printed as 95, so it is not above 95 as printed. Values from 90 to 95 inclusive are clusters 1, 2, 9, 12, 13 and 15 (6 clusters), and values below 90 are clusters 6, 7, 11 and 14 (4 clusters), totaling 16.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Results Step 6 the paper says seven clusters, including cluster 15, showed support greater than 95%. Table 5 lists cluster 15, Shaping Knowledge, at 95%, not above 95% as printed. Counting the printed Table 5 values strictly, six clusters are above 95%, six are from 90% to 95% inclusive, and four are below 90%. This overstates the number of strongly supported clusters by one as printed, although it does not change the 16-cluster taxonomy itself.
  - **Anchor (Results Step 6, paragraph on Table 5 AU values, `text`, `parsed/paper.md`):**
    > The final results of the cluster analysis are shown in Table 5. Seven of the 16
  - **Anchor (Results Step 6, paragraph on Table 5 AU values, `text`, `parsed/paper.md`):**
    > clusters (clusters 3, 4, 5, 8, 10, 15, and 16) showed AU values greater than 95%, indicating
  - **Anchor (Table 5, cluster 15 Shaping Knowledge, `table`, `parsed/tables/table_7.json`):**
    > 15. SHAPING KNOWLEDGE | 95 (.003)
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against the printed text and Table 5. Results Step 6 lists cluster 15 among the seven clusters with AU values greater than 95%, but Table 5 prints cluster 15, Shaping Knowledge, at 95 (.003). Counting the printed AU values strictly gives six clusters above 95% (3, 4, 5, 8, 10, 16), six from 90% to 95% inclusive (1, 2, 9, 12, 13, 15), and four below 90% (6, 7, 11, 14). No rounding rule or unrounded AU values are given anywhere: the Table 5 footnote only defines AU and SE, so as published the text overstates the count of strongly supported clusters by one. The impact is minor and does not change the clustering itself.
  - **Anchor (Results Step 6, paragraph on Table 5 AU values, `text`, `parsed/paper.md`):**
    > The final results of the cluster analysis are shown in Table 5. Seven of the 16
  - **Anchor (Results Step 6, paragraph on Table 5 AU values, `text`, `parsed/paper.md`):**
    > clusters (clusters 3, 4, 5, 8, 10, 15, and 16) showed AU values greater than 95%, indicating
  - **Anchor (Table 5, cluster 15 Shaping Knowledge, `table`, `parsed/tables/table_7.json`):**
    > 15. SHAPING KNOWLEDGE | 95 (.003)
  - **Anchor (Table 5 footnote a, `footnote`, `parsed/paper.md`):**
    > a AU = Adjusted Unbiased p-value, SE = Standard Error of AU

### [LOW] Table 4 gives different ranks to words with the same frequency (`tkt_0503564384e2`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Table 4, six words each occur 4 times. Three are labelled rank 8 and the other three are labelled rank 9, although elsewhere in the same table equal frequencies share a rank. Words occurring 3 times are then labelled rank 10, when the next dense rank after the frequency-4 group would be 9. The frequencies themselves are unchanged, so this is a localized labelling error in Table 4 rather than an error in the cluster assignments.

**Evidence Anchors:**
- **Location:** Table 4, frequency 4 group (`table`, file `parsed/tables/table_4.json`)
> 8 | Cognitions | 4
- **Location:** Table 4, frequency 4 group (`table`, file `parsed/tables/table_4.json`)
> 9 | Resources | 4
- **Location:** Table 4, frequency 3 group (`table`, file `parsed/tables/table_4.json`)
> 10 | Commitment | 3
- **Location:** Table 4 footnote (`footnote`, file `parsed/paper.md`)
> Note. Table shows most frequently used words ranked from 1-10

**Math / Logic Trace:**

The distinct frequencies in Table 4 in descending order are 24, 10, 9, 8, 7, 6, 5, 4, 3, which is 9 distinct values. Under the dense ranking used elsewhere in the table (for example both frequency-10 words are rank 2), frequency 4 is the 8th distinct frequency and should be rank 8 for every word with frequency 4, and frequency 3 should be rank 9. The printed table instead assigns frequency 4 words to ranks 8 and 9 and frequency 3 words to rank 10, producing 14 rows whose printed rank does not match their frequency's dense rank.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 4, six words each occur 4 times. Three are labelled rank 8 and the other three are labelled rank 9, although elsewhere in the same table equal frequencies share a rank. Words occurring 3 times are then labelled rank 10, when the next dense rank after the frequency-4 group would be 9. The frequencies themselves are unchanged, so this is a localized labelling error in Table 4 rather than an error in the cluster assignments.
  - **Anchor (Table 4, frequency 4 group, `table`, `parsed/tables/table_4.json`):**
    > 8 | Cognitions | 4
  - **Anchor (Table 4, frequency 4 group, `table`, `parsed/tables/table_4.json`):**
    > 9 | Resources | 4
  - **Anchor (Table 4, frequency 3 group, `table`, `parsed/tables/table_4.json`):**
    > 10 | Commitment | 3
  - **Anchor (Table 4 footnote, `footnote`, `parsed/paper.md`):**
    > Note. Table shows most frequently used words ranked from 1-10
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in Table 4. Six words each occur 4 times, but three are labelled rank 8 and three are labelled rank 9, while words occurring 3 times are labelled rank 10. Elsewhere in the same table equal frequencies share a rank (for example both frequency-10 words are rank 2), which is dense ranking; under that convention frequency 4 is rank 8 for every such word and frequency 3 is rank 9. The Table 4 footnote ('ranked from 1-10') explains why the authors wanted ten rank labels but states no tie-breaking rule that would justify splitting one frequency across two ranks, so the inconsistency stands. The frequencies themselves are unchanged, so this remains a localized labelling error with minor impact.
  - **Anchor (Table 4, frequency 4 group, `table`, `parsed/tables/table_4.json`):**
    > 8 | Cognitions | 4
  - **Anchor (Table 4, frequency 4 group, `table`, `parsed/tables/table_4.json`):**
    > 9 | Resources | 4
  - **Anchor (Table 4, frequency 3 group, `table`, `parsed/tables/table_4.json`):**
    > 10 | Commitment | 3
  - **Anchor (Table 4 footnote, `footnote`, `parsed/paper.md`):**
    > Note. Table shows most frequently used words ranked from 1-10

### [LOW] Prototype step: stated removals (32) disagree with the removal breakdown (5 + 26 = 31) and with the resulting list size (94) (`tkt_3ec68b93701f`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Results Step 1 the paper says the prototype contained 124 behavior change techniques, 32 were removed (five composite techniques and 26 techniques overlapping others with better definitions), one additional technique was added, and this produced a list of 94. Five plus 26 is 31, not 32. Starting from 124, removing the stated 32 and adding one gives 93, not 94; removing the 31 implied by the breakdown and adding one gives the stated 94. The supplementary change-by-change list for this step likewise enumerates 31 removed labels. Because the next step splits a 94-technique list into 21 satisfactory and 73 requiring reconsideration in Table 1, the stated list size of 94 is corroborated and the '32 removed' figure appears to be a localized off-by-one error.

**Evidence Anchors:**
- **Location:** Results, Step 1: Developing the prototype classification system (`text`)
> Of the 124 BCTS in the prototype classification system, 32 were removed: five
- **Location:** Results, Step 1: Developing the prototype classification system (`text`)
> composite BCTs and 26 BCTs overlapping with others were rated to have better definitions.
- **Location:** Results, Step 1: Developing the prototype classification system (`text`)
> and then added to the system. This produced a list of 94 BCTs.

**Math / Logic Trace:**

Breakdown: 5 + 26 = 31, not the stated 32 removed. Total: 124 - 32 + 1 = 93, not the stated list of 94. By contrast 124 - 31 + 1 = 94, matching the stated list and the Step 2 split in Table 1 (21 satisfactory + 73 requiring reconsideration = 94). At least one of the three stated numbers (32 removed, breakdown 5 + 26, list of 94) must be misstated; the breakdown and the list size are mutually consistent, and Electronic Supplementary Materials Table 2 lists 31 removed labels at Step 1.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Results Step 1 the paper says the prototype contained 124 behavior change techniques, 32 were removed (five composite techniques and 26 techniques overlapping others with better definitions), one additional technique was added, and this produced a list of 94. Five plus 26 is 31, not 32. Starting from 124, removing the stated 32 and adding one gives 93, not 94; removing the 31 implied by the breakdown and adding one gives the stated 94. The supplementary change-by-change list for this step likewise enumerates 31 removed labels. Because the next step splits a 94-technique list into 21 satisfactory and 73 requiring reconsideration in Table 1, the stated list size of 94 is corroborated and the '32 removed' figure appears to be a localized off-by-one error.
  - **Anchor (Results, Step 1: Developing the prototype classification system, `text`):**
    > Of the 124 BCTS in the prototype classification system, 32 were removed: five
  - **Anchor (Results, Step 1: Developing the prototype classification system, `text`):**
    > composite BCTs and 26 BCTs overlapping with others were rated to have better definitions.
  - **Anchor (Results, Step 1: Developing the prototype classification system, `text`):**
    > and then added to the system. This produced a list of 94 BCTs.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed independently. Results Step 1 states 124 prototype techniques, 32 removed as five composite plus 26 overlapping, one added, giving 94. But 5 + 26 = 31, not 32, and 124 - 32 + 1 = 93, not 94, whereas 124 - 31 + 1 = 94. The stated list of 94 is corroborated by Table 1 (21 satisfactory + 73 reconsider = 94), and the supplementary change list for Step 1 enumerates 31 removed labels before the one Step 1 addition. I found no explanation in the Discussion, footnotes, or supplementary material that reconciles all three numbers, so at least one stated number is misstated and the 32 appears to be a localized off-by-one error.
  - **Anchor (Results, Step 1: Developing the prototype classification system, `text`):**
    > Of the 124 BCTS in the prototype classification system, 32 were removed: five
  - **Anchor (Results, Step 1: Developing the prototype classification system, `text`):**
    > composite BCTs and 26 BCTs overlapping with others were rated to have better definitions.
  - **Anchor (Results, Step 1: Developing the prototype classification system, `text`):**
    > and then added to the system. This produced a list of 94 BCTs.
  - **Anchor (Table 1, `table`):**
    > Satisfactory (BCTs = 21)
  - **Anchor (Table 1, `table`):**
    > Reconsider (BCTs = 73)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (4)

### [HIGH] Round-1 reliability summary and pooled 23-of-26 count do not match Table 3 (`tkt_e6d768f4a6ab`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 3 reports 22 adjusted kappa values for round 1. They range from 0.38 to 0.87, not 0.38 to 0.85 as stated in the Results, and four are below 0.60 (Prompts/cues 0.42, Goal setting behavior 0.56, Tailored personalized message 0.50, and Instruction on how to perform the behavior 0.38), not three. The Discussion repeats a three-name list of below-0.60 techniques and omits Prompts/cues. The headline that 23 of 26 techniques reached 0.60 also pools two different rounds (45 descriptions with five coders, then 40 descriptions with six coders and an amended list) without stating a combining rule: 11 techniques have two kappa values, so there are 37 scores in total, 33 of them at or above 0.60. Twenty-three distinct techniques pass only if each technique is judged by its latest (round 2 where available) score; a technique that must pass every reported score gives 22. Round 2 on its own is clean on this check (all 15 values are 0.60 or above), so the error distorts the first-round evidence rather than overturning the round-2 result.

**Evidence Anchors:**
- **Location:** Results, Steps 5 and 7: reliability testing rounds 1 and 2 (`text`)
> Adjusted Kappa scores ranged from 0.38 to 0.85, with three scores below 0.60.
- **Location:** Table 3 (round 1 value 0.87 is the first value in each round-1-and-2 pair) (`table`)
> | Pharmacological support [11.1] | 0.87, 0.85 | Non-specific encouragement b | 0.82 | Social comparison [6.2] | 0.90 |
- **Location:** Table 3 (`table`)
> | Prompts/cues [7.1] | 0.42, 0.70 | Tailored personalized message
- **Location:** Discussion, reliability paragraph (`text`)
> below 0.60 (‘Instruction on how to perform the behavior’, ‘Tailored personal message’, and
- **Location:** Results, Steps 5 and 7 (`text`)
> 23 of which achieved Kappa scores of 0.60 or above and met our criteria of a BCT (see
- **Location:** Abstract, Results (`text`)
> 23 had adjusted Kappas of 0.60 or above.

**Math / Logic Trace:**

Round 1 values from Table 3 (11 both-rounds first values plus 11 round-1-only values) give n=22, min 0.38, max 0.87 (Pharmacological support and Demonstration of the behaviour both start with 0.87), and four values below 0.60. Round 2 values (11 both-rounds second values plus 4 round-2-only) give n=15, range 0.60-0.90, none below 0.60, matching the text for round 2. Distinct techniques = 11+11+4 = 26, but total scores = 22+15 = 37. Judging each distinct technique by its latest score gives 23 passes and reproduces the headline only under that unstated rule; Prompts/cues (0.42 then 0.70) is counted as a pass despite a below-0.60 first-round score, and requiring every reported score to be at least 0.60 gives 22 passes (33 of 37 individual scores pass).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 3 reports 22 adjusted kappa values for round 1. They range from 0.38 to 0.87, not 0.38 to 0.85 as stated in the Results, and four are below 0.60 (Prompts/cues 0.42, Goal setting behavior 0.56, Tailored personalized message 0.50, and Instruction on how to perform the behavior 0.38), not three. The Discussion repeats a three-name list of below-0.60 techniques and omits Prompts/cues. The headline that 23 of 26 techniques reached 0.60 also pools two different rounds (45 descriptions with five coders, then 40 descriptions with six coders and an amended list) without stating a combining rule: 11 techniques have two kappa values, so there are 37 scores in total, 33 of them at or above 0.60. Twenty-three distinct techniques pass only if each technique is judged by its latest (round 2 where available) score; a technique that must pass every reported score gives 22. Round 2 on its own is clean on this check (all 15 values are 0.60 or above), so the error distorts the first-round evidence rather than overturning the round-2 result.
  - **Anchor (Results, Steps 5 and 7: reliability testing rounds 1 and 2, `text`):**
    > Adjusted Kappa scores ranged from 0.38 to 0.85, with three scores below 0.60.
  - **Anchor (Table 3 (round 1 value 0.87 is the first value in each round-1-and-2 pair), `table`):**
    > | Pharmacological support [11.1] | 0.87, 0.85 | Non-specific encouragement b | 0.82 | Social comparison [6.2] | 0.90 |
  - **Anchor (Table 3, `table`):**
    > | Prompts/cues [7.1] | 0.42, 0.70 | Tailored personalized message
  - **Anchor (Discussion, reliability paragraph, `text`):**
    > below 0.60 (‘Instruction on how to perform the behavior’, ‘Tailored personal message’, and
  - **Anchor (Results, Steps 5 and 7, `text`):**
    > 23 of which achieved Kappa scores of 0.60 or above and met our criteria of a BCT (see
  - **Anchor (Abstract, Results, `text`):**
    > 23 had adjusted Kappas of 0.60 or above.

### [HIGH] The 62 unassessable BCTs figure does not reconcile with the 93-BCT taxonomy and Table 3 (`tkt_8f5e613b888d`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Discussion says reliability could not be assessed for 62 techniques. Table 3 assesses 26 distinct techniques across the two rounds, but two of them (Non-specific encouragement and Tailored personalized message) are marked as not in Taxonomy v1, the Tailored technique also being described in the Discussion as removed from the taxonomy. That leaves 24 techniques in the final 93-technique taxonomy with any reliability assessment, so 69 final techniques have none, not 62. Even using the headline 26 gives 93-26=67, still not 62; the paper's implied total, 26+62=88, is a list size stated nowhere (the list after round-1 amendments is stated as 86). Reliability coverage of the final taxonomy is therefore 24 of 93 (25.8%), and only 22 of those 24 reach 0.60 on their latest score, because the headline 23 includes the non-taxonomy Non-specific encouragement. The paper does acknowledge qualitatively that infrequent techniques could not be assessed, which is why this distorts rather than destroys the conclusion.

**Evidence Anchors:**
- **Location:** Abstract, Results (`text`)
> This resulted in 93 BCTs clustered into 16 groups.
- **Location:** Discussion, reliability paragraph (`text`)
> to assess reliability for the 62 BCTs occurring with low frequency in the 85 coded
- **Location:** Table 3 footnotes (`footnote`)
> a Reliability shown for BCTs observed at least five times; b BCT not in taxonomy v1
- **Location:** Table 3 (`table`)
> | Pharmacological support [11.1] | 0.87, 0.85 | Non-specific encouragement b | 0.82 | Social comparison [6.2] | 0.90 |
- **Location:** Discussion, reliability paragraph (`text`)
> ‘Tailored personal message’ was a mode of delivery rather than a BCT and therefore
- **Location:** Results, Steps 5 and 7 (list size after round-1 amendments) (`text`)
> resulting in a list of 86 BCTs.

**Math / Logic Trace:**

Assessed in final taxonomy = 26 Table 3 techniques minus 2 flagged/removed as not in Taxonomy v1 = 24. Unassessed in final taxonomy = 93-24 = 69, which exceeds the stated 62 by 7. Using the unadjusted headline denominator gives 93-26 = 67, also not 62. The stated pair (26 assessed, 62 unassessed) implies a denominator of 88, whereas the only list size stated for the reliability period is 86 after round 1, and the final taxonomy is 93 after Step 8 additions that were never reliability-tested. Latest-score passes in the final taxonomy = 23 distinct passes minus 1 pass for the non-taxonomy Non-specific encouragement = 22.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Discussion says reliability could not be assessed for 62 techniques. Table 3 assesses 26 distinct techniques across the two rounds, but two of them (Non-specific encouragement and Tailored personalized message) are marked as not in Taxonomy v1, the Tailored technique also being described in the Discussion as removed from the taxonomy. That leaves 24 techniques in the final 93-technique taxonomy with any reliability assessment, so 69 final techniques have none, not 62. Even using the headline 26 gives 93-26=67, still not 62; the paper's implied total, 26+62=88, is a list size stated nowhere (the list after round-1 amendments is stated as 86). Reliability coverage of the final taxonomy is therefore 24 of 93 (25.8%), and only 22 of those 24 reach 0.60 on their latest score, because the headline 23 includes the non-taxonomy Non-specific encouragement. The paper does acknowledge qualitatively that infrequent techniques could not be assessed, which is why this distorts rather than destroys the conclusion.
  - **Anchor (Abstract, Results, `text`):**
    > This resulted in 93 BCTs clustered into 16 groups.
  - **Anchor (Discussion, reliability paragraph, `text`):**
    > to assess reliability for the 62 BCTs occurring with low frequency in the 85 coded
  - **Anchor (Table 3 footnotes, `footnote`):**
    > a Reliability shown for BCTs observed at least five times; b BCT not in taxonomy v1
  - **Anchor (Table 3, `table`):**
    > | Pharmacological support [11.1] | 0.87, 0.85 | Non-specific encouragement b | 0.82 | Social comparison [6.2] | 0.90 |
  - **Anchor (Discussion, reliability paragraph, `text`):**
    > ‘Tailored personal message’ was a mode of delivery rather than a BCT and therefore
  - **Anchor (Results, Steps 5 and 7 (list size after round-1 amendments), `text`):**
    > resulting in a list of 86 BCTs.

### [LOW] Tailored personalized message kappa of 0.50 cannot arise from the stated calculation with 45 descriptions (`tkt_4233f0303415`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The paper uses prevalence- and bias-adjusted kappa (Byrt and colleagues), which for a present/absent judgement equals twice the proportion of agreeing descriptions minus one. Round 1 double-coded 45 descriptions, so the attainable rounded values step through 0.47 and 0.51 with nothing rounding to 0.50. Every other reported value in Table 3 (21 of 22 round-1 values and all 15 round-2 values) matches an exact agreement count, but the 0.50 reported for Tailored personalized message has no possible agreement count out of 45. The paper does not describe any averaging over separate coder pairs that could explain an off-grid value. This is a localised error: the nearest attainable values (0.47 or 0.51) are still below 0.60, and the technique was removed from the taxonomy, so its pass/fail status is unchanged.

**Evidence Anchors:**
- **Location:** Methods, Step 5: reliability testing round 1 (`text`)
> Five members of the study team coded 45 intervention descriptions.
- **Location:** Methods, Step 7 (adjusted kappa definition) (`text`)
> prevalence and bias effects [36, 37]. Conventionally, a Kappa of <0.60 is considered poor to
- **Location:** Table 3 (`table`)
> | Prompts/cues [7.1] | 0.42, 0.70 | Tailored personalized message
- **Location:** Table 3 (Tailored personalized message row, round-1-only column) (`table`)
> b | 0.50 |  |  |

**Math / Logic Trace:**

PABAK = 2*(agreements/45)-1. Enumerating agreements 0..45 and rounding to two decimals gives no 0.50: 33 agreements give 0.4667 (0.47) and 34 give 0.5111 (0.51). The same enumeration reproduces all 21 other round-1 values uniquely and all 15 round-2 values with denominator 40, confirming the pooled calculation and rounding convention; 0.50 is the sole exception.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper uses prevalence- and bias-adjusted kappa (Byrt and colleagues), which for a present/absent judgement equals twice the proportion of agreeing descriptions minus one. Round 1 double-coded 45 descriptions, so the attainable rounded values step through 0.47 and 0.51 with nothing rounding to 0.50. Every other reported value in Table 3 (21 of 22 round-1 values and all 15 round-2 values) matches an exact agreement count, but the 0.50 reported for Tailored personalized message has no possible agreement count out of 45. The paper does not describe any averaging over separate coder pairs that could explain an off-grid value. This is a localised error: the nearest attainable values (0.47 or 0.51) are still below 0.60, and the technique was removed from the taxonomy, so its pass/fail status is unchanged.
  - **Anchor (Methods, Step 5: reliability testing round 1, `text`):**
    > Five members of the study team coded 45 intervention descriptions.
  - **Anchor (Methods, Step 7 (adjusted kappa definition), `text`):**
    > prevalence and bias effects [36, 37]. Conventionally, a Kappa of <0.60 is considered poor to
  - **Anchor (Table 3, `table`):**
    > | Prompts/cues [7.1] | 0.42, 0.70 | Tailored personalized message
  - **Anchor (Table 3 (Tailored personalized message row, round-1-only column), `table`):**
    > b | 0.50 |  |  |

### [LOW] Reporting rule states the 40-description round-2 sample for a rule introduced as applying to both rounds (`tkt_63fb22d2c8e7`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Round 1 coded 45 intervention descriptions and round 2 coded 40. The Methods paragraph that begins by describing both rounds ends with the reporting rule that kappa values are shown only for techniques observed at least five times by either coder in the 40 descriptions. As written, that denominator can only describe round 2, yet Table 3 includes 11 round-1-only techniques assessable in the 45-description round. The rule therefore misdescribes the round-1 assessability threshold; the Table 3 values themselves are unaffected.

**Evidence Anchors:**
- **Location:** Methods, Step 7 (both-rounds paragraph) (`text`)
> For both rounds, each intervention description was coded independently by two team
- **Location:** Methods, Step 7 (reporting rule) (`text`)
> BCTs which were observed at least five times by either coder in the 40 intervention
- **Location:** Methods, Step 5: reliability testing round 1 (`text`)
> Five members of the study team coded 45 intervention descriptions.
- **Location:** Methods, Step 7: reliability testing round 2 (`text`)
> reliability testing. The team coded 40 intervention descriptions using the amended list. The
- **Location:** Results, Steps 5 and 7 (round-1 assessable count) (`text`)
> testing 22 BCTs were observed five or more times and therefore could be assessed.

**Math / Logic Trace:**

Round 1 descriptions = 45 (Step 5 plus 40 in round 2 = the 85 coded descriptions cited in the Discussion). The both-rounds paragraph's rule cites 40, a 5-description mismatch for round 1. Table 3 round-1 assessable count is 22 = 11 both-rounds + 11 round-1-only, so 11 reported round-1 values necessarily used the 45-description denominator, contradicting the rule as written.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Round 1 coded 45 intervention descriptions and round 2 coded 40. The Methods paragraph that begins by describing both rounds ends with the reporting rule that kappa values are shown only for techniques observed at least five times by either coder in the 40 descriptions. As written, that denominator can only describe round 2, yet Table 3 includes 11 round-1-only techniques assessable in the 45-description round. The rule therefore misdescribes the round-1 assessability threshold; the Table 3 values themselves are unaffected.
  - **Anchor (Methods, Step 7 (both-rounds paragraph), `text`):**
    > For both rounds, each intervention description was coded independently by two team
  - **Anchor (Methods, Step 7 (reporting rule), `text`):**
    > BCTs which were observed at least five times by either coder in the 40 intervention
  - **Anchor (Methods, Step 5: reliability testing round 1, `text`):**
    > Five members of the study team coded 45 intervention descriptions.
  - **Anchor (Methods, Step 7: reliability testing round 2, `text`):**
    > reliability testing. The team coded 40 intervention descriptions using the amended list. The
  - **Anchor (Results, Steps 5 and 7 (round-1 assessable count), `text`):**
    > testing 22 BCTs were observed five or more times and therefore could be assessed.


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
