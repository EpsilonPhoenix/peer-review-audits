import json, subprocess, sys, pathlib

script1 = r'''# Table 6 in Appendix A (values below are AJI, DQ, SQ, PQ as printed in Table 6)
# Paper defines PQ = DQ x SQ. Table 7 Sobel/Sobel and Table 3 HoVer-Net give the same model with correct labels.
rows = [
    ("Kumar Standard", 0.750, 0.771, 0.581, 0.608),
    ("Kumar Proposed", 0.770, 0.773, 0.597, 0.618),
    ("CoNSeP Standard", 0.685, 0.774, 0.532, 0.557),
    ("CoNSeP Proposed", 0.702, 0.778, 0.547, 0.571),
]
for name, aji, dq, sq, pq in rows:
    print(name, f"DQ*SQ={dq*sq:.6f}", f"printed PQ={pq:.3f}", f"gap={pq-dq*sq:.6f}")
table6_proposed_kumar = [0.826, 0.770, 0.773, 0.597, 0.618]
table7_sobelsobel_kumar = [0.826, 0.618, 0.770, 0.773, 0.597]
table6_proposed_consep = [0.853, 0.702, 0.778, 0.547, 0.571]
table7_sobelsobel_consep = [0.853, 0.571, 0.702, 0.778, 0.547]
print("Kumar Table6 proposed:", table6_proposed_kumar)
print("Kumar Table7 Sobel/Sobel:", table7_sobelsobel_kumar)
print("Kumar same five numbers, rotated:", sorted(table6_proposed_kumar) == sorted(table7_sobelsobel_kumar))
print("CoNSeP Table6 proposed:", table6_proposed_consep)
print("CoNSeP Table7 Sobel/Sobel:", table7_sobelsobel_consep)
print("CoNSeP same five numbers, rotated:", sorted(table6_proposed_consep) == sorted(table7_sobelsobel_consep))
print(f"Printed SQ gain Kumar={0.597-0.581:.3f} CoNSeP={0.547-0.532:.3f}")
print(f"Corrected SQ gain Kumar={0.773-0.771:.3f} CoNSeP={0.778-0.774:.3f}")
print(f"Corrected PQ gain Kumar={0.597-0.581:.3f} CoNSeP={0.547-0.532:.3f}")
'''

script2 = r'''import numpy as np
# Appendix A loss ablation: Standard = La+Lc only (neither new term added).
# Proposed = adds Lb (HoVer gradient term) AND Ld (Dice term for NP branch) together.
# Columns: intercept, Lb added, Ld added, Lb x Ld interaction. Only two conditions were run.
X = np.array([[1, 0, 0, 0], [1, 1, 1, 1]], dtype=float)
rank = int(np.linalg.matrix_rank(X))
print("design rows standard/proposed:", X.tolist())
print("rank:", rank)
print("parameters (intercept, Lb, Ld, interaction):", X.shape[1])
print("all parameters identifiable:", bool(rank == X.shape[1]))
print("missing cells: Lb only and Ld only were not run")
print("observed contrast identifies only Lb + Ld + interaction, not Lb alone")
'''

script3 = r'''# CoNSeP accounting from the paper: 41 tiles in total; stated split is 26 train and 14 test images.
total_tiles = 41
train_tiles = 26
test_tiles = 14
total_nuclei = 24319
accounted = train_tiles + test_tiles
print(f"train+test={accounted} total={total_tiles} unaccounted={total_tiles-accounted}")
print(f"average nuclei per tile={total_nuclei/total_tiles:.3f}")
'''

def run(s):
    r = subprocess.run([sys.executable, "-c", s], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr)
    return r.stdout

out1, out2, out3 = run(script1), run(script2), run(script3)
print("SCRIPT1\n"+out1)
print("SCRIPT2\n"+out2)
print("SCRIPT3\n"+out3)

