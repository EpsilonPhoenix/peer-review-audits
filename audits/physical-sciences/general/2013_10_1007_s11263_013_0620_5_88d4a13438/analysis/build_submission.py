import json, subprocess, pathlib
root = pathlib.Path("/tmp/apr-swarm-work/paper_a17e0999b680/data/papers/10_1007_s11263_013_0620_5_88d4a13438")
paper = (root/"parsed/paper.md").read_text()
def script(name):
    p = root/"analysis"/name
    s = p.read_text()
    out = subprocess.run(["/home/epsilon/Desktop/auto-peer-review/.venv/bin/python", str(p)], capture_output=True, text=True, check=True).stdout
    return s, out
def anchors(qs, loc):
    out=[]
    for q in qs:
        assert q in paper, q
        out.append({"exact_quote": q, "location": loc, "source_kind": "text"})
    return out

s1,o1 = script("verify_single.py")
s2,o2 = script("verify_factor.py")
s3,o3 = script("verify_recall_agg.py")
s4,o4 = script("verify_runtime.py")

submission = {
  "new_tickets": [
    {
      "violation_type": "table_arithmetic_error",
      "severity": "low",
      "title": "Single Strategy box scores differ between Table 5 and the accompanying text",
      "summary": "In Section 5.2.1, Table 5 lists Single Strategy on Pascal VOC 2007 TEST as recall 0.840, MABO 0.690 at 289 boxes. The paragraph comparing Single Strategy with Arbelaez et al. [3] in the same section instead gives recall 0.875 and MABO 0.698 at 286 boxes. Both versions cannot describe the same Table 5 run. The gap is small and either version still beats [3] on those three numbers, so this does not overturn the headline Fast/Quality results, but the correct Single Strategy values cannot be determined from the paper.",
      "headline": "One comparison result is reported with two different sets of numbers",
      "impact_tier": "minor",
      "claim_ids": ["C1"],
      "direction": "weakens",
      "anchors": anchors(["0.840 0.690±0.171 289"], "Section 5.2.1, Table 5") + anchors(["while we achieve 0.875 recall", "and 0.698 MABO using 286 boxes."], "Section 5.2.1, comparison with Arbelaez et al. [3]"),
      "math_or_logic_trace": "Text minus Table 5: recall 0.875 - 0.840 = 0.035; MABO 0.698 - 0.690 = 0.008; boxes 286 - 289 = -3. The verification script hardcodes the Table 5 and text values quoted above and prints these differences.",
      "verification_script": s1,
      "verification_stdout": o1,
      "related_flag_ids": []
    },
    {
      "violation_type": "table_arithmetic_error",
      "severity": "medium",
      "title": "Per-class and class-independent box counts are divided as if they were on one scale",
      "summary": "Table 5 lists Felzenszwalb et al. [12] at 100,352 boxes per class and Selective Search Quality at 10,097 class-independent boxes, the same boxes for all classes. The text then says [12] uses at least a factor of 10 more object locations. Dividing the two tabled numbers gives 9.9388, not at least 10. Counting the class-specific sets across all 20 Pascal classes instead gives 2,007,040 boxes, a factor of 198.78. The paper does label the [12] count per class, but it never states which accounting basis its factor uses, so the stated factor matches neither consistent basis. The recall and MABO values themselves are unaffected; the distorted quantity is the efficiency comparison built on the counts.",
      "headline": "A ten-times-more-boxes claim mixes per-class and shared counts",
      "impact_tier": "major",
      "claim_ids": ["C1"],
      "direction": "weakens",
      "anchors": anchors(["0.933 0.829±0.052 100,352 per class", "0.991 0.879±0.039 10,097"], "Section 5.2.1, Table 5") + anchors(["at least a factor of 10 more object locations.", "boxes is per class while for our method the same boxes are used for", "For the 20 Pascal classes this makes"], "Section 5.2.1 and Section 4 text on per-class counts"),
      "math_or_logic_trace": "Direct division of the tabled numbers: 100352 / 10097 = 9.9388, below 10. Twenty-class total for [12]: 20 * 100352 = 2007040; 2007040 / 10097 = 198.78. The verification script hardcodes 100352, 10097 and 20 and prints both ratios.",
      "verification_script": s2,
      "verification_stdout": o2,
      "related_flag_ids": []
    },
    {
      "violation_type": "other",
      "severity": "medium",
      "title": "Recall averaging is not defined for the single recall values in Tables 5 and 6",
      "summary": "The Evaluation section defines Average Best Overlap per class and Mean Average Best Overlap as the mean over all classes, and defines recall only through the overlap greater than 0.5 criterion. It never states whether the single recall values in Tables 5 and 6, for example Quality 0.991 for boxes and 0.904 for regions, are pooled over all objects or averaged over classes, nor which box set is used for per-class rivals. Pooled and class-averaged recall differ whenever class frequencies and per-class recalls differ, so the tabled recall cannot be recomputed from the stated definitions. This is a definition gap, not evidence that 0.991 or 0.904 is numerically wrong.",
      "headline": "The single recall number does not say how classes were combined",
      "impact_tier": "major",
      "claim_ids": ["C1", "C4"],
      "direction": "weakens",
      "anchors": anchors(["Mean Average Best Overlap is now defined as the mean ABO over", "8 is larger than 0.5. However, in many of our experiments we obtain a recall between 95% and 100% for most classes, making this"], "Evaluation section, definitions of MABO and recall") + anchors(["0.991 0.879±0.039 10,097"], "Section 5.2.1, Table 5"),
      "math_or_logic_trace": "MABO is explicitly a class mean, but no corresponding averaging rule is given for recall. The two candidate rules are not interchangeable: with class sizes 900 and 100 and per-class recalls 0.99 and 0.80 (illustrative values in the script, not paper data), pooled recall is 0.971 while the mean of class recalls is 0.895, a difference of 0.076. Tables 5 and 6 give no per-class recalls or object counts with which to resolve which rule produced 0.991 and 0.904.",
      "verification_script": s3,
      "verification_stdout": o3,
      "related_flag_ids": []
    },
    {
      "violation_type": "table_arithmetic_error",
      "severity": "low",
      "title": "Conclusion speed range 13-59 omits the 114-fold Fast comparison reported in Section 5.2",
      "summary": "Table 6 times are [4] 432 seconds, [9] 226 seconds, Fast 3.8 seconds and Quality 17 seconds. These give Fast ratios of 113.68 against [4] and 59.47 against [9], and Quality ratios of 25.41 against [4] and 13.29 against [9]; Section 5.2 itself reports 114 and 59 for Fast and 25 and 13 for Quality. The Conclusion nevertheless summarises the speed advantage as 13-59 times faster, which covers only the smaller ratio against [9] for each method and omits the 113.68 Fast-versus-[4] end of the full range. Selective Search is still much faster on either end, so this misstates the range rather than the direction of the result.",
      "headline": "A closing speed range does not match the paper's own timing table",
      "impact_tier": "minor",
      "claim_ids": ["C1", "C4"],
      "direction": "weakens",
      "anchors": anchors(["use fewer regions these algorithms are respectively 114 and 59", "search generates 22,491 regions and is respectively 25 and 13 times"], "Section 5.2.2, runtime comparisons") + anchors(["Yet our algorithm is 13-59 times faster."], "Conclusions, runtime summary"),
      "math_or_logic_trace": "From Table 6 times: 432/3.8=113.68, 226/3.8=59.47, 432/17=25.41, 226/17=13.29. The full range across the two rivals and two Selective Search versions is therefore 13.29 to 113.68, not 13 to 59. The verification script hardcodes the four Table 6 times and prints all four ratios and the full range.",
      "verification_script": s4,
      "verification_stdout": o4,
      "related_flag_ids": []
    }
  ],
  "checks_performed": [
    "Recomputed Table 5 Fast (recall 0.980, MABO 0.804, 2,134 boxes) and Quality (0.991, 0.879, 10,097) against the Section 5.2.1 text and abstract: match.",
    "Recomputed Table 6 Quality region values (recall 0.904, MABO 0.730, 22,491 regions, 17 seconds) and Fast values against the Section 5.2.2 text: match.",
    "Recomputed Table 6 combination rows: 697+2167+3574=6438 regions and 432+226+3.8=661.8 (reported 662 seconds); 697+2167+22491=25355 regions and 432+226+17=675 seconds: match.",
    "Recomputed Section 5.2 runtime ratios from Table 6 times: Fast 113.68 and 59.47 (reported 114 and 59), Quality 25.41 and 13.29 (reported 25 and 13): match in Section 5.2; the Conclusion range is ticketed separately.",
    "Checked the without-bicycle standard-deviation claims in Section 5.2.2 for arithmetic plausibility from the Table 6 means and standard deviations over 20 classes: implied bicycle ABO is about 0.41 for Quality and about 0.48 for [9], so no inconsistency was ticketed there.",
    "Triaged the single automated sample-drift flag (240 to 75): dismissed as a false positive because 240 and 75 are texture and colour histogram dimensionalities for three channels, not sample sizes.",
    "Checked the Evaluation-section definitions of ABO, MABO and recall against Tables 5 and 6: the MABO class averaging is stated, the recall averaging is not (ticketed).",
    "Checked per-class versus class-independent counts in Table 5 and the Section 5.2.1 discussion and recomputed the Felzenszwalb et al. [12] factor (ticketed)."
  ]
}
out = root/"analysis/pkt_cc3b4cd5fc7f_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False))
print(out)
print("tickets", len(submission["new_tickets"]))
