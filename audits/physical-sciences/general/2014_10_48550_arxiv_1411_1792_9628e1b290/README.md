# Audit Report: How transferable are features in deep neural networks?

## Executive Summary

- **Paper ID:** `10_48550_arxiv_1411_1792_9628e1b290`
- **Status:** `in_review`
- **Authors:** Jason Yosinski, Jeff Clune, Yoshua Bengio, Hod Lipson
- **Year:** 2014
- **Venue:** neural information processing systems
- **Discipline:** Physical Sciences
- **DOI:** `10.48550/arxiv.1411.1792`
- **arXiv ID:** `1411.1792`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** Controlled computational experiments (no econometric identification strategy): an eight-layer AlexNet-style convolutional network is trained on disjoint ImageNet A/B classification splits (random similar splits and a man-made vs. natural dissimilar split). For each cut layer n=1..7, the first n layers are copied into a new network with randomly initialized upper layers (frozen vs. fine-tuned), comparing selffer controls (same-task BnB/BnB+), transfer treatments (AnB/AnB+), fully trained base networks, and random-weight controls, evaluated by top-1 validation accuracy.
- **Generated At:** 2026-12-17 22:40:00 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 4 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 3 |
| Total Tickets | 7 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 4.1, interpretations 2-3, Figure 2] (Tables: Figure 2): Fragile co-adaptation: in the same-task selffer control (BnB, copied first n layers frozen, random A/B splits), performance is unchanged at layers 1-2 but drops at layers 3-6, particularly layers 4 and 5, returning to near the base level by layers 6-7; fine-tuning the copied layers (BnB+) prevents this drop, which the authors interpret as loss of fragile co-adaptation between neighbouring layers when the network is split and retrained.
  > and 6, particularly 4 and 5, exhibit worse performance.
- **`C2`** [Section 4.1, interpretation 4, Figure 2] (Tables: Figure 2): General-to-specific transition under frozen transfer (AnB, similar random splits): layers 1 and 2 transfer almost perfectly from A to B, layer 3 shows a slight drop, and layers 4-7 show a more significant drop. The authors decompose this drop into two effects - lost co-adaptation dominates at layers 3-5, whereas representation specificity dominates at layers 6-7.
  > the specificity of representation dominates the drop in performance.
- **`C3`** [Section 4.1, interpretation 5, Table 1] (Tables: Table 1): Transfer followed by fine-tuning boosts generalization even on the large target dataset: AnB+ outperforms direct training by a mean of 1.6 percentage points over baseB when layers 1-7 are aggregated (1.8% for layers 3-7, 2.1% for layers 5-7), and by 1.4%, 1.4% and 1.7% respectively over the equally long-trained selffer BnB+ control, persisting after 450k fine-tuning iterations.
  > boost across layers 1 to 7 is 1.6% over the base case, and the average if we keep at least five
- **`C4`** [Sections 4.2-4.3, Figure 3 (top-left and bottom panels)] (Tables: Figure 3): Transferability decreases as base and target tasks become more dissimilar: with frozen features, the performance gap grows more quickly with the number of transferred layers for the dissimilar man-made/natural split than for similar random splits, reaching a drop by the final layer of only 8% for similar tasks vs. 25% for dissimilar tasks (relative to each task's own base performance).
  > (diamonds), with a drop by the final layer for similar tasks of only 8% vs. 25% for dissimilar tasks.
- **`C5`** [Section 4.3, Figure 3 (top-right and bottom panels)] (Tables: Figure 3): Random versus trained filters in this AlexNet/ImageNet setup: using random untrained filters for the first n layers, performance falls off quickly at layers 1-2 and drops to near-chance levels for layers 3 and above (the 3-random-layer network failed to converge), yet transferring features even from a distant dissimilar task remains better than using random filters.
  > Second, transferring even from a distant task is better than using random filters.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 4)

### [HIGH] Failed-to-converge runs at 5-100 examples per class break the reduced-data curve (`tkt_a0fd55e7f979`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Table S1 the score falls from 0.38428 at 250 examples per class to 0.00110 at 100, essentially the 0.001 chance level for 1,000 classes, and stays at chance for 50, 25, 10 and 5 examples per class. It then rises to 0.00444 at 2 and 0.00379 at 1, more than three times the 5-per-class score despite using less data. The Figure S1 caption itself says the 5-to-100 runs showed poor convergence. Those points therefore record training failure rather than a smooth effect of dataset size on generalization, so including them in the same curve cannot support the supplement's overfitting interpretation.

**Evidence Anchors:**
- **Location:** Supplement, 'How Much Does an AlexNet Architecture Overfit?', Figure S1 caption (`text`, file `parsed/paper.md`)
> class exhibit poor convergence and attain only chance level performance.
- **Location:** Supplement, Table S1 (`table`, file `parsed/paper.md`)
> 250
> 0.38428
> 100
> 0.00110
> 50
> 0.00111
- **Location:** Supplement, Table S1 (`table`, file `parsed/paper.md`)
> 5
> 0.00108
> 2
> 0.00444
> 1
> 0.00379

**Math / Logic Trace:**

