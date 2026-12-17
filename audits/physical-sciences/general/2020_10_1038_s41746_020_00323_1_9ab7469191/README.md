# Audit Report: The future of digital health with federated learning

## Executive Summary

- **Paper ID:** `10_1038_s41746_020_00323_1_9ab7469191`
- **Status:** `completed`
- **Authors:** Nicola Rieke, Jonny Hancox, Wenqi Li, Fausto Milletarì, Holger R. Roth, Shadi Albarqouni, Spyridon Bakas, Mathieu N. Galtier, Bennett A. Landman, Klaus Maier-Hein, Sébastien Ourselin, Micah Sheller, Ronald M. Summers, Andrew Trask, Daguang Xu, Maximilian Baust, M. Jorge Cardoso
- **Year:** 2020
- **Venue:** npj Digital Medicine
- **Discipline:** Physical Sciences
- **DOI:** `10.1038/s41746-020-00323-1`
- **PMCID:** `PMC7490367`
- **arXiv ID:** `2003.08119`
- **Paper Type:** `review_survey`
- **Identification Strategy:** None - narrative review/perspective with no new empirical causal identification strategy; synthesis of prior federated learning literature and cited feasibility studies
- **Generated At:** 2026-12-17 23:00:32 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 2 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 2 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Introduction]: Recent research shows federated learning can achieve performance comparable to training on co-located centralised data and superior to models trained only on isolated single-institution data.
  > Recent research has shown that this approach can achieve a performance that is comparable to
a scenario where the data was co-located in a data lake
and superior to the models that only see isolated singleinstitutional data [12, 13].
- **`C2`** [Introduction]: Federated Learning addresses data governance and privacy by training algorithms collaboratively across institutions without exchanging the underlying patient datasets.
  > Federated Learning (FL) [9, 10, 11] is a learning
paradigm that seeks to address the problem of data governance and privacy by training algorithms collaboratively
without exchanging the underlying datasets.
- **`C3`** [Abstract]: Existing medical data is not fully exploited by ML primarily because it sits in data silos and privacy concerns restrict access to it, and without sufficient data ML cannot reach its full potential or transition to clinical practice.
  > Existing medical data is not fully exploited by ML primarily because it
sits in data silos and privacy concerns restrict access to
this data.
- **`C4`** [The Promise of Federated Efforts]: Federated learning does not eliminate privacy risk: models themselves can memorise information under certain conditions, so setups may need further protections such as differential privacy or learning from encrypted data.
  > However, it has been shown that the models themselves can, under certain conditions, memorise information [30, 31, 32, 33]. Therefore the FL setup can be further enhanced by privacy protections using mechanisms
such as differential privacy [34, 35] or learning from encrypted data (c.f. Sec. 3).
- **`C5`** [Challenges and Considerations - Data heterogeneity (3.3.2)]: Medical data heterogeneity and non-IID distribution across institutions are a core challenge: strategies such as FedAvg are prone to fail under these conditions, in part defeating collaborative learning.
  > In general however, strategies such as FedAvg [9] are prone to fail under
