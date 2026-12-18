import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path("/tmp/apr-swarm-work/paper_c0caa3b4ca14/data/papers/10_48550_arxiv_1310_1531_48941dccd7")
paper_lines = (ROOT / "parsed/paper.md").read_text(encoding="utf-8").splitlines()

def q(line_no):
    s = paper_lines[line_no - 1]
    assert s == s.strip(), (line_no, repr(s))
    return s

def anchor(line_no, location, kind):
    return {
        "exact_quote": q(line_no),
        "location": location,
        "source_kind": kind,
        "file_path": "parsed/paper.md",
    }

script1 = r'''# Standalone check of Section 4.1 text against Figure 4 (left).
# Values are mean accuracy per category (percent) printed in Figure 4.
logreg_no_dropout = {"DeCAF5": 63.29, "DeCAF6": 84.30, "DeCAF7": 84.87}
logreg_dropout = {"DeCAF6": 86.08, "DeCAF7": 85.68}
svm_no_dropout = {"DeCAF5": 77.12, "DeCAF6": 84.77, "DeCAF7": 83.24}
svm_dropout = {"DeCAF6": 86.91, "DeCAF7": 85.51}

print("Dropout gains (with dropout minus without):")
for name, with_d, without_d in [
    ("LogReg", logreg_dropout, logreg_no_dropout),
    ("SVM", svm_dropout, svm_no_dropout),
]:
    for layer in ["DeCAF6", "DeCAF7"]:
        gain = with_d[layer] - without_d[layer]
        print(f"{name} {layer}: {gain:.2f} percentage points")

print("DeCAF7 minus DeCAF6:")
for name, values in [
    ("LogReg no dropout", logreg_no_dropout),
    ("LogReg with dropout", logreg_dropout),
    ("SVM no dropout", svm_no_dropout),
    ("SVM with dropout", svm_dropout),
]:
    print(f"{name}: {values['DeCAF7'] - values['DeCAF6']:.2f} percentage points")

gap = svm_no_dropout["DeCAF5"] - logreg_no_dropout["DeCAF5"]
print(f"SVM minus LogReg, DeCAF5 no dropout: {gap:.2f} percentage points")
print("Text claims dropout gains were 0-2 and DeCAF7 was about 1-2 lower than DeCAF6.")
'''

script2 = r'''# Standalone check of the winner margin printed in Figure 4 (left), Section 4.1.
import math

top = 86.91
top_spread = 0.7
runner_up = 86.08
runner_up_spread = 0.8
yang_2009 = 84.3
n_splits = 5
dropout_values = [86.08, 85.68, 86.91, 85.51]

margin = top - runner_up
print(f"Winner minus runner-up: {margin:.2f} percentage points")

se_if_sd = math.sqrt(top_spread**2 / n_splits + runner_up_spread**2 / n_splits)
print(f"If spreads are standard deviations over {n_splits} splits, unpaired SE of difference = {se_if_sd:.2f}, margin/SE = {margin / se_if_sd:.2f}")

se_if_se = math.sqrt(top_spread**2 + runner_up_spread**2)
print(f"If spreads are standard errors, SE of difference = {se_if_se:.2f}, margin/SE = {margin / se_if_se:.2f}")

print(f"Winner minus Yang et al. (2009) printed value: {top - yang_2009:.2f} percentage points")
print(f"Smallest dropout DeCAF6/DeCAF7 value minus Yang value: {min(dropout_values) - yang_2009:.2f} percentage points")
print("Figure 4 and Section 4.1 print no validation accuracies and no split-by-split paired differences.")
print("The paper also does not state what the printed +/- spreads mean or give a spread for Yang et al. (2009).")
'''

def run_script(script):
    r = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True)
    print("SCRIPT STDOUT:\n" + r.stdout)
    if r.returncode != 0:
        print("STDERR:\n" + r.stderr)
        raise SystemExit(f"script failed {r.returncode}")
    return r.stdout.strip()

stdout1 = run_script(script1)
stdout2 = run_script(script2)

fig_loc = "Section 4.1 Object recognition; Figure 4 (left)"
text_loc = "Section 4.1 Object recognition"

