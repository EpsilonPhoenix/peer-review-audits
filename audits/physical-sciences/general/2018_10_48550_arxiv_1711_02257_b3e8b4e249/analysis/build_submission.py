import json, subprocess, pathlib

root = pathlib.Path("/tmp/apr-swarm-work/paper_aafdb5ba9d3c/data/papers/10_48550_arxiv_1711_02257_b3e8b4e249")
script_a = (root / "analysis/verify_mtfl_significance.py").read_text()
script_b = (root / "analysis/verify_mtfl_ties.py").read_text()
stdout_a = subprocess.run(["python3", str(root / "analysis/verify_mtfl_significance.py")], capture_output=True, text=True, check=True).stdout
stdout_b = subprocess.run(["python3", str(root / "analysis/verify_mtfl_ties.py")], capture_output=True, text=True, check=True).stdout

ticket_a = {
    "violation_type": "non_significant_spin",
    "severity": "medium",
    "title": "MTFL gender and smiles gains described as significant without any reported uncertainty or repeats",
    "summary": "In Section 7.2 the authors conclude that GradNorm significantly improves gender and smiling classification on the MTFL facial-landmark data. Table 3, however, gives only one set of percentages per method, with no repeat-training variability, confidence intervals, or statistical test, and the text gives no per-image predictions needed for a paired test on the same test images. Using the stated 3,000-image test set, the smiling gaps are small enough that standard calculations from the reported percentages do not establish significance for every comparison: at 40x40 the smiling gap versus the Kendall et al. baseline is 1.6 percentage points (independent-proportion p about 0.10), and at 160x160 versus equal weights the worst-case paired calculation from the marginal percentages gives p about 0.056. The gender gaps are larger, so this does not show the method failed; it shows the word significantly is stronger than the reported evidence supports, especially because training-run variability is not reported at all.",
    "headline": "The paper calls the gender and smiling gains significant, but reports no error bars, repeat runs, or statistical test to support that word",
    "impact_tier": "major",
    "claim_ids": ["C5"],
    "direction": "weakens",
    "anchors": [
        {
            "exact_quote": "training set of 10k and a test set of 3k",
            "location": "Section 7.2, MTFL dataset description",
            "source_kind": "text",
            "file_path": "parsed/paper.md"
        },
        {
            "exact_quote": "results as showing that GradNorm significantly improves",
            "location": "Section 7.2, paragraph interpreting Table 3",
            "source_kind": "text",
            "file_path": "parsed/paper.md"
        },
        {
            "exact_quote": "classification accuracy on gender and smiles, while at least",
            "location": "Section 7.2, paragraph interpreting Table 3",
            "source_kind": "text",
            "file_path": "parsed/paper.md"
        },
        {
            "exact_quote": "| Equal Weights | 40x40 | 8.3 | 27.4 | 20.3 | 19.2 | 8.1 | 38.9 |",
            "location": "Table 3, 40x40 Equal Weights row",
            "source_kind": "table",
            "file_path": "parsed/paper.md"
        }
    ],
    "math_or_logic_trace": "Test size n=3000 comes from Section 7.2 (10k training / 3k test). Table 3 percentages are converted to proportions (for example 16.9% = 0.169). For each comparison the trace computes (1) an independent two-proportion z using SE = sqrt(p_g(1-p_g)/n + p_o(1-p_o)/n) and (2) a worst-case paired McNemar bound from the marginals alone, where the discordant fraction is at most p_g+p_o so z_worst = (p_o-p_g)*sqrt(n/(p_g+p_o)); this is the smallest z compatible with the two reported error rates when the unreported pairing of per-image predictions is least favourable. Results: 40x40 gender GradNorm 17.3% vs Equal 20.3% gives p_ind=0.0029, p_worst=0.0074; 40x40 smiles 16.9% vs Kendall 18.5% gives p_ind=0.1044, p_worst=0.1408; 160x160 smiles 15.4% vs Equal 17.4% gives p_ind=0.0364, p_worst=0.0558; 160x160 gender 14.4% vs 18.6% remains small (p_ind about 0.00001, p_worst=0.0001). Thus significance for smiling is not established by the reported marginals alone, no per-image predictions are supplied to compute the actual paired test, and no repeat runs are reported to capture training variability, which is additional to test-set sampling variability. The gender gaps are not overturned by this calculation; the flaw is the unsupported blanket word significantly for gender and smiles together.",
    "verification_script": script_a,
    "verification_stdout": stdout_a,
    "related_flag_ids": []
}

