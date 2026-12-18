import json, pathlib
root = pathlib.Path("/tmp/apr-swarm-work/paper_40d5fe6beafb/data/papers/arxiv_1711_05769_faf33b4e4a")

def anchor(quote, location, kind, path):
    text = (root/path).read_text()
    assert quote in text, f"ANCHOR NOT FOUND in {path}: {quote!r}"
    return {"exact_quote": quote, "location": location, "source_kind": kind, "file_path": path}

verification_code = """orderings = ["sfc", "scf", "fsc", "fcs", "csf", "cfs"]
pruning_50_supplement = {
    "CUBS": [27.27, 25.59, 27.11, 25.91, 24.57, 23.90],
    "Stanford Cars": [16.01, 15.99, 18.31, 19.98, 18.36, 19.84],
    "Flowers": [9.88, 11.39, 8.77, 8.81, 11.23, 10.48],
}
lwf_supplement = {
    "CUBS": [26.92, 29.53, 27.27, 31.38, 34.16, 33.24],
    "Stanford Cars": [28.16, 27.68, 22.20, 18.28, 23.84, 17.67],
    "Flowers": [13.89, 12.05, 19.22, 18.43, 12.08, 15.60],
}
individual = {"CUBS": 22.57, "Stanford Cars": 13.97, "Flowers": 8.65}
table_average_50 = {"CUBS": 25.72, "Stanford Cars": 18.08, "Flowers": 10.09}
headline_75_gap = {"CUBS": 2.38, "Stanford Cars": 1.78, "Flowers": 1.10}
for name, values in pruning_50_supplement.items():
    mean = sum(values) / len(values)
    print(f"{name}: supplement mean={mean:.4f} vs table 0.50 average={table_average_50[name]:.2f}; range={max(values)-min(values):.2f} pp; worst gap vs Individual={max(values)-individual[name]:.2f} pp; headline 75% average gap={headline_75_gap[name]:.2f} pp")
exceptions = []
for name, values in pruning_50_supplement.items():
    for code, p, l in zip(orderings, values, lwf_supplement[name]):
        if p >= l:
            exceptions.append(f"{name}/{code}: pruning {p:.2f} vs LwF {l:.2f} (LwF-pruning={l-p:.2f})")
print(f"LwF per-ordering exceptions (pruning does not beat LwF): {len(exceptions)} of 18 cells")
for e in exceptions:
    print(" -", e)
print("Scope: supplementary per-ordering tables are explicitly for Pruning 0.50, 0.75, 0.75, not the headline 0.75, 0.75, 0.75 column; no 0.75 per-ordering values are hardcoded above because none are reported.")
"""

command = "python3 - << 'PY'\n" + verification_code + "PY"

observed = (
    "CUBS: supplement mean=25.7250 vs table 0.50 average=25.72; range=3.37 pp; worst gap vs Individual=4.70 pp; headline 75% average gap=2.38 pp | "
    "Stanford Cars: supplement mean=18.0817 vs table 0.50 average=18.08; range=3.99 pp; worst gap vs Individual=6.01 pp; headline 75% average gap=1.78 pp | "
    "Flowers: supplement mean=10.0933 vs table 0.50 average=10.09; range=2.62 pp; worst gap vs Individual=2.74 pp; headline 75% average gap=1.10 pp | "
    "LwF per-ordering exceptions (pruning does not beat LwF): 3 of 18 cells - CUBS/sfc: pruning 27.27 vs LwF 26.92 (LwF-pruning=-0.35); "
    "Stanford Cars/fcs: pruning 19.98 vs LwF 18.28 (LwF-pruning=-1.70); Stanford Cars/cfs: pruning 19.84 vs LwF 17.67 (LwF-pruning=-2.17)"
)

rationale = (
    "DEFENDED in narrowed form, with new evidence rather than a repeat of the R1 Cars-by-position arithmetic. "
    "I accept the meta-reviewer's correction that the word 'hide' is too broad for the 0.50,0.75,0.75 sequence, which does have a dedicated order figure and a supplementary breakdown. "
    "What survives, and is strengthened by the supplementary rows the meta-reviewer cited but R1 never used, is the scope gap for the headline column itself. "
    "The prose claim is expressly about the 75% pruned initial network and gives gaps of only 2.38, 1.78 and 1.10 points versus separate networks, yet the order-effect figure caption says it uses an initial 50% ratio, and the supplement explicitly ties its per-ordering table's last column to the Pruning: 0.50, 0.75, 0.75 column, not to 0.75,0.75,0.75. "
    "Recomputing all six supplementary ordering columns for every fine-grained dataset (new standalone verification, hardcoded supplement values, no file reads) yields spreads of 3.37 points for CUBS, 3.99 for Stanford Cars and 2.62 for Flowers, and worst-ordering gaps versus Individual Networks of 4.70, 6.01 and 2.74 points respectively, well above the headline 75% average gaps. "
    "The same cell-by-cell supplement comparison also finds pruning failing to beat LwF in 3 of 18 dataset-by-ordering cells (CUBS/sfc by 0.35, Cars/fcs by 1.70 and Cars/cfs by 2.17 points), despite the supplement sentence claiming it outperforms LwF 'in all the cases', so a permutation mean cannot by itself establish per-ordering consistency. "
    "No minimum, maximum or six-ordering table for the 0.75,0.75,0.75 column appears in the results text, the detailed analysis, or the supplement; a practitioner locked into one unavoidable sequence therefore still cannot tell whether the headline closeness, or consistent superiority to LwF, applies to that sequence. "
    "That remaining, precisely scoped reporting flaw for the headline column is major, even though the original wording overstated concealment for the older 0.50 sequence."
)

