# Audit Report: ImageNet Large Scale Visual Recognition Challenge

## Executive Summary

- **Paper ID:** `arxiv_1409_0575_a8f53b994f`
- **Status:** `in_review`
- **Authors:** Olga Russakovsky, Jia Deng, Hao Su, Jonathan Krause, Sanjeev Satheesh, Sean Ma, Zhiheng Huang, Andrej Karpathy, Aditya Khosla, Michael Bernstein, Alexander C. Berg, Li Fei-Fei
- **Year:** 2014
- **Venue:** International Journal of Computer Vision
- **Discipline:** Physical Sciences
- **DOI:** `10.1007/s11263-015-0816-y`
- **arXiv ID:** `1409.0575`
- **Paper Type:** `methodological`
- **Identification Strategy:** No causal identification strategy; descriptive benchmark evaluation on fixed ILSVRC test sets using top-5 error and mean average precision (mAP), bootstrap confidence intervals, and observational per-class analyses
- **Generated At:** 2026-12-16 05:45:06 UTC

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

- **`C1`** [Image classification dataset construction > Image classification dataset statistics; Table 2 (table:clslocstats)] (Tables: table_2): The ILSVRC image classification (and single-object localization) benchmark covers 1000 object classes with approximately 1.2 million training images, 50 thousand validation images and 100 thousand test images.
  > There are 1000 object classes and approximately 1.2 million training images, 50 thousand validation images and 100 thousand test images.
- **`C2`** [Image classification dataset annotation > Empirical evaluation]: Image-classification annotations are highly accurate, at about 99.7% precision, based on manual checking of 1500 ILSVRC2012-2014 test images that found 5 annotation errors.
  > We found 5 annotation errors, corresponding as expected to $99.7%$ precision.
- **`C3`** [Results and analysis > Improvements over the years > Image classification and single-object localization improvement over the years; Statistical significance] (Tables: table_5, table_6, table_7, table_8): Winning-entry accuracy improved sharply over the challenge: classification error fell from 28.2% in 2010 to 6.7% in 2014 (4.2x reduction) and single-object localization error from 42.5% to 25.3% (1.7x); on the unchanged dataset since 2012 the reductions were 2.4x and 1.3x respectively, with winner-versus-runner-up differences significant at the 99.9% bootstrap level.
  > The dataset has not changed since 2012, and there has been a 2.4x reduction in image classification error (from $16.4%$ to $6.7%$) and a 1.3x in single-object localization error (from $33.5%$ to $25.3%$) in the past three years.
- **`C4`** [Results and analysis > Object detection improvement over the years] (Tables: table_4, table_6, table_7): Object-detection winning mAP rose from 22.6% in 2013 to 43.9% in 2014 (+21.3 points, about 1.9x), and the authors attribute most of this increase to algorithmic innovation rather than to the larger 2014 detection training set or added classification training data, which account for roughly 1-4 absolute mAP points in the cited same-model comparisons.
  > In summary, we conclude that the absolute $21.3%$ increase in mAP between winning entries of ILSVRC2013 ($22.6%$ mAP) and of ILSVRC2014 ($43.9%$ mAP) is the result of impressive algorithmic innovation and not just a consequence of increased training data.
- **`C5`** [Human accuracy on large-scale image classification > Quantitative comparison of human and computer accuracy, Annotator 1 and Annotator 2; Table 9] (Tables: table_9): A trained expert human annotator (A1) beat the winning 2014 GoogLeNet classifier on a 1500-image test sample: 5.1% human top-5 error versus 6.8% GoogLeNet error on the same sample (about 1.7 points, one-sided z-test p=0.022); a less-trained annotator (A2, n=258) was much worse at 12.0% error.
  > The human error was estimated to be $5.1%$. Thus, annotator A1 achieves a performance superior to GoogLeNet, by approximately $1.7%$.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 5)

### [MEDIUM] Paired human-GoogLeNet outcomes analysed with an unpaired two-proportion test (`tkt_ccc01c315da4`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Annotator A1 and GoogLeNet were scored on the same 1500 test images, with 72 images right only for the human and 46 right only for GoogLeNet. The paper nevertheless says the two proportions were compared with a z-test and reports a one-sided p-value of 0.022, which an unpaired pooled calculation reproduces (p=0.0223) but which ignores the pairing shown in Table 9. A paired exact McNemar calculation on the discordant pairs gives p=0.0105 one-sided and p=0.0210 two-sided. The reported test and p-value are therefore not the right analysis for this design, and the one-sided choice is not justified in the text; importantly, the corrected paired result still supports A1's advantage on these 1500 images, so this error changes the reported evidence rather than overturning that comparison.

**Evidence Anchors:**
- **Location:** Human accuracy on large-scale image classification, Annotator 1 paragraph (`text`, file `parsed/paper.md`)
> comparing the two proportions with a z-test yields a one-sided $p$-value of $p = 0.022$
- **Location:** Human accuracy on large-scale image classification, Annotator 1 paragraph (`text`, file `parsed/paper.md`)
> The GoogLeNet classification error on this sample was estimated to be $6.8%$
- **Location:** Table 9, A1 column (first number in the row) (`table`, file `parsed/paper.md`)
> | Human succeeds, GoogLeNet fails | 72 | 8 |
- **Location:** Table 9, A1 column (first number in the row) (`table`, file `parsed/paper.md`)
> | Human fails, GoogLeNet succeeds | 46 | 24 |
- **Location:** Table 9, A1 column (first number in the row) (`table`, file `parsed/paper.md`)
> | Human succeeds, GoogLeNet succeeds | 1352 | 219 |
- **Location:** Table 9, A1 column (first number in the row) (`table`, file `parsed/paper.md`)
> | Human fails, GoogLeNet fails | 30 | 7 |

**Math / Logic Trace:**