ticket_b = {
    "violation_type": "other",
    "severity": "low",
    "title": "Table 3 caption says GradNorm is superior in all cases, but five of twelve results are exact ties",
    "summary": "The Table 3 caption states that in all cases GradNorm shows superior performance. Counting the table itself at both resolutions, GradNorm is strictly lowest in 7 of the 12 metric-and-resolution combinations and is tied in the other 5: the 40x40 failure rate ties Zhang et al. at 25.0%, and glasses error (8.1%) and pose error (38.9%) are identical for every method at both 40x40 and 160x160. The text explains that glasses and pose always converge to the majority classifier, meaning every method simply gives the majority answer on those two tasks, so those columns show no learned discrimination by any method. The body text partly qualifies the glasses and pose tasks, but the caption claim and the statement that GradNorm outperforms other methods on all tasks apart from those two still omit the 40x40 failure-rate tie, so the every-case superiority wording is contradicted by the paper's own numbers. This is a localized overstatement and does not change the ordering of the gender and smiling percentages.",
    "headline": "GradNorm is not ahead everywhere: five of twelve results are exact ties, including two tasks where every method gives the majority answer",
    "impact_tier": "minor",
    "claim_ids": ["C5"],
    "direction": "weakens",
    "anchors": [
        {
            "exact_quote": "all cases, GradNorm shows superior performance, especially on gender and smiles classification. GradNorm also matches the performance",
            "location": "Table 3 caption",
            "source_kind": "table",
            "file_path": "parsed/paper.md"
        },
        {
            "exact_quote": "| Equal Weights | 40x40 | 8.3 | 27.4 | 20.3 | 19.2 | 8.1 | 38.9 |",
            "location": "Table 3, 40x40 Equal Weights row, showing glasses 8.1% and pose 38.9%",
            "source_kind": "table",
            "file_path": "parsed/paper.md"
        },
        {
            "exact_quote": "both glasses and pose classification always",
            "location": "Section 7.2, paragraph after Table 3",
            "source_kind": "text",
            "file_path": "parsed/paper.md"
        },
        {
            "exact_quote": "converge to the majority classifier.",
            "location": "Section 7.2, paragraph after Table 3",
            "source_kind": "text",
            "file_path": "parsed/paper.md"
        }
    ],
    "math_or_logic_trace": "Hardcode all Table 3 rows for 40x40 (Equal Weights, Zhang et al. 2014, Kendall et al. 2017, GradNorm alpha=0.3) and 160x160 (Equal Weights, Kendall et al. 2017, GradNorm alpha=0.2); lower is better and Zhang et al. has no reported classification values at 40x40. For each of the 6 metrics at each resolution compare GradNorm with the best other reported value: 40x40 gives strictly best for keypoint (8.0 vs 8.2), gender (17.3 vs 20.3) and smiles (16.9 vs 18.5), and ties for failure rate (25.0 vs Zhang 25.0), glasses (8.1 vs 8.1) and pose (38.9 vs 38.9); 160x160 gives strictly best for keypoint, failure rate, gender and smiles, and ties for glasses (8.1) and pose (38.9). Total: 7 strictly best, 5 ties, 0 worse out of 12. Glasses is 8.1% in all 6 method-resolution entries and pose is 38.9% in all 6, consistent with the stated majority-classifier collapse. Therefore superior in all cases is false as written, even though the body text qualifies glasses and pose separately.",
    "verification_script": script_b,
    "verification_stdout": stdout_b,
    "related_flag_ids": []
}

submission = {
    "new_tickets": [ticket_a, ticket_b],
    "clean_audit_summary": None,
    "checks_performed": [
        "Recomputed every Table 3 cell at 40x40 and 160x160: GradNorm is strictly lowest in 7 of 12 metric-and-resolution combinations and tied in 5, with glasses error 8.1% and pose error 38.9% identical for every method at both resolutions.",
        "Using the stated 3,000-image MTFL test set, recomputed independent two-proportion tests and worst-case paired McNemar bounds from the reported gender and smiling percentages for GradNorm versus Equal Weights and versus Kendall et al.",
        "Checked the reported Table 3 percentages against a 3,000-image test set: each value reported to one decimal place maps to an integer count (multiples of 3 images), so no impossible percentage was found.",
        "Compared the keypoint and failure-rate gaps in Table 3 (keypoint gaps of only 0.2 to 0.3 percentage points versus the best other method) with the authors' own statement that the keypoint and failure-rate improvements are likely within error bars.",
        "Checked the deterministic forensics report, which contained no flags for this section, and confirmed that Section 7.2 reports no repeat counts, random seeds, intervals, or per-image predictions for the MTFL runs."
    ]
}

out = root / "analysis/pkt_9297e90b82cd_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n")
print(f"wrote {out}")
print("stdout_a:")
print(stdout_a)
print("stdout_b:")
print(stdout_b)
