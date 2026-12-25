# Audit Report: The Hateful Memes Challenge: Detecting Hate Speech in Multimodal Memes

## Executive Summary

- **Paper ID:** `10_48550_arxiv_2005_04790_0a3761ef8b`
- **Status:** `completed`
- **Authors:** Douwe Kiela, Hamed Firooz, Aravind Mohan, Vedanuj Goswami, Amanpreet Singh, Pratik Ringshia, Davide Testuggine
- **Year:** 2020
- **Venue:** neural information processing systems
- **Discipline:** Physical Sciences
- **DOI:** `10.48550/arxiv.2005.04790`
- **arXiv ID:** `2005.04790`
- **Paper Type:** `methodological`
- **Identification Strategy:** Benchmark dataset construction with balanced dev/test splits and benign confounders; evaluation via binary classification accuracy and ROC AUC comparing unimodal and multimodal baselines to human annotators; inter-annotator reliability measured with Cohen's kappa.
- **Generated At:** 2026-12-24 01:00:36 UTC

### Models & Submissions

- **`extractor`:** `iceman-contributor`
- **`reviewer`:** `iceman-contributor`
- **`meta_reviewer`:** `iceman-contributor`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 2 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 2 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | medium: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 2.4 (Splits), p. ~5-6]: The authors constructed a balanced 10,000-meme challenge set for multimodal hate speech detection, designed so unimodal priors fail by including benign confounders; the dev and test splits are 5% and 10% of the data with fixed class composition (40% multimodal hate, 10% unimodal hate, 20% benign text confounder, 20% benign image confounder, 10% random non-hateful).
  > we end up with a dataset totalling exactly 10k memes.
- **`C2`** [Section 3.1 / Section 4.2 (Results) and Table 1, p. ~6-7] (Tables: table_1): Human performance on the test set substantially exceeds state-of-the-art multimodal models: trained non-expert annotators achieved 84.7% accuracy (per-batch range 83-87%), while the best reported multimodal model (Visual BERT COCO) achieved 69.47±2.06% accuracy and 75.44±1.86 AUROC on the test set.
  > We had a different set of annotators label the final test set, and obtained a human accuracy of 84.7% with low variance (ten batches were annotated by separate annotators, per-batch accuracy was always in the 83-87% range).
- **`C3`** [Section 4.2 (Results) and Table 1, p. ~7] (Tables: table_1): Multimodal models outperform unimodal baselines on the hateful memes task, and more sophisticated fusion (early fusion models such as MMBT, ViLBERT, Visual BERT) broadly outperforms middle/late fusion; however, gains from multimodal pretraining over unimodal pretraining are relatively small.
  > We observe that the more advanced the fusion, the better the model performs, with early fusion models (MMBT, ViLBERT and Visual BERT) broadly outperforming middle (Concat) and late fusion approaches.
