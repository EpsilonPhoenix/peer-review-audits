import json, pathlib

script1 = """# Hardcoded accuracy values from the paper's ImageNet-R results table
# (CODA-P vs DualPrompt, 5/10/20 tasks) and its dual-shift results table (5 tasks).
coda_5, dual_5 = 76.51, 73.05
coda_10, dual_10 = 75.45, 71.32
coda_20, dual_20 = 72.37, 67.87
coda_dual, dual_dual = 71.35, 66.98
print(f"5-task gain: {coda_5 - dual_5:.2f}")
print(f"10-task gain: {coda_10 - dual_10:.2f}")
print(f"20-task gain: {coda_20 - dual_20:.2f}")
print(f"dual-shift gain: {coda_dual - dual_dual:.2f}")
print(f"dual-shift minus 5-task gain: {(coda_dual - dual_dual) - (coda_5 - dual_5):.2f}")
"""

stdout1 = """5-task gain: 3.46
10-task gain: 4.13
20-task gain: 4.50
dual-shift gain: 4.37
dual-shift minus 5-task gain: 0.91"""

script2 = """# Hardcoded values from the DomainNet panel of the paper's CIFAR-100 and DomainNet table
# (5-task DomainNet, 3 trials): LwF.MC 74.78, CODA-P 73.24, DualPrompt 70.73.
lwf, coda, dual = 74.78, 73.24, 70.73
print(f"CODA-P minus DualPrompt on DomainNet: {coda - dual:.2f}")
print(f"LwF.MC minus CODA-P on DomainNet: {lwf - coda:.2f}")
print(f"Highest of the three: {'LwF.MC' if lwf == max(lwf, coda, dual) else 'other'}")
"""

stdout2 = """CODA-P minus DualPrompt on DomainNet: 2.51
LwF.MC minus CODA-P on DomainNet: 1.54
Highest of the three: LwF.MC"""

ticket1 = {
    "violation_type": "table_arithmetic_error",
    "severity": "low",
    "title": "Dual-shift section cites the wrong standard-benchmark gain",
    "headline": "The comparison behind the new dual-shift result uses the wrong earlier gain, making the two gains look almost equal when they are not.",
    "impact_tier": "minor",
    "claim_ids": ["C2"],
    "direction": "weakens",
    "anchors": [
        {
            "exact_quote": "Compared to 5-task ImageNet-R where our method improves SOTA by 4.5% average accuracy, we see a 4.4% improvement on this 5-task benchmark with similar forgetting margins.",
            "location": "Experiments, section on the new dual-shift benchmark",
            "source_kind": "text",
            "file_path": "parsed/paper.md",
        },
        {
            "exact_quote": r"| DualPrompt | $73.05 \pm 0.50$ | $\bm{2.64 \pm 0.17}$ | $71.32 \pm 0.62$ | $1.71 \pm 0.24$ | $67.87 \pm 1.39$ | $1.07 \pm 0.14$ |",
            "location": "Table 1, ImageNet-R results, DualPrompt row (5-task, 10-task and 20-task columns)",
            "source_kind": "table",
            "file_path": "parsed/paper.md",
        },
        {
            "exact_quote": r"| CODA-P | $\bm{76.51 \pm 0.38}$ | $2.99 \pm 0.19$ | $\bm{75.45 \pm 0.56}$ | $\bm{1.64 \pm 0.10}$ | $\bm{72.37 \pm 1.19}$ | $\bm{0.96 \pm 0.15}$ |",
            "location": "Table 1, ImageNet-R results, CODA-P row (5-task, 10-task and 20-task columns)",
            "source_kind": "table",
            "file_path": "parsed/paper.md",
        },
        {
            "exact_quote": r"| CODA-P | $\bm{71.35 \pm 0.08}$ | $2.56 \pm 0.26$ |",
            "location": "Table 3, dual-shift ImageNet-R results, CODA-P row",
            "source_kind": "table",
            "file_path": "parsed/paper.md",
        },
    ],
    "summary": "The dual-shift section says that, compared with the similar 5-task ImageNet-R test where the method improves the prior best result by 4.5 points, the new dual-shift test shows a 4.4-point improvement. In the paper's own ImageNet-R table, the 5-task improvement over DualPrompt is 76.51 minus 73.05, or 3.46 points. The 4.5-point figure is the 20-task improvement (72.37 minus 67.87). The dual-shift improvement itself, 71.35 minus 66.98 = 4.37 points, is correctly rounded to 4.4, so the main dual-shift number stands; only the comparison sentence misstates the comparable 5-task gain and therefore the implied similarity between the two gains.",
    "math_or_logic_trace": "5-task ImageNet-R gain from Table 1: 76.51 - 73.05 = 3.46, not 4.5. 20-task gain: 72.37 - 67.87 = 4.50, which is where the 4.5 figure comes from. Dual-shift gain from Table 3: 71.35 - 66.98 = 4.37, correctly reported as 4.4 after rounding. Hence dual-shift gain minus comparable 5-task gain = 4.37 - 3.46 = 0.91 points, not roughly 4.4 - 4.5 = -0.1 as the sentence implies.",
    "verification_script": script1,
    "verification_stdout": stdout1,
    "related_flag_ids": [],
}

