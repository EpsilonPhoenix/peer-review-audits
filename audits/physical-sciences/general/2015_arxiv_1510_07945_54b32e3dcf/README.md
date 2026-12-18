# Audit Report: Learning Multi-Domain Convolutional Neural Networks for Visual Tracking

## Executive Summary

- **Paper ID:** `arxiv_1510_07945_54b32e3dcf`
- **Status:** `in_review`
- **Authors:** Hyeonseob Nam, Bohyung Han
- **Year:** 2015
- **Venue:** IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings - IEEE Computer Society Conference on Computer Vision and Pattern Recognition/Proceedings
- **Discipline:** Physical Sciences
- **DOI:** `10.1109/cvpr.2016.465`
- **arXiv ID:** `1510.07945`
- **Paper Type:** `methodological`
- **Identification Strategy:** none (non-causal algorithmic benchmark evaluation: one-pass evaluation on OTB50/OTB100 and VOT2014 baseline/region_noise protocols)
- **Generated At:** 2026-12-18 00:57:55 UTC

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
| In Progress | 3 |
| Total Tickets | 9 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Evaluation on OTB, Figure otb_result (OTB50 and OTB100 precision and success plots)]: MDNet outperforms state-of-the-art trackers significantly on both OTB50 and OTB100 in center-location-error precision and bounding-box-overlap success under one-pass evaluation.
  > It clearly illustrates that our algorithm, denoted by MDNet, outperforms the state-of-the-art trackers significantly in both measures.
- **`C2`** [Evaluation on VOT2014 Dataset, Table vot (table_1) and Figure vot] (Tables: table_1): On VOT2014, averaged over baseline and region_noise experiments, MDNet ranks first overall (combined rank 2.29), with the best accuracy score 0.63 (rank 2.50) and robustness score 0.16 (rank 2.08), i.e. first in accuracy and first or second in robustness with fewer re-initializations than other methods.
  > As illustrated in Table \ref{tab:vot} and Figure \ref{fig:vot}, MDNet is ranked top overall---the first place in accuracy and the first or second place in robustness; it demonstrates much better accuracy than all other methods, even with fewer re-initializations.
- **`C3`** [Evaluation on OTB, internal comparisons, Figure component (OTB100 precision and success plots)]: Each component helps performance on OTB100: the full MDNet beats the single-domain SDNet (testing multi-domain pretraining), MDNet without bounding-box regression (MDNet--BB), and MDNet without bounding-box regression and hard negative mining (MDNet--BB--HM).
  > The performances of all the variations are not as good as our full algorithm (MDNet) and each component in our tracking algorithm is helpful to improve performance.
- **`C4`** [Evaluation on OTB, attribute analysis, Figure otb_attributes (success plots for eight challenge attributes)]: MDNet effectively handles all eight OTB100 challenge attributes shown (including occlusion, rotation and scale variation), and in particular tracks targets in low-resolution sequences where low-level-feature trackers are not successful.
  > Figure \ref{fig:otb_attributes} demonstrates that our tracker effectively handles all kinds of challenging situations that often require high-level semantic understanding.
- **`C5`** [Evaluation on VOT2014 Dataset, region_noise experiment discussion] (Tables: table_1): MDNet remains effective under the VOT2014 region_noise protocol with randomly perturbed (imprecise) initializations, which the authors interpret as showing it can be combined with a re-detection module for long-term tracking.
  > Furthermore, MDNet works well with imprecise re-initializations as shown in the region_noise experiment results, which implies that it can be effectively combined with a re-detection module and achieve long-term tracking.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 6)

### [HIGH] Hard-negative-mining effect is not tested in the full tracker (`tkt_dfd0ba757eb7`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The full tracker uses both box tightening (bounding-box regression) and choosing the background examples it finds most confusing (hard negative mining). The tested versions are the full tracker, a version with box tightening removed, and a version with both removed. There is no version with box tightening kept and hard-example choice removed, so the paper does not show that hard-example choice helps in the full tracker, only that it helps after box tightening has been removed. The two parts could interact, so one result need not carry over to the other setting.

**Evidence Anchors:**
- **Location:** Evaluation on OTB, internal comparisons paragraph (`text`, file `parsed/paper.md`)
> We also investigate two additional versions of our tracking algorithm---MDNet without bounding box regression (MDNet--BB) and MDNet without bounding box regression and hard negative mining (MDNet--BB--HM).
- **Location:** Online Tracking using MDNet, Hard Minibatch Mining (`text`, file `parsed/paper.md`)
> The hard negative examples are identified by testing $M^- (\gg M_h^-)$ negative samples and selecting the ones with top $M_h^-$ positive scores.
- **Location:** Evaluation on OTB, internal comparisons paragraph (`text`, file `parsed/paper.md`)
> The performances of all the variations are not as good as our full algorithm (MDNet) and each component in our tracking algorithm is helpful to improve performance.

**Math / Logic Trace:**