these conditions [58, 59, 60], in part defeating the very
purpose of collaborative learning strategies.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [HIGH] Algorithm 1 weights sites by training steps instead of data size and leaves its update undefined (`tkt_12dec70d5ccb`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Algorithm 1, presented as federated averaging (FedAvg), tells the server to weight each client's update by the number of local training iterations. Canonical FedAvg weights clients by their number of training examples. Weighting by iterations only matches weighting by examples when every site uses the same number of epochs and the same batch size, a condition the paper never states. The paper also never defines the update term it adds to the global model, so a reader cannot tell whether adding it is a descent step or, if read as a gradient, an ascent step. A site that simply repeats its small dataset for extra epochs would dominate the global model under the printed recipe.

**Evidence Anchors:**
- **Location:** Algorithm 1 caption (`text`)
> Algorithm 1 Example of a FL algorithm [12] in a clientserver architecture with aggregation via FedAvg [39].
- **Location:** Algorithm 1, step 6 (`text`)
> Receive model updates and number of local
> training iterations (∆W (t−1)
> k
> , Nk) from client’s local training with Lk(Xk; W (t−1))
- **Location:** Algorithm 1, step 8 (`text`)
> W (t) ←W (t−1) +
> 1
> P
> k (Nk · ∆W (t−1)
> P
> k
> )
> k Nk
- **Location:** Challenges and Considerations, Data heterogeneity (3.3.2) (`text`)
> strategies such as FedAvg [9] are prone to fail under
- **Location:** Reference [39] (`text`)
> [39] H. B. McMahan, D. Ramage, K. Talwar, and
> L. Zhang, “Learning differentially private recurrent language models,” International Conference on
> Learning Representations (ICLR), 2018.

**Math / Logic Trace:**

Canonical FedAvg in McMahan et al. 2017 (reference [9], the paper's own FedAvg citation in section 3.3.2) sets the new global model to sum_k (n_k / sum_j n_j) * w_k, with n_k the local example count; its local update count is u_k = E_k*n_k/B_k (epochs E, batch size B). Algorithm 1 step 6 receives (DeltaW_k, N_k) with N_k described as the number of local training iterations and step 8 applies W(t) = W(t-1) + (1/sum_k N_k) * sum_k (N_k * DeltaW_k). Iteration weighting therefore equals example weighting only under a common E/B ratio across sites, which is nowhere imposed. Counterexample hard-coded in the verification script: site A has 900 examples, 1 epoch; site B has 100 examples, 10 epochs; batch size 1 for both. Then N_A=900 and N_B=1000, so Algorithm 1 weights B at 1000/1900=0.5263 although B holds 100/1000=0.10 of the examples. For quadratic local losses with optima 0 (A) and 10 (B), the example-weighted optimum is 1.0000 while the Algorithm-1-weighted optimum is 5.2632, a difference of 4.2632. Separately, DeltaW_k is never defined in the paper: with loss 0.5*(w-10)^2 at w=0 the gradient is -10 (adding it gives loss 200.0, ascent) whereas the parameter change to the local optimum is +10 (adding it gives loss 0.0); the printed '+' is only correct for the second meaning. The caption also attributes FedAvg to reference [39], 'Learning differentially private recurrent language models' (2018), instead of reference [9], the 2017 FedAvg paper the paper itself cites for FedAvg in section 3.3.2.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Algorithm 1, presented as federated averaging (FedAvg), tells the server to weight each client's update by the number of local training iterations. Canonical FedAvg weights clients by their number of training examples. Weighting by iterations only matches weighting by examples when every site uses the same number of epochs and the same batch size, a condition the paper never states. The paper also never defines the update term it adds to the global model, so a reader cannot tell whether adding it is a descent step or, if read as a gradient, an ascent step. A site that simply repeats its small dataset for extra epochs would dominate the global model under the printed recipe.
  - **Anchor (Algorithm 1 caption, `text`):**
    > Algorithm 1 Example of a FL algorithm [12] in a clientserver architecture with aggregation via FedAvg [39].
  - **Anchor (Algorithm 1, step 6, `text`):**
    > Receive model updates and number of local
    > training iterations (∆W (t−1)
    > k
    > , Nk) from client’s local training with Lk(Xk; W (t−1))
  - **Anchor (Algorithm 1, step 8, `text`):**
    > W (t) ←W (t−1) +
    > 1
    > P
    > k (Nk · ∆W (t−1)
    > P
    > k
    > )
    > k Nk
  - **Anchor (Challenges and Considerations, Data heterogeneity (3.3.2), `text`):**
    > strategies such as FedAvg [9] are prone to fail under
  - **Anchor (Reference [39], `text`):**
    > [39] H. B. McMahan, D. Ramage, K. Talwar, and
    > L. Zhang, “Learning differentially private recurrent language models,” International Conference on
    > Learning Representations (ICLR), 2018.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Core flaw verified in the paper as printed; no valid defence in the full text. Algorithm 1 is captioned as an FL algorithm [12] with aggregation via FedAvg [39], step 6 receives model updates and the number of local training iterations (DeltaW, Nk), and step 8 weights updates by Nk/sum(Nk). I checked all sections, the Conclusion, footnotes (no Discussion/Limitations/appendix, no tables folder content, no replication files): DeltaW is never defined in this paper and no common epochs-per-round or common batch-size condition across sites is stated. Canonical FedAvg in the paper's own citation [9] (used for FedAvg in section 3.3.2) weights clients by local example counts with a single global E and B. Reproduced the reviewer's standalone counterexample: site A 900 examples/1 epoch, site B 100 examples/10 epochs, batch size 1 gives N_A=900, N_B=1000, Algorithm-1 weights 0.4737/0.5263 versus example weights 0.9000/0.1000; for quadratic local optima 0 and 10 the weighted optima are 5.2632 versus 1.0000, difference 4.2632. Nuance checked externally: the cited source [12] (Li et al.) does define DeltaW as a parameter difference and in its experiments fixes 2 local epochs and batch size 1, but Rieke et al. reproduce neither that definition nor that protocol constraint and label the aggregation FedAvg, citing [39] there while citing [9] for FedAvg elsewhere. As printed for a reader of this paper alone, the recipe is therefore underspecified, is not canonical FedAvg, and a site repeating a small dataset for extra epochs would be up-weighted. The gradient-ascent reading is secondary (in [12] DeltaW is a difference, so '+' fits that meaning); the weighting/underspecification flaw itself is real. No footnote, appendix, table or replication code in the workspace qualifies or fixes Algorithm 1.
  - **Anchor (Algorithm 1 caption, `text`):**
    > Algorithm 1 Example of a FL algorithm [12] in a clientserver architecture with aggregation via FedAvg [39].
  - **Anchor (Algorithm 1, step 6, `text`):**
    > Receive model updates and number of local
    > training iterations (∆W (t−1)
    > k
    > , Nk) from client’s local training with Lk(Xk; W (t−1))
  - **Anchor (Algorithm 1, step 8, `text`):**
    > W (t) ←W (t−1) +
    > 1
    > P
    > k (Nk · ∆W (t−1)
    > P
    > k
    > )
    > k Nk
  - **Anchor (Challenges and Considerations, Data heterogeneity (3.3.2), `text`):**
    > strategies such as FedAvg [9] are prone to fail under
  - **Anchor (Reference [39], `text`):**
    > [39] H. B. McMahan, D. Ramage, K. Talwar, and
    > L. Zhang, “Learning differentially private recurrent language models,” International Conference on
    > Learning Representations (ICLR), 2018.

### [MEDIUM] The two studies cited for beating single-hospital models never trained a single-hospital-only model (`tkt_0dcc8c053d8c`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Introduction states that recent research shows federated learning matches training on co-located data and is superior to models that only see isolated single-institutional data, citing references [12] and [13]. Reference [12] compares federated variants only with data-centralised training, with no isolated single-hospital arm. Reference [13] compares federated learning with centralised data-sharing and with two sequential collaborative methods in which institutions train a shared model in turn, so those baselines ultimately use every institution's data. Federated learning did beat those sequential baselines, but neither cited study demonstrates superiority over a model trained only on one hospital's data, as the sentence claims.

**Evidence Anchors:**
- **Location:** Introduction (`text`)
> Recent research has shown that this approach can achieve a performance that is comparable to
> a scenario where the data was co-located in a data lake
> and superior to the models that only see isolated singleinstitutional data [12, 13].
- **Location:** Reference [12] (`text`)
> [12] W. Li, F. Milletar`ı, D. Xu, N. Rieke, J. Hancox,
> W. Zhu, M. Baust, Y. Cheng, S. Ourselin, M. J. Cardoso et al., “Privacy-preserving federated brain tumour segmentation,” in International Workshop on
- **Location:** Reference [13] (`text`)
> [13] M. J. Sheller, G. A. Reina, B. Edwards, J. Martin, and S. Bakas, “Multi-institutional deep learning
> modeling without sharing patient data: A feasibility study on brain tumor segmentation,” in International MICCAI Brainlesion Workshop.

**Math / Logic Trace:**

The sentence has two clauses: (i) comparable to co-located/centralised training and (ii) superior to models that only see isolated single-institutional data. Clause (i) is consistent with reference [13]: federated Dice 0.852 versus data-sharing Dice 0.862, difference 0.010, and with reference [12]'s federated-versus-centralised comparison. Clause (ii) is not tested in either source. Reference [12] (Li et al. 2019) reports arms of data-centralised training and federated variants only (its Figure 2 and Results text state the federated systems are compared with data-centralised training); there is no arm trained on a single client's data alone. Reference [13] (Sheller et al. 2018) defines its non-federated collaborative baselines as institutional incremental learning, where each institution trains the shared model in turn/in succession, and cyclic IIL, which repeats that process: federated Dice 0.852 versus IIL 0.803 (difference 0.049) and CIIL 0.82 (difference 0.032) in its Table 2. A model passed institution to institution, or cycled repeatedly, does not 'only see isolated single-institutional data'; it sequentially sees all institutions, with forgetting as the failure mode. Hence superiority over sequential training is shown, but the isolated-single-institution comparator named in the Introduction is absent from both cited studies, so clause (ii) overstates the cited evidence.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Introduction states that recent research shows federated learning matches training on co-located data and is superior to models that only see isolated single-institutional data, citing references [12] and [13]. Reference [12] compares federated variants only with data-centralised training, with no isolated single-hospital arm. Reference [13] compares federated learning with centralised data-sharing and with two sequential collaborative methods in which institutions train a shared model in turn, so those baselines ultimately use every institution's data. Federated learning did beat those sequential baselines, but neither cited study demonstrates superiority over a model trained only on one hospital's data, as the sentence claims.
  - **Anchor (Introduction, `text`):**
    > Recent research has shown that this approach can achieve a performance that is comparable to
    > a scenario where the data was co-located in a data lake
    > and superior to the models that only see isolated singleinstitutional data [12, 13].
  - **Anchor (Reference [12], `text`):**
    > [12] W. Li, F. Milletar`ı, D. Xu, N. Rieke, J. Hancox,
    > W. Zhu, M. Baust, Y. Cheng, S. Ourselin, M. J. Cardoso et al., “Privacy-preserving federated brain tumour segmentation,” in International Workshop on
  - **Anchor (Reference [13], `text`):**
    > [13] M. J. Sheller, G. A. Reina, B. Edwards, J. Martin, and S. Bakas, “Multi-institutional deep learning
    > modeling without sharing patient data: A feasibility study on brain tumor segmentation,” in International MICCAI Brainlesion Workshop.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified flaw; no defence in the full paper. The Introduction sentence claims federated learning is comparable to co-located data and 'superior to the models that only see isolated singleinstitutional data [12, 13]'. I checked the whole text, Conclusion and footnotes (no Discussion/Limitations/appendix qualifying this sentence, no tables, no replication files) and independently checked both cited sources. Sheller et al. [13], Table 2 (real BraTS distribution): data-sharing Dice 0.862, federated 0.852 (difference 0.010, so the 'comparable to co-located' clause is supported), CIIL 0.82 (federated minus CIIL 0.032) and IIL 0.803 (difference 0.049). In that study IIL trains a shared model in succession at each institution and CIIL repeats IIL in cycles, so both baselines sequentially use all institutions' data; they are not models that only see isolated single-institution data. Li et al. [12], Figure 2 and Results text, compare federated variants only with data-centralised training. Neither study includes a training arm that only sees one isolated institution's data. Federated learning beating the sequential IIL/CIIL baselines is shown, but the isolated-single-institution comparator named in the Introduction is absent from both citations, so that clause overstates the cited evidence. Differences above were reproduced with the reviewer's standalone script.
  - **Anchor (Introduction, `text`):**
    > Recent research has shown that this approach can achieve a performance that is comparable to
    > a scenario where the data was co-located in a data lake
    > and superior to the models that only see isolated singleinstitutional data [12, 13].
  - **Anchor (Reference [12], `text`):**
    > [12] W. Li, F. Milletar`ı, D. Xu, N. Rieke, J. Hancox,
    > W. Zhu, M. Baust, Y. Cheng, S. Ourselin, M. J. Cardoso et al., “Privacy-preserving federated brain tumour segmentation,” in International Workshop on
  - **Anchor (Reference [13], `text`):**
    > [13] M. J. Sheller, G. A. Reina, B. Edwards, J. Martin, and S. Bakas, “Multi-institutional deep learning
    > modeling without sharing patient data: A feasibility study on brain tumor segmentation,” in International MICCAI Brainlesion Workshop.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