From Table 9 for A1: human failures = 46+30 = 76 (5.07%), GoogLeNet failures = 72+30 = 102 (6.80%), difference 1.73 points on the same images. Unpaired pooled z: pooled proportion 178/3000=0.05933, SE=0.008627, z=2.009, one-sided p=0.0223 (reported 0.022) and two-sided p=0.0445. The design is paired, so inference should use only discordant pairs (72 vs 46). Exact binomial McNemar tail is 0.0105 one-sided, 0.0210 two-sided. Because both outcomes come from identical images, the unpaired standard error treats 1500 paired observations as 3000 independent ones and uses the wrong variance for the difference.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Annotator A1 and GoogLeNet were scored on the same 1500 test images, with 72 images right only for the human and 46 right only for GoogLeNet. The paper nevertheless says the two proportions were compared with a z-test and reports a one-sided p-value of 0.022, which an unpaired pooled calculation reproduces (p=0.0223) but which ignores the pairing shown in Table 9. A paired exact McNemar calculation on the discordant pairs gives p=0.0105 one-sided and p=0.0210 two-sided. The reported test and p-value are therefore not the right analysis for this design, and the one-sided choice is not justified in the text; importantly, the corrected paired result still supports A1's advantage on these 1500 images, so this error changes the reported evidence rather than overturning that comparison.
  - **Anchor (Human accuracy on large-scale image classification, Annotator 1 paragraph, `text`, `parsed/paper.md`):**
    > comparing the two proportions with a z-test yields a one-sided $p$-value of $p = 0.022$
  - **Anchor (Human accuracy on large-scale image classification, Annotator 1 paragraph, `text`, `parsed/paper.md`):**
    > The GoogLeNet classification error on this sample was estimated to be $6.8%$
  - **Anchor (Table 9, A1 column (first number in the row), `table`, `parsed/paper.md`):**
    > | Human succeeds, GoogLeNet fails | 72 | 8 |
  - **Anchor (Table 9, A1 column (first number in the row), `table`, `parsed/paper.md`):**
    > | Human fails, GoogLeNet succeeds | 46 | 24 |
  - **Anchor (Table 9, A1 column (first number in the row), `table`, `parsed/paper.md`):**
    > | Human succeeds, GoogLeNet succeeds | 1352 | 219 |
  - **Anchor (Table 9, A1 column (first number in the row), `table`, `parsed/paper.md`):**
    > | Human fails, GoogLeNet fails | 30 | 7 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed independently. Table 9 scores A1 and GoogLeNet on the same 1500 images (discordant counts 72 vs 46, both-fail 30). The reported one-sided p=0.022 is reproduced by an unpaired pooled two-proportion z-test (z=2.009, p=0.0223), not by a paired analysis; exact McNemar on the discordant pairs gives p=0.0105 one-sided and p=0.0210 two-sided. No footnote, discussion passage or table note defends the unpaired/one-sided choice (the conclusions merely repeat p=0.022). The flaw therefore misstates the evidence for this comparison, but the corrected paired result still supports A1's advantage on these 1500 images, so the ticket's minor scope is right.
  - **Anchor (Human accuracy on large-scale image classification, Annotator 1 paragraph, `text`, `parsed/paper.md`):**
    > comparing the two proportions with a z-test yields a one-sided $p$-value of $p = 0.022$
  - **Anchor (Human accuracy on large-scale image classification, Annotator 1 paragraph, `text`, `parsed/paper.md`):**
    > The GoogLeNet classification error on this sample was estimated to be $6.8%$
  - **Anchor (Table 9, A1 column (first number in the row), `table`, `parsed/paper.md`):**
    > | Human succeeds, GoogLeNet fails | 72 | 8 |
  - **Anchor (Table 9, A1 column (first number in the row), `table`, `parsed/paper.md`):**
    > | Human fails, GoogLeNet succeeds | 46 | 24 |
  - **Anchor (Table 9, A1 column (first number in the row), `table`, `parsed/paper.md`):**
    > | Human succeeds, GoogLeNet succeeds | 1352 | 219 |
  - **Anchor (Table 9, A1 column (first number in the row), `table`, `parsed/paper.md`):**
    > | Human fails, GoogLeNet fails | 30 | 7 |
  - **Verification Command (`analysis`):** `python3 -c "import math; n=1500; hf=76; gf=102; pp=(hf+gf)/(2*n); se=math.sqrt(pp*(1-pp)*(2/n)); z=(gf/n-hf/n)/se; print('unpaired_z',round(z,4)); print('unpaired_one_sided_p',round(0.5*math.erfc(z/math.sqrt(2)),4)); d=118; tail=sum(math.comb(d,k) for k in range(72,119)); print('paired_exact_one_sided_p',round(tail/2**d,4)); print('paired_exact_two_sided_p',round(2*tail/2**d,4))"` (exit `0` — unpaired_z 2.0093; unpaired_one_sided_p 0.0223; paired_exact_one_sided_p 0.0105; paired_exact_two_sided_p 0.021)

### [MEDIUM] Deformability subgroup exceptions declared significant by a point-outside-one-interval rule (`tkt_d5a7287dd48e`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the natural/man-made split of the deformability analysis, the paper calls two differences statistically significant even though it never tests the difference between the two groups. For natural-object localization it relies on the other estimate (85.8%) falling only 0.1 point outside the natural-deformable interval (87.9%, interval 85.9-90.1%). For man-made detection it likewise compares 38.5% (interval 35.2-41.7%) with 33.0% without a difference test. When the uncertainty of both groups is included, using the plotted intervals for the second group in the same figure, the differences are about 2.1 points with an approximate two-sided p=0.30 and 5.5 points with p=0.13; both approximate 95% intervals for the difference include zero. These two exception sentences are therefore unsupported as reported, although this does not overturn the larger overall rigid-versus-deformable and texture gaps reported elsewhere in the same section.

**Evidence Anchors:**
- **Location:** Current state of categorical object recognition, per-class accuracy as a function of object properties, experimental setup (`text`, file `parsed/paper.md`)
> To evaluate statistical significance, we compute the $95%$ confidence interval for accuracy using bootstrapping: we repeatedly sample the object classes within the bin with replacement, discard some as needed to normalize by scale, and compute the average accuracy of the ``optimistic'' model on the remaining classes.
- **Location:** Current state of categorical object recognition, deformability within instance paragraph (`text`, file `parsed/paper.md`)
> There are two cases where the differences in performance are statistically significant.
- **Location:** Current state of categorical object recognition, deformability within instance paragraph (`text`, file `parsed/paper.md`)
> First, for single-object localization, natural deformable objects are easier than natural rigid objects: localization accuracy of $87.9%$ (CI $85.9%- 90.1%$) on natural deformable objects is higher than $85.8%$ on natural rigid objects -- falling slightly outside the $95%$ confidence interval.
- **Location:** Current state of categorical object recognition, deformability within instance paragraph (`text`, file `parsed/paper.md`)
> Second, for object detection, man-made rigid objects are easier than man-made deformable objects: $38.5%$ mAP (CI $35.2%-41.7%$) on man-made rigid objects is higher than $33.0%$ mAP on man-made deformable objects.

**Math / Logic Trace:**