tickets = [
    {
        "violation_type": "table_arithmetic_error",
        "severity": "high",
        "title": "Table 6 AJI/DQ/SQ/PQ values are cyclically mislabelled",
        "headline": "Loss-ablation table puts four scores in the wrong columns",
        "impact_tier": "major",
        "claim_ids": ["C4"],
        "direction": "weakens",
        "summary": "In Table 6 (Appendix A loss ablation), the printed PQ score is 0.145 to 0.160 higher than the detection score multiplied by the segmentation score for every row, even though the paper defines PQ as that product. The five numbers in each Proposed Loss row are exactly the same five numbers as the correctly labelled HoVer-Net row in Table 3 and the Sobel/Sobel row in Table 7, but rotated among the AJI, DQ, SQ and PQ columns. Rotating them back makes PQ match DQ times SQ within 0.003, as in the other tables. As printed, the SQ gain looks like +0.016 on Kumar and +0.015 on CoNSeP and is called a significant boost; after correction the SQ gains are only +0.002 and +0.004, while the +0.016/+0.015 gains belong to PQ. The direction of the loss comparison (all scores rise) survives relabelling, so this distorts rather than wholly reverses the loss claim.",
        "anchors": [
            {"exact_quote": "| Proposed Loss | 0.826 | 0.770 | 0.773 | 0.597 | 0.618 | 0.853 | 0.702 | 0.778 | 0.547 | 0.571 |", "location": "Appendix A, Table 6 (loss ablation), Proposed Loss row", "source_kind": "table", "file_path": "parsed/paper.md"},
            {"exact_quote": "| Standard Loss | 0.823 | 0.750 | 0.771 | 0.581 | 0.608 | 0.846 | 0.685 | 0.774 | 0.532 | 0.557 |", "location": "Appendix A, Table 6 (loss ablation), Standard Loss row", "source_kind": "table", "file_path": "parsed/paper.md"},
            {"exact_quote": "| Sobel | Sobel | 0.826 | 0.618 | 0.770 | 0.773 | 0.597 | 0.853 | 0.571 | 0.702 | 0.778 | 0.547 |", "location": "Table 7 (post-processing ablation), Sobel/Sobel row", "source_kind": "table", "file_path": "parsed/paper.md"},
            {"exact_quote": "| HoVer-Net | 0.826 | 0.618 | 0.770 | 0.773 | 0.597 | 0.853 | 0.571 | 0.702 | 0.778 | 0.547 | 0.869 | 0.705 | 0.854 | 0.814 | 0.697 |", "location": "Table 3 (main segmentation benchmark), HoVer-Net row", "source_kind": "table", "file_path": "parsed/paper.md"},
            {"exact_quote": "In particular, there is a significant boost in the SQ for both Kumar and CoNSeP, which suggests that our proposed loss function $L_b$ is necessary to precisely determine where nuclei should be split.", "location": "Appendix A, Ablation Studies, Loss Terms paragraph", "source_kind": "appendix", "file_path": "parsed/paper.md"},
            {"exact_quote": "\\underbrace{\\frac{|TP|}{|TP|+\\frac{1}{2}|FP|+\\frac{1}{2}|FN|}}_{Detection Quality(DQ)}", "location": "Evaluation Metrics, Panoptic Quality definition (PQ = DQ x SQ)", "source_kind": "text", "file_path": "parsed/paper.md"}
        ],
        "math_or_logic_trace": "Paper defines PQ = DQ x SQ. Table 6 as printed: Kumar Standard 0.771*0.581=0.447951 vs PQ 0.608 (gap 0.160049); Kumar Proposed 0.773*0.597=0.461481 vs 0.618 (gap 0.156519); CoNSeP Standard 0.774*0.532=0.411768 vs 0.557 (gap 0.145232); CoNSeP Proposed 0.778*0.547=0.425566 vs 0.571 (gap 0.145434). Table 7 and Table 3 have gaps of at most about 0.003 for the same product, consistent with rounding/per-image averaging. Rotating Table 6 values back (true AJI = printed PQ, true DQ = printed AJI, true SQ = printed DQ, true PQ = printed SQ) gives gaps 0.002750, 0.001790, 0.001810 and 0.000844, and makes the Proposed rows identical to Table 3 HoVer-Net and Table 7 Sobel/Sobel. Corrected SQ gains are 0.771->0.773 (+0.002) and 0.774->0.778 (+0.004), not the printed +0.016/+0.015.",
        "verification_script": script1,
        "verification_stdout": out1,
        "related_flag_ids": []
    },
    {
        "violation_type": "identification_flaw",
        "severity": "medium",
        "title": "Loss ablation changes two terms at once but credits one term alone",
        "headline": "Two loss changes were tested together, so one cannot be credited alone",
        "impact_tier": "major",
        "claim_ids": ["C4"],
        "direction": "weakens",
        "summary": "The Appendix A loss experiment compares only two setups: Standard (La plus Lc) versus Proposed (adds both Lb to the HoVer branch and Ld Dice loss to the NP branch). No setup adds Lb alone or Ld alone, so the design cannot separate the effect of Lb, the effect of Ld, or their interaction. Yet the text singles out Lb, saying the SQ boost suggests Lb is necessary to determine where nuclei should be split. That specific attribution is not identified by the experiment, quite apart from the Table 6 column rotation which shrinks the corrected SQ gain to +0.002/+0.004. The bundled Proposed-versus-Standard comparison can be read as a package, but the Lb-necessity conclusion cannot.",
        "anchors": [
            {"exact_quote": "First, we used mean squared error (MSE) of the horizontal and vertical distances $L_a$ as the loss function of the HoVer branch and binary cross entropy (BCE) loss $L_c$ as the loss function for the NP branch.", "location": "Appendix A, Ablation Studies, Loss Terms paragraph (Standard setup)", "source_kind": "appendix", "file_path": "parsed/paper.md"},
            {"exact_quote": "Next, we introduced the MSE of the horizontal and vertical gradients $L_b$ to the HoVer branch and the dice loss $L_d$ to the NP branch.", "location": "Appendix A, Ablation Studies, Loss Terms paragraph (Proposed setup adds both terms)", "source_kind": "appendix", "file_path": "parsed/paper.md"},
            {"exact_quote": "In particular, there is a significant boost in the SQ for both Kumar and CoNSeP, which suggests that our proposed loss function $L_b$ is necessary to precisely determine where nuclei should be split.", "location": "Appendix A, Ablation Studies, Loss Terms paragraph (attribution to Lb alone)", "source_kind": "appendix", "file_path": "parsed/paper.md"},
            {"exact_quote": "we observe an increase in all performance measures for our proposed multi-term loss strategy.", "location": "Appendix A, Ablation Studies, Loss Terms paragraph", "source_kind": "appendix", "file_path": "parsed/paper.md"}
        ],
        "math_or_logic_trace": "Let the observed Proposed-minus-Standard difference be D. With only cells (Lb,Ld)=(0,0) and (1,1) run, D = effect(Lb) + effect(Ld) + interaction. One contrast cannot identify three quantities. The design matrix with columns [intercept, Lb, Ld, Lb x Ld] is [[1,0,0,0],[1,1,1,1]], rank 2 for 4 parameters, so Lb alone is not identifiable. Missing cells (1,0) and (0,1) would be required to credit Lb necessity.",
        "verification_script": script2,
        "verification_stdout": out2,
        "related_flag_ids": []
    },
    {
        "violation_type": "sample_size_drift",
        "severity": "low",
        "title": "CoNSeP train/test split accounts for 40 of the stated 41 tiles",
        "headline": "New dataset split accounts for 40 of its 41 tiles",
        "impact_tier": "minor",
        "claim_ids": ["C4", "C5"],
        "direction": "weakens",
        "summary": "The paper introduces CoNSeP as 41 tiles containing 24,319 nuclei, and Table 2 also lists 41 CoNSeP images. But the stated CoNSeP split used for the benchmark and ablation experiments is 26 training images plus 14 test images, which totals 40 tiles. One tile, holding on average about 593 nuclei at the dataset average, is left unaccounted for, with no validation or other held-out set mentioned. Readers therefore cannot reproduce the exact partition or tell whether the missing tile is a typo (27/14 or 26/15) or an unused tile. This is a localized accounting error; it does not by itself overturn the reported test scores on whichever 14 tiles were used.",
        "anchors": [
            {"exact_quote": "consisting of 41 H&E stained image tiles, each of size 1,000$\\times$1,000 pixels at 40$\\times$ objective magnification.", "location": "Datasets section, CoNSeP description", "source_kind": "text", "file_path": "parsed/paper.md"},
            {"exact_quote": "of 24,319 exhaustively annotated nuclei within 41 colorectal adenocarcinoma image tiles.", "location": "Introduction, CoNSeP contribution bullet", "source_kind": "text", "file_path": "parsed/paper.md"},
            {"exact_quote": "For CoNSeP, we devise a suitable train and test set that contains 26 and 14 images respectively.", "location": "Comparative Analysis of Segmentation Methods, Experimental Setting (CoNSeP split)", "source_kind": "text", "file_path": "parsed/paper.md"},
            {"exact_quote": "| Number of Images | 41 | 30 | 15 | 32 | 50 | 100 |", "location": "Table 2 (dataset summary), Number of Images row", "source_kind": "table", "file_path": "parsed/paper.md"}
        ],
        "math_or_logic_trace": "26 train tiles + 14 test tiles = 40 tiles, but the dataset total is stated as 41 tiles in the Introduction, the Datasets text and Table 2. 41 - 40 = 1 tile unaccounted. At 24,319 nuclei over 41 tiles the average is 593.146 nuclei per tile, so the missing tile is not negligible in nucleus count even though its exact nucleus count is not given.",
        "verification_script": script3,
        "verification_stdout": out3,
        "related_flag_ids": []
    }
]