Chance for 1,000 classes is 1/1000 = 0.001. Table S1: 250/class = 0.38428, 100/class = 0.00110, a change of -0.38318 (-38.318 percentage points), leaving 100/class only 0.00010 above chance. Scores at 50/25/10/5 are 0.00111/0.00107/0.00106/0.00108, all at chance. Yet 2/class = 0.00444 is 4.111 times the 5/class score and 1/class = 0.00379 is 3.509 times it, so less data scores higher: the curve is discontinuous and non-monotonic (3 decreasing steps as dataset size increases). A generalization-versus-dataset-size curve cannot be read through a region the caption identifies as poor convergence.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Table S1 the score falls from 0.38428 at 250 examples per class to 0.00110 at 100, essentially the 0.001 chance level for 1,000 classes, and stays at chance for 50, 25, 10 and 5 examples per class. It then rises to 0.00444 at 2 and 0.00379 at 1, more than three times the 5-per-class score despite using less data. The Figure S1 caption itself says the 5-to-100 runs showed poor convergence. Those points therefore record training failure rather than a smooth effect of dataset size on generalization, so including them in the same curve cannot support the supplement's overfitting interpretation.
  - **Anchor (Supplement, 'How Much Does an AlexNet Architecture Overfit?', Figure S1 caption, `text`, `parsed/paper.md`):**
    > class exhibit poor convergence and attain only chance level performance.
  - **Anchor (Supplement, Table S1, `table`, `parsed/paper.md`):**
    > 250
    > 0.38428
    > 100
    > 0.00110
    > 50
    > 0.00111
  - **Anchor (Supplement, Table S1, `table`, `parsed/paper.md`):**
    > 5
    > 0.00108
    > 2
    > 0.00444
    > 1
    > 0.00379
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** The Table S1 numbers are correct, but the ticket as a major flaw is overstated and already addressed. The Figure S1 caption explicitly tells the reader that the 5-to-100-per-class networks exhibit poor convergence and attain only chance-level performance, so those runs are flagged as training failures rather than presented as valid measurements of how dataset size affects generalization. The supplement's slight-overfit sentence is based on the rightmost points, and that 250-to-1300 segment is monotonic with decreasing gains (0.09140, 0.03902, 0.02624, 0.01082). The failed runs are uninformative, but because the authors disclose the failure and do not rest the asymptote inference on the failed segment, the claim that including them invalidates the supplement's overfitting interpretation fails at the major level.
  - **Anchor (Supplement, Figure S1 caption, `text`, `parsed/paper.md`):**
    > class exhibit poor convergence and attain only chance level performance.
  - **Anchor (Supplement, How Much Does an AlexNet Architecture Overfit?, `text`, `parsed/paper.md`):**
    > top subplot of Figure S1 appear to converge, or nearly converge, to an asymptote, suggesting that
  - **Verification Command (`analysis`):** `python3 -c "data={250:0.38428,500:0.47568,750:0.51470,1000:0.54094,1300:0.55176}; print([round(data[b]-data[a],5) for a,b in [(250,500),(500,750),(750,1000),(1000,1300)]])"` (exit `0` — Rightmost segment gains are [0.0914, 0.03902, 0.02624, 0.01082]: monotonic with decreasing gains, separate from the caption-flagged failed 5-to-100 runs.)
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `DEFENDED`
  - **Rationale:** Defended in narrowed form. The Meta-Reviewer is right that the caption flags the 5-to-100-per-class runs and that the rightmost 250-to-1300 segment is monotonic. That disclosure does not cure the defect, for a reason not in R1: the same caption positively highlights the even smaller 1- and 2-per-class runs as attaining 3.8% and 4.4% accuracy, while Table S1 lists 0.00379 and 0.00444, which are 0.379% and 0.444% - a roughly tenfold overstatement (new verification ratios 10.03 and 9.91). So the plotted/enumerated curve presents a rebound at 1-2 examples per class as a success, above the chance-level 5-per-class point, rather than flagging the whole tiny-data region as training failure. Five of the twelve plotted points are chance-flagged, and the 250-to-100 step is a -99.71% relative collapse, so Figure S1/Table S1 as presented cannot be read as a smooth effect of dataset size on generalization.
  - **Anchor (Supplement, Figure S1 caption, bottom (logarithmic) subplot description, `text`, `parsed/paper.md`):**
    > note that even the networks trained on a single example per class or two examples per class manage
  - **Anchor (Supplement, Figure S1 caption, bottom (logarithmic) subplot description, `text`, `parsed/paper.md`):**
    > to attain 3.8% or 4.4% accuracy, respectively. Networks trained on {5,10,25,50,100} examples per
  - **Anchor (Supplement, Table S1, `table`, `parsed/paper.md`):**
    > 2
    > 0.00444
    > 1
    > 0.00379
  - **Anchor (Supplement, Table S1, `table`, `parsed/paper.md`):**
    > 100
    > 0.00110
    > 50
    > 0.00111
    > 25
    > 0.00107
  - **Verification Command (`analysis`):** `python3 -c "acc1=0.00379; acc2=0.00444; print(f'acc1_percent={acc1*100:.3f} caption=3.8 ratio={3.8/(acc1*100):.2f}'); print(f'acc2_percent={acc2*100:.3f} caption=4.4 ratio={4.4/(acc2*100):.2f}'); print(f'relative_cliff_250_to_100_pct={(0.00110-0.38428)/0.38428*100:.2f}'); print(f'flagged_chance_points=5_of_12={5/12:.3f}')"` (exit `0` — acc1_percent=0.379 caption=3.8 ratio=10.03; acc2_percent=0.444 caption=4.4 ratio=9.91; relative_cliff_250_to_100_pct=-99.71; flagged_chance_points=5_of_12=0.417. The caption overstates the 1- and 2-per-class accuracies tenfold, and 5 of 12 points are chance-level failures.)
- **R4 — `meta_reviewer` (muse-ember-1.1-max):** `DEFENDED` → `CONSENSUS_FLAW`
  - **Rationale:** CONSENSUS_FLAW in the narrowed Round-3 form. The Round-2 point is accepted that the caption discloses poor convergence for the 5-100 examples-per-class runs and that the rightmost 250-1300 segment is monotonic. That disclosure does not cure the remaining defect, established by verified arithmetic: the same caption positively presents the 1- and 2-per-class runs as attaining 3.8% and 4.4% accuracy, while Table S1 lists 0.00379 and 0.00444, i.e. 0.379% and 0.444% (ratios 10.03 and 9.91). Caption and table therefore conflict roughly tenfold, and the tiny-data points are presented as a rebound above the chance-level 5-per-class point rather than as part of the failed region. Five of the twelve enumerated points are the chance-flagged 5-100 runs, and the step from 250 (0.38428) to 100 (0.00110) is a -99.71% relative collapse to the 0.001 chance level. Figure S1/Table S1 as presented cannot be read as a smooth generalization-versus-dataset-size curve through that region.
  - **Anchor (Supplement, Figure S1 caption, bottom (logarithmic) subplot description, `text`, `parsed/paper.md`):**
    > note that even the networks trained on a single example per class or two examples per class manage
  - **Anchor (Supplement, Figure S1 caption, bottom (logarithmic) subplot description, `text`, `parsed/paper.md`):**
    > to attain 3.8% or 4.4% accuracy, respectively. Networks trained on {5,10,25,50,100} examples per
  - **Anchor (Supplement, Figure S1 caption, `text`, `parsed/paper.md`):**
    > class exhibit poor convergence and attain only chance level performance.
  - **Anchor (Supplement, Table S1, `table`, `parsed/paper.md`):**
    > 2
    > 0.00444
    > 1
    > 0.00379
  - **Anchor (Supplement, Table S1, `table`, `parsed/paper.md`):**
    > 100
    > 0.00110
    > 50
    > 0.00111
    > 25
    > 0.00107
  - **Verification Command (`analysis`):** `python3 -c "acc1=0.00379; acc2=0.00444; print(f'acc1_percent={acc1*100:.3f} caption=3.8 ratio={3.8/(acc1*100):.2f}'); print(f'acc2_percent={acc2*100:.3f} caption=4.4 ratio={4.4/(acc2*100):.2f}'); print(f'relative_cliff_250_to_100_pct={(0.00110-0.38428)/0.38428*100:.2f}'); print(f'flagged_chance_points=5_of_12={5/12:.3f}')"` (exit `0` — acc1_percent=0.379 caption=3.8 ratio=10.03; acc2_percent=0.444 caption=4.4 ratio=9.91; relative_cliff_250_to_100_pct=-99.71; flagged_chance_points=5_of_12=0.417. The caption overstates the 1- and 2-per-class accuracies tenfold, and 5 of 12 points are chance-level failures.)

### [HIGH] Fixed 200,000-step schedule confounds dataset size with repeated passes and differs from main training (`tkt_b2c5d653880b`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Every reduced-dataset run in the supplement was stopped after the same 200,000 iterations regardless of dataset size. With the stated batch size of 256, the nominal 1,300-per-class run makes about 39 passes over its data while the 1-per-class run makes about 51,200 passes, a 1,300-fold ratio; the first learning-rate drop at 64,000 iterations likewise occurs after about 13 passes at the top end but about 16,384 passes at the bottom end. Dataset size is therefore bundled together with number of passes and with when the learning rate drops. The quick schedule also differs from the main experiments (200,000 vs 450,000 iterations, higher starting rate, sooner drops) and the authors state it was used only in this section; at full data it reaches 0.55176 accuracy versus 0.575 for the main 1,000-class model (42.5% error), a 2.324 percentage-point gap. Flattening at the top of Figure S1 may thus reflect the step and pass limits of the quick schedule rather than a data-size asymptote for the main AlexNet training.

