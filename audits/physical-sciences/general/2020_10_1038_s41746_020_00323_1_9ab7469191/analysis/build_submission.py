import json, subprocess, sys, pathlib

root = pathlib.Path("/tmp/apr-swarm-work/paper_cc2a895664f7/data/papers/10_1038_s41746_020_00323_1_9ab7469191")
paper_lines = (root / "parsed/paper.md").read_text(encoding="utf-8").splitlines()

def join_lines(a, b):
    # 1-based inclusive
    return "\n".join(paper_lines[a-1:b])

def run_script(src):
    p = subprocess.run([sys.executable, "-c", src], capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(p.stderr)
    return p.stdout

script1 = r'''# Standalone check for Algorithm 1 in Rieke et al., "The future of digital health with federated learning".
# Canonical FedAvg (McMahan et al. 2017, cited as reference [9] in the paper for FedAvg)
# aggregates client models weighted by n_k, the number of local examples:
# w_next = sum_k (n_k / sum_j n_j) * w_k.
# Algorithm 1, steps 6-8, instead weights the update DeltaW_k by N_k, defined there as the
# number of local training iterations. McMahan gives local updates per round as
# u_k = E_k * n_k / B_k, where E_k is local epochs and B_k is local minibatch size.
# Counterexample: quadratic local losses 0.5*(w-a_k)^2 with optima a_A=0 and a_B=10.
n = {"A": 900, "B": 100}
E = {"A": 1, "B": 10}
Bsz = {"A": 1, "B": 1}
N_iter = {k: E[k] * n[k] // Bsz[k] for k in n}
a = {"A": 0.0, "B": 10.0}
total_n = sum(n.values())
total_N = sum(N_iter.values())
w_canonical = {k: n[k] / total_n for k in n}
w_paper = {k: N_iter[k] / total_N for k in n}
opt_canonical = sum(w_canonical[k] * a[k] for k in n)
opt_paper = sum(w_paper[k] * a[k] for k in n)
print(f"local examples n_k: A={n['A']}, B={n['B']}")
print(f"epochs E_k: A={E['A']}, B={E['B']}; batch size B_k: A={Bsz['A']}, B={Bsz['B']}")
print(f"local iterations N_k=E_k*n_k/B_k: A={N_iter['A']}, B={N_iter['B']}")
print(f"canonical weights n_k/sum(n): A={w_canonical['A']:.4f}, B={w_canonical['B']:.4f}")
print(f"Algorithm 1 weights N_k/sum(N): A={w_paper['A']:.4f}, B={w_paper['B']:.4f}")
print(f"weighted optimum with canonical weights: {opt_canonical:.4f}")
print(f"weighted optimum with Algorithm 1 weights: {opt_paper:.4f}")
print(f"absolute difference: {abs(opt_paper - opt_canonical):.4f}")
# The paper never defines DeltaW_k. For loss 0.5*(w-10)^2 at w=0, gradient=-10,
# while the parameter change to the local optimum is +10.
w0 = 0.0
target = 10.0
loss0 = 0.5 * (w0 - target) ** 2
grad = w0 - target
loss_if_grad = 0.5 * ((w0 + grad) - target) ** 2
loss_if_diff = 0.5 * ((w0 + (target - w0)) - target) ** 2
print(f"DeltaW ambiguity at W=0, target=10: loss before={loss0:.1f}")
print(f"if DeltaW means gradient ({grad:.1f}): W_new={w0 + grad:.1f}, loss={loss_if_grad:.1f}")
print(f"if DeltaW means parameter change ({target - w0:.1f}): W_new={w0 + (target - w0):.1f}, loss={loss_if_diff:.1f}")
print("Conclusion: iteration weights equal example weights only if epochs/batch size are common to all sites, a condition Algorithm 1 does not state; and the sign of its update depends on an undefined DeltaW_k.")
'''

script2 = r'''# Standalone check of the Introduction sentence citing references [12] and [13]:
# federated learning is comparable to training on co-located data and superior to
# models that only see isolated single-institutional data.
# Dice values below are hard-coded from Sheller et al. 2018, reference [13], Table 2
# (real BraTS distribution): data-sharing 0.862, federated learning 0.852,
# cyclic institutional incremental learning (CIIL) 0.82, institutional incremental
# learning (IIL) 0.803. In that study IIL trains a shared model in turn at each
# institution in succession and CIIL repeats IIL in cycles, so both sequentially
# use data from all institutions. Li et al. 2019, reference [12], Figure 2 and text
# compare data-centralised training with federated variants only.
dice_federated = 0.852
dice_centralised = 0.862
dice_IIL = 0.803
dice_CIIL = 0.82
print(f"Sheller et al. [13]: federated Dice={dice_federated:.3f}, centralised Dice={dice_centralised:.3f}")
print(f"centralised minus federated = {dice_centralised - dice_federated:.3f}")
print(f"federated minus IIL = {dice_federated - dice_IIL:.3f}")
print(f"federated minus CIIL = {dice_federated - dice_CIIL:.3f}")
arms_12 = ["data-centralised training", "federated variants"]
arms_13 = ["data-sharing (centralised)", "federated learning", "IIL (institutions in succession)", "CIIL (repeated IIL cycles)"]
print(f"Li et al. [12] experimental arms: {arms_12}")
print(f"Sheller et al. [13] experimental arms: {arms_13}")
print("arms that train only on one isolated institution: [] in [12], [] in [13]")
print("Conclusion: the cited studies compare federated with centralised and with sequential collaborative training; neither includes the isolated single-institution-only comparator named in the Introduction sentence.")
'''

out1 = run_script(script1)
out2 = run_script(script2)
print("SCRIPT1 STDOUT:\n" + out1)
print("SCRIPT2 STDOUT:\n" + out2)

# Exact anchors pulled line-by-line from the paper text (1-based lines in that text).
c1_quote = "Recent research has shown that this approach can achieve a performance that is comparable to\n" + join_lines(85, 86)
# join_lines(84,86) starts with prefix; build precisely:
c1_quote = join_lines(84, 86)
prefix = "all institutions. "
assert c1_quote.startswith(prefix)
c1_quote = c1_quote[len(prefix):]

ticket1 = {
    "violation_type": "math_derivation_error",
    "severity": "high",
    "title": "Algorithm 1 weights sites by training steps instead of data size and leaves its update undefined",
    "headline": "The example recipe weights each hospital by how many training steps it ran, not by how much patient data it holds, and never defines its update term.",
    "impact_tier": "major",
    "claim_ids": [],
    "direction": "weakens",
    "summary": "Algorithm 1, presented as federated averaging (FedAvg), tells the server to weight each client's update by the number of local training iterations. Canonical FedAvg weights clients by their number of training examples. Weighting by iterations only matches weighting by examples when every site uses the same number of epochs and the same batch size, a condition the paper never states. The paper also never defines the update term it adds to the global model, so a reader cannot tell whether adding it is a descent step or, if read as a gradient, an ascent step. A site that simply repeats its small dataset for extra epochs would dominate the global model under the printed recipe.",
    "anchors": [
        {"exact_quote": join_lines(397, 397), "location": "Algorithm 1 caption", "source_kind": "text"},
        {"exact_quote": join_lines(410, 413), "location": "Algorithm 1, step 6", "source_kind": "text"},
        {"exact_quote": join_lines(417, 424), "location": "Algorithm 1, step 8", "source_kind": "text"},
        {"exact_quote": "strategies such as FedAvg [9] are prone to fail under", "location": "Challenges and Considerations, Data heterogeneity (3.3.2)", "source_kind": "text"},
        {"exact_quote": join_lines(825, 827), "location": "Reference [39]", "source_kind": "text"},
    ],
    "math_or_logic_trace": "Canonical FedAvg in McMahan et al. 2017 (reference [9], the paper's own FedAvg citation in section 3.3.2) sets the new global model to sum_k (n_k / sum_j n_j) * w_k, with n_k the local example count; its local update count is u_k = E_k*n_k/B_k (epochs E, batch size B). Algorithm 1 step 6 receives (DeltaW_k, N_k) with N_k described as the number of local training iterations and step 8 applies W(t) = W(t-1) + (1/sum_k N_k) * sum_k (N_k * DeltaW_k). Iteration weighting therefore equals example weighting only under a common E/B ratio across sites, which is nowhere imposed. Counterexample hard-coded in the verification script: site A has 900 examples, 1 epoch; site B has 100 examples, 10 epochs; batch size 1 for both. Then N_A=900 and N_B=1000, so Algorithm 1 weights B at 1000/1900=0.5263 although B holds 100/1000=0.10 of the examples. For quadratic local losses with optima 0 (A) and 10 (B), the example-weighted optimum is 1.0000 while the Algorithm-1-weighted optimum is 5.2632, a difference of 4.2632. Separately, DeltaW_k is never defined in the paper: with loss 0.5*(w-10)^2 at w=0 the gradient is -10 (adding it gives loss 200.0, ascent) whereas the parameter change to the local optimum is +10 (adding it gives loss 0.0); the printed '+' is only correct for the second meaning. The caption also attributes FedAvg to reference [39], 'Learning differentially private recurrent language models' (2018), instead of reference [9], the 2017 FedAvg paper the paper itself cites for FedAvg in section 3.3.2.",
    "verification_script": script1,
    "verification_stdout": out1,
    "related_flag_ids": [],
}

ticket2 = {
    "violation_type": "citation_misrepresentation",
    "severity": "medium",
    "title": "The two studies cited for beating single-hospital models never trained a single-hospital-only model",
    "headline": "Neither study cited for the claim that federated models beat models trained at one isolated hospital actually ran that single-hospital comparison.",
    "impact_tier": "major",
    "claim_ids": ["C1"],
    "direction": "weakens",
    "summary": "The Introduction states that recent research shows federated learning matches training on co-located data and is superior to models that only see isolated single-institutional data, citing references [12] and [13]. Reference [12] compares federated variants only with data-centralised training, with no isolated single-hospital arm. Reference [13] compares federated learning with centralised data-sharing and with two sequential collaborative methods in which institutions train a shared model in turn, so those baselines ultimately use every institution's data. Federated learning did beat those sequential baselines, but neither cited study demonstrates superiority over a model trained only on one hospital's data, as the sentence claims.",
    "anchors": [
        {"exact_quote": c1_quote, "location": "Introduction", "source_kind": "text"},
        {"exact_quote": join_lines(687, 688), "location": "Reference [12]", "source_kind": "text"},
        {"exact_quote": join_lines(692, 693), "location": "Reference [13]", "source_kind": "text"},
    ],
    "math_or_logic_trace": "The sentence has two clauses: (i) comparable to co-located/centralised training and (ii) superior to models that only see isolated single-institutional data. Clause (i) is consistent with reference [13]: federated Dice 0.852 versus data-sharing Dice 0.862, difference 0.010, and with reference [12]'s federated-versus-centralised comparison. Clause (ii) is not tested in either source. Reference [12] (Li et al. 2019) reports arms of data-centralised training and federated variants only (its Figure 2 and Results text state the federated systems are compared with data-centralised training); there is no arm trained on a single client's data alone. Reference [13] (Sheller et al. 2018) defines its non-federated collaborative baselines as institutional incremental learning, where each institution trains the shared model in turn/in succession, and cyclic IIL, which repeats that process: federated Dice 0.852 versus IIL 0.803 (difference 0.049) and CIIL 0.82 (difference 0.032) in its Table 2. A model passed institution to institution, or cycled repeatedly, does not 'only see isolated single-institutional data'; it sequentially sees all institutions, with forgetting as the failure mode. Hence superiority over sequential training is shown, but the isolated-single-institution comparator named in the Introduction is absent from both cited studies, so clause (ii) overstates the cited evidence.",
    "verification_script": script2,
    "verification_stdout": out2,
    "related_flag_ids": [],
}

submission = {
    "new_tickets": [ticket1, ticket2],
    "checks_performed": [
        "Read the full text of the paper, its claims summary, and the deterministic forensics output, which reported no flags and no quantitative tables",
        "Searched the full text for reported effect sizes, confidence intervals, p-values, percentages and sample sizes: the paper reports no new experiment, so there were no statistics, tables or replication files to recompute",
        "Checked Equation (1) and Algorithm 1 directly in the typeset pages and reconstructed their formulas, confirming Equation (1) is a correctly stated weighted sum of local losses",
        "Compared Algorithm 1 step by step with the canonical federated averaging definition in reference [9] and with the server aggregation in reference [12], and ran a hard-coded two-site numerical counterexample for the weighting and the undefined update term",
        "Checked the Introduction performance sentence against both cited sources in full: extracted the experimental arms of reference [12] and reference [13] and the Dice scores in reference [13] Table 2 (centralised 0.862, federated 0.852, IIL 0.803, CIIL 0.82)",
        "Spot-checked the other load-bearing citations (privacy and memorisation, non-IID failure, distributed-training speed claims) and the reference list entries for references [9], [12], [13] and [39] for internal consistency",
        "Inspected Figures 1 and 2 and their captions for mismatches between the diagrams and the described client-server, peer-to-peer and hybrid architectures",
        "Checked author affiliations against the competing-interests disclosure and the acknowledgement funding list for internal inconsistencies",
    ],
}

out_path = root / "analysis/pkt_f6ef0f117bb6_submission.json"
out_path.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print("WROTE", out_path)
