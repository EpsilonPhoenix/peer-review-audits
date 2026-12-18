import json, subprocess, sys, pathlib

ROOT = pathlib.Path("/tmp/apr-swarm-work/paper_413661668890/data/papers/arxiv_1510_07945_54b32e3dcf")
OUT = ROOT / "analysis" / "pkt_00d03df40909_submission.json"

script1 = '''# Standalone verification: Table vot ranks described as averages over the
# baseline and region_noise experiments vs the per-experiment ranks shown
# in the paper's baseline and region_noise panels (Figure vot ranking plots).
# Values below are transcribed directly from those panels in the paper.
baseline = {
    "MUSTer": (4.50, 5.67, 5.09),
    "MEEM": (7.17, 5.50, 6.34),
    "DSST": (4.03, 5.17, 4.60),
    "SAMF": (3.97, 5.58, 4.78),
    "KCF": (3.82, 5.67, 4.75),
    "DGT": (4.49, 3.58, 4.04),
    "PLT_14": (5.58, 2.75, 4.17),
    "MDNet": (2.50, 2.08, 2.29),
}
region_noise = {
    "MUSTer": (4.67, 5.53, 5.10),
    "MEEM": (7.25, 5.76, 6.51),
    "DSST": (4.00, 5.10, 4.55),
    "SAMF": (3.72, 4.94, 4.33),
    "KCF": (3.92, 4.99, 4.46),
    "DGT": (3.58, 4.17, 3.88),
    "PLT_14": (5.43, 2.08, 3.76),
    "MDNet": (3.31, 3.58, 3.45),
}
# The values in Table vot (quoted in the text for MDNet) are the baseline values.
for name in ["MUSTer", "MEEM", "DSST", "SAMF", "KCF", "DGT", "PLT_14", "MDNet"]:
    b_acc, b_rob, b_comb = baseline[name]
    r_acc, r_rob, r_comb = region_noise[name]
    avg_acc = (b_acc + r_acc) / 2
    avg_rob = (b_rob + r_rob) / 2
    avg_comb = (b_comb + r_comb) / 2
    print(f"{name}: baseline_acc_rank={b_acc:.2f} region_acc_rank={r_acc:.2f} average_acc_rank={avg_acc:.3f} | baseline_rob_rank={b_rob:.2f} region_rob_rank={r_rob:.2f} average_rob_rank={avg_rob:.3f} | baseline_combined={b_comb:.2f} average_combined={avg_comb:.3f}")
print(f"MDNet robustness rank: table/baseline=2.08 average_of_two_experiments={(2.08+3.58)/2:.3f} difference={((2.08+3.58)/2)-2.08:.3f}")
print(f"MDNet combined rank: table/baseline=2.29 average_of_two_experiments={(2.29+3.45)/2:.3f} difference={((2.29+3.45)/2)-2.29:.3f}")
'''

script2 = '''# Standalone verification: accuracy-score margin and robustness (failures)
# scores transcribed from Table vot in the paper. Lower robustness score
# means fewer failures, as stated in the paper's VOT2014 protocol text.
# Baseline panel:
mdnet_acc_base = 0.63
second_acc_base = 0.61  # KCF, second-best baseline accuracy score
mdnet_rob_base = 0.16
plt_rob_base = 0.14     # PLT_14 baseline robustness score
# Region_noise panel:
mdnet_acc_region = 0.60
second_acc_region = 0.58  # DSST and KCF in region_noise
mdnet_rob_region = 0.30
plt_rob_region = 0.16     # PLT_14 region_noise robustness score
print(f"baseline accuracy margin MDNet-KCF = {mdnet_acc_base-second_acc_base:.2f} ({(mdnet_acc_base-second_acc_base)/second_acc_base*100:.3f}% relative)")
print(f"region_noise accuracy margin MDNet-next = {mdnet_acc_region-second_acc_region:.2f} ({(mdnet_acc_region-second_acc_region)/second_acc_region*100:.3f}% relative)")
print(f"baseline robustness MDNet-PLT_14 = {mdnet_rob_base-plt_rob_base:.2f} (MDNet higher/failures more, PLT_14 lower)")
print(f"region_noise robustness MDNet-PLT_14 = {mdnet_rob_region-plt_rob_region:.2f} (MDNet higher/failures more, PLT_14 lower)")
print(f"MDNet robustness region/baseline ratio = {mdnet_rob_region/mdnet_rob_base:.3f}")
'''

