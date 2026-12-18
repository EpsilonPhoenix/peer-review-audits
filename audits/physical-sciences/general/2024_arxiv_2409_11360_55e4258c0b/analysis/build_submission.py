import json, subprocess, pathlib

root = pathlib.Path("/tmp/apr-swarm-work/paper_c7875356c1da/data/papers/arxiv_2409_11360_55e4258c0b")
paper = (root/"parsed/paper.md").read_text(encoding="utf-8")

def extract(start, end):
    i = paper.index(start)
    j = paper.index(end, i) + len(end)
    q = paper[i:j]
    assert q in paper
    return q

def run_script(name):
    p = root/"analysis"/name
    script = p.read_text(encoding="utf-8")
    assert "open(" not in script and "parsed/" not in script and "read_text" not in script, name
    out = subprocess.run(["/home/epsilon/Desktop/auto-peer-review/.venv/bin/python", str(p)], capture_output=True, text=True, check=True)
    return script, out.stdout.strip()

s1, o1 = run_script("verify_similarity_df.py")
s2, o2 = run_script("verify_direction_gap.py")
s3, o3 = run_script("verify_did_ci.py")

def anchor(start, end, location):
    return {"exact_quote": extract(start, end), "location": location, "source_kind": "text", "file_path": None}

tickets = [
{
  "violation_type": "identification_flaw",
  "severity": "critical",
  "title": "Pair scores counted as independent despite reuse of the same essays and writers",
  "headline": "The study counts thousands of essay pairs as separate evidence, but they come from only dozens of writers.",
  "impact_tier": "critical",
  "claim_ids": ["C2", "C3"],
  "direction": "weakens",
  "summary": "Each essay was compared with every other essay on the same topic, so the same essay and the same writer contribute to dozens of similarity scores. The paper then treats all of those scores as separate pieces of evidence: 1,104 scores from 24 Indian writers without AI are analysed as if they were 1,104 independent observations, leading to tests with 3,622 or 6,958 degrees of freedom from groups of only 24 to 36 writers (Table 1). Scores sharing an essay or a writer move together, so the reported standard errors are too small and the p<0.001 results and narrow confidence intervals overstate how certain the homogenization increases are. A writer-level analysis is needed before the within-culture and cross-culture increases can be called statistically established at the reported strength.",
  "anchors": [
    anchor("there were $n=24$ Indian participants in the No AI condition", "= 1104$ similarity scores.", "Does AI homogenize writing within cultures? Similarity Analysis, setup paragraph"),
    anchor("$t(3622)=-7.22$", "(Cohen's $d = -0.33$)", "Does AI homogenize writing within cultures? Similarity Analysis, results paragraph"),
    anchor("yielding a distribution of $4 essay topics", "= 2784$ cross-culture similarity scores.", "Does AI homogenize writing across cultures? Similarity Analysis, setup paragraph"),
    anchor("without AI, the mean similarity between Indians and Americans was", "$t(6958)=-17.89$, $p < 0.001$", "Does AI homogenize writing across cultures? Similarity Analysis, results paragraph")
  ],
  "math_or_logic_trace": "Pair counts reproduce the reported degrees of freedom exactly, showing the tests count pairs, not writers: Indian within-culture 4*C(24,2)=1104 and 4*C(36,2)=2520 gives pooled df 1104+2520-2=3622 (reported 3622); American 1624+1624-2=3246 (reported 3246); natural Indian-vs-American without AI 1104+1624-2=2726 (reported 2726); cross-culture 4*24*29=2784 and 4*36*29=4176 gives df 6958 (reported 6958). Each essay is reused with 23 partners (Indian without AI), 35 partners (Indian with AI) or 28 partners (Americans) per topic, and each cross-culture essay is reused for every opposite-culture essay on its topic. An ordinary t-test variance assumes independent observations, but pair scores sharing an essay, a writer or a topic are dependent, so sigma^2*(1/n1+1/n2) with n equal to pair counts understates the true sampling variance. Writers are the randomized, independent units: one averaged score per writer would give at most 58 pooled df for Indians (24+36-2), 56 for Americans (29+29-2) and 51 for the natural cohort comparison, not thousands. The corrected writer-level variance cannot be recovered from pair-level means and standard deviations alone, which is why the reported p<0.001 claims cannot stand as written and a clustered or writer-level reanalysis is required.",
  "verification_script": s1,
  "verification_stdout": o1,
  "related_flag_ids": []
},
{
  "violation_type": "other",
  "severity": "high",
  "title": "Stronger one-way convergence claimed without a test of the difference",
  "headline": "The claimed one-way pull toward American writing rests on a tiny, untested gap between two numbers.",
  "impact_tier": "major",
  "claim_ids": ["C3"],
  "direction": "weakens",
  "summary": "To argue that Indian writing moved toward natural American writing more than American writing moved toward natural Indian writing, the paper compares two effect sizes, -0.22 and -0.12, and treats the ordering as evidence of a stronger one-way pull. No test, standard error or confidence interval for the difference between those two effects is reported, and the gap is only 0.10. Writers are the independent units (24 to 36 per group), at which level the uncertainty around each effect is roughly 0.26 and around the gap roughly 0.37, so the gap is well within noise. Even generously treating each writer's four essays as independent, the gap is only about half its standard error. The directional Western-convergence conclusion is therefore not established by the reported evidence.",
  "anchors": [
    anchor("We computed similarity scores when only one of the two cohorts was using AI:", "Americans using AI.", "Does AI homogenize writing across cultures? Direction of Homogenization"),
    anchor("AI caused Indians to write more similarly to Americans' natural styles", "American writing toward Indian styles.", "Does AI homogenize writing across cultures? Direction of Homogenization, results paragraph")
  ],
  "math_or_logic_trace": "Reported gap = -0.22 - (-0.12) = -0.10 in absolute value 0.10, with no reported test of that difference. Using the standard large-sample standard error for Cohen's d, sqrt(1/n1+1/n2+d^2/(2*(n1+n2-2))), with writers as units (direction 1: 36 Indian-with-AI vs 24 Indian-without-AI against natural American essays; direction 2: 29 American-with-AI vs 29 American-without-AI against natural Indian essays) gives SEs 0.264 and 0.263, SE of the gap about 0.373, gap/SE=0.27 and an approximate 95% interval for the signed gap of [-0.83, 0.63], which includes zero and large effects in the opposite direction. Multiplying every group size by four to treat essays as independent (generous to the paper, since essays share a writer) still gives SE(gap) about 0.186 and gap/SE=0.54. The two comparisons also reuse natural-essay pools, so counting thousands of pairs as independent does not supply a valid test of the difference. Ordering two point estimates is not a test that one is larger than the other.",
  "verification_script": s2,
  "verification_stdout": o2,
  "related_flag_ids": []
},
{
  "violation_type": "non_significant_spin",
  "severity": "medium",
  "title": "Similar-sized change claimed from a non-significant difference test",
  "headline": "A non-significant result is presented as proof that both groups changed by a similar amount.",
  "impact_tier": "minor",
  "claim_ids": ["C2"],
  "direction": "weakens",
  "summary": "The paper tests whether the within-culture similarity increase differed between Indian and American cohorts, obtains p=0.30 with a 95% confidence interval from -0.018 to 0.006, and then states that the increases were statistically similar and that the magnitude of homogenization was similar in both cohorts. Failing to reject a zero difference does not prove that two increases are equal or similar; that would require a pre-set similarity margin and an equivalence test, neither of which is reported with this result. Even on its own terms, the interval allows a cohort difference of up to 0.018 cosine-similarity units. The supported statement is only that no difference was detected, not that similarity of magnitude was demonstrated.",
  "anchors": [
    anchor("a Difference-in-Difference analysis using a regression model showed", "was similar in both cohorts.", "Does AI homogenize writing within cultures? Similarity Analysis, results paragraph")
  ],
  "math_or_logic_trace": "Reported interval [-0.018, 0.006] has midpoint -0.006 and width 0.024, implying a standard error of about 0.024/(2*1.96)=0.0061 and midpoint/SE=-0.98, consistent with p=0.30 for a test of zero difference. Values from -0.018 to 0.006 remain compatible with the reported interval, so a cohort difference as large as 0.018 cosine units in one direction is not ruled out. An equivalence claim would need the whole interval to lie inside a pre-specified margin such as [-m, m] together with an equivalence test; no margin or such test accompanies the quoted result. Non-significance therefore cannot be converted into demonstrated similarity.",
  "verification_script": s3,
  "verification_stdout": o3,
  "related_flag_ids": []
}
]