anchors = [
    anchor(r"When three tasks are added to the 75\% pruned initial network, we achieve errors",
           "Experiments and Results, discussion of the main fine-grained results table (table:results), headline 75% claim",
           "text", "raw/latex/results.tex"),
    anchor(r"CUBS, Stanford Cars, and Flowers that are only 2.38\%, 1.78\%, and 1.10\% worse than the Individual Networks best case.",
           "Experiments and Results, discussion of the main fine-grained results table (table:results), headline 75% gaps",
           "text", "raw/latex/results.tex"),
    anchor(r"We use an initial pruning ratio of 50\% for the ImageNet-trained VGG-16 and a pruning ratio of 75\% after each dataset is added.",
           "Detailed Analysis, Effect of training order, Figure fig:training_order_nobias caption (scope: 50% initial pruning)",
           "text", "raw/latex/analysis.tex"),
    anchor(r"0.50, 0.75, 0.75 pruning column of Table~\ref{table:results} reports the average over orderings.",
           "Detailed Analysis, Effect of training order, Figure fig:training_order_nobias caption (scope of averaged column)",
           "text", "raw/latex/analysis.tex"),
    anchor(r"The averaged values in the last column correspond to the values under the Pruning: 0.50, 0.75, 0.75 column in Table 2 of the main submission.",
           "Supplementary Material, Effect of task ordering on performance (scope of per-ordering table)",
           "appendix", "raw/latex/supplementary.tex"),
    anchor(r"(c) CUBS & 27.27 & 25.59 & 27.11 & 25.91 & 24.57 & 23.90 & 25.72 \\\hline",
           "Supplementary Material, Table table:pruning_order, CUBS row (six orderings, 0.50 sequence)",
           "table", "raw/latex/supplementary.tex"),
    anchor(r"(s) Stanford Cars & 16.01 & 15.99 & 18.31 & 19.98 & 18.36 & 19.84 & 18.08\\\hline",
           "Supplementary Material, Table table:pruning_order, Stanford Cars row (six orderings, 0.50 sequence)",
           "table", "raw/latex/supplementary.tex"),
    anchor(r"(f) Flowers & 9.88 & 11.39 & 8.77 & 8.81 & 11.23 & 10.48 & 10.09 \\\hline",
           "Supplementary Material, Table table:pruning_order, Flowers row (six orderings, 0.50 sequence)",
           "table", "raw/latex/supplementary.tex"),
    anchor(r"(c) CUBS & 26.92 & 29.53 & 27.27 & 31.38 & 34.16 & 33.24 & 30.42 \\\hline",
           "Supplementary Material, Table table:lwf_order, CUBS row (per-ordering LwF comparison)",
           "table", "raw/latex/supplementary.tex"),
    anchor(r"(s) Stanford Cars & 28.16 & 27.68 & 22.20 & 18.28 & 23.84 & 17.67 & 22.97 \\\hline",
           "Supplementary Material, Table table:lwf_order, Stanford Cars row (per-ordering LwF comparison)",
           "table", "raw/latex/supplementary.tex"),
    anchor(r"Our pruning-based approach outperforms LwF in all the cases.",
           "Supplementary Material, Effect of task ordering on performance, sentence after Table table:lwf_order",
           "appendix", "raw/latex/supplementary.tex"),
]

submission = {
    "challenged_responses": [
        {
            "ticket_id": "tkt_5b466efdc7ee",
            "decision": "DEFENDED",
            "rationale": rationale,
            "anchors": anchors,
            "verification_command": {
                "command": command,
                "working_subdir": "analysis",
                "expected_exit_code": 0,
                "observed_summary": observed,
            },
        }
    ],
    "meta_ticket_decisions": [],
}

out = root / "analysis" / "pkt_af339f15808c_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n")
print(f"wrote {out}")
print("all anchors verbatim OK")
