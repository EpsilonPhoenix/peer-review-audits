import json, subprocess, sys, pathlib

ROOT = pathlib.Path("/tmp/apr-swarm-work/paper_2f4103440335/data/papers/arxiv_2110_07058_bb4799679d")
paper = (ROOT / "parsed/paper.md").read_text()

def anchor(quote, location, kind):
    assert quote in paper, f"ANCHOR NOT FOUND: {quote[:120]!r}"
    return {"exact_quote": quote, "location": location, "source_kind": kind, "file_path": "parsed/paper.md"}

def run_script(script):
    p = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True)
    assert p.returncode == 0, p.stderr
    return p.stdout.strip()

script_clips = '''# Table 39 (validation, ED@20, lower is better): number of input clips -> (verb, noun, action)
data = {2: (0.743, 0.790, 0.946), 4: (0.744, 0.796, 0.947), 8: (0.745, 0.779, 0.941)}
names = ["verb", "noun", "action"]
for i, name in enumerate(names):
    print(f"{name}: 2->4 clips {data[4][i]-data[2][i]:+.3f} (positive = worse), 2->8 clips {data[8][i]-data[2][i]:+.3f}")
print("monotonic improvement at both steps for any metric:", any(data[2][i] > data[4][i] > data[8][i] for i in range(3)))
print("2->4 clips improves all metrics:", all(data[4][i] < data[2][i] for i in range(3)))
'''

script_pretrain = '''# Table 38 (validation, ED@20, lower is better): Kinetics-400 only -> +Ego4D fine-tuning
rows = [
    ("Concat verb", 0.752, 0.747),
    ("Concat noun", 0.820, 0.808),
    ("Concat action", 0.958, 0.952),
    ("Transformer verb", 0.746, 0.745),
    ("Transformer noun", 0.809, 0.779),
    ("Transformer action", 0.953, 0.941),
]
rels = []
for label, k400, ego in rows:
    improvement = k400 - ego
    rel = 100 * improvement / k400
    rels.append(rel)
    print(f"{label}: {k400:.3f} -> {ego:.3f}, improvement {improvement:.3f} ({rel:.2f}%)")
print(f"smallest relative improvement: {min(rels):.2f}%")
print(f"largest relative improvement: {max(rels):.2f}%")
print(f"mean relative improvement: {sum(rels)/len(rels):.2f}%")
'''

script_loco = '''# Table 34 PCT values (thresholds 1m..6m) and the PCT formula as printed: (1/K) * delta(...)
pct_val = [0.14, 0.29, 0.39, 0.46, 0.51, 0.54]
pct_test = [0.16, 0.31, 0.40, 0.47, 0.53, 0.58]
for K in (1, 3, 5):
    print(f"K={K}: maximum of (1/K)*delta(...) per case = {1/K:.3f}")
print(f"reported PCT at epsilon=3m on val = {pct_val[2]:.2f}, above the K=5 maximum of {1/5:.3f}")
print(f"largest reported PCT in Table 34 = {max(pct_val + pct_test):.2f}")
# Toy illustration of argmin vs min (types, not paper data):
toy = [3.0, 1.0, 2.0]
print(f"toy errors {toy}: min = {min(toy):.1f} (an error value), argmin index = {toy.index(min(toy))} (which trajectory is best)")
'''

script_default = '''# Table 37 main long-term row (val) vs Table 39 clip ablation rows, all SlowFast + Transformer + MultiHead
main_table37 = (0.745, 0.779, 0.941)
table39_2clips = (0.743, 0.790, 0.946)
table39_8clips = (0.745, 0.779, 0.941)
print("main Table 37 row == Table 39 8-clip row:", main_table37 == table39_8clips)
print("main Table 37 row == Table 39 2-clip row:", main_table37 == table39_2clips)
print("main minus 2-clip row (verb, noun, action):", tuple(round(a - b, 3) for a, b in zip(main_table37, table39_2clips)))
'''

