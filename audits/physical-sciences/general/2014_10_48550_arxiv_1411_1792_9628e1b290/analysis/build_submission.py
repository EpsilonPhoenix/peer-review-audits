import json, subprocess, sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
analysis = Path(__file__).resolve().parent

def script_and_stdout(name):
    p = analysis / name
    text = p.read_text()
    out = subprocess.run([sys.executable, str(p)], capture_output=True, text=True, check=True).stdout
    return text, out.rstrip("\n")

def anchor(quote, location, kind):
    return {"exact_quote": quote, "location": location, "source_kind": kind, "file_path": "parsed/paper.md"}

s1, o1 = script_and_stdout("check_t1_nonconvergence.py")
s2, o2 = script_and_stdout("check_t2_schedule_epochs.py")
s3, o3 = script_and_stdout("check_t3_asymptote.py")
s4, o4 = script_and_stdout("check_t4_percent.py")

tickets = [
    {
        "violation_type": "identification_flaw",
        "severity": "high",
        "title": "Failed-to-converge runs at 5-100 examples per class break the reduced-data curve",
        "summary": "In Table S1 the score falls from 0.38428 at 250 examples per class to 0.00110 at 100, essentially the 0.001 chance level for 1,000 classes, and stays at chance for 50, 25, 10 and 5 examples per class. It then rises to 0.00444 at 2 and 0.00379 at 1, more than three times the 5-per-class score despite using less data. The Figure S1 caption itself says the 5-to-100 runs showed poor convergence. Those points therefore record training failure rather than a smooth effect of dataset size on generalization, so including them in the same curve cannot support the supplement's overfitting interpretation.",
        "headline": "Several tiny-data runs never really trained, so their scores cannot show how data size affects overfitting.",
        "impact_tier": "major",
        "claim_ids": [],
        "direction": "weakens",
        "anchors": [
            anchor("class exhibit poor convergence and attain only chance level performance.", "Supplement, 'How Much Does an AlexNet Architecture Overfit?', Figure S1 caption", "text"),
            anchor("250\n0.38428\n100\n0.00110\n50\n0.00111", "Supplement, Table S1", "table"),
            anchor("5\n0.00108\n2\n0.00444\n1\n0.00379", "Supplement, Table S1", "table"),
        ],
        "math_or_logic_trace": "Chance for 1,000 classes is 1/1000 = 0.001. Table S1: 250/class = 0.38428, 100/class = 0.00110, a change of -0.38318 (-38.318 percentage points), leaving 100/class only 0.00010 above chance. Scores at 50/25/10/5 are 0.00111/0.00107/0.00106/0.00108, all at chance. Yet 2/class = 0.00444 is 4.111 times the 5/class score and 1/class = 0.00379 is 3.509 times it, so less data scores higher: the curve is discontinuous and non-monotonic (3 decreasing steps as dataset size increases). A generalization-versus-dataset-size curve cannot be read through a region the caption identifies as poor convergence.",
        "verification_script": s1,
        "verification_stdout": o1,
        "related_flag_ids": [],
    },
    {
        "violation_type": "identification_flaw",
        "severity": "high",
        "title": "Fixed 200,000-step schedule confounds dataset size with repeated passes and differs from main training",
        "summary": "Every reduced-dataset run in the supplement was stopped after the same 200,000 iterations regardless of dataset size. With the stated batch size of 256, the nominal 1,300-per-class run makes about 39 passes over its data while the 1-per-class run makes about 51,200 passes, a 1,300-fold ratio; the first learning-rate drop at 64,000 iterations likewise occurs after about 13 passes at the top end but about 16,384 passes at the bottom end. Dataset size is therefore bundled together with number of passes and with when the learning rate drops. The quick schedule also differs from the main experiments (200,000 vs 450,000 iterations, higher starting rate, sooner drops) and the authors state it was used only in this section; at full data it reaches 0.55176 accuracy versus 0.575 for the main 1,000-class model (42.5% error), a 2.324 percentage-point gap. Flattening at the top of Figure S1 may thus reflect the step and pass limits of the quick schedule rather than a data-size asymptote for the main AlexNet training.",
        "headline": "Smaller datasets were looped over far more times, and the quick schedule also trained less than the main schedule.",
        "impact_tier": "major",
        "claim_ids": [],
        "direction": "weakens",
        "anchors": [
            anchor("batch size of 256, a momentum of 0.9, and a multiplicative weight decay (for those weights with", "Supplement, Training Details", "text"),
            anchor("started at 0.01, and annealed over the course of training by dropping by a factor of 10 every 100,000", "Supplement, Training Details", "text"),
            anchor("iterations. Learning stopped after 450,000 iterations. Each iteration took about", "Supplement, Training Details", "text"),
            anchor("Our base model attains a final top-1 error on the validation set of 42.5%, about the same as the 42.9%", "Supplement, Training Details", "text"),
            anchor("rate by 25% to 0.0125, annealing by a factor of 10 after only 64,000 iterations, and stopping after", "Supplement, 'How Much Does an AlexNet Architecture Overfit?'", "appendix"),
            anchor("200,000 iterations. These selections were made after looking at the learning curves for the base case", "Supplement, 'How Much Does an AlexNet Architecture Overfit?'", "appendix"),
            anchor("faster training schedule was only used for the experiments in this section. Each run took just over 4", "Supplement, 'How Much Does an AlexNet Architecture Overfit?'", "appendix"),
            anchor("1300\n0.55176", "Supplement, Table S1", "table"),
        ],
        "math_or_logic_trace": "Dataset size = 1,000 classes x n per class. At 200,000 iterations x batch 256 = 51,200,000 samples seen for every run. Epochs = 51,200,000 / dataset size: 39.38 at n=1300, 51.20 at 1000, 204.80 at 250, 512.00 at 100, and 51,200.00 at n=1 (ratio 1300/1 = 1300). Iterations per epoch = dataset/256, so the 64,000-iteration anneal point is epoch 12.60 at n=1300 (1278? no: 64000/5078.12) but epoch 16,384.00 at n=1 (64000/3.91). Main vs supplement at full data: main accuracy 1-0.425 = 0.57500 minus supplement 0.55176 = 0.02324 (2.324 points); supplement uses 200000/450000 = 0.4444 as many iterations. If annealed repeatedly at stated intervals, final rates are 0.01*10^-4 = 0.00000100 (main) vs 0.0125*10^-3 = 0.00001250 (supplement).",
        "verification_script": s2,
        "verification_stdout": o2,
        "related_flag_ids": [],
    },
    {
        "violation_type": "identification_flaw",
        "severity": "high",
        "title": "Asymptote and 'slight overfit' claims extrapolate beyond one unreplicated top segment",
        "summary": "The Figure S1 caption calls the slope between 1,000 and 1,300 examples per class nearly zero and the text says the rightmost points appear to converge to an asymptote, so accuracy would not improve significantly with much more data and overfitting is not severe. The slope does fall across segments, but the last segment still gains 0.01082 accuracy (1.082 percentage points) for only 30% more data, equal to about 2.86 percentage points per doubling on a log scale; continuing the last linear slope from 1,300 to 2,600 per class would add 0.04689. Table S1 reports a single value per dataset size with no repeated runs, error bars or fitted learning curve, so run-to-run training variation cannot be separated from a true plateau and no asymptote is estimated. A flattening last segment from single runs, measured under the supplement's fixed-step schedule, does not establish that much more data would not help or that overfitting is slight.",
        "headline": "A flattening last segment from single runs does not prove there is no gain from much more data.",
        "impact_tier": "major",
        "claim_ids": [],
        "direction": "weakens",
        "anchors": [
            anchor("and 1300 is nearly zero, indicating that the amount of overfit is slight. In this region the validation", "Supplement, Figure S1 caption", "text"),
            anchor("accuracy rises by 0.010820 from 0.54094 to 0.55176. Bottom: logarithmic axes. It is interesting to", "Supplement, Figure S1 caption", "text"),
            anchor("top subplot of Figure S1 appear to converge, or nearly converge, to an asymptote, suggesting that", "Supplement, 'How Much Does an AlexNet Architecture Overfit?'", "text"),
            anchor("validation accuracy would not improve significantly when using an AlexNet model with much more", "Supplement, 'How Much Does an AlexNet Architecture Overfit?'", "text"),
            anchor("data, and thus, that the degree of overfit is not severe.", "Supplement, 'How Much Does an AlexNet Architecture Overfit?'", "text"),
        ],
        "math_or_logic_trace": "Caption subtraction is correct: 0.55176 - 0.54094 = 0.010820. Segment gains: 250->500 = 0.09140, 500->750 = 0.03902, 750->1000 = 0.02624, 1000->1300 = 0.01082. Per doubling (gain/log2(hi/lo)): 0.09140, 0.06671, 0.06322, then 0.02859 for the last segment, i.e. 2.859 percentage points per doubling - smaller, but not negligible and not zero. Last linear slope = 0.01082/300 = 0.00003607 per example per class; times 1,300 more examples per class (1300->2600) = 0.04689. Table S1 gives one accuracy per size and the text reports no replicates, spread, or fitted asymptote model, so the extrapolation to 'much more data' has no quantified uncertainty.",
        "verification_script": s3,
        "verification_stdout": o3,
        "related_flag_ids": [],
    },
    {
        "violation_type": "table_arithmetic_error",
        "severity": "low",
        "title": "Figure S1 caption overstates 1- and 2-example accuracies tenfold",
        "summary": "Table S1 lists top-1 accuracies of 0.00379 for 1 example per class and 0.00444 for 2 examples per class. Those are 0.379% and 0.444%, whereas the Figure S1 caption says the networks 'manage to attain 3.8% or 4.4% accuracy'. The caption therefore overstates both tiny-data scores by a factor of about ten. Chance for 1,000 classes is 0.1%, so the corrected scores are about 3.8 and 4.4 times chance, not 3.8% and 4.4%. This is a localized caption error at the tiny-data end and does not by itself change the top-end points, but it misstates the values the caption highlights.",
        "headline": "The caption turns 0.38% and 0.44% accuracy into 3.8% and 4.4%.",
        "impact_tier": "minor",
        "claim_ids": [],
        "direction": "weakens",
        "anchors": [
            anchor("to attain 3.8% or 4.4% accuracy, respectively. Networks trained on {5,10,25,50,100} examples per", "Supplement, Figure S1 caption", "text"),
            anchor("2\n0.00444\n1\n0.00379", "Supplement, Table S1", "table"),
        ],
        "math_or_logic_trace": "Percent = fraction x 100. For 1/class: 0.00379 x 100 = 0.379%, not 3.8% (caption/actual = 3.8/0.379 = 10.0). For 2/class: 0.00444 x 100 = 0.444%, not 4.4% (4.4/0.444 = 9.9 with the caption's rounding). Chance = 1/1000 = 0.001 = 0.100%, so accuracy/chance = 3.79 and 4.44 respectively, matching a factor-of-ten decimal slip in the caption.",
        "verification_script": s4,
        "verification_stdout": o4,
        "related_flag_ids": [],
    },
]