Code the two online components as BB in {0,1} and HM in {0,1}. The named variants give cells (BB,HM) = (1,1) for MDNet, (0,1) for MDNet--BB, and (0,0) for MDNet--BB--HM. Cell (1,0), bounding-box regression on with hard negative mining off, is absent. Hence the BB effect with HM on, (1,1)-(0,1), and the HM effect with BB off, (0,1)-(0,0), are estimable, but the HM effect in the full tracker, (1,1)-(1,0), is not. Unless a no-interaction assumption is stated and justified, the HM contribution to the full algorithm cannot be inferred from the BB-off contrast alone.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The full tracker uses both box tightening (bounding-box regression) and choosing the background examples it finds most confusing (hard negative mining). The tested versions are the full tracker, a version with box tightening removed, and a version with both removed. There is no version with box tightening kept and hard-example choice removed, so the paper does not show that hard-example choice helps in the full tracker, only that it helps after box tightening has been removed. The two parts could interact, so one result need not carry over to the other setting.
  - **Anchor (Evaluation on OTB, internal comparisons paragraph, `text`, `parsed/paper.md`):**
    > We also investigate two additional versions of our tracking algorithm---MDNet without bounding box regression (MDNet--BB) and MDNet without bounding box regression and hard negative mining (MDNet--BB--HM).
  - **Anchor (Online Tracking using MDNet, Hard Minibatch Mining, `text`, `parsed/paper.md`):**
    > The hard negative examples are identified by testing $M^- (\gg M_h^-)$ negative samples and selecting the ones with top $M_h^-$ positive scores.
  - **Anchor (Evaluation on OTB, internal comparisons paragraph, `text`, `parsed/paper.md`):**
    > The performances of all the variations are not as good as our full algorithm (MDNet) and each component in our tracking algorithm is helpful to improve performance.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed after a full-text check. The only online-component variants named are the full MDNet, MDNet--BB (bounding-box regression removed, hard negative mining retained), and MDNet--BB--HM (both removed). The cell with bounding-box regression kept and hard negative mining removed is absent everywhere in the paper, including the implementation details and conclusion, and no no-interaction assumption is stated. The bounding-box effect with hard negative mining on and the hard-negative effect with bounding-box regression off are therefore estimable, but the hard-negative effect in the full tracker is not. The sentence claiming each component is helpful overstates what this nested comparison shows for hard negative mining in the full algorithm.
  - **Anchor (Evaluation on OTB, internal comparisons paragraph, `text`, `parsed/paper.md`):**
    > We also investigate two additional versions of our tracking algorithm---MDNet without bounding box regression (MDNet--BB) and MDNet without bounding box regression and hard negative mining (MDNet--BB--HM).
  - **Anchor (Online Tracking using MDNet, Hard Minibatch Mining, `text`, `parsed/paper.md`):**
    > The hard negative examples are identified by testing $M^- (\gg M_h^-)$ negative samples and selecting the ones with top $M_h^-$ positive scores.
  - **Anchor (Evaluation on OTB, internal comparisons paragraph, `text`, `parsed/paper.md`):**
    > The performances of all the variations are not as good as our full algorithm (MDNet) and each component in our tracking algorithm is helpful to improve performance.

### [HIGH] Hard-negative-mining benefit in the full tracker is not isolated (`tkt_4c6727a0d941`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The internal OTB100 comparisons show the full tracker ahead of the three listed variants, and the legend gaps are positive: removing bounding-box adjustment lowers precision at 20 pixels by 0.018 and success AUC by 0.028, while also removing hard-example mining lowers them further by 0.075 and 0.048. However, hard-example mining is only removed in a version that already lacks bounding-box adjustment. The version with bounding-box adjustment but without hard-example mining is never reported, so the paper does not measure the mining step's effect inside the full tracker and cannot rule out an interaction between the two steps. The broad conclusion that each component helps therefore goes beyond the tested combinations, even though the full tracker's overall lead is not in question.

**Evidence Anchors:**
- **Location:** Evaluation on OTB, internal comparisons paragraph (`text`)
> We also investigate two additional versions of our tracking algorithm---MDNet without bounding box regression (MDNet--BB) and MDNet without bounding box regression and hard negative mining (MDNet--BB--HM).
- **Location:** Evaluation on OTB, internal comparisons paragraph (`text`)
> The performances of all the variations are not as good as our full algorithm (MDNet) and each component in our tracking algorithm is helpful to improve performance.
- **Location:** Evaluation on OTB, internal comparisons paragraph (`text`)
> The effectiveness of our multi-domain pretraining technique is tested by comparison with the single-domain learning method (SDNet), where the network is trained with a single branch using the data from multiple sequences.

**Math / Logic Trace:**