tickets = [
    {
        "violation_type": "non_significant_spin",
        "severity": "high",
        "title": "Claim that more past video steadily improves long-term forecasting is contradicted by Table 39",
        "headline": "The table meant to show that more past video helps actually shows mixed, non-steady results.",
        "impact_tier": "major",
        "claim_ids": [],
        "direction": "weakens",
        "summary": (
            "The caption of Table 39 and the accompanying discussion say performance increases with more input context, and lower "
            "scores are better for this task. The table itself does not show a steady increase: moving from 2 to 4 input clips makes "
            "all three scores worse (verb 0.743 to 0.744, noun 0.790 to 0.796, action 0.946 to 0.947), and moving from 2 to 8 clips "
            "makes the verb score worse (0.743 to 0.745) even though noun and action improve slightly. No metric improves at both "
            "steps, so the stated benefit of simply adding more past video is not supported as written."
        ),
        "anchors": [
            anchor("Long term anticipation - varying number of input clips. MultiHead decoder used for all models. Performance increases with more input context.", "Appendix — Forecasting Benchmark, Table 39 caption", "table"),
            anchor("Results of the long-term action anticipation task. Lower is better. See text for discussion.", "Appendix — Forecasting Benchmark, Table 37 caption", "table"),
            anchor("| 2 | SlowFast | Transformer | 0.743 | 0.790 | 0.946 |", "Appendix — Forecasting Benchmark, Table 39, 2-clip row", "table"),
            anchor("| 4 | SlowFast | Transformer | 0.744 | 0.796 | 0.947 |", "Appendix — Forecasting Benchmark, Table 39, 4-clip row", "table"),
            anchor("| 8 | SlowFast | Transformer | 0.745 | 0.779 | 0.941 |", "Appendix — Forecasting Benchmark, Table 39, 8-clip row", "table"),
            anchor("Overall, performance increases as more context information is provided to the model", "Appendix — Forecasting Benchmark, Long-Term Action Anticipation discussion of past context", "appendix"),
        ],
        "math_or_logic_trace": (
            "Lower edit distance is better (Table 37 caption). Table 39 verb: 0.743 (2 clips) -> 0.744 (4) -> 0.745 (8), strictly "
            "worsening. Noun: 0.790 -> 0.796 (worse) -> 0.779. Action: 0.946 -> 0.947 (worse) -> 0.941. Hence the 2->4 step worsens "
            "all three metrics and no metric improves monotonically, contradicting 'Performance increases with more input context' "
            "and 'Overall, performance increases as more context information is provided'."
        ),
        "verification_script": script_clips,
        "verification_stdout": run_script(script_clips),
        "related_flag_ids": [],
    },
    {
        "violation_type": "sample_size_drift",
        "severity": "high",
        "title": "Main long-term results row matches the 8-clip ablation row, not the stated 2-clip default",
        "headline": "The main long-term results table does not match the stated two-clip setup.",
        "impact_tier": "major",
        "claim_ids": [],
        "direction": "weakens",
        "summary": (
            "The training details say all long-term baselines sample 2 input clips unless otherwise specified, and no number of clips "
            "is specified for the main Table 37 results. Yet the SlowFast plus Transformer plus MultiHead row in Table 37 on validation "
            "(0.745, 0.779, 0.941) is identical in all three scores to Table 39's 8-clip row, and differs from Table 39's 2-clip row "
            "(0.743, 0.790, 0.946). Either the main transformer result was run with 8 clips, which would confound the transformer-versus-"
            "concatenation comparison in Table 37 with different amounts of past video, or the 8-clip ablation row was copied from the "
            "main run. As written, the configuration behind the headline long-term comparison cannot be reconciled."
        ),
        "anchors": [
            anchor("For all baselines, we sample $2$ input clips to capture past context unless otherwise specified.", "Appendix — Forecasting Benchmark, Long-Term Action Anticipation training details", "appendix"),
            anchor("| SlowFast | Transformer | MultiHead | 0.745 | 0.779 | 0.941 |", "Appendix — Forecasting Benchmark, Table 37, validation SlowFast Transformer MultiHead row", "table"),
            anchor("| 2 | SlowFast | Transformer | 0.743 | 0.790 | 0.946 |", "Appendix — Forecasting Benchmark, Table 39, 2-clip row", "table"),
            anchor("| 8 | SlowFast | Transformer | 0.745 | 0.779 | 0.941 |", "Appendix — Forecasting Benchmark, Table 39, 8-clip row", "table"),
        ],
        "math_or_logic_trace": (
            "Table 37 validation transformer triple is (0.745, 0.779, 0.941). Table 39 triples are (0.743, 0.790, 0.946) for 2 clips "
            "and (0.745, 0.779, 0.941) for 8 clips. Equality holds only for the 8-clip row (differences from the 2-clip row are "
            "+0.002, -0.011, -0.005). The stated default is 2 clips and Table 37 specifies no alternative number, so the main row's "
            "provenance contradicts the stated setup; the transformer advantage over concatenation in Table 37 may partly reflect "
            "extra past context rather than the aggregator alone."
        ),
        "verification_script": script_default,
        "verification_stdout": run_script(script_default),
        "related_flag_ids": [],
    },
    {
        "violation_type": "non_significant_spin",
        "severity": "medium",
        "title": "Ego4D pretraining is described as a great improvement despite tiny score changes in Table 38",
        "headline": "Extra Ego4D pretraining is called a great improvement, but the scores barely move.",
        "impact_tier": "minor",
        "claim_ids": [],
        "direction": "weakens",
        "summary": (
            "Table 38's caption and the discussion say Ego4D action-recognition pretraining greatly improves long-term forecasting. "
            "In the table itself, adding Ego4D pretraining improves the score by only 0.001 to 0.030 (edit distance, lower is better): "
            "the transformer verb score improves by 0.001, a 0.13% change and a single unit in the last reported digit, and the six "
            "relative improvements average only about 1.3%. The direction is consistently favourable, but no repeated runs or "
            "uncertainty estimates are reported to show changes this small exceed ordinary run-to-run variation, so 'greatly' overstates the evidence."
        ),
        "anchors": [
            anchor("Long term anticipation - varying pretraining data. MultiHead decoder used for all models. Ego4D action recognition pretraining greatly improves downstream forecasting performance.", "Appendix — Forecasting Benchmark, Table 38 caption", "table"),
            anchor("| K400 | SlowFast | Concat | 0.752 | 0.820 | 0.958 |", "Appendix — Forecasting Benchmark, Table 38, Kinetics-400 Concat row", "table"),
            anchor("| +Ego4D | SlowFast | Concat | 0.747 | 0.808 | 0.952 |", "Appendix — Forecasting Benchmark, Table 38, +Ego4D Concat row", "table"),
            anchor("| K400 | SlowFast | Transformer | 0.746 | 0.809 | 0.953 |", "Appendix — Forecasting Benchmark, Table 38, Kinetics-400 Transformer row", "table"),
            anchor("| +Ego4D | SlowFast | Transformer | 0.745 | 0.779 | 0.941 |", "Appendix — Forecasting Benchmark, Table 38, +Ego4D Transformer row", "table"),
            anchor("All models benefit greatly from training on Ego4D data", "Appendix — Forecasting Benchmark, Long-Term Action Anticipation discussion of pretraining", "appendix"),
        ],
        "math_or_logic_trace": (
            "Improvements (K400 minus +Ego4D) are: Concat verb 0.005 (0.66%), noun 0.012 (1.46%), action 0.006 (0.63%); Transformer "
            "verb 0.001 (0.13%), noun 0.030 (3.71%), action 0.012 (1.26%). Mean relative improvement is about 1.3% and the smallest is "
            "one unit in the third decimal place. All six move in the favourable direction, so the flaw is magnitude wording ('greatly'), "
            "not direction; without replicate variability the claim of a great improvement is unsupported."
        ),
        "verification_script": script_pretrain,
        "verification_stdout": run_script(script_pretrain),
        "related_flag_ids": [],
    },
    {
        "violation_type": "math_derivation_error",
        "severity": "medium",
        "title": "Printed locomotion scoring formulas cannot produce the reported Table 33 and Table 34 scores",
        "headline": "The written locomotion scoring formulas cannot produce the reported scores as written.",
        "impact_tier": "minor",
        "claim_ids": [],
        "direction": "weakens",
        "summary": (
            "The appendix defines the locomotion error with 'argmin' over candidate trajectories, which selects which trajectory is best "
            "rather than giving an error distance in metres. The companion success-rate formula is written as 1/K times a single 0-or-1 "
            "indicator, with no sum over the K trajectories and no average over examples, even though the next sentence describes counting "
            "how many of the K trajectories are close enough. For K=5 that printed formula can never exceed 0.20 in a case, yet Table 34 "
            "reports values up to 0.54 on validation and 0.58 on test, and the text reports 0.39 at the 3-metre threshold. The intended "
            "metrics are guessable, so the table values may be fine, but a reader implementing the printed definitions cannot reproduce them."
        ),
        "anchors": [
            anchor("{\\rm K-MTE} = \\underset{\\{\\mathcal{X}_k\\}_{k=1}^K}{\\operatorname{argmin}} \\frac{1}{\\sum_t v_t} \\sum_{t} v_t\\|\\mathbf{x}_t - \\widehat{\\mathbf{x}}_t\\|,", "Appendix — Forecasting Benchmark, Future Locomotion evaluation measures", "appendix"),
            anchor("{\\rm PCT}{\\epsilon} = \\frac{1}{K}\\delta \\left(\\frac{1}{\\sum_t v_t} \\sum_{t} v_t\\|\\mathbf{x}_t - \\widehat{\\mathbf{x}}_t\\| < \\epsilon\\right),", "Appendix — Forecasting Benchmark, Future Locomotion evaluation measures", "appendix"),
            anchor("measures how many trajectories among $K$ retrieved trajectories are close to the ground truth trajectory", "Appendix — Forecasting Benchmark, Future Locomotion evaluation measures, sentence following the PCT formula", "appendix"),
            anchor("| Val | \\FEB{0.14} | \\FEB{0.29} | \\FEB{0.39} | \\FEB{0.46} | \\FEB{0.51} | \\FEB{0.54} |", "Appendix — Forecasting Benchmark, Table 34, validation row", "table"),
            anchor("| Test | \\FEB{0.16} | \\FEB{0.31} | \\FEB{0.40} | \\FEB{0.47} | \\FEB{0.53} | \\FEB{0.58} |", "Appendix — Forecasting Benchmark, Table 34, test row", "table"),
        ],
        "math_or_logic_trace": (
            "argmin returns the minimising trajectory (or its index), not the minimum value, so K-MTE as printed has the wrong type for a "
            "distance in metres. PCT as printed is (1/K) times one indicator, taking only values 0 and 1/K per case (maximum 0.20 for K=5, "
            "0.33 for K=3), with no index k and no summation over trajectories or cases. Table 34 reports 0.39 at 3 m on validation and up to "
            "0.58 on test, impossible under the printed formula for K=5 or K=3; the described 'how many of the K trajectories' quantity requires "
            "(1/K) times a sum of K indicators, averaged over cases. The formula also never states which K Table 34 uses."
        ),
        "verification_script": script_loco,
        "verification_stdout": run_script(script_loco),
        "related_flag_ids": [],
    },
]

