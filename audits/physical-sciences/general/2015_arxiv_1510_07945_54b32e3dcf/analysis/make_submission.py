import json, subprocess, sys
from pathlib import Path

def run(script):
    r = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr)
    return r.stdout.strip()

script1 = """# Hardcoded variant names from the Evaluation on OTB passage in the paper.
# MDNet has bounding-box regression (BB) and hard negative mining (HM).
# MDNet--BB has no BB but retains HM; MDNet--BB--HM has neither.
variants = {
    'MDNet': (1, 1),
    'MDNet--BB': (0, 1),
    'MDNet--BB--HM': (0, 0),
}
all_cells = [(bb, hm) for bb in (0, 1) for hm in (0, 1)]
present = set(variants.values())
missing = [c for c in all_cells if c not in present]
print('present (BB,HM) cells:', sorted(present))
print('missing (BB,HM) cells:', missing)
print('HM effect with BB on requires cell (1,0) present:', (1, 0) in present)
print('HM effect with BB off requires (0,1) and (0,0) present:', (0, 1) in present and (0, 0) in present)
print('BB effect with HM on requires (1,1) and (0,1) present:', (1, 1) in present and (0, 1) in present)
"""

script2 = """# SDNet is described in the paper only by its pretraining branch structure.
# Fields below encode what that description states versus does not state.
sdnet_as_described = {
    'single_branch_pretraining': True,
    'data_from_multiple_sequences': True,
    'online_bounding_box_regression_stated': False,
    'online_hard_negative_mining_stated': False,
    'pretraining_iteration_budget_for_SDNet_stated': False,
    'matching_training_samples_for_SDNet_stated': False,
}
stated = [k for k, v in sdnet_as_described.items() if v]
not_stated = [k for k, v in sdnet_as_described.items() if not v]
print('stated for SDNet:', stated)
print('not stated for SDNet:', not_stated)
print('number of control details not stated:', len(not_stated))
"""

script3 = """# Stochastic elements explicitly described in the paper:
# candidate windows are randomly sampled, and the new last layer is randomly initialized.
stochastic_steps = [
    '256 candidate windows drawn from a Gaussian around the previous state each frame',
    'new classification layer randomly initialized for a test sequence',
]
# Audit of the reported ablation: one OPE run per variant, with no repeat runs,
# seed, dispersion estimate, or per-sequence ablation outcomes reported.
runs_per_variant = 1
variants = 4
repeat_runs_beyond_first = runs_per_variant - 1
df_for_run_variance_per_variant = runs_per_variant - 1
print('explicit stochastic steps described:', len(stochastic_steps))
for s in stochastic_steps:
    print('-', s)
print('runs per variant reported:', runs_per_variant)
print('repeat runs beyond the first per variant:', repeat_runs_beyond_first)
print('degrees of freedom for run-to-run variance per variant:', df_for_run_variance_per_variant)
print('variants compared:', variants)
"""