Let Y(B,H) be an OTB100 score with bounding-box regression B and hard-negative mining H. Reported cells are Y(1,1)=full MDNet (0.909 precision, 0.678 success), Y(0,1)=MDNet-BB (0.891, 0.650), and Y(0,0)=MDNet-BB-HM (0.816, 0.602). The identifiable contrasts are the bounding-box effect with mining on, Y(1,1)-Y(0,1)=0.018 precision and 0.028 success, and the mining effect with bounding-box regression off, Y(0,1)-Y(0,0)=0.075 and 0.048. The mining effect in the full configuration, Y(1,1)-Y(1,0), requires the unreported Y(1,0) cell (bounding-box regression on, mining off). Without that cell neither that effect nor the interaction [Y(1,1)-Y(1,0)]-[Y(0,1)-Y(0,0)] is identified; claiming each component helps in the full algorithm implicitly assumes the interaction is zero. The separate full-minus-SDNet gaps (0.044 precision, 0.033 success) concern multi-domain pretraining and do not fill the missing cell.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The internal OTB100 comparisons show the full tracker ahead of the three listed variants, and the legend gaps are positive: removing bounding-box adjustment lowers precision at 20 pixels by 0.018 and success AUC by 0.028, while also removing hard-example mining lowers them further by 0.075 and 0.048. However, hard-example mining is only removed in a version that already lacks bounding-box adjustment. The version with bounding-box adjustment but without hard-example mining is never reported, so the paper does not measure the mining step's effect inside the full tracker and cannot rule out an interaction between the two steps. The broad conclusion that each component helps therefore goes beyond the tested combinations, even though the full tracker's overall lead is not in question.
  - **Anchor (Evaluation on OTB, internal comparisons paragraph, `text`):**
    > We also investigate two additional versions of our tracking algorithm---MDNet without bounding box regression (MDNet--BB) and MDNet without bounding box regression and hard negative mining (MDNet--BB--HM).
  - **Anchor (Evaluation on OTB, internal comparisons paragraph, `text`):**
    > The performances of all the variations are not as good as our full algorithm (MDNet) and each component in our tracking algorithm is helpful to improve performance.
  - **Anchor (Evaluation on OTB, internal comparisons paragraph, `text`):**
    > The effectiveness of our multi-domain pretraining technique is tested by comparison with the single-domain learning method (SDNet), where the network is trained with a single branch using the data from multiple sequences.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against the full text. The paper reports only three internal variants besides the full tracker: SDNet, MDNet without bounding-box regression, and MDNet without bounding-box regression and hard negative mining. That nested set identifies the bounding-box effect when hard-example mining is on and the mining effect only when bounding-box regression is already off; the bounding-box-on/mining-off version needed to measure mining inside the full tracker is never reported, and no other section, footnote, table or conclusion statement fills that missing cell. The claim that each component helps therefore assumes away a possible interaction between the two steps. This confirms the ticket narrowly: it does not dispute that the full tracker leads the reported variants, only that the mining benefit in the full configuration is unproven.
  - **Anchor (Evaluation on OTB, internal comparisons paragraph, `text`):**
    > We also investigate two additional versions of our tracking algorithm---MDNet without bounding box regression (MDNet--BB) and MDNet without bounding box regression and hard negative mining (MDNet--BB--HM).
  - **Anchor (Evaluation on OTB, internal comparisons paragraph, `text`):**
    > The performances of all the variations are not as good as our full algorithm (MDNet) and each component in our tracking algorithm is helpful to improve performance.
  - **Anchor (Evaluation on OTB, internal comparisons paragraph, `text`):**
    > The effectiveness of our multi-domain pretraining technique is tested by comparison with the single-domain learning method (SDNet), where the network is trained with a single branch using the data from multiple sequences.

### [MEDIUM] SDNet comparison does not document that other tracker components were held fixed (`tkt_4bdad533d638`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `identification_flaw`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The comparison meant to show the benefit of learning separately from many training videos is described only as a one-branch network trained on data from many videos. The paper does not say whether that version kept the same box-tightening and hard-example steps, how long it was trained, or whether it used the same training examples. Without those details, a reader cannot tell from the paper that only the many-video learning method changed.

**Evidence Anchors:**
- **Location:** Evaluation on OTB, internal comparisons paragraph (`text`, file `parsed/paper.md`)
> The effectiveness of our multi-domain pretraining technique is tested by comparison with the single-domain learning method (SDNet), where the network is trained with a single branch using the data from multiple sequences.
- **Location:** Implementation Details, Network learning paragraph (`text`, file `parsed/paper.md`)
> For multi-domain learning with $K$ training sequences, we train the network for $100K$ iterations with learning rates 0.0001 for convolutional layers
- **Location:** Evaluation on OTB, internal comparisons paragraph (`text`, file `parsed/paper.md`)
> The performances of all the variations are not as good as our full algorithm (MDNet) and each component in our tracking algorithm is helpful to improve performance.

**Math / Logic Trace:**

