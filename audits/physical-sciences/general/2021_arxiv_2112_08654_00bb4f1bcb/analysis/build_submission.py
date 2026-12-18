import json, subprocess, pathlib
root = pathlib.Path("/tmp/apr-swarm-work/paper_33bd1713911b/data/papers/arxiv_2112_08654_00bb4f1bcb")
paper = (root/"parsed/paper.md").read_text()

def run(name):
    p = subprocess.run(["python3", str(root/"analysis"/name)], capture_output=True, text=True, check=True)
    return (root/"analysis"/name).read_text(), p.stdout.rstrip("\n")

s1, o1 = run("verify_table2.py")
s2, o2 = run("verify_table5_sd.py")
s3, o3 = run("verify_ablation_design.py")

def anchor(quote, location, kind):
    assert quote in paper, f"ANCHOR MISS: {quote[:100]}"
    return {"exact_quote": quote, "location": location, "source_kind": kind, "file_path": "parsed/paper.md"}

tickets = [
  {
    "violation_type": "identification_flaw",
    "severity": "high",
    "title": "Subtracting different upper bounds does not make a cross-backbone comparison fair",
    "headline": "The comparison credits the method for wins that may come from its stronger starting model.",
    "impact_tier": "major",
    "summary": "Table 2 compares SupSup and DualNet on a ResNet18 (best possible score 80.41) with L2P on a pre-trained ViT-B/16 (best possible score 90.85), and the text says using the gap to each model's own best score makes the comparison fair. It does not: no method is run on the other starting model, so the effect of the method cannot be separated from the effect of the much stronger starting model. L2P's score of 83.83 already beats the ResNet18 ceiling of 80.41. The size of the win also depends on the ruler used: as gaps to the ceiling it looks 5.7 to 7.4 times better, but measured against the small room left at the top of each scale it is only 1.7 to 2.1 times better. The ranking itself stays the same, so this does not overturn who scored highest, but Table 2 alone cannot show that the method, rather than the starting model, caused the large margin. The compared methods also differ in rehearsal-buffer use, with no buffer size listed in Table 2.",
    "claim_ids": ["C2"],
    "direction": "weakens",
    "anchors": [
      anchor("We compare the relative performance to the corresponding upper-bound performance for fairness.", "Main results, Comparing methods", "text"),
      anchor("Instead of absolute performance in average accuracy, we use difference to upper-bound (Diff) to measure the performance of each method given a specific architecture.", "Main results, architecture-based comparison", "text"),
      anchor(r"SupSup \cite{wortsman2020supermasks} and DualNet \cite{pham2021dualnet} are both based on ResNet18, recommended by their original authors.", "Main results, Comparing methods", "text"),
      anchor("Our method is based on a pre-trained ViT-B/16", "Main results, Comparing methods", "text"),
      anchor(r"We observe that \methodabbr outperforms both methods with (DualNet) or without (SupSup) rehearsal buffer, by a large margin.", "Main results, architecture-based comparison", "text"),
      anchor(r"| Upper-bound | \multirow{3}{*}{ResNet18} | 80.41 | - |", "Table 2", "table"),
      anchor(r"| SupSup \cite{wortsman2020supermasks} |  | 28.34\scriptsize{$\pm$2.45} | 52.07 |", "Table 2", "table"),
      anchor(r"| DualNet \cite{pham2021dualnet} |  | 40.14\scriptsize{$\pm$1.64} | 40.27 |", "Table 2", "table"),
      anchor(r"| Upper-bound | \multirow{2}{*}{ViT-B/16} | 90.85 | - |", "Table 2", "table"),
      anchor(r"| \bf\methodabbr(ours) |  | \bf{83.83\scriptsize{$\pm$0.04}} | \bf 7.02 |", "Table 2", "table"),
    ],
    "math_or_logic_trace": "Table 2 arithmetic itself is correct: 80.41-28.34=52.07, 80.41-40.14=40.27, 90.85-83.83=7.02. The flaw is identification, not subtraction. The design is diagonal: {SupSup, DualNet} x ResNet18 versus L2P x pre-trained ViT-B/16, with no crossed cell (no L2P on ResNet18, no SupSup/DualNet on ViT-B/16), so method effect and backbone/pretraining effect are perfectly confounded. The ViT ceiling exceeds the ResNet18 ceiling by 90.85-80.41=10.44 points, and L2P's absolute 83.83 already exceeds the whole ResNet18 ceiling by 3.42 points, showing the regimes operate on different scales. Subtracting different ceilings only removes the confounding if (ceiling - accuracy) is a comparable unit across backbones, which is assumed, never justified. Margin size is metric-sensitive: Diff ratios are 52.07/7.02=7.42x and 40.27/7.02=5.74x, but ceiling-relative error multiples ((100-acc)/(100-ceiling)) are 3.66x, 3.06x and 1.77x, i.e. only 2.07x and 1.73x relative to L2P. Ordering survives every normalization (absolute gaps 55.49 and 43.69 points), so the flaw weakens the attribution and the reported margin rather than reversing first place; buffer use also differs (DualNet with a buffer, per the text) with no buffer size in Table 2.",
    "verification_script": s1,
    "verification_stdout": o1,
    "related_flag_ids": []
  },
  {
    "violation_type": "other",
    "severity": "low",
    "title": "Ablation table reports no run-to-run variability behind its 'significant drop' claim",
    "headline": "The ablation table hides how much the results bounced around between runs.",
    "impact_tier": "minor",
    "summary": "Table 5, the 5-datasets ablation table, reports plain numbers with no plus-or-minus spread and no statement of how many runs were averaged, even though the paper says its main results average 3 runs with the spread reported, and Table 1 does report the spread for the full model on the same dataset (81.14 plus or minus 0.93 accuracy, 4.64 plus or minus 0.52 forgetting). Because the ablated variants' spreads are missing, the text's description of the drop as 'significant' cannot be checked statistically from Table 5 alone: the ablated variants could bounce around more than the full model does. The drops themselves are very large (accuracy falls by about 19 to 29 points), so this reporting gap is unlikely to reverse the direction of the findings; it mainly hides precision and prevents any reader from verifying significance.",
    "claim_ids": ["C5"],
    "direction": "weakens",
    "anchors": [
      anchor("The performance has a significant drop", "Effectiveness of core designs", "text"),
      anchor("Main experimental results are averaged over 3 runs, and corresponding standard deviation is reported as well.", "Datasets and experimental details", "text"),
      anchor(r"81.14 \scriptsize{$\pm$0.93}", "Table 1", "table"),
      anchor(r"4.64 \scriptsize{$\pm$0.52}", "Table 1", "table"),
      anchor(r"| w/o prompt pool | 51.96 | 26.60 |", "Table 5", "table"),
      anchor(r"| w/o key-value pair | 58.33 | 20.45 |", "Table 5", "table"),
      anchor(r"| w/o diversified selection | 62.26 | 17.84 |", "Table 5", "table"),
      anchor(r"| none | \bf{81.14} | \bf{4.64} |", "Table 5", "table"),
    ],
    "math_or_logic_trace": "From Table 5 alone: full accuracy 81.14 vs 51.96 (drop 29.18), 58.33 (drop 22.81), 62.26 (drop 18.88); forgetting rises by 21.96, 15.81, 13.20 points. Table 1 gives the full model's SDs on the same dataset/setting (0.93 accuracy, 0.52 forgetting), against which the drops are 20.3x-31.4x one SD and the rises 25.4x-42.2x one SD - large if the ablated variants vary similarly. But Table 5 reports no SD and no run count for any ablated row, and no test is reported, so 'significant' is unverifiable as printed and the ablated variants' variability could be larger. Impact is minor because drops of 19-29 points are unlikely to be pure run noise; the omission hides precision rather than creating the effect.",
    "verification_script": s2,
    "verification_stdout": o2,
    "related_flag_ids": []
  },
  {
    "violation_type": "identification_flaw",
    "severity": "medium",
    "title": "Each ablation changes several parts at once, and only on 5-datasets",
    "headline": "Each ablation changes more than the one part it claims to test, and only on one dataset.",
    "impact_tier": "major",
    "summary": "The three ablation rows are presented as removing one design at a time, but each row actually changes more than its label. Removing the prompt pool means using a single prompt trained in sequence, which also removes choosing among prompts and the keys used for choosing. Removing the key-value pair does not just switch keys off: keys become the average of the prompts, which changes how matching works and where the matching loss pushes gradients. Removing diversified selection also removes a training-time prior that uses knowledge of task boundaries, a prior used only in the 5-datasets experiments. All three ablations are shown only on 5-datasets, even though the prompt pool and learnable-key designs are central to the method in every setting. So Table 5 shows that each bundle matters on this one dataset, but it cannot pinpoint which single part deserves the credit, and it does not by itself support the broader claim that each individual design is essential everywhere.",
    "claim_ids": ["C5"],
    "direction": "weakens",
    "anchors": [
      anchor(r"Table \ref{table:ablation_5_datasets} (row 1) removes the prompt pool design and uses a single prompt to train sequentially.", "Effectiveness of core designs", "text"),
      anchor("removes the learnable key associated with prompts and directly uses mean of prompts as keys.", "Effectiveness of core designs", "text"),
      anchor("removes the diversified prompt selection (only used in 5-dataset experiments)", "Effectiveness of core designs", "text"),
      anchor("During training of task $t$, we maintain a prompt frequency table", "Instance-wise prompt query", "text"),
      anchor(r"Equation \ref{eq:lookup_v2} is only applicable during training; at test time, \eqref{eq:lookup} is used.", "Instance-wise prompt query", "text"),
      anchor("learnable keys play an important role to decouple the query and prompt learning processes", "Effectiveness of core designs", "text"),
      anchor(r"| \multirow{2}{*}{Ablated components} | 5-datasets |  |", "Table 5", "table"),
      anchor(r"| none | \bf{81.14} | \bf{4.64} |", "Table 5", "table"),
    ],
    "math_or_logic_trace": "Component isolation fails by construction, using the paper's own definitions. Row 1 (81.14 -> 51.96, drop 29.18): a single sequential prompt has no pool, so instance-wise selection among prompts and learnable keys are simultaneously abolished; attributing the whole drop to 'the prompt pool design' bundles at least three components. Row 2 (81.14 -> 58.33, drop 22.81): setting keys to the mean of prompts makes keys a derived function of the values, so the cosine-matching surrogate loss no longer trains separate keys but pulls prompts toward query features, and matching itself changes; the text's conclusion that 'learnable keys ... decouple the query and prompt learning processes' rests on this bundled variant. Row 3 (81.14 -> 62.26, drop 18.88): diversified selection is implemented as a training-time frequency-table prior built from previous tasks, so removing it also removes use of known training-time task boundaries (and by the text it is only used on 5-datasets). Finally, Table 5 covers only 5-datasets, while the pool and key-value mechanisms are core parts of the method in all settings, so single-component necessity beyond this one dataset is not demonstrated by this table. The drops show each bundle matters on 5-datasets; they do not isolate individual components.",
    "verification_script": s3,
    "verification_stdout": o3,
    "related_flag_ids": []
  }
]