# Fix accidental wording slip in ticket 2 trace before writing (keep text clean)
tickets[1]["math_or_logic_trace"] = tickets[1]["math_or_logic_trace"].replace(" (1278? no: 64000/5078.12)", " (64000/5078.12)")

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Read the supplement sections 'Training Details' and 'How Much Does an AlexNet Architecture Overfit?', Figure S1 caption and Table S1 values, and compared them with the main-text statement that the supplement indicates the extent of overfitting.",
        "Recomputed Table S1 segment gains and slopes (250-500, 500-750, 750-1000, 1000-1300) and verified the caption subtraction 0.55176-0.54094 = 0.010820 is arithmetically correct.",
        "Computed the 1,000-class chance level (0.001) and the 250-to-100 drop, the chance-level plateau at 100-5 examples per class, and the rebound and non-monotonic steps at 2 and 1 examples per class.",
        "Converted the 1- and 2-per-class Table S1 accuracies (0.00379, 0.00444) to percents and compared them with the Figure S1 caption values (3.8%, 4.4%).",
        "Computed passes over the data (epochs), iterations per epoch and anneal-point epochs for every dataset size under the fixed 200,000-iteration supplement schedule (batch 256), including ratios that do not depend on batch size.",
        "Compared the main schedule (0.01, anneal every 100,000, 450,000 iterations, 42.5% top-1 error) with the supplement schedule (0.0125, anneal after 64,000, 200,000 iterations, 0.55176 accuracy at full data).",
        "Checked forensics.json (0 flags) and the parsed Table S1 against the paper text; no replication files are present in the workspace, so the training runs themselves could not be re-executed and all checks were recomputations from the reported numbers.",
    ],
}

out = root / "analysis" / "pkt_f27896baca2e_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n")
print(f"wrote {out} with {len(tickets)} tickets")
