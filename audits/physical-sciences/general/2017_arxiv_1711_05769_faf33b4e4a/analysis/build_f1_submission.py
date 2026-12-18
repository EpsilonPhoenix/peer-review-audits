import json, pathlib, subprocess, sys

root = pathlib.Path("/tmp/apr-swarm-work/paper_40d5fe6beafb/data/papers/arxiv_1711_05769_faf33b4e4a")

def anchor(quote, location, kind, path):
    text = (root / path).read_text()
    assert quote in text, f"ANCHOR NOT FOUND in {path}: {quote!r}"
    return {"exact_quote": quote, "location": location, "source_kind": kind, "file_path": path}

def run_script(script):
    r = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return r.stdout.strip()

# ---------- Ticket 1: Places365 joint-training selective superiority ----------
script1 = '''# Hardcoded from the Places365 results table (Experiments and Results).
# ImageNet top-1: joint 33.49, pruning 0.75 = 30.87, individual 28.42
# Places365 top-1: joint 45.98, pruning 0.75 = 46.99, individual 46.35
# ImageNet top-5: joint 12.25, pruning 0.75 = 10.93
# Places365 top-5: joint 15.59, pruning 0.75 = 16.24, individual 16.14
joint_top1 = {"ImageNet": 33.49, "Places365": 45.98}
pruning_top1 = {"ImageNet": 30.87, "Places365": 46.99}
joint_top5 = {"ImageNet": 12.25, "Places365": 15.59}
pruning_top5 = {"ImageNet": 10.93, "Places365": 16.24}
for task in joint_top1:
    print(f"{task} top-1: pruning minus joint = {pruning_top1[task] - joint_top1[task]:.2f} pp")
    print(f"{task} top-5: pruning minus joint = {pruning_top5[task] - joint_top5[task]:.2f} pp")
print(f"mean top-1 across both tasks: joint = {sum(joint_top1.values())/2:.3f}, pruning = {sum(pruning_top1.values())/2:.3f}, pruning minus joint = {(sum(pruning_top1.values())-sum(joint_top1.values()))/2:.3f} pp")
print(f"mean top-5 across both tasks: joint = {sum(joint_top5.values())/2:.3f}, pruning = {sum(pruning_top5.values())/2:.3f}, pruning minus joint = {(sum(pruning_top5.values())-sum(joint_top5.values()))/2:.3f} pp")
'''

# ---------- Ticket 2: within 1-2 points claim ----------
script2 = '''# Hardcoded from the additional-networks table (Experiments and Results):
# (pruning error, individual-network error) for each architecture and dataset.
data = {
    "VGG-16-BN": {"ImageNet": (27.18, 26.63), "CUBS": (21.89, 19.83), "Cars": (14.57, 13.29), "Flowers": (7.45, 6.04)},
    "ResNet-50": {"ImageNet": (24.29, 23.84), "CUBS": (21.13, 19.56), "Cars": (13.75, 12.99), "Flowers": (7.10, 8.50)},
    "DenseNet-121": {"ImageNet": (25.60, 25.56), "CUBS": (21.84, 19.72), "Cars": (15.55, 13.15), "Flowers": (7.71, 8.02)},
}
gaps = []
for arch, tasks in data.items():
    for dataset, (pruning, individual) in tasks.items():
        gap = pruning - individual
        gaps.append(gap)
        print(f"{arch} {dataset}: pruning minus individual = {gap:.2f} pp")
within = sum(1 for g in gaps if round(g, 2) <= 2.00)
exceeding = [round(g, 2) for g in gaps if round(g, 2) > 2.00]
print(f"within 2.00 pp: {within} of {len(gaps)} cases")
print(f"exceeding 2.00 pp: {exceeding}")
print(f"largest gap = {max(gaps):.2f} pp")
'''