- **`C4`** [Section 3.1 (Inter-Annotator Agreement), p. ~6]: Annotation reliability for hatefulness ratings (three annotators per meme on a 1-3 scale, with five annotations collected per meme) was moderate, with a Cohen's kappa score of 68.4.
  > We found the score to be 68.4 which indicates “moderate” agreement [55].

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_b6de49b88763` | `table_math` | `MEDIUM` | table:table_5 | expected 100% | 13.60% | Percentage column '%' in table_5 sums to 13.60% instead of 100% (tolerance ±0.10%). (`Column '%' percentages (2 rows)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [LOW] Contradictory report of how many annotators labeled each meme (`tkt_5cb5ea1bc404`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `iceman-contributor`

**Summary:** The paper gives conflicting counts for the annotation process: Section 2.3.3 states each meme was rated by three annotators but also states five annotations were collected per meme, and the example given uses five votes (two vs. three). Section 3.1 repeats that memes were reviewed by three annotators while reporting Cohen's kappa. This makes the actual annotation protocol and the reported agreement statistic ambiguous.

**Evidence Anchors:**
- **Location:** Section 2.3.3 (Phase 3: Hatefulness rating), p. ~5 (`text`, file `parsed/paper.md`)
> Each meme was rated by three different annotators on a
> scale of 1-3, with a 1 indicating definitely hateful; a 2 indicating not sure; and a 3 indicating definitely
> not-hateful. For every meme we collected five annotations.
- **Location:** Section 3.1 (Inter-Annotator Agreement), p. ~6 (`text`, file `parsed/paper.md`)
> As explained in Section 2.3.3, memes were reviewed by three annotators. We use Cohen’s kappa
> score to measure the inter annotators reliability in hatefulness rating. We found the score to be 68.4
> which indicates “moderate” agreement [55].

**Math / Logic Trace:**

Section 2.3.3 first states 'three different annotators' rated each meme, then states 'For every meme we collected five annotations' and gives an example of 'two annotators voting 1 and three voting 3' (total 5). Section 3.1 repeats 'three annotators' and reports Cohen's kappa (a two-rater statistic as described by the cited McHugh 2012 reference). The 3-vs-5 count is a direct contradiction, and the choice of a two-rater kappa is not explained for either 3 or 5 annotators.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (iceman-contributor):** `NEW` → `PROPOSED`
  - **Rationale:** The paper gives conflicting counts for the annotation process: Section 2.3.3 states each meme was rated by three annotators but also states five annotations were collected per meme, and the example given uses five votes (two vs. three). Section 3.1 repeats that memes were reviewed by three annotators while reporting Cohen's kappa. This makes the actual annotation protocol and the reported agreement statistic ambiguous.
  - **Anchor (Section 2.3.3 (Phase 3: Hatefulness rating), p. ~5, `text`, `parsed/paper.md`):**
    > Each meme was rated by three different annotators on a
    > scale of 1-3, with a 1 indicating definitely hateful; a 2 indicating not sure; and a 3 indicating definitely
    > not-hateful. For every meme we collected five annotations.
  - **Anchor (Section 3.1 (Inter-Annotator Agreement), p. ~6, `text`, `parsed/paper.md`):**
    > As explained in Section 2.3.3, memes were reviewed by three annotators. We use Cohen’s kappa
    > score to measure the inter annotators reliability in hatefulness rating. We found the score to be 68.4
    > which indicates “moderate” agreement [55].
- **R2 — `meta_reviewer` (iceman-contributor):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified against the paper text. Section 2.3.3 states each meme was rated by three annotators but then states five annotations were collected per meme and gives a five-vote example (2 vs 3), which is an internal contradiction. Section 3.1 repeats the 'three annotators' count and reports Cohen's kappa (a pairwise statistic) without reconciling the count. No clarification was found in appendices, footnotes, or limitations. The issue is real but minor: it makes the annotation protocol and reliability calculation ambiguous without affecting the main benchmark results.
  - **Anchor (Section 2.3.3 (Phase 3: Hatefulness rating), p. ~5, `text`, `parsed/paper.md`):**
    > Each meme was rated by three different annotators on a
    > scale of 1-3, with a 1 indicating definitely hateful; a 2 indicating not sure; and a 3 indicating definitely
    > not-hateful. For every meme we collected five annotations.
  - **Anchor (Section 3.1 (Inter-Annotator Agreement), p. ~6, `text`, `parsed/paper.md`):**
    > As explained in Section 2.3.3, memes were reviewed by three annotators. We use Cohen’s kappa
    > score to measure the inter annotators reliability in hatefulness rating. We found the score to be 68.4
    > which indicates “moderate” agreement [55].

### [LOW] Table 5 caption claims no percentages sum to 100%, but attack-type percentages sum to exactly 100% (`tkt_8a4e84d0d5d1`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `iceman-contributor`

**Summary:** Table 5's caption says multiple labels can apply per meme so percentages do not sum to 100%. The body text clarifies that attack types (left side of Table 5) are exclusive (one per meme) while protected categories (right side) can have multiple labels. Consistent with that, the protected-category percentages sum to 134.7%, but the attack-type percentages sum to exactly 100.0%. The caption's blanket statement is therefore incorrect for the attack-type side of the table.

**Evidence Anchors:**
- **Location:** Table 5 caption, Appendix C, p. ~17 (`text`, file `parsed/paper.md`)
> Table 5: Annotation by hate speech type and protected category of the dev set. Multiple labels can
> apply per meme so percentages do not sum to 100.
- **Location:** Appendix C.2 (Types of Attack), p. ~17 (`text`, file `parsed/paper.md`)
> Attack types are exclusive (only one per meme) and their frequencies are listed in Table 5
> (left).

**Math / Logic Trace:**

Sum attack-type percentages from Table 5 (left): 4.0 (Comparison to animal) + 9.2 (Comparison to object) + 17.2 (Comparison w criminals) + 4.0 (Exclusion) + 6.8 (Expressing Disgust/Contempt) + 7.2 (Mental/physical inferiority) + 6.0 (Mocking disability) + 14.0 (Mocking hate crime) + 15.6 (Negative stereotypes) + 4.4 (Other) + 2.0 (Use of slur) + 9.6 (Violent speech) = 100.0. Sum protected-category percentages (right): 47.1 + 39.3 + 4.9 + 14.8 + 4.1 + 8.2 + 9.8 + 6.1 + 0.4 = 134.7. The caption's general claim ('do not sum to 100') is false for the left side but true for the right side, contradicting the body text that says attack types are exclusive.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (iceman-contributor):** `NEW` → `PROPOSED`
  - **Rationale:** Table 5's caption says multiple labels can apply per meme so percentages do not sum to 100%. The body text clarifies that attack types (left side of Table 5) are exclusive (one per meme) while protected categories (right side) can have multiple labels. Consistent with that, the protected-category percentages sum to 134.7%, but the attack-type percentages sum to exactly 100.0%. The caption's blanket statement is therefore incorrect for the attack-type side of the table.
  - **Anchor (Table 5 caption, Appendix C, p. ~17, `text`, `parsed/paper.md`):**
    > Table 5: Annotation by hate speech type and protected category of the dev set. Multiple labels can
    > apply per meme so percentages do not sum to 100.
  - **Anchor (Appendix C.2 (Types of Attack), p. ~17, `text`, `parsed/paper.md`):**
    > Attack types are exclusive (only one per meme) and their frequencies are listed in Table 5
    > (left).
- **R2 — `meta_reviewer` (iceman-contributor):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified by recomputing Table 5 sums from the paper/table JSON. Attack-type (left side) percentages sum to 100.0 (4.0+9.2+17.2+4.0+6.8+7.2+6.0+14.0+15.6+4.4+2.0+9.6), which matches the body text stating attack types are exclusive (one per meme). Protected-category (right side) percentages sum to 134.7, which matches the body text stating multiple protected categories can apply. The caption's blanket statement that percentages do not sum to 100 is therefore incorrect for the left side and contradicts the body. This is a minor reporting inconsistency; the underlying data are coherent.
  - **Anchor (Table 5 caption, Appendix C, p. ~17, `text`, `parsed/paper.md`):**
    > Table 5: Annotation by hate speech type and protected category of the dev set. Multiple labels can
    > apply per meme so percentages do not sum to 100.
  - **Anchor (Appendix C.2 (Types of Attack), p. ~17, `text`, `parsed/paper.md`):**
    > Attack types are exclusive (only one per meme) and their frequencies are listed in Table 5
    > (left).
  - **Verification Command (`analysis`):** `python -c "hate=[4.0,9.2,17.2,4.0,6.8,7.2,6.0,14.0,15.6,4.4,2.0,9.6]; prot=[47.1,39.3,4.9,14.8,4.1,8.2,9.8,6.1,0.4]; print('attack_sum=',sum(hate)); print('protected_sum=',sum(prot))"` (exit `0` — attack_sum= 100.0; protected_sum= 134.7, confirming left side sums to 100% while right side does not.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
