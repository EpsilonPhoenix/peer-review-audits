import json, subprocess, sys
from pathlib import Path

root = Path("/tmp/apr-swarm-work/paper_c04060446e5c/data/papers/10_18653_v1_2024_acl_long_511_79eacec40b")
py = "/home/epsilon/Desktop/auto-peer-review/.venv/bin/python"

def script_and_stdout(name):
    p = root / "analysis" / name
    code = p.read_text()
    out = subprocess.run([py, str(p)], capture_output=True, text=True, check=True).stdout
    return code, out.rstrip("\n")

def anchor(quote, location, kind):
    return {"exact_quote": quote, "location": location, "source_kind": kind, "file_path": "parsed/paper.md"}

s1, o1 = script_and_stdout("check_percent_vs_pp.py")
s2, o2 = script_and_stdout("check_grim_60_3.py")
s3, o3 = script_and_stdout("check_equal_budget_margin.py")
s4, o4 = script_and_stdout("check_hitlc_circularity.py")
s5, o5 = script_and_stdout("check_hitlc_cost.py")

tickets = [
    {
        "violation_type": "other",
        "severity": "low",
        "title": "Accuracy gains reported as percents are percentage-point differences",
        "headline": "The headline accuracy gains are percentage points, not percents.",
        "impact_tier": "minor",
        "claim_ids": ["C2", "C5"],
        "direction": "weakens",
        "summary": "The paper describes the GPT-4 change from 52.7% to 62.5% and the ChatGPT change from 44.4% to 58.7% as gains of 9.8% and 14.3%. Those numbers are differences between percentages, i.e. 9.8 and 14.3 percentage points; the relative increases are 18.6% and 32.2%. The same labelling is used for the 5.8-point template gap described as nearly 6% accuracy. The direction of the results is unchanged, but the headline magnitude is misstated.",
        "anchors": [
            anchor("Our MEC and BPC enhance the evaluation alignment of GPT-4 and ChatGPT by 9.8%", "Introduction", "text"),
            anchor("accuracy is improved by 14.3%, and the kappa", "Section 4.3 Main Results", "text"),
            anchor("| GPT-4 | VANILLA | 52.7% | 0.24 | $2.00 |", "Table 4", "table"),
            anchor("| GPT-4 | MEC (k = 3) + BPC (k = 3) | 62.5% | 0.37 | $6.38 |", "Table 4", "table"),
            anchor("| ChatGPT | VANILLA | 44.4% | 0.06 | $0.10 |", "Table 4", "table"),
            anchor("| ChatGPT | MEC (k = 3) + BPC (k = 3) | 58.7% | 0.31 | $0.34 |", "Table 4", "table"),
            anchor("performance gap (nearly 6% accuracy) between", "Section 5.3", "text"),
        ],
        "math_or_logic_trace": "GPT-4: 62.5 - 52.7 = 9.8 percentage points; relative increase = 9.8 / 52.7 * 100 = 18.6%. ChatGPT: 58.7 - 44.4 = 14.3 percentage points; relative increase = 14.3 / 44.4 * 100 = 32.2%. Template gap: 50.2 - 44.4 = 5.8 percentage points; relative increase = 5.8 / 44.4 * 100 = 13.1%.",
        "verification_script": s1,
        "verification_stdout": o1,
        "related_flag_ids": [],
    },
    {
        "violation_type": "grim_failure",
        "severity": "low",
        "title": "COMPARING MEC+BPC accuracy of 60.3% cannot arise from 80 items as described",
        "headline": "One reported accuracy cannot come from counting correct answers out of 80.",
        "impact_tier": "minor",
        "claim_ids": ["C5"],
        "direction": "weakens",
        "summary": "Table 5 reports 60.3% accuracy for the COMPARING template with MEC+BPC on the 80-item benchmark. With one final correct-or-incorrect decision per item, attainable accuracies are counts out of 80, in steps of 1.25%; the values nearest 60.3% are 60.00% (48/80) and 61.25% (49/80), so 60.3% cannot result from rounding a count out of 80 to one decimal place. The stated averaging of 100 runs applies to methods without balanced position calibration, so a repeated-run average or excluded items would be an undisclosed change of procedure, and a typographical error is the other possibility. Either way the printed number is not reproducible from the stated design, although replacing it with the nearest attainable value would not overturn the improvement over the 50.2% vanilla COMPARING result.",
        "anchors": [
            anchor("| COMPARING | MEC + BPC | 60.3% | 0.35 | N/A |", "Table 5", "table"),
            anchor("GPT and Vicuna-13B independently in all 80 Vicuna Benchmark questions.", "Section 4.1 Human Annotation", "text"),
            anchor("methods that do not utilize BPC, we randomize the", "Section 4.2 Experimental Setup and Metric", "text"),
            anchor("calculate the average results of 100 runs to ensure", "Section 4.2 Experimental Setup and Metric", "text"),
            anchor("and we regard the response with the higher average", "Section 3.2 Balanced Position Calibration", "text"),
        ],
        "math_or_logic_trace": "For n=80 the attainable percentages are k*100/80 for integer k. Values that round to 60.3% at one decimal lie in [60.25, 60.35), which contains no multiple of 1.25. Nearest attainable values: 48/80 = 60.00% (0.30 points away) and 49/80 = 61.25% (0.95 points away), both far outside the 0.05-point rounding tolerance.",
        "verification_script": s2,
        "verification_stdout": o2,
        "related_flag_ids": [],
    },
    {
        "violation_type": "non_significant_spin",
        "severity": "high",
        "title": "Equal-budget MEC+BPC advantage over MEC(k=6) is within one to three items out of 80",
        "headline": "The equal-cost advantage of balancing positions amounts to only one to three items.",
        "impact_tier": "major",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "summary": "At the same stated cost, balancing positions beats drawing six samples in one position by only 1.6 percentage points for GPT-4 (62.5% versus 60.9%) and 3.1 points for ChatGPT (58.7% versus 55.6%) in Table 4. On 80 items those margins equal about 1.3 and 2.5 items. The text presents this comparison as demonstrating the positional-balancing effect, but no confidence interval, paired comparison, or count of items where the methods disagree is reported. Even with the integer item counts closest to the reported percentages and assuming every disagreeing item favours the balanced method, the best possible paired-test p-values are 0.50 and 0.25, so the reported aggregates cannot support a demonstrated difference at conventional levels. Repeating runs on the same 80 items does not increase the number of items. The consistent positive direction in both evaluators is suggestive, not demonstrative.",
        "anchors": [
            anchor("“MEC (k = 3) + BPC (k = 3)” outperforms “MEC (k = 6)”, demonstrating that LLMs", "Section 4.3 Main Results", "text"),
            anchor("| GPT-4 | MEC (k = 6) | 60.9% | 0.33 | $6.38 |", "Table 4", "table"),
            anchor("| GPT-4 | MEC (k = 3) + BPC (k = 3) | 62.5% | 0.37 | $6.38 |", "Table 4", "table"),
            anchor("| ChatGPT | MEC (k = 6) | 55.6% | 0.27 | $0.34 |", "Table 4", "table"),
            anchor("| ChatGPT | MEC (k = 3) + BPC (k = 3) | 58.7% | 0.31 | $0.34 |", "Table 4", "table"),
            anchor("calculate the average results of 100 runs to ensure", "Section 4.2 Experimental Setup and Metric", "text"),
        ],
        "math_or_logic_trace": "GPT-4 margin: 62.5-60.9 = 1.6 points = 1.6*80/100 = 1.28 items. ChatGPT margin: 58.7-55.6 = 3.1 points = 2.48 items. Because the single-position percentage is a 100-run average, exact per-item discordant counts cannot be recovered from the aggregates; using the nearest integer correct-counts and the pairing most favourable to the balanced method (all discordant items in its favour, net d), the exact two-sided McNemar p-values are 2*0.5^d: GPT-4 d at most 2 gives p >= 0.50, ChatGPT d at most 3 gives p >= 0.25. Neither reaches 0.05 under any pairing consistent with the rounded marginals.",
        "verification_script": s3,
        "verification_stdout": o3,
        "related_flag_ids": [],
    },
    {
        "violation_type": "identification_flaw",
        "severity": "high",
        "title": "HITLC and Human Average accuracies are scored against majority labels that include the predictors",
        "headline": "Human-assisted results are partly graded against labels they helped create.",
        "impact_tier": "major",
        "claim_ids": ["C4"],
        "direction": "weakens",
        "summary": "The final human labels are the majority vote of three annotators on all 80 items, and every method is scored against that majority. In human-in-the-loop calibration, annotators supply the majority label on the selected 20% of items and that label becomes the system output on those items, so those 16 items, worth 20% of the score, are correct by construction rather than by held-out prediction. The reported gains over the automatic method, 11.3 points for GPT-4 and 12.6 points for ChatGPT, are smaller than this forced-correct block. The Human Average benchmark has the parallel problem that each annotator is scored against a majority including their own vote: on any item with a strict majority, at least two of the three annotators must agree with that majority by definition. The human-assisted accuracies in Table 4 and the statement that they match or beat the Human Average are therefore not held-out comparisons. This does not by itself invalidate the separate Figure 5 comparison of which items are selected, where competing selectors receive the same human replacement.",
        "anchors": [
            anchor("minutes. The final result is based on the majority", "Section 4.1 Human Annotation", "text"),
            anchor("opinion among three annotators.", "Section 4.1 Human Annotation", "text"),
            anchor("integrate the human annotations based on the majority opinion as described in Section 4.1.", "Section 3.3 Human-in-the-Loop Calibration", "text"),
            anchor("majority of human annotation results to measure", "Section 4.2 Experimental Setup and Metric", "text"),
            anchor("comparable Human Average accuracy, while reducing the annotation cost from $30 to $18.3, a 39%", "Section 4.3 Main Results", "text"),
            anchor("| Human Average | - | 71.7% | 0.54 | $30.0 |", "Table 4", "table"),
            anchor("| GPT-4 | MEC (k = 3) + BPC (k = 3) + HITLC (β = 20%) | 73.8% | 0.56 | $23.1 |", "Table 4", "table"),
            anchor("| ChatGPT | MEC (k = 3) + BPC (k = 3) + HITLC (β = 20%) | 71.3% | 0.52 | $18.3 |", "Table 4", "table"),
        ],
        "math_or_logic_trace": "Selected items: 20% of 80 = 16 items replaced by the same majority label used for scoring, guaranteeing 16 correct answers (20 points) on that block. Observed gains: GPT-4 (73.8-62.5)*80/100 = 9.04 items and ChatGPT (71.3-58.7)*80/100 = 10.08 items, both below 16, so forced replacement alone can account for the full gain magnitude. For a single annotator scored against a strict majority of three that includes their vote, the majority bloc has size 2 or 3, so at least 2 of 3 annotators agree by construction (a 66.7% floor on strict-majority items); the paper does not state how items with no majority would be handled.",
        "verification_script": s4,
        "verification_stdout": o4,
        "related_flag_ids": [],
    },
    {
        "violation_type": "table_arithmetic_error",
        "severity": "low",
        "title": "GPT-4 HITLC cost in Table 4 does not follow from the stated wage, time and 20% majority protocol",
        "headline": "The GPT-4 human-assisted cost does not match the paper's own cost assumptions.",
        "impact_tier": "minor",
        "claim_ids": ["C4"],
        "direction": "weakens",
        "summary": "The cost footnote assumes $7.5 per hour and three minutes per item, i.e. $0.375 per annotator per item and $30 per annotator for all 80 items. Human-in-the-loop calibration at 20% therefore covers 16 items, and taking a majority of three annotators costs 16 x 3 x $0.375 = $18.00 in human labour. Adding the Table 4 automatic cost for GPT-4 ($6.38) gives $24.38, not the reported $23.1, a difference of $1.28. The same formula for ChatGPT gives $18.34, matching the reported $18.3 after rounding to one decimal place, so the discrepancy is specific to the GPT-4 row and is unexplained. It understates the GPT-4 human-assisted total cost by about 5%, while leaving the ChatGPT cost-saving statement unaffected.",
        "anchors": [
            anchor("near $7.5, which can be found at https://www.worker.", "Footnote to Section 4.3", "footnote"),
            anchor("gov/. On average, annotating an example takes 3 minutes,", "Footnote to Section 4.3", "footnote"),
            anchor("in total. Consequently, the cost per annotator amounts to $30.", "Footnote to Section 4.3", "footnote"),
            anchor("integrate the human annotations based on the majority opinion as described in Section 4.1.", "Section 3.3 Human-in-the-Loop Calibration", "text"),
            anchor("| GPT-4 | MEC (k = 3) + BPC (k = 3) | 62.5% | 0.37 | $6.38 |", "Table 4", "table"),
            anchor("| GPT-4 | MEC (k = 3) + BPC (k = 3) + HITLC (β = 20%) | 73.8% | 0.56 | $23.1 |", "Table 4", "table"),
            anchor("| ChatGPT | MEC (k = 3) + BPC (k = 3) + HITLC (β = 20%) | 71.3% | 0.52 | $18.3 |", "Table 4", "table"),
        ],
        "math_or_logic_trace": "Per-item annotator cost = 7.5 * 3/60 = $0.375. Full annotator cost = 80 * 0.375 = $30.00, as stated. HITLC human cost = 0.20*80 * 3 * 0.375 = $18.00. GPT-4 predicted total = 18.00 + 6.38 = $24.38 versus reported $23.1 (difference $1.28). ChatGPT predicted total = 18.00 + 0.34 = $18.34 versus reported $18.3 (difference $0.04, consistent with rounding).",
        "verification_script": s5,
        "verification_stdout": o5,
        "related_flag_ids": [],
    },
]

