import json, subprocess, sys, pathlib
root = pathlib.Path("/tmp/apr-swarm-work/paper_690b7201f8b8/data/papers/arxiv_2204_04799_0fef1cf0db")
paper = (root/"parsed/paper.md").read_text()
def assert_in(s):
    assert s in paper, f"NOT FOUND: {s!r}"
    return s

script_a = r'''import math
from scipy import stats

# Values hardcoded from Table 1 (Split ImageNet-R, Average Accuracy):
# DualPrompt (buffer 0): 68.13 +/- 0.49
# DER++ (buffer 5000, strongest rehearsal row): 66.73 +/- 0.87
dual_mean, dual_pm = 68.13, 0.49
der_mean, der_pm = 66.73, 0.87
print(f"Split ImageNet-R margin DualPrompt - DER++(5000) = {dual_mean - der_mean:.2f} points")

def welch(m1, s1, m2, s2, n):
    se = math.sqrt(s1 * s1 / n + s2 * s2 / n)
    t = (m1 - m2) / se
    a = s1 * s1 / n
    b = s2 * s2 / n
    df = (a + b) ** 2 / (a * a / (n - 1) + b * b / (n - 1))
    p = 2 * stats.t.sf(abs(t), df)
    return t, df, p

for n in (3, 4, 5):
    t, df, p = welch(dual_mean, dual_pm, der_mean, der_pm, n)
    print(f"if plus-minus values are run SDs and n={n}: t={t:.3f}, df={df:.2f}, two-sided p={p:.4f}")

z = (dual_mean - der_mean) / math.sqrt(dual_pm ** 2 + der_pm ** 2)
print(f"if plus-minus values are standard errors: z={z:.3f}, two-sided p={2 * stats.norm.sf(abs(z)):.4f}")

# Contrast: Split CIFAR-100 margin vs same DER++ row (86.51 +/- 0.33 vs 83.94 +/- 0.34)
t, df, p = welch(86.51, 0.33, 83.94, 0.34, 3)
print(f"Split CIFAR-100 margin = {86.51 - 83.94:.2f} points; if SDs and n=3: t={t:.3f}, df={df:.2f}, two-sided p={p:.4f}")
'''

script_b = r'''# Table 2 reports DualPrompt additional parameters = 1.90 MB (Split CIFAR-100, ViT-B/16).
# One uncompressed RGB image at 224x224x3 bytes:
image_bytes = 224 * 224 * 3
print(f"one uncompressed 224x224 RGB image = {image_bytes} bytes ({image_bytes / 1e6:.3f} MB decimal)")
print(f"Table 2 total 1.90 MB / one raw image = {1.90e6 / image_bytes:.2f}")
print(f"if MB means MiB: {1.90 * 1024 * 1024 / image_bytes:.2f}")
print(f"one float32 image tensor = {image_bytes * 4} bytes; 1.90 MB / that = {1.90e6 / (image_bytes * 4):.2f}")

# Cross-check total from the paper's design (hardcoded): G-Prompt length 5 on 2 layers,
# E-Prompt length 20 on 3 layers for each of 10 tasks, embedding width 768, plus 10 task keys.
params = 2 * 5 * 768 + 10 * 3 * 20 * 768 + 10 * 768
print(f"prompt+key parameters from design = {params}; float32 bytes = {params * 4}; /1e6 = {params * 4 / 1e6:.5f} MB")
print(f"design float32 bytes / one raw image = {params * 4 / image_bytes:.2f}")
'''