# fix a typo guard: ensure no internal path leakage in human text
for t in tickets:
    assert "parsed/" not in t["headline"] and "parsed/" not in t["summary"]

out = {
  "new_tickets": tickets,
  "clean_audit_summary": None,
  "checks_performed": [
    "Recomputed every Table 2 Diff from the printed ceilings and accuracies (80.41-28.34=52.07, 80.41-40.14=40.27, 90.85-83.83=7.02): arithmetic correct, so the Table 2 issue is framing/confounding, not subtraction.",
    "Quantified the cross-backbone confound in Table 2: ceiling gap 10.44 points, L2P absolute accuracy exceeds the ResNet18 ceiling by 3.42 points, and margin under ceiling-relative error multiples (1.73x-2.07x) versus Diff multiples (5.74x-7.42x), using a standalone hardcoded-numbers script.",
    "Checked Table 2 for crossed method-by-backbone cells and buffer-size disclosure: none present; buffer status differs across rows per the text with no sizes listed.",
    "Recomputed Table 5 effect sizes (accuracy drops 29.18, 22.81, 18.88 points; forgetting rises 21.96, 15.81, 13.20) and confirmed the full-model row (81.14 / 4.64) matches the Table 1 means for the same model on 5-datasets.",
    "Compared uncertainty reporting across tables: Tables 1-4 report plus-or-minus SDs while Table 5 reports none and no run count, despite the stated 3-run averaging protocol; benchmarked drops against the full model's Table 1 SDs (0.93 / 0.52) with a standalone script.",
    "Traced each Table 5 ablation definition against the method text (single-prompt replacement, mean-of-prompts keys, training-only diversified-selection prior) and checked dataset coverage: component ablations appear only for 5-datasets.",
    "Reviewed the deterministic forensics file (0 flags) and all extracted claims C1-C5 for scope; no additional in-scope arithmetic errors were found in Tables 2 or 5 beyond the tickets above."
  ]
}
dest = root/"analysis/pkt_c906bf9ba4ba_submission.json"
dest.write_text(json.dumps(out, indent=2))
print("wrote", dest, "tickets", len(tickets))