ticket1 = {
    "violation_type": "table_arithmetic_error",
    "severity": "low",
    "title": "Section 4.1 comparison ranges disagree with Figure 4",
    "headline": "The text describing Figure 4 gets its comparison ranges wrong.",
    "impact_tier": "minor",
    "claim_ids": ["C1", "C5"],
    "direction": "weakens",
    "summary": (
        "Section 4.1 says DeCAF7 is about 1-2 percentage points below DeCAF6 and that dropout adds 0-2 points "
        "for every combination. Figure 4 shows instead that, with logistic regression and no dropout, DeCAF7 is "
        "0.57 points higher than DeCAF6 (84.87 versus 84.30), and with dropout it is only 0.40 points lower "
        "(85.68 versus 86.08); only the support-vector-machine rows are 1.53 and 1.40 points lower. The dropout "
        "gains for the support vector machine are 2.14 points for DeCAF6 and 2.27 points for DeCAF7, above the "
        "stated 0-2 range. The same paragraph also says the two classifier types perform roughly equally well on "
        "DeCAF, yet for DeCAF5 without dropout they differ by 13.83 points (77.12 versus 63.29). Dropout does "
        "improve every tested combination and 86.91 remains the highest printed score, so this is a localized "
        "reporting error rather than a change to the main result."
    ),
    "anchors": [
        anchor(402, text_loc, "text"),
        anchor(403, text_loc, "text"),
        anchor(404, text_loc, "text"),
        anchor(405, text_loc, "text"),
        anchor(406, text_loc, "text"),
        anchor(321, fig_loc, "table"),
        anchor(322, fig_loc, "table"),
        anchor(323, fig_loc, "table"),
        anchor(326, fig_loc, "table"),
        anchor(327, fig_loc, "table"),
        anchor(329, fig_loc, "table"),
        anchor(330, fig_loc, "table"),
        anchor(331, fig_loc, "table"),
        anchor(334, fig_loc, "table"),
        anchor(335, fig_loc, "table"),
    ],
    "math_or_logic_trace": (
        "Dropout gains (with minus without): LogReg DeCAF6 86.08-84.30=1.78; LogReg DeCAF7 85.68-84.87=0.81; "
        "SVM DeCAF6 86.91-84.77=2.14; SVM DeCAF7 85.51-83.24=2.27. The tested range is therefore 0.81 to 2.27 "
        "points, not 0-2, and the two DeCAF5 dropout entries in Figure 4 are '-' (not tested), so 'each "
        "combination' can at most mean these four tested combinations. DeCAF7 minus DeCAF6: LogReg no dropout "
        "84.87-84.30=+0.57 (DeCAF7 higher); LogReg dropout 85.68-86.08=-0.40; SVM no dropout 83.24-84.77=-1.53; "
        "SVM dropout 85.51-86.91=-1.40. Thus DeCAF7 is lower by between -0.57 and 1.53 points, not about 1-2 "
        "points generally. SVM minus LogReg for DeCAF5 without dropout is 77.12-63.29=13.83 points, contradicting "
        "the unqualified roughly-equal sentence. All four dropout gains are nevertheless positive and 86.91 is "
        "still the largest printed value, so the error is localized (minor)."
    ),
    "verification_script": script1,
    "verification_stdout": stdout1,
    "related_flag_ids": [],
}

