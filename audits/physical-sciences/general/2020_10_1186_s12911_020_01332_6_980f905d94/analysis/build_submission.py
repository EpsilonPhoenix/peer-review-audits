import json, subprocess, pathlib

root = pathlib.Path("/tmp/apr-swarm-work/paper_72d627d96c46/data/papers/10_1186_s12911_020_01332_6_980f905d94")
paper = (root / "parsed/paper.md").read_text(encoding="utf-8")
script = (root / "analysis/check_zech.py").read_text(encoding="utf-8")
stdout = subprocess.run(["python3", str(root / "analysis/check_zech.py")], capture_output=True, text=True, check=True).stdout

quotes = [
    "An example is the model developed by researchers from Mount Sinai hospital which performed very well in distinguishing high-risk patients from non-high-risk patients based on x-ray imaging.",
    "However, when the tool was applied outside of Mount Sinai, the performance plummeted.",
    "As it turned out the AI model did not learn clinically relevant information from the images.",
    "In analogy to the snowy background in the example introduced above, the prediction was based on hardware related meta-data tied to the specific x-ray machine that was used to image the high-risk ICU patients exclusively at Mount Sinai [11].",
    "Thus, the system was able to distinguish only which machine was used for imaging and not the risk of the patients.",
]
for q in quotes:
    assert q in paper, q[:80]

ticket = {
    "violation_type": "citation_misrepresentation",
    "severity": "high",
    "title": "Mount Sinai chest X-ray study is misdescribed as an ICU-machine risk predictor",
    "headline": "The flagship chest X-ray example has the wrong task, wrong mechanism, and overstated failure",
    "impact_tier": "major",
    "summary": (
        "In the technological perspective section, the paper retells the cited Zech et al. study "
        "(reference 11) as a Mount Sinai model that sorted high-risk from non-high-risk patients, "
        "learned no clinically relevant information from the images, and relied only on hardware "
        "metadata from a machine used exclusively for high-risk ICU patients at Mount Sinai. "
        "Zech et al. actually studied pneumonia detection on chest radiographs across three hospital "
        "systems. Their models could exploit hospital and department cues visible in the images, and "
        "pooled training at sites with very different pneumonia rates inflated internal scores, but "
        "the models still discriminated pneumonia at external sites (for example, AUC 0.815 for the "
        "jointly trained model at the external site, and AUC 0.732 externally when site prevalence "
        "was balanced). The retelling therefore changes the task, the mechanism, and the extent of "
        "the failure, even though the corrected study still warns that site cues can inflate "
        "internal performance."
    ),
    "claim_ids": ["C2"],
    "direction": "weakens",
    "anchors": [
        {
            "exact_quote": q,
            "location": "Results - The technological perspective",
            "source_kind": "text",
            "file_path": "parsed/paper.md",
        }
        for q in quotes
    ],
    "math_or_logic_trace": (
        "Step 1 (wrong task): the cited study's title, abstract and methods describe a pneumonia-"
        "detection task on chest radiographs from three hospital systems (NIH, Mount Sinai, Indiana), "
        "not distinguishing high-risk from non-high-risk patients. "
        "Step 2 (wrong mechanism): Zech et al. report that networks could identify the hospital system "
        "(99.95% of NIH and 99.98% of Mount Sinai test radiographs) and, within Mount Sinai, the "
        "department (inpatient ward vs emergency department, 100% accuracy), exploiting cues in the "
        "image pixels such as laterality tokens, acquisition/protocol and manufacturer differences "
        "(Konica Minolta inpatient vs Fujifilm emergency department, with different colour handling), "
        "combined with large prevalence differences (pneumonia in 34.2% of Mount Sinai images vs 1.2% "
        "at NIH and 1.0% at Indiana). That is not hardware metadata from one machine used exclusively "
        "for high-risk ICU patients at Mount Sinai, and the pneumonia networks took images, not such "
        "metadata, as input. "
        "Step 3 (absolutes contradicted numerically, see verification script): a trivial predictor "
        "ranking only by hospital prevalence already reached AUC 0.861 on the pooled test set, yet the "
        "jointly trained model reached 0.931 internally and still 0.815 at the single external Indiana "
        "site, 0.315 above the chance level of 0.500; the Mount Sinai-trained model reached 0.756 at "
        "Indiana (0.256 above chance, drop of only 0.046 from its 0.802 internal AUC). A cue tied "
        "exclusively to Mount Sinai would be constant within the single Indiana test set and could not "
        "produce within-site discrimination above chance. Decisively, when Zech et al. equalised "
        "pneumonia prevalence across sites, performance barely changed externally (0.739 internal vs "
        "0.732 external, drop 0.007), showing retained pneumonia signal once the prevalence confound "
        "is removed. "
        "Conclusion: 'did not learn clinically relevant information', 'only which machine' and "
        "'performance plummeted' outside Mount Sinai overstate and misattribute the source findings. "
        "The corrected evidence still supports caution about site confounding, so the technological "
        "argument is distorted rather than wholly destroyed: major, not critical."
    ),
    "verification_script": script,
    "verification_stdout": stdout.strip(),
    "related_flag_ids": [],
}

submission = {
    "new_tickets": [ticket],
    "clean_audit_summary": None,
    "checks_performed": [
        "Read the technological perspective section in full and checked claim C2 (performance-explainability trade-off, inherent vs approximated explainability, Clever Hans examples) against the extracted claims.",
        "Reviewed forensics.json (0 flags, 0 tables) and confirmed there are no tables, reported test statistics, or replication files in this scope to recompute; statcheck/GRIM-style checks are not applicable to this non-empirical section.",
        "Checked the trade-off argument against the cited Rudin et al. critique: the paper explicitly acknowledges the counter-position and hedges ('cannot be ruled out' for some applications), so this contested literature position was not opened as a ticket.",
        "Checked the husky/wolf snowy-background Clever Hans illustration: it is broadly consistent with the cited explainability literature, so no ticket was opened for it.",
        "Verified the Mount Sinai chest X-ray retelling against the cited Zech et al. (PLoS Medicine 2018) abstract, results and discussion, and ran a standalone Python script recomputing the reported AUC differences and above-chance margins hardcoded from that source.",
    ],
}

out = root / "analysis/pkt_7a33f168f70e_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(out)
print(stdout)