A point falling outside another group's 95% interval is not a 5% test of the difference: for disjoint groups the standard error of the difference is sqrt(SE1^2+SE2^2), which exceeds SE1 whenever SE2>0. Converting the reported/plotted 95% interval widths to approximate standard errors (width/3.92): natural localization SEs are about 1.07 (deformable, 85.9-90.1) and 1.74 (rigid, plotted about 82.0-88.8), so SE(diff)=2.04, diff=2.1, z=1.03, p=0.30. Man-made detection SEs are about 1.66 (rigid, 35.2-41.7) and 3.27 (deformable, plotted about 26.5-39.3), so SE(diff)=3.66, diff=5.5, z=1.50, p=0.13. Both difference intervals include zero, contradicting the claimed two significant exceptions.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the natural/man-made split of the deformability analysis, the paper calls two differences statistically significant even though it never tests the difference between the two groups. For natural-object localization it relies on the other estimate (85.8%) falling only 0.1 point outside the natural-deformable interval (87.9%, interval 85.9-90.1%). For man-made detection it likewise compares 38.5% (interval 35.2-41.7%) with 33.0% without a difference test. When the uncertainty of both groups is included, using the plotted intervals for the second group in the same figure, the differences are about 2.1 points with an approximate two-sided p=0.30 and 5.5 points with p=0.13; both approximate 95% intervals for the difference include zero. These two exception sentences are therefore unsupported as reported, although this does not overturn the larger overall rigid-versus-deformable and texture gaps reported elsewhere in the same section.
  - **Anchor (Current state of categorical object recognition, per-class accuracy as a function of object properties, experimental setup, `text`, `parsed/paper.md`):**
    > To evaluate statistical significance, we compute the $95%$ confidence interval for accuracy using bootstrapping: we repeatedly sample the object classes within the bin with replacement, discard some as needed to normalize by scale, and compute the average accuracy of the ``optimistic'' model on the remaining classes.
  - **Anchor (Current state of categorical object recognition, deformability within instance paragraph, `text`, `parsed/paper.md`):**
    > There are two cases where the differences in performance are statistically significant.
  - **Anchor (Current state of categorical object recognition, deformability within instance paragraph, `text`, `parsed/paper.md`):**
    > First, for single-object localization, natural deformable objects are easier than natural rigid objects: localization accuracy of $87.9%$ (CI $85.9%- 90.1%$) on natural deformable objects is higher than $85.8%$ on natural rigid objects -- falling slightly outside the $95%$ confidence interval.
  - **Anchor (Current state of categorical object recognition, deformability within instance paragraph, `text`, `parsed/paper.md`):**
    > Second, for object detection, man-made rigid objects are easier than man-made deformable objects: $38.5%$ mAP (CI $35.2%-41.7%$) on man-made rigid objects is higher than $33.0%$ mAP on man-made deformable objects.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed. The text grounds significance in one group's point estimate falling outside the other group's 95% interval (85.8% vs lower bound 85.9% for natural localization; analogously 33.0% vs 35.2%-41.7% for man-made detection) and never tests the difference between groups. A point-outside-one-interval rule ignores the second group's uncertainty. Using the figure's error bars for the second groups (natural rigid localization about 82.0%-88.8%; man-made deformable detection about 26.5%-39.3%, consistent with the plotted bars in opt_vs_natural_deformable_bootstrap.png), approximate difference tests give 2.1 points, p~0.30 and 5.5 points, p~0.13, with 95% intervals for the differences including zero. The two 'statistically significant' exception sentences are unsupported as reported; the larger overall deformability/texture gaps elsewhere are not overturned.
  - **Anchor (Current state of categorical object recognition, per-class accuracy as a function of object properties, experimental setup, `text`, `parsed/paper.md`):**
    > To evaluate statistical significance, we compute the $95%$ confidence interval for accuracy using bootstrapping: we repeatedly sample the object classes within the bin with replacement, discard some as needed to normalize by scale, and compute the average accuracy of the ``optimistic'' model on the remaining classes.
  - **Anchor (Current state of categorical object recognition, deformability within instance paragraph, `text`, `parsed/paper.md`):**
    > There are two cases where the differences in performance are statistically significant.
  - **Anchor (Current state of categorical object recognition, deformability within instance paragraph, `text`, `parsed/paper.md`):**
    > First, for single-object localization, natural deformable objects are easier than natural rigid objects: localization accuracy of $87.9%$ (CI $85.9%- 90.1%$) on natural deformable objects is higher than $85.8%$ on natural rigid objects -- falling slightly outside the $95%$ confidence interval.
  - **Anchor (Current state of categorical object recognition, deformability within instance paragraph, `text`, `parsed/paper.md`):**
    > Second, for object detection, man-made rigid objects are easier than man-made deformable objects: $38.5%$ mAP (CI $35.2%-41.7%$) on man-made rigid objects is higher than $33.0%$ mAP on man-made deformable objects.
  - **Verification Command (`analysis`):** `python3 -c "import math; tests=[(87.9,85.9,90.1,85.8,82.0,88.8),(38.5,35.2,41.7,33.0,26.5,39.3)]; [print('diff',round(a-b,2),'two_sided_p',round(math.erfc(abs((a-b)/math.sqrt(((d-c)/3.92)**2+((f-e)/3.92)**2))/math.sqrt(2)),4)) for a,c,d,b,e,f in tests]"` (exit `0` — diff 2.1 two_sided_p 0.303; diff 5.5 two_sided_p 0.1331)

### [MEDIUM] Oracle union of two annotators treated as an optimistic classifier despite positively associated errors (`tkt_2c6d842dcdb3`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** On the 204 images labelled by both annotators, the paper says the two people do not exhibit strong overlap and approximates an optimistic human classifier by counting an image correct if at least one annotator was correct, giving a 2.4% error rate. That rule needs the answer key to choose which annotator to believe on each image, so 2.4% is an oracle upper bound, not the performance of any described team or ensemble rule. The counts also contradict the weak-overlap interpretation: the annotators agreed on right/wrong for 87.7% of shared images, both were wrong on 5 images versus 1.29 expected under independence from their margins, and correctness is positively associated (odds ratio 7.63, phi 0.25, log-odds z=3.12). The later hint that human errors are not strongly correlated and ensembles may therefore reduce error does not follow from these counts. This affects only the 204-image overlap discussion and ensemble hint, not A1's separate 1500-image comparison.

**Evidence Anchors:**
- **Location:** Human accuracy on large-scale image classification, annotator comparison paragraph (`text`, file `parsed/paper.md`)
> Of a total of 204 images that both A1 and A2 labeled, 174 ($85%$) were correctly labeled by both A1 and A2, 19 ($9%$) were correctly labeled by A1 but not A2, 6 ($3%$) were correctly labeled by A2 but not A1, and 5 ($2%$) were incorrectly labeled by both.
- **Location:** Human accuracy on large-scale image classification, annotator comparison paragraph (`text`, file `parsed/paper.md`)
> In particular, our results suggest that the human annotators do not exhibit strong overlap in their predictions.
- **Location:** Human accuracy on large-scale image classification, annotator comparison paragraph (`text`, file `parsed/paper.md`)
> We can approximate the performance of an ``optimistic'' human classifier by assuming an image to be correct if at least one of A1 or A2 correctly labeled the image.
- **Location:** Human accuracy on large-scale image classification, annotator comparison paragraph (`text`, file `parsed/paper.md`)
> On this sample of 204 images, we approximate the error rate of an ``optimistic'' human annotator at $2.4%$, compared to the GoogLeNet error rate of $4.9%$.
- **Location:** Human accuracy on large-scale image classification, conclusions from human image classification experiments (`text`, file `parsed/paper.md`)
> Our results also hint that human errors are not strongly correlated and that human ensembles may further reduce human error rate.

**Math / Logic Trace:**

