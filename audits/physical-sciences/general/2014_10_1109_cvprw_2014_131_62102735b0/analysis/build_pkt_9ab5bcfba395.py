import json, subprocess, sys
from pathlib import Path

ROOT = Path("/tmp/apr-swarm-work/paper_c893f42d1fca/data/papers/10_1109_cvprw_2014_131_62102735b0")
paper = (ROOT / "parsed/paper.md").read_text()

def q(start, end=None):
    i = paper.find(start)
    assert i >= 0, f"start not found: {start!r}"
    if end is None:
        end = start
    j = paper.find(end, i)
    assert j >= 0, f"end not found: {end!r}"
    return paper[i:j+len(end)]

def run(s):
    r = subprocess.run([sys.executable, "-c", s], capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stderr)
        raise SystemExit("script failed")
    return r.stdout

# ---- Ticket: NUS arithmetic ----
script_nus = '''# Values hardcoded from Table 1 (Section 3.2.2): 20 per-class AP values per row, then reported mAP.
rows = {
    "GHM[8]": ([76.7,74.7,53.8,72.1,40.4,71.7,83.6,66.5,52.5,57.5,62.8,51.1,81.4,71.5,86.5,36.4,55.3,60.6,80.6,57.8], 64.7),
    "AGS[11]": ([82.2,83.0,58.4,76.1,56.4,77.5,88.8,69.1,62.2,61.8,64.2,51.3,85.4,80.2,91.1,48.1,61.7,67.7,86.3,70.9], 71.1),
    "NUS[39]": ([82.5,79.6,64.8,73.4,54.2,75.0,77.5,79.2,46.2,62.7,41.4,74.6,85.0,76.8,91.1,53.9,61.0,67.5,83.6,70.6], 70.5),
    "CNN-SVM": ([88.5,81.0,83.5,82.0,42.0,72.5,85.3,81.6,59.9,58.5,66.5,77.8,81.8,78.8,90.2,54.8,71.1,62.6,87.2,71.8], 73.9),
    "CNNaug-SVM": ([90.1,84.4,86.5,84.1,48.4,73.4,86.7,85.4,61.3,67.6,69.6,84.0,85.4,80.0,92.0,56.9,76.7,67.3,89.1,74.9], 77.2),
}
for name, (vals, reported) in rows.items():
    mean = sum(vals) / len(vals)
    print(f"{name}: n={len(vals)} mean_of_printed={mean:.2f} rounded_to_1dp={round(mean,1):.1f} reported_mAP={reported:.1f} difference={mean-reported:+.2f}")
print("Each printed AP is given to 1 decimal place, so rounding alone can move the mean of 20 values by at most 0.05.")
print("NUS[39] difference is about -0.47, far outside that 0.05 rounding bound, while the other four rows match after rounding.")
'''

# ---- Ticket: abstract universal ----
script_abstract = '''# Values hardcoded from the paper tables in Section 3.
# Table 2 (MIT-67), Table 4 (Flowers), Table 3 (CUB) and Table 5 (UIUC 64, across-category column).
checks = [
    ("MIT-67 Table 2: CNN-SVM vs MLrep", 58.4, 64.0),
    ("Flowers Table 4: CNN-SVM w/o seg vs Seg+Dense HOG", 74.7, 80.7),
    ("CUB Table 3: CNNaug-SVM vs DPD+CNN", 61.8, 65.0),
    ("UIUC Table 5 across-category: CNNaug-SVM vs Sparse Representation", 84.9, 90.2),
]
for name, ours, rival in checks:
    print(f"{name}: ours={ours:.1f} rival={rival:.1f} difference={ours-rival:+.1f} ours_is_lower={ours < rival}")
print("Even the augmented CNNaug-SVM is lower on CUB and on UIUC across-category, so a claim of superior results in all visual classification tasks is not supported as written.")
'''

