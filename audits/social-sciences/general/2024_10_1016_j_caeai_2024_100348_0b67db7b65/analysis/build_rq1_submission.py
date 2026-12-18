import json, subprocess, pathlib

root = pathlib.Path("/tmp/apr-swarm-work/paper_f33e259e0327/data/papers/10_1016_j_caeai_2024_100348_0b67db7b65")
paper = (root / "parsed/paper.md").read_text(encoding="utf-8")
lines = paper.splitlines()

def line_contains(substr):
    for ln in lines:
        if substr in ln:
            return ln
    raise AssertionError(f"not found: {substr!r}")

def anchor(substr, location, kind="text", path="parsed/paper.md"):
    q = line_contains(substr)
    assert q in paper
    return {"exact_quote": q, "location": location, "source_kind": kind, "file_path": path}

def run_script(name):
    p = root / "analysis/scripts_rq1" / name
    script = p.read_text(encoding="utf-8")
    assert "open(" not in script and "parsed/" not in script
    out = subprocess.run(["python3", str(p)], capture_output=True, text=True, check=True)
    return script, out.stdout.rstrip("\n")

s1, o1 = run_script("check1_kappa_n10.py")
s2, o2 = run_script("check2_recode_until_threshold.py")
s3, o3 = run_script("check3_observability_evaluation_count.py")

ticket1 = {
    "violation_type": "impossible_statistic",
    "severity": "high",
    "title": "Table 1 Kappa values cannot come from the stated ten-document reliability coding",
    "headline": "Most agreement scores in Table 1 cannot arise from checking ten documents, as the Methods describe.",
    "impact_tier": "major",
    "claim_ids": ["C1", "C2", "C3"],
    "direction": "weakens",
    "summary": (
        "Section 3.2 says the two researchers reviewed 40 policy documents to build the codebook, then independently "
        "coded ten policy documents and measured Cohen's Kappa for each theme, while Table 1 reports theme counts out of "
        "40 universities with a Kappa for every theme. If Kappa is document-level present/absent coding of those ten "
        "documents, enumerating every possible two-rater table on ten documents shows that ten of the thirteen RQ1 Kappa "
        "values in Table 1 (0.79, 0.68, 0.83, 0.82, 0.66, 0.64, 0.88, 0.72, 0.68 and 0.72) can never occur when rounded to "
        "two decimal places; only 1.00 and 0.80 occur. The two universal themes reported as N=40, Kappa=1.00 also have no "
        "absent universities to disagree about, so at university level their Kappa is 0/0 rather than a discriminating "
        "perfect score. The paper never states a different coding unit or denominator for Kappa, so the reliability "
        "evidence behind the universal compatibility claim, the trialability claims and the rare observability claims "
        "cannot be reproduced as described."
    ),
    "anchors": [
        anchor("two researchers independently reviewed the same set of", "Section 3.2 Analysis"),
        anchor("40 policy documents, identifying emerging themes pertinent to each RQ", "Section 3.2 Analysis"),
        anchor("researchers proceeded to independently code the ten policy", "Section 3.2 Analysis"),
        anchor("Inter-rater reliability was measured using Cohen", "Section 3.2 Analysis"),
        anchor("academic integrity and ethical use of AI (n=40)", "Section 4.1 RQ1-Compatibility"),
        anchor("integration of AI into educational practices (n=40)", "Section 4.2 RQ1-Trialability"),
        anchor("Firstly, continuous evaluation (n=5) is a part of", "Section 4.3 RQ1-Observability"),
    ],
    "math_or_logic_trace": (
        "For binary present/absent coding on n documents, Kappa=(Po-Pe)/(1-Pe) from the 2x2 table (both present a, "
        "rater1 only b, rater2 only c, both absent d). Enumerating all tables with a+b+c+d=10 gives a discrete set of "
        "attainable Kappa values; rounded to 2 dp the reported RQ1 values 0.79, 0.68, 0.83, 0.82, 0.66, 0.64, 0.88, 0.72, "
        "0.68 and 0.72 never appear (10 of 13 themes), leaving only 1.00 (x2) and 0.80 attainable. Separately, for a "
        "theme present in all 40 universities both raters necessarily record 40 present and 0 absent if they agree "
        "perfectly, so Po=1 and Pe=1 and Kappa is 0/0 undefined. Either the stated ten-document procedure is wrong or "
        "the Kappa denominator/unit is undisclosed; in both cases the Table 1 Kappa column is irreproducible as written."
    ),
    "verification_script": s1,
    "verification_stdout": o1,
    "related_flag_ids": [],
}