Shared-image counts are 174 both correct, 19 A1-only correct, 6 A2-only correct, 5 both wrong (n=204). Agreement on correctness is (174+5)/204=87.7%. Margins: A1 wrong on 11/204 and A2 wrong on 24/204, so independence predicts 204*(11/204)*(24/204)=1.29 both-wrong images, versus 5 observed. Odds ratio=(174*5)/(19*6)=7.63, phi=0.250, log-odds SE=0.652, z=3.12, two-sided p=0.0018, i.e. positive association rather than independence. Separately, 'correct if at least one correct' uses the ground-truth label to select the correct annotator image by image; no selector available at prediction time is specified or evaluated, so the resulting 5/204=2.45% cannot be interpreted as an ensemble's achievable error.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** On the 204 images labelled by both annotators, the paper says the two people do not exhibit strong overlap and approximates an optimistic human classifier by counting an image correct if at least one annotator was correct, giving a 2.4% error rate. That rule needs the answer key to choose which annotator to believe on each image, so 2.4% is an oracle upper bound, not the performance of any described team or ensemble rule. The counts also contradict the weak-overlap interpretation: the annotators agreed on right/wrong for 87.7% of shared images, both were wrong on 5 images versus 1.29 expected under independence from their margins, and correctness is positively associated (odds ratio 7.63, phi 0.25, log-odds z=3.12). The later hint that human errors are not strongly correlated and ensembles may therefore reduce error does not follow from these counts. This affects only the 204-image overlap discussion and ensemble hint, not A1's separate 1500-image comparison.
  - **Anchor (Human accuracy on large-scale image classification, annotator comparison paragraph, `text`, `parsed/paper.md`):**
    > Of a total of 204 images that both A1 and A2 labeled, 174 ($85%$) were correctly labeled by both A1 and A2, 19 ($9%$) were correctly labeled by A1 but not A2, 6 ($3%$) were correctly labeled by A2 but not A1, and 5 ($2%$) were incorrectly labeled by both.
  - **Anchor (Human accuracy on large-scale image classification, annotator comparison paragraph, `text`, `parsed/paper.md`):**
    > In particular, our results suggest that the human annotators do not exhibit strong overlap in their predictions.
  - **Anchor (Human accuracy on large-scale image classification, annotator comparison paragraph, `text`, `parsed/paper.md`):**
    > We can approximate the performance of an ``optimistic'' human classifier by assuming an image to be correct if at least one of A1 or A2 correctly labeled the image.
  - **Anchor (Human accuracy on large-scale image classification, annotator comparison paragraph, `text`, `parsed/paper.md`):**
    > On this sample of 204 images, we approximate the error rate of an ``optimistic'' human annotator at $2.4%$, compared to the GoogLeNet error rate of $4.9%$.
  - **Anchor (Human accuracy on large-scale image classification, conclusions from human image classification experiments, `text`, `parsed/paper.md`):**
    > Our results also hint that human errors are not strongly correlated and that human ensembles may further reduce human error rate.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** Challenged as overstated. The arithmetic behind the ticket is correct (the 2.4% union necessarily uses the answer key, and correctness is positively associated, OR=7.63), but the paper transparently labels this an 'optimistic' classifier 'by assuming' an image is correct if at least one annotator was correct -- the same best-case 'optimistic' framing it defines for the current-state analyses -- and does not claim a deployable selector achieves 2.4%. The correlation leg also conflates significance with strength: phi=0.25 and kappa=0.23 are weak-to-moderate, expected agreement under independence given the margins is already 84.1% (observed 87.7%), and the error-set overlap is only 5 of 30 union errors (Jaccard 0.17). That is compatible with the hedged wording 'do not exhibit strong overlap', 'hint' and 'may further reduce': 25 discordant images leave headroom for an ensemble/discussion to beat always following A1, and positive phi alone does not preclude a reduction. The ticket therefore misreads an explicitly labelled, hedged upper-bound/hint as an achievability and strong-correlation claim.
  - **Anchor (Human accuracy on large-scale image classification, annotator comparison paragraph, `text`, `parsed/paper.md`):**
    > Of a total of 204 images that both A1 and A2 labeled, 174 ($85%$) were correctly labeled by both A1 and A2, 19 ($9%$) were correctly labeled by A1 but not A2, 6 ($3%$) were correctly labeled by A2 but not A1, and 5 ($2%$) were incorrectly labeled by both.
  - **Anchor (Human accuracy on large-scale image classification, annotator comparison paragraph, `text`, `parsed/paper.md`):**
    > In particular, our results suggest that the human annotators do not exhibit strong overlap in their predictions.
  - **Anchor (Human accuracy on large-scale image classification, annotator comparison paragraph, `text`, `parsed/paper.md`):**
    > We can approximate the performance of an ``optimistic'' human classifier by assuming an image to be correct if at least one of A1 or A2 correctly labeled the image.
  - **Anchor (Human accuracy on large-scale image classification, annotator comparison paragraph, `text`, `parsed/paper.md`):**
    > On this sample of 204 images, we approximate the error rate of an ``optimistic'' human annotator at $2.4%$, compared to the GoogLeNet error rate of $4.9%$.
  - **Anchor (Human accuracy on large-scale image classification, conclusions from human image classification experiments, `text`, `parsed/paper.md`):**
    > Our results also hint that human errors are not strongly correlated and that human ensembles may further reduce human error rate.
  - **Verification Command (`analysis`):** `python3 -c "import math; bc=174; a1=19; a2=6; bw=5; n=204; po=(bc+bw)/n; pe=((bc+a1)/n)*((bc+a2)/n)+((a2+bw)/n)*((a1+bw)/n); phi=(bc*bw-a1*a2)/math.sqrt((bc+a1)*(a2+bw)*(bc+a2)*(a1+bw)); print('observed_agreement',round(po,4)); print('expected_agreement_independence',round(pe,4)); print('kappa',round((po-pe)/(1-pe),4)); print('phi',round(phi,4)); print('error_jaccard',round(bw/(a1+a2+bw),4))"` (exit `0` — observed_agreement 0.8775; expected_agreement_independence 0.8411; kappa 0.2287; phi 0.2496; error_jaccard 0.1667)
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `DEFENDED`
  - **Rationale:** DEFENDED on the narrowed core, conceding the Meta-Reviewer's strength point: phi=0.25/kappa=0.23 are weak-to-moderate, so significance alone does not prove strong correlation. That concession does not answer new evidence. (1) Granularity: the Meta-Reviewer equated this with the current-state 'optimistic' framing, but the paper defines that framing as the best entry per object class (new anchor below), one retrospective choice per class among real entries, whereas the human rule makes a per-image correct-if-either choice and then directly compares the resulting 2.4% with a single classifier's 4.9%. (2) New selector calculation, not in R1: on the shared 204 images the best single human A1 is wrong on 11 images (5.39%), above the stated GoogLeNet 4.9% (about 10 errors), and A2 is wrong on 24 (11.76%); the 2.45% oracle union flips the comparison only by per-image selection. Discordant images are asymmetric, 19 where only A1 is correct versus 6 where only A2 is correct, so any non-oracle selector must choose correctly on more than 76% of the 25 discordant images merely to beat always-following-A1 (100% to reach 2.45%); a coin-flip selector gives 8.58% expected error, and a two-person majority vote ties on all 25 discordant images. No selector or discussion rule meeting that break-even is described or evaluated, and the annotators had very different training (500 versus 100 images, new anchor). (3) The conclusions drop the 'assuming/optimistic' qualifier and present ensemble reduction as a hint from the results; a hedged 'may' and low kappa/Jaccard alone do not show a feasible selector exceeds break-even. The minor oracle-comparison flaw therefore remains independent of correlation strength.
  - **Anchor (Current state of categorical object recognition, optimistic measurement paragraph, `text`, `parsed/paper.md`):**
    > For each task and each object class, we compute the best performance of any entry submitted to any ILSVRC2012-2014, including methods using additional training data.
  - **Anchor (Human accuracy on large-scale image classification, Quantitative comparison of human and computer accuracy, `text`, `parsed/paper.md`):**
    > The first annotator (A1) trained on 500 images and annotated 1500 test images. The second annotator (A2) trained on 100 images and then annotated 258 test images.
  - **Anchor (Human accuracy on large-scale image classification, annotator comparison paragraph, `text`, `parsed/paper.md`):**
    > Of a total of 204 images that both A1 and A2 labeled, 174 ($85%$) were correctly labeled by both A1 and A2, 19 ($9%$) were correctly labeled by A1 but not A2, 6 ($3%$) were correctly labeled by A2 but not A1, and 5 ($2%$) were incorrectly labeled by both.
  - **Anchor (Human accuracy on large-scale image classification, annotator comparison paragraph, `text`, `parsed/paper.md`):**
    > We can approximate the performance of an ``optimistic'' human classifier by assuming an image to be correct if at least one of A1 or A2 correctly labeled the image.
  - **Anchor (Human accuracy on large-scale image classification, annotator comparison paragraph, `text`, `parsed/paper.md`):**
    > On this sample of 204 images, we approximate the error rate of an ``optimistic'' human annotator at $2.4%$, compared to the GoogLeNet error rate of $4.9%$.
  - **Anchor (Human accuracy on large-scale image classification, conclusions from human image classification experiments, `text`, `parsed/paper.md`):**
    > Our results also hint that human errors are not strongly correlated and that human ensembles may further reduce human error rate.
  - **Verification Command (`analysis`):** `python3 -c "bc=174; a1only=19; a2only=6; bw=5; n=204; print('shared_n',n); print('a1_error_percent_shared',round(100*(a2only+bw)/n,2)); print('a2_error_percent_shared',round(100*(a1only+bw)/n,2)); print('googlenet_stated_percent_shared',4.9,'implied_errors',round(4.9/100*n,3)); print('oracle_union_error_percent',round(100*bw/n,2)); d=a1only+a2only; print('discordant_images',d); print('a1_correct_on_discordant',a1only,'a2_correct_on_discordant',a2only); print('selector_accuracy_needed_to_beat_always_A1',round(a1only/d,4)); print('random_selector_expected_error_percent',round(100*(bw+0.5*d)/n,2)); import math; po=(bc+bw)/n; pe=((bc+a1only)/n)*((bc+a2only)/n)+((a2only+bw)/n)*((a1only+bw)/n); print('observed_agreement',round(po,4),'expected_agreement_independence',round(pe,4),'kappa',round((po-pe)/(1-pe),4))"` (exit `0` — shared_n 204; a1_error_percent_shared 5.39; a2_error_percent_shared 11.76; googlenet_stated_percent_shared 4.9 implied_errors 9.996; oracle_union_error_percent 2.45; discordant_images 25; a1_correct_on_discordant 19 a2_correct_on_discordant 6; selector_accuracy_needed_to_beat_always_A1 0.76; random_selector_expected_error_percent 8.58; observed_agreement 0.8775 expected_agreement_independence 0.8411 kappa 0.2287)