# ---------- Ticket 3: ideal packed mask sizes ----------
script3 = '''# Hardcoded sizes (MB) from the Places365 table and the additional-networks table.
# One shared trunk plus task heads: classifier-only/joint size here is the base size.
# For the four-task architectures, (individual total - classifier-only size) / 3
# recovers one trunk, because the classifier-only model has 1 trunk with all heads
# and the individual total has 4 trunks with the same heads.
# Places365 uses the same VGG-16 trunk, stated in the paper as 537 MB.
# A parameter is 4 bytes, so an ideal mask of b bits per parameter is trunk*b/32 MB,
# and a 1-byte-per-parameter mask is trunk/4 MB.
places = {"base_mb": 559, "table_mb": 576, "trunk_mb": 537.0, "bits": 1}
places_ideal = places["trunk_mb"] * places["bits"] / 32
places_byte = places["trunk_mb"] / 4
places_practical = places["base_mb"] + places_byte
print(f"Places365: ideal {places['bits']}-bit mask = {places_ideal:.2f} MB, byte mask = {places_byte:.2f} MB, practical total >= {places_practical:.2f} MB vs table {places['table_mb']} MB, undercount >= {places_practical - places['table_mb']:.2f} MB")
other = {
    "VGG-16-BN": (562, 595, 2173),
    "ResNet-50": (107, 112, 389),
    "DenseNet-121": (34, 36, 119),
}
for name, (base_mb, table_mb, individual_mb) in other.items():
    trunk_mb = (individual_mb - base_mb) / 3
    ideal_mb = trunk_mb * 2 / 32
    byte_mb = trunk_mb / 4
    practical_mb = base_mb + byte_mb
    print(f"{name}: trunk = {trunk_mb:.2f} MB, ideal 2-bit mask = {ideal_mb:.2f} MB, byte mask = {byte_mb:.2f} MB, practical total >= {practical_mb:.2f} MB vs table {table_mb} MB, undercount >= {practical_mb - table_mb:.2f} MB")
'''

tickets = []

tickets.append({
    "violation_type": "other",
    "severity": "medium",
    "title": "Joint-training comparison for Places365 highlights only ImageNet, where joint training is worse",
    "headline": "The joint-training comparison mentions only the task where joint training loses, not the task where it wins",
    "impact_tier": "major",
    "claim_ids": ["C3"],
    "direction": "weakens",
    "anchors": [
        anchor("We also show that our method is superior to joint training when adding the large-scale Places365",
               "Introduction, claim of superiority to joint training for Places365", "text", "raw/latex/introduction.tex"),
        anchor("we achieve top-1 error within 0.64\\% and top-5 error within 0.10\\% of an individually trained network.",
               "Experiments and Results, Adding another large-scale dataset task paragraph", "text", "raw/latex/results.tex"),
        anchor("By contrast, the jointly trained baseline obtains performance much worse than an individual network for ImageNet (33.49\\% v/s 28.42\\% top-1 error).",
               "Experiments and Results, Adding another large-scale dataset task paragraph", "text", "raw/latex/results.tex"),
        anchor(r"\multirow{2}{*}{ImageNet} & 33.49 & 29.33 & 30.87 & 28.42",
               "Experiments and Results, Places365 results table (table:results_places), ImageNet row", "table", "raw/latex/results.tex"),
        anchor(r"\multirow{2}{*}{Places365} & 45.98 & 47.44 & 46.99 & 46.35",
               "Experiments and Results, Places365 results table (table:results_places), Places365 row", "table", "raw/latex/results.tex"),
        anchor("& (15.59) & (16.67) & (16.24) & (16.14)",
               "Experiments and Results, Places365 results table (table:results_places), top-5 row", "table", "raw/latex/results.tex"),
    ],
    "summary": "The introduction claims overall superiority to joint training for Places365, and the results text contrasts the methods only on ImageNet, where the jointly trained network is much worse (33.49% top-1 error versus 30.87% for the 75% pruned network). The same table shows the opposite ordering on Places365 itself: the jointly trained network has lower top-1 error than the pruned network (45.98% versus 46.99%) and lower top-5 error (15.59% versus 16.24%), and it is also slightly better than the individual Places365 network on both measures. Averaging the two tasks equally still favours pruning (by about 0.81 points top-1 and 0.34 points top-5), but the paper gives no task weighting, so an unqualified superiority claim is unsupported: on the newly added Places365 task, joint training wins. The close-to-individual Places365 result and the smaller ImageNet loss than joint training remain, so this distorts the comparison rather than overturning the main Places365 numbers.",
    "math_or_logic_trace": "Places365 top-1: pruning minus joint = 46.99-45.98 = +1.01 points (joint better); top-5: 16.24-15.59 = +0.65 points (joint better). ImageNet top-1: 30.87-33.49 = -2.62 points (pruning better); top-5: 10.93-12.25 = -1.32 points (pruning better). Equal-weight means: top-1 joint (33.49+45.98)/2 = 39.735 versus pruning (30.87+46.99)/2 = 38.930, a 0.805-point pruning advantage on average; top-5 joint 13.920 versus pruning 13.585, a 0.335-point advantage. The sign therefore depends on the task, and no weighting in the paper turns the Places365-task loss into a win.",
    "verification_script": script1,
    "verification_stdout": run_script(script1),
    "related_flag_ids": [],
})

