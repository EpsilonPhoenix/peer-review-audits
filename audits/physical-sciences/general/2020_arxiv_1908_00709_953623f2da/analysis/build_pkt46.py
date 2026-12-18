import json, subprocess, sys, pathlib

ws = pathlib.Path("/tmp/apr-swarm-work/paper_5c700e71e485/data/papers/arxiv_1908_00709_953623f2da")
out_path = ws / "analysis/pkt_46b7e5b8b930_submission.json"

script1 = r'''# Table 4 (ImageNet) accuracy transcription check.
# Survey accuracies are hardcoded from Table 4 rows in the survey.
# Original error rates are hardcoded from the cited original papers:
#   ResNet-152: He et al. Table 4 single-model/single-crop errors 19.38 (top-1), 4.49 (top-5)
#   PyramidNet-200 (alpha=450, 116.4M params, 320x320 crop): Han et al. Table 5 errors 19.2 (top-1), 4.7 (top-5)
#   SENet-154: Hu et al. Table IX errors 18.68 (top-1), 4.47 (top-5)
#   DARTS (searched on CIFAR-10): Liu et al. Table 3 errors 26.7 (top-1), 8.7 (top-5)
# Accuracy = 100 - error rate.
rows = [
    ("ResNet-152", 70.62, 19.38, 95.51, 4.49),
    ("PyramidNet-200 alpha=450", 70.8, 19.2, 95.3, 4.7),
    ("SENet-154", 71.32, 18.68, 95.53, 4.47),
    ("DARTS", 73.3, 26.7, 81.3, 8.7),
]
for name, s_top1, e_top1, s_top5, e_top5 in rows:
    c_top1 = 100.0 - e_top1
    c_top5 = 100.0 - e_top5
    print(f"{name}: top-1 survey {s_top1:.2f} vs corrected {c_top1:.2f} diff {s_top1 - c_top1:+.2f}; top-5 survey {s_top5:.2f} vs corrected {c_top5:.2f} diff {s_top5 - c_top5:+.2f}")
# DenseNet-201 parameter count: Huang et al. text states a DenseNet-201 has 20M parameters.
print(f"DenseNet-201 params: survey 76.35M vs original 20M ratio {76.35 / 20:.2f}")
'''

script2 = r'''# Cross-table GPU Days check (Table 3 = CIFAR-10, Table 4 = ImageNet).
# Values hardcoded from the survey tables.
# The survey text states the search time for both datasets is the same
# because most methods search on CIFAR-10 and transfer to ImageNet.
path_level_t3 = 200.0    # Table 3, Path-level EAS GPU Days
path_level_t4 = 8.3      # Table 4, Path-level EAS GPU Days
pc_darts_t3 = 0.1        # Table 3, PC-DARTS GPU Days (1 x 1080Ti)
pc_darts_t4 = 3.8        # Table 4, PC-DARTS GPU Days (8 x V100)
print(f"Path-level EAS: Table3 {path_level_t3} vs Table4 {path_level_t4} ratio {path_level_t3 / path_level_t4:.2f}; 8.3 GPU-days x 24 = {8.3 * 24:.1f} GPU-hours")
print(f"PC-DARTS: Table3 {pc_darts_t3} vs Table4 {pc_darts_t4} ratio {pc_darts_t4 / pc_darts_t3:.2f}")
'''

script3 = r'''# Table 4 hardware comparability audit.
# The three lists below hardcode, in row order, the "#GPUs", "GPU Days" and
# "#Params (Millions)" entries for all 46 data rows of Table 4 exactly as printed.
ngpus = ['-', '-', '-', '-', '-', '-', '450 K40', '200', '450 K40', '-', '500 P100', '500 P100', '32 1080Ti', '-', '-', '-', '-', '-', '-', '-', '-', '-', '-', '-', '1', '-', '-', '1', '-', '-', '-', '-', '4 Titan X', '1 1080Ti', '8 V100', '-', '8 V100', '-', '-', '-', '-', '200', '-', '-', '-', '-']
gpu_days = ['-', '-', '-', '-', '-', '17', '3150', '300', '3150', '1', '2000', '2000', '96', '8.3', '8.3', '8.3', '1666', '-', '-', '0.8', '4', '0.8', '0.3', '1.8', '0.17', '1.5', '-', '0.2', '216', '-', '-', '0.3', '17.5', '0.25', '3.8', '2.7', '25', '225', '225', '0.84', '4', '8.3', '-', '-', '740', '0.4']
params = ['230', '116.4', '-', '76.35', '6.9', '-', '6.4', '-', '155.3', '6.5', '5.3', '88.9', '91', '-', '-', '-', '5.2', '5.3', '66', '3.41', '4.7', '4.9', '4.9', '5.4', '4.4', '4.3', '-', '3.9', '5.5', '7.7', '5.9', '4.9', '-', '5.4', '5.3', '-', '-', '5.1', '86.1', '6.1', '6.32', '-', '7.7', '5.36', '-', '5.1']
n = len(ngpus)
print(f"total Table 4 data rows: {n}")
print(f"rows missing #GPUs entry: {sum(1 for x in ngpus if x == '-')} ({sum(1 for x in ngpus if x == '-') / n * 100:.1f}%)")
print(f"rows missing GPU Days entry: {sum(1 for x in gpu_days if x == '-')}")
print(f"rows missing #Params entry: {sum(1 for x in params if x == '-')}")
named = sorted({t for t in ['K40', 'P100', '1080Ti', 'Titan X', 'V100'] if any(t in x for x in ngpus)})
print(f"named GPU types among rows that specify hardware: {named}")
'''

