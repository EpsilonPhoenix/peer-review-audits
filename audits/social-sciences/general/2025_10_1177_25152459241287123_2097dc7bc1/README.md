# Audit Report: An Aberrant Abundance of Cronbach’s Alpha Values at .70

## Executive Summary

- **Paper ID:** `10_1177_25152459241287123_2097dc7bc1`
- **Status:** `in_review`
- **Authors:** Ian Hussey, Taym Alsalti, Frank A. Bosco, Malte Elson, Ruben C. Arslan
- **Year:** 2025
- **Venue:** Advances in Methods and Practices in Psychological Science
- **Discipline:** Social Sciences
- **DOI:** `10.1177/25152459241287123`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Observational distributional analysis of reported Cronbach's alpha values: kernel density smoothing with residuals at a priori thresholds (.70, .80, .90), independence permutation tests, and caliper-count robustness tests across three datasets; no randomized, quasi-experimental, IV, DiD or RDD identification
- **Generated At:** 2026-12-18 02:02:47 UTC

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
| Deterministic Forensics Flags | 4 |
| Flags by Severity | medium: 4 |

### Extracted Load-Bearing Claims

- **`C1`** [Results - Kernel smoothing and residuals, psychology dataset; Figure 1 and Figure 4] (Tables: Figure 1, Figure 4): In the APA psychology journals dataset (33,409 alpha values), alpha = .70 shows a 14% excess relative to the kernel-smoothed distribution (Z = 3.15, p = .01042); the combined .70/.80/.90 bins also show an excess (Z = 3.94, p = .00035), with 3% excesses at .80 and at .90.
  > In the
psychology dataset, a 14% excess of α values of
.70 relative to other values was found, Z = 3.15,
p = .01042.
- **`C2`** [Results - Kernel smoothing and residuals, I/O dataset; Figure 2 and Figure 4] (Tables: Figure 2, Figure 4): In the preregistered confirmatory I/O dataset (89,644 alpha values), alpha = .70 shows a 14% excess (Z = 5.01, p < .00001) and the combined .70/.80/.90 bins show an excess (Z = 4.53, p = .00016), with 2% excess at .80 and 1% at .90; removing overlapping DOIs does not change the conclusion (14% at .70, Z = 4.68, p = .00007).
  > hypothesis found a 14% excess of α values of .70,
Z = 5.01, p < .00001.
- **`C3`** [Results - Kernel smoothing and residuals, PsycTests dataset; Figure 3 and Figure 4] (Tables: Figure 3, Figure 4): In the PsycTests dataset (67,512 alpha values), alpha = .70 shows a 13% excess (Z = 4.675, p = .0006) and the combined .70/.80/.90 bins show an excess (Z = 4.57, p < .00001), with a 5% excess at .80 but no excess at .90 (0%).
  > hypothesis found a 13% excess of α values of .70,
Z = 4.675, p = .0006.
- **`C4`** [Results - Influence of construct frequency and Influence of measure revision and translation] (Tables: Figure 4S, Figure 5S): The .70 excess persists across measure-use subgroups: in the I/O data it is significant for ad hoc (used once), reused, and frequently used (>100 uses) measures (12-15% excesses, all ps < .013), and in PsycTests it is significant for both original and revised/translated measures (12-15% excesses, all ps < .00001), as descriptive subgroup comparisons.
  > excesses were found in each subgroup, all ps <
.013, indicating that α-hacking was present in ad
hoc measures, reused measures, and highly reused
measures.
- **`C5`** [Results - Caliper tests; Supplementary Figures 6S-12S] (Tables: Figures 6S-12S): Caliper-count robustness is strong at .70 ( .69 vs .70 ratios: psychology 1.71, I/O 1.64, PsycTests 1.60) but weaker/less robust at .80 and .90 ( .79 vs .80: 1.16, 1.13, 1.19; .89 vs .90: 1.02, 0.96, 0.98), so the combined-threshold excess is driven mainly by .70.
  > vs. .70 caliper ratios: psychology = 1.71, I/O =