ticket2 = {
    "violation_type": "other",
    "severity": "low",
    "title": "Winner margin in Figure 4 cannot be judged from printed spreads and validation scores",
    "headline": "Readers cannot judge how far ahead the winning recipe really is.",
    "impact_tier": "minor",
    "claim_ids": ["C1"],
    "direction": "weakens",
    "summary": (
        "Figure 4 prints 86.91 +/- 0.7 for the named winner and 86.08 +/- 0.8 for the next-best recipe, but the "
        "paper never states what the +/- numbers mean. It says the winner was chosen by validation accuracy, "
        "yet it never prints those validation scores, and it gives only averages over five splits rather than "
        "split-by-split results. The winner's lead over the runner-up is 0.83 percentage points, smaller than "
        "either printed spread, so readers cannot tell from the printed results whether that specific recipe is "
        "genuinely ahead. The point-value lead over Yang et al. (2009) at 84.3 is arithmetically 2.61 points, "
        "and every dropout DeCAF6/DeCAF7 result still exceeds 84.3, so the broader comparison does not depend "
        "on this small winner margin."
    ),
    "anchors": [
        anchor(360, "Figure 4 caption; Section 4.1 Object recognition", "text"),
        anchor(361, "Figure 4 caption; Section 4.1 Object recognition", "text"),
        anchor(395, text_loc, "text"),
        anchor(396, text_loc, "text"),
        anchor(397, text_loc, "text"),
        anchor(398, text_loc, "text"),
        anchor(399, text_loc, "text"),
        anchor(326, fig_loc, "table"),
        anchor(334, fig_loc, "table"),
        anchor(345, fig_loc, "table"),
        anchor(346, fig_loc, "table"),
        anchor(410, text_loc, "text"),
    ],
    "math_or_logic_trace": (
        "Winner margin: 86.91-86.08=0.83 points. If the printed +/- values are standard deviations over the "
        "stated five splits, an unpaired standard error of the difference is sqrt(0.7^2/5+0.8^2/5)=0.48 and "
        "the margin is 1.75 such units. If they are already standard errors, the standard error of the "
        "difference is sqrt(0.7^2+0.8^2)=1.06 and the margin is 0.78 such units. That unpaired calculation is "
        "only illustrative: the same five splits were presumably used for both recipes, so a correct paired "
        "comparison needs the split-by-split differences, which are not printed. The validation accuracies "
        "behind the stated best-validation choice among the ten printed Figure 4 combinations are likewise "
        "not printed, so that choice cannot be reconstructed. By contrast 86.91-84.3=2.61 points is correct "
        "arithmetic for the Yang comparison, and the smallest dropout DeCAF6/DeCAF7 value, 85.51, still exceeds "
        "84.3 by 1.21 points; hence the missing information affects the named winner's small margin, not the "
        "direction of the Yang comparison (minor)."
    ),
    "verification_script": script2,
    "verification_stdout": stdout2,
    "related_flag_ids": [],
}

submission = {
    "new_tickets": [ticket1, ticket2],
    "checks_performed": [
        "Recomputed every Figure 4 (left) difference invoked in Section 4.1: dropout gains, DeCAF7-versus-DeCAF6 gaps, SVM-versus-LogReg gaps, and gaps to Yang et al. (2009) at 84.3 and Jarrett et al. (2009) at 65.5.",
        "Checked the headline Yang claim arithmetic: 86.91-84.30=2.61 percentage points, so the printed 2.6-point advantage is arithmetically correct; the Jarrett gap is 86.91-65.50=21.41 points.",
        "Checked the stated protocol in Section 4.1: 30 training samples per class including the background class, tested on the rest, parameters cross-validated on a 25 train/5 validation subsplit, mean accuracy per category averaged over five splits.",
        "Searched the text and Figure 4 caption for a definition of the printed +/- spreads and for the validation accuracies behind the best-validation winner claim; no definition and no validation scores were found.",
        "Computed the winner-versus-runner-up margin (86.91-86.08=0.83 points) under both possible meanings of +/- (standard deviation over five splits, or standard error) and confirmed that split-level paired differences needed for a proper test are not printed.",
        "Checked the DeCAF5 claim: DeCAF5 is 21.01 points below DeCAF6 for logistic regression without dropout (63.29 versus 84.30) and 7.65 points below for SVM without dropout (77.12 versus 84.77), supporting the decision to drop DeCAF5.",
        "Checked the one-shot statement (33.0% for SVM, trained with fixed parameters): it is presented in Section 4.1 as suggestive rather than as a precise comparison, so no separate ticket was opened for the absence of a printed spread there.",
        "Triaged forensics.json (checks run: statcheck, grim, table_math, sample_drift, p_density, retractions, prompt_injection, seeded_rng, matrix_sem; 0 flags) for C1/C5 and relied instead on independent recomputation from the printed Figure 4 values; no replication files were present in the workspace to re-run the classifiers.",
    ],
}

out = ROOT / "analysis/pkt_4b536c882d77_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"Wrote {out}")
