import json, pathlib
root = pathlib.Path(".")
paper = (root/"parsed/paper.md").read_text(encoding="utf-8")
def q(s):
    assert s in paper, f"quote not found: {s!r}"
    return s

script1 = (root/"analysis/check_dgr_rank.py").read_text(encoding="utf-8")
script2 = (root/"analysis/check_icarl_er.py").read_text(encoding="utf-8")
stdout1 = """Task-IL: DGR=71.40% rank 9 of 11; best non-baseline=BI-R 79.14% (gap 7.74 pp); above None (61.43%) by 9.97 pp
Domain-IL: DGR=20.52% rank 7 of 9; best non-baseline=ER 39.00% (gap 18.48 pp); above None (18.42%) by 2.10 pp
Class-IL: DGR=9.67% rank 8 of 11; best non-baseline=Generative Classifier 46.83% (gap 37.16 pp); above None (7.71%) by 1.96 pp"""
stdout2 = """Split CIFAR-100 Class-IL iCaRL vs ER: 37.83 - 37.57 = 0.26 pp; SE(diff)=0.297; z=0.88; two-sided normal p=0.381; relative to ER = 0.69%
Split MNIST Class-IL iCaRL vs ER (contrast): 92.49 - 88.79 = 3.70 pp; SE(diff)=0.233; z=15.86; two-sided normal p=1.13e-56; relative to ER = 4.17%"""

ticket1 = {
  "violation_type": "other",
  "severity": "medium",
  "title": "Unqualified replay ranking claim contradicted for DGR on Split CIFAR-100",
  "headline": "One replay method finishes near the bottom on CIFAR-100, not among the leaders",
  "impact_tier": "minor",
  "claim_ids": ["C3"],
  "direction": "weakens",
  "summary": "The Results text says replay-based methods were among the top performers in each scenario on both protocols. In Table 3 for Split CIFAR-100, however, DGR — listed there as a replay method — ranks 9th of 11 in task-incremental learning, 7th of 9 in domain-incremental learning and 8th of 11 in class-incremental learning. In the two harder scenarios it is only about 2 percentage points above the None lower target and 18 to 37 points below the best method. The paper itself later notes that DGR did not perform well on this protocol, so the general sentence overstates the CIFAR-100 evidence; other replay methods such as ER and BI-R do perform near the top, which is why this is a localized wording problem rather than a collapse of the replay conclusion.",
  "anchors": [
    {"exact_quote": q("and replay-based methods were among the top performers in each"), "location": "Results text, paragraph beginning 'Replay-based methods performed relatively well'", "source_kind": "text", "file_path": "parsed/paper.md"},
    {"exact_quote": q("| Replay | DGR | - | Yes | 71.40 (±0.32) | 20.52 (±0.43) | 9.67 (±0.22) |"), "location": "Table 3 (Split CIFAR-100), DGR row", "source_kind": "table", "file_path": "parsed/paper.md"},
    {"exact_quote": q("|  | ER | 100 | - | 76.43 (±0.24) | 39.00 (±0.34) | 37.57 (±0.21) |"), "location": "Table 3 (Split CIFAR-100), ER row (best domain-incremental method)", "source_kind": "table", "file_path": "parsed/paper.md"},
    {"exact_quote": q("observed with Split CIFAR-100. In particular, DGR did not perform well"), "location": "Results text, paragraph on generative-model methods", "source_kind": "text", "file_path": "parsed/paper.md"}
  ],
  "math_or_logic_trace": "Ranking all Table 3 entries within each scenario (10 seeds): DGR task-incremental 71.40% is 9th of 11 and 7.74 points below the best non-baseline method (BI-R, 79.14%); domain-incremental 20.52% is 7th of 9, 18.48 points below ER (39.00%) and only 2.10 points above None (18.42%); class-incremental 9.67% is 8th of 11, 37.16 points below the Generative Classifier (46.83%) and only 1.96 points above None (7.71%). The standalone script recomputes these ranks and gaps from the hardcoded Table 3 values. Hence the unqualified statement that replay-based methods were among the top performers in each scenario does not hold for DGR on Split CIFAR-100, even though ER/BI-R support a narrower family-level reading.",
  "verification_script": script1,
  "verification_stdout": stdout1
}

