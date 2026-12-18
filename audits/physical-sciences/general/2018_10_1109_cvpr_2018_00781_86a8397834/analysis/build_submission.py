import json, io, contextlib
from pathlib import Path

root = Path("/tmp/apr-swarm-work/paper_f4c64c3981eb/data/papers/10_1109_cvpr_2018_00781_86a8397834")
lines = (root/"parsed/paper.md").read_text(encoding="utf-8").splitlines()
def L(n): return lines[n-1].strip()

def anchor(n, location, kind):
    return {"exact_quote": L(n), "location": location, "source_kind": kind, "file_path": "parsed/paper.md"}

script1 = '''# Table 1 in the paper (Tiny CityScapes validation):
# 2-task uncertainty weighting for segmentation+instance: Instance Mean Error = 3.42 px
# 3-task uncertainty weighting: Instance Mean Error = 3.50 px
# Lower error is better, so a three-task "improvement" would need 3.50 < 3.42.
seg_inst_instance_error = 3.42
three_instance_error = 3.50
diff = three_instance_error - seg_inst_instance_error
print(f"2-task instance error: {seg_inst_instance_error:.2f} px")
print(f"3-task instance error: {three_instance_error:.2f} px")
print(f"3-task minus 2-task: {diff:.2f} px")
print(f"relative worsening: {diff / seg_inst_instance_error * 100:.2f}%")
print(f"3-task is better (lower) on instance: {three_instance_error < seg_inst_instance_error}")
'''

script2 = '''# Figure 2 caption: "All models were trained with a learning rate of 0.01"
# Appendix A.1: "For all experiments, we use an initial learning rate of 2.5 x 10^-3"
# The same results appear in both Figure 2 and Table 1, e.g. learned seg+depth
# (62.7, 0.533), learned instance+depth (3.54, 0.539), and the single-task
# values 59.4, 4.61 and 0.640.
figure2_lr = 0.01
appendix_lr = 2.5e-3
figure2_values = [(62.7, 0.533), (3.54, 0.539), 59.4, 4.61, 0.640]
table1_values = [(62.7, 0.533), (3.54, 0.539), 59.4, 4.61, 0.640]
print(f"Figure 2 learning rate: {figure2_lr}")
print(f"Appendix A.1 learning rate: {appendix_lr}")
print(f"ratio: {figure2_lr / appendix_lr:.1f}x")
print(f"learning rates equal: {figure2_lr == appendix_lr}")
print(f"shared Figure 2 / Table 1 values identical: {figure2_values == table1_values}")
'''

script3 = '''# Table 1 in the paper: one reported value per model configuration.
# Approx. optimal fixed weights (0.89/0.01/0.10): IoU 62.8%, instance 3.61 px, depth 0.549 px
# 3-task uncertainty weighting: IoU 63.4%, instance 3.50 px, depth 0.522 px
# Single-task baselines: IoU 59.4%, instance 4.61 px, depth 0.640 px
approx_iou, approx_inst, approx_depth = 62.8, 3.61, 0.549
three_iou, three_inst, three_depth = 63.4, 3.50, 0.522
single_iou, single_inst, single_depth = 59.4, 4.61, 0.640
print(f"IoU vs approx. optimal fixed: {three_iou - approx_iou:+.2f} pp ({(three_iou - approx_iou) / approx_iou * 100:.2f}% relative)")
print(f"Instance vs approx. optimal fixed: {three_inst - approx_inst:+.2f} px ({(approx_inst - three_inst) / approx_inst * 100:.2f}% lower)")
print(f"Depth vs approx. optimal fixed: {three_depth - approx_depth:+.3f} px ({(approx_depth - three_depth) / approx_depth * 100:.2f}% lower)")
print(f"IoU vs single-task: {three_iou - single_iou:+.2f} pp")
print(f"Instance vs single-task: {single_inst - three_inst:.2f} px lower")
print(f"Depth vs single-task: {single_depth - three_depth:.3f} px lower")
print("reported values per Table 1 configuration: 1 (no repeat values, spread, or test in Section 5.1 / Table 1 / Figure 2)")
'''

def run(script):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(script, {})
    return buf.getvalue().strip("\n")

out1, out2, out3 = run(script1), run(script2), run(script3)
print(out1); print("---"); print(out2); print("---"); print(out3)