script3 = '''# Standalone verification of the numerical part of the region_noise claim:
# scores transcribed from the baseline and region_noise panels of Table vot
# in the paper. The paper states the VOT protocol re-initializes a tracker
# whenever tracking fails, and region_noise only perturbs the initial box.
mdnet_acc_baseline = 0.63
mdnet_acc_region = 0.60
mdnet_rob_baseline = 0.16
mdnet_rob_region = 0.30
plt_rob_baseline = 0.14
plt_rob_region = 0.16
print(f"MDNet accuracy score baseline={mdnet_acc_baseline:.2f} region_noise={mdnet_acc_region:.2f} change={mdnet_acc_region-mdnet_acc_baseline:.2f}")
print(f"MDNet robustness score baseline={mdnet_rob_baseline:.2f} region_noise={mdnet_rob_region:.2f} change={mdnet_rob_region-mdnet_rob_baseline:.2f} ({(mdnet_rob_region-mdnet_rob_baseline)/mdnet_rob_baseline*100:.1f}% increase in failures measure)")
print(f"PLT_14 robustness score baseline={plt_rob_baseline:.2f} region_noise={plt_rob_region:.2f}")
print("Protocol facts from paper text: tracker is re-initialized whenever tracking fails; region_noise perturbs the initial bounding box. No re-detection module result is tabulated.")
'''

def run(script):
    p = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(p.stderr)
    return p.stdout

s1_out = run(script1)
s2_out = run(script2)
s3_out = run(script3)
print("---SCRIPT1---\n"+s1_out)
print("---SCRIPT2---\n"+s2_out)
print("---SCRIPT3---\n"+s3_out)