submission = {
    "new_tickets": tickets,
    "checks_performed": [
        "Recomputed PQ = DQ x SQ for every row of Table 6 and Table 7 and compared gaps with the correctly labelled HoVer-Net rows in Table 3 and Table 7 Sobel/Sobel; confirmed Table 6 gaps of 0.145-0.160 versus gaps of at most about 0.003 elsewhere, and an exact five-number rotation between Table 6 Proposed and Table 3/Table 7.",
        "Recomputed corrected Table 6 gains after rotating AJI/DQ/SQ/PQ back: SQ +0.002 (Kumar) and +0.004 (CoNSeP), PQ +0.016/+0.015, AJI +0.010/+0.014, DQ +0.020/+0.017, so the all-scores-increase direction survives but the claimed significant SQ boost does not.",
        "Checked the Appendix A loss design: only Standard (La+Lc) and Proposed (La+Lb+Lc+Ld) cells are reported, with no Lb-only or Ld-only cell, so the Lb-specific necessity claim is not identifiable (design rank 2 of 4).",
        "Recomputed all Table 7 differences: Sobel/Sobel has the highest or tied-highest PQ on both Kumar (0.597) and CoNSeP (0.547) and the factorial pattern is internally consistent, apart from the same small (<=0.003) PQ-versus-product gaps seen in Table 3; no separate Table 7 ticket opened.",
        "Recomputed all Table 8 differences (NP & HoVer & NC minus NP & HoVer): PQ +0.017, detection F1 +0.012, and 9 of 10 classification scores increase on CoNSeP/CRCHisto; the sole exception is CoNSeP epithelial 0.636 to 0.635 (-0.001), a flat difference that does not contradict the paper's overall-improvement wording, so no separate Table 8 ticket opened.",
        "Checked CoNSeP accounting in Table 2 and the Datasets text: 41 tiles and 24,319 nuclei are stated consistently, the seven original labels group into the four used classes (epithelial, inflammatory, spindle-shaped, miscellaneous) without arithmetic contradiction, but the stated 26 train + 14 test split sums to 40 tiles, leaving one tile unaccounted for.",
        "Checked forensics.json (0 deterministic flags) and confirmed there are no replication files in the workspace to re-run the training itself; all tickets above are grounded in numbers and sentences printed in the paper and verified with standalone scripts."
    ]
}

out_path = pathlib.Path("/tmp/apr-swarm-work/paper_8e5dabb05d6f/data/papers/arxiv_1812_06499_e4dc785bec/analysis/pkt_a536257909e6_submission.json")
out_path.write_text(json.dumps(submission, indent=2))
print("wrote", out_path)