- **R4 — `meta_reviewer` (muse-ember-1.1-max):** `DEFENDED` → `CONSENSUS_FLAW`
  - **Rationale:** Terminal decision on the narrowed core only. The Round-2 challenge is correct on two limits: the paper labels the human rule "optimistic" and "by assuming", and phi=0.25/kappa=0.23 are weak-to-moderate, so the original strong-correlation wording was overstated and is not the basis for this decision. The narrowed flaw is nevertheless conclusively established and was not refuted. The current-state optimistic definition is the best entry per object class, whereas the human rule makes a per-image choice (correct if either annotator was correct) and directly compares the resulting 2.4% with a single classifier, GoogLeNet at 4.9%, on the same 204 images. On those 204 images the best single human, A1, is wrong on 11 images (5.39%), above GoogLeNet's stated 4.9% (about 10 errors); only the per-image oracle selection produces 2.45%. Because discordant images are asymmetric (19 A1-only correct versus 6 A2-only correct), any non-oracle selector must be right on more than 76% of the 25 discordant images merely to beat always following A1, and 100% right to reach 2.45%; a coin-flip selector gives 8.58% expected error and a two-person majority vote ties on every discordant image. No selector or discussion rule meeting that break-even is described or evaluated, and the annotators had very different training (500 versus 100 images). The conclusions then present reduced error from human ensembles as a hint from the results without that selector evidence. This minor flaw affects only the 204-image overlap discussion and ensemble hint, not A1's separate 1500-image comparison.
  - **Anchor (Current state of categorical object recognition, optimistic measurement paragraph, `text`, `parsed/paper.md`):**
    > For each task and each object class, we compute the best performance of any entry submitted to any ILSVRC2012-2014, including methods using additional training data.
  - **Anchor (Human accuracy on large-scale image classification, Quantitative comparison of human and computer accuracy, `text`, `parsed/paper.md`):**
    > The first annotator (A1) trained on 500 images and annotated 1500 test images. The second annotator (A2) trained on 100 images and then annotated 258 test images.
  - **Anchor (Human accuracy on large-scale image classification, annotator comparison paragraph, `text`, `parsed/paper.md`):**
    > Of a total of 204 images that both A1 and A2 labeled, 174 ($85%$) were correctly labeled by both A1 and A2, 19 ($9%$) were correctly labeled by A1 but not A2, 6 ($3%$) were correctly labeled by A2 but not A1, and 5 ($2%$) were incorrectly labeled by both.
  - **Anchor (Human accuracy on large-scale image classification, annotator comparison paragraph, `text`, `parsed/paper.md`):**
    > We can approximate the performance of an ``optimistic'' human classifier by assuming an image to be correct if at least one of A1 or A2 correctly labeled the image.
  - **Anchor (Human accuracy on large-scale image classification, annotator comparison paragraph, `text`, `parsed/paper.md`):**
    > On this sample of 204 images, we approximate the error rate of an ``optimistic'' human annotator at $2.4%$, compared to the GoogLeNet error rate of $4.9%$.
  - **Anchor (Human accuracy on large-scale image classification, conclusions from human image classification experiments, `text`, `parsed/paper.md`):**
    > Our results also hint that human errors are not strongly correlated and that human ensembles may further reduce human error rate.
  - **Verification Command (`analysis`):** `python3 -c "bc=174; a1only=19; a2only=6; bw=5; n=bc+a1only+a2only+bw; print('shared_n',n); print('a1_error_percent_shared',round(100*(a2only+bw)/n,2)); print('oracle_union_error_percent',round(100*bw/n,2)); print('selector_accuracy_needed_to_beat_always_A1',round(a1only/(a1only+a2only),4)); print('random_selector_expected_error_percent',round(100*(bw+0.5*(a1only+a2only))/n,2)); po=(bc+bw)/n; pe=((bc+a1only)/n)*((bc+a2only)/n)+((a2only+bw)/n)*((a1only+bw)/n); print('kappa',round((po-pe)/(1-pe),4))"` (exit `0` — shared_n 204; a1_error_percent_shared 5.39; oracle_union_error_percent 2.45; selector_accuracy_needed_to_beat_always_A1 0.76; random_selector_expected_error_percent 8.58; kappa 0.2287)

### [MEDIUM] Training-time conclusion confounded by annotator identity, with one person at each training level (`tkt_fe27e9f64d65`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The human experiment has one annotator trained on 500 images (A1, who then labelled 1500 test images) and a different annotator trained on 100 images (A2, who labelled 258 test images). The paper concludes from A2's worse accuracy that a significant amount of training time is necessary. That causal attribution is not identified: training amount is perfectly tied to which person it was, and the two also differ in how many test images they labelled. On their 204 shared images A1 was indeed better (19 discordant images favouring A1 versus 6 favouring A2, paired exact two-sided p=0.0146), but that shows these two people differed, not that the 500-versus-100 practice difference caused the gap. There is no crossover, randomisation of training, or second person at either training level to separate person effects from training effects; A2's own 12.0% error from only 258 images is also imprecise (Wilson interval about 8.6-16.6%). The training-necessity claim should be presented as a hypothesis, not a conclusion from this design.

**Evidence Anchors:**
- **Location:** Human accuracy on large-scale image classification, quantitative comparison opening paragraph (`text`, file `parsed/paper.md`)
> The first annotator (A1) trained on 500 images and annotated 1500 test images.
- **Location:** Human accuracy on large-scale image classification, quantitative comparison opening paragraph (`text`, file `parsed/paper.md`)
> The second annotator (A2) trained on 100 images and then annotated 258 test images.
- **Location:** Human accuracy on large-scale image classification, Annotator 2 paragraph (`text`, file `parsed/paper.md`)
> Thus, we conclude that a significant amount of training time is necessary for a human to achieve competitive performance on ILSVRC.
- **Location:** Human accuracy on large-scale image classification, annotator comparison paragraph (`text`, file `parsed/paper.md`)
> Of a total of 204 images that both A1 and A2 labeled, 174 ($85%$) were correctly labeled by both A1 and A2, 19 ($9%$) were correctly labeled by A1 but not A2, 6 ($3%$) were correctly labeled by A2 but not A1, and 5 ($2%$) were incorrectly labeled by both.

