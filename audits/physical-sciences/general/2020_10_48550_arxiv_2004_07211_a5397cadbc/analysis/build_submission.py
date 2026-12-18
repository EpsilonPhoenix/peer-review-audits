import json, subprocess, pathlib

root = pathlib.Path("/tmp/apr-swarm-work/paper_11f7df9bb229/data/papers/10_48550_arxiv_2004_07211_a5397cadbc")
analysis = root / "analysis"

def script_and_stdout(name):
    p = analysis / name
    code = p.read_text(encoding="utf-8")
    out = subprocess.run(["python3", str(p)], capture_output=True, text=True, check=True).stdout.strip()
    return code, out

s1, o1 = script_and_stdout("check_group_formula.py")
s2, o2 = script_and_stdout("check_bs_mbs.py")
s3, o3 = script_and_stdout("check_table3_1000.py")
s4, o4 = script_and_stdout("check_mer_nb.py")

def anchor(quote, location, kind="text"):
    return {"exact_quote": quote, "location": location, "source_kind": kind}

tickets = [
    {
        "violation_type": "math_derivation_error",
        "severity": "high",
        "title": "MNIST-360 stream recipe reuses some training examples and skips most of them",
        "headline": "The recipe for making the MNIST-360 stream reuses some examples and skips most of them",
        "impact_tier": "major",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "summary": (
            "Appendix B says each digit's training images are split evenly into six groups and that "
            "each image is shown once during training. But the formula it gives for choosing a group "
            "in each round, with three rounds, picks groups 0, 1 and 1 for the first digit in a pair "
            "and groups 1, 2 and 2 for the second digit when integer division is applied. Group 0 "
            "does not exist because the groups are numbered 1 to 6, groups 3 to 6 are never picked, "
            "and groups 1 and 2 are picked again and again. So the written recipe contradicts the "
            "single-showing promise and the split-into-six design: a reader following it would skip "
            "most training images and repeat others, and the stream used for Table 3 cannot be "
            "rebuilt from the description as printed."
        ),
        "anchors": [
            anchor("once during the overall training; ii) two digits of the same class are never observed under the same",
                   "Section 4.3, guarantee that each example is shown once"),
            anchor("As every MNIST digit d appears in 2 · R pseudo-tasks, we randomly split its example images evenly",
                   "Appendix B.1, split of each digit's images into groups"),
            anchor("i where i ∈{1, . . . , 2 · R}. The set of exemplars that are shown in Ψ(d1,d2)",
                   "Appendix B.1, group numbering i = 1 to 2R"),
            anchor("[r/2]+1, where [r/2] is an integer division.",
                   "Appendix B.1, group-choice formula for a round"),
            anchor("experiments) at changing rotations. This means that MNIST-360 consists of 9 · R pseudo-tasks,",
                   "Appendix B.1, three rounds (R = 3)"),
        ],
        "math_or_logic_trace": (
            "R=3 and r=1,2,3. Integer division [r/2] gives 0,1,1. First-digit group indices are therefore "
            "[0,1,1]; second-digit indices are [r/2]+1 = [1,2,2]. One digit appears in six rounds/pairings "
            "(three as first digit, three as second), giving indices [0,1,1,1,2,2]. Valid groups are 1..6, "
            "so index 0 is undefined, groups 3,4,5,6 are unused, group 1 is used three times and group 2 "
            "twice. This contradicts the evenly split into six groups and the guarantee that each example "
            "is shown once."
        ),
        "verification_script": s1,
        "verification_stdout": o1,
        "related_flag_ids": [],
    },
    {
        "violation_type": "identification_flaw",
        "severity": "high",
        "title": "MNIST-360 competitors use very different batch sizes, so training amounts are not matched",
        "headline": "Rivals were trained with very different batch sizes, so the comparison mixes methods with training schedules",
        "impact_tier": "major",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "summary": (
            "For the other benchmarks the paper deliberately fixes batch and buffer-batch sizes to avoid "
            "different methods taking different numbers of training steps. For MNIST-360 it instead tunes "
            "those sizes separately for every method and buffer size (Table 9). At buffer 200, for example, "
            "ER uses a batch size of 1 while DER uses 16, so on the same single-pass stream ER takes about "
            "16 times as many training steps; at buffer 1000, DER++ draws 128 buffer examples per step "
            "while ER draws 16. Appendix B also states that the stream batch size is 16 in the experiments, "
            "yet 8 of the 15 method-and-buffer settings in Table 9 use a different stream batch size. "
            "Table 3 therefore mixes the effect of the learning method with the effect of very different "
            "training schedules and amounts of replay, so it cannot by itself isolate why DER and DER++ score higher."
        ),
        "anchors": [
            anchor("space, thus avoiding the flaw of a variable number of update steps for different methods.",
                   "Section 4.1, rationale for fixing batch sizes elsewhere"),
            anchor("Conversely, batch size and minibatch size belong to the hyperparameter search space for experiments",
                   "Appendix G.1, batch sizes tuned for MNIST-360"),
            anchor("on the novel MNIST-360 dataset. It must be noted that MER does not depend on batch size, as it",
                   "Appendix G.1, MNIST-360 exception"),
            anchor("Given batch size B (B = 16 in our experiments),",
                   "Appendix B.1, stated stream batch size"),
            anchor("lr: 0.2 bs: 1 mbs: 16", "Table 9, MNIST-360 selected settings for ER at buffers 200 and 500", "table"),
            anchor("lr: 0.1 bs: 16 mbs: 128", "Table 9, MNIST-360 selected settings for A-GEM-R", "table"),
            anchor("lr: 0.1 bs: 8", "Table 9, MNIST-360 selected setting for DER at buffer 1000", "table"),
        ],
        "math_or_logic_trace": (
            "For a fixed one-pass stream of N examples, training steps are about N/bs and buffer draws are "
            "steps x mbs. Hardcoding Table 9 settings (ER 200/500: bs=1,mbs=16; DER 200: bs=16,mbs=64; "
            "DER 500: bs=16,mbs=16; ER 1000: bs=4,mbs=16; DER 1000: bs=8,mbs=16; DER++ 1000: bs=16,mbs=128) "
            "with N=16000 gives ER 16000 steps vs DER 1000 steps at buffers 200/500 (16x ratio), and at "
            "buffer 1000 ER 4000 steps/64000 buffer draws vs DER++ 1000 steps/128000 buffer draws. "
            "8 of 15 settings have bs != 16, contradicting Appendix B's B=16 statement and the matched-steps "
            "rationale used elsewhere."
        ),
        "verification_script": s2,
        "verification_stdout": o2,
        "related_flag_ids": [],
    },
    {
        "violation_type": "non_significant_spin",
        "severity": "medium",
        "title": "At buffer 1000 on MNIST-360, DER and DER++ are effectively tied with ER",
        "headline": "At the largest buffer size, the new methods are effectively tied with ER",
        "impact_tier": "minor",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "summary": (
            "Table 3 reports, at the largest buffer size of 1000, DER at 75.97 plus or minus 2.08 and "
            "DER++ at 76.03 plus or minus 1.61, against ER at 75.18 plus or minus 1.50. The gaps are only "
            "0.79 and 0.85 points, well inside the reported spreads, and the three ranges overlap almost "
            "completely. Treating the reported spreads as standard deviations over ten runs (the run count "
            "stated for the main results; Table 3 itself does not state its run count) gives Welch p-values "
            "of about 0.34 and 0.24, and the result is also not significant with three runs. The text's "
            "unqualified statement that DER and DER++ outperform other approaches is therefore overstated "
            "at buffer 1000, even though the gaps at buffers 200 and 500 (about 4 to 6 points) are much clearer."
        ),
        "anchors": [
            anchor("outperform other approaches in such a challenging scenario, supporting the effectiveness of the",
                   "Section 4.3, interpretation of Table 3"),
            anchor("75.18±1.50", "Table 3, buffer 1000, ER", "table"),
            anchor("75.97±2.08", "Table 3, buffer 1000, DER", "table"),
            anchor("76.03±1.61", "Table 3, buffer 1000, DER++", "table"),
            anchor("Results are averaged across ten runs, each one involving a different initialization.",
                   "Section 4.2, ten-run protocol for the main results"),
        ],
        "math_or_logic_trace": (
            "Buffer-1000 differences: DER-ER = 75.97-75.18 = 0.79; DER++-ER = 76.03-75.18 = 0.85. "
            "Mean-plus-minus-spread intervals are ER [73.68,76.68], DER [73.89,78.05], DER++ [74.42,77.64]. "
            "Welch tests with n=10 give SE=0.811, t=0.97, p=0.344 for DER vs ER and SE=0.696, t=1.22, "
            "p=0.238 for DER++ vs ER; with n=3, p=0.625 and p=0.540. By contrast at buffers 200/500 the "
            "same calculation gives p<0.001, so the weakness is localised to buffer 1000."
        ),
        "verification_script": s3,
        "verification_stdout": o3,
        "related_flag_ids": [],
    },
    {
        "violation_type": "code_table_mismatch",
        "severity": "low",
        "title": "MER's chosen setting on MNIST-360 was outside its stated search grid",
        "headline": "One rival's chosen setting was never in its stated search grid",
        "impact_tier": "minor",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "summary": (
            "Table 10 lists the search grid for MNIST-360 and gives MER a single possible value for its "
            "replay parameter nb, namely 1. Table 9 nevertheless reports nb equal to 3 as the selected "
            "setting for MER at all three buffer sizes. A value of 3 cannot have been selected from a grid "
            "containing only 1, so at least one of the two tables is wrong and MER's tuning on MNIST-360 "
            "cannot be reproduced as described. This looks minor for the ranking itself because MER trails "
            "DER and DER++ by several points in Table 3, but it means the reported tuning for a competitor is unreliable."
        ),
        "anchors": [
            anchor("γ: 1 nb: 3", "Table 9, MNIST-360 selected settings for MER", "table"),
            anchor("nb | [1.0] [1.0] [1] |", "Table 10, MNIST-360 search grid for MER", "table"),
        ],
        "math_or_logic_trace": (
            "Table 10 grid for MER nb on MNIST-360 is [1]. Table 9 selected nb is 3 at buffers 200, 500 "
            "and 1000. Membership check: 3 is not in [1], for all three buffers (script prints 3 of 3 outside). "
            "Hence selected settings lie outside the stated search space."
        ),
        "verification_script": s4,
        "verification_stdout": o4,
        "related_flag_ids": [],
    },
]

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Read Section 4.3 and Appendix B and recomputed the group-choice indices for rounds 1 to 3 under integer division.",
        "Checked the digit-specific rotation offsets in Appendix B: training rotations for a digit still span a full circle after the offset and test rotations also span a full circle, so no test-support mismatch was claimed.",
        "Rechecked the Table 3 column order and buffer-1000 values and ran Welch comparisons of DER and DER++ against ER at buffers 200, 500 and 1000, including a three-run sensitivity check.",
        "Compared every MNIST-360 setting selected in Table 9 with the search grids in Table 10 and with the stream batch size stated in Appendix B, and computed training-step and buffer-draw counts for a fixed 16,000-example stream.",
        "Triaged the deterministic forensics flags (none were reported) and inspected the JOINT and SGD reference values in Table 3; no separate flaw was claimed for JOINT because no selected JOINT settings are listed beyond the SGD entry.",
        "Ran each standalone verification script with hardcoded values from the paper tables and confirmed it needs no local files.",
    ],
}

out = analysis / "pkt_8fd00ddf2a43_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"wrote {out}")