The SDNet definition specifies only the pretraining branch structure (one branch, data from multiple sequences). It does not state (1) whether SDNet retained bounding-box regression at test time, (2) whether SDNet retained hard negative mining at test time, (3) the pretraining iteration budget used for SDNet, or (4) whether training samples were matched to MDNet. The only stated budget rule is tied to multi-domain learning with K training sequences. As reported, therefore, the MDNet-SDNet gap is not documented to isolate multi-domain pretraining alone; the other settings may well have been held fixed, but the paper does not say so.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The comparison meant to show the benefit of learning separately from many training videos is described only as a one-branch network trained on data from many videos. The paper does not say whether that version kept the same box-tightening and hard-example steps, how long it was trained, or whether it used the same training examples. Without those details, a reader cannot tell from the paper that only the many-video learning method changed.
  - **Anchor (Evaluation on OTB, internal comparisons paragraph, `text`, `parsed/paper.md`):**
    > The effectiveness of our multi-domain pretraining technique is tested by comparison with the single-domain learning method (SDNet), where the network is trained with a single branch using the data from multiple sequences.
  - **Anchor (Implementation Details, Network learning paragraph, `text`, `parsed/paper.md`):**
    > For multi-domain learning with $K$ training sequences, we train the network for $100K$ iterations with learning rates 0.0001 for convolutional layers
  - **Anchor (Evaluation on OTB, internal comparisons paragraph, `text`, `parsed/paper.md`):**
    > The performances of all the variations are not as good as our full algorithm (MDNet) and each component in our tracking algorithm is helpful to improve performance.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed as a documentation flaw, scoped exactly as the ticket states it (minor). SDNet is mentioned in only one sentence in the full paper, defining only its single-branch pretraining on data from multiple sequences. That sentence, the general tracking algorithm, and the implementation details never state for SDNet whether bounding-box regression and hard negative mining were retained online, what pretraining iteration budget SDNet used, or whether its training samples matched MDNet; the only stated budget rule is explicitly for multi-domain learning. Retained components may be inferable from the variant naming, but inference is not documentation, and the budget and sample-matching details are not stated at all. The ticket does not assert a confound actually occurred, and on that hedged basis it stands.
  - **Anchor (Evaluation on OTB, internal comparisons paragraph, `text`, `parsed/paper.md`):**
    > The effectiveness of our multi-domain pretraining technique is tested by comparison with the single-domain learning method (SDNet), where the network is trained with a single branch using the data from multiple sequences.
  - **Anchor (Implementation Details, Network learning paragraph, `text`, `parsed/paper.md`):**
    > For multi-domain learning with $K$ training sequences, we train the network for $100K$ iterations with learning rates 0.0001 for convolutional layers
  - **Anchor (Evaluation on OTB, internal comparisons paragraph, `text`, `parsed/paper.md`):**
    > The performances of all the variations are not as good as our full algorithm (MDNet) and each component in our tracking algorithm is helpful to improve performance.

### [MEDIUM] Ablation ordering is reported from single stochastic runs with no uncertainty information (`tkt_208dcfe7bf06`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Each version was run once, shown only as two plots on the 100-video test set. Yet the tracker draws its candidate boxes at random in every frame and starts the new final layer from random values for each video. With no repeat runs, stated random seed, per-video results, or measure of spread, a reader cannot tell whether the gaps between versions are larger than ordinary run-to-run wobble.

**Evidence Anchors:**
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> Online tracking is performed by evaluating the candidate windows randomly sampled around the previous target state.
- **Location:** Implementation Details, Algorithm 1: Online tracking algorithm (`text`, file `parsed/paper.md`)
> \State Randomly initialize the last layer $\mathbf{w}_6$.
- **Location:** Implementation Details, Target candidate generation paragraph (`text`, file `parsed/paper.md`)
> To generate target candidates in each frame, we draw $N (=256)$ samples
- **Location:** Evaluation on OTB, internal-comparison figure caption (`text`, file `parsed/paper.md`)
> \caption{Precision and success plots on OTB100 for the internal comparisons. }
- **Location:** Evaluation on OTB, internal comparisons paragraph (`text`, file `parsed/paper.md`)
> The performances of all the variations are not as good as our full algorithm (MDNet) and each component in our tracking algorithm is helpful to improve performance.

**Math / Logic Trace:**

The tracker has explicit stochastic steps: 256 Gaussian candidate draws per frame and a randomly initialized new classification layer per test sequence, in addition to drawn training samples. The ablation evidence is a single one-pass run per variant shown as precision and success curves on OTB100, with no repeat runs, seed, dispersion estimate, or per-sequence ablation outcomes reported. With runs_per_variant = 1, repeat_runs_beyond_first = 0 and degrees of freedom for run-to-run variance per variant = 0, so run-to-run spread cannot be estimated from what is reported and the curve ordering cannot be separated from stochastic run variation on the basis of the paper alone.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Each version was run once, shown only as two plots on the 100-video test set. Yet the tracker draws its candidate boxes at random in every frame and starts the new final layer from random values for each video. With no repeat runs, stated random seed, per-video results, or measure of spread, a reader cannot tell whether the gaps between versions are larger than ordinary run-to-run wobble.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > Online tracking is performed by evaluating the candidate windows randomly sampled around the previous target state.
  - **Anchor (Implementation Details, Algorithm 1: Online tracking algorithm, `text`, `parsed/paper.md`):**
    > \State Randomly initialize the last layer $\mathbf{w}_6$.
  - **Anchor (Implementation Details, Target candidate generation paragraph, `text`, `parsed/paper.md`):**
    > To generate target candidates in each frame, we draw $N (=256)$ samples
  - **Anchor (Evaluation on OTB, internal-comparison figure caption, `text`, `parsed/paper.md`):**
    > \caption{Precision and success plots on OTB100 for the internal comparisons. }
  - **Anchor (Evaluation on OTB, internal comparisons paragraph, `text`, `parsed/paper.md`):**
    > The performances of all the variations are not as good as our full algorithm (MDNet) and each component in our tracking algorithm is helpful to improve performance.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed as scoped. The tracker explicitly draws candidate windows at random around the previous state each frame and randomly initializes the new last layer for each test sequence, yet the ablation evidence is a single one-pass set of precision and success curves on OTB100 with one curve per variant. A full-text check finds no repeat runs, random seed, dispersion estimate, or per-sequence ablation outcomes anywhere in the paper, and there is no appendix or replication code supplying them. Averaging over 100 sequences may reduce run-to-run variation, but with no paired per-sequence results or repeat runs its size cannot be estimated from the paper, so the curve ordering cannot be separated from stochastic run variation on the reported evidence alone. The ticket claims only that epistemic limitation, not that the ordering is wrong, and it stands.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > Online tracking is performed by evaluating the candidate windows randomly sampled around the previous target state.
  - **Anchor (Implementation Details, Algorithm 1: Online tracking algorithm, `text`, `parsed/paper.md`):**
    > \State Randomly initialize the last layer $\mathbf{w}_6$.
  - **Anchor (Implementation Details, Target candidate generation paragraph, `text`, `parsed/paper.md`):**
    > To generate target candidates in each frame, we draw $N (=256)$ samples
  - **Anchor (Evaluation on OTB, internal-comparison figure caption, `text`, `parsed/paper.md`):**
    > \caption{Precision and success plots on OTB100 for the internal comparisons. }
  - **Anchor (Evaluation on OTB, internal comparisons paragraph, `text`, `parsed/paper.md`):**
    > The performances of all the variations are not as good as our full algorithm (MDNet) and each component in our tracking algorithm is helpful to improve performance.

