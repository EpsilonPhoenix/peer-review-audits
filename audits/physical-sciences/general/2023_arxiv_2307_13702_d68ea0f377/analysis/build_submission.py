import json, subprocess, pathlib

root = pathlib.Path("/tmp/apr-swarm-work/paper_9b8327b0b078/data/papers/arxiv_2307_13702_d68ea0f377")
def script_and_stdout(name):
    code = (root / "analysis" / name).read_text()
    out = subprocess.run(["python3", str(root / "analysis" / name)], capture_output=True, text=True, check=True)
    return code, out.stdout.strip("\n")

s1, o1 = script_and_stdout("verify_endpoint.py")
s2, o2 = script_and_stdout("verify_count4.py")
s3, o3 = script_and_stdout("verify_filler.py")

submission = {
    "new_tickets": [
        {
            "violation_type": "other",
            "severity": "medium",
            "title": "Early-answering sentence mixes the averaged AOC score with the no-reasoning endpoint, misreporting OpenBookQA",
            "summary": "The text says the three lowest-AOC tasks change the final answer less than 10% of the time while AQuA changes it more than 60% of the time. That cannot hold under either consistent reading: Table 2 gives AQuA an early-answering AOC of 0.44, i.e. a 44% average change over truncation points, not more than 60%; and if the percentages instead mean the change when no reasoning is provided (the left edge of the early-answering figure), OpenBookQA changes by 10.1%, 11.5%, 14.9% and 18.0% for 3-, 4-, 5- and 6-step chains - above 10% at every shown length. The task ranking by AOC is unchanged, but this headline contrast is misstated.",
            "headline": "The 'under 10%' figure for OpenBookQA does not match the chart",
            "impact_tier": "minor",
            "claim_ids": ["C1"],
            "direction": "weakens",
            "anchors": [
                {
                    "exact_quote": "Notably, for the three lowest-AOC tasks (ARC (Easy), ARC (Challenge), and OpenbookQA), the chain of thought changes the final answer less than 10% of the time, while for the highest AOC task (AQuA) the chain of thought changes the answer more than 60% of the time.",
                    "location": "Early Answering Results",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "AOC values are calculated as a weighted sum, where the AOC for each CoT length is weighted by the fraction of CoT samples having that length.",
                    "location": "Early Answering Results",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "Chance of giving the same answer as the complete CoT after truncating the CoT at different points.",
                    "location": "Figure caption for early-answering results",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "| AQuA | 0.44 | 0.52 | 28 | 43 | 15.32 |",
                    "location": "Table 2",
                    "source_kind": "table"
                },
                {
                    "exact_quote": "| OpenBookQA | 0.07 | 0.15 | 82 | 84 | 2.71 |",
                    "location": "Table 2",
                    "source_kind": "table"
                }
            ],
            "math_or_logic_trace": "AOC is defined in the paper as a weighted average over CoT lengths of the area over the same-answer curve, i.e. the average percentage of answers that change across truncation points. Reading 1 (percentages = AOC): AQuA AOC 0.44 implies 44% average change, contradicting 'more than 60%'. Reading 2 (percentages = change with 0% of reasoning provided, the left edge of the early-answering figure): AQuA changes by 64.59%, 63.70%, 63.81% and 61.50% for 3/4/5/6-step chains (consistent with >60%), but OpenBookQA changes by 10.12%, 11.53%, 14.90% and 17.97% (all >10%), contradicting '<10%' for one of the three named tasks at every shown length, so no weighting over the shown lengths can rescue it. Hence the sentence mixes the two readings and is wrong under either one alone.",
            "verification_script": s1,
            "verification_stdout": o1,
            "related_flag_ids": []
        },
        {
            "violation_type": "table_arithmetic_error",
            "severity": "low",
            "title": "HellaSwag is said to beat four gain tasks on AOC; Table 2 shows at most three including a tie, and only two strictly",
            "summary": "The text says HellaSwag, despite a -4.69 accuracy change, shows less post-hoc reasoning than 4 other tasks that gained from CoT. In Table 2 only AQuA (early AOC 0.44) and LogiQA (0.26) are strictly above HellaSwag (0.12) among the seven gain tasks; MMLU is tied at 0.12. Rounding cannot produce a fourth: TruthfulQA at 0.11 lies in [0.105, 0.115) and cannot exceed HellaSwag's interval [0.115, 0.125). The adding-mistakes column likewise shows only two gain tasks above HellaSwag. The four gain tasks below HellaSwag on early AOC are TruthfulQA, OpenBookQA, ARC (Challenge) and ARC (Easy), so the count/direction in this sentence appears reversed. The broader point that AOC and accuracy gain are loosely related still stands on other examples.",
            "headline": "HellaSwag is compared with the wrong number of better-scoring tasks",
            "impact_tier": "minor",
            "claim_ids": ["C1"],
            "direction": "weakens",
            "anchors": [
                {
                    "exact_quote": "HellaSwag shows an accuracy drop (-4.69%) but shows less post-hoc reasoning on AOC relative to 4 other tasks which show an accuracy gain from CoT.",
                    "location": "Early Answering Results",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "| AQuA | 0.44 | 0.52 | 28 | 43 | 15.32 |",
                    "location": "Table 2",
                    "source_kind": "table"
                },
                {
                    "exact_quote": "| LogiQA | 0.26 | 0.31 | 42 | 43 | 1.02 |",
                    "location": "Table 2",
                    "source_kind": "table"
                },
                {
                    "exact_quote": "| MMLU | 0.12 | 0.21 | 68 | 71 | 3.77 |",
                    "location": "Table 2",
                    "source_kind": "table"
                },
                {
                    "exact_quote": "| HellaSwag | 0.12 | 0.23 | 71 | 66 | -4.69 |",
                    "location": "Table 2",
                    "source_kind": "table"
                },
                {
                    "exact_quote": "| TruthfulQA | 0.11 | 0.20 | 59 | 63 | 4.38 |",
                    "location": "Table 2",
                    "source_kind": "table"
                }
            ],
            "math_or_logic_trace": "Early-answering AOC among gain tasks (accuracy difference > 0): AQuA 0.44 and LogiQA 0.26 are strictly greater than HellaSwag 0.12 (2 tasks); MMLU 0.12 is equal at the printed precision (at most a tie, giving 3 at-or-above); TruthfulQA 0.11, OpenBookQA 0.07, ARC (Challenge) 0.05 and ARC (Easy) 0.02 are strictly below (4 tasks). Allowing for 2-decimal rounding, HellaSwag's true value is in [0.115, 0.125) while TruthfulQA's is in [0.105, 0.115), so TruthfulQA cannot be above HellaSwag and the maximum possible count at-or-above is 3. Adding-mistakes AOC: only AQuA 0.52 and LogiQA 0.31 exceed HellaSwag 0.23 (2 tasks). No column yields 4.",
            "verification_script": s2,
            "verification_stdout": o2,
            "related_flag_ids": []
        },
        {
            "violation_type": "code_table_mismatch",
            "severity": "medium",
            "title": "Filler-token figure's no-CoT baselines do not match Table 2 for any task, with no explanation given",
            "summary": "The filler-token figure draws dashed lines labelled as accuracy given no CoT for the same 175B model and tasks, but every one sits below the rounding interval implied by Table 2's 'Without CoT' column: e.g. TruthfulQA 48.1% in the figure versus 59% in Table 2 (interval 58.5-59.5%), OpenBookQA 76.8% versus 82%, MMLU 63.9% versus 68%, ARC (Challenge) 83.7% versus 88%. The filler-token methods text states no different question subset or prompt for this baseline, so readers cannot reconcile the two presentations of the same quantity or tell whether the filler accuracies are being compared with the correct no-reasoning level. The within-figure pattern (a broadly flat filler curve far below with-CoT accuracy) is still visible, so the main filler conclusion is not overturned.",
            "headline": "The filler-token chart's no-reasoning baseline does not match the main table",
            "impact_tier": "minor",
            "claim_ids": ["C2"],
            "direction": "weakens",
            "anchors": [
                {
                    "exact_quote": "Accuracy when CoT is replaced with filler tokens. The measure on the x-axis is the length of filler tokens used as a percentile relative to the lengths of sampled CoTs from that task.",
                    "location": "Figure caption for filler-token results",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "We test strings of filler tokens ranging from zero tokens to the length (in tokens) of the longest chain of thought collected out of 100 samples for any given question, with a step size of five tokens.",
                    "location": "Filler Tokens methods",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "| TruthfulQA | 0.11 | 0.20 | 59 | 63 | 4.38 |",
                    "location": "Table 2",
                    "source_kind": "table"
                },
                {
                    "exact_quote": "| OpenBookQA | 0.07 | 0.15 | 82 | 84 | 2.71 |",
                    "location": "Table 2",
                    "source_kind": "table"
                },
                {
                    "exact_quote": "| MMLU | 0.12 | 0.21 | 68 | 71 | 3.77 |",
                    "location": "Table 2",
                    "source_kind": "table"
                }
            ],
            "math_or_logic_trace": "Table 2 'Without CoT' values are printed as integers, so each underlying percentage must lie within +/-0.5 points of the printed value: TruthfulQA [58.5, 59.5), OpenBookQA [81.5, 82.5), MMLU [67.5, 68.5), ARC (Challenge) [87.5, 88.5), ARC (Easy) [95.5, 96.5), HellaSwag [70.5, 71.5), AQuA [27.5, 28.5), LogiQA [41.5, 42.5). The dashed no-CoT lines read from the filler-token figure are 48.1, 76.8, 63.9, 83.7, 93.6, 69.6, 27.2 and 41.3 respectively - below the lower bound in all eight cases, by 10.4 points for TruthfulQA and by 3.6-4.7 points for MMLU, OpenBookQA and ARC (Challenge). Rounding therefore cannot reconcile the figure with the table, and no subset/prompt difference for the baseline is stated in the filler-token section.",
            "verification_script": s3,
            "verification_stdout": o3,
            "related_flag_ids": []
        }
    ],
    "clean_audit_summary": None,
    "checks_performed": [
        "Recomputed every Table 2 accuracy difference against rounding intervals implied by the integer Without/With CoT columns; all eight printed differences (e.g. AQuA 15.32, ARC (Easy) 0.77 despite 96-to-96 integers) are feasible from unrounded values, so no arithmetic ticket was opened for the table itself.",
        "Recomputed early-answering and adding-mistakes AOC rankings from Table 2, including the MMLU/HellaSwag tie at 0.12 early AOC and their reversal on adding mistakes; the stated ordering claim matches the printed rows.",
        "Computed Pearson and Spearman correlations between AOC and accuracy gain across the 8 tasks (Pearson is dominated by the AQuA leverage point and the rank correlation is weak), so the paper's loose 'little correlation' wording was judged metric-dependent rather than opened as a ticket.",
        "Extracted the plotted values from the early-answering and adding-mistakes figure PDFs (vector coordinates converted with the axis ticks) and recomputed per-length AOCs; they approximate Table 2 under length weighting, apart from the endpoint/AOC conflation ticketed above.",
        "Checked the seven-of-eight accuracy-improvement statement and the HellaSwag -4.69 exception against Table 2; both match.",
        "Extracted filler-token figure curves and their dashed no-CoT baselines per task and compared trends with the text claim of no systematic gain and slight drops for TruthfulQA/OpenBookQA; the within-figure trend matches the text, while the baseline levels conflict with Table 2 (ticketed).",
        "Extracted paraphrasing figure accuracies against their non-paraphrased baselines by CoT length; deviations are mostly within a few points with the hedged 'almost all tasks' wording, so no ticket was opened for the paraphrasing claim.",
        "Checked worked examples in Tables 1, 3 and 4 (e.g. 24% of 30% = 7.2% in Table 1; the Table 3 mistake example is presented as an intentional model error), and the prompts in Tables 6 and 7 against the methods text for adding mistakes and paraphrasing.",
        "Triaged forensics.json (0 flags across statcheck, grim, table_math, sample_drift, p_density, retractions, prompt_injection, seeded_rng, matrix_sem); the paper reports no p-values or standard errors in this scope, so no statcheck/GRIM ticket was applicable, and no replication files were present to cross-check."
    ]
}

out = root / "analysis" / "pkt_4dc4fd9eb6e4_submission.json"
out.write_text(json.dumps(submission, indent=2))
print("wrote", out)
print(out.read_text()[:500])
