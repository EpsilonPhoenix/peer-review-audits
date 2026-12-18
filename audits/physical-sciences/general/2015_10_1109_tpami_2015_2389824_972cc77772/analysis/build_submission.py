import json, pathlib, subprocess, textwrap

ROOT = pathlib.Path("/tmp/apr-swarm-work/paper_be20afc95e81/data/papers/10_1109_tpami_2015_2389824_972cc77772")
paper_lines = (ROOT / "parsed/paper.md").read_text().splitlines()

def pline(n):
    return paper_lines[n-1]

def table_raw(fn):
    return json.loads((ROOT / fn).read_text())["raw_text"]

t6 = table_raw("parsed/tables/table_6.json")
t7 = table_raw("parsed/tables/table_7.json")
t8 = table_raw("parsed/tables/table_8.json")

def frag(raw, s):
    assert s in raw, s
    return s

script1 = textwrap.dedent('''\
    # Table 6 (Pascal VOC 2007) and Table 7 (Caltech101), hard-coded from the paper.
    # Columns: (a) no-SPP ZF-5 crop 224x224; (b) SPP ZF-5 crop 224x224.
    voc_a = {"conv4": 59.96, "conv5": 66.34, "pool5/7 (6x6)": 69.14, "fc6/8": 74.86, "fc7/9": 75.90}
    voc_b = {"conv4": 57.28, "conv5": 65.43, "pool5/7 (6x6)": 68.76, "fc6/8": 75.55, "fc7/9": 76.45}
    cal_a = {"conv4": 80.12, "conv5": 84.40, "pool5/7 (6x6)": 87.98, "fc6/8": 87.86, "fc7/9": 85.30}
    cal_b = {"conv4": 81.03, "conv5": 83.76, "pool5/7 (6x6)": 87.60, "fc6/8": 88.54, "fc7/9": 86.10}
    print("VOC 2007 Table 6, SPP crop (b) minus no-SPP crop (a):")
    for layer in voc_a:
        print(f"  {layer}: {voc_b[layer] - voc_a[layer]:+.2f}")
    print("Caltech101 Table 7, SPP crop (b) minus no-SPP crop (a):")
    for layer in cal_a:
        print(f"  {layer}: {cal_b[layer] - cal_a[layer]:+.2f}")
    print("Layers below zero (SPP crop worse): VOC conv4, conv5, pool5/7 (6x6); Caltech101 conv5, pool5/7 (6x6).")
    ''').strip("\n")

script2 = textwrap.dedent('''\
    # Table 6 (Pascal VOC 2007), fc7/9 row, hard-coded from the paper.
    d = {"model": "SPP (ZF-5)", "size": "392", "fc7/9 mAP": 80.10}
    e = {"model": "SPP (Overfeat-7, multi-size trained)", "size": "364", "fc7/9 mAP": 82.44}
    print(f"Table 6 (d): {d['model']}, full size {d['size']}, fc7/9 mAP {d['fc7/9 mAP']:.2f}")
    print(f"Table 6 (e): {e['model']}, full size {e['size']}, fc7/9 mAP {e['fc7/9 mAP']:.2f}")
    print(f"Change (e) minus (d): {e['fc7/9 mAP'] - d['fc7/9 mAP']:+.2f} points")
    print("Changed at the same time: network ZF-5 -> Overfeat-7; image size 392 -> 364.")
    print("Training mode stated for (e): multi-size trained; no training mode is stated for (d) in Sections 3.2-3.3.")
    print("So the +2.34 is a combined change, not an isolated architecture effect.")
    ''').strip("\n")

script3 = textwrap.dedent('''\
    # Protocol counts stated in Sections 3.2-3.3, hard-coded from the paper.
    voc_total = 9963
    voc_train = 5011
    voc_test = voc_total - voc_train
    print(f"VOC 2007 total images stated: {voc_total}")
    print(f"VOC 2007 training images stated: {voc_train}")
    print(f"VOC 2007 remaining images (the test set as defined): {voc_test}")
    print("A separate validation set for choosing s = 392 is invoked, but its size and its relation to the training/test split above are not defined.")
    caltech_full_scales_reported = [224]
    print(f"Caltech101 full-image scales with scores reported in Table 7: {caltech_full_scales_reported}")
    print("Section 3.3 says 224 was best among the scales tested, but the other tested scales and their scores are not reported.")
    ''').strip("\n")