### [LOW] Motion blur is mentioned as reported but is not among the eight attributes shown (`tkt_e2137017a272`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The attribute figure does support the narrower ranking claim: in the paper's own per-attribute success legends MDNet has the highest AUC in all eight shown attributes, with margins over the best other tracker ranging from 0.090 to 0.167. The problem is breadth. The text says results are also reported for attributes such as motion blur, and then describes the figure as showing the tracker handles all kinds of challenging situations, yet the figure caption lists exactly eight attributes and motion blur is not one of them; no motion-blur plot or AUC is presented. So the all-situations wording extends beyond the evidence actually shown, without affecting MDNet's first-place AUC in the eight displayed subsets.

**Evidence Anchors:**
- **Location:** Evaluation on OTB, attribute analysis paragraph (`text`)
> For detailed performance analysis, we also report the results on various challenge attributes in OTB100, such as occlusion, rotation, motion blur, etc.
- **Location:** Evaluation on OTB, caption of the eight-attribute success-plot figure (`text`)
> The success plots for eight challenge attributes: fast motion, background clutter, illumination variation, in-plain rotation, low resolution, occlusion, out of view, and scale variation.
- **Location:** Evaluation on OTB, attribute analysis paragraph (`text`)
> Figure \ref{fig:otb_attributes} demonstrates that our tracker effectively handles all kinds of challenging situations that often require high-level semantic understanding.

**Math / Logic Trace:**

Counting the caption list gives 8 attributes: fast motion, background clutter, illumination variation, in-plane rotation (spelled in-plain in the caption), low resolution, occlusion, out of view, and scale variation. Motion blur is absent from that set, so the set of attributes with shown evidence does not contain an attribute the text names as reported. For the eight shown subsets the hardcoded legend AUCs give MDNet margins over the best other tracker of 0.090 (illumination variation) to 0.167 (low resolution, only 9 sequences), confirming first place where plots exist and localising the flaw to the unshown motion-blur/all-situations breadth rather than to the eight rankings.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The attribute figure does support the narrower ranking claim: in the paper's own per-attribute success legends MDNet has the highest AUC in all eight shown attributes, with margins over the best other tracker ranging from 0.090 to 0.167. The problem is breadth. The text says results are also reported for attributes such as motion blur, and then describes the figure as showing the tracker handles all kinds of challenging situations, yet the figure caption lists exactly eight attributes and motion blur is not one of them; no motion-blur plot or AUC is presented. So the all-situations wording extends beyond the evidence actually shown, without affecting MDNet's first-place AUC in the eight displayed subsets.
  - **Anchor (Evaluation on OTB, attribute analysis paragraph, `text`):**
    > For detailed performance analysis, we also report the results on various challenge attributes in OTB100, such as occlusion, rotation, motion blur, etc.
  - **Anchor (Evaluation on OTB, caption of the eight-attribute success-plot figure, `text`):**
    > The success plots for eight challenge attributes: fast motion, background clutter, illumination variation, in-plain rotation, low resolution, occlusion, out of view, and scale variation.
  - **Anchor (Evaluation on OTB, attribute analysis paragraph, `text`):**
    > Figure \ref{fig:otb_attributes} demonstrates that our tracker effectively handles all kinds of challenging situations that often require high-level semantic understanding.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified. The text says results are also reported for challenge attributes such as motion blur, and the next sentence presents the attribute figure as showing the tracker handles all kinds of challenging situations. The figure caption lists exactly eight attributes (fast motion, background clutter, illumination variation, in-plain rotation, low resolution, occlusion, out of view, scale variation) and motion blur is not among them; fast motion is listed as a separate item. A full-text search finds no motion-blur plot, table, appendix or footnote elsewhere in the paper. The flaw is minor and localised to breadth: the eight shown rankings are supported, but the motion-blur/all-situations wording extends beyond the evidence actually presented.
  - **Anchor (Evaluation on OTB, attribute analysis paragraph, `text`):**
    > For detailed performance analysis, we also report the results on various challenge attributes in OTB100, such as occlusion, rotation, motion blur, etc.
  - **Anchor (Evaluation on OTB, caption of the eight-attribute success-plot figure, `text`):**
    > The success plots for eight challenge attributes: fast motion, background clutter, illumination variation, in-plain rotation, low resolution, occlusion, out of view, and scale variation.
  - **Anchor (Evaluation on OTB, attribute analysis paragraph, `text`):**
    > Figure \ref{fig:otb_attributes} demonstrates that our tracker effectively handles all kinds of challenging situations that often require high-level semantic understanding.