ticket2 = {
    "violation_type": "other",
    "severity": "low",
    "title": "DomainNet heading overstates the overall win",
    "headline": "On DomainNet the new method beats the named prior method but is not the highest scorer overall, so a blanket state-of-the-art heading is too broad.",
    "impact_tier": "minor",
    "claim_ids": ["C3"],
    "direction": "weakens",
    "anchors": [
        {
            "exact_quote": "### CODA-P sets the SOTA on existing benchmarks",
            "location": "Experiments section heading covering the existing benchmarks",
            "source_kind": "text",
            "file_path": "parsed/paper.md",
        },
        {
            "exact_quote": "These tables illustrate a similar story to the ImageNet-R benchmarks, with improvements of +3.2% and +2.5%, respectively.",
            "location": "Experiments, paragraph on the CIFAR-100 and DomainNet results",
            "source_kind": "text",
            "file_path": "parsed/paper.md",
        },
        {
            "exact_quote": r"We do note that, surprisingly, LwF \cite{li2016learning} slightly outperforms prompting on this benchmark.",
            "location": "Experiments, paragraph on the CIFAR-100 and DomainNet results, sentence after the reported gains",
            "source_kind": "text",
            "file_path": "parsed/paper.md",
        },
    ],
    "summary": "The section heading presents the method as setting the state of the art on existing benchmarks, and the text reports a 2.5-point gain over DualPrompt on DomainNet. That gain is correct: 73.24 minus 70.73 is 2.51 points over 3 trials. However, in the same DomainNet panel LwF.MC scores 74.78, which is 1.54 points above the new method's 73.24, so the new method is not the overall winner on that benchmark. The following sentence does acknowledge that LwF beats prompting there, which limits the problem to the broad heading rather than a hidden result.",
    "math_or_logic_trace": "DomainNet panel values (3 trials): CODA-P 73.24, DualPrompt 70.73, LwF.MC 74.78. CODA-P minus DualPrompt = 73.24 - 70.73 = 2.51, matching the reported +2.5. LwF.MC minus CODA-P = 74.78 - 73.24 = 1.54, so LwF.MC, not CODA-P, has the highest DomainNet score among the compared methods. The gain over DualPrompt is therefore accurate, but an unqualified state-of-the-art heading does not hold for DomainNet.",
    "verification_script": script2,
    "verification_stdout": stdout2,
    "related_flag_ids": [],
}

submission = {
    "new_tickets": [ticket1, ticket2],
    "clean_audit_summary": None,
    "checks_performed": [
        "Recomputed the dual-shift headline gain from the dual-shift table: CODA-P 71.35 minus DualPrompt 66.98 equals 4.37 points, correctly rounded to the reported 4.4.",
        "Recomputed every ImageNet-R gain in the main results table (5-task 3.46, 10-task 4.13, 20-task 4.50) and found the dual-shift section's sentence attributing 4.5 points to the 5-task setting does not match the 5-task values.",
        "Recomputed the 10-task CIFAR-100 gain: CODA-P 86.25 minus DualPrompt 83.05 equals 3.20 points, matching the reported +3.2, and confirmed the same values appear in both the main CIFAR-100/DomainNet table and the appendix CIFAR-100 table.",
        "Checked the DomainNet panel of the CIFAR-100 and DomainNet table in the paper itself: the extracted table text shows only the CIFAR-100 panel, but the paper's DomainNet panel gives CODA-P 73.24 and DualPrompt 70.73 over 3 trials, a 2.51-point gain matching the reported +2.5; the same panel gives LwF.MC 74.78, above CODA-P.",
        "Checked dual-shift forgetting values (CODA-P 2.56 versus DualPrompt 2.21) and the smaller parameter-matched variant on the dual-shift test (69.73 versus DualPrompt 66.98, a 2.75-point gain); no arithmetic discrepancy affecting the headline dual-shift gain was found there.",
        "Read the dual-shift construction description in the appendix (5 tasks of 40 classes, 8 of 15 image types removed from each task's training data, evaluation data unchanged) and compared it with the main-text description; outside the 4.5-point comparison sentence, no internal contradiction that changes the reported dual-shift difference was found.",
        "Triaged the automatic forensics checks, which reported no flags, and verified the relevant table differences directly with standalone calculations rather than relying on those checks.",
    ],
}

out = pathlib.Path("/tmp/apr-swarm-work/paper_c024e454cb21/data/papers/arxiv_2211_13218_071aaa01db/analysis/pkt_dd5adbde8bcf_submission.json")
out.write_text(json.dumps(submission, indent=2) + "\n")
print(f"wrote {out}")
