import json, subprocess, sys, textwrap
from pathlib import Path

script1 = '''# Values hardcoded from Table 7 in Section 4.3 of the paper (Oxford5k column).
# The caption describes ASMK+MA and Fine vocab at 64k, reduced with binarization,
# as low-memory-footprint methods, together with the 64k ASMK*+MA variant.
cnnaug_ss_oxford = 68.0
methods_64k_oxford = {
    "Fine vocab[26]": 74.2,
    "ASMK*+MA[42]": 80.4,
    "ASMK+MA[42]": 81.7,
}
print(f"CNNaug-ss Oxford5k score: {cnnaug_ss_oxford:.1f}")
beaters = []
for name, score in methods_64k_oxford.items():
    if score > cnnaug_ss_oxford:
        gap = score - cnnaug_ss_oxford
        beaters.append(name)
        print(f"{name} (64k): {score:.1f} - beats CNNaug-ss by {gap:.1f} points")
print(f"Number of 64k methods above CNNaug-ss on Oxford5k: {len(beaters)}")
print("Claim 'consistently outperforms low memory footprint methods except for sculptures dataset' is contradicted on Oxford5k")
'''

script2 = '''# Sizes hardcoded from Table 7 in Section 4.3 of the paper.
# The caption gives 64k as the reduced footprint size for ASMK+MA and Fine vocab.
caption_reduced_size = 64000
bow_dim_table_label = 200000
cnn_ss_max_dim_table_label = 120000
cnnaug_ss_max_dim_table_label = 15000
print(f"Caption reduced-footprint benchmark: {caption_reduced_size}")
print(f"BoW Dim in Table 7: {bow_dim_table_label} ({bow_dim_table_label / caption_reduced_size:.3f}x benchmark)")
print(f"CNN-ss maximum Dim in Table 7: {cnn_ss_max_dim_table_label} ({cnn_ss_max_dim_table_label / caption_reduced_size:.3f}x benchmark)")
print(f"CNNaug-ss maximum Dim in Table 7: {cnnaug_ss_max_dim_table_label} ({cnnaug_ss_max_dim_table_label / caption_reduced_size:.3f}x benchmark)")
print(f"Entries above the 64k benchmark: BoW and CNN-ss at its maximum")
'''

def run_script(s):
    r = subprocess.run([sys.executable, "-c", s], capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stderr)
        raise SystemExit("script failed")
    return r.stdout

out1 = run_script(script1)
out2 = run_script(script2)
print("SCRIPT1 STDOUT:\n" + out1)
print("SCRIPT2 STDOUT:\n" + out2)