### [LOW] Outperformance is called significant with no statistical test or uncertainty reported for OTB (`tkt_0844196526c4`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** MDNet's aggregate leads in the OTB figures are clear: over the runner-up, precision at 20 pixels is higher by 0.083 on OTB50 and 0.095 on OTB100, and success AUC is higher by 0.067 and 0.103. But the text describes this as outperforming the other trackers significantly, while the OTB evaluation reports no per-sequence test, confidence interval, spread, or repeated-run variation, even though the tracker itself uses random candidate sampling and a randomly initialised final layer. Aggregate gaps alone cannot yield a p-value because the sequence-to-sequence spread of the paired differences is not given. This does not show the lead is unreal; it shows the statistical meaning of significantly is asserted rather than demonstrated.

**Evidence Anchors:**
- **Location:** Evaluation on OTB, opening results paragraph (`text`)
> It clearly illustrates that our algorithm, denoted by MDNet, outperforms the state-of-the-art trackers significantly in both measures.
- **Location:** Evaluation on OTB, caption of the OTB50/OTB100 precision and success figure (`text`)
> Precision and success plots on OTB50 \cite{otb1} and OTB100 \cite{otb2}. The numbers in the legend indicate the representative precisions at 20 pixels for precision plots, and the area-under-curve scores for success plots.

**Math / Logic Trace:**

The unit for an OTB comparison is the sequence (n=50 for OTB50, n=100 for OTB100), not the frame, because frames within a sequence are highly dependent. A paired test needs the standard deviation s of the per-sequence score differences: t = gap/(s/sqrt(n)). The figures give only the mean gaps (0.083, 0.067, 0.095, 0.103). Solving for the largest s that would reach two-sided p<0.05 gives thresholds of 0.292, 0.236, 0.479 and 0.519 respectively, but s itself is nowhere reported, so p cannot be computed from the paper. The verification script reproduces the gaps and these thresholds from the hardcoded legend values.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** MDNet's aggregate leads in the OTB figures are clear: over the runner-up, precision at 20 pixels is higher by 0.083 on OTB50 and 0.095 on OTB100, and success AUC is higher by 0.067 and 0.103. But the text describes this as outperforming the other trackers significantly, while the OTB evaluation reports no per-sequence test, confidence interval, spread, or repeated-run variation, even though the tracker itself uses random candidate sampling and a randomly initialised final layer. Aggregate gaps alone cannot yield a p-value because the sequence-to-sequence spread of the paired differences is not given. This does not show the lead is unreal; it shows the statistical meaning of significantly is asserted rather than demonstrated.
  - **Anchor (Evaluation on OTB, opening results paragraph, `text`):**
    > It clearly illustrates that our algorithm, denoted by MDNet, outperforms the state-of-the-art trackers significantly in both measures.
  - **Anchor (Evaluation on OTB, caption of the OTB50/OTB100 precision and success figure, `text`):**
    > Precision and success plots on OTB50 \cite{otb1} and OTB100 \cite{otb2}. The numbers in the legend indicate the representative precisions at 20 pixels for precision plots, and the area-under-curve scores for success plots.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified as a minor wording flaw. The OTB text uses 'significantly' for the lead over other trackers, but the OTB evaluation reports only aggregate precision and success values in figure legends, with no per-sequence spread, confidence interval, statistical test, or repeated-run variation anywhere in the paper, despite random candidate sampling and a randomly initialised final layer in the method. The separate remark about statistical significance concerns the VOT ranking protocol, not an OTB test, so it supplies no defence here. Aggregate gaps alone cannot produce a p-value without the sequence-to-sequence spread of paired differences. This does not show the lead is unreal; it shows the statistical reading of 'significantly' is asserted rather than demonstrated, exactly as the ticket states.
  - **Anchor (Evaluation on OTB, opening results paragraph, `text`):**
    > It clearly illustrates that our algorithm, denoted by MDNet, outperforms the state-of-the-art trackers significantly in both measures.
  - **Anchor (Evaluation on OTB, caption of the OTB50/OTB100 precision and success figure, `text`):**
    > Precision and success plots on OTB50 \cite{otb1} and OTB100 \cite{otb2}. The numbers in the legend indicate the representative precisions at 20 pixels for precision plots, and the area-under-curve scores for success plots.
  - **Anchor (Evaluation on VOT2014 Dataset, paragraph describing the VOT protocol, `text`):**
    > The VOT evaluation also provides a ranking analysis based on both statistical and practical significance of the performance gap between trackers.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (3)

### [HIGH] VOT2014 ranks quoted as two-experiment averages are baseline-only values (`tkt_cea8e43316db`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table vot is captioned as giving average scores and ranks on the two VOT2014 experiments, baseline and region_noise, and the text quotes MDNet accuracy rank 2.50, robustness rank 2.08 and combined rank 2.29 from it. Those three numbers are the baseline-experiment values, not averages over the two experiments. In the paper's region_noise panel and ranking plot MDNet has accuracy rank 3.31, robustness rank 3.58 and combined rank 3.45. Averaging baseline and region_noise gives accuracy rank 2.905, robustness rank 2.83 and combined rank 2.87 for MDNet, and similarly different averages for the other trackers (for example SAMF robustness rank averages to 5.26, not the table's 5.58, and PLT_14 robustness rank to 2.415, not 2.75). Correct averaging still leaves MDNet first overall, so this overstates the lead and hides the weaker region_noise ranks rather than reversing first place.