submission = {
    "new_tickets": tickets,
    "checks_performed": [
        "Checked Table 32 locomotion split arithmetic: component sums differ from stated totals by at most 0.17k (validation), within rounding of the reported 1-2 significant-figure components; stated 70/15/15 shares versus totals 51.3k/13.9k/10.6k (67.7%/18.3%/14.0%) are covered by the paper's 'approximately' wording and participant-level split caveat, so no ticket opened.",
        "Checked Table 33 locomotion errors: mean error decreases monotonically as K grows 1->3->5 on both validation (8.81, 6.19, 5.11 m) and test (7.66, 5.54, 4.84 m), as best-of-K must; Table 34 success rates increase monotonically with the error threshold and stay in [0,1]; a formula-definition flaw in these metrics is ticketed separately.",
        "Checked Table 35 future-hand text against the table: test left/right mean and contact displacement errors in the text (52.98/53.68 and 56.37/56.17) match the table exactly, and contact-frame error exceeds mean error in all four cells as the text claims; no ticket opened.",
        "Checked Table 36 short-term anticipation (claim C5): overall scores are below both noun+verb and noun+TTC components in all four rows as required; identical noun-only scores for the two methods (17.55% validation, 20.45% test) are expected because both share the same detector and noun scores ignore verb/time predictions, so the claimed gain attribution is sound; split annotation counts sum exactly to 64,798.",
        "Checked Table 37 long-term results: the No-Change to MultiHead change improves verb, noun and action on both validation and test as stated, and the +Ego4D rows in Table 38 exactly reuse the Table 37 SlowFast rows as expected from the stated fine-tuning setup; the transformer 'best performance' wording is defensible on the combined action score, so no separate ticket opened.",
        "Checked Tables 38 and 39 row-by-row against their captions and discussion claims with standalone recomputation of all differences; the pretraining magnitude wording and the input-context direction/configuration problems found there are ticketed.",
        "Checked Forecasting amounts: Table 3 (110.5 hours, 1,498 clips, 4.4 min average) is internally consistent (110.5*60/1498 = 4.43 min); the separate 120-hour statement also appears for the shared Hands-and-Objects/Forecasting clip pool, so its intended referent is ambiguous and no ticket was opened on it.",
        "Triage of forensics.json: zero deterministic flags were reported, and none were needed for the text-versus-table and formula inconsistencies above, which were verified by direct recomputation from the printed numbers.",
        "Dismissed parser artifacts: commented-out (% lines) and \\iffalse main-text baseline figures (e.g. older locomotion and hand numbers) are not part of the rendered paper and were not ticketed.",
    ],
}

out = ROOT / "analysis/pkt_de16874c4e21_submission.json"
out.write_text(json.dumps(submission, indent=2))
print("wrote", out)
for t in tickets:
    print(t["title"])
    print(t["verification_stdout"])
    print("---")