# ---- Ticket: part/seg text ----
script_partseg = '''# Flags and scores hardcoded from Table 3 (CUB, Part info column) and Table 4 (Flowers) in Section 3.4.
# Part info True means the table marks the method with a tick (uses part annotations); False means the cross/no-part mark.
cub = [
    ("Sift+Color+SVM[45]", False, 17.3),
    ("Pose pooling kernel[49]", True, 28.2),
    ("RF[47]", True, 19.2),
    ("DPD[50]", True, 51.0),
    ("Poof[5]", True, 56.8),
    ("CNN-SVM", False, 53.3),
    ("CNNaug-SVM", False, 61.8),
    ("DPD+CNN(DeCaf)+LogReg[10]", True, 65.0),
]
print(f"CUB first two entries part-info flags: {[p for _, p, _ in cub[:2]]}")
print(f"CUB entries after the first two with part-info=False: {[n for n, p, _ in cub[2:] if not p]}")
flowers_no_seg = [
    ("Dense HOG+Coding+Pooling[2] w/o seg", 76.7),
    ("CNN-SVM w/o seg", 74.7),
    ("CNNaug-SVM w/o seg", 86.8),
]
for name, score in flowers_no_seg:
    print(f"Flowers Table 4 no-segmentation entry: {name} = {score:.1f}")
print(f"Dense HOG w/o seg minus CNN-SVM w/o seg = {76.7 - 74.7:+.1f} points")
print("So the second CUB entry does use part information, later CNN rows do not, and Table 4 contains no-segmentation rivals besides CNN-SVM.")
'''

# ---- Ticket: confounding ----
script_confound = '''# Protocol changes hardcoded from the paper text (Sections 3.1 and 3.6); scores from Tables 1-4 and 6.
changes = [
    "training set expanded to 16 representations per sample (original, 5 crops, 2 rotations and their mirrors)",
    "signed component-wise power transform applied for CNNaug-SVM (each dimension raised to power 2)",
    "solver implementation switched from libsvm with precomputed linear kernels (CNN-SVM) to liblinear primal solver (CNNaug-SVM)",
]
for c in changes:
    print(f"- {c}")
gains = [
    ("VOC 2007 mAP, Table 1", 73.9, 77.2),
    ("MIT-67 accuracy, Table 2", 58.4, 69.0),
    ("CUB accuracy, Table 3", 53.3, 61.8),
    ("Flowers accuracy, Table 4", 74.7, 86.8),
    ("H3D mAP, Table 6", 70.8, 73.0),
]
for name, base, aug in gains:
    print(f"{name}: CNN-SVM={base:.1f} CNNaug-SVM={aug:.1f} gain={aug-base:+.1f}")
print("No reported row switches only the training expansion or only the power transform, so these gains cannot be attributed to augmentation alone from the reported comparisons.")
'''

scripts = {
    "nus": script_nus,
    "abstract": script_abstract,
    "partseg": script_partseg,
    "confound": script_confound,
}
outs = {k: run(v) for k, v in scripts.items()}
for k, v in outs.items():
    print(f"=== {k} stdout ===\n{v}")