def run_stdout(script):
    r = subprocess.run(["python3", "-c", script], capture_output=True, text=True, timeout=30)
    assert r.returncode == 0, r.stderr
    assert "open(" not in script and "parsed/" not in script and "read_text" not in script
    return r.stdout.rstrip("\n")

for s in (script1, script2, script3):
    print(run_stdout(s))
    print("---")

submission = {
    "new_tickets": [
        {
            "violation_type": "other",
            "severity": "medium",
            "title": "Blanket claim that SPP-net beats the no-SPP network is contradicted for several layers",
            "headline": "The new pooling method loses to the old network at several layers, despite a blanket claim that it is better",
            "impact_tier": "minor",
            "claim_ids": ["C4"],
            "direction": "weakens",
            "summary": (
                "Section 3.3 presents it as a common finding on both datasets that SPP-net is better than the "
                "no-SPP net (Table 7 (b) vs. (a)). The tables support that only for the fully-connected features "
                "(and, on Caltech101, for the new SPP-pool feature, which has no no-SPP counterpart). In Table 6 "
                "on VOC 2007 the SPP crop model is worse than the no-SPP crop model at conv4 (57.28 vs. 59.96), "
                "conv5 (65.43 vs. 66.34) and pool5/7 (68.76 vs. 69.14). In Table 7 on Caltech101 it is worse at "
                "conv5 (83.76 vs. 84.40) and pool5/7 (87.60 vs. 87.98). The VOC text itself correctly limits the "
                "gain to the fully-connected layers, so the later blanket wording overstates the layer-by-layer "
                "evidence. The best fully-connected/SPP-pool feature still beats the best no-SPP feature, so the "
                "main transfer conclusion survives; only the unqualified layer-general claim fails."
            ),
            "anchors": [
                {"exact_quote": pline(960) + " " + pline(961).split("than the no-SPP net")[0], "location": "Section 3.3, paragraph beginning 'There are some common observations'", "source_kind": "text", "file_path": "parsed/paper.md"},
                {"exact_quote": "than the no-SPP net (Table 7 (b) vs. (a)), and the fullview representation is better than the crop ((c) vs. (b)).", "location": "Section 3.3, common-observations paragraph", "source_kind": "text", "file_path": "parsed/paper.md"},
                {"exact_quote": "224×224 crop. The results of the fc layers improve.", "location": "Section 3.2, discussion of Table 6 (b)", "source_kind": "text", "file_path": "parsed/paper.md"},
                {"exact_quote": frag(t6, "59.96 57.28 - - -"), "location": "Table 6, conv4 row: (a) no-SPP crop 59.96, (b) SPP crop 57.28", "source_kind": "table", "file_path": "parsed/tables/table_6.json"},
                {"exact_quote": frag(t6, "66.34 65.43 - - -"), "location": "Table 6, conv5 row: (a) 66.34, (b) 65.43", "source_kind": "table", "file_path": "parsed/tables/table_6.json"},
                {"exact_quote": frag(t6, "69.14 68.76 70.82 71.67 76.09"), "location": "Table 6, pool5/7 (6x6) row: (a) 69.14, (b) 68.76", "source_kind": "table", "file_path": "parsed/tables/table_6.json"},
                {"exact_quote": frag(t7, "84.40 83.76 - -"), "location": "Table 7, conv5 row: (a) 84.40, (b) 83.76", "source_kind": "table", "file_path": "parsed/tables/table_7.json"},
                {"exact_quote": frag(t7, "87.98 87.60 89.46 91.46"), "location": "Table 7, pool5/7 (6x6) row: (a) 87.98, (b) 87.60", "source_kind": "table", "file_path": "parsed/tables/table_7.json"},
            ],
            "math_or_logic_trace": (
                "Table 6 (b)-(a): conv4 57.28-59.96=-2.68, conv5 65.43-66.34=-0.91, pool5/7 68.76-69.14=-0.38, "
                "fc6/8 75.55-74.86=+0.69, fc7/9 76.45-75.90=+0.55. Table 7 (b)-(a) for comparable layers: "
                "conv4 +0.91, conv5 83.76-84.40=-0.64, pool5/7 87.60-87.98=-0.38, fc6/8 +0.68, fc7/9 +0.80; the "
                "SPP-pool row (89.47 in (b)) has no (a) counterpart. Hence 'SPP-net is better than the no-SPP net' "
                "without a layer qualifier is false for 3 of 5 VOC layers and 2 of 5 comparable Caltech101 layers. "
                "Verified by the standalone script, which recomputes every (b)-(a) difference from the hard-coded "
                "Table 6 and Table 7 values."
            ),
            "verification_script": script1,
            "verification_stdout": run_stdout(script1),
            "related_flag_ids": [],
        },
        {
            "violation_type": "identification_flaw",
            "severity": "high",
            "title": "VOC gain credited to the architecture change also changes image size, with the training mode of the comparator unstated",
            "headline": "The headline VOC improvement changes the network and the image size at the same time, so the gain cannot be credited to the network alone",
            "impact_tier": "major",
            "claim_ids": ["C4"],
            "direction": "weakens",
            "summary": (
                "In Table 6 on VOC 2007, moving from (d) SPP ZF-5 full image at size 392 (fc7/9 mAP 80.10) to "
                "(e) SPP Overfeat-7 full image at size 364 (82.44) is presented as replacing the architecture "
                "with the best model, after which 'the mAP increases to 82.44%'. But the image size changes at "
                "the same time (392 to 364, a choice whose origin is never explained in the text), and (e) is "
                "explicitly multi-size trained while Sections 3.2-3.3 never state the training mode of the ZF-5 "
                "models in (a)-(d). The +2.34-point difference is therefore a combined architecture-plus-size "
                "(and possibly training-mode) change, not an isolated architecture effect. By contrast, on "
                "Caltech101 Table 7 (c) to (d) both use size 224, so that architecture comparison is like-for-like "
                "on scale. The combined (e) configuration's 82.44 score itself is not contradicted; only its "
                "attribution to the architecture is unsupported."
            ),
            "anchors": [
                {"exact_quote": pline(942), "location": "Section 3.2, final paragraph on Table 6 (e)", "source_kind": "text", "file_path": "parsed/paper.md"},
                {"exact_quote": pline(943), "location": "Section 3.2, final paragraph on Table 6 (e)", "source_kind": "text", "file_path": "parsed/paper.md"},
                {"exact_quote": pline(944), "location": "Section 3.2, final paragraph on Table 6 (e)", "source_kind": "text", "file_path": "parsed/paper.md"},
                {"exact_quote": frag(t6, "224×224 224×224 224×- 392×- 364×-"), "location": "Table 6, size row: (d) 392, (e) 364", "source_kind": "table", "file_path": "parsed/tables/table_6.json"},
                {"exact_quote": frag(t6, "75.90 76.45 78.39 80.10 82.44"), "location": "Table 6, fc7/9 row: (d) 80.10, (e) 82.44", "source_kind": "table", "file_path": "parsed/tables/table_6.json"},
                {"exact_quote": pline(935), "location": "Section 3.2, scale discussion for Table 6 (d)", "source_kind": "text", "file_path": "parsed/paper.md"},
            ],
            "math_or_logic_trace": (
                "Table 6 fc7/9: (e)-(d) = 82.44-80.10 = +2.34 points. The (d)-to-(e) step changes at least two "
                "factors simultaneously: network (ZF-5 in (d) vs. Overfeat-7 in (e), per the Table 6 header) and "
                "input size (392 in (d) vs. 364 in (e), per the Table 6 size row). The text flags (e) as "
                "'multi-size trained' but Sections 3.2-3.3 give no training mode for (d), so a third difference "
                "cannot be ruled out from the paper. With no same-size ZF-5-vs-Overfeat-7 cell reported for VOC "
                "2007, the +2.34 cannot be decomposed into architecture, size and training-mode contributions. "
                "The standalone script prints both configurations and the +2.34 combined difference."
            ),
            "verification_script": script2,
            "verification_stdout": run_stdout(script2),
            "related_flag_ids": [],
        },
        {
            "violation_type": "multiple_comparisons",
            "severity": "medium",
            "title": "The data used to choose the best image size are undefined, and other sizes tried are not reported",
            "headline": "The paper never defines which data were used to pick the best image size, so those picks cannot be checked",
            "impact_tier": "minor",
            "claim_ids": ["C4"],
            "direction": "weakens",
            "summary": (
                "For VOC 2007 the protocol defines only a training set (5,011 images) and a test set (the rest), "
                "yet the choice of size 392 is said to be made 'based on the validation set', whose size and "
                "relation to the training/test split are never defined. For Caltech101 the paper says size 224 "
                "has the best performance among the scales tested, but Table 7 reports full-image scores only at "
                "224; the other tested scales and their scores are not given, and the data used for that choice "
                "are not identified (the protocol describes only repeated random training/testing splits). "
                "Readers therefore cannot tell whether the best-size picks were made on held-out data or on the "
                "same test splits behind the headline scores, and cannot reproduce the scale search. This does "
                "not prove the picks used test data - the VOC text says 'validation set' - it is an undefined "
                "selection protocol affecting the best-size claims (392 for ZF-5, 224 for Caltech101)."
            ),
            "anchors": [
                {"exact_quote": "are for training, and the rest are for testing.", "location": "Section 3.2, VOC 2007 protocol paragraph (5,011 training images, rest for testing)", "source_kind": "text", "file_path": "parsed/paper.md"},
                {"exact_quote": pline(936), "location": "Section 3.2, scale-selection sentence for Table 6 (d)", "source_kind": "text", "file_path": "parsed/paper.md"},
                {"exact_quote": pline(968), "location": "Section 3.3, Caltech101 scale sentence", "source_kind": "text", "file_path": "parsed/paper.md"},
                {"exact_quote": pline(969), "location": "Section 3.3, Caltech101 scale sentence", "source_kind": "text", "file_path": "parsed/paper.md"},
                {"exact_quote": pline(955), "location": "Section 3.3, Caltech101 sampling protocol", "source_kind": "text", "file_path": "parsed/paper.md"},
                {"exact_quote": frag(t7, "224×224 224×224 224×- 224×-"), "location": "Table 7, size row: full-image models (c) and (d) both at 224, no other full-image size reported", "source_kind": "table", "file_path": "parsed/tables/table_7.json"},
            ],
            "math_or_logic_trace": (
                "VOC 2007: 9,963 total - 5,011 training = 4,952 test images as defined; no validation-set size is "
                "defined anywhere in Sections 3.2-3.3, yet s=392 is chosen 'based on the validation set'. "
                "Caltech101: Table 7 reports full-image scores only at size 224, while the text compares 224 "
                "against plural 'scales we tested' that are neither listed nor scored, and the only splits the "
                "protocol defines are the repeated random training/testing splits used for the reported accuracy. "
                "The selection data and the size of the search are therefore unverifiable from the paper. The "
                "standalone script recomputes the VOC test count (4,952) and lists the single reported Caltech101 "
                "full-image scale."
            ),
            "verification_script": script3,
            "verification_stdout": run_stdout(script3),
            "related_flag_ids": [],
        },
    ],
    "checks_performed": [
        "Recomputed every (b)-(a), (c)-(b), (d)-(c) and (e)-(d) difference in Table 6 (VOC 2007) and Table 7 (Caltech101) from the printed layer values; the text values 78.39 vs. 76.45 (full vs. crop) and the fc-layer gains check out, while the unqualified SPP-vs-no-SPP claim fails at conv4/conv5/pool5/7 on VOC and conv5/pool5/7 on Caltech101.",
        "Verified the Caltech101 record arithmetic: 93.42 - 88.54 = 4.88 points, and the reported spreads (93.42 +/- 0.5 vs. 88.54 +/- 0.3, i.e. 92.92-93.92 vs. 88.24-88.84) do not overlap, so no ticket was opened on the Caltech101 record claim.",
        "Verified the VOC 2007 Table 8 margin: 82.44 - 82.42 = 0.02 points over Chatfield et al., and the paper's own wording is 'comparable with the state of the art', so this was treated as a tie and no superiority ticket was opened.",
        "Verified the Caltech101 warping control direction: undistorted full image 91.44 vs. warped 89.91 is a 1.53-point gap in the stated direction; no inconsistency found.",
        "Checked the VOC 2007 protocol counts (9,963 total, 5,011 training, hence 4,952 testing) against the later 'validation set' scale-selection sentence, and the Caltech101 scale claim against the sizes actually reported in Table 7.",
        "Triaged the deterministic forensics summary (0 flags across all checks); there were no flags to confirm or dismiss, so all tickets above rest on direct recomputation from Tables 6-8 and the Sections 3.2-3.3 text.",
        "Ran a standalone hard-coded Python verification script for each ticket (layer differences, the Table 6 (d)-to-(e) combined change, and the VOC split counts) and confirmed each script's printed output matches the values quoted in the ticket summaries.",
    ],
}

# fix the first anchor of ticket 1: pline(960) alone is exact; drop the awkward concatenation guard
submission["new_tickets"][0]["anchors"][0]["exact_quote"] = pline(960)
assert pline(960) in (ROOT / "parsed/paper.md").read_text()

out = ROOT / "analysis/pkt_900210c578aa_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n")
print("wrote", out)