1.64, PsycTests = 1.60)

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_58f86d4d336e` | `statcheck` | `MEDIUM` | sec:results | p = .0006 | p=0.0000 | Statistical p-value inconsistency in 'Z = 4.675, p = .0006': recomputes to two-tailed p = 0.0000. |
| `flg_5f38c240a15a` | `statcheck` | `MEDIUM` | sec:results | p = .01042 | p=0.0016 | Statistical p-value inconsistency in 'Z = 3.15, p = .01042': recomputes to two-tailed p = 0.0016. |
| `flg_6a210b6ffb74` | `statcheck` | `MEDIUM` | sec:results | p = .00007 | p=0.0000 | Statistical p-value inconsistency in 'Z = 4.68, p = .00007': recomputes to two-tailed p = 0.0000. |
| `flg_cf323e085bd6` | `statcheck` | `MEDIUM` | sec:results | p = .00035 | p=0.0001 | Statistical p-value inconsistency in 'Z = 3.94, p = .00035': recomputes to two-tailed p = 0.0001. |

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [MEDIUM] PsycTests subgroup counts leave 13.5% of values unaccounted for (`tkt_81ee00124357`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `sample_size_drift`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The PsycTests analysis reports 67,512 reliability values in total, but the original-measure subgroup (38,774 values) and the revised-or-translated subgroup (19,633 values) add up to only 58,407. That leaves 9,105 values, 13.5% of the total, counted in neither subgroup and with no explanation in the text. The claim that the .70 excess appears in both types of measures is therefore based on an unexplained subset; if the omitted values differ systematically by measure type, the subgroup comparison could be biased. The main PsycTests total shown in Figure 3 is not itself affected by this gap.

**Evidence Anchors:**
- **Location:** Results - Influence of measure revision and translation (`text`)
> in (a) original measures (N = 38,774 α values) vs.
> (b) revisions and translations (N = 19,633 α
> values) using the same analytic strategy as above
- **Location:** Method - APA PsycTests dataset, Data extraction (`text`)
> 67,512 α estimates were
> extracted that were deemed to be valid.
- **Location:** Figure 3 caption (`text`)
> Figure 3. Observed counts of α values with kernel smoothing (upper panel) and residuals (lower
> panel) in the PsycTests dataset (67,512 α values).

**Math / Logic Trace:**

38,774 + 19,633 = 58,407. The reported PsycTests total is 67,512, so 67,512 - 58,407 = 9,105 values (9,105 / 67,512 = 0.1349, about 13.5%) are in neither subgroup. The text presents original versus revision/translation as the subgroup split and states no third category and no missing-data exclusion for it, so the subgroup denominators do not account for the full analysed sample.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The PsycTests analysis reports 67,512 reliability values in total, but the original-measure subgroup (38,774 values) and the revised-or-translated subgroup (19,633 values) add up to only 58,407. That leaves 9,105 values, 13.5% of the total, counted in neither subgroup and with no explanation in the text. The claim that the .70 excess appears in both types of measures is therefore based on an unexplained subset; if the omitted values differ systematically by measure type, the subgroup comparison could be biased. The main PsycTests total shown in Figure 3 is not itself affected by this gap.
  - **Anchor (Results - Influence of measure revision and translation, `text`):**
    > in (a) original measures (N = 38,774 α values) vs.
    > (b) revisions and translations (N = 19,633 α
    > values) using the same analytic strategy as above
  - **Anchor (Method - APA PsycTests dataset, Data extraction, `text`):**
    > 67,512 α estimates were
    > extracted that were deemed to be valid.
  - **Anchor (Figure 3 caption, `text`):**
    > Figure 3. Observed counts of α values with kernel smoothing (upper panel) and residuals (lower
    > panel) in the PsycTests dataset (67,512 α values).
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified: 38,774 + 19,633 = 58,407, leaving 67,512 - 58,407 = 9,105 values (13.5%) in neither PsycTests subgroup. The Method describes the metadata as whether a measure is original or a translation/modification, and the Results section presents the split as (a) original vs. (b) revisions/translations with no third, unknown, or missing-classification category. I found no explanation for the gap in the subgroup section, Discussion, Limitations, or footnotes; the Limitations discussion of sensitivity loss in extraction does not address subgroup denominators. The reviewer correctly limits the impact to the subgroup claim (C4), not the main Figure 3 total, so the undisclosed missing subset remains a genuine flaw.
  - **Anchor (Results - Influence of measure revision and translation, `text`):**
    > in (a) original measures (N = 38,774 α values) vs.
    > (b) revisions and translations (N = 19,633 α
    > values) using the same analytic strategy as above
  - **Anchor (Method - APA PsycTests dataset, Data extraction, `text`):**
    > 67,512 α estimates were
    > extracted that were deemed to be valid.
  - **Anchor (Figure 3 caption, `text`):**
    > Figure 3. Observed counts of α values with kernel smoothing (upper panel) and residuals (lower
    > panel) in the PsycTests dataset (67,512 α values).
  - **Anchor (Method - APA PsycTests dataset, `text`):**
    > whether a
    > given measure is an original measure or a
    > translation or modification of an existing measure.

### [LOW] Caliper explanation uses zero instead of one as the no-distortion baseline (`tkt_8f67eb6be477`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The caliper section says that with no distortion a caliper ratio (the count at a threshold divided by the count just below it) should not be expected to be zero, and that a substantial deviation from zero signals distortion. That mixes up a ratio with a difference: two neighbouring counts that follow a smooth pattern give a ratio near 1, not 0, and a positive count ratio can only be near zero if the threshold count itself is near zero. The paper's own PsycTests numbers show this, because the .89 versus .90 ratio is 0.98, which is far from zero yet is treated, correctly, as showing no excess. The later comparison of threshold ratios with non-threshold ratios is the right approach and the reported ratios still point the same way, so this logic error in the explanation does not overturn the caliper conclusion at .70.

**Evidence Anchors:**
- **Location:** Results - Caliper tests (`text`)
> caliper ratios should not be expected to be zero;
> (2) nonetheless, substantial deviations from zero
> can be usefully interpreted as evidence of
> distortions.
- **Location:** Results - Caliper tests (`text`)
> non-uniform distribution of α values, it is still
> useful to ask whether the ratios at threshold
> values are larger than non-threshold values.
- **Location:** Results - Caliper tests (`text`)
> 1.64, PsycTests = 1.60). The collective excesses at
> all three thresholds was robust in the psychology
> dataset but not the I/O or PsycTests datasets (.79
> vs. .80 caliper ratios: psychology = 1.16, I/O =
> 1.13, PsycTests = 1.19; .89 vs. .90 caliper ratios:
> psychology = 1.02, I/O = 0.96, PsycTests =
> 0.98).

**Math / Logic Trace:**

For adjacent bin counts a (just below a threshold) and b (at the threshold), the caliper ratio is r = b/a. Equal neighbouring counts under a smooth, undistorted distribution give r = 1, so the no-distortion baseline is 1 (locally adjusted for slope), not 0. Deviation from zero is r itself, which would flag every reported ratio as a substantial distortion, including the PsycTests .89 versus .90 ratio of 0.98 that the paper treats as no excess. Deviation from the equality baseline r - 1 gives +0.60 at .70 (ratio 1.60), +0.19 at .80 (ratio 1.19) and -0.02 at .90 (ratio 0.98), matching the paper's own interpretation.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The caliper section says that with no distortion a caliper ratio (the count at a threshold divided by the count just below it) should not be expected to be zero, and that a substantial deviation from zero signals distortion. That mixes up a ratio with a difference: two neighbouring counts that follow a smooth pattern give a ratio near 1, not 0, and a positive count ratio can only be near zero if the threshold count itself is near zero. The paper's own PsycTests numbers show this, because the .89 versus .90 ratio is 0.98, which is far from zero yet is treated, correctly, as showing no excess. The later comparison of threshold ratios with non-threshold ratios is the right approach and the reported ratios still point the same way, so this logic error in the explanation does not overturn the caliper conclusion at .70.
  - **Anchor (Results - Caliper tests, `text`):**
    > caliper ratios should not be expected to be zero;
    > (2) nonetheless, substantial deviations from zero
    > can be usefully interpreted as evidence of
    > distortions.
  - **Anchor (Results - Caliper tests, `text`):**
    > non-uniform distribution of α values, it is still
    > useful to ask whether the ratios at threshold
    > values are larger than non-threshold values.
  - **Anchor (Results - Caliper tests, `text`):**
    > 1.64, PsycTests = 1.60). The collective excesses at
    > all three thresholds was robust in the psychology
    > dataset but not the I/O or PsycTests datasets (.79
    > vs. .80 caliper ratios: psychology = 1.16, I/O =
    > 1.13, PsycTests = 1.19; .89 vs. .90 caliper ratios:
    > psychology = 1.02, I/O = 0.96, PsycTests =
    > 0.98).
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified from the caliper paragraph and the paper's own numbers. For a ratio of adjacent counts (threshold count divided by just-below count), equal neighbouring counts under a smooth distribution give a ratio of 1, so deviation from 1 (not from 0) indexes excess. The text states ratios should not be expected to be zero and substantial deviations from zero signal distortion, then repeats that no ratio should be exactly zero. Yet the PsycTests .89 vs. .90 ratio of 0.98 is far from zero while being treated as no excess (deviation from 1 = -0.02), whereas .69 vs. .70 = 1.60 is a +0.60 deviation from 1. No Discussion, Limitations, or footnote passage redefines the ratio as a difference from a zero baseline. The later threshold-versus-non-threshold comparison is the correct salvage the reviewer credits, so this is a genuine but minor explanation error that does not overturn the .70 caliper pattern.
  - **Anchor (Results - Caliper tests, `text`):**
    > caliper ratios should not be expected to be zero;
    > (2) nonetheless, substantial deviations from zero
    > can be usefully interpreted as evidence of
    > distortions.
  - **Anchor (Results - Caliper tests, `text`):**
    > cannot expect any ratio to be exactly zero given a
    > non-uniform distribution of α values, it is still
    > useful to ask whether the ratios at threshold
    > values are larger than non-threshold values.
  - **Anchor (Results - Caliper tests, `text`):**
    > 1.64, PsycTests = 1.60). The collective excesses at
    > all three thresholds was robust in the psychology
    > dataset but not the I/O or PsycTests datasets (.79
    > vs. .80 caliper ratios: psychology = 1.16, I/O =
    > 1.13, PsycTests = 1.19; .89 vs. .90 caliper ratios:
    > psychology = 1.02, I/O = 0.96, PsycTests =
    > 0.98).

### [LOW] Measure-use subgroup definitions overlap as written (`tkt_50577a515bd0`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the industrial-organizational results, the middle measure-use group is described as measures used more than once, while a separate group is measures used more than 100 times. As written, the separate group is already included in the middle group. The three group sizes add up exactly to the full total of 89,644, so the groups must actually have been treated as separate bands, with the middle band presumably covering uses between 2 and 100 times. The missing upper limit makes the labels for the reused and highly reused groups inaccurate, although it does not change the main finding of an excess at .70 in the full industrial-organizational data.

**Evidence Anchors:**
- **Location:** Results - Influence of construct frequency (`text`, file `parsed/paper.md`)
> exploratory subgroup analyses in measures of
> constructs (a) that occurred only once in the
> dataset (i.e., ad hoc measures that were not reused
> in future studies; N = 34,778 α values), (b) that
> appeared more than once (i.e., non-ad hoc
> measures reused in future studies; N = 43,662 α
> values), and (c) that appeared more than 100
> times (i.e., frequently employed measures, whose
> cut-off was chosen based on the distribution of
> frequencies; N = 11,204 α values; see Figure 3S in
- **Location:** Method - Industrial-Organizational (I/O) dataset (`text`, file `parsed/paper.md`)
> metaBUS curators. This resulted in an analyzable
> dataset of 89,644 α values.
- **Location:** Results - Influence of construct frequency (`text`, file `parsed/paper.md`)
> excesses were found in each subgroup, all ps <
> .013, indicating that α-hacking was present in ad
> hoc measures, reused measures, and highly reused
> measures.

**Math / Logic Trace:**

34,778 + 43,662 + 11,204 = 89,644, exactly the reported analyzable total for the industrial-organizational data. That equality means the three reported groups were counted as a partition of the data with no double-counting. But the definitions as written are nested, not disjoint: every measure used more than 100 times has also been used more than once, so group (c) would be a subset of group (b). A nested set of groups cannot sum exactly to the full total unless the middle group's definition is missing its upper bound. The middle group must therefore actually be the band between 2 and 100 uses, and the text label 'appeared more than once' (and the later interpretation contrasting 'reused measures' with 'highly reused measures') is inaccurate as written.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the industrial-organizational results, the middle measure-use group is described as measures used more than once, while a separate group is measures used more than 100 times. As written, the separate group is already included in the middle group. The three group sizes add up exactly to the full total of 89,644, so the groups must actually have been treated as separate bands, with the middle band presumably covering uses between 2 and 100 times. The missing upper limit makes the labels for the reused and highly reused groups inaccurate, although it does not change the main finding of an excess at .70 in the full industrial-organizational data.
  - **Anchor (Results - Influence of construct frequency, `text`, `parsed/paper.md`):**
    > exploratory subgroup analyses in measures of
    > constructs (a) that occurred only once in the
    > dataset (i.e., ad hoc measures that were not reused
    > in future studies; N = 34,778 α values), (b) that
    > appeared more than once (i.e., non-ad hoc
    > measures reused in future studies; N = 43,662 α
    > values), and (c) that appeared more than 100
    > times (i.e., frequently employed measures, whose
    > cut-off was chosen based on the distribution of
    > frequencies; N = 11,204 α values; see Figure 3S in
  - **Anchor (Method - Industrial-Organizational (I/O) dataset, `text`, `parsed/paper.md`):**
    > metaBUS curators. This resulted in an analyzable
    > dataset of 89,644 α values.
  - **Anchor (Results - Influence of construct frequency, `text`, `parsed/paper.md`):**
    > excesses were found in each subgroup, all ps <
    > .013, indicating that α-hacking was present in ad
    > hoc measures, reused measures, and highly reused
    > measures.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. As written, group (b) 'appeared more than once' logically includes group (c) 'appeared more than 100 times', yet the three reported Ns (34,778 + 43,662 + 11,204) sum exactly to the full analyzable I/O total of 89,644, proving the groups were actually counted as a disjoint partition. Group (b) must therefore in fact be the narrower band of roughly 2-100 uses, and its upper limit is missing from the text. I searched the full paper including Discussion, Limitations, footnotes and Acknowledgments for any clarifying definition and found none; the later interpretation contrasting 'reused measures' with 'highly reused measures' repeats the inaccurate labels. This is correctly scoped as a minor labelling flaw in the exploratory construct-frequency subgroup analysis (C4): it does not change the preregistered full-sample I/O excess at .70 (C2), but the reused vs. highly reused group descriptions are inaccurate as written.
  - **Anchor (Results - Influence of construct frequency, `text`, `parsed/paper.md`):**
    > exploratory subgroup analyses in measures of
    > constructs (a) that occurred only once in the
    > dataset (i.e., ad hoc measures that were not reused
    > in future studies; N = 34,778 α values), (b) that
    > appeared more than once (i.e., non-ad hoc
    > measures reused in future studies; N = 43,662 α
    > values), and (c) that appeared more than 100
    > times (i.e., frequently employed measures, whose
    > cut-off was chosen based on the distribution of
    > frequencies; N = 11,204 α values; see Figure 3S in
  - **Anchor (Method - Industrial-Organizational (I/O) dataset, `text`, `parsed/paper.md`):**
    > metaBUS curators. This resulted in an analyzable
    > dataset of 89,644 α values.
  - **Anchor (Results - Influence of construct frequency, `text`, `parsed/paper.md`):**
    > excesses were found in each subgroup, all ps <
    > .013, indicating that α-hacking was present in ad
    > hoc measures, reused measures, and highly reused
    > measures.
  - **Verification Command (`analysis`):** `python3 -c "print(34778+43662+11204); print(34778+43662+11204==89644); print('more_than_100 is a subset of more_than_once as written, yet the Ns partition the total')"` (exit `0` — Prints 89644, True, and the overlap note: the three subgroup Ns sum exactly to the reported 89,644 total, so the groups were treated as disjoint despite the nested written definitions.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