tickets = [
    {
        "violation_type": "identification_flaw",
        "severity": "high",
        "title": "Hard-negative-mining effect is not tested in the full tracker",
        "summary": "The full tracker uses both box tightening (bounding-box regression) and choosing the background examples it finds most confusing (hard negative mining). The tested versions are the full tracker, a version with box tightening removed, and a version with both removed. There is no version with box tightening kept and hard-example choice removed, so the paper does not show that hard-example choice helps in the full tracker, only that it helps after box tightening has been removed. The two parts could interact, so one result need not carry over to the other setting.",
        "headline": "The test for hard-example selection was done only after another part was removed, not in the full tracker",
        "impact_tier": "major",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "anchors": [
            {
                "exact_quote": "We also investigate two additional versions of our tracking algorithm---MDNet without bounding box regression (MDNet--BB) and MDNet without bounding box regression and hard negative mining (MDNet--BB--HM).",
                "location": "Evaluation on OTB, internal comparisons paragraph",
                "source_kind": "text",
                "file_path": "parsed/paper.md"
            },
            {
                "exact_quote": "The hard negative examples are identified by testing $M^- (\\gg M_h^-)$ negative samples and selecting the ones with top $M_h^-$ positive scores.",
                "location": "Online Tracking using MDNet, Hard Minibatch Mining",
                "source_kind": "text",
                "file_path": "parsed/paper.md"
            },
            {
                "exact_quote": "The performances of all the variations are not as good as our full algorithm (MDNet) and each component in our tracking algorithm is helpful to improve performance.",
                "location": "Evaluation on OTB, internal comparisons paragraph",
                "source_kind": "text",
                "file_path": "parsed/paper.md"
            }
        ],
        "math_or_logic_trace": "Code the two online components as BB in {0,1} and HM in {0,1}. The named variants give cells (BB,HM) = (1,1) for MDNet, (0,1) for MDNet--BB, and (0,0) for MDNet--BB--HM. Cell (1,0), bounding-box regression on with hard negative mining off, is absent. Hence the BB effect with HM on, (1,1)-(0,1), and the HM effect with BB off, (0,1)-(0,0), are estimable, but the HM effect in the full tracker, (1,1)-(1,0), is not. Unless a no-interaction assumption is stated and justified, the HM contribution to the full algorithm cannot be inferred from the BB-off contrast alone.",
        "verification_script": script1,
        "verification_stdout": run(script1),
        "related_flag_ids": []
    },
    {
        "violation_type": "identification_flaw",
        "severity": "medium",
        "title": "SDNet comparison does not document that other tracker components were held fixed",
        "summary": "The comparison meant to show the benefit of learning separately from many training videos is described only as a one-branch network trained on data from many videos. The paper does not say whether that version kept the same box-tightening and hard-example steps, how long it was trained, or whether it used the same training examples. Without those details, a reader cannot tell from the paper that only the many-video learning method changed.",
        "headline": "The single-branch comparison does not say whether the rest of the tracker stayed the same",
        "impact_tier": "minor",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "anchors": [
            {
                "exact_quote": "The effectiveness of our multi-domain pretraining technique is tested by comparison with the single-domain learning method (SDNet), where the network is trained with a single branch using the data from multiple sequences.",
                "location": "Evaluation on OTB, internal comparisons paragraph",
                "source_kind": "text",
                "file_path": "parsed/paper.md"
            },
            {
                "exact_quote": "For multi-domain learning with $K$ training sequences, we train the network for $100K$ iterations with learning rates 0.0001 for convolutional layers",
                "location": "Implementation Details, Network learning paragraph",
                "source_kind": "text",
                "file_path": "parsed/paper.md"
            },
            {
                "exact_quote": "The performances of all the variations are not as good as our full algorithm (MDNet) and each component in our tracking algorithm is helpful to improve performance.",
                "location": "Evaluation on OTB, internal comparisons paragraph",
                "source_kind": "text",
                "file_path": "parsed/paper.md"
            }
        ],
        "math_or_logic_trace": "The SDNet definition specifies only the pretraining branch structure (one branch, data from multiple sequences). It does not state (1) whether SDNet retained bounding-box regression at test time, (2) whether SDNet retained hard negative mining at test time, (3) the pretraining iteration budget used for SDNet, or (4) whether training samples were matched to MDNet. The only stated budget rule is tied to multi-domain learning with K training sequences. As reported, therefore, the MDNet-SDNet gap is not documented to isolate multi-domain pretraining alone; the other settings may well have been held fixed, but the paper does not say so.",
        "verification_script": script2,
        "verification_stdout": run(script2),
        "related_flag_ids": []
    },
    {
        "violation_type": "other",
        "severity": "medium",
        "title": "Ablation ordering is reported from single stochastic runs with no uncertainty information",
        "summary": "Each version was run once, shown only as two plots on the 100-video test set. Yet the tracker draws its candidate boxes at random in every frame and starts the new final layer from random values for each video. With no repeat runs, stated random seed, per-video results, or measure of spread, a reader cannot tell whether the gaps between versions are larger than ordinary run-to-run wobble.",
        "headline": "The part-by-part results come from single runs of a random tracker, with no repeat runs or spread reported",
        "impact_tier": "major",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "anchors": [
            {
                "exact_quote": "Online tracking is performed by evaluating the candidate windows randomly sampled around the previous target state.",
                "location": "Abstract",
                "source_kind": "text",
                "file_path": "parsed/paper.md"
            },
            {
                "exact_quote": "\\State Randomly initialize the last layer $\\mathbf{w}_6$.",
                "location": "Implementation Details, Algorithm 1: Online tracking algorithm",
                "source_kind": "text",
                "file_path": "parsed/paper.md"
            },
            {
                "exact_quote": "To generate target candidates in each frame, we draw $N (=256)$ samples",
                "location": "Implementation Details, Target candidate generation paragraph",
                "source_kind": "text",
                "file_path": "parsed/paper.md"
            },
            {
                "exact_quote": "\\caption{Precision and success plots on OTB100 for the internal comparisons. }",
                "location": "Evaluation on OTB, internal-comparison figure caption",
                "source_kind": "text",
                "file_path": "parsed/paper.md"
            },
            {
                "exact_quote": "The performances of all the variations are not as good as our full algorithm (MDNet) and each component in our tracking algorithm is helpful to improve performance.",
                "location": "Evaluation on OTB, internal comparisons paragraph",
                "source_kind": "text",
                "file_path": "parsed/paper.md"
            }
        ],
        "math_or_logic_trace": "The tracker has explicit stochastic steps: 256 Gaussian candidate draws per frame and a randomly initialized new classification layer per test sequence, in addition to drawn training samples. The ablation evidence is a single one-pass run per variant shown as precision and success curves on OTB100, with no repeat runs, seed, dispersion estimate, or per-sequence ablation outcomes reported. With runs_per_variant = 1, repeat_runs_beyond_first = 0 and degrees of freedom for run-to-run variance per variant = 0, so run-to-run spread cannot be estimated from what is reported and the curve ordering cannot be separated from stochastic run variation on the basis of the paper alone.",
        "verification_script": script3,
        "verification_stdout": run(script3),
        "related_flag_ids": []
    }
]

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Enumerated the ablation variants named in Evaluation on OTB (MDNet, SDNet, MDNet without bounding box regression, and MDNet without bounding box regression and hard negative mining) as a bounding-box-regression by hard-negative-mining factorial design and checked which cells exist; found cell (regression on, hard mining off) absent.",
        "Checked the SDNet definition and searched the Implementation Details and Online Tracking sections for statements of SDNet test-time bounding-box regression, hard negative mining, pretraining iteration budget, and matched training samples; none are stated for SDNet.",
        "Searched the full text for repeat runs, random seeds, dispersion/error reporting, and per-sequence ablation values for the stochastic tracker (Gaussian candidate draws and randomly initialized last layer); none are reported for the internal comparisons, which are shown only as OTB100 precision and success curves.",
        "Cross-checked Implementation Details arithmetic for consistency and found no contradiction in the reported counts used elsewhere (256 candidates per frame, minibatch of 32 positives and 96 hard negatives from 1024 negatives, short-term 20 and long-term 100 frame memories, 500 positives and 5000 negatives at the first frame, 30 initial training iterations and 10 online-update iterations).",
        "Reviewed forensics.json (0 flags) and claims.json for claim C3; no deterministic flag covers the ablation design or reporting gaps above, and no replication files are present to resolve them."
    ]
}

out = Path(__file__).with_name("pkt_5edced918a3f_submission.json")
out.write_text(json.dumps(submission, indent=2) + "\n")
print("wrote", out)
for t in tickets:
    print(t["title"], "=>", t["verification_stdout"].replace(chr(10), " | ")[:200])