submission = {
    "new_tickets": [
        {
            "violation_type": "table_arithmetic_error",
            "severity": "high",
            "title": "VOT2014 ranks quoted as two-experiment averages are baseline-only values",
            "headline": "The headline VOT2014 ranks are baseline-only numbers, not averages over both experiments as the caption says.",
            "impact_tier": "major",
            "claim_ids": ["C2", "C5"],
            "direction": "weakens",
            "summary": "Table vot is captioned as giving average scores and ranks on the two VOT2014 experiments, baseline and region_noise, and the text quotes MDNet accuracy rank 2.50, robustness rank 2.08 and combined rank 2.29 from it. Those three numbers are the baseline-experiment values, not averages over the two experiments. In the paper's region_noise panel and ranking plot MDNet has accuracy rank 3.31, robustness rank 3.58 and combined rank 3.45. Averaging baseline and region_noise gives accuracy rank 2.905, robustness rank 2.83 and combined rank 2.87 for MDNet, and similarly different averages for the other trackers (for example SAMF robustness rank averages to 5.26, not the table's 5.58, and PLT_14 robustness rank to 2.415, not 2.75). Correct averaging still leaves MDNet first overall, so this overstates the lead and hides the weaker region_noise ranks rather than reversing first place.",
            "anchors": [
                {
                    "exact_quote": "The average scores and ranks of accuracy and robustness on the two experiments in VOT2014",
                    "location": "Evaluation on VOT2014 Dataset, Table vot caption",
                    "source_kind": "table"
                },
                {
                    "exact_quote": "MDNet is ranked top overall---the first place in accuracy and the first or second place in robustness",
                    "location": "Evaluation on VOT2014 Dataset, discussion of Table vot and Figure vot",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "{\\color{red}0.63} | {\\color{red}2.50} | {\\color{blue}0.16} | {\\color{red}2.08} | {\\color{red}2.29}",
                    "location": "Evaluation on VOT2014 Dataset, Table vot, MDNet row",
                    "source_kind": "table"
                }
            ],
            "math_or_logic_trace": "For each tracker the table combined rank is the mean of its accuracy and robustness ranks, which checks out given the baseline inputs. The error is the inputs presented as two-experiment averages. Baseline MDNet ranks are accuracy 2.50, robustness 2.08, combined 2.29, matching the quoted values exactly. Region_noise MDNet ranks in the paper's region_noise panel/ranking plot are 3.31, 3.58 and 3.45. Two-experiment averages are therefore (2.50+3.31)/2=2.905 for accuracy, (2.08+3.58)/2=2.830 for robustness and (2.29+3.45)/2=2.870 combined. The robustness average exceeds the quoted 2.08 by 0.75. The same pattern holds across trackers: baseline marker ranks in the baseline ranking plot reproduce the table ranks, while averaging in the distinct region_noise marker ranks moves every tracker's average, e.g. MUSTer accuracy 4.50 to 4.585 average, KCF robustness 5.67 to 5.33 average, DGT accuracy 4.49 to 4.035 average. The verification script computes all eight trackers from the transcribed per-experiment panel values.",
            "verification_script": script1,
            "verification_stdout": s1_out,
            "related_flag_ids": []
        },
        {
            "violation_type": "non_significant_spin",
            "severity": "low",
            "title": "Much-better accuracy and fewer re-initializations overstate Table vot scores",
            "headline": "Its accuracy lead is only 0.02 and one rival actually fails less often, despite claims of a much better and lower-failure result.",
            "impact_tier": "minor",
            "claim_ids": ["C2"],
            "direction": "weakens",
            "summary": "The text says MDNet demonstrates much better accuracy than all other methods, even with fewer re-initializations. The accuracy-score margin in Table vot is only 0.02: baseline MDNet 0.63 versus next-best KCF 0.61 (about 3.3% relative), and region_noise MDNet 0.60 versus next-best 0.58. No uncertainty interval or significance result for that 0.02 score gap is reported in the table discussion. The paper defines robustness as the number of failures, so a lower robustness score means fewer failures and re-initializations. PLT_14 has a lower robustness score than MDNet in both experiments, 0.14 versus 0.16 at baseline and 0.16 versus 0.30 in region_noise, so MDNet does not have the fewest failures. Its better robustness rank at baseline does not change those score comparisons.",
            "anchors": [
                {
                    "exact_quote": "it demonstrates much better accuracy than all other methods, even with fewer re-initializations.",
                    "location": "Evaluation on VOT2014 Dataset, discussion of Table vot and Figure vot",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "reports both accuracy and robustness, which correspond to the bounding box overlap ratio and the number of failures, respectively.",
                    "location": "Evaluation on VOT2014 Dataset, protocol description",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "| {PLT_14} | 0.53 | 5.58 | {\\color{red}0.14} | {\\color{blue}2.75} | 4.17 |",
                    "location": "Evaluation on VOT2014 Dataset, Table vot, PLT_14 row",
                    "source_kind": "table"
                },
                {
                    "exact_quote": "{\\color{red}0.63} | {\\color{red}2.50} | {\\color{blue}0.16} | {\\color{red}2.08} | {\\color{red}2.29}",
                    "location": "Evaluation on VOT2014 Dataset, Table vot, MDNet row",
                    "source_kind": "table"
                }
            ],
            "math_or_logic_trace": "Baseline accuracy margin: 0.63-0.61=0.02, i.e. 0.02/0.61=3.279% relative to the runner-up; region_noise margin: 0.60-0.58=0.02, i.e. 3.448%. Robustness comparison (lower is fewer failures): baseline PLT_14 0.14 is below MDNet 0.16 by 0.02; region_noise PLT_14 0.16 is below MDNet 0.30 by 0.14, and MDNet's own robustness score rises by 0.14 (87.5%) from baseline to region_noise. Hence 'much better' rests on a 0.02 score gap with no reported uncertainty, and 'fewer re-initializations' than all rivals is contradicted on the score measure the paper itself defines.",
            "verification_script": script2,
            "verification_stdout": s2_out,
            "related_flag_ids": []
        },
        {
            "violation_type": "other",
            "severity": "low",
            "title": "Re-detection and long-term tracking implication is not tested by the region_noise protocol",
            "headline": "The study never tests a re-detection module or long-term tracking without resets, so that suggestion is unproven.",
            "impact_tier": "minor",
            "claim_ids": ["C5"],
            "direction": "weakens",
            "summary": "After the region_noise results the paper says this implies MDNet can be effectively combined with a re-detection module and achieve long-term tracking. The protocol described in the same section does not test that combination: a tracker is re-initialized whenever tracking fails, and region_noise only perturbs the initial bounding box. No re-detection module is implemented or evaluated, there is no disappearance-and-reappearance test, and there is no reset-free long-term run. Region_noise therefore at most shows how the tracker copes with a sloppy starting box under a reset protocol; MDNet's robustness score also worsens from 0.16 at baseline to 0.30 in region_noise. The long-term re-detection sentence is an untested extrapolation, not a demonstrated result.",
            "anchors": [
                {
                    "exact_quote": "Furthermore, MDNet works well with imprecise re-initializations as shown in the region_noise experiment results, which implies that it can be effectively combined with a re-detection module and achieve long-term tracking.",
                    "location": "Evaluation on VOT2014 Dataset, region_noise discussion",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "a tracker is re-initialized whenever tracking fails",
                    "location": "Evaluation on VOT2014 Dataset, protocol description",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "trackers are initialized with either ground-truth bounding boxes (baseline) or randomly perturbed ones (region_noise).",
                    "location": "Evaluation on VOT2014 Dataset, protocol description",
                    "source_kind": "text"
                }
            ],
            "math_or_logic_trace": "Logic trace: (1) VOT2014 protocol resets the tracker on failure, so failures do not become long reset-free tracks. (2) Region_noise changes only the initial box (ground truth perturbed), it does not remove the target, occlude it for a re-detection trial, or attach any re-detection module. (3) Numerical scores move against a simple works-well reading in absolute terms: MDNet accuracy score 0.63 to 0.60 and robustness (failures) score 0.16 to 0.30 from baseline to region_noise, an 87.5% increase in the failures measure, while PLT_14 robustness stays at 0.14 to 0.16. Relative ranks remain near the top, but neither premise tests recovery by a re-detection module or long-term tracking without resets, so the implication in the quoted sentence is unsupported by the reported experiment.",
            "verification_script": script3,
            "verification_stdout": s3_out,
            "related_flag_ids": []
        }
    ],
    "clean_audit_summary": None,
    "checks_performed": [
        "Recomputed every combined rank in Table vot as the mean of its accuracy and robustness ranks for all eight trackers; all match the printed combined ranks within rounding, so that arithmetic step itself is correct given the baseline inputs.",
        "Extracted the marker positions from the baseline and region_noise ranking plots in Figure vot, mapped them onto the accuracy-rank and robustness-rank axes using the plotted gridlines, and compared them with Table vot: baseline marker ranks reproduce the table ranks to about 0.01-0.02 for every tracker, whereas region_noise ranks differ materially, confirming the quoted ranks are baseline values rather than two-experiment averages.",
        "Computed two-experiment average accuracy ranks, robustness ranks and combined ranks from the paper's baseline and region_noise panels for all eight trackers and compared them with the quoted table values; MDNet averages are 2.905, 2.830 and 2.870 versus quoted 2.50, 2.08 and 2.29.",
        "Checked the red/blue highlighting in Table vot against the best and second-best accuracy and robustness scores and ranks at baseline; the colour assignments themselves are consistent per column at baseline.",
        "Checked the comparator list in the text (DSST, SAMF, KCF, DGT and PLT_14 from the challenge plus MUSTer and MEEM) against the seven comparator rows plus MDNet in Table vot; the sets match.",
        "Checked the accuracy-score margins (MDNet 0.63 versus KCF 0.61 at baseline; 0.60 versus 0.58 in region_noise) and robustness-score comparisons (PLT_14 0.14 versus MDNet 0.16 at baseline; 0.16 versus 0.30 in region_noise) against the text claim of much better accuracy with fewer re-initializations.",
        "Checked the pretraining exclusion statement for internal consistency: the paper states OTB contains 100 videos and that VOT pretraining used 89 OTB100 sequences excluding sequences common to VOT2014, implying 11 exclusions; the paper gives no sequence list, so identity-level exclusion could not be independently verified and no count contradiction was found.",
        "Triaged the deterministic forensics summary (9 checks run, 0 flags) and found no flags requiring confirmation or dismissal as parser artifacts.",
        "Read the VOT2014 protocol sentences for the region_noise claim: reset on failure and perturbed initial box only, with no re-detection module, disappearance test or reset-free long-term evaluation described."
    ]
}

OUT.write_text(json.dumps(submission, indent=2))
print(f"wrote {OUT}")