**Math / Logic Trace:**

Design matrix: training level 500 images occurs only with person A1 (1500 test images labelled) and training level 100 images occurs only with person A2 (258 test images labelled), so person and training dose are nested/collinear with one observation (person) per level. The shared-image comparison (19 vs 6 discordant pairs, exact paired two-sided p=0.0146) estimates the A1-versus-A2 difference on those images; it cannot decompose that difference into training versus pre-existing person ability/experience or exposure during the task. A2's Table 9 rate is 31/258=12.02% with a Wilson 95% interval of about 8.6-16.6%, further limiting precision. Hence 'training time is necessary' is not identified by the reported design.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The human experiment has one annotator trained on 500 images (A1, who then labelled 1500 test images) and a different annotator trained on 100 images (A2, who labelled 258 test images). The paper concludes from A2's worse accuracy that a significant amount of training time is necessary. That causal attribution is not identified: training amount is perfectly tied to which person it was, and the two also differ in how many test images they labelled. On their 204 shared images A1 was indeed better (19 discordant images favouring A1 versus 6 favouring A2, paired exact two-sided p=0.0146), but that shows these two people differed, not that the 500-versus-100 practice difference caused the gap. There is no crossover, randomisation of training, or second person at either training level to separate person effects from training effects; A2's own 12.0% error from only 258 images is also imprecise (Wilson interval about 8.6-16.6%). The training-necessity claim should be presented as a hypothesis, not a conclusion from this design.
  - **Anchor (Human accuracy on large-scale image classification, quantitative comparison opening paragraph, `text`, `parsed/paper.md`):**
    > The first annotator (A1) trained on 500 images and annotated 1500 test images.
  - **Anchor (Human accuracy on large-scale image classification, quantitative comparison opening paragraph, `text`, `parsed/paper.md`):**
    > The second annotator (A2) trained on 100 images and then annotated 258 test images.
  - **Anchor (Human accuracy on large-scale image classification, Annotator 2 paragraph, `text`, `parsed/paper.md`):**
    > Thus, we conclude that a significant amount of training time is necessary for a human to achieve competitive performance on ILSVRC.
  - **Anchor (Human accuracy on large-scale image classification, annotator comparison paragraph, `text`, `parsed/paper.md`):**
    > Of a total of 204 images that both A1 and A2 labeled, 174 ($85%$) were correctly labeled by both A1 and A2, 19 ($9%$) were correctly labeled by A1 but not A2, 6 ($3%$) were correctly labeled by A2 but not A1, and 5 ($2%$) were incorrectly labeled by both.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed. The design nests one person in each training dose (A1: 500 practice images, then 1500 test images; A2: 100 practice images, then 258 test images), so training amount is collinear with annotator identity, prior ability/experience and amount of test-task exposure. The shared-image comparison (19 vs 6 discordant, paired exact two-sided p=0.0146) shows these two people differed on those images, but cannot decompose the gap into training versus person effects; A2's own 31/258=12.0% error is also imprecise (Wilson 95% interval about 8.6%-16.6%). With no crossover, randomisation of training, or second annotator per level anywhere in the protocol, 'a significant amount of training time is necessary' is not identified and should be a hypothesis. This undermines that training-necessity conclusion (major for that sub-claim), not A1's separate paired comparison with GoogLeNet.
  - **Anchor (Human accuracy on large-scale image classification, quantitative comparison opening paragraph, `text`, `parsed/paper.md`):**
    > The first annotator (A1) trained on 500 images and annotated 1500 test images.
  - **Anchor (Human accuracy on large-scale image classification, quantitative comparison opening paragraph, `text`, `parsed/paper.md`):**
    > The second annotator (A2) trained on 100 images and then annotated 258 test images.
  - **Anchor (Human accuracy on large-scale image classification, Annotator 2 paragraph, `text`, `parsed/paper.md`):**
    > Thus, we conclude that a significant amount of training time is necessary for a human to achieve competitive performance on ILSVRC.
  - **Anchor (Human accuracy on large-scale image classification, annotator comparison paragraph, `text`, `parsed/paper.md`):**
    > Of a total of 204 images that both A1 and A2 labeled, 174 ($85%$) were correctly labeled by both A1 and A2, 19 ($9%$) were correctly labeled by A1 but not A2, 6 ($3%$) were correctly labeled by A2 but not A1, and 5 ($2%$) were incorrectly labeled by both.
  - **Verification Command (`analysis`):** `python3 -c "import math; d=25; tail=sum(math.comb(d,k) for k in range(19,26)); print('paired_two_sided_p',round(2*tail/2**d,4)); f=31; n=258; p=f/n; z=1.96; den=1+z*z/n; cen=(p+z*z/(2*n))/den; half=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den; print('a2_wilson95_percent',(round(100*(cen-half),2),round(100*(cen+half),2))); print('persons_per_training_level',{'100':1,'500':1})"` (exit `0` — paired_two_sided_p 0.0146; a2_wilson95_percent (8.6, 16.55); persons_per_training_level {'100': 1, '500': 1})

### [LOW] Real-world-size summary bullet contradicts the detailed localization result for XL objects (`tkt_df1471817f6c`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The section's summary bullet says both the image-classification and single-object-localization models perform better on large and extra-large real-world objects than on smaller ones. The detailed scale-normalized results support that pattern for classification (XL 96.4% versus 93.6-93.9% for XS/S/M) and for large-object localization (L 82.4%), but not for XL localization: XL objects are explicitly described there as the hardest to localize, at only 73.4% accuracy, 9.0 points below L objects. The bullet therefore overgeneralises the classification pattern to extra-large-object localization. The detailed paragraph itself gives the correct, more nuanced pattern and explains it via distinctive backgrounds, so this is a misleading summary statement rather than an error in the underlying detailed numbers.

**Evidence Anchors:**
- **Location:** Current state of categorical object recognition, object-properties bullet list (real-world size) (`text`, file `parsed/paper.md`)
> The image classification and single-object localization ``optimistic'' models performs better on large and extra large real-world objects than on smaller ones.
- **Location:** Current state of categorical object recognition, real-world size detailed paragraph (`text`, file `parsed/paper.md`)
> We see that in the single-object localization task, the L objects are easy to localize at $82.4%$ localization accuracy.
- **Location:** Current state of categorical object recognition, real-world size detailed paragraph (`text`, file `parsed/paper.md`)
> XL objects, however, tend to be the hardest to localize with only $73.4%$ localization accuracy.
- **Location:** Current state of categorical object recognition, real-world size detailed paragraph (`text`, file `parsed/paper.md`)
> The classification accuracy is $93.6%-93.9%$ on XS, S and M objects compared to $97.0%$ on L and $96.4%$ on XL objects.

**Math / Logic Trace:**

