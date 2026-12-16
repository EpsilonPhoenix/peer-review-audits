# Audit Report: Inception-v4, Inception-ResNet and the Impact of Residual Connections on Learning

## Executive Summary

- **Paper ID:** `10_1609_aaai_v31i1_11231_4b1b21753d`
- **Status:** `completed`
- **Authors:** Christian Szegedy, Sergey Ioffe, Vincent Vanhoucke, Alexander A. Alemi
- **Year:** 2017
- **Venue:** Proceedings of the AAAI Conference on Artificial Intelligence
- **Discipline:** Physical Sciences
- **DOI:** `10.1609/aaai.v31i1.11231`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** Controlled comparative benchmark experiment: train Inception variants at similar computational cost on ILSVRC 2012 ImageNet and compare training curves and single-crop, multi-crop and ensemble top-1/top-5 error on the validation set (plus one test-server ensemble evaluation); no econometric identification strategy (no RCT/IV/DiD/RDD/OLS)
- **Generated At:** 2026-12-16 05:42:38 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 5 total (5 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 2 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 1 |
| Total Tickets | 3 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Section 5 Experimental Results, Figures 21-24; Section 6 Conclusions] (Tables: Table 2): Training with residual connections accelerates training of Inception networks significantly: Inception-ResNet-v1 trains much faster than similarly expensive Inception-v3, and Inception-ResNet-v2 trains much faster than Inception-v4, as shown in the validation error-versus-epoch curves.
  > leads to dramatically improved training speed for the Inception architecture. Also our latest models (with and without
- **`C2`** [Abstract; Section 5 Experimental Results, Tables 2-4, Figures 21-26] (Tables: Table 2, Table 3, Table 4): Residual Inception networks outperform similarly expensive non-residual Inception networks by only a thin margin, and final accuracy seems to mainly depend on model size rather than on residuals alone.
  > There is also some evidence of residual Inception networks outperforming similarly expensive Inception
- **`C3`** [Abstract; Section 3 architecture description; Section 5 Experimental Results, Table 2] (Tables: Table 2, Table 1): The new streamlined Inception-v4 and Inception-ResNet-v1/v2 architectures improve single-frame (single-crop, single-model) ILSVRC 2012 recognition significantly over earlier Inception-v3 and BN-Inception.
  > residual and non-residual Inception networks. These variations improve the single-frame recognition performance on
- **`C4`** [Section 3.3 Scaling of the Residuals; Figure 20] (Tables: Table 1): Scaling residuals down by a factor between 0.1 and 0.3 before adding them stabilizes training of very wide residual Inception networks (with more than 1000 filters, which otherwise died early in training) and does not harm final accuracy even where not strictly necessary.
  > training. In general we picked some scaling factors between
- **`C5`** [Abstract; Section 5 Experimental Results, Table 5] (Tables: Table 5, Table 4): An ensemble of one Inception-v4 plus three Inception-ResNet-v2 models (4 models, 144 crops) achieves 3.1% top-5 error on the full validation set and 3.08% top-5 error on the ILSVRC test set, outperforming the reported Inception-v3 and ResNet-151 ensembles at 3.6% top-5.
  > achieve 3.08% top-5 error on the test set of the ImageNet

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [LOW] Inception-ResNet-v2 block expansion is printed as 1154 channels instead of the required 1152 (`tkt_c8c55eb04ec2`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Figure 17 prints the final 1x1 expansion layer of the Inception-ResNet-v2 residual B block as 1154 channels, but the paper states that this expansion must match the depth of the input so it can be added to it. For Inception-ResNet-v2 the stem depth is 384 and Table 1 gives the Reduction-A m and n values as 384 and 384, so the Reduction-A output feeding the B blocks is 384 + 384 + 384 = 1152 channels, not 1154. The same arithmetic reproduces the printed sizes exactly for the other variants (Inception-v4: 384 + 256 + 384 = 1024, as in Figure 9; Inception-ResNet-v1: 256 + 256 + 384 = 896, as in Figure 11), confirming that 1154 is a two-channel error in the diagram. A reader implementing the printed size literally would get a shape mismatch and could not add the expansion to the input; the reported results were presumably produced with the correct 1152, so the findings themselves are unaffected.

**Evidence Anchors:**
- **Location:** Figure 17, 1x1 expansion layer of the Inception-ResNet-B block of Inception-ResNet-v2 (`text`, file `parsed/paper.md`)
> (1154 Linear)
- **Location:** Section 3.2, description of the filter-expansion layer (`text`, file `parsed/paper.md`)
> addition to match the depth of the input
- **Location:** Table 1, Inception-ResNet-v2 row (k, l, m, n) (`table`, file `parsed/paper.md`)
> Inception-ResNet-v2
> 256
> 256
> 384
> 384
- **Location:** Figure 3 stem output (also Figure 9 stem output), 384 channels feeding Reduction-A (`text`, file `parsed/paper.md`)
> 35x35x384
- **Location:** Figure 9, Reduction-A output depth for Inception-v4 (cross-check of the arithmetic) (`text`, file `parsed/paper.md`)
> Output: 17x17x1024

**Math / Logic Trace:**

Reduction-A output depth = stem (pooling-branch) depth + m + n (Figure 7 structure). Inception-v4: 384 + 256 + 384 = 1024, matching Figure 9. Inception-ResNet-v1: 256 + 256 + 384 = 896, matching the 896 expansion in Figure 11. Inception-ResNet-v2: 384 + 384 + 384 = 1152, but Figure 17 prints 1154, a discrepancy of exactly 2 channels. By the paper's own rule the expansion must match the input depth for the addition, so the printed value cannot be correct as drawn.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Figure 17 prints the final 1x1 expansion layer of the Inception-ResNet-v2 residual B block as 1154 channels, but the paper states that this expansion must match the depth of the input so it can be added to it. For Inception-ResNet-v2 the stem depth is 384 and Table 1 gives the Reduction-A m and n values as 384 and 384, so the Reduction-A output feeding the B blocks is 384 + 384 + 384 = 1152 channels, not 1154. The same arithmetic reproduces the printed sizes exactly for the other variants (Inception-v4: 384 + 256 + 384 = 1024, as in Figure 9; Inception-ResNet-v1: 256 + 256 + 384 = 896, as in Figure 11), confirming that 1154 is a two-channel error in the diagram. A reader implementing the printed size literally would get a shape mismatch and could not add the expansion to the input; the reported results were presumably produced with the correct 1152, so the findings themselves are unaffected.
  - **Anchor (Figure 17, 1x1 expansion layer of the Inception-ResNet-B block of Inception-ResNet-v2, `text`, `parsed/paper.md`):**
    > (1154 Linear)
  - **Anchor (Section 3.2, description of the filter-expansion layer, `text`, `parsed/paper.md`):**
    > addition to match the depth of the input
  - **Anchor (Table 1, Inception-ResNet-v2 row (k, l, m, n), `table`, `parsed/paper.md`):**
    > Inception-ResNet-v2
    > 256
    > 256
    > 384
    > 384
  - **Anchor (Figure 3 stem output (also Figure 9 stem output), 384 channels feeding Reduction-A, `text`, `parsed/paper.md`):**
    > 35x35x384
  - **Anchor (Figure 9, Reduction-A output depth for Inception-v4 (cross-check of the arithmetic), `text`, `parsed/paper.md`):**
    > Output: 17x17x1024
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified and no defense found in the text. The paper states the 1x1 filter-expansion layer must match the depth of the input for the addition. Reduction-A output depth is stem/pooling-branch depth plus m plus n from Table 1. For Inception-v4 this gives 384+256+384=1024, matching Figure 9; for Inception-ResNet-v1 it gives 256+256+384=896, matching the printed 896 expansion. Figure 3 identifies the stem used by both Inception-v4 and Inception-ResNet-v2 as 35x35x384, and Table 1 gives Inception-ResNet-v2 m=384, n=384, so the required expansion is 384+384+384=1152, not the 1154 printed in Figure 17. The formula is confirmed by exact matches for the other two variants, and nothing in the paper explains 1154. This is a minor documentation error: implementing it literally would cause a shape mismatch, but the reported results were presumably produced with the correct size.
  - **Anchor (Figure 17, expansion layer of Inception-ResNet-B block of Inception-ResNet-v2, `text`, `parsed/paper.md`):**
    > (1154 Linear)
  - **Anchor (Section 3.2, filter-expansion layer description, `text`, `parsed/paper.md`):**
    > addition to match the depth of the input
  - **Anchor (Table 1, Inception-ResNet-v2 row (k, l, m, n), `table`, `parsed/paper.md`):**
    > Inception-ResNet-v2
    > 256
    > 256
    > 384
    > 384
  - **Anchor (Figure 3 caption (stem shared by Inception-v4 and Inception-ResNet-v2), `text`, `parsed/paper.md`):**
    > Inception-ResNet-v2 networks. This is the input part of those networks.
  - **Anchor (Figure 3 stem output / Figure 9 stem output, `text`, `parsed/paper.md`):**
    > 35x35x384
  - **Anchor (Figure 9, Reduction-A output for Inception-v4 (cross-check), `text`, `parsed/paper.md`):**
    > Output: 17x17x1024
  - **Anchor (Figure 11, expansion layer for Inception-ResNet-v1 (cross-check), `text`, `parsed/paper.md`):**
    > (896 Linear)

### [LOW] Two figure captions misidentify the model they describe (`tkt_87354c5ff8ae`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Figure 23 opens by describing 'pure Inception-v3' versus a residual network, but its plotted legend lists inception-v4 and inception-resnet-v2 and its closing sentence compares against the traditional Inception-v4; the Inception-v3 wording appears copied from Figures 21 and 22, which are the v3 comparisons. Separately, Figure 18 calls its reduction module the one 'used by the wider Inception-ResNet-v1 network', but Figure 15 assigns Figure 18 to Inception-ResNet-v2, and Figure 12 is the smaller Inception-ResNet-v1's reduction module. A reader following the captions would misattribute which baseline curve is shown in Figure 23 and would attach the wrong reduction block to each residual network when rebuilding the models. The plotted data and tables are unaffected, so this is a localized documentation error.

**Evidence Anchors:**
- **Location:** Figure 23 caption, opening sentence (continued on the next line as 'v3 vs a residual Inception...') (`text`, file `parsed/paper.md`)
> Figure 23. Top-1 error evolution during training of pure Inception-
- **Location:** Figure 23 legend (`text`, file `parsed/paper.md`)
> inception-v4
- **Location:** Figure 23 legend (`text`, file `parsed/paper.md`)
> inception-resnet-v2
- **Location:** Figure 23 caption, closing sentence (`text`, file `parsed/paper.md`)
> traditional Inception-v4.
- **Location:** Figure 18 caption (`text`, file `parsed/paper.md`)
> Reduction-B module used by the wider Inception-ResNet-v1
- **Location:** Figure 15 caption (`text`, file `parsed/paper.md`)
> ResNet-v2 uses the blocks as described in Figures 3, 16, 7,17, 18

**Math / Logic Trace:**

Textual consistency check: Figure 23's legend (inception-v4, inception-resnet-v2) and closing sentence ('traditional Inception-v4') identify the non-residual curve as Inception-v4, contradicting its opening phrase 'pure Inception-v3'; Figures 21-22 are the v3 pair and run to 200 epochs, while Figure 23 runs to 160 epochs like the v4 pair in Figure 24. For Figure 18, Figure 15's caption lists Figure 18 among the Inception-ResNet-v2 blocks and Figure 12 is captioned as the smaller Inception-ResNet-v1's reduction module, contradicting Figure 18's own caption naming the 'wider Inception-ResNet-v1'. No computation is involved; the mismatch is between labels within the paper itself.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Figure 23 opens by describing 'pure Inception-v3' versus a residual network, but its plotted legend lists inception-v4 and inception-resnet-v2 and its closing sentence compares against the traditional Inception-v4; the Inception-v3 wording appears copied from Figures 21 and 22, which are the v3 comparisons. Separately, Figure 18 calls its reduction module the one 'used by the wider Inception-ResNet-v1 network', but Figure 15 assigns Figure 18 to Inception-ResNet-v2, and Figure 12 is the smaller Inception-ResNet-v1's reduction module. A reader following the captions would misattribute which baseline curve is shown in Figure 23 and would attach the wrong reduction block to each residual network when rebuilding the models. The plotted data and tables are unaffected, so this is a localized documentation error.
  - **Anchor (Figure 23 caption, opening sentence (continued on the next line as 'v3 vs a residual Inception...'), `text`, `parsed/paper.md`):**
    > Figure 23. Top-1 error evolution during training of pure Inception-
  - **Anchor (Figure 23 legend, `text`, `parsed/paper.md`):**
    > inception-v4
  - **Anchor (Figure 23 legend, `text`, `parsed/paper.md`):**
    > inception-resnet-v2
  - **Anchor (Figure 23 caption, closing sentence, `text`, `parsed/paper.md`):**
    > traditional Inception-v4.
  - **Anchor (Figure 18 caption, `text`, `parsed/paper.md`):**
    > Reduction-B module used by the wider Inception-ResNet-v1
  - **Anchor (Figure 15 caption, `text`, `parsed/paper.md`):**
    > ResNet-v2 uses the blocks as described in Figures 3, 16, 7,17, 18
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified from internal label contradictions, with no valid defense in the text. Figure 23 opens by describing pure Inception-v3, but its legend lists inception-v4 and inception-resnet-v2 and its closing sentence compares against the traditional Inception-v4, so the Inception-v3 wording is a copy error from the v3 figures. Separately, Figure 18 calls its module the Reduction-B used by the 'wider Inception-ResNet-v1', yet Figure 15 assigns Figure 18 to Inception-ResNet-v2 and Figure 12 is described as the module used by the smaller Inception-ResNet-v1. A reader following the captions would misattribute the Figure 23 baseline curve and attach the wrong reduction block to each residual network. The data and tables are unaffected, confirming the reviewer's minor/documentation scope.
  - **Anchor (Figure 23 caption, opening, `text`, `parsed/paper.md`):**
    > Figure 23. Top-1 error evolution during training of pure Inception-
  - **Anchor (Figure 23 caption, opening continued, `text`, `parsed/paper.md`):**
    > v3 vs a residual Inception of similar computational cost.
  - **Anchor (Figure 23 legend, `text`, `parsed/paper.md`):**
    > inception-v4
  - **Anchor (Figure 23 legend, `text`, `parsed/paper.md`):**
    > inception-resnet-v2
  - **Anchor (Figure 23 caption, closing sentence, `text`, `parsed/paper.md`):**
    > traditional Inception-v4.
  - **Anchor (Figure 18 caption, `text`, `parsed/paper.md`):**
    > Reduction-B module used by the wider Inception-ResNet-v1
  - **Anchor (Figure 15 caption, `text`, `parsed/paper.md`):**
    > ResNet-v2 uses the blocks as described in Figures 3, 16, 7,17, 18
  - **Anchor (Figure 12 caption, `text`, `parsed/paper.md`):**
    > This module used by the smaller Inception-ResNet-v1 network in


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 1)

Preserved for precision auditing, false-positive analysis, and prompt tuning.

<details>
<summary>Expand 1 withdrawn ticket(s)</summary>

### [MEDIUM] Residual final-accuracy advantage is at rounding resolution and sign-inconsistent for top-1 (`tkt_6c364603b73c`)

- **Verdict:** `WITHDRAWN`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Across Tables 2, 3 and 4 all six residual-versus-non-residual final-accuracy differences are 0.0 or 0.1 percentage points, the smallest unit the tables report. For top-1 error the residual model is better in 2 of the 6 comparisons, worse in 2 (including Inception-ResNet-v2 at 17.8% versus Inception-v4 at 17.7% in the full-set 144-crop Table 4, and the Figure 21 caption itself says the first residual model reached slightly worse final top-1 accuracy than Inception-v3) and tied in 2, so no general final top-1 advantage is established. The top-5 differences are never adverse (4 better, 2 tied), which is consistent with a very small top-5 edge, but its size is only about 50 images in 50,000 and cannot be separated from rounding or run-to-run variation: the paper reports a single training run and curve per model, with no repeated runs, variability estimates, or per-image predictions. The abstract hedges this as only 'some evidence ... by a thin margin' and Figure 25 concludes that final accuracy mainly depends on model size, so the training-speed conclusion stands; what is overstated is the unqualified figure-caption wording that each residual version reached 'slightly better' final accuracy.

**Evidence Anchors:**
- **Location:** Table 4, Inception-v4 row (144 crops) (`table`, file `parsed/paper.md`)
> Inception-v4
> 144
> 17.7%
> 3.8%
- **Location:** Table 4, Inception-ResNet-v2 row (144 crops) (`table`, file `parsed/paper.md`)
> Inception-ResNet-v2
> 144
> 17.8%
> 3.7%
- **Location:** Figure 21 caption (top-1 evolution, Inception-ResNet-v1 vs Inception-v3) (`text`, file `parsed/paper.md`)
> but reached slightly worse final accuracy than the
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> There is also some evidence of residual Inception networks outperforming similarly expensive Inception
- **Location:** Figure 25 caption (all four models, top-5) (`text`, file `parsed/paper.md`)
> seems to mainly depend on the model size.

**Math / Logic Trace:**

Residual-minus-non-residual differences from Tables 2-4 are: top-1: +0.1, -0.1, 0.0, 0.0, -0.1, +0.1 percentage points (2 residual wins, 2 losses, 2 ties); top-5: -0.1, -0.1, 0.0, -0.1, 0.0, -0.1 (4 wins, 0 losses, 2 ties). Every value is rounded to the nearest 0.1 point, so a reported 0.1-point gap is compatible with any true gap in (0.0, 0.2) points and a reported tie with (-0.1, +0.1): the rounding interval for a difference is wider than every reported margin. As a scale reference only (the paper provides no per-image predictions for a paired test and a single run per model for run-to-run variation), an independent-proportions standard error for a difference at n=50,000 is about 0.25 points near 20% error and 0.14 points near 5% error, i.e. 2.5x and 1.4x the 0.1-point margins. 0.1 point on 50,000 images is 50 images.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Across Tables 2, 3 and 4 all six residual-versus-non-residual final-accuracy differences are 0.0 or 0.1 percentage points, the smallest unit the tables report. For top-1 error the residual model is better in 2 of the 6 comparisons, worse in 2 (including Inception-ResNet-v2 at 17.8% versus Inception-v4 at 17.7% in the full-set 144-crop Table 4, and the Figure 21 caption itself says the first residual model reached slightly worse final top-1 accuracy than Inception-v3) and tied in 2, so no general final top-1 advantage is established. The top-5 differences are never adverse (4 better, 2 tied), which is consistent with a very small top-5 edge, but its size is only about 50 images in 50,000 and cannot be separated from rounding or run-to-run variation: the paper reports a single training run and curve per model, with no repeated runs, variability estimates, or per-image predictions. The abstract hedges this as only 'some evidence ... by a thin margin' and Figure 25 concludes that final accuracy mainly depends on model size, so the training-speed conclusion stands; what is overstated is the unqualified figure-caption wording that each residual version reached 'slightly better' final accuracy.
  - **Anchor (Table 4, Inception-v4 row (144 crops), `table`, `parsed/paper.md`):**
    > Inception-v4
    > 144
    > 17.7%
    > 3.8%
  - **Anchor (Table 4, Inception-ResNet-v2 row (144 crops), `table`, `parsed/paper.md`):**
    > Inception-ResNet-v2
    > 144
    > 17.8%
    > 3.7%
  - **Anchor (Figure 21 caption (top-1 evolution, Inception-ResNet-v1 vs Inception-v3), `text`, `parsed/paper.md`):**
    > but reached slightly worse final accuracy than the
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > There is also some evidence of residual Inception networks outperforming similarly expensive Inception
  - **Anchor (Figure 25 caption (all four models, top-5), `text`, `parsed/paper.md`):**
    > seems to mainly depend on the model size.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** The arithmetic in the ticket is correct: Tables 2-4 differences are 0.0 or 0.1 percentage points and top-1 signs vary across crop settings. As a major non-significant-spin flaw, however, the ticket is overstated and largely already addressed by the authors. The abstract claims only 'some evidence' of outperformance 'by a thin margin', Figure 25 says final accuracy 'seems to mainly depend on the model size', and the conclusions describe Inception-v4 as having 'roughly the same recognition performance' as Inception-ResNet-v2 and attribute gains to increased model size. The specific figure captions the ticket targets are scoped to single-crop evaluation on the non-blacklisted subset, and for those specific metrics Table 2 does show the stated direction (for example Inception-ResNet-v2 19.9% top-1 / 4.9% top-5 versus Inception-v4 20.0% / 5.0%); Figure 21 itself says the first residual model reached slightly worse final top-1 accuracy. Applying sign flips from the separate 12-crop and 144-crop full-set tables to invalidate those single-crop captions conflates evaluation settings, and 'slightly' already conveys the 0.1-point magnitude. The single-run, no-variability limitation is real but does not support a major spin charge against a paper that hedges its final-accuracy claim this explicitly, so the ticket is challenged as overstated / already addressed.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > There is also some evidence of residual Inception networks outperforming similarly expensive Inception
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > networks without residual connections by a thin margin.
  - **Anchor (Figure 25 caption, `text`, `parsed/paper.md`):**
    > seems to mainly depend on the model size.
  - **Anchor (Section 6 Conclusions, Inception-v4 bullet, `text`, `parsed/paper.md`):**
    > connections with roughly the same recognition performance as Inception-ResNet-v2.
  - **Anchor (Section 6 Conclusions, `text`, `parsed/paper.md`):**
    > just by virtue of the increased model size.
  - **Anchor (Figure 21 caption, `text`, `parsed/paper.md`):**
    > but reached slightly worse final accuracy than the
  - **Anchor (Table 2, Inception-ResNet-v2 row (single-crop, non-blacklisted subset), `table`, `parsed/paper.md`):**
    > Inception-ResNet-v2
    > 19.9%
    > 4.9%
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `DEFENDED`
  - **Rationale:** DEFENDED on a narrowed, caption-level ground. The meta-review concedes the numbers and mainly repeats hedges already acknowledged in R1 (abstract thin margin, model-size dependence); agreement on those hedges does not settle whether Figures 22-24 present a rounding-unit gap as a settled directional win. Granting the meta-reviewer's scope restriction arguendo and discarding Tables 3-4 crop settings gives a cleaner test available only from Table 2: for top-1, Inception-ResNet-v1 is worse than Inception-v3 (21.3% vs 21.2%) while Inception-ResNet-v2 is better than Inception-v4 (19.9% vs 20.0%), a one-win/one-loss split; top-5 favours the residual pair twice, but every one of the four scoped gaps is exactly the 0.1-point reporting step. Figures 22, 23 and 24 nevertheless announce 'slightly better' outcomes metric by metric without disclosing that step. The new enumeration shows why 'slightly' understates the resolution problem: rounding to one decimal makes any reported 0.1 gap compatible with a true gap approaching 0.00 points and up to just under 0.20 points (interval width 0.20), and on the approx. 48,300-image non-blacklisted subset a one-image count difference astride the 21.25% boundary (10,263 vs 10,264 images; 21.2484% vs 21.2505%) already prints as 21.2% vs 21.3%. Single-run variability therefore need not even be invoked. Tables 3-4 are secondary protocol-sensitivity evidence, not training-run conflation: the authors state they reran the multi-crop evaluations on the complete 50,000-image set, and at 12 crops the v1/v3 pair ties exactly (19.8%/4.6% both). The defended claim is thus only that caption-level final-accuracy wording outruns reporting resolution and is top-1 sign-split even in the scoped setting; the paper's hedged abstract and training-speed message are not disputed.
  - **Anchor (Table 2, Inception-v3 row (single-crop, non-blacklisted subset), `table`, `parsed/paper.md`):**
    > Inception-v3 [15]
    > 21.2%
    > 5.6%
  - **Anchor (Table 2, Inception-ResNet-v1 row (single-crop, non-blacklisted subset), `table`, `parsed/paper.md`):**
    > Inception-ResNet-v1
    > 21.3%
    > 5.5%
  - **Anchor (Table 2, Inception-v4 row (single-crop, non-blacklisted subset), `table`, `parsed/paper.md`):**
    > Inception-v4
    > 20.0%
    > 5.0%
  - **Anchor (Table 2, Inception-ResNet-v2 row (single-crop, non-blacklisted subset), `table`, `parsed/paper.md`):**
    > Inception-ResNet-v2
    > 19.9%
    > 4.9%
  - **Anchor (Figure 22 caption (top-5, Inception-ResNet-v1 vs Inception-v3), `text`, `parsed/paper.md`):**
    > much faster and reached slightly better final recall on the validation set.
  - **Anchor (Figure 23 caption (top-1, Inception-ResNet-v2 vs Inception-v4), `text`, `parsed/paper.md`):**
    > reached slightly better final accuracy than the
    > traditional Inception-v4.
  - **Anchor (Figure 24 caption (top-5, Inception-ResNet-v2 vs Inception-v4), `text`, `parsed/paper.md`):**
    > faster and reached slightly better final recall on the validation set.
  - **Anchor (Section 5, rerun of multi-crop results on complete validation set, `text`, `parsed/paper.md`):**
    > on the complete validation set consisting of
    > 50000 images.
  - **Anchor (Table 3, Inception-v3 row (12 crops, all 50000 images), `table`, `parsed/paper.md`):**
    > Inception-v3 [15]
    > 12
    > 19.8%
    > 4.6%
  - **Anchor (Table 3, Inception-ResNet-v1 row (12 crops, all 50000 images), `table`, `parsed/paper.md`):**
    > Inception-ResNet-v1
    > 12
    > 19.8%
    > 4.6%
  - **Verification Command (`analysis`):** `python3 - << 'PY'
# NEW R3 check answering the meta-review scope objection on its own terms:
# use ONLY Table 2 (single-crop, non-blacklisted subset), hardcoded below.
# No local files are read; every number is embedded in this script.

pairs = [
    # (label, non-residual %, residual %)
    ("Table2 ResNet-v1 vs Inception-v3 top-1", 21.2, 21.3),
    ("Table2 ResNet-v1 vs Inception-v3 top-5", 5.6, 5.5),
    ("Table2 ResNet-v2 vs Inception-v4 top-1", 20.0, 19.9),
    ("Table2 ResNet-v2 vs Inception-v4 top-5", 5.0, 4.9),
]

diffs = []
for label, nonres, res in pairs:
    d = round(res - nonres, 1)
    diffs.append(d)
    print(label + ": residual-minus-nonresidual = " + format(d, "+.1f") + " pp")

top1 = [diffs[0], diffs[2]]
top5 = [diffs[1], diffs[3]]
print("Scoped single-crop top-1 outcomes (negative=residual better): worse, better =", top1)
print("Scoped single-crop top-5 outcomes (negative=residual better):", top5)
assert top1 == [0.1, -0.1], "top-1 is sign-split even in the scoped setting"
assert all(abs(d) == 0.1 for d in diffs), "every scoped gap equals one reporting step"
print("All four scoped gaps have magnitude exactly 0.1 pp (one reporting step).")

# Caption inventory for the same scoped comparisons (hardcoded from captions).
captions = [
    ("Figure 21 top-1 ResNet-v1", "slightly worse"),
    ("Figure 22 top-5 ResNet-v1", "slightly better"),
    ("Figure 23 top-1 ResNet-v2", "slightly better"),
    ("Figure 24 top-5 ResNet-v2", "slightly better"),
]
for name, wording in captions:
    print(name + " caption wording: " + wording)

# Rounding-interval enumeration: values rounded to nearest 0.1 pp.
for nonres, res in [(21.2, 21.3), (20.0, 19.9)]:
    lo = (res - 0.05) - (nonres + 0.05)
    hi = (res + 0.05) - (nonres - 0.05)
    print("reported " + str(nonres) + "% vs " + str(res) +
          "%: true residual-minus-nonresidual in approx. (" + format(lo, ".2f") +
          ", " + format(hi, ".2f") + ") pp, width " + format(hi - lo, ".2f") + " pp")
    assert abs((hi - lo) - 0.2) < 1e-9

# One-image illustration on the approx. non-blacklisted subset:
# paper states about 1700 images were omitted from 50000.
n = 50000 - 1700
c1, c2 = 10263, 10264
p1 = c1 / n * 100
p2 = c2 / n * 100
print("counts " + str(c1) + "/" + str(n) + " = " + format(p1, ".4f") +
      "% rounds to " + str(round(p1, 1)) + "%; counts " + str(c2) + "/" + str(n) +
      " = " + format(p2, ".4f") + "% rounds to " + str(round(p2, 1)) +
      "%; difference = 1 image = " + format(p2 - p1, ".4f") + " pp")
assert round(p1, 1) == 21.2 and round(p2, 1) == 21.3
print("0.1 pp on approx. " + str(n) + " images = " + format(0.001 * n, ".1f") + " images")
print("CONCLUSION: even granting the single-crop scope restriction, top-1 is sign-split")
print("and every reported margin is a single rounding step whose true size can approach zero.")
PY` (exit `0` — Ran the embedded standalone script (exit 0). Table 2-only scoped gaps: top-1 +0.1 pp (ResNet-v1 worse) and -0.1 pp (ResNet-v2 better), top-5 -0.1/-0.1 pp; all magnitudes exactly 0.1 pp. Rounding intervals for a reported 0.1 gap are approx. (0.00, 0.20) pp and (-0.20, 0.00) pp, width 0.20 pp. One-image illustration on approx. 48,300 images: 10263/48300=21.2484% rounds to 21.2% and 10264/48300=21.2505% rounds to 21.3% (difference 0.0021 pp = 1 image); 0.1 pp = 48.3 images.)
- **R4 — `meta_reviewer` (muse-ember-1.1-max):** `DEFENDED` → `WITHDRAWN`
  - **Rationale:** The arithmetic is agreed: in Table 2 (single crop, non-blacklisted subset) every residual-minus-non-residual gap is 0.1 percentage points in magnitude, and for top-1 the pair directions split (Inception-ResNet-v1 21.3% vs Inception-v3 21.2% worse; Inception-ResNet-v2 19.9% vs Inception-v4 20.0% better), while top-5 favours both residual pairs. As a major non-significant-spin flaw, however, the ticket is refuted on its narrowed caption-level ground. Each scoped caption matches the Table 2 direction for its own metric and pair: Figure 21 itself says slightly worse top-1 for ResNet-v1, Figure 22 says slightly better top-5 for ResNet-v1, Figure 23 says slightly better top-1 for ResNet-v2 and Figure 24 slightly better top-5 for ResNet-v2, so the top-1 split is disclosed rather than hidden by a uniform-advantage claim, and no caption claims both pairs win top-1. The word 'slightly' already matches a 0.1-point observed gap, and rounding to one decimal does not overturn those directions: a reported 0.1 gap is compatible with a true gap in approx. (0.00, 0.20) pp or (-0.20, 0.00) pp, whose interior preserves sign (including the one-image boundary case, where the smaller count still has the smaller error). The paper's general final-accuracy claim is also hedged where it matters: the abstract offers only 'some evidence ... by a thin margin', Figure 25 says final accuracy 'seems to mainly depend on the model size', and the conclusions say Inception-v4 has roughly the same recognition performance as Inception-ResNet-v2, with gains just by virtue of increased model size. Non-significance is not established either: the paper reports single observed runs with no per-image predictions or repeats, so a paired same-test-set comparison cannot be tested (the independent-proportions scale in R1 is not a valid paired test), and Tables 3-4 protocol sensitivity is consistent with the thin-margin hedge rather than caption falsity. Finer reporting precision or repeated runs would be desirable, but that limitation does not sustain the ticket as formulated, so it is withdrawn.
  - **Anchor (Table 2, Inception-v3 row (single-crop, non-blacklisted subset), `table`, `parsed/paper.md`):**
    > Inception-v3 [15]
    > 21.2%
    > 5.6%
  - **Anchor (Table 2, Inception-ResNet-v1 row (single-crop, non-blacklisted subset), `table`, `parsed/paper.md`):**
    > Inception-ResNet-v1
    > 21.3%
    > 5.5%
  - **Anchor (Table 2, Inception-v4 row (single-crop, non-blacklisted subset), `table`, `parsed/paper.md`):**
    > Inception-v4
    > 20.0%
    > 5.0%
  - **Anchor (Table 2, Inception-ResNet-v2 row (single-crop, non-blacklisted subset), `table`, `parsed/paper.md`):**
    > Inception-ResNet-v2
    > 19.9%
    > 4.9%
  - **Anchor (Figure 21 caption (top-1, Inception-ResNet-v1 vs Inception-v3), `text`, `parsed/paper.md`):**
    > but reached slightly worse final accuracy than the
  - **Anchor (Figure 22 caption (top-5, Inception-ResNet-v1 vs Inception-v3), `text`, `parsed/paper.md`):**
    > much faster and reached slightly better final recall on the validation set.
  - **Anchor (Figure 23 caption (top-1, Inception-ResNet-v2 vs Inception-v4), `text`, `parsed/paper.md`):**
    > reached slightly better final accuracy than the
    > traditional Inception-v4.
  - **Anchor (Figure 24 caption (top-5, Inception-ResNet-v2 vs Inception-v4), `text`, `parsed/paper.md`):**
    > faster and reached slightly better final recall on the validation set.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > There is also some evidence of residual Inception networks outperforming similarly expensive Inception
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > networks without residual connections by a thin margin.
  - **Anchor (Figure 25 caption (all four models, top-5), `text`, `parsed/paper.md`):**
    > seems to mainly depend on the model size.
  - **Anchor (Section 6 Conclusions, Inception-v4 bullet, `text`, `parsed/paper.md`):**
    > connections with roughly the same recognition performance as Inception-ResNet-v2.
  - **Verification Command (`analysis`):** `python3 - << 'PY'
# R4 check: do the four scoped single-crop figure captions match Table 2 direction,
# and does rounding to 0.1 pp flip their sign? Hardcoded numbers only; no files read.
scoped = [
    ("Figure 21 top-1 ResNet-v1 vs Inception-v3", 21.2, 21.3, "slightly worse"),
    ("Figure 22 top-5 ResNet-v1 vs Inception-v3", 5.6, 5.5, "slightly better"),
    ("Figure 23 top-1 ResNet-v2 vs Inception-v4", 20.0, 19.9, "slightly better"),
    ("Figure 24 top-5 ResNet-v2 vs Inception-v4", 5.0, 4.9, "slightly better"),
]
for label, nonres, res, wording in scoped:
    d = round(res - nonres, 1)
    direction = "slightly better" if d < 0 else "slightly worse"
    match = (direction == wording)
    print(label + ": residual-minus-nonresidual = " + format(d, "+.1f") + " pp, Table 2 direction = " + direction + ", caption = " + wording + ", match = " + str(match))
    assert match
print("All four scoped caption directions match their Table 2 comparison; the top-1 split is disclosed (Figure 21 worse, Figure 23 better), not hidden.")

for nonres, res in [(21.2, 21.3), (5.6, 5.5), (20.0, 19.9), (5.0, 4.9)]:
    lo = round((res - 0.05) - (nonres + 0.05), 2)
    hi = round((res + 0.05) - (nonres - 0.05), 2)
    straddles = lo < 0 < hi
    print("reported " + str(nonres) + "% vs " + str(res) + "%: true residual-minus-nonresidual in approx. (" + format(lo, ".2f") + ", " + format(hi, ".2f") + ") pp; interior straddles zero = " + str(straddles))
    assert not straddles

n = 50000 - 1700
c1, c2 = 10263, 10264
p1 = c1 / n * 100
p2 = c2 / n * 100
print("One-image boundary case: " + str(c1) + "/" + str(n) + " = " + format(p1, ".4f") + "% and " + str(c2) + "/" + str(n) + " = " + format(p2, ".4f") + "%; the lower count still has the lower error, so the reported direction is preserved.")
assert round(p1, 1) == 21.2 and round(p2, 1) == 21.3 and p2 > p1
print("CONCLUSION: rounding to 0.1 pp leaves the sign of every scoped caption comparison intact (zero only at the interval boundary); 'slightly' correctly describes a 0.1 pp observed gap. The captions are directionally accurate for their stated single-crop comparisons.")
PY` (exit `0` — Ran the embedded standalone script (exit 0). All four scoped Table 2 gaps have magnitude 0.1 pp and the caption directions match (Figure 21 +0.1 pp slightly worse; Figures 22-24 -0.1 pp slightly better). Rounding intervals are approx. (0.00, 0.20) pp or (-0.20, 0.00) pp and do not straddle zero in their interior. One-image case: 10263/48300 = 21.2484% rounds to 21.2% and 10264/48300 = 21.2505% rounds to 21.3%, with the lower count still having the lower error, so the reported direction is preserved.)

</details>