ticket2 = {
    "violation_type": "other",
    "severity": "medium",
    "title": "Kappa values were produced by re-coding until they passed, with no first-pass agreement reported",
    "headline": "The researchers reworked themes until agreement passed their cutoff, then reported only the passing scores.",
    "impact_tier": "major",
    "claim_ids": ["C1", "C2", "C3"],
    "direction": "weakens",
    "summary": (
        "Section 3.2 states that themes with Cohen's Kappa below 0.61 were discussed, their descriptions refined, and "
        "both researchers re-coded them until substantial agreement (Kappa > 0.61) was achieved, with the resulting "
        "scores documented in the tables. That procedure selects on the outcome: after discussing disagreements and "
        "studying the same material again, the coders are no longer fully independent, and any theme that still failed "
        "would not appear with a failing score. Consistently, all thirteen RQ1 Kappa values in Table 1 lie above 0.61 "
        "(minimum 0.64). Because no first-pass Kappa, number of re-coding rounds, or disagreement counts are reported, "
        "readers cannot tell how reliable the original codebook was or how much of the reported agreement was created "
        "by the refinement loop itself. This inflates the apparent reliability supporting the RQ1 counts without by "
        "itself proving the counts wrong."
    ),
    "anchors": [
        anchor("Kappa score below 0.61, indicative of less than substantial agreement", "Section 3.2 Analysis"),
        anchor("re-coding them by both researchers until a", "Section 3.2 Analysis"),
        anchor("substantial agreement (Cohen", "Section 3.2 Analysis"),
        anchor("academic integrity and ethical use of AI (n=40)", "Section 4.1 RQ1-Compatibility"),
        anchor("integration of AI into educational practices (n=40)", "Section 4.2 RQ1-Trialability"),
    ],
    "math_or_logic_trace": (
        "Stated rule: if Kappa <= 0.61, discuss, refine and re-code until Kappa > 0.61; report the final score. Such a "
        "stopping rule guarantees reported values exceed 0.61 whenever the loop succeeds, regardless of first-pass "
        "agreement. Verification script hardcodes the thirteen Table 1 RQ1 Kappa values [1.00, 0.79, 0.68, 0.83, 0.82, "
        "1.00, 0.66, 0.64, 0.88, 0.72, 0.80, 0.68, 0.72]: minimum is 0.64 and 13 of 13 are > 0.61, exactly as the "
        "guaranteeing procedure produces. No first-pass values are given to estimate the inflation."
    ),
    "verification_script": s2,
    "verification_stdout": o2,
    "related_flag_ids": [],
}