submission = {
    "new_tickets": tickets,
    "checks_performed": [
        "Dismissed all three table-summing flags as artefacts: the accuracy and conflict-rate columns list a separate percentage for each method or template, so they are not shares of a whole and need not sum to 100%.",
        "Recomputed every Table 2 conflict count and win rate (37/80=46.3%, 4/80=5.0%, 66/80=82.5%, 42/80=52.5%) and checked that each conflict count is at least as large as the win-rate swing between positions; all are feasible.",
        "Recomputed the Human Average row in Table 4: mean of 68.8%, 76.3% and 70.0% is 71.7%, and mean kappa (0.50+0.62+0.50)/3 is 0.54, both as reported.",
        "Checked Table 5 conflict rates against counts out of 80 (82.5%=66/80, 35.0%=28/80, 50.0%=40/80, 42.5%=34/80) and the SCORING rows against the matching Table 4 rows; all match.",
        "Checked every headline difference quoted in the text against Tables 4 and 5, including the 9.8 and 14.3 gains, the nearly 6% template gap, and the 39% ChatGPT cost reduction ((30-18.3)/30 = 39.0%, which matches).",
        "Checked all Table 4 and Table 5 accuracies against attainable counts out of 80, allowing for the 100-run averaging described for methods without balanced position calibration; only the COMPARING MEC+BPC value of 60.3% is unattainable under the stated design.",
        "Derived the human-assisted cost from the footnote wage and time assumptions, the 20% selection rate and the three-annotator majority for both evaluators, and compared it with the Table 4 totals.",
        "Converted the equal-cost MEC(k=6) versus MEC+BPC margins into item equivalents out of 80 and computed best-case paired-test p-values under the integer counts closest to the reported percentages.",
        "Traced the definitions of the final majority labels (Sections 3.3, 4.1 and 4.2) to check whether human-assisted and Human Average scores are held out from the labels they are scored against.",
        "Searched the full text for reported p-values, confidence intervals or standard errors supporting the Table 4 comparisons; none are reported.",
    ],
}

out = root / "analysis" / "pkt_f86ef2119d9c_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n")
print(f"wrote {out} with {len(tickets)} tickets")
for t in tickets:
    print(t["title"][:60], "| script chars:", len(t["verification_script"]))