submission = {
    "new_tickets": [
        {
            "violation_type": "other",
            "severity": "high",
            "title": "Oxford5k contradicts the claim of beating low-memory methods everywhere except sculptures",
            "headline": "The claim to beat compact methods everywhere except sculptures misses Oxford, where three compact methods score higher",
            "impact_tier": "major",
            "claim_ids": ["C5"],
            "direction": "weakens",
            "summary": (
                "The abstract states that for instance retrieval the method consistently outperforms low-memory-footprint "
                "methods except for the sculptures dataset, and the introduction repeats that it is superior on all retrieval "
                "benchmarks except sculptures. Table 7 shows a further exception on Oxford5k. The proposed CNNaug-ss result "
                "on Oxford5k is 68.0, while Fine vocab scores 74.2, ASMK*+MA scores 80.4 and ASMK+MA scores 81.7, all listed "
                "at 64k in the same table. The Table 7 caption presents ASMK+MA and Fine vocab as methods that reduce their "
                "memory footprint to 64k, and Section 4.3 says only low-memory-footprint results were reported, so these are "
                "part of the comparison the claim covers. The sculptures exception itself is correctly disclosed, because BoB "
                "scores 45.4 there against 42.3, and CNNaug-ss does top the reported entries on Paris6k, Holidays and UKBench. "
                "The universal wording is therefore wrong for Oxford5k even though the broader finding that the method is "
                "competitive remains supported on the other datasets."
            ),
            "anchors": [
                {
                    "exact_quote": "For instance retrieval it consistently outperforms low memory footprint methods except for",
                    "location": "Abstract",
                    "source_kind": "text",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": "performance compared to low memory footprint methods",
                    "location": "Section 1, Introduction",
                    "source_kind": "text",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": "on all retrieval benchmarks except for the sculptures dataset.",
                    "location": "Section 1, Introduction",
                    "source_kind": "text",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": "[26] use in order of million codebooks but with various tricks including binarization they reduce the memory foot print to 64k.",
                    "location": "Section 4.3, Table 7 caption",
                    "source_kind": "text",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": "| Fine vocab[26] | 64k | 74.2[26] | 74.9[26] | - | 74.9[26] | - |",
                    "location": "Section 4.3, Table 7",
                    "source_kind": "table",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": "| ASMK*+MA[42] | 64k | 80.4[42] | 77.0[42] | - | 81.0[42] | - |",
                    "location": "Section 4.3, Table 7",
                    "source_kind": "table",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": "| ASMK+MA[42] | 64k | 81.7[42] | 78.2[42] | - | 82.2[42] | - |",
                    "location": "Section 4.3, Table 7",
                    "source_kind": "table",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": "| CNNaug-ss | 4-15k | 68.0 | 79.5 | 42.3 | 84.3 | 91.1 |",
                    "location": "Section 4.3, Table 7",
                    "source_kind": "table",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": "| BoB[3] | N/A | N/A | N/A | 45.4[3] | N/A | N/A |",
                    "location": "Section 4.3, Table 7",
                    "source_kind": "table",
                    "file_path": "parsed/paper.md"
                }
            ],
            "math_or_logic_trace": (
                "Step 1: The abstract claim covers low-memory-footprint methods with sculptures as the only stated exception. "
                "Step 2: The Table 7 caption identifies ASMK+MA and Fine vocab, listed at 64k, as methods that reduce their "
                "memory footprint to 64k, and Section 4.3 states that only low-memory-footprint results were reported, so the "
                "64k rows belong to the claimed comparison set. "
                "Step 3: On Oxford5k, CNNaug-ss is 68.0 (Table 7 row). Fine vocab is 74.2, ASMK*+MA is 80.4 and ASMK+MA is 81.7. "
                "Differences: 74.2-68.0=6.2, 80.4-68.0=12.4, 81.7-68.0=13.7 points, all positive. "
                "Step 4: Therefore Oxford5k is a second exception beyond sculptures, whatever the ranking on Paris6k (79.5, top "
                "reported), Holidays (84.3, top reported) and UKBench (91.1, top reported), and the disclosed sculptures gap "
                "BoB 45.4 vs 42.3=3.1 points. The error distorts the stated scope of superiority without overturning the "
                "narrower conclusion that the method is competitive on most reported datasets, hence major rather than critical."
            ),
            "verification_script": script1,
            "verification_stdout": out1,
            "related_flag_ids": []
        },
        {
            "violation_type": "other",
            "severity": "low",
            "title": "Table 7 includes sizes above 64k despite the 'only low memory footprint' framing",
            "headline": "Some methods in the comparison table are much larger than the compact size the text highlights",
            "impact_tier": "minor",
            "claim_ids": ["C5"],
            "direction": "weakens",
            "summary": (
                "Section 4.3 emphasizes that only results on low-memory-footprint methods were reported, and the Table 7 "
                "caption gives 64k as the reduced footprint size achieved by ASMK+MA and Fine vocab. Table 7 itself, however, "
                "lists BoW at 200k and the authors' spatial-search variant CNN-ss at up to 120k, both well above that 64k size. "
                "This is a localized inconsistency in how the comparison set is described. It does not change the headline "
                "ranking, because the proposed CNNaug-ss row is at most 15k, BoW scores below CNNaug-ss on every dataset where "
                "both are reported, and CNN-ss also scores below CNNaug-ss throughout. The issue therefore weakens the precision "
                "of the low-memory framing rather than the retrieval scores themselves."
            ),
            "anchors": [
                {
                    "exact_quote": "It should be emphasized that we only reported the results on",
                    "location": "Section 4.3, Results",
                    "source_kind": "text",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": "low memory footprint methods.",
                    "location": "Section 4.3, Results",
                    "source_kind": "text",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": "[26] use in order of million codebooks but with various tricks including binarization they reduce the memory foot print to 64k.",
                    "location": "Section 4.3, Table 7 caption",
                    "source_kind": "text",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": "| BoW | 200k | 36.4[20] | 46.0[35] | 8.1[3] | 54.0[4] | 70.3[20] |",
                    "location": "Section 4.3, Table 7",
                    "source_kind": "table",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": "| CNN-ss | 32-120k | 55.6 | 69.7 | 31.1 | 76.9 | 86.9 |",
                    "location": "Section 4.3, Table 7",
                    "source_kind": "table",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": "| CNNaug-ss | 4-15k | 68.0 | 79.5 | 42.3 | 84.3 | 91.1 |",
                    "location": "Section 4.3, Table 7",
                    "source_kind": "table",
                    "file_path": "parsed/paper.md"
                }
            ],
            "math_or_logic_trace": (
                "Step 1: Section 4.3 states only low-memory-footprint results were reported. "
                "Step 2: The Table 7 caption presents 64k as the reduced footprint size for ASMK+MA and Fine vocab. "
                "Step 3: Table 7 lists BoW at 200k and CNN-ss at 32-120k. "
                "Step 4: 200000/64000=3.125 and 120000/64000=1.875, so both entries exceed the 64k reduced-footprint size "
                "highlighted in the caption, while CNNaug-ss at 15000/64000=0.234 of that size does not. "
                "Step 5: Because BoW and CNN-ss score below CNNaug-ss wherever both are reported, correcting the description "
                "would not change the Oxford5k ranking in the first ticket; the effect is confined to the accuracy of the "
                "low-memory description, hence minor."
            ),
            "verification_script": script2,
            "verification_stdout": out2,
            "related_flag_ids": []
        }
    ],
    "checks_performed": [
        "Recomputed, dataset by dataset in Table 7 (Section 4.3), every reported score against the CNNaug-ss row (Oxford5k 68.0, Paris6k 79.5, Sculptures6k 42.3, Holidays 84.3, UKBench 91.1); the only reported entries above CNNaug-ss are Fine vocab 74.2, ASMK*+MA 80.4 and ASMK+MA 81.7 on Oxford5k, plus the disclosed BoB 45.4 on Sculptures6k.",
        "Checked the sculptures exception in the abstract, introduction and Table 7: BoB 45.4 vs CNNaug-ss 42.3 on Sculptures6k is correctly presented as an exception (gap 3.1 points), and BoW at 8.1 on the same dataset does not beat CNNaug-ss.",
        "Checked Paris6k, Holidays and UKBench rankings in Table 7: CNNaug-ss (79.5, 84.3, 91.1) tops every other reported entry in those columns, so no additional unstated exception was found there.",
        "Checked the 64k low-memory framing: the Table 7 caption describes ASMK+MA and Fine vocab as reducing their footprint to 64k with binarization, and Section 4.3 states only low-memory-footprint results were reported; then compared every Dim entry in Table 7 against 64k (BoW 200k and CNN-ss up to 120k exceed it, CNNaug-ss 4-15k does not).",
        "Verified the spatial-search size arithmetic for the upper Dim labels: with 4 reference levels (Table 7 caption, hr = 4) the patch count is 1+4+9+16=30, giving 30x500=15000 for the PCA-reduced CNNaug-ss row and 30x4096=122880 (about 120k) for the CNN-ss row, matching the stated maxima; no arithmetic ticket was opened on the lower labels because the retrieval jitter count for Holidays and UKBench is not numerically specified in Section 4.",
        "Checked the metric definitions in Section 4.1 (mean average precision for Oxford5k, Paris6k, Sculptures6k and Holidays; recall at top four for UKBench) and confirmed Table 7 comparisons are made within columns, with no cross-metric averaging in the paper's retrieval claim.",
        "Reviewed the deterministic forensics summary (9 checks, 0 flags) and confirmed there are no bundled replication files to re-run; all findings above were therefore verified by standalone recomputation from the numbers printed in Table 7."
    ]
}

out_path = Path("/tmp/apr-swarm-work/paper_c893f42d1fca/data/papers/10_1109_cvprw_2014_131_62102735b0/analysis/pkt_297727c632b3_submission.json")
out_path.write_text(json.dumps(submission, indent=2) + "\n")
print(f"Wrote {out_path}")