**Evidence Anchors:**
- **Location:** Evaluation on VOT2014 Dataset, Table vot caption (`table`)
> The average scores and ranks of accuracy and robustness on the two experiments in VOT2014
- **Location:** Evaluation on VOT2014 Dataset, discussion of Table vot and Figure vot (`text`)
> MDNet is ranked top overall---the first place in accuracy and the first or second place in robustness
- **Location:** Evaluation on VOT2014 Dataset, Table vot, MDNet row (`table`)
> {\color{red}0.63} | {\color{red}2.50} | {\color{blue}0.16} | {\color{red}2.08} | {\color{red}2.29}

**Math / Logic Trace:**

For each tracker the table combined rank is the mean of its accuracy and robustness ranks, which checks out given the baseline inputs. The error is the inputs presented as two-experiment averages. Baseline MDNet ranks are accuracy 2.50, robustness 2.08, combined 2.29, matching the quoted values exactly. Region_noise MDNet ranks in the paper's region_noise panel/ranking plot are 3.31, 3.58 and 3.45. Two-experiment averages are therefore (2.50+3.31)/2=2.905 for accuracy, (2.08+3.58)/2=2.830 for robustness and (2.29+3.45)/2=2.870 combined. The robustness average exceeds the quoted 2.08 by 0.75. The same pattern holds across trackers: baseline marker ranks in the baseline ranking plot reproduce the table ranks, while averaging in the distinct region_noise marker ranks moves every tracker's average, e.g. MUSTer accuracy 4.50 to 4.585 average, KCF robustness 5.67 to 5.33 average, DGT accuracy 4.49 to 4.035 average. The verification script computes all eight trackers from the transcribed per-experiment panel values.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table vot is captioned as giving average scores and ranks on the two VOT2014 experiments, baseline and region_noise, and the text quotes MDNet accuracy rank 2.50, robustness rank 2.08 and combined rank 2.29 from it. Those three numbers are the baseline-experiment values, not averages over the two experiments. In the paper's region_noise panel and ranking plot MDNet has accuracy rank 3.31, robustness rank 3.58 and combined rank 3.45. Averaging baseline and region_noise gives accuracy rank 2.905, robustness rank 2.83 and combined rank 2.87 for MDNet, and similarly different averages for the other trackers (for example SAMF robustness rank averages to 5.26, not the table's 5.58, and PLT_14 robustness rank to 2.415, not 2.75). Correct averaging still leaves MDNet first overall, so this overstates the lead and hides the weaker region_noise ranks rather than reversing first place.
  - **Anchor (Evaluation on VOT2014 Dataset, Table vot caption, `table`):**
    > The average scores and ranks of accuracy and robustness on the two experiments in VOT2014
  - **Anchor (Evaluation on VOT2014 Dataset, discussion of Table vot and Figure vot, `text`):**
    > MDNet is ranked top overall---the first place in accuracy and the first or second place in robustness
  - **Anchor (Evaluation on VOT2014 Dataset, Table vot, MDNet row, `table`):**
    > {\color{red}0.63} | {\color{red}2.50} | {\color{blue}0.16} | {\color{red}2.08} | {\color{red}2.29}

### [LOW] Much-better accuracy and fewer re-initializations overstate Table vot scores (`tkt_732793cd1361`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The text says MDNet demonstrates much better accuracy than all other methods, even with fewer re-initializations. The accuracy-score margin in Table vot is only 0.02: baseline MDNet 0.63 versus next-best KCF 0.61 (about 3.3% relative), and region_noise MDNet 0.60 versus next-best 0.58. No uncertainty interval or significance result for that 0.02 score gap is reported in the table discussion. The paper defines robustness as the number of failures, so a lower robustness score means fewer failures and re-initializations. PLT_14 has a lower robustness score than MDNet in both experiments, 0.14 versus 0.16 at baseline and 0.16 versus 0.30 in region_noise, so MDNet does not have the fewest failures. Its better robustness rank at baseline does not change those score comparisons.

**Evidence Anchors:**
- **Location:** Evaluation on VOT2014 Dataset, discussion of Table vot and Figure vot (`text`)
> it demonstrates much better accuracy than all other methods, even with fewer re-initializations.
- **Location:** Evaluation on VOT2014 Dataset, protocol description (`text`)
> reports both accuracy and robustness, which correspond to the bounding box overlap ratio and the number of failures, respectively.
- **Location:** Evaluation on VOT2014 Dataset, Table vot, PLT_14 row (`table`)
> | {PLT_14} | 0.53 | 5.58 | {\color{red}0.14} | {\color{blue}2.75} | 4.17 |
- **Location:** Evaluation on VOT2014 Dataset, Table vot, MDNet row (`table`)
> {\color{red}0.63} | {\color{red}2.50} | {\color{blue}0.16} | {\color{red}2.08} | {\color{red}2.29}

**Math / Logic Trace:**