tickets.append({
    "violation_type": "table_arithmetic_error",
    "severity": "low",
    "title": "Three of twelve other-architecture results are more than 2 points from separate networks",
    "headline": "Three of the twelve new-architecture results miss the text's within 1-2 point closeness claim",
    "impact_tier": "minor",
    "claim_ids": ["C4"],
    "direction": "weakens",
    "anchors": [
        anchor("In almost all cases, we obtain errors within 1-2\\% of the best case scenario of one network per task.",
               "Experiments and Results, Extension to other networks paragraph", "text", "raw/latex/results.tex"),
        anchor(r"\multirow{2}{*}{ImageNet} & 26.63 & 27.18 & 26.63",
               "Experiments and Results, additional-networks table (table:other_results), VGG-16-BN ImageNet row", "table", "raw/latex/results.tex"),
        anchor("CUBS & 35.26 & 21.89 & 19.83",
               "Experiments and Results, additional-networks table (table:other_results), VGG-16-BN CUBS row", "table", "raw/latex/results.tex"),
        anchor("Stanford Cars & 57.21 & 14.57 & 13.29",
               "Experiments and Results, additional-networks table (table:other_results), VGG-16-BN Stanford Cars row", "table", "raw/latex/results.tex"),
        anchor("Flowers & 21.79 & 7.45 & 6.04",
               "Experiments and Results, additional-networks table (table:other_results), VGG-16-BN Flowers row", "table", "raw/latex/results.tex"),
        anchor(r"\multirow{2}{*}{ImageNet} & 23.84 & 24.29 & 23.84",
               "Experiments and Results, additional-networks table (table:other_results), ResNet-50 ImageNet row", "table", "raw/latex/results.tex"),
        anchor("CUBS & 34.83 & 21.13 & 19.56",
               "Experiments and Results, additional-networks table (table:other_results), ResNet-50 CUBS row", "table", "raw/latex/results.tex"),
        anchor("Stanford Cars & 58.15 & 13.75 & 12.99",
               "Experiments and Results, additional-networks table (table:other_results), ResNet-50 Stanford Cars row", "table", "raw/latex/results.tex"),
        anchor("Flowers & 18.53 & 7.10 & 8.50",
               "Experiments and Results, additional-networks table (table:other_results), ResNet-50 Flowers row", "table", "raw/latex/results.tex"),
        anchor(r"\multirow{2}{*}{ImageNet} & 25.56 & 25.60 & 25.56",
               "Experiments and Results, additional-networks table (table:other_results), DenseNet-121 ImageNet row", "table", "raw/latex/results.tex"),
        anchor("CUBS & 28.88 & 21.84 & 19.72",
               "Experiments and Results, additional-networks table (table:other_results), DenseNet-121 CUBS row", "table", "raw/latex/results.tex"),
        anchor("Stanford Cars & 47.65 & 15.55 & 13.15",
               "Experiments and Results, additional-networks table (table:other_results), DenseNet-121 Stanford Cars row", "table", "raw/latex/results.tex"),
        anchor("Flowers & 17.12 & 7.71 & 8.02",
               "Experiments and Results, additional-networks table (table:other_results), DenseNet-121 Flowers row", "table", "raw/latex/results.tex"),
    ],
    "summary": "For the three additional architectures the text says errors are within 1-2% of one network per task in almost all cases. Subtracting the individual-network error from the pruning error for all twelve architecture-by-dataset combinations gives nine cases within 2 points (including two Flowers cases where pruning is better than a separate network) and three cases above 2 points: VGG-16-BN on CUBS is 2.06 points worse, DenseNet-121 on CUBS is 2.12 points worse, and DenseNet-121 on Stanford Cars is 2.40 points worse. The accurate statement is nine of twelve within 2 points, with a largest gap of 2.40 points. Because every gap is still within 2.40 points, this wording error does not overturn the conclusion that the method transfers to these architectures; it only overstates the closeness.",
    "math_or_logic_trace": "Pruning minus individual: VGG-16-BN ImageNet 27.18-26.63=0.55, CUBS 21.89-19.83=2.06, Cars 14.57-13.29=1.28, Flowers 7.45-6.04=1.41; ResNet-50 ImageNet 24.29-23.84=0.45, CUBS 21.13-19.56=1.57, Cars 13.75-12.99=0.76, Flowers 7.10-8.50=-1.40; DenseNet-121 ImageNet 25.60-25.56=0.04, CUBS 21.84-19.72=2.12, Cars 15.55-13.15=2.40, Flowers 7.71-8.02=-0.31. Hence 9 of 12 are at most 2.00 points and 3 exceed that bound.",
    "verification_script": script2,
    "verification_stdout": run_script(script2),
    "related_flag_ids": [],
})