submission = {
    "new_tickets": [
        {
            "violation_type": "table_arithmetic_error",
            "severity": "low",
            "title": "Table 1 NUS mAP does not match its 20 per-class AP values",
            "headline": "One rival score in the VOC table does not add up",
            "impact_tier": "minor",
            "claim_ids": ["C1"],
            "direction": "neutral",
            "summary": (
                "In Table 1 (Pascal VOC 2007, Section 3.2.2) the NUS row lists 20 per-class AP scores and a reported mAP of 70.5. "
                "Averaging the 20 printed per-class scores gives 70.03, which rounds to 70.0, not 70.5. The other four rows in the "
                "same table (GHM, AGS, CNN-SVM and CNNaug-SVM) all match their reported mAP after rounding to one decimal place, "
                "which isolates the problem to the NUS row. This is a localized arithmetic or transcription inconsistency in a "
                "baseline row: correcting it would not change the ranking, because both CNN-SVM (73.9) and CNNaug-SVM (77.2) remain "
                "above either 70.5 or the corrected 70.0."
            ),
            "anchors": [
                {
                    "exact_quote": q("| NUS[39] | 82.5 | 79.6 | 64.8 | 73.4 | 54.2 | 75.0 | 77.5 | 79.2 | 46.2 | 62.7 | 41.4 | 74.6 | 85.0 | 76.8 | 91.1 | 53.9 | 61.0 | 67.5 | 83.6 | 70.6 | 70.5 |"),
                    "location": "Section 3.2.2, Table 1 (NUS row)",
                    "source_kind": "table",
                    "file_path": "parsed/paper.md"
                }
            ],
            "math_or_logic_trace": (
                "Step 1: Table 1's mAP column is the mean of the 20 per-class AP columns, as shown by the other rows. "
                "Step 2: Sum of the 20 printed NUS AP values = 1400.6; 1400.6 / 20 = 70.03, rounding to 70.0 at one decimal place. "
                "Step 3: The printed NUS mAP is 70.5, a difference of 70.03 - 70.5 = -0.47. "
                "Step 4: Rounding check: if each printed AP is rounded to the nearest 0.1, the mean of the printed values can differ "
                "from the mean of the underlying values by at most 0.05, so a 0.47 gap cannot be explained by rounding. "
                "Step 5: The same recomputation matches GHM (64.7), AGS (71.1), CNN-SVM (73.9) and CNNaug-SVM (77.2) after rounding, "
                "confirming the inconsistency is specific to the NUS row. The paper does not reveal whether a per-class value or the "
                "mAP itself was transcribed incorrectly, and the VOC ranking conclusion is unchanged either way, hence minor."
            ),
            "verification_script": script_nus,
            "verification_stdout": outs["nus"],
            "related_flag_ids": []
        },
        {
            "violation_type": "other",
            "severity": "high",
            "title": "Abstract claims superiority on all visual classification tasks despite losses in Tables 2-5",
            "headline": "The claim of wins on every task is contradicted by the paper's own result tables",
            "impact_tier": "major",
            "claim_ids": ["C2", "C3", "C4"],
            "direction": "weakens",
            "summary": (
                "The abstract states that the authors report consistent superior results compared with highly tuned state-of-the-art "
                "systems in all the visual classification tasks. Their own Section 3 tables do not support that universal wording. "
                "The plain CNN-SVM (no added training copies) scores 58.4 on MIT-67 in Table 2, below MLrep at 64.0, and 74.7 without "
                "segmentation on Oxford 102 Flowers in Table 4, below the segmentation-based Seg+Dense HOG result of 80.7. Even the "
                "stronger augmented CNNaug-SVM still loses on CUB-200-2011 in Table 3, scoring 61.8 against DPD+CNN at 65.0, and on "
                "the UIUC 64 across-category measure in Table 5, scoring 84.9 against Sparse Representation at 90.2. The body text "
                "is more careful in places (for MIT-67 it claims only a majority of baselines), but the abstract's 'all tasks' claim "
                "overstates what the tables show. The narrower finding that these features are strong on several tasks remains, so "
                "this distorts the scope of the conclusion rather than overturning every result."
            ),
            "anchors": [
                {
                    "exact_quote": q("we report consistent superior results compared to the highly", "tasks on various datasets."),
                    "location": "Abstract",
                    "source_kind": "text",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": q("CNNaug-SVM\n\x17\n61.8\n", "65.0"),
                    "location": "Section 3.4, Table 3 (CUB-200-2011 rows)",
                    "source_kind": "table",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": q("| Sparse Representation[44] | 89.6 | 90.2 | - |"),
                    "location": "Section 3.5, Table 5 (UIUC 64, Sparse Representation row)",
                    "source_kind": "table",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": q("| CNNaug-SVM | 93.7 | 84.9 | 91.5 |"),
                    "location": "Section 3.5, Table 5 (UIUC 64, CNNaug-SVM row)",
                    "source_kind": "table",
                    "file_path": "parsed/paper.md"
                }
            ],
            "math_or_logic_trace": (
                "Step 1: The abstract claim is universal ('in all the visual classification tasks'), so a single Section 3 task where "
                "even the best reported CNN variant trails a listed rival falsifies it as written. "
                "Step 2: CUB-200-2011 (Table 3, same mean-accuracy metric for every row): CNNaug-SVM 61.8 minus DPD+CNN 65.0 = -3.2 points. "
                "Step 3: UIUC 64 across-category (Table 5): CNNaug-SVM 84.9 minus Sparse Representation 90.2 = -5.3 points. "
                "Step 4: The unaugmented CNN-SVM also trails listed rivals on MIT-67 (58.4 vs MLrep 64.0 in Table 2, difference -5.6) and "
                "on Flowers without segmentation (74.7 vs 80.7 in Table 4, difference -6.0), so the universal claim fails for the plain "
                "method as well. "
                "Step 5: No significance test is reported for these point-estimate gaps, but the claim fails on the printed numbers "
                "themselves, before any question of statistical significance arises."
            ),
            "verification_script": script_abstract,
            "verification_stdout": outs["abstract"],
            "related_flag_ids": []
        },
        {
            "violation_type": "other",
            "severity": "medium",
            "title": "Section 3.4.2 misdescribes part-information and segmentation use in Tables 3 and 4",
            "headline": "The explanations for the bird and flower comparisons name the wrong rival methods",
            "impact_tier": "minor",
            "claim_ids": ["C3"],
            "direction": "weakens",
            "summary": (
                "Section 3.4.2 introduces Table 3 by saying the first two entries only use bounding-box annotations and the rest use part "
                "annotations. Table 3's own Part info column shows the opposite pattern in two places: the second entry, Pose pooling "
                "kernel, is marked as using part information (28.2), while the CNN-SVM (53.3) and CNNaug-SVM (61.8) rows further down are "
                "marked as not using part information. In the same section, the text says all flower methods except CNN-SVM use segmentation, "
                "but Table 4 lists Dense HOG+Coding+Pooling without segmentation at 76.7 (as well as CNNaug-SVM without segmentation at 86.8), "
                "and Table 4's caption correctly says segmentation is used 'unless stated otherwise'. The like-for-like point matters for "
                "Flowers: the no-segmentation Dense HOG result (76.7) actually beats the no-segmentation CNN-SVM (74.7) by 2.0 points, even "
                "though the augmented CNNaug-SVM result (86.8) beats every listed flower baseline. The tables themselves contain the correct "
                "flags, so the scores are unaffected; only the written description of who used extra annotations is wrong."
            ),
            "anchors": [
                {
                    "exact_quote": q("The first two entries of the table represent the methods", "evaluation as well."),
                    "location": "Section 3.4.2, Results (text introducing Table 3)",
                    "source_kind": "text",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": q("Sift+Color+SVM[45]\n\x17\n17.3\n", "65.0"),
                    "location": "Section 3.4, Table 3 (CUB-200-2011, Part info column)",
                    "source_kind": "table",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": q("All methods, bar the CNN-", "without using segmentation."),
                    "location": "Section 3.4.2, Results (text introducing Table 4)",
                    "source_kind": "text",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": q("| Dense HOG+Coding+Pooling[2] w/o seg | 76.7 |"),
                    "location": "Section 3.4, Table 4 (Flowers, no-segmentation baseline row)",
                    "source_kind": "table",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": q("| CNN-SVM w/o seg | 74.7 |"),
                    "location": "Section 3.4, Table 4 (Flowers, CNN-SVM row)",
                    "source_kind": "table",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": q("Table 4: Results on the Oxford 102 Flowers dataset. All the methods", "otherwise."),
                    "location": "Section 3.4, Table 4 caption",
                    "source_kind": "table",
                    "file_path": "parsed/paper.md"
                }
            ],
            "math_or_logic_trace": (
                "Step 1 (CUB): Hardcode Table 3's Part info flags in table order: Sift+Color+SVM = no part information, Pose pooling kernel = "
                "part information, RF = part, DPD = part, Poof = part, CNN-SVM = no part, CNNaug-SVM = no part, DPD+CNN = part. "
                "Step 2: The text claim 'first two entries only use bounding box annotations' predicts flags [False, False] for the first two "
                "entries, but the table gives [False, True]; and 'the rest use part annotations' predicts no False flags after the first two, "
                "but CNN-SVM and CNNaug-SVM are False. Both halves of the sentence are therefore contradicted by the table it introduces. "
                "Step 3 (Flowers): The text claim 'all methods, bar CNN-SVM, use segmentation' predicts no other 'w/o seg' rows, but Table 4 "
                "lists Dense HOG+Coding+Pooling w/o seg (76.7) and CNNaug-SVM w/o seg (86.8); Table 4's own caption ('unless stated otherwise') "
                "agrees with the rows, not with the Section 3.4.2 sentence. "
                "Step 4 (like-for-like effect): 76.7 - 74.7 = +2.0 points for the no-segmentation Dense HOG baseline over the no-segmentation "
                "CNN-SVM, so the unaugmented CNN method is not the best no-segmentation method in its own table. "
                "Step 5: Because Table 3's flag column and Table 4's row labels remain readable and correct, the underlying scores stand; the "
                "error is confined to the prose description of the comparison, hence minor."
            ),
            "verification_script": script_partseg,
            "verification_stdout": outs["partseg"],
            "related_flag_ids": []
        },
        {
            "violation_type": "identification_flaw",
            "severity": "medium",
            "title": "CNNaug-SVM bundles training expansion, power transform and solver switch with no isolating comparison",
            "headline": "The improved scores mix several changes at once, so the cause of the gain is unclear",
            "impact_tier": "major",
            "claim_ids": ["C1", "C2", "C3", "C4"],
            "direction": "weakens",
            "summary": (
                "The paper compares a plain method, CNN-SVM (a 4096-dimensional feature vector with a linear SVM), against CNNaug-SVM, and "
                "frames the improvement as the effect of augmentation: the abstract says the representations are further modified using simple "
                "augmentation techniques such as jittering, and Figure 1 labels the stronger system 'CNN off-the-shelf + augmentation'. But "
                "Sections 3.1 and 3.6 show CNNaug-SVM changes at least two substantive things at once relative to CNN-SVM: the training set is "
                "expanded to 16 representations per sample (original image, five crops, two rotations and their mirrors), and every feature "
                "dimension is raised to the power of 2 by a signed component-wise power transform, which is a nonlinear change of representation "
                "rather than extra training images. The implementation also switches from libsvm with precomputed linear kernels for CNN-SVM to "
                "the liblinear primal solver for CNNaug-SVM, and Section 3.6 describes summing responses over multiple test-time representations "
                "without reporting a separate comparison for that choice. No table or experiment switches these changes one at a time, so the "
                "gains over CNN-SVM (for example +3.3 mAP on VOC 2007, +10.6 accuracy points on MIT-67 and +12.1 on Flowers) cannot be credited "
                "to augmentation or jittering alone. The bundled pipeline's scores may well be accurate; it is the attribution of the gain that "
                "the reported comparisons cannot identify."
            ),
            "anchors": [
                {
                    "exact_quote": q("The representations are further modified", "using simple augmentation techniques e.g. jittering."),
                    "location": "Abstract",
                    "source_kind": "text",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": q("We further augment the training set by adding", "Naug+SVM)."),
                    "location": "Section 3.1, Method",
                    "source_kind": "text",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": q("We have used precomputed linear kernels with libsvm for", "and their mirrors)."),
                    "location": "Section 3.6, Implementation Details",
                    "source_kind": "text",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": q("CNNaug-SVM we use signed component-wise power transform by raising each dimension to the power of 2."),
                    "location": "Section 3.6, Implementation Details",
                    "source_kind": "text",
                    "file_path": "parsed/paper.md"
                }
            ],
            "math_or_logic_trace": (
                "Step 1: Define the plain condition from Section 3.1: L2-normalized 4096-dimensional feature + linear SVM (CNN-SVM). "
                "Step 2: Section 3.1 defines the CNNaug condition as training-set augmentation (cropped and rotated samples) PLUS component-wise "
                "power transform in the same bullet, and Section 3.6 specifies 16 representations per training sample and, in the same paragraph, "
                "raising each dimension to the power of 2 for CNNaug-SVM. A linear SVM on squared coordinates is a different decision rule from a "
                "linear SVM on the original coordinates, so this is a representation change, not merely more data. "
                "Step 3: Section 3.6 also switches the solver implementation between the two conditions (libsvm precomputed kernels for CNN-SVM; "
                "liblinear primal for CNNaug-SVM). The paper gives a practical reason (the augmented condition has many more samples than "
                "dimensions), so the switch is disclosed, but no equivalence check or ablation is reported. "
                "Step 4: The reported tables contain only the two bundled conditions. With two or more simultaneous changes and no one-change-at-a-time "
                "row, the data are consistent with the gain coming from training expansion, from the power transform, from their interaction, or from "
                "implementation details; the +3.3 (VOC), +10.6 (MIT-67), +8.5 (CUB), +12.1 (Flowers) and +2.2 (H3D) bundled gains therefore cannot be "
                "attributed to augmentation/jittering as the abstract and Figure 1 framing suggests. "
                "Step 5: This weakens the mechanistic attribution, not the existence of the bundled pipeline's higher scores, hence major rather than critical."
            ),
            "verification_script": script_confound,
            "verification_stdout": outs["confound"],
            "related_flag_ids": []
        }
    ],
    "checks_performed": [
        "Recomputed every Table 1 row mean from its 20 printed per-class AP values (GHM 64.7, AGS 71.1, CNN-SVM 73.9 and CNNaug-SVM 77.2 all match their printed mAP after rounding; NUS gives 70.03 against a printed 70.5) and flagged only the NUS row.",
        "Verified the Section 3.2.2 statement that CNN-SVM has superior AP on 10 of 20 VOC classes: counting classes where CNN-SVM exceeds the best of the three Table 1 baselines gives exactly 10, so no ticket was opened on that sentence.",
        "Recomputed every Table 6 (H3D) mAP from its 9 printed per-attribute AP values (Freq, SPM, Poselets, DPD, CNN-SVM and CNNaug-SVM all match after rounding), so no arithmetic ticket was opened there.",
        "Checked Table 5 (UIUC 64) without flagging mAUC: the paper refers readers to the cited source for the within/across definitions and never states that mAUC is the average of the two neighbouring columns, several baseline rows have missing entries, so no arithmetic inconsistency can be established from the printed columns alone; the across-category comparison (Sparse Representation 90.2 vs CNNaug-SVM 84.9) was still used as a printed-number counterexample for the abstract's universal claim.",
        "Compared the abstract's universal superiority wording against Tables 2, 3, 4 and 5 dataset by dataset, for both CNN-SVM and CNNaug-SVM, and confirmed losses on MIT-67 (58.4 vs 64.0), Flowers (74.7 vs 80.7), CUB (61.8 vs 65.0 even for CNNaug-SVM) and UIUC across-category (84.9 vs 90.2 even for CNNaug-SVM).",
        "Checked Section 3.4.2 prose against Table 3's Part info column entry by entry and against Table 4's row labels and caption, confirming the two misdescriptions ticketed (Pose pooling kernel's part flag, later no-part CNN rows, and the no-segmentation Dense HOG and CNNaug-SVM rows).",
        "Audited Sections 3.1 and 3.6 for every disclosed difference between CNN-SVM and CNNaug-SVM (16 training representations per sample, signed power-2 transform, libsvm vs liblinear primal solver, and the test-time sum-over-representations note) and confirmed no reported table isolates any one of these changes; also checked the augmentation count itself (original plus five crops plus two rotations is eight base representations, doubled by mirrors gives the stated 16), so no ticket was opened on the count.",
        "Checked secondary arithmetic that could have produced further tickets and found none: CUB split counts sum to the stated total (5994 train + 5794 evaluation = 11788 images), and the rounded values quoted in captions (68.88 vs 68.9 for the AlexConvNet+multiscale pooling result in Table 2, 64.96 vs 65.0 for DPD+CNN in Table 3) are consistent with their table entries.",
        "Reviewed the deterministic forensics summary (9 checks run, 0 flags) and confirmed no replication files are bundled in the workspace, so all findings were verified by standalone recomputation from numbers and flags printed in the paper."
    ]
}

out_path = ROOT / "analysis/pkt_9ab5bcfba395_submission.json"
out_path.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n")
print(f"Wrote {out_path}")