Bullet claim, applied to localization, requires XL localization accuracy to exceed the smaller-object bins. Detailed scale-normalized paragraph instead reports XL localization at 73.4% and calls XL the hardest to localize, while L is 82.4% (XL minus L = -9.0 points). For classification the same paragraph reports XL 96.4% versus XS/S/M 93.6-93.9%, so the XL advantage holds for classification but is reversed for localization, contradicting the bullet's joint statement about both tasks.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The section's summary bullet says both the image-classification and single-object-localization models perform better on large and extra-large real-world objects than on smaller ones. The detailed scale-normalized results support that pattern for classification (XL 96.4% versus 93.6-93.9% for XS/S/M) and for large-object localization (L 82.4%), but not for XL localization: XL objects are explicitly described there as the hardest to localize, at only 73.4% accuracy, 9.0 points below L objects. The bullet therefore overgeneralises the classification pattern to extra-large-object localization. The detailed paragraph itself gives the correct, more nuanced pattern and explains it via distinctive backgrounds, so this is a misleading summary statement rather than an error in the underlying detailed numbers.
  - **Anchor (Current state of categorical object recognition, object-properties bullet list (real-world size), `text`, `parsed/paper.md`):**
    > The image classification and single-object localization ``optimistic'' models performs better on large and extra large real-world objects than on smaller ones.
  - **Anchor (Current state of categorical object recognition, real-world size detailed paragraph, `text`, `parsed/paper.md`):**
    > We see that in the single-object localization task, the L objects are easy to localize at $82.4%$ localization accuracy.
  - **Anchor (Current state of categorical object recognition, real-world size detailed paragraph, `text`, `parsed/paper.md`):**
    > XL objects, however, tend to be the hardest to localize with only $73.4%$ localization accuracy.
  - **Anchor (Current state of categorical object recognition, real-world size detailed paragraph, `text`, `parsed/paper.md`):**
    > The classification accuracy is $93.6%-93.9%$ on XS, S and M objects compared to $97.0%$ on L and $96.4%$ on XL objects.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed. The summary bullet jointly claims the classification and localization optimistic models do better on large and extra-large real-world objects than on smaller ones. The detailed scale-normalized results support this for classification (XS/S/M 93.6%-93.9% vs L 97.0% and XL 96.4%) and for L localization (82.4%), but explicitly reverse it for XL localization: 73.4%, described as the hardest to localize and 9.0 points below L (also below the smaller localization bins in the figure). The bullet therefore overgeneralises the classification pattern to XL localization. As the ticket states, this is a misleading summary sentence; the detailed numbers themselves are not impugned, so minor impact is right.
  - **Anchor (Current state of categorical object recognition, object-properties bullet list (real-world size), `text`, `parsed/paper.md`):**
    > The image classification and single-object localization ``optimistic'' models performs better on large and extra large real-world objects than on smaller ones.
  - **Anchor (Current state of categorical object recognition, real-world size detailed paragraph, `text`, `parsed/paper.md`):**
    > We see that in the single-object localization task, the L objects are easy to localize at $82.4%$ localization accuracy.
  - **Anchor (Current state of categorical object recognition, real-world size detailed paragraph, `text`, `parsed/paper.md`):**
    > XL objects, however, tend to be the hardest to localize with only $73.4%$ localization accuracy.
  - **Anchor (Current state of categorical object recognition, real-world size detailed paragraph, `text`, `parsed/paper.md`):**
    > The classification accuracy is $93.6%-93.9%$ on XS, S and M objects compared to $97.0%$ on L and $96.4%$ on XL objects.
  - **Verification Command (`analysis`):** `python3 -c "print('classification_xl_minus_smaller', (round(96.4-93.9,2), round(96.4-93.6,2))); print('localization_xl_minus_large', round(73.4-82.4,2))"` (exit `0` — classification_xl_minus_smaller (2.5, 2.8); localization_xl_minus_large -9.0)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (4)

### [MEDIUM] Detection validation image count is 20,121 in the text but 21,121 in the statistics table (`tkt_2a5819939696`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `sample_size_drift`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The text says the ILSVRC detection validation set has 20,121 images, calls that 3.5 times the 5,823 PASCAL validation images, and gives 2.8 annotated objects per validation image. The detection statistics table instead lists 21,121 validation images for both 2013 and 2014. The text count reproduces the stated rounded ratios, while the table count would give 3.63 times PASCAL and only 2.63 boxes per validation image. The table count also conflicts with the stated 33% validation share of the validation-plus-test images. One of the two counts is wrong, although the broad conclusion that ILSVRC detection validation data are much larger than PASCAL does not change.