Baseline accuracy margin: 0.63-0.61=0.02, i.e. 0.02/0.61=3.279% relative to the runner-up; region_noise margin: 0.60-0.58=0.02, i.e. 3.448%. Robustness comparison (lower is fewer failures): baseline PLT_14 0.14 is below MDNet 0.16 by 0.02; region_noise PLT_14 0.16 is below MDNet 0.30 by 0.14, and MDNet's own robustness score rises by 0.14 (87.5%) from baseline to region_noise. Hence 'much better' rests on a 0.02 score gap with no reported uncertainty, and 'fewer re-initializations' than all rivals is contradicted on the score measure the paper itself defines.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The text says MDNet demonstrates much better accuracy than all other methods, even with fewer re-initializations. The accuracy-score margin in Table vot is only 0.02: baseline MDNet 0.63 versus next-best KCF 0.61 (about 3.3% relative), and region_noise MDNet 0.60 versus next-best 0.58. No uncertainty interval or significance result for that 0.02 score gap is reported in the table discussion. The paper defines robustness as the number of failures, so a lower robustness score means fewer failures and re-initializations. PLT_14 has a lower robustness score than MDNet in both experiments, 0.14 versus 0.16 at baseline and 0.16 versus 0.30 in region_noise, so MDNet does not have the fewest failures. Its better robustness rank at baseline does not change those score comparisons.
  - **Anchor (Evaluation on VOT2014 Dataset, discussion of Table vot and Figure vot, `text`):**
    > it demonstrates much better accuracy than all other methods, even with fewer re-initializations.
  - **Anchor (Evaluation on VOT2014 Dataset, protocol description, `text`):**
    > reports both accuracy and robustness, which correspond to the bounding box overlap ratio and the number of failures, respectively.
  - **Anchor (Evaluation on VOT2014 Dataset, Table vot, PLT_14 row, `table`):**
    > | {PLT_14} | 0.53 | 5.58 | {\color{red}0.14} | {\color{blue}2.75} | 4.17 |
  - **Anchor (Evaluation on VOT2014 Dataset, Table vot, MDNet row, `table`):**
    > {\color{red}0.63} | {\color{red}2.50} | {\color{blue}0.16} | {\color{red}2.08} | {\color{red}2.29}

### [LOW] Re-detection and long-term tracking implication is not tested by the region_noise protocol (`tkt_a4d55fb876ea`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** After the region_noise results the paper says this implies MDNet can be effectively combined with a re-detection module and achieve long-term tracking. The protocol described in the same section does not test that combination: a tracker is re-initialized whenever tracking fails, and region_noise only perturbs the initial bounding box. No re-detection module is implemented or evaluated, there is no disappearance-and-reappearance test, and there is no reset-free long-term run. Region_noise therefore at most shows how the tracker copes with a sloppy starting box under a reset protocol; MDNet's robustness score also worsens from 0.16 at baseline to 0.30 in region_noise. The long-term re-detection sentence is an untested extrapolation, not a demonstrated result.

**Evidence Anchors:**
- **Location:** Evaluation on VOT2014 Dataset, region_noise discussion (`text`)
> Furthermore, MDNet works well with imprecise re-initializations as shown in the region_noise experiment results, which implies that it can be effectively combined with a re-detection module and achieve long-term tracking.
- **Location:** Evaluation on VOT2014 Dataset, protocol description (`text`)
> a tracker is re-initialized whenever tracking fails
- **Location:** Evaluation on VOT2014 Dataset, protocol description (`text`)
> trackers are initialized with either ground-truth bounding boxes (baseline) or randomly perturbed ones (region_noise).

**Math / Logic Trace:**

Logic trace: (1) VOT2014 protocol resets the tracker on failure, so failures do not become long reset-free tracks. (2) Region_noise changes only the initial box (ground truth perturbed), it does not remove the target, occlude it for a re-detection trial, or attach any re-detection module. (3) Numerical scores move against a simple works-well reading in absolute terms: MDNet accuracy score 0.63 to 0.60 and robustness (failures) score 0.16 to 0.30 from baseline to region_noise, an 87.5% increase in the failures measure, while PLT_14 robustness stays at 0.14 to 0.16. Relative ranks remain near the top, but neither premise tests recovery by a re-detection module or long-term tracking without resets, so the implication in the quoted sentence is unsupported by the reported experiment.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** After the region_noise results the paper says this implies MDNet can be effectively combined with a re-detection module and achieve long-term tracking. The protocol described in the same section does not test that combination: a tracker is re-initialized whenever tracking fails, and region_noise only perturbs the initial bounding box. No re-detection module is implemented or evaluated, there is no disappearance-and-reappearance test, and there is no reset-free long-term run. Region_noise therefore at most shows how the tracker copes with a sloppy starting box under a reset protocol; MDNet's robustness score also worsens from 0.16 at baseline to 0.30 in region_noise. The long-term re-detection sentence is an untested extrapolation, not a demonstrated result.
  - **Anchor (Evaluation on VOT2014 Dataset, region_noise discussion, `text`):**
    > Furthermore, MDNet works well with imprecise re-initializations as shown in the region_noise experiment results, which implies that it can be effectively combined with a re-detection module and achieve long-term tracking.
  - **Anchor (Evaluation on VOT2014 Dataset, protocol description, `text`):**
    > a tracker is re-initialized whenever tracking fails
  - **Anchor (Evaluation on VOT2014 Dataset, protocol description, `text`):**
    > trackers are initialized with either ground-truth bounding boxes (baseline) or randomly perturbed ones (region_noise).


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