def run_script(s):
    r = subprocess.run([sys.executable, "-c", s], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return r.stdout

out_a = run_script(script_a)
out_b = run_script(script_b)
print("---A---"); print(out_a, end="")
print("---B---"); print(out_b, end="")

ticket_a = {
    "violation_type": "other",
    "severity": "medium",
    "title": "Closest Split ImageNet-R win cannot be judged reliable because repeat-run information is missing",
    "headline": "The closest win on Split ImageNet-R is too close to call from the numbers given",
    "impact_tier": "major",
    "claim_ids": ["C1"],
    "direction": "weakens",
    "summary": "Table 1 puts DualPrompt at 68.13 plus-or-minus 0.49 on Split ImageNet-R, ahead of DER++ with a 5,000-image buffer at 66.73 plus-or-minus 0.87. That 1.40-point gap is the closest margin behind the claim that DualPrompt beats every compared method, including rehearsal methods with a large buffer. The paper never says how many independent runs were averaged, and never says whether the plus-or-minus values show the spread of the runs or the uncertainty of the average. Recalculating from the printed numbers, the 1.40-point gap would not reach the usual 5 percent cutoff with 3 runs if the plus-or-minus values are run spreads (p = 0.089), but would with 4 runs (p = 0.040); if the values are already uncertainties of the averages, p is about 0.16. So readers cannot tell from the paper whether this closest win is reliable. The much larger Split CIFAR-100 margin over the same baseline stays clear under the same recalculations, so this weakens the headline evidence rather than overturning it.",
    "anchors": [
        {
            "exact_quote": assert_in(r"Our proposed method, \method, outperforms all methods consistently, including non-rehearsal based methods and rehearsal-based methods with a large buffer size."),
            "location": "Experiments > Comparison with state-of-the-arts",
            "source_kind": "text",
            "file_path": "parsed/paper.md"
        },
        {
            "exact_quote": assert_in(r"\bf 68.13\scriptsize{$\pm$0.49}"),
            "location": "Experiments > Comparison with state-of-the-arts, Table 1, DualPrompt row, Split ImageNet-R Average Accuracy",
            "source_kind": "table",
            "file_path": "parsed/paper.md"
        },
        {
            "exact_quote": assert_in(r"66.73\scriptsize{$\pm$0.87}"),
            "location": "Experiments > Comparison with state-of-the-arts, Table 1, DER++ row with buffer 5000, Split ImageNet-R Average Accuracy",
            "source_kind": "table",
            "file_path": "parsed/paper.md"
        },
        {
            "exact_quote": assert_in(r"We train Split CIFAR-100 and 5-datasets for $5$ epochs per task and Split ImageNet-R for $50$ epochs to ensure models converge properly for each task"),
            "location": "Appendix > Experimental details",
            "source_kind": "appendix",
            "file_path": "parsed/paper.md"
        }
    ],
    "math_or_logic_trace": "1) Table 1 Split ImageNet-R: DualPrompt 68.13 +/- 0.49 (buffer 0) vs DER++ buffer 5000 66.73 +/- 0.87, the strongest rehearsal row on that dataset; margin = 68.13-66.73 = 1.40 points. 2) Full-text search of the paper finds no statement of the number of independent runs averaged and no definition of the +/- values as standard deviation, standard error, or anything else; the Appendix Experimental details paragraph gives learning rate, batch size, epochs, and prompt lengths, but not run count or plus-minus definition. 3) Welch two-sample recalculation treating plus-minus as run standard deviations: n=3 gives t=2.429, df=3.15, p=0.0893; n=4 gives t=2.804, df=4.73, p=0.0402; n=5 gives p=0.0189. Treating plus-minus as standard errors gives z=1.402, p=0.1609. The verdict on the closest margin therefore flips with information the paper does not provide. 4) Contrast check: Split CIFAR-100 margin over the same DER++ row is 86.51-83.94=2.57 points and stays clear even at n=3 as standard deviations (t=9.395, df=4.00, p=0.0007), so the omission weakens rather than overturns the overall claim. Hence impact major (evidence weakened/distorted) not critical.",
    "verification_script": script_a,
    "verification_stdout": out_a,
    "related_flag_ids": []
}

ticket_b = {
    "violation_type": "table_arithmetic_error",
    "severity": "low",
    "title": "Extra-memory caption understates the reported total by more than tenfold",
    "headline": "The extra memory needed is roughly a dozen images, not a single image",
    "impact_tier": "minor",
    "claim_ids": ["C2"],
    "direction": "weakens",
    "summary": "The introduction figure caption says the additional parameters needed by DualPrompt amount to only about the bytes of one 224 by 224 RGB image. Table 2 instead reports 1.90 MB of additional parameters for DualPrompt. One uncompressed 224 by 224 RGB image is 224 x 224 x 3 = 150,528 bytes, about 0.15 MB, so the total in Table 2 is about 12.6 times one raw image (13.2 times if MB is read as MiB). Even against a float32 image tensor, which is four times larger, the reported total is about 3.2 times larger. Rebuilding the total from the paper's own design (general prompt length 5 on 2 layers, expert prompt length 20 on 3 layers for each of 10 tasks, width 768, plus 10 task keys) gives 476,160 values, or 1,904,640 float32 bytes = 1.90 MB, matching Table 2. The caption therefore overstates the memory saving; the benchmark rankings themselves are unchanged, so this is a localized minor error.",
    "anchors": [
        {
            "exact_quote": assert_in(r"The additional parameters size required by \method is only about the bytes of one $224{\times}224$ RGB image."),
            "location": "Introduction, Figure 1 caption",
            "source_kind": "text",
            "file_path": "parsed/paper.md"
        },
        {
            "exact_quote": assert_in(r"| \bf{\method} |  | \bf 86.51\scriptsize{$\pm$0.33} | \bf 4.34 | 0 | \bf 1.90 | \bf 0.55% |"),
            "location": "Experiments > Comparison with state-of-the-arts, Table 2, DualPrompt row, Additional Parameters MB and %",
            "source_kind": "table",
            "file_path": "parsed/paper.md"
        }
    ],
    "math_or_logic_trace": "1) Caption claim: additional parameters about the bytes of one 224x224 RGB image. 2) Raw RGB bytes = 224*224*3 = 150,528 bytes = 0.150528 MB decimal. 3) Table 2 total = 1.90 MB. Ratios: 1.90e6/150528 = 12.62; using MiB, 1.90*1048576/150528 = 13.24; against a float32 image tensor (602,112 bytes), 1.90e6/602112 = 3.16. None is about one image. 4) Independent cross-check from design hardcoded in script: 2*5*768 (G-Prompt, 2 layers) + 10*3*20*768 (E-Prompts, 3 layers, 10 tasks) + 10*768 (task keys) = 476,160 parameters; x4 bytes = 1,904,640 bytes = 1.90464 MB, matching Table 2's 1.90 MB and confirming the caption, not Table 2, is the erroneous side. Impact minor: localized caption arithmetic, no effect on accuracy rankings or Diff.",
    "verification_script": script_b,
    "verification_stdout": out_b,
    "related_flag_ids": []
}

submission = {
    "new_tickets": [ticket_a, ticket_b],
    "clean_audit_summary": None,
    "checks_performed": [
        "Recomputed every Diff value in Table 2 (Upper-Bound minus Method Accuracy): SupSup 80.41-28.34=52.07, DualNet 40.27, RPSNet 11.81, DynaER/ResNet18 5.77, DynaER/ResNet152 88.54-71.01=17.53, L2P 90.85-83.86=6.99, DualPrompt 90.85-86.51=4.34; all match the printed Diff column to 0.01.",
        "Checked Table 1 bolding and rankings: among non-upper-bound rows DualPrompt has the highest Average Accuracy and lowest Forgetting on both Split CIFAR-100 (86.51, 5.16) and Split ImageNet-R (68.13, 4.68); no rehearsal row at buffer 1000 or 5000 exceeds it on either dataset in mean terms.",
        "Computed headline margins: DualPrompt minus DER++ at buffer 5000 = 2.57 points on Split CIFAR-100 and 1.40 points on Split ImageNet-R; DualPrompt minus L2P = 2.65 and 6.56 points, which round to the paper's stated 3%-7% margin range.",
        "Checked buffer-size percentages stated in the text: 5000/50000 = 10.0% of the Split CIFAR-100 training set and 5000/24000 = 20.83% of the Split ImageNet-R training set, consistent with the stated 10% and >20%.",
        "Rebuilt Table 2 additional-parameter totals from the paper's design (prompt lengths 5 and 20, G-Prompt on 2 layers, E-Prompt on 3 layers for 10 tasks, width 768, task keys): DualPrompt 476,160 parameters = 1.90464 MB at float32, matching the printed 1.90 MB / 0.55%; L2P cross-check 483,840 parameters = 1.93536 MB, matching 1.94 MB / 0.56%.",
        "Checked implied backbone sizes from the MB and % columns of Table 2 for internal consistency within rounding (ViT-B/16 about 345-346 MB, ResNet18 about 45-46 MB, ResNet152 about 232 MB).",
        "Searched the full text for the number of independent runs, any definition of the plus-minus values as standard deviation or standard error, and any significance test; none is stated, which grounds the Split ImageNet-R reliability ticket, with Welch recalculations at n=3, 4, 5 and under a standard-error reading.",
        "Reviewed the deterministic forensics file (0 flags) and dismissed the Table 1 multirow span counts (6-row spans over 5 listed rehearsal methods at buffer 1000 and 5000) as typesetting only, with no effect on any reported number, so no ticket was opened for it.",
        "Verified text statements tied to Table 2 (DynaER on ResNet18 needs buffer 2000 and 43.8% additional parameters; DualPrompt Diff 4.34 is the smallest Diff in the table) against the printed rows; both match.",
        "Checked the introduction caption claim that additional parameters equal about one 224x224 RGB image against Table 2's 1.90 MB total and against a from-design parameter count; the caption is off by a factor of about 12.6 in raw bytes, grounding the minor ticket."
    ]
}

out = root/"analysis/pkt_0875572bcc17_submission.json"
out.write_text(json.dumps(submission, indent=2))
print(f"wrote {out}")