**Evidence Anchors:**
- **Location:** Object detection dataset statistics (`text`)
> $3.5$ times more validation images (20,121 vs 5823)
- **Location:** Detection statistics table, ILSVRC2013 row (`table`)
> | (438-660-73799)} | \parbox[t]{0.9in}{ 21121 |
- **Location:** Detection statistics table, ILSVRC2014 row (`table`)
> | (502-1008-74517)} | \parbox[t]{0.9in}{ 21121 |
- **Location:** Collecting images for the object detection dataset (`text`)
> Images were randomly split, with $33%$ going into the validation set and $67%$ into the test set.

**Math / Logic Trace:**

Table minus text = 21121-20121 = 1000. With 40152 test images, the text count is 33.38% of validation+test (matching the stated 33%), while the table count is 34.47%. Ratios to 5823 PASCAL validation images are 3.46 for the text count versus 3.63 for the table count. With 55501 validation boxes, boxes per validation image are 2.76 for the text count versus 2.63 for the table count; the paper states 2.8. Thus the text count is internally consistent with the surrounding rounded claims and the table count is not.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The text says the ILSVRC detection validation set has 20,121 images, calls that 3.5 times the 5,823 PASCAL validation images, and gives 2.8 annotated objects per validation image. The detection statistics table instead lists 21,121 validation images for both 2013 and 2014. The text count reproduces the stated rounded ratios, while the table count would give 3.63 times PASCAL and only 2.63 boxes per validation image. The table count also conflicts with the stated 33% validation share of the validation-plus-test images. One of the two counts is wrong, although the broad conclusion that ILSVRC detection validation data are much larger than PASCAL does not change.
  - **Anchor (Object detection dataset statistics, `text`):**
    > $3.5$ times more validation images (20,121 vs 5823)
  - **Anchor (Detection statistics table, ILSVRC2013 row, `table`):**
    > | (438-660-73799)} | \parbox[t]{0.9in}{ 21121 |
  - **Anchor (Detection statistics table, ILSVRC2014 row, `table`):**
    > | (502-1008-74517)} | \parbox[t]{0.9in}{ 21121 |
  - **Anchor (Collecting images for the object detection dataset, `text`):**
    > Images were randomly split, with $33%$ going into the validation set and $67%$ into the test set.

### [MEDIUM] COCO comparison uses the median ILSVRC boxes-per-category figure where an average is implied (`tkt_7d9a4e8abaf5`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The related-work paragraph says COCO has 27K instances per category on average compared with about 1K in ILSVRC object detection. About 1K matches the median ILSVRC training boxes per category in the detection statistics table (1008 in the range 502-1008-74517), not the mean. Dividing the table total of 478,807 training boxes by 200 categories gives a mean of about 2,394 per category. Using the mean, COCO's roughly 27,473 instances per category (2.5 million over 91 categories) are about 11.5 times ILSVRC, not the roughly 27 times implied by comparing 27K with about 1K. COCO still has more instances per category, but the size of the gap is overstated by more than a factor of two.

**Evidence Anchors:**
- **Location:** Related work (`text`)
> It has fewer object categories than ILSVRC (91 in COCO versus 200 in ILSVRC object detection) but more instances per category (27K on average compared to about 1K in ILSVRC object detection).
- **Location:** Detection statistics table, ILSVRC2014 row (`table`)
> | 42945-64614-70626 neg)} | \parbox[t]{1in}{ 478807 |
- **Location:** Detection statistics table, ILSVRC2014 row (`table`)
> | (502-1008-74517)} | \parbox[t]{0.9in}{ 21121 |

**Math / Logic Trace:**

COCO mean = 2,500,000/91 = 27,472.53 per category. ILSVRC mean = 478,807/200 = 2,394.035 training boxes per category (2394.03 as printed by the script). The table range (502-1008-74517) is explicitly minimum-median-maximum, so 1008 is the median ('typical' class), not the mean. Ratio with about 1000 is 27.47; ratio with the mean is 11.48. The sentence compares a COCO average with an ILSVRC figure that matches its median, inflating the ratio by about 2.4-fold.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The related-work paragraph says COCO has 27K instances per category on average compared with about 1K in ILSVRC object detection. About 1K matches the median ILSVRC training boxes per category in the detection statistics table (1008 in the range 502-1008-74517), not the mean. Dividing the table total of 478,807 training boxes by 200 categories gives a mean of about 2,394 per category. Using the mean, COCO's roughly 27,473 instances per category (2.5 million over 91 categories) are about 11.5 times ILSVRC, not the roughly 27 times implied by comparing 27K with about 1K. COCO still has more instances per category, but the size of the gap is overstated by more than a factor of two.
  - **Anchor (Related work, `text`):**
    > It has fewer object categories than ILSVRC (91 in COCO versus 200 in ILSVRC object detection) but more instances per category (27K on average compared to about 1K in ILSVRC object detection).
  - **Anchor (Detection statistics table, ILSVRC2014 row, `table`):**
    > | 42945-64614-70626 neg)} | \parbox[t]{1in}{ 478807 |
  - **Anchor (Detection statistics table, ILSVRC2014 row, `table`):**
    > | (502-1008-74517)} | \parbox[t]{0.9in}{ 21121 |

### [LOW] Two different average object sizes are reported without identifying the different averaging bases (`tkt_f3a45ccae539`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** One passage says the average object takes up 17.0% of the image area in ILSVRC and 20.7% in PASCAL VOC. A table caption elsewhere says average object scale is 24.1% across the 20 PASCAL VOC categories and 20.3% across the 20 corresponding ILSVRC-DET categories. The PASCAL figures differ by 3.4 percentage points even though PASCAL has only those same 20 categories, so the two statements cannot be the same kind of average; the ILSVRC figures differ by 3.3 points, with the second explicitly restricted to 20 matched categories rather than all 200 detection categories. The paper never labels which figure averages over individual objects and which averages over category means, or which ILSVRC scope is used, leaving apparently conflicting 'average object' sizes. The direction of the comparison (ILSVRC objects smaller) is the same under both pairs, so the main scale conclusion is unaffected.

**Evidence Anchors:**
- **Location:** Object detection dataset statistics (`text`)
> The average object in ILSVRC takes up $17.0%$ of the image area and in PASCAL VOC takes up $20.7%$
- **Location:** PASCAL-to-ILSVRC-DET correspondences table caption (`table`)
> The average object scale is $24.1%$ across the 20 PASCAL VOC categories
- **Location:** PASCAL-to-ILSVRC-DET correspondences table caption (`table`)
> and $20.3%$ across the 20 corresponding ILSVRC-DET categories.

**Math / Logic Trace:**

24.1-20.7 = 3.4 percentage points for PASCAL, whose full category set is the same 20 categories in both statements, proving a different weighting (per category versus per object) is involved but is not labelled. 20.3-17.0 = 3.3 percentage points for ILSVRC, where the second figure is explicitly over only the 20 corresponding DET categories while the surrounding passage compares the full 200-category detection set with PASCAL's 20. Both pairs still have ILSVRC below PASCAL (20.7>17.0 and 24.1>20.3), so this is a reporting ambiguity, not a reversed conclusion.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** One passage says the average object takes up 17.0% of the image area in ILSVRC and 20.7% in PASCAL VOC. A table caption elsewhere says average object scale is 24.1% across the 20 PASCAL VOC categories and 20.3% across the 20 corresponding ILSVRC-DET categories. The PASCAL figures differ by 3.4 percentage points even though PASCAL has only those same 20 categories, so the two statements cannot be the same kind of average; the ILSVRC figures differ by 3.3 points, with the second explicitly restricted to 20 matched categories rather than all 200 detection categories. The paper never labels which figure averages over individual objects and which averages over category means, or which ILSVRC scope is used, leaving apparently conflicting 'average object' sizes. The direction of the comparison (ILSVRC objects smaller) is the same under both pairs, so the main scale conclusion is unaffected.
  - **Anchor (Object detection dataset statistics, `text`):**
    > The average object in ILSVRC takes up $17.0%$ of the image area and in PASCAL VOC takes up $20.7%$
  - **Anchor (PASCAL-to-ILSVRC-DET correspondences table caption, `table`):**
    > The average object scale is $24.1%$ across the 20 PASCAL VOC categories
  - **Anchor (PASCAL-to-ILSVRC-DET correspondences table caption, `table`):**
    > and $20.3%$ across the 20 corresponding ILSVRC-DET categories.

### [LOW] Claimed 99.7% annotation precision is stated to a tenth of a percent from only five observed errors (`tkt_9de73e1e3050`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The arithmetic for the checked sample is correct: 5 errors in 1,500 images give 99.67% correct labels, which rounds to 99.7%. But five events cannot estimate the true error rate to within a tenth of a percent; a standard 95% interval for the true precision from this sample alone is roughly 99.22% to 99.89%. The supporting ImageNet evaluation also sampled only mammal and vehicle subtrees. So 'about 99.7%' overstates how precisely the overall annotation accuracy is known, even though the sample still supports the weaker statement that precision is above 99%.

**Evidence Anchors:**
- **Location:** Image classification dataset annotation, Empirical evaluation (`text`)
> A total of 80 synsets were randomly sampled at every tree depth of
- **Location:** Image classification dataset annotation, Empirical evaluation (`text`)
> the mammal and vehicle subtrees.
- **Location:** Image classification dataset annotation, Empirical evaluation (`text`)
> To verify, we manually checked 1500 ILSVRC2012-2014 image classification test set images
- **Location:** Image classification dataset annotation, Empirical evaluation (`text`)
> We found 5 annotation errors, corresponding as expected to $99.7%$ precision.

**Math / Logic Trace:**

Sample precision = (1500-5)/1500 = 99.67%, so the rounded 99.7% is arithmetically correct for the sample. Uncertainty: Clopper-Pearson 95% interval for 5 events in 1500 trials is an error rate of 0.11% to 0.78%, i.e. precision 99.22% to 99.89%. The interval width (about 0.67 percentage points) is far wider than the 0.1-point resolution implied by quoting 99.7% without an interval, and the separate 80-synset evaluation covered only the mammal and vehicle subtrees, not the full 1000-class range.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The arithmetic for the checked sample is correct: 5 errors in 1,500 images give 99.67% correct labels, which rounds to 99.7%. But five events cannot estimate the true error rate to within a tenth of a percent; a standard 95% interval for the true precision from this sample alone is roughly 99.22% to 99.89%. The supporting ImageNet evaluation also sampled only mammal and vehicle subtrees. So 'about 99.7%' overstates how precisely the overall annotation accuracy is known, even though the sample still supports the weaker statement that precision is above 99%.
  - **Anchor (Image classification dataset annotation, Empirical evaluation, `text`):**
    > A total of 80 synsets were randomly sampled at every tree depth of
  - **Anchor (Image classification dataset annotation, Empirical evaluation, `text`):**
    > the mammal and vehicle subtrees.
  - **Anchor (Image classification dataset annotation, Empirical evaluation, `text`):**
    > To verify, we manually checked 1500 ILSVRC2012-2014 image classification test set images
  - **Anchor (Image classification dataset annotation, Empirical evaluation, `text`):**
    > We found 5 annotation errors, corresponding as expected to $99.7%$ precision.


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