**Evidence Anchors:**
- **Location:** Supplement, Training Details (`text`, file `parsed/paper.md`)
> batch size of 256, a momentum of 0.9, and a multiplicative weight decay (for those weights with
- **Location:** Supplement, Training Details (`text`, file `parsed/paper.md`)
> started at 0.01, and annealed over the course of training by dropping by a factor of 10 every 100,000
- **Location:** Supplement, Training Details (`text`, file `parsed/paper.md`)
> iterations. Learning stopped after 450,000 iterations. Each iteration took about
- **Location:** Supplement, Training Details (`text`, file `parsed/paper.md`)
> Our base model attains a final top-1 error on the validation set of 42.5%, about the same as the 42.9%
- **Location:** Supplement, 'How Much Does an AlexNet Architecture Overfit?' (`appendix`, file `parsed/paper.md`)
> rate by 25% to 0.0125, annealing by a factor of 10 after only 64,000 iterations, and stopping after
- **Location:** Supplement, 'How Much Does an AlexNet Architecture Overfit?' (`appendix`, file `parsed/paper.md`)
> 200,000 iterations. These selections were made after looking at the learning curves for the base case
- **Location:** Supplement, 'How Much Does an AlexNet Architecture Overfit?' (`appendix`, file `parsed/paper.md`)
> faster training schedule was only used for the experiments in this section. Each run took just over 4
- **Location:** Supplement, Table S1 (`table`, file `parsed/paper.md`)
> 1300
> 0.55176

**Math / Logic Trace:**

Dataset size = 1,000 classes x n per class. At 200,000 iterations x batch 256 = 51,200,000 samples seen for every run. Epochs = 51,200,000 / dataset size: 39.38 at n=1300, 51.20 at 1000, 204.80 at 250, 512.00 at 100, and 51,200.00 at n=1 (ratio 1300/1 = 1300). Iterations per epoch = dataset/256, so the 64,000-iteration anneal point is epoch 12.60 at n=1300 (64000/5078.12) but epoch 16,384.00 at n=1 (64000/3.91). Main vs supplement at full data: main accuracy 1-0.425 = 0.57500 minus supplement 0.55176 = 0.02324 (2.324 points); supplement uses 200000/450000 = 0.4444 as many iterations. If annealed repeatedly at stated intervals, final rates are 0.01*10^-4 = 0.00000100 (main) vs 0.0125*10^-3 = 0.00001250 (supplement).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Every reduced-dataset run in the supplement was stopped after the same 200,000 iterations regardless of dataset size. With the stated batch size of 256, the nominal 1,300-per-class run makes about 39 passes over its data while the 1-per-class run makes about 51,200 passes, a 1,300-fold ratio; the first learning-rate drop at 64,000 iterations likewise occurs after about 13 passes at the top end but about 16,384 passes at the bottom end. Dataset size is therefore bundled together with number of passes and with when the learning rate drops. The quick schedule also differs from the main experiments (200,000 vs 450,000 iterations, higher starting rate, sooner drops) and the authors state it was used only in this section; at full data it reaches 0.55176 accuracy versus 0.575 for the main 1,000-class model (42.5% error), a 2.324 percentage-point gap. Flattening at the top of Figure S1 may thus reflect the step and pass limits of the quick schedule rather than a data-size asymptote for the main AlexNet training.
  - **Anchor (Supplement, Training Details, `text`, `parsed/paper.md`):**
    > batch size of 256, a momentum of 0.9, and a multiplicative weight decay (for those weights with
  - **Anchor (Supplement, Training Details, `text`, `parsed/paper.md`):**
    > started at 0.01, and annealed over the course of training by dropping by a factor of 10 every 100,000
  - **Anchor (Supplement, Training Details, `text`, `parsed/paper.md`):**
    > iterations. Learning stopped after 450,000 iterations. Each iteration took about
  - **Anchor (Supplement, Training Details, `text`, `parsed/paper.md`):**
    > Our base model attains a final top-1 error on the validation set of 42.5%, about the same as the 42.9%
  - **Anchor (Supplement, 'How Much Does an AlexNet Architecture Overfit?', `appendix`, `parsed/paper.md`):**
    > rate by 25% to 0.0125, annealing by a factor of 10 after only 64,000 iterations, and stopping after
  - **Anchor (Supplement, 'How Much Does an AlexNet Architecture Overfit?', `appendix`, `parsed/paper.md`):**
    > 200,000 iterations. These selections were made after looking at the learning curves for the base case
  - **Anchor (Supplement, 'How Much Does an AlexNet Architecture Overfit?', `appendix`, `parsed/paper.md`):**
    > faster training schedule was only used for the experiments in this section. Each run took just over 4
  - **Anchor (Supplement, Table S1, `table`, `parsed/paper.md`):**
    > 1300
    > 0.55176
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** The epoch arithmetic is correct, but the ticket overstates it as a major flaw in the asymptote inference and overlooks the authors' stated defense. The authors say the faster schedule was only used in this section and that its settings were chosen after looking at the base-case learning curves and estimating where learning had plateaued, which addresses the claim that the top-end flattening merely hit a step limit at full/base size. Fixing 200,000 updates is a disclosed common update budget for every run in the section. For the segment actually used for the asymptote claim, 1000 versus 1300 examples per class, the epoch ratio is only 1.30 (51.2 versus 39.38 epochs, with annealing at 16.38 versus 12.60 epochs); the 1300-fold ratio comes from the n=1 extreme among the already-flagged failed tiny runs. The different schedule does limit direct comparison with the main 450,000-iteration accuracy, but the authors scope the schedule to this section, so bundling the disclosed schedule difference and the tiny-data extreme into a major identification flaw for the top-end pattern is overstated.
  - **Anchor (Supplement, How Much Does an AlexNet Architecture Overfit?, `appendix`, `parsed/paper.md`):**
    > and estimating at which points learning had plateaued and thus annealing could take place.
  - **Anchor (Supplement, How Much Does an AlexNet Architecture Overfit?, `appendix`, `parsed/paper.md`):**
    > 200,000 iterations. These selections were made after looking at the learning curves for the base case
  - **Anchor (Supplement, How Much Does an AlexNet Architecture Overfit?, `appendix`, `parsed/paper.md`):**
    > faster training schedule was only used for the experiments in this section. Each run took just over 4
  - **Verification Command (`analysis`):** `python3 -c "print(round(200000*256/1300000,2),round(200000*256/1000000,2),round(64000*256/1300000,2),round(64000*256/1000000,2))"` (exit `0` — Top-end epochs are 39.38 at 1300/class and 51.2 at 1000/class (ratio 1.30); first-anneal epochs are 12.6 and 16.38, not the 1300-fold extreme driven by n=1.)
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `DEFENDED`
  - **Rationale:** Defended in narrowed form. The common 200,000-iteration budget is disclosed, the 1000-to-1300 epoch ratio is only 1.30, and the authors do state a plateau-based defense. The missed point is scope: the new anchor shows the schedule selections were made after looking at the base-case learning curves, so the plateau justification is established for the base/full case, not for each reduced dataset. Within the very segment used for the asymptote claim (250-to-1300 per class), the fixed-step schedule still gives 204.80 epochs at 250 versus 39.38 at 1300 (ratio 5.20), with first annealing at 65.54 versus 12.60 epochs. The schedule mismatch at full data is also large relative to the evidence: main accuracy 0.575 minus supplement 0.55176 equals 0.02324, which is 2.15 times the 0.01082 last-segment gain used to call the slope nearly zero. Dataset size therefore remains bundled with passes and annealing timing inside the relied-upon segment, not only at the n=1 extreme.
  - **Anchor (Supplement, How Much Does an AlexNet Architecture Overfit?, `appendix`, `parsed/paper.md`):**
    > These selections were made after looking at the learning curves for the base case
  - **Anchor (Supplement, How Much Does an AlexNet Architecture Overfit?, `appendix`, `parsed/paper.md`):**
    > 200,000 iterations. These selections were made after looking at the learning curves for the base case
  - **Anchor (Supplement, How Much Does an AlexNet Architecture Overfit?, `appendix`, `parsed/paper.md`):**
    > we also devised a set of hyperparameters to allow faster learning by boosting the learning
  - **Anchor (Supplement, How Much Does an AlexNet Architecture Overfit?, `appendix`, `parsed/paper.md`):**
    > rate by 25% to 0.0125, annealing by a factor of 10 after only 64,000 iterations, and stopping after
  - **Anchor (Supplement, Training Details, `text`, `parsed/paper.md`):**
    > final top-1 error on the validation set of 42.5%
  - **Verification Command (`analysis`):** `python3 -c "batch=256; it=200000; ann=64000; e250=it*batch/250000; e1300=it*batch/1300000; print(f'epochs_250={e250:.2f} epochs_1300={e1300:.2f} ratio={e250/e1300:.2f}'); print(f'anneal_epochs_250={ann*batch/250000:.2f} anneal_epochs_1300={ann*batch/1300000:.2f}'); print(f'schedule_gap={0.575-0.55176:.5f} gap_over_last_segment_gain={(0.575-0.55176)/(0.55176-0.54094):.2f}')"` (exit `0` — epochs_250=204.80 epochs_1300=39.38 ratio=5.20; anneal_epochs_250=65.54 anneal_epochs_1300=12.60; schedule_gap=0.02324 gap_over_last_segment_gain=2.15. Passes and annealing timing vary 5.2-fold across the used 250-to-1300 segment, and the full-data schedule gap is 2.15 times the last-segment gain.)
- **R4 — `meta_reviewer` (muse-ember-1.1-max):** `DEFENDED` → `CONSENSUS_FLAW`
  - **Rationale:** CONSENSUS_FLAW in the narrowed Round-3 form. The Round-2 points are accepted that the common 200,000-iteration budget is disclosed, that the faster schedule is scoped to this supplement section, and that the 1000-to-1300 epoch ratio alone is only 1.30. The defect nevertheless remains within the segment actually relied on for the asymptote claim (the rightmost few points, 250-1300 per class): at a fixed 200,000 steps with batch 256, passes fall from 204.80 epochs at 250/class to 39.38 at 1300/class (ratio 5.20) and first annealing moves from 65.54 to 12.60 epochs, so dataset size is bundled with passes and annealing timing there, not only at the n=1 extreme. The authors' plateau justification is stated only for the base case ('learning curves for the base case'), not for each reduced dataset. The schedule mismatch at full data, main accuracy 0.575 minus supplement 0.55176 = 0.02324, is also 2.15 times the 0.01082 last-segment gain used to call the top slope nearly zero. The flattening therefore cannot be attributed cleanly to dataset size under this differing fixed-step schedule.
  - **Anchor (Supplement, How Much Does an AlexNet Architecture Overfit?, `appendix`, `parsed/paper.md`):**
    > These selections were made after looking at the learning curves for the base case
  - **Anchor (Supplement, How Much Does an AlexNet Architecture Overfit?, `appendix`, `parsed/paper.md`):**
    > 200,000 iterations. These selections were made after looking at the learning curves for the base case
  - **Anchor (Supplement, How Much Does an AlexNet Architecture Overfit?, `appendix`, `parsed/paper.md`):**
    > we also devised a set of hyperparameters to allow faster learning by boosting the learning
  - **Anchor (Supplement, How Much Does an AlexNet Architecture Overfit?, `appendix`, `parsed/paper.md`):**
    > rate by 25% to 0.0125, annealing by a factor of 10 after only 64,000 iterations, and stopping after
  - **Anchor (Supplement, Training Details, `text`, `parsed/paper.md`):**
    > final top-1 error on the validation set of 42.5%
  - **Anchor (Supplement, Training Details, `text`, `parsed/paper.md`):**
    > batch size of 256, a momentum of 0.9, and a multiplicative weight decay (for those weights with
  - **Verification Command (`analysis`):** `python3 -c "batch=256; it=200000; ann=64000; e250=it*batch/250000; e1300=it*batch/1300000; print(f'epochs_250={e250:.2f} epochs_1300={e1300:.2f} ratio={e250/e1300:.2f}'); print(f'anneal_epochs_250={ann*batch/250000:.2f} anneal_epochs_1300={ann*batch/1300000:.2f}'); print(f'schedule_gap={0.575-0.55176:.5f} gap_over_last_segment_gain={(0.575-0.55176)/(0.55176-0.54094):.2f}')"` (exit `0` — epochs_250=204.80 epochs_1300=39.38 ratio=5.20; anneal_epochs_250=65.54 anneal_epochs_1300=12.60; schedule_gap=0.02324 gap_over_last_segment_gain=2.15. Passes and annealing timing vary 5.2-fold across the used 250-to-1300 segment, and the full-data schedule gap is 2.15 times the last-segment gain.)

### [HIGH] Asymptote and 'slight overfit' claims extrapolate beyond one unreplicated top segment (`tkt_62e10bbc4d5e`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Figure S1 caption calls the slope between 1,000 and 1,300 examples per class nearly zero and the text says the rightmost points appear to converge to an asymptote, so accuracy would not improve significantly with much more data and overfitting is not severe. The slope does fall across segments, but the last segment still gains 0.01082 accuracy (1.082 percentage points) for only 30% more data, equal to about 2.86 percentage points per doubling on a log scale; continuing the last linear slope from 1,300 to 2,600 per class would add 0.04689. Table S1 reports a single value per dataset size with no repeated runs, error bars or fitted learning curve, so run-to-run training variation cannot be separated from a true plateau and no asymptote is estimated. A flattening last segment from single runs, measured under the supplement's fixed-step schedule, does not establish that much more data would not help or that overfitting is slight.

**Evidence Anchors:**
- **Location:** Supplement, Figure S1 caption (`text`, file `parsed/paper.md`)
> and 1300 is nearly zero, indicating that the amount of overfit is slight. In this region the validation
- **Location:** Supplement, Figure S1 caption (`text`, file `parsed/paper.md`)
> accuracy rises by 0.010820 from 0.54094 to 0.55176. Bottom: logarithmic axes. It is interesting to
- **Location:** Supplement, 'How Much Does an AlexNet Architecture Overfit?' (`text`, file `parsed/paper.md`)
> top subplot of Figure S1 appear to converge, or nearly converge, to an asymptote, suggesting that
- **Location:** Supplement, 'How Much Does an AlexNet Architecture Overfit?' (`text`, file `parsed/paper.md`)
> validation accuracy would not improve significantly when using an AlexNet model with much more
- **Location:** Supplement, 'How Much Does an AlexNet Architecture Overfit?' (`text`, file `parsed/paper.md`)
> data, and thus, that the degree of overfit is not severe.

**Math / Logic Trace:**

Caption subtraction is correct: 0.55176 - 0.54094 = 0.010820. Segment gains: 250->500 = 0.09140, 500->750 = 0.03902, 750->1000 = 0.02624, 1000->1300 = 0.01082. Per doubling (gain/log2(hi/lo)): 0.09140, 0.06671, 0.06322, then 0.02859 for the last segment, i.e. 2.859 percentage points per doubling - smaller, but not negligible and not zero. Last linear slope = 0.01082/300 = 0.00003607 per example per class; times 1,300 more examples per class (1300->2600) = 0.04689. Table S1 gives one accuracy per size and the text reports no replicates, spread, or fitted asymptote model, so the extrapolation to 'much more data' has no quantified uncertainty.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Figure S1 caption calls the slope between 1,000 and 1,300 examples per class nearly zero and the text says the rightmost points appear to converge to an asymptote, so accuracy would not improve significantly with much more data and overfitting is not severe. The slope does fall across segments, but the last segment still gains 0.01082 accuracy (1.082 percentage points) for only 30% more data, equal to about 2.86 percentage points per doubling on a log scale; continuing the last linear slope from 1,300 to 2,600 per class would add 0.04689. Table S1 reports a single value per dataset size with no repeated runs, error bars or fitted learning curve, so run-to-run training variation cannot be separated from a true plateau and no asymptote is estimated. A flattening last segment from single runs, measured under the supplement's fixed-step schedule, does not establish that much more data would not help or that overfitting is slight.
  - **Anchor (Supplement, Figure S1 caption, `text`, `parsed/paper.md`):**
    > and 1300 is nearly zero, indicating that the amount of overfit is slight. In this region the validation
  - **Anchor (Supplement, Figure S1 caption, `text`, `parsed/paper.md`):**
    > accuracy rises by 0.010820 from 0.54094 to 0.55176. Bottom: logarithmic axes. It is interesting to
  - **Anchor (Supplement, 'How Much Does an AlexNet Architecture Overfit?', `text`, `parsed/paper.md`):**
    > top subplot of Figure S1 appear to converge, or nearly converge, to an asymptote, suggesting that
  - **Anchor (Supplement, 'How Much Does an AlexNet Architecture Overfit?', `text`, `parsed/paper.md`):**
    > validation accuracy would not improve significantly when using an AlexNet model with much more
  - **Anchor (Supplement, 'How Much Does an AlexNet Architecture Overfit?', `text`, `parsed/paper.md`):**
    > data, and thus, that the degree of overfit is not severe.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** The subtraction (0.55176-0.54094=0.010820) is correct and single unreplicated runs do leave uncertainty, but the ticket attacks a stronger claim than the authors make and relies on an invalid linear extrapolation. The authors hedge with 'appear to converge, or nearly converge' and 'suggesting', presenting a suggestion rather than a fitted asymptote proof. On the linear scale named in the caption, the per-example slope falls about tenfold, from 0.0003656 at 250-to-500 to 0.0000361 at 1000-to-1300, so 'nearly zero' is a defensible relative description; the per-doubling gain likewise falls from 0.0914 to 0.02859. Continuing the last linear slope to 2600 (+0.04689) assumes the slope stays constant, contradicting the diminishing-slope trend the ticket itself computes. The lack of replicates is a real limitation on certainty, but it does not make the hedged diminishing-returns suggestion a major flaw as stated.
  - **Anchor (Supplement, How Much Does an AlexNet Architecture Overfit?, `text`, `parsed/paper.md`):**
    > top subplot of Figure S1 appear to converge, or nearly converge, to an asymptote, suggesting that
  - **Anchor (Supplement, Figure S1 caption, `text`, `parsed/paper.md`):**
    > and 1300 is nearly zero, indicating that the amount of overfit is slight. In this region the validation
  - **Anchor (Supplement, Figure S1 caption, `text`, `parsed/paper.md`):**
    > accuracy rises by 0.010820 from 0.54094 to 0.55176. Bottom: logarithmic axes. It is interesting to
  - **Verification Command (`analysis`):** `python3 -c "import math; d={250:0.38428,500:0.47568,750:0.51470,1000:0.54094,1300:0.55176}; print([(a,b,round((d[b]-d[a])/(b-a),8),round((d[b]-d[a])/math.log2(b/a),5)) for a,b in [(250,500),(500,750),(750,1000),(1000,1300)]])"` (exit `0` — Per-example slopes fall from 0.0003656 to 3.607e-05 and per-doubling gains fall from 0.0914 to 0.02859 across segments, contradicting a constant-slope linear extrapolation.)
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `DEFENDED`
  - **Rationale:** Defended in narrowed form, and the R1 constant-linear extrapolation is abandoned as the Meta-Reviewer correctly criticized it. The remaining core is new: the caption's downstream conclusion is unhedged ('nearly zero, indicating that the amount of overfit is slight') and the text concludes accuracy 'would not improve significantly' with much more data, yet no asymptote is fitted and Table S1 gives a single run per size with no replicates or spread. A new diminishing-returns check (geometric decay of per-doubling gains, not a constant slope) shows the headroom is model-dependent and material: per-doubling gains fall to 0.02859 with last ratio 0.452, so even if successive per-doubling gains merely halve, remaining gain to the asymptote is 0.02859 (asymptote 0.58035), and if the last ratio continues it is 0.02359 (asymptote 0.57535) - both well above the 1300 point. Binomial sampling scale alone at the paper's stated 50,000-image size is about 0.00222 per point, and run-to-run training variation is entirely unquantified, so 'not significant' / 'slight overfit' is unidentified from this single segment.
  - **Anchor (Supplement, Figure S1 caption, top (linear) subplot description, `text`, `parsed/paper.md`):**
    > The slope of the rightmost line segment between 1000
  - **Anchor (Supplement, Figure S1 caption, top (linear) subplot description, `text`, `parsed/paper.md`):**
    > and 1300 is nearly zero, indicating that the amount of overfit is slight. In this region the validation
  - **Anchor (Supplement, How Much Does an AlexNet Architecture Overfit?, `text`, `parsed/paper.md`):**
    > validation accuracy would not improve significantly when using an AlexNet model with much more
  - **Anchor (Main text, ImageNet dataset description footnote, `footnote`, `parsed/paper.md`):**
    > contains 1,281,167 labeled training images and 50,000 test images, with each image labeled
  - **Anchor (Supplement, Table S1, `table`, `parsed/paper.md`):**
    > 1000
    > 0.54094
    > 750
    > 0.51470
  - **Verification Command (`analysis`):** `python3 -c "import math; d={250:0.38428,500:0.47568,750:0.51470,1000:0.54094,1300:0.55176}; pd=[(d[b]-d[a])/math.log2(b/a) for a,b in [(250,500),(500,750),(750,1000),(1000,1300)]]; last=pd[-1]; r=last/pd[-2]; rem_half=last; rem_r=last*r/(1-r); print(f'per_doubling_gains={[round(x,5) for x in pd]}'); print(f'last_per_doubling={last:.5f} last_ratio={r:.3f}'); print(f'remaining_gain_if_halving_each_doubling={rem_half:.5f} asymptote={d[1300]+rem_half:.5f}'); print(f'remaining_gain_if_last_ratio_continues={rem_r:.5f} asymptote={d[1300]+rem_r:.5f}'); N=50000; print(f'binomial_se_at_1300_N50000={math.sqrt(d[1300]*(1-d[1300])/N):.5f}')"` (exit `0` — per_doubling_gains=[0.0914, 0.06671, 0.06322, 0.02859]; last_per_doubling=0.02859 last_ratio=0.452; remaining_gain_if_halving_each_doubling=0.02859 asymptote=0.58035; remaining_gain_if_last_ratio_continues=0.02359 asymptote=0.57535; binomial_se_at_1300_N50000=0.00222. Under diminishing (non-linear) extrapolation, 0.024-0.029 accuracy headroom remains model-dependent, with no replicates to pin the asymptote.)
- **R4 — `meta_reviewer` (muse-ember-1.1-max):** `DEFENDED` → `CONSENSUS_FLAW`
  - **Rationale:** CONSENSUS_FLAW in the narrowed Round-3 form; the Round-1 constant-linear extrapolation is abandoned as invalid. The remaining flaw is conclusive: although the asymptote sentence is hedged with 'appear to converge...suggesting', the downstream conclusions are unhedged ('nearly zero, indicating that the amount of overfit is slight' and accuracy 'would not improve significantly' with much more data), yet Table S1 reports a single run per dataset size with no replicates, spread, or fitted asymptote. Verified diminishing-returns scenarios (not a constant slope) show the headroom is model-dependent and material: per-doubling gains are [0.09140, 0.06671, 0.06322, 0.02859], the last ratio is 0.452, and even halving each successive per-doubling gain leaves 0.02859 remaining gain (asymptote 0.58035), while continuing the last ratio leaves 0.02359 (asymptote 0.57535). Binomial sampling scale alone at the stated 50,000-image size is about 0.00222 per point and run-to-run training variation is entirely unquantified, so 'not significant' / 'slight overfit' is unidentified from this unreplicated top segment.
  - **Anchor (Supplement, Figure S1 caption, top (linear) subplot description, `text`, `parsed/paper.md`):**
    > The slope of the rightmost line segment between 1000
  - **Anchor (Supplement, Figure S1 caption, top (linear) subplot description, `text`, `parsed/paper.md`):**
    > and 1300 is nearly zero, indicating that the amount of overfit is slight. In this region the validation
  - **Anchor (Supplement, How Much Does an AlexNet Architecture Overfit?, `text`, `parsed/paper.md`):**
    > validation accuracy would not improve significantly when using an AlexNet model with much more
  - **Anchor (Supplement, How Much Does an AlexNet Architecture Overfit?, `text`, `parsed/paper.md`):**
    > data, and thus, that the degree of overfit is not severe.
  - **Anchor (Main text, ImageNet dataset description footnote, `footnote`, `parsed/paper.md`):**
    > contains 1,281,167 labeled training images and 50,000 test images, with each image labeled
  - **Anchor (Supplement, Table S1, `table`, `parsed/paper.md`):**
    > 1000
    > 0.54094
    > 750
    > 0.51470
  - **Verification Command (`analysis`):** `python3 -c "import math; d={250:0.38428,500:0.47568,750:0.51470,1000:0.54094,1300:0.55176}; pd=[(d[b]-d[a])/math.log2(b/a) for a,b in [(250,500),(500,750),(750,1000),(1000,1300)]]; last=pd[-1]; r=last/pd[-2]; rem_half=last; rem_r=last*r/(1-r); print(f'per_doubling_gains={[round(x,5) for x in pd]}'); print(f'last_per_doubling={last:.5f} last_ratio={r:.3f}'); print(f'remaining_gain_if_halving_each_doubling={rem_half:.5f} asymptote={d[1300]+rem_half:.5f}'); print(f'remaining_gain_if_last_ratio_continues={rem_r:.5f} asymptote={d[1300]+rem_r:.5f}'); N=50000; print(f'binomial_se_at_1300_N50000={math.sqrt(d[1300]*(1-d[1300])/N):.5f}')"` (exit `0` — per_doubling_gains=[0.0914, 0.06671, 0.06322, 0.02859]; last_per_doubling=0.02859 last_ratio=0.452; remaining_gain_if_halving_each_doubling=0.02859 asymptote=0.58035; remaining_gain_if_last_ratio_continues=0.02359 asymptote=0.57535; binomial_se_at_1300_N50000=0.00222. Under diminishing (non-linear) extrapolation, 0.024-0.029 accuracy headroom remains model-dependent, with no replicates to pin the asymptote.)

### [LOW] Figure S1 caption overstates 1- and 2-example accuracies tenfold (`tkt_18901e9a2573`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table S1 lists top-1 accuracies of 0.00379 for 1 example per class and 0.00444 for 2 examples per class. Those are 0.379% and 0.444%, whereas the Figure S1 caption says the networks 'manage to attain 3.8% or 4.4% accuracy'. The caption therefore overstates both tiny-data scores by a factor of about ten. Chance for 1,000 classes is 0.1%, so the corrected scores are about 3.8 and 4.4 times chance, not 3.8% and 4.4%. This is a localized caption error at the tiny-data end and does not by itself change the top-end points, but it misstates the values the caption highlights.

**Evidence Anchors:**
- **Location:** Supplement, Figure S1 caption (`text`, file `parsed/paper.md`)
> to attain 3.8% or 4.4% accuracy, respectively. Networks trained on {5,10,25,50,100} examples per
- **Location:** Supplement, Table S1 (`table`, file `parsed/paper.md`)
> 2
> 0.00444
> 1
> 0.00379

**Math / Logic Trace:**

Percent = fraction x 100. For 1/class: 0.00379 x 100 = 0.379%, not 3.8% (caption/actual = 3.8/0.379 = 10.0). For 2/class: 0.00444 x 100 = 0.444%, not 4.4% (4.4/0.444 = 9.9 with the caption's rounding). Chance = 1/1000 = 0.001 = 0.100%, so accuracy/chance = 3.79 and 4.44 respectively, matching a factor-of-ten decimal slip in the caption.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table S1 lists top-1 accuracies of 0.00379 for 1 example per class and 0.00444 for 2 examples per class. Those are 0.379% and 0.444%, whereas the Figure S1 caption says the networks 'manage to attain 3.8% or 4.4% accuracy'. The caption therefore overstates both tiny-data scores by a factor of about ten. Chance for 1,000 classes is 0.1%, so the corrected scores are about 3.8 and 4.4 times chance, not 3.8% and 4.4%. This is a localized caption error at the tiny-data end and does not by itself change the top-end points, but it misstates the values the caption highlights.
  - **Anchor (Supplement, Figure S1 caption, `text`, `parsed/paper.md`):**
    > to attain 3.8% or 4.4% accuracy, respectively. Networks trained on {5,10,25,50,100} examples per
  - **Anchor (Supplement, Table S1, `table`, `parsed/paper.md`):**
    > 2
    > 0.00444
    > 1
    > 0.00379
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified and no defense found in the caption, text, or Table S1. Table S1 lists 0.00379 at 1 example per class and 0.00444 at 2 examples per class, which are 0.379% and 0.444%. The Figure S1 caption instead says 3.8% and 4.4%, overstating both by about tenfold (factors about 10.0 and 9.9 allowing for the caption's one-decimal rounding). Chance for 1000 classes is 0.1%, so the correct values are about 3.8 and 4.4 times chance, not 3.8% and 4.4% accuracy. This is a localized minor caption arithmetic error, but it is genuine.
  - **Anchor (Supplement, Figure S1 caption, `text`, `parsed/paper.md`):**
    > to attain 3.8% or 4.4% accuracy, respectively. Networks trained on {5,10,25,50,100} examples per
  - **Anchor (Supplement, Table S1, `table`, `parsed/paper.md`):**
    > 2
    > 0.00444
    > 1
    > 0.00379
  - **Verification Command (`analysis`):** `python3 -c "print(0.00379*100,3.8/(0.00379*100),0.00444*100,4.4/(0.00444*100))"` (exit `0` — Printed values are 0.379 percent with claimed/actual ratio 10.03, and 0.444 percent with ratio 9.91, confirming an about tenfold overstatement.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (3)

### [HIGH] Random-filter results at layer 3 and above record failure to converge, not random-feature quality (`tkt_0126e4e0f062`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 4.3 reports that random frozen layers fall to near-chance from layer 3 onward and concludes that even features transferred from a distant task beat random filters. Footnote 5 says the three-random-layer training loss failed to converge and reached only chance-level validation performance, and the text allows that different settings might converge much better. The Figure 3 random-panel markers also bounce at layers 4 to 7 (about 0.019, 0.050, 0.015 and 0.015, versus 0.001 at layer 3), which is not a stable measure of how good random features are. Layers 1 and 2 did produce usable scores (about 0.492 and 0.403 from a 0.576 starting point), so the narrower trained-beats-random comparison at those layers is supported, but the layer 3-and-above part mainly records training failure under the main training settings.

**Evidence Anchors:**
- **Location:** Section 4.3 'Random Weights', discussion of Figure 3 top-right panel (`text`, file `parsed/paper.md`)
> drops to near-chance levels for layers 3+, which suggests that getting random weights to work in
- **Location:** Section 4.3, footnote 5 (`footnote`, file `parsed/paper.md`)
> 5For example, the training loss of the network with three random layers failed to converge, producing only
- **Location:** Section 4.3, footnote 5 (`footnote`, file `parsed/paper.md`)
> chance-level validation performance. Much better convergence may be possible with different hyperparameters.
- **Location:** Section 4.3 'Random Weights', caveats on the random-weight comparison (`text`, file `parsed/paper.md`)
> initialization details to enable much better performance for random weights.5
- **Location:** Section 4.3 'Random Weights', discussion of Figure 3 bottom panel (`text`, file `parsed/paper.md`)
> Second, transferring even from a distant task is better than using random filters. One possible reason
- **Location:** Figure 3 caption, top-right panel description (`text`, file `parsed/paper.md`)
> Top right: Performance when the first n layers consist of random,

**Math / Logic Trace:**

Chance for 1,000 classes is 1/1000 = 0.001. Figure 3 top-right markers read approximately, for n=0..7: 0.576, 0.492, 0.403, 0.001, 0.019, 0.050, 0.015, 0.015. Drops versus n=0 are 0.084, 0.173, 0.575, 0.557, 0.526, 0.561, 0.561. Only n=3 sits at chance (1.0x chance); n=4 to 7 are 15x to 50x chance yet still low in absolute terms, and n=5 minus n=4 = +0.031 while n=6 minus n=5 = -0.035, a non-monotonic bounce across single runs. The n=3 score relative to its base is -0.575, which is 0.275 beyond the bottom panel axis limit of -0.30, so layers 3 and above are not even plotted on that normalized scale. Footnote 5 states that training with three random layers failed to converge and that much better convergence may be possible with different hyperparameters, so the n>=3 scores confound the quality of random features with failure to train the upper layers under the main schedule. At n=1 and n=2 the dissimilar-task drops are about -0.003 and 0.009 versus random drops of 0.084 and 0.173 (gaps of 0.087 and 0.164), so the low-layer trained-beats-random comparison survives.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 4.3 reports that random frozen layers fall to near-chance from layer 3 onward and concludes that even features transferred from a distant task beat random filters. Footnote 5 says the three-random-layer training loss failed to converge and reached only chance-level validation performance, and the text allows that different settings might converge much better. The Figure 3 random-panel markers also bounce at layers 4 to 7 (about 0.019, 0.050, 0.015 and 0.015, versus 0.001 at layer 3), which is not a stable measure of how good random features are. Layers 1 and 2 did produce usable scores (about 0.492 and 0.403 from a 0.576 starting point), so the narrower trained-beats-random comparison at those layers is supported, but the layer 3-and-above part mainly records training failure under the main training settings.
  - **Anchor (Section 4.3 'Random Weights', discussion of Figure 3 top-right panel, `text`, `parsed/paper.md`):**
    > drops to near-chance levels for layers 3+, which suggests that getting random weights to work in
  - **Anchor (Section 4.3, footnote 5, `footnote`, `parsed/paper.md`):**
    > 5For example, the training loss of the network with three random layers failed to converge, producing only
  - **Anchor (Section 4.3, footnote 5, `footnote`, `parsed/paper.md`):**
    > chance-level validation performance. Much better convergence may be possible with different hyperparameters.
  - **Anchor (Section 4.3 'Random Weights', caveats on the random-weight comparison, `text`, `parsed/paper.md`):**
    > initialization details to enable much better performance for random weights.5
  - **Anchor (Section 4.3 'Random Weights', discussion of Figure 3 bottom panel, `text`, `parsed/paper.md`):**
    > Second, transferring even from a distant task is better than using random filters. One possible reason
  - **Anchor (Figure 3 caption, top-right panel description, `text`, `parsed/paper.md`):**
    > Top right: Performance when the first n layers consist of random,

### [HIGH] Dissimilar-task comparison has no same-task control to separate task distance from lost co-adaptation (`tkt_d904fbac9933`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** For random splits, the paper separates a drop caused by breaking layers that had adapted to each other from a drop caused by features fitting the first task too closely, using a same-task copy as a control; at layers 3 to 5 the first cause dominates. The man-made/natural experiment in Section 4.2 reports only the two fully trained bases and the cross-task transfers, with no same-task copies for the man-made or natural bases. Figure 3's bottom panel subtracts only each base score, so the faster-growing dissimilar-task curve combines both causes. The final-layer gap (25.0 versus 8.3 points) is unlikely to be explained away entirely, because the similar-task same-task copy is back near base by layer 7, but the size of the task-distance effect at layers 3 to 6 cannot be separated from a possibly different layer-teamwork effect in the man-made/natural bases.

**Evidence Anchors:**
- **Location:** Section 4.2 'Dissimilar Datasets', description of Figure 3 top-left panel (`text`, file `parsed/paper.md`)
> The upper-left subplot of Figure 3 shows the accuracy of a baseA and baseB network (white circles)
- **Location:** Section 4.2 'Dissimilar Datasets', description of Figure 3 top-left panel (`text`, file `parsed/paper.md`)
> and BnA and AnB networks (orange hexagons). Lines join common target tasks. The upper of the
- **Location:** Section 4.1, interpretation 4 (decomposition of the frozen-transfer drop) (`text`, file `parsed/paper.md`)
> drop from lost co-adaptation and the drop from features that are less and less general. On layers
- **Location:** Section 4.1, interpretation 4 (decomposition of the frozen-transfer drop) (`text`, file `parsed/paper.md`)
> 3, 4, and 5, the first effect dominates, whereas on layers 6 and 7 the first effect diminishes and
- **Location:** Section 4.1, interpretation 2 (same-task copy performance by layer) (`text`, file `parsed/paper.md`)
> is nearly back to the base level, as is layer 7. As we get closer and closer to the final, 500-way
- **Location:** Section 4.3, description of Figure 3 bottom panel normalization (`text`, file `parsed/paper.md`)
> after subtracting the performance of their individual base cases. These normalized performances
- **Location:** Figure 3 caption, bottom panel description (`text`, file `parsed/paper.md`)
> (red diamonds), all normalized by subtracting their base level performance.

**Math / Logic Trace:**

By the paper's own Section 4.1 decomposition, total frozen-transfer drop = lost-co-adaptation drop + representation-specificity drop. Figure 3 bottom-panel mean drops (base minus transfer) read approximately: dissimilar [0.000, -0.003, 0.009, 0.032, 0.073, 0.130, 0.166, 0.250] and similar [0.000, -0.003, 0.001, 0.006, 0.025, 0.047, 0.045, 0.083] for n=0..7. Their difference is [0.000, 0.000, 0.008, 0.026, 0.048, 0.083, 0.121, 0.167]. Per-direction final drops from the top-left panel are 0.254 (natural target) and 0.246 (man-made target), mean 0.250, matching the bottom panel. If the unreported man-made/natural same-task drops exceeded the random-split same-task drops by the differences above, the whole dissimilar/similar gap at that layer would be lost co-adaptation rather than task distance. The text says the co-adaptation effect dominates the similar-task drop at layers 3 to 5, exactly where the break-even differences are only 0.026, 0.048 and 0.083. At layer 7 the similar-task same-task copy is nearly back to base, so a specificity gap probably remains unless the man-made/natural bases behave very differently (break-even excess 0.167), which is unmeasured. Hence the curve shape and attribution are weakened (major), while the final-layer descriptive gap is not overturned (not critical).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** For random splits, the paper separates a drop caused by breaking layers that had adapted to each other from a drop caused by features fitting the first task too closely, using a same-task copy as a control; at layers 3 to 5 the first cause dominates. The man-made/natural experiment in Section 4.2 reports only the two fully trained bases and the cross-task transfers, with no same-task copies for the man-made or natural bases. Figure 3's bottom panel subtracts only each base score, so the faster-growing dissimilar-task curve combines both causes. The final-layer gap (25.0 versus 8.3 points) is unlikely to be explained away entirely, because the similar-task same-task copy is back near base by layer 7, but the size of the task-distance effect at layers 3 to 6 cannot be separated from a possibly different layer-teamwork effect in the man-made/natural bases.
  - **Anchor (Section 4.2 'Dissimilar Datasets', description of Figure 3 top-left panel, `text`, `parsed/paper.md`):**
    > The upper-left subplot of Figure 3 shows the accuracy of a baseA and baseB network (white circles)
  - **Anchor (Section 4.2 'Dissimilar Datasets', description of Figure 3 top-left panel, `text`, `parsed/paper.md`):**
    > and BnA and AnB networks (orange hexagons). Lines join common target tasks. The upper of the
  - **Anchor (Section 4.1, interpretation 4 (decomposition of the frozen-transfer drop), `text`, `parsed/paper.md`):**
    > drop from lost co-adaptation and the drop from features that are less and less general. On layers
  - **Anchor (Section 4.1, interpretation 4 (decomposition of the frozen-transfer drop), `text`, `parsed/paper.md`):**
    > 3, 4, and 5, the first effect dominates, whereas on layers 6 and 7 the first effect diminishes and
  - **Anchor (Section 4.1, interpretation 2 (same-task copy performance by layer), `text`, `parsed/paper.md`):**
    > is nearly back to the base level, as is layer 7. As we get closer and closer to the final, 500-way
  - **Anchor (Section 4.3, description of Figure 3 bottom panel normalization, `text`, `parsed/paper.md`):**
    > after subtracting the performance of their individual base cases. These normalized performances
  - **Anchor (Figure 3 caption, bottom panel description, `text`, `parsed/paper.md`):**
    > (red diamonds), all normalized by subtracting their base level performance.

### [LOW] Figure 3 final-layer drops of 8% versus 25% are percentage points, not relative percents (`tkt_34f4b46c5027`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 4.3 calls the final-layer drops 8% for similar tasks and 25% for dissimilar tasks. Figure 3's bottom axis is in accuracy units from 0.00 down to -0.30, so these are 8 and 25 percentage points. From the similar-task base accuracy of 0.625, an 8-point drop is a 12.8% relative drop; for the two dissimilar targets, whose base accuracies read from Figure 3 are about 0.653 and 0.537, drops of about 0.254 and 0.246 are 38.9% and 45.8% relative drops. The labelling understates the relative gap and does not change its direction, so it is a localized reporting error.

**Evidence Anchors:**
- **Location:** Section 4.3 'Random Weights', discussion of Figure 3 bottom panel (`text`, file `parsed/paper.md`)
> with a drop by the final layer for similar tasks of only 8% vs. 25% for dissimilar tasks.
- **Location:** Figure 3, bottom panel axis label (`text`, file `parsed/paper.md`)
> Relative top-1 accuracy (higher is better)
- **Location:** Figure 3, bottom panel axis tick labels (0.00 to -0.30 in accuracy units) (`text`, file `parsed/paper.md`)
> −0.30
- **Location:** Section 4.1, interpretation 1 (500-class base accuracy) (`text`, file `parsed/paper.md`)
> attains a top-1 accuracy of 0.625, or 37.5% error. This error is lower than the 42.5% top-1 error

**Math / Logic Trace:**

Percent relative drop = percentage-point drop / base accuracy x 100. Similar tasks: 0.08 / 0.625 x 100 = 12.8%, final accuracy 0.545. Natural target: 0.254 / 0.653 x 100 = 38.9%, final 0.399. Man-made target: 0.246 / 0.537 x 100 = 45.8%, final 0.291. Mean dissimilar base (0.653+0.537)/2 = 0.595 with mean drop 0.250 gives a 42.0% relative drop. Chance levels are 1/449 = 0.223% and 1/551 = 0.181%, a difference of only 0.041 percentage points, so chance adjustment does not change these conversions. The bottom axis runs 0.00 to -0.30 in accuracy units, confirming that 0.08 and 0.25 are percentage-point drops; calling them 8% and 25% understates the relative dissimilar/similar gap (42.0% versus 12.8%) without reversing it.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 4.3 calls the final-layer drops 8% for similar tasks and 25% for dissimilar tasks. Figure 3's bottom axis is in accuracy units from 0.00 down to -0.30, so these are 8 and 25 percentage points. From the similar-task base accuracy of 0.625, an 8-point drop is a 12.8% relative drop; for the two dissimilar targets, whose base accuracies read from Figure 3 are about 0.653 and 0.537, drops of about 0.254 and 0.246 are 38.9% and 45.8% relative drops. The labelling understates the relative gap and does not change its direction, so it is a localized reporting error.
  - **Anchor (Section 4.3 'Random Weights', discussion of Figure 3 bottom panel, `text`, `parsed/paper.md`):**
    > with a drop by the final layer for similar tasks of only 8% vs. 25% for dissimilar tasks.
  - **Anchor (Figure 3, bottom panel axis label, `text`, `parsed/paper.md`):**
    > Relative top-1 accuracy (higher is better)
  - **Anchor (Figure 3, bottom panel axis tick labels (0.00 to -0.30 in accuracy units), `text`, `parsed/paper.md`):**
    > −0.30
  - **Anchor (Section 4.1, interpretation 1 (500-class base accuracy), `text`, `parsed/paper.md`):**
    > attains a top-1 accuracy of 0.625, or 37.5% error. This error is lower than the 42.5% top-1 error


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