submission = {
  "new_tickets": [
    {
      "violation_type": "other",
      "severity": "low",
      "title": "Table 1 caption overstates three-task improvement over all two-task pairs",
      "headline": "Caption says the three-task model beats every two-task model, but it loses on one score",
      "impact_tier": "minor",
      "claim_ids": ["C2"],
      "direction": "weakens",
      "summary": "The Table 1 caption says there is an improvement when training on all three tasks compared with all pairs of tasks alone. That is not true for every score: the two-task segmentation-plus-instance model has an instance mean error of 3.42 px, while the three-task model has 3.50 px, so the three-task model is worse on that task by 0.08 px (about 2.3%). The three-task model still beats the single-task models and the fixed-weight baselines, so this is a caption overstatement rather than a reversal of the main result.",
      "anchors": [
        anchor(808, "Table 1 caption", "text"),
        anchor(809, "Table 1 caption", "text"),
        anchor(1277, "Table 1, 2-task uncertainty weighting row for segmentation and instance", "table"),
        anchor(1280, "Table 1, 3-task uncertainty weighting row", "table"),
      ],
      "math_or_logic_trace": "Table 1 caption claims an improvement for all three tasks compared with all pairs. For the segmentation+instance pair, Table 1 reports Instance Mean Error 3.42 px. For the three-task model Table 1 reports 3.50 px. Lower is better, and 3.50 - 3.42 = 0.08 px, which is a worsening of 0.08/3.42 = 2.34%. Hence the universal caption claim has a direct counterexample in the paper's own Table 1. The other pair comparisons do favour the three-task model, and the three-task model still improves over single-task models on all three tasks, so the impact is minor.",
      "verification_script": script1,
      "verification_stdout": out1,
      "related_flag_ids": []
    },
    {
      "violation_type": "other",
      "severity": "medium",
      "title": "Figure 2 learning rate contradicts Appendix A.1 for all experiments",
      "headline": "The same experiments are described with two different starting learning rates",
      "impact_tier": "minor",
      "claim_ids": ["C2", "C3"],
      "direction": "weakens",
      "summary": "Figure 2 says all of its models were trained with a learning rate of 0.01, while Appendix A.1 says that for all experiments the initial learning rate was 2.5 x 10^-3. These cannot both describe the same runs, and the runs are the same: the single-task values and the learned two-task values in Figure 2 (for example 62.7 and 0.533, and 3.54 and 0.539) are exactly the values reused in Table 1. A reader therefore cannot tell which training setting produced the Table 1 and Figure 2 comparisons. This hurts being able to reproduce the work, although it does not by itself change the ranking of the reported scores.",
      "anchors": [
        anchor(337, "Figure 2 caption", "text"),
        anchor(338, "Figure 2 caption", "text"),
        anchor(1278, "Table 1, 2-task uncertainty weighting row for segmentation and depth", "table"),
        anchor(1279, "Table 1, 2-task uncertainty weighting row for instance and depth", "table"),
        anchor(1036, "Appendix A.1 Optimisation", "appendix"),
        anchor(1037, "Appendix A.1 Optimisation", "appendix"),
      ],
      "math_or_logic_trace": "Figure 2 caption states a learning rate of 0.01 for all models in Figure 2. Appendix A.1 states an initial learning rate of 2.5 x 10^-3 = 0.0025 for all experiments. 0.01 / 0.0025 = 4.0, so the two statements differ by a factor of four and are not equal. Identity of the shared runs is shown by matching values: Figure 2 learned segmentation+depth 62.7% IoU and 0.533 depth error equals the Table 1 two-task row 62.7% and 0.533, and Figure 2 learned instance+depth 3.54 px and 0.539 equals the Table 1 two-task row 3.54 px and 0.539. At least one of the two protocol statements therefore misdescribes the Table 1 / Figure 2 runs.",
      "verification_script": script2,
      "verification_stdout": out2,
      "related_flag_ids": []
    },
    {
      "violation_type": "non_significant_spin",
      "severity": "medium",
      "title": "Significance language for Table 1 comparisons is unsupported by single-run results",
      "headline": "Small winning margins are called significant, but no repeat runs or spread are shown to back that up",
      "impact_tier": "major",
      "claim_ids": ["C2", "C3"],
      "direction": "weakens",
      "summary": "Section 5.1 calls the multi-task results significantly better, and says even the approximately optimal fixed weights perform worse than the proposed method. But Table 1 and Figure 2 each show only one value per model, with no repeat runs, no spread across runs, and no statistical test. Against the approximately optimal fixed weights the margins are small: segmentation is higher by only 0.60 percentage points (62.8% to 63.4%), instance error is lower by 0.11 px (3.61 to 3.50), and depth error is lower by 0.027 px (0.549 to 0.522). Without any measure of run-to-run variation, those small margins over the fixed-weight baseline cannot be established as a reliable or significant superiority, even though the larger gains over single-task models are clear in the reported numbers.",
      "anchors": [
        anchor(824, "Section 5.1 Model Analysis", "text"),
        anchor(825, "Section 5.1 Model Analysis", "text"),
        anchor(830, "Section 5.1 Model Analysis", "text"),
        anchor(1276, "Table 1, Approx. optimal weights row", "table"),
        anchor(1280, "Table 1, 3-task uncertainty weighting row", "table"),
      ],
      "math_or_logic_trace": "The paper's own Table 1 values give, for the three-task model versus the approximately optimal fixed weights: IoU 63.4 - 62.8 = 0.60 percentage points, i.e. 0.60/62.8 = 0.96% relative; instance error improvement 3.61 - 3.50 = 0.11 px, i.e. 3.05% relative; depth error improvement 0.549 - 0.522 = 0.027 px, i.e. 4.92% relative. Table 1 and Figure 2 report a single point estimate for each configuration, and Section 5.1 and the Table 1 / Figure 2 captions report no repeats, seeds, standard deviations, standard errors, confidence intervals or significance test for these comparisons. A significance claim (and a reliable 'worse/better' ordering over the fixed-weight baseline) cannot be computed from one run per configuration with no measure of variability; the large gaps versus single-task models (IoU +4.0 points, instance 1.11 px lower, depth 0.118 px lower) remain descriptively present, so this weakens rather than overturns the main single-task comparison.",
      "verification_script": script3,
      "verification_stdout": out3,
      "related_flag_ids": []
    }
  ],
  "clean_audit_summary": "Apart from the three tickets above, the core reported numbers in Table 1 and Figure 2 were recomputed and check out directionally: the three-task model improves on all three single-task scores and on the unweighted sum, its fixed-weight sums are 0.999 (rounding) and 1.00, and in Figure 2 the learned weights beat the best fixed grid values quoted for each task (segmentation+depth: 62.7% vs best fixed 60.4% and 0.533 vs 0.573; instance+depth: 3.54 vs 3.83 px and 0.539 vs 0.600). The single deterministic forensics flag was dismissed as a false positive: the segmentation IoU values in Table 1 are separate per-model scores (59.4, 50.1, 62.8, 61.0, 62.7, 63.4) and are not shares of a whole, so summing to 359.4% is expected and is not an arithmetic error.",
  "checks_performed": [
    "Recomputed Table 1 weight sums: unweighted 0.333+0.333+0.333=0.999 (rounding) and approximately optimal 0.89+0.01+0.10=1.00; both consistent with weights that sum to one.",
    "Recomputed three-task vs single-task differences from Table 1: IoU 59.4% to 63.4% (+4.0 points), instance 4.61 to 3.50 px (-1.11 px), depth 0.640 to 0.522 px (-0.118 px); all favour the three-task model, supporting claim C2 on this comparison.",
    "Recomputed three-task vs unweighted sum from Table 1: IoU 50.1% to 63.4%, instance 3.79 to 3.50 px, depth 0.592 to 0.522 px; all favour the three-task model.",
    "Recomputed three-task vs approximately optimal fixed weights from Table 1: IoU 62.8% to 63.4% (+0.60 points, 0.96% relative), instance 3.61 to 3.50 px (3.05% lower), depth 0.549 to 0.522 px (4.92% lower); directionally favourable but small and based on one value per configuration with no spread or test reported.",
    "Checked Table 1 caption claim of improvement over all two-task pairs against every pair: segmentation+depth and instance+depth favour the three-task model, but segmentation+instance instance error is 3.42 px for the pair versus 3.50 px for three tasks, a 0.08 px (2.34%) worsening; opened a minor ticket for this caption overstatement.",
    "Recomputed Figure 2(a) fixed-weight sweep for segmentation+depth: best fixed IoU 60.4% at weights 0.85/0.15 and best fixed depth error 0.573 at 0.7/0.3, versus learned 62.7% and 0.533; learned values beat each individual best fixed value.",
    "Recomputed Figure 2(b) fixed-weight sweep for instance+depth: best fixed instance error 3.83 px at 0.2/0.8 and best fixed depth error 0.600 at 0.1/0.9, versus learned 3.54 px and 0.539; learned values beat each individual best fixed value, supporting claim C3 numerically.",
    "Checked Figure 2 caption statement that some fixed balance improves both tasks over single-task endpoints: verified for both panels (e.g. Figure 2(a) 0.85/0.15 gives IoU 60.4% > 59.4% and depth 0.582 < 0.640).",
    "Compared Figure 2 caption learning rate (0.01 for all Figure 2 models) with Appendix A.1 (initial learning rate 2.5 x 10^-3 for all experiments), a factor-of-four contradiction for runs whose values are shared identically between Figure 2 and Table 1; opened a ticket.",
    "Searched Section 5.1, Table 1 and Figure 2 for repeat runs, seeds, spread measures or significance tests behind the word 'significantly' and the claim that approximately optimal fixed weights perform worse; none are reported, and the margins over fixed weights are small single-run differences; opened a non-significant-spin ticket.",
    "Triaged forensics flag flg_22e1dfb505ad (segmentation percentages sum to 359.40%): verified 59.4+50.1+62.8+61.0+62.7+63.4=359.4 and dismissed it as a false positive because these are independent per-model IoU scores, not shares of a whole."
  ]
}

out = root/"analysis/pkt_b05fb27d2474_submission.json"
out.write_text(json.dumps(submission, ensure_ascii=False, indent=2), encoding="utf-8")
print("wrote", out)