ticket2 = {
  "violation_type": "non_significant_spin",
  "severity": "medium",
  "title": "No clear iCaRL advantage over ER in Table 3 CIFAR-100 class-incremental results",
  "headline": "On CIFAR-100, iCaRL and ER are effectively tied in class-incremental learning",
  "impact_tier": "minor",
  "claim_ids": ["C4"],
  "direction": "weakens",
  "summary": "The Results text says a clear improvement over ER was only observed with iCaRL when the memory buffer was relatively small. That description fits Split MNIST, where iCaRL beats ER by 3.70 points in class-incremental learning, but not the Split CIFAR-100 numbers in Table 3 at the reported budget of 100 examples per class: iCaRL scores 37.83% and ER 37.57%, a difference of only 0.26 points (under 1% in relative terms). Using the reported standard errors, the difference is under one standard error of the difference. Table 3 therefore shows no clear iCaRL advantage on CIFAR-100, so the sentence needs the protocol distinction made explicit. This does not affect the separate finding that ER beats A-GEM clearly on CIFAR-100.",
  "anchors": [
    {"exact_quote": q("memory buffer (Extended Data Fig. 1). A clear improvement over ER"), "location": "Results text, paragraph on methods using stored data", "source_kind": "text", "file_path": "parsed/paper.md"},
    {"exact_quote": q("was only observed with iCaRL, and only when the size of the memory"), "location": "Results text, paragraph on methods using stored data (following sentence fragment)", "source_kind": "text", "file_path": "parsed/paper.md"},
    {"exact_quote": q("|  | iCaRL | 100 | - | - | - | 37.83 (±0.21) |"), "location": "Table 3 (Split CIFAR-100), iCaRL row, class-incremental column", "source_kind": "table", "file_path": "parsed/paper.md"},
    {"exact_quote": q("|  | ER | 100 | - | 76.43 (±0.24) | 39.00 (±0.34) | 37.57 (±0.21) |"), "location": "Table 3 (Split CIFAR-100), ER row, class-incremental column", "source_kind": "table", "file_path": "parsed/paper.md"}
  ],
  "math_or_logic_trace": "Table 3 class-incremental (10 seeds, budget 100/class): iCaRL 37.83 +- 0.21 vs ER 37.57 +- 0.21, difference = 0.26 points. With SE(diff)=sqrt(0.21^2+0.21^2)=0.297 (the paper reports no paired per-seed differences), z=0.88, two-sided normal p=0.381; relative difference = 0.69%. By contrast Split MNIST class-incremental in Table 2: iCaRL 92.49 +- 0.12 vs ER 88.79 +- 0.20, difference = 3.70 points, z=15.86. The standalone script recomputes both contrasts from the hardcoded table values. So 'clear improvement' is supported on Split MNIST but not by the CIFAR-100 Table 3 numbers (0.26 points is also practically negligible regardless of pairing).",
  "verification_script": script2,
  "verification_stdout": stdout2
}

submission = {
  "new_tickets": [ticket1, ticket2],
  "clean_audit_summary": None,
  "checks_performed": [
    "Recomputed all Table 3 (Split CIFAR-100, 10 seeds) within-scenario rankings and gaps to best method and to None/Joint baselines from the reported means, including DGR ranks 9/11, 7/9 and 8/11 across task/domain/class-incremental learning.",
    "Recomputed pairwise differences from reported means and standard errors (independent-SE approximation, since no paired per-seed differences are reported): ER vs A-GEM on CIFAR-100 (+3.13, +18.49, +17.19 points; all clearly supported), EWC/SI vs None in class-incremental learning (+0.53/+0.39 points, near lower target as stated), Generative Classifier vs BI-R in class-incremental learning (+21.02 points, supported), and BI-R vs Joint in task-incremental learning (+0.36 points, not significant; Joint 'upper target' exceedance checked and not ticketed because generative methods use disclosed extra capacity).",
    "Recomputed iCaRL vs ER class-incremental differences: CIFAR-100 Table 3 +0.26 points (z=0.88, p=0.381 from reported SEMs) versus Split MNIST Table 2 +3.70 points (z=15.86), with a standalone hardcoded script.",
    "Checked cross-scenario ordering claims on CIFAR-100: raw Task>Domain>Class holds for all incremental methods and EWC/SI collapse pattern holds both raw and chance-corrected (Domain 10 outputs = 10% chance, Class 100 outputs = 1% chance, per Methods); the Joint baseline raw reversal (Domain 46.85% vs Class 49.78%) and chance-corrected absolute reversals for some methods were examined, but gaps to the Joint target within each scenario still widen from Domain- to Class-IL, so no ticket was opened on the difficulty-ordering sentence.",
    "Checked SEM plausibility for n=10 (implied SD = SEM*sqrt(10); largest is A-GEM class-incremental SD about 4.59 points, no impossible values) and verified FROMP omission on CIFAR-100 is disclosed in the Table 3 caption ('not able to run the method FROMP on this protocol'), so no ticket was opened on the omission itself.",
    "Cross-read Results/Discussion sentences on replay rankings, generative-replay failure for DGR, Generative Classifier (46.83%) vs BI-R (25.81%) gap, and stored-data comparisons against every Table 3 row; only the two ticketed wording/evidence mismatches were judged verifiable and substantive."
  ]
}
out = root/"analysis/pkt_a972e24aae05_submission.json"
out.write_text(json.dumps(submission, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
print("wrote", out)