script4 = r'''# Scale confounding check within Table 4.
# Each pair is the small and large variant of the same searched cell from the
# same study, listed side by side in Table 4. Values hardcoded from Table 4:
# (name, small params in millions, large params in millions,
#  small top-1 %, large top-1 %, GPU Days listed for both variants)
pairs = [
    ("NASNet-A", 5.3, 88.9, 74.0, 82.7, 2000),
    ("PNAS-5", 5.1, 86.1, 74.2, 82.9, 225),
    ("AmoebaNet-C", 6.4, 155.3, 75.7, 83.1, 3150),
]
for name, p_small, p_large, a_small, a_large, days in pairs:
    print(f"{name}: params {p_small}M -> {p_large}M (x{p_large / p_small:.2f}), top-1 {a_small:.1f}% -> {a_large:.1f}% (+{a_large - a_small:.1f} points), GPU Days {days} for both variants")
'''

def run(script):
    p = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(p.stderr)
    return p.stdout

def anchor(q, loc, kind):
    paper = (ws / "parsed/paper.md").read_text(encoding="utf-8")
    assert q in paper, q[:80]
    return {"exact_quote": q, "location": loc, "source_kind": kind}

tickets = [
    {
        "violation_type": "citation_misrepresentation",
        "severity": "high",
        "title": "Four Table 4 accuracies are exactly 10 points too low; DenseNet-201 size is nearly four times too large",
        "headline": "Four ImageNet accuracy figures in Table 4 are exactly 10 points too low, and one model-size figure is nearly four times too large.",
        "impact_tier": "major",
        "claim_ids": ["C2", "C5"],
        "direction": "weakens",
        "summary": "Table 4 understates ResNet-152 top-1 accuracy (70.62% instead of 80.62%), PyramidNet top-1 (70.8% instead of 80.8%), SENet-154 top-1 (71.32% instead of 81.32%), and DARTS top-5 (81.3% instead of 91.3%) by exactly 10.00 points each time, while the matching companion accuracy in each row is correct. The same row set also lists DenseNet-201 as 76.35 million parameters, although the original DenseNet paper states DenseNet-201 has 20 million parameters. These are not rounding differences: each correct value is simply 100 minus the error rate reported in the original paper, and in three rows the survey's own top-5 figure confirms which original protocol was used. Readers comparing manually designed baselines with searched models, or DARTS with neighbouring methods, are misled by 10-point gaps that do not exist.",
        "anchors": [
            anchor("| ResNet-152 \\cite{resnet} | CVPR16 | 230 | 70.62/95.51 | - | - |  |", "Table 4 (ImageNet performance comparison), ResNet-152 row", "table"),
            anchor("| PyramidNet \\cite{pyramidnet} | CVPR17 | 116.4 | 70.8/95.3 | - | - |  |", "Table 4 (ImageNet performance comparison), PyramidNet row", "table"),
            anchor("| SENet-154 \\cite{senet} | CVPR17 | - | 71.32/95.53 | - | - |  |", "Table 4 (ImageNet performance comparison), SENet-154 row", "table"),
            anchor("| DenseNet-201 \\cite{densenet} | CVPR17 | 76.35 | 78.54/94.46 | - | - |  |", "Table 4 (ImageNet performance comparison), DenseNet-201 row", "table"),
            anchor("| DARTS (searched on CIFAR-10)\\cite{darts_liu18} | ICLR19 | 4.7 | 73.3/81.3 | 4 | - |  |", "Table 4 (ImageNet performance comparison), DARTS row", "table"),
        ],
        "math_or_logic_trace": "Convert each original paper's single-model/single-crop error rates to accuracies (accuracy = 100 - error). ResNet-152: errors 19.38/4.49 give 80.62/95.51; the survey prints 70.62/95.51, i.e. top-1 is exactly 10.00 low and top-5 is exact. PyramidNet-200 with 116.4M parameters (the variant matching the survey's parameter count) at the 320x320 crop: errors 19.2/4.7 give 80.8/95.3; the survey prints 70.8/95.3, again top-1 exactly 10.00 low. SENet-154: errors 18.68/4.47 give 81.32/95.53; the survey prints 71.32/95.53, top-1 exactly 10.00 low. DARTS transferred to ImageNet: errors 26.7/8.7 give 73.3/91.3; the survey prints 73.3/81.3, top-5 exactly 10.00 low. The exact -10.00 pattern with the companion figure correct in every row rules out a different evaluation protocol. Separately, 76.35/20 = 3.82, so the DenseNet-201 parameter count is overstated by a factor of about 3.8. Internal corroboration: within Table 4 the top-5 minus top-1 gaps for these rows are 24.89, 24.50, 24.21 and 8.00 points, versus a median gap of about 17.1 points across all rows reporting both figures.",
        "verification_script": script1,
        "verification_stdout": run(script1),
        "related_flag_ids": [],
    },
    {
        "violation_type": "table_arithmetic_error",
        "severity": "medium",
        "title": "Same-method GPU Days disagree by 24x and 38x between Tables 3 and 4, contradicting the stated reason for sharing them",
        "headline": "The same search-cost numbers disagree wildly between the CIFAR-10 and ImageNet tables, contradicting the claim that search time is the same for both.",
        "impact_tier": "major",
        "claim_ids": ["C2", "C5"],
        "direction": "weakens",
        "summary": "The text justifies using one search cost for both datasets by stating that most methods search on CIFAR-10 and transfer the architecture to ImageNet, so the search time for both datasets is the same. Yet Path-level EAS is listed at 200 GPU Days in the CIFAR-10 table and 8.3 GPU Days in the ImageNet table, and PC-DARTS at 0.1 GPU Days on one 1080Ti in one table versus 3.8 GPU Days on eight V100 cards in the other. At least one entry in each pair must be wrong (for Path-level EAS the factor is 24.1, essentially the hours-per-day conversion, suggesting an hours-versus-days unit mix-up). Because Table 4's efficiency ranking is built from these numbers, readers cannot tell which costs are trustworthy.",
        "anchors": [
            anchor("as most NAS methods first search for the neural architecture based on a small dataset (CIFAR-10), and then transfer the architecture to a larger dataset (ImageNet), the search time for both datasets is the same.", "NAS Performance Comparison section, paragraph introducing Tables 3 and 4", "text"),
            anchor("| Path-level EAS \\cite{path_level_nm} | ICML18 | 5.7 | 97.01 | 200 | - |  |", "Table 3 (CIFAR-10 performance comparison), Path-level EAS row", "table"),
            anchor("| Path-level EAS\\cite{path_level_nm} | ICML18 | - | 74.6/91.9 | 8.3 | - |  |", "Table 4 (ImageNet performance comparison), Path-level EAS row", "table"),
            anchor("| PC-DARTS+c/o \\cite{xu2019pcdarts} | CVPR20 | 3.6 | 97.43 | 0.1 | 1 1080Ti |  |", "Table 3 (CIFAR-10 performance comparison), PC-DARTS row", "table"),
            anchor("| PC-DARTS \\cite{xu2019pcdarts} | CVPR20 | 5.3 | 75.8/92.7 | 3.8 | 8 V100 |  |", "Table 4 (ImageNet performance comparison), PC-DARTS row", "table"),
        ],
        "math_or_logic_trace": "Path-level EAS: 200 / 8.3 = 24.10, and 8.3 x 24 = 199.2, i.e. the two entries differ by almost exactly the hours-in-a-day factor, consistent with 200 GPU-hours having been entered as GPU Days in one table. PC-DARTS: 3.8 / 0.1 = 38.0, with different hardware (1 x 1080Ti versus 8 x V100) and no explanation. Both pairs contradict the survey's own premise that the search time is the same for the CIFAR-10 and ImageNet tables, so under the survey's definitions at least one value in each pair is incorrect. Most other shared methods (for example DARTS, GDAS, P-DARTS, AmoebaNet) do carry identical GPU Days across the two tables, which confirms that sharing was the intended convention and these two are anomalies.",
        "verification_script": script2,
        "verification_stdout": run(script2),
        "related_flag_ids": [],
    },
    {
        "violation_type": "identification_flaw",
        "severity": "high",
        "title": "GPU Days treats days on very different graphics cards as equal, and most Table 4 rows do not even report the hardware",
        "headline": "The search-cost metric treats a day on an old graphics card as equal to a day on a much faster one, and most rows do not even say which card was used.",
        "impact_tier": "major",
        "claim_ids": ["C2", "C5"],
        "direction": "weakens",
        "summary": "To compare efficiency across studies, the survey defines GPU Days as the number of graphics cards multiplied by the number of days, while acknowledging that card types vary. That arithmetic cannot normalise performance: one day on a 450-card K40 cluster entry, a P100, a 1080Ti, a Titan X or a V100 are counted as equivalent, even though these cards differ greatly in speed. Worse, 33 of the 46 Table 4 rows (72%) do not report the number of cards at all, and 12 rows omit GPU Days and 12 omit parameter counts, so for most rows a reader cannot even begin a like-for-like efficiency comparison. The survey's later fairness caveat mentions training hyperparameters and data augmentation, but not this hardware problem, yet the text still draws efficiency conclusions from the raw GPU Days ordering.",
        "anchors": [
            anchor("As the number and types of GPUs used vary for different studies, we use GPU Days to approximate the efficiency", "NAS Performance Comparison section, definition of the efficiency index", "text"),
            anchor("GPU Days=N \\times D", "NAS Performance Comparison section, GPU Days equation", "text"),
            anchor("where $N$ represents the number of GPUs", "NAS Performance Comparison section, GPU Days equation", "text"),
            anchor("The dash (-) indicates that the corresponding information is not provided in the original paper.", "Table 4 caption (ImageNet performance comparison)", "table"),
            anchor("the results of different methods are obtained under different settings, such as training-related hyperparameters (e.g., batch size and training epochs) and data augmentation (e.g., Cutout \\cite{cutout})", "NAS-Bench Dataset subsection, fairness caveat", "text"),
            anchor("| AmoebaNet-C(N=6,F=228)\\cite{amoebanet} | AAAI19 | 155.3 | 83.1/96.3 | 3,150 | 450 K40 |  |", "Table 4 (ImageNet performance comparison), AmoebaNet-C large row", "table"),
            anchor("| PC-DARTS \\cite{xu2019pcdarts} | CVPR20 | 5.3 | 75.8/92.7 | 3.8 | 8 V100 |  |", "Table 4 (ImageNet performance comparison), PC-DARTS row", "table"),
        ],
        "math_or_logic_trace": "GPU Days = N x D contains no hardware-capability term, so the metric implicitly assumes one K40-day, one P100-day, one 1080Ti-day, one Titan X-day and one V100-day deliver equal computation; Table 4 itself lists all five named types (plus many unspecified entries). Counting the printed Table 4 entries: 33 of 46 rows show a dash for the number of graphics cards (71.7%), 12 show a dash for GPU Days, and 12 show a dash for parameter count. Hence even the inputs needed to detect the hardware problem are absent for most rows, and orderings such as SGAS 0.25 GPU Days on one 1080Ti versus PC-DARTS 3.8 GPU Days on eight V100 cards versus GDAS 0.17 GPU Days on one unspecified card are not like-for-like efficiency comparisons. The fairness caveat in the NAS-Bench subsection covers hyperparameters and augmentation only, so it does not cure this defect in the efficiency conclusion drawn earlier in the same section.",
        "verification_script": script3,
        "verification_stdout": run(script3),
        "related_flag_ids": [],
    },
    {
        "violation_type": "identification_flaw",
        "severity": "medium",
        "title": "Table 4's largest accuracy gains come from scaling the final model 17-24x at identical search cost, which the text never separates from the search method",
        "headline": "In Table 4 the biggest accuracy gains come from making the final model 17 to 24 times larger at identical search cost, not from the search method alone.",
        "impact_tier": "major",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "summary": "Three studies appear in Table 4 as a small and a large variant of the same searched cell. In each case both variants carry exactly the same GPU Days, yet the large variant has 17 to 24 times as many parameters and scores 7.4 to 8.7 points higher top-1 accuracy (NASNet-A, PNAS-5 and AmoebaNet-C). This shows that GPU Days in the table is the cost of searching for a reusable cell, not the cost of producing the final model, and that the accuracy differences between rows are dominated by how large the final model was scaled up. The text's conclusion that newer gradient-based methods achieve state-of-the-art results at a fraction of the cost is drawn without conditioning on final model size, so part of what looks like a methods ranking is really a model-size ranking.",
        "anchors": [
            anchor("| NASNet-A(4@1056) | ICLR17 | 5.3 | 74.0/91.6 | 2,000 | 500 P100 |  |", "Table 4 (ImageNet performance comparison), NASNet-A small row", "table"),
            anchor("| NASNet-A(6@4032) | ICLR17 | 88.9 | 82.7/96.2 | 2,000 | 500 P100 |  |", "Table 4 (ImageNet performance comparison), NASNet-A large row", "table"),
            anchor("| PNAS-5(N=3,F=54)\\cite{pnas_liu18} | ECCV18 | 5.1 | 74.2/91.9 | 225 | - |  |", "Table 4 (ImageNet performance comparison), PNAS-5 small row", "table"),
            anchor("| PNAS-5(N=4,F=216)\\cite{pnas_liu18} | ECCV18 | 86.1 | 82.9/96.2 | 225 | - |  |", "Table 4 (ImageNet performance comparison), PNAS-5 large row", "table"),
            anchor("| AmoebaNet-C(N=4,F=50)\\cite{amoebanet} | AAAI19 | 6.4 | 75.7/92.4 | 3,150 | 450 K40 |  |", "Table 4 (ImageNet performance comparison), AmoebaNet-C small row", "table"),
            anchor("| AmoebaNet-C(N=6,F=228)\\cite{amoebanet} | AAAI19 | 155.3 | 83.1/96.3 | 3,150 | 450 K40 |  |", "Table 4 (ImageNet performance comparison), AmoebaNet-C large row", "table"),
            anchor("We also observe that gradient descent-based architecture optimization methods can substantially reduce the computational resource consumption for searching, and achieve SOTA results.", "NAS Performance Comparison section, paragraph introducing Tables 3 and 4", "text"),
        ],
        "math_or_logic_trace": "Within-study scaled pairs from Table 4: NASNet-A grows from 5.3M to 88.9M parameters (x16.77) and 74.0% to 82.7% top-1 (+8.7 points) at the same listed 2,000 GPU Days; PNAS-5 grows 5.1M to 86.1M (x16.88), 74.2% to 82.9% (+8.7 points) at the same 225 GPU Days; AmoebaNet-C grows 6.4M to 155.3M (x24.27), 75.7% to 83.1% (+7.4 points) at the same 3,150 GPU Days. Identical search cost with 17-24x size and 7-9 points of accuracy proves that (a) GPU Days measures the shared cell search, not production of the final scaled model, and (b) final-model scale alone moves accuracy by more than the entire spread among the small (~5M parameter) methods in the table, whose top-1 values cluster roughly between 72% and 78%. Any accuracy-versus-cost reading that does not condition on parameter count therefore confounds search-algorithm quality with final model size.",
        "verification_script": script4,
        "verification_stdout": run(script4),
        "related_flag_ids": [],
    },
]

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Read the NAS Performance Comparison and NAS-Bench Dataset sections and the full Table 4 (46 data rows) with its caption, plus Table 3 for cross-table consistency.",
        "Cross-checked the ResNet-152, PyramidNet, SENet-154, DARTS and DenseNet-201 entries in Table 4 against the error rates and parameter statements in the original cited papers (accuracy = 100 - error rate), finding exact -10.00-point discrepancies and a 3.82x parameter-count discrepancy.",
        "Computed top-5 minus top-1 gaps for all Table 4 rows reporting both figures (median about 17.1 points) and flagged the four outlying rows (gaps 24.89, 24.50, 24.21 and 8.00).",
        "Matched every method appearing in both Tables 3 and 4 and compared their GPU Days entries, finding Path-level EAS (200 vs 8.3, ratio 24.1) and PC-DARTS (0.1 vs 3.8, ratio 38) contradicting the text's same-search-time premise.",
        "Recounted Table 4 missing entries: 33 of 46 rows lack a #GPUs entry, 12 lack GPU Days, 12 lack parameter counts and 8 lack top-5 accuracy; named hardware types are K40, P100, 1080Ti, Titan X and V100.",
        "Checked identical-GPU-Days variant pairs (NASNet-A, PNAS-5, AmoebaNet-C) and computed parameter scaling factors (x16.8, x16.9, x24.3) against their top-1 gains (+8.7, +8.7, +7.4 points).",
        "Verified that the gradient-descent rows' headline cost-reduction direction (fractions of a GPU day versus thousands for early methods) is supported for the consistently reported exemplars, so no critical (conclusion-breaking) ticket was opened.",
        "Reviewed forensics.json (0 deterministic flags) and confirmed each ticket above is grounded in verbatim Table 4/Table 3 rows or section text, with a standalone hardcoded verification script.",
    ],
}

out_path.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote", out_path)
for t in tickets:
    print("---", t["title"][:60])
    print(t["verification_stdout"], end="")