tickets.append({
    "violation_type": "table_arithmetic_error",
    "severity": "medium",
    "title": "Places365 and other-architecture sizes use ideal packed masks, not stated byte storage",
    "headline": "The reported sizes assume perfectly packed masks, although the paper says masks are actually stored as bytes",
    "impact_tier": "major",
    "claim_ids": ["C3", "C4"],
    "direction": "weakens",
    "anchors": [
        anchor(r"\# Models (Size) & 1 (559 MB) & 1 (576 MB) & 1 (576 MB) & {2 (1,096 MB)}",
               "Experiments and Results, Places365 results table (table:results_places), size row", "table", "raw/latex/results.tex"),
        anchor("Size & 562 MB & 595 MB & 2,173 MB",
               "Experiments and Results, additional-networks table (table:other_results), VGG-16-BN size row", "table", "raw/latex/results.tex"),
        anchor("Size & 107 MB & 112 MB & 389 MB",
               "Experiments and Results, additional-networks table (table:other_results), ResNet-50 size row", "table", "raw/latex/results.tex"),
        anchor("Size & 34 MB & 36 MB & 119 MB",
               "Experiments and Results, additional-networks table (table:other_results), DenseNet-121 size row", "table", "raw/latex/results.tex"),
        anchor("Thus, we need at most $\\log_2(N)$ bits to encode the mask per parameter, instead of 1 bit per task, per parameter.",
               "Approach, Pruning Procedure (mask storage overhead)", "text", "raw/latex/approach.tex"),
        anchor(r"The overhead for adding one and three tasks to the initial ImageNet-trained VGG-16 network (\texttt{conv1\_1} to \texttt{fc\_7}) of size 537 MB is only $\sim$17 MB and $\sim$34 MB, respectively.",
               "Approach, Pruning Procedure (mask storage overhead)", "text", "raw/latex/approach.tex"),
        anchor("as a typical parameter is represented using 4 bytes, or 32 bits.",
               "Approach, Pruning Procedure (mask storage overhead)", "text", "raw/latex/approach.tex"),
        anchor("In practice, we store masks inside a PyTorch ByteTensor (1 byte = 8 bits) due to lack of support for arbitrary-precision storage.",
               "Approach, Pruning Procedure (mask storage overhead), footnote on practical mask storage", "footnote", "raw/latex/approach.tex"),
        anchor(r"The layers from \texttt{conv1\_1} to \texttt{fc\_7} contain around 134 M parameters.",
               "Detailed Analysis, Effect of training order (parameter count for the mask calculation)", "text", "raw/latex/analysis.tex"),
    ],
    "summary": "The Places365 table lists one pruned model as 576 MB, only 17 MB above the 559 MB joint model, and the additional-networks table lists pruning sizes of 595 MB for VGG-16-BN, 112 MB for ResNet-50 and 36 MB for DenseNet-121. Those overheads match the ideal encoding the paper describes (1 bit per parameter for two tasks, 2 bits for four tasks), not the practical storage stated in the paper's own note, namely one byte per mask element because arbitrary-precision packing is not supported. Even on the most favourable byte interpretation, one combined byte per parameter, the Places365 model would be at least about 693 MB rather than 576 MB, VGG-16-BN at least about 696 MB rather than 595 MB, ResNet-50 at least about 131 MB rather than 112 MB, and DenseNet-121 at least about 41 MB rather than 36 MB. The packed models would still be much smaller than separate networks, so the qualitative size advantage survives, but the exact sizes in these two tables describe idealised packing rather than the storage the paper says is used in practice.",
    "math_or_logic_trace": "VGG-16 trunk is 537 MB (about 134 million parameters at 4 bytes each). Places365: ideal 1-bit mask = 537/32 = 16.78 MB, matching the table overhead 576-559 = 17 MB; byte mask = 537/4 = 134.25 MB, so practical total is at least 559+134.25 = 693.25 MB, an undercount of at least 117.25 MB. For four-task architectures a trunk can be recovered from the published sizes as (individual total - classifier-only size)/3: VGG-16-BN (2173-562)/3 = 537 MB, ResNet-50 (389-107)/3 = 94 MB, DenseNet-121 (119-34)/3 = 28.33 MB. Ideal 2-bit masks are trunk*2/32 (33.56, 5.88 and 1.77 MB, matching the displayed rounded overheads); byte masks are trunk/4 (134.25, 23.50 and 7.08 MB), giving practical totals of at least 696.25, 130.50 and 41.08 MB versus table values 595, 112 and 36 MB.",
    "verification_script": script3,
    "verification_stdout": run_script(script3),
    "related_flag_ids": [],
})

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Recomputed every Places365 gap in the Places365 results table: pruning 0.75 versus individual networks is 0.64 points top-1 and 0.10 points top-5 as stated; ImageNet joint versus individual is 5.07 points top-1; pruning 0.50 Places365 gaps are 1.09 points top-1 and 0.53 points top-5. The stated close-to-individual Places365 arithmetic is correct.",
        "Compared pruning 0.75 directly with the jointly trained network on both tasks and both error measures, and computed equal-weight two-task means, to test the unqualified superiority-to-joint-training claim for Places365.",
        "Checked the Places365 training statement against the training settings: the pruned network is fine-tuned on Places365 for 10 epochs, starting from an ImageNet-trained network whose use is disclosed in the same section, so no separate ticket was opened on the literal 10-epochs-on-Places365 wording.",
        "Recomputed all twelve additional-architecture gaps (VGG-16-BN, ResNet-50 and DenseNet-121 by ImageNet, CUBS, Stanford Cars and Flowers) against individual networks, including the stated ResNet-50 and DenseNet-121 ImageNet losses of 0.45 and 0.04 points and their top-5 changes of +0.05 and -0.13 points, which are correct.",
        "Verified that pruning beats the classifier-only baseline on every fine-grained dataset for all three additional architectures, and that the Flowers statement is correct for ResNet-50 and DenseNet-121 (the two architectures named in that paragraph) while VGG-16-BN is worse than its individual Flowers network, so no separate ticket was opened on that contextual sentence.",
        "Checked size arithmetic in both scoped tables, including recovering each trunk size from the classifier-only and individual-total sizes, cross-checking the VGG-16 trunk against the stated 537 MB and about 134 million parameters, and comparing ideal packed-mask overheads with the stated practical one-byte mask storage.",
        "Ran a GRIM-style feasibility check using the dataset evaluation sizes (ImageNet 50,000; Places365 36,500; CUBS 5,794; Stanford Cars 8,041; Flowers 6,149): every Places365 percentage is feasible for a single model, and every additional-network percentage is feasible under its stated averaging (18 pruning runs; 3 classifier-only/individual runs), so no impossible-statistic ticket was opened.",
        "Checked the additional-networks averaging disclosure (18 runs over six task orderings) and the paper's separate order-effect analysis for the vanilla network; because no per-ordering spread for the new architectures is reported, no quantified ordering ticket was opened for those architectures.",
        "Reviewed the deterministic forensics summary (0 flags) and found it was computed on a mis-parsed template version of the paper, so all numbers above were taken directly from the paper's LaTeX results, approach and analysis text.",
        "Ran each ticket's standalone verification script (hardcoded numbers only, no local file reads) and captured its printed output in the submission.",
    ],
}

out = root / "analysis" / "pkt_f1f777911c6e_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n")
print(f"wrote {out}")
for t in tickets:
    print(t["title"])
    print(t["verification_stdout"])
    print("---")