ticket3 = {
    "violation_type": "other",
    "severity": "low",
    "title": "Discussion counts seven observability universities as evaluating impact, but only five were coded as continuous evaluation",
    "headline": "Only five universities were coded as continuously evaluating AI; seven had any observability theme.",
    "impact_tier": "minor",
    "claim_ids": ["C3"],
    "direction": "weakens",
    "summary": (
        "Section 4.3 and Table 1 report seven universities with any observability theme, made up of continuous "
        "evaluation in five, collaboration and discussion in four, and ongoing monitoring in three (the sub-counts "
        "overlap, so they sum to more than seven). Section 5 then describes the seven as universities actively "
        "engaging in evaluation measures for GAI's impact. That conflates the any-theme total with the evaluation "
        "sub-theme: continuous evaluation, the theme actually about periodic evaluation of outcomes, covers five "
        "universities (12.5%), not seven (17.5%). The error overstates evaluators by two universities (40% relative) "
        "but does not overturn the broader point that evaluation was uncommon; if anything the correct figure makes "
        "evaluation rarer."
    ),
    "anchors": [
        anchor("seven universities were adopting a proactive approach towards the integration and monitoring", "Section 4.3 RQ1-Observability"),
        anchor("Firstly, continuous evaluation (n=5) is a part of", "Section 4.3 RQ1-Observability"),
        anchor("Secondproblem_placeholder", "x") if False else anchor("collaboration and discussion (n=4) is a part of", "unused") if False else anchor("Secondly, collaboration and discussion (n=4)", "Section 4.3 RQ1-Observability"),
        anchor("relatively small number of universities (n=7) actively engaging in evaluation", "Section 5 Discussion"),
    ],
    "math_or_logic_trace": (
        "Any-observability union = 7 (Section 4.3). Continuous Evaluation = 5 (Table 1, Section 4.3). Discussion "
        "attaches the evaluation label to n=7. 7-5=2 excess universities; 2/5=40.0% relative overstatement; rates are "
        "7/40=17.5% versus 5/40=12.5%. Sub-theme overlap is legitimate (5+4+3=12 assignments can have union 7, feasible "
        "range 5 to 12), so the flaw is the Discussion's relabelling of the union as evaluation, not the union itself."
    ),
    "verification_script": s3,
    "verification_stdout": o3,
    "related_flag_ids": [],
}

submission = {
    "new_tickets": [ticket1, ticket2, ticket3],
    "clean_audit_summary": None,
    "checks_performed": [
        "Cross-checked every RQ1 count in Sections 4.1-4.3 against Table 1: Compatibility 40/38/33/25/10, Trialability 40/39/38/36/35 and Observability 5/4/3 all match between text and table, so no text-versus-table count mismatch was opened.",
        "Verified sample arithmetic in Section 3.1: regional counts 10+9+8+6+4+3=40 and 41/60=68.3% (reported 68%); no sample-size drift in the RQ1 denominator.",
        "Checked observability union claim: sub-counts 5+4+3=12 assignments with a claimed union of 7 are arithmetically feasible (union range 5 to 12 given overlap), so no arithmetic ticket was opened for the total of seven; only the Discussion relabelling of that union as evaluation was ticketed.",
        "Enumerated all two-rater present/absent tables for n=10 documents (the Section 3.2 reliability sample) and for n=40 universities, and compared attainable rounded Kappa values with all thirteen Table 1 RQ1 Kappa values (Ticket 1).",
        "Tested the perfect-score degeneracy for the two N=40 themes: observed agreement and chance agreement both equal 1, so Kappa is 0/0 at university level.",
        "Checked whether reported Kappa values are all above the 0.61 cutoff in the stated discuss-refine-recode-until-passed procedure (Ticket 2).",
        "Reviewed forensics.json (0 flags) and confirmed its statcheck/GRIM/table-math checks do not cover Kappa attainability, coding-unit denominators, or the re-coding stopping rule.",
        "Inspected Table 1 theme definitions and Section 4.1-4.3 examples for direct contradictions of the coded counts; apparent Queensland 'stricter rules' and collaboration-as-observability passages are interpretive coding choices without a decisive internal contradiction, so no speculative construct ticket was opened.",
    ],
}

out = root / "analysis/pkt_fbdd25ad8455_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"wrote {out}")
for t in submission["new_tickets"]:
    print(t["title"][:70], "| anchors:", len(t["anchors"]))
    for a in t["anchors"]:
        assert a["exact_quote"] in paper, a["exact_quote"][:80]
print("all anchors verbatim in parsed/paper.md")