submission = {
  "new_tickets": tickets,
  "clean_audit_summary": None,
  "checks_performed": [
    "Triaged the automated sample-size flag: Table 1 group counts 24+29+36+29=118 match the total of 118 participants, so 24 is the Indian without-AI subgroup rather than unexplained attrition; no ticket opened for that flag.",
    "Recomputed every within-culture and cross-culture pair count and pooled degrees of freedom from the Table 1 participant counts and four topics; the counts reproduce reported df 3622, 3246, 2726 and 6958 exactly.",
    "Checked pair-level arithmetic that is not itself disputed: t values imply d=-0.261 and -0.332 versus reported -0.26 and -0.33, and the cross-culture t=-17.89 with reported SDs 0.11 and 0.13 implies a mean difference of 0.052, within rounding of the reported 0.48 to 0.54; no separate arithmetic ticket opened for those values.",
    "Quantified the direction-of-homogenization gap (-0.22 versus -0.12) using participant-level standard errors for Cohen's d and a generous essay-level bound treating all four essays per writer as independent.",
    "Derived the implied standard error, midpoint and compatible cohort differences from the reported difference-in-differences interval [-0.018, 0.006] with p=0.30.",
    "Reviewed Table 1 and the homogenization sections; no raw essays, embeddings or analysis code were available to fit a writer-level clustered model, so no corrected p-value was invented from pair-level summaries alone."
  ]
}

out = root/"analysis/pkt_317dc396f07c_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
print(out)
for t in tickets:
    print(t["title"], [len(a["exact_quote"]) for a in t["anchors"]])
