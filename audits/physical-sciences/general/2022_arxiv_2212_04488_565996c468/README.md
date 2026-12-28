# Audit Report: Multi-Concept Customization of Text-to-Image Diffusion

## Executive Summary

- **Paper ID:** `arxiv_2212_04488_565996c468`
- **Status:** `completed`
- **Authors:** Nupur Kumari, Bingliang Zhang, Richard Zhang, Eli Shechtman, Jun-Yan Zhu
- **Year:** 2022
- **Venue:** IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings - IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/cvpr52729.2023.00192`
- **arXiv ID:** `2212.04488`
- **Paper Type:** `methodological`
- **Identification Strategy:** Empirical benchmark evaluation on 10 target concept datasets and CustomConcept101 (101 concepts, 101 compositions) using CLIP text-alignment, CLIP image-alignment, KID against LAION-400M validation sets, MS-COCO FID, and paired Amazon Mechanical Turk human preference studies (800 responses per questionnaire).
- **Generated At:** 2026-12-28 21:50:24 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 5 total (4 passed, 1 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 1 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 1 |
| Total Tickets | 2 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 4.1 (Single-Concept Fine-tuning Results), Table 1, Table 7] (Tables: table_1, table_7): Fine-tuning only cross-attention key and value projections (Custom Diffusion) achieves higher text-alignment (0.795 vs 0.670/0.781) and lower validation KID (20.96 vs 22.27/32.53) than Textual Inversion and DreamBooth on single-concept customization, with comparable image-alignment (0.775 vs 0.776 for DreamBooth).
  > For adding single concepts, our method shows better text alignment and visual similarity to the target images than concurrent works and baselines.
- **`C2`** [Section 4.2 (Multiple-Concept Fine-tuning Results), Table 1, Table 8] (Tables: table_1, table_8): For multi-concept composition of five concept pairs, Custom Diffusion Joint (0.801 text, 0.706 image) and Optimization (0.800 text, 0.695 image) outperform Textual Inversion (0.544, 0.630) and DreamBooth (0.783, 0.695).
  > Our method performs better on all except the ``Table+Chair'' composition, where all methods perform comparably except Textual Inversion, which doesn't perform well at composition as also shown in \reffig{supp_ti_compose} in the Appendix.
- **`C3`** [Section 4.3 (Human Preference Study), Table 2] (Tables: table_2): In paired human preference studies (800 responses per questionnaire), Custom Diffusion is preferred (>50%) over Textual Inversion, DreamBooth, and Ours (w/ fine-tune all) on both text- and image-alignment in single-concept, multi-concept (Joint), and multi-concept (Optimization) settings.
  > As shown in \reftbl{human_eval}, our method is preferred over baselines in both single-concept and multi-concept, even compared to Ours (w/ fine-tune all) method, which shows the importance of only updating cross-attention parameters.
- **`C4`** [Section 4.4 (Ablation and Applications), Table 3] (Tables: table_3): Ablating data augmentation reduces image-alignment (0.775 to 0.736), while removing the real-image regularization dataset or replacing it with generated images substantially increases validation KID (20.96 to 32.64 and 34.70 respectively).
  > Table \ref{tbl:ablation} shows that the model has slightly lower image-alignment and tends to forget existing concepts, as evident from high KID on the validation set.
- **`C5`** [Section 3.2 (Multiple-Concept Compositional Fine-tuning), Appendix A (CustomConcept101), Appendix B, Table 4] (Tables: table_4): Custom Diffusion merges multiple fine-tuned concepts via closed-form constrained least-squares optimization in ~2 seconds, and on CustomConcept101 outperforms DreamBooth on average for multi-concept composition (Joint: 0.757/0.668; Optimization: 0.763/0.658 vs DreamBooth 0.738/0.662).
  > Additionally, we can jointly train for multiple concepts or combine multiple fine-tuned models into one via closed-form constrained optimization.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [HIGH] Table 1 and Table 7 mix 9-dataset means (excluding Moongate) for CLIP alignment with 10-dataset means (including Moongate) for KID (`tkt_478e6502ab40`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Recomputing the Mean column of Table 7 (Appendix) and comparing against the headline aggregates in Table 1 reveals an undisclosed sample-set mismatch inside the same table rows. For all four Image-alignment rows (Textual Inversion, DreamBooth, Ours w/ fine-tune all, Ours) and the Ours / Ours (w/ fine-tune all) Text-alignment rows, the reported Mean matches the 9-dataset average excluding Moongate (raising Image-alignment by +0.008 to +0.016 relative to the 10-dataset mean, because Moongate has the lowest Image-alignment across all methods). In contrast, for all five validation KID rows in the exact same tables, the reported Mean matches the 10-dataset average including Moongate (lowering KID by -1.13 to -1.48 relative to the 9-dataset mean, because Moongate has one of the lowest KIDs). In Table 5 (V* ablation), where Moongate is omitted from the table columns, the authors instead report the 9-dataset KID mean for Ours (22.43 vs 20.96). While the qualitative ordering of methods is unchanged, Table 1 mixes incompatible dataset denominators (N=9 vs N=10) within the same row without disclosure.

**Evidence Anchors:**
- **Location:** Table 1 (Single-Concept results) (`table`, file `parsed/tables/table_1.json`)
> Ours | 0.795 | 0.775 | 20.96
- **Location:** Table 1 (Single-Concept results) (`table`, file `parsed/tables/table_1.json`)
> Textual Inversion | 0.670 | 0.827 | 22.27
- **Location:** Table 1 (Single-Concept results) (`table`, file `parsed/tables/table_1.json`)
> DreamBooth | 0.781 | 0.776 | 32.53
- **Location:** Table 7 (Per-dataset Text-alignment, Ours) (`table`, file `parsed/tables/table_7.json`)
> Ours | 0.772 | 0.791 | 0.828 | 0.848 | 0.798 | 0.764 | 0.768 | 0.800 | 0.787 | 0.771 | 0.795
- **Location:** Table 7 (Per-dataset Image-alignment, Ours) (`table`, file `parsed/tables/table_7.json`)
> Ours | 0.665 | 0.744 | 0.784 | 0.829 | 0.769 | 0.684 | 0.849 | 0.735 | 0.767 | 0.814 | 0.775
- **Location:** Table 7 (Per-dataset Validation KID, Ours) (`table`, file `parsed/tables/table_7.json`)
> Ours | 7.65 | 9.00 | 26.82 | 40.33 | 8.77 | 19.46 | 27.39 | 36.47 | 15.77 | 17.94 | 20.96

**Math / Logic Trace:**

In Table 7 (10 columns: Moongate, Barn, Tortoise plushy, TeddyBear, Wooden Pot, Dog, Cat, Flower, Table, Chair), computing both the 10-dataset mean (m10) and the 9-dataset mean excluding Moongate (m9):
- Text Ours: m10 = 0.7927, m9 = 0.7950 (reported: 0.795 -> matches m9 exactly)
- Text FT-all: m10 = 0.7917, m9 = 0.7950 (reported: 0.795 -> matches m9 exactly)
- Image TI: m10 = 0.8182, m9 = 0.8269 (reported: 0.827 -> matches m9, +0.0088 vs m10)
- Image DB: m10 = 0.7601, m9 = 0.7770 (reported: 0.776 -> matches m9, +0.0159 vs m10)
- Image FT-all: m10 = 0.7400, m9 = 0.7487 (reported: 0.748 -> matches m9, +0.0080 vs m10)
- Image Ours: m10 = 0.7640, m9 = 0.7750 (reported: 0.775 -> matches m9, +0.0110 vs m10)
- KID Pretrained: m10 = 22.2700, m9 = 23.4856 (reported: 22.27 -> matches m10 exactly)
- KID DB: m10 = 32.5285, m9 = 33.8317 (reported: 32.53 -> matches m10, -1.30 vs m9)
- KID FT-all: m10 = 19.2670, m9 = 20.4033 (reported: 19.27 -> matches m10, -1.13 vs m9)
- KID Ours: m10 = 20.9600, m9 = 22.4389 (reported: 20.96 -> matches m10 exactly)
(Additionally, Table 5 omits Moongate and reports Ours KID = 22.43, matching m9 = 22.4389.) The exact Table 1 row 'Ours | 0.795 | 0.775 | 20.96' therefore combines N=9 alignment means with an N=10 KID mean without disclosure.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Recomputing the Mean column of Table 7 (Appendix) and comparing against the headline aggregates in Table 1 reveals an undisclosed sample-set mismatch inside the same table rows. For all four Image-alignment rows (Textual Inversion, DreamBooth, Ours w/ fine-tune all, Ours) and the Ours / Ours (w/ fine-tune all) Text-alignment rows, the reported Mean matches the 9-dataset average excluding Moongate (raising Image-alignment by +0.008 to +0.016 relative to the 10-dataset mean, because Moongate has the lowest Image-alignment across all methods). In contrast, for all five validation KID rows in the exact same tables, the reported Mean matches the 10-dataset average including Moongate (lowering KID by -1.13 to -1.48 relative to the 9-dataset mean, because Moongate has one of the lowest KIDs). In Table 5 (V* ablation), where Moongate is omitted from the table columns, the authors instead report the 9-dataset KID mean for Ours (22.43 vs 20.96). While the qualitative ordering of methods is unchanged, Table 1 mixes incompatible dataset denominators (N=9 vs N=10) within the same row without disclosure.
  - **Anchor (Table 1 (Single-Concept results), `table`, `parsed/tables/table_1.json`):**
    > Ours | 0.795 | 0.775 | 20.96
  - **Anchor (Table 1 (Single-Concept results), `table`, `parsed/tables/table_1.json`):**
    > Textual Inversion | 0.670 | 0.827 | 22.27
  - **Anchor (Table 1 (Single-Concept results), `table`, `parsed/tables/table_1.json`):**
    > DreamBooth | 0.781 | 0.776 | 32.53
  - **Anchor (Table 7 (Per-dataset Text-alignment, Ours), `table`, `parsed/tables/table_7.json`):**
    > Ours | 0.772 | 0.791 | 0.828 | 0.848 | 0.798 | 0.764 | 0.768 | 0.800 | 0.787 | 0.771 | 0.795
  - **Anchor (Table 7 (Per-dataset Image-alignment, Ours), `table`, `parsed/tables/table_7.json`):**
    > Ours | 0.665 | 0.744 | 0.784 | 0.829 | 0.769 | 0.684 | 0.849 | 0.735 | 0.767 | 0.814 | 0.775
  - **Anchor (Table 7 (Per-dataset Validation KID, Ours), `table`, `parsed/tables/table_7.json`):**
    > Ours | 7.65 | 9.00 | 26.82 | 40.33 | 8.77 | 19.46 | 27.39 | 36.47 | 15.77 | 17.94 | 20.96
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 1, Table 5, Table 7, and a full-text search of the paper and appendix. There is zero disclosure anywhere in the paper that Moongate is excluded from the CLIP text/image-alignment averages (N=9) while retained in the validation KID averages (N=10). In Table 7, all four Image-alignment rows and Ours / Ours (w/ fine-tune all) Text-alignment rows match the 9-dataset mean excluding Moongate (e.g., Ours Image-alignment: m9 = 0.7750 vs m10 = 0.7640; Ours Text-alignment: m9 = 0.7950 vs m10 = 0.7927), whereas all five validation KID rows match the 10-dataset mean including Moongate (e.g., Ours KID: m10 = 20.9600 vs m9 = 22.4389). Table 5 further confirms this discrepancy by omitting Moongate and reporting KID = 22.43 for Ours (matching m9). Because Moongate has the lowest Image-alignment and among the lowest KIDs, mixing N=9 and N=10 in the same Table 1 row shifts both reported metrics in the favorable direction without disclosure.
  - **Anchor (Appendix C (Implementation and Experiment Details — Datasets), `appendix`, `parsed/paper.md`):**
    > All datasets in the paper were captured manually or downloaded from Unsplash except Moongate \cite{liu2020towards}.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 1)

Preserved for precision auditing, false-positive analysis, and prompt tuning.

<details>
<summary>Expand 1 withdrawn ticket(s)</summary>

### [LOW] Human preference study (Table 2) reports undefined ± margins and includes a near-chance result (51.62 ± 2.62%) spanning below 50% (`tkt_9a1b2f8d41c2`)

- **Verdict:** `WITHDRAWN`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Section 4.3 reports collecting 800 responses per questionnaire for paired Amazon Mechanical Turk comparisons, and Table 2 presents win percentages with ± margins (2.09%–2.72%). Neither the text nor the caption defines whether ± denotes standard error, cluster-adjusted SE, or a confidence interval; the values are consistently 1.38×–1.97× larger than the simple binomial SE at N=800 (1.20%–1.77%) and smaller than a 95% CI (2.36%–3.46%). Furthermore, the caption states that the method is preferred over baselines in both image- and text-alignment, even though the single-concept image-alignment preference over Textual Inversion is 51.62 ± 2.62% (lower bound 49.00%, well within chance).

**Evidence Anchors:**
- **Location:** Section 4.3 (Human Preference Study) (`text`, file `parsed/paper.md`)
> We collect $800$ responses for each questionnaire.
- **Location:** Table 2 caption (`table`, file `parsed/paper.md`)
> Human preference study. For each paired comparison, our method is preferred (over $\geq 50%$) over the baseline in both image- and text-alignment.

**Math / Logic Trace:**

For a binomial proportion p at N=800, SE = sqrt(p(1-p)/800). Across all 18 entries in Table 2, the reported ± margin ranges from 1.38x to 1.97x the binomial SE (e.g., for 51.62 ± 2.62%, SE = 1.77%, 95% CI = 3.46%, and the lower bound 51.62 - 2.62 = 49.00% < 50%). Note that the text itself partially acknowledges TI's comparable image-alignment in the caption, so the impact is localized.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Section 4.3 reports collecting 800 responses per questionnaire for paired Amazon Mechanical Turk comparisons, and Table 2 presents win percentages with ± margins (2.09%–2.72%). Neither the text nor the caption defines whether ± denotes standard error, cluster-adjusted SE, or a confidence interval; the values are consistently 1.38×–1.97× larger than the simple binomial SE at N=800 (1.20%–1.77%) and smaller than a 95% CI (2.36%–3.46%). Furthermore, the caption states that the method is preferred over baselines in both image- and text-alignment, even though the single-concept image-alignment preference over Textual Inversion is 51.62 ± 2.62% (lower bound 49.00%, well within chance).
  - **Anchor (Section 4.3 (Human Preference Study), `text`, `parsed/paper.md`):**
    > We collect $800$ responses for each questionnaire.
  - **Anchor (Table 2 caption, `table`, `parsed/paper.md`):**
    > Human preference study. For each paired comparison, our method is preferred (over $\geq 50%$) over the baseline in both image- and text-alignment.
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** While the reviewer is correct that the ± margin in Table 2 is never explicitly defined and that 51.62 ± 2.62% overlaps 50% (lower bound 49.00%), labeling this 'non_significant_spin' is overstated because the Table 2 caption itself explicitly caveats the Textual Inversion single-concept image-alignment result ('Textual Inversion seems to overfit to target images and thus has a similar image-alignment as ours'). Additionally, the paper makes no formal hypothesis-test p-value claims for Table 2, and the inflated ± values relative to simple binomial SE at N=800 (1.38x–1.97x) are consistent with prompt/item-level or cluster-adjusted variation rather than artificially narrow error bars.
  - **Anchor (Table 2 caption, `table`, `parsed/paper.md`):**
    > Textual Inversion seems to overfit to target images and thus has a similar image-alignment as ours but performs worse on text-alignment in the single-concept setting.
- **R3 — `reviewer` (gemini-4-helium-medium):** `CHALLENGED` → `WITHDRAWN`
  - **Rationale:** Withdrawing the 'non_significant_spin' ticket in light of the Meta-Reviewer's citation of the second sentence of Table 2's caption, which explicitly qualifies the single-concept image-alignment comparison against Textual Inversion as similar ('has a similar image-alignment as ours'). Because the paper makes no formal p-value claim in Table 2 and the reported ± margins are wider than simple binomial SE at N=800 (rather than misleadingly narrow), this does not rise to a substantive spin violation; the lack of an explicit definition for ± remains at most a minor reporting ambiguity.
  - **Anchor (Table 2 caption, `table`, `parsed/paper.md`):**
    > Textual Inversion seems to overfit to target images and thus has a similar image-alignment as ours but performs worse on text-alignment in the single-concept setting.

</details>
