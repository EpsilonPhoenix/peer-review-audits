import json, subprocess, pathlib
root = pathlib.Path(".")
script1 = (root/"analysis/verify_grading_contradiction.py").read_text()
script2 = (root/"analysis/verify_search_appendix_contradiction.py").read_text()
out1 = subprocess.check_output(["python3","analysis/verify_grading_contradiction.py"], text=True).rstrip("\n")
out2 = subprocess.check_output(["python3","analysis/verify_search_appendix_contradiction.py"], text=True).rstrip("\n")

ticket1 = {
    "violation_type": "other",
    "severity": "high",
    "title": "Contradictory instructions on grading practice recommendations",
    "summary": "Section 3.7.1 states that because no rating of evidence quality is provided in a scoping review, recommendations for practice cannot be graded. Section 3.7.4 states that no assessment of methodological quality takes place, yet says that if implications for practice are included the JBI Grades of Recommendation must be used. A reader following the chapter therefore receives opposite unconditional instructions: grading practice recommendations is impossible, and grading is mandatory whenever practice implications are offered. Neither passage mentions the Section 1.2 qualification that a formal quality assessment is generally not performed unless otherwise specified, which is the only stated route that could reconcile the two instructions. Authors cannot tell whether to omit grades, supply grades without an appraisal to base them on, or first add an appraisal that the rest of the chapter says is not performed.",
    "headline": "The guide says practice recommendations both cannot and must be graded",
    "impact_tier": "major",
    "claim_ids": ["C2"],
    "direction": "weakens",
    "anchors": [
        {"exact_quote": "recommendations for practice cannot be graded.", "location": "Section 3.7.1 Discussion", "source_kind": "text", "file_path": "parsed/paper.md"},
        {"exact_quote": "In a scoping review no rating of the quality of evidence is provided", "location": "Section 3.7.1 Discussion", "source_kind": "text", "file_path": "parsed/paper.md"},
        {"exact_quote": "no assessment of methodological quality takes place", "location": "Section 3.7.4 Implications for practice", "source_kind": "text", "file_path": "parsed/paper.md"},
        {"exact_quote": "Grades of Recommendation must be used (The Joanna Briggs Institute, 2014).", "location": "Section 3.7.4 Implications for practice", "source_kind": "text", "file_path": "parsed/paper.md"},
        {"exact_quote": "assessment of methodological quality of the included studies of a scoping review is generally", "location": "Section 1.2 JBI scoping reviews", "source_kind": "text", "file_path": "parsed/paper.md"}
    ],
    "math_or_logic_trace": "Premise A (Section 3.7.1): no quality rating is provided, therefore recommendations for practice cannot be graded. Premise B (Section 3.7.4): no methodological quality assessment takes place, but if practice implications are included the Grades of Recommendation must be used. B presupposes a gradeable practice recommendation while A denies gradeability under the chapter's own no-appraisal rule. The Section 1.2 exception (assessment generally not performed unless otherwise specified) is not invoked in either passage, so no stated condition distinguishes when A applies from when B applies. An author complying with B therefore violates A, and an author complying with A therefore violates B.",
    "verification_script": script1,
    "verification_stdout": out1,
    "related_flag_ids": []
}

ticket2 = {
    "violation_type": "other",
    "severity": "high",
    "title": "Conflicting minimum numbers of appended search strategies for the final review",
    "summary": "Section 3.4.4, for the final scoping review report, requires the detailed search strategy for a minimum of three major databases to be appended, ideally for every database searched, and calls clear search documentation vital to scientific validity. Appendix I, listed under the two required appendices for a JBI scoping review, requires only that a detailed search strategy for at least one major database must be appended. A final review that appends just one full strategy satisfies Appendix I but falls two databases short of Section 3.4.4. The chapter also gives the at-least-one rule for the earlier protocol stage in Section 2.5, but it does not explain that the final-report Appendix I rule is meant to be read subject to the stricter three-database rule, leaving two different minima for the same final report.",
    "headline": "The guide requires either one or at least three full database searches to be printed",
    "impact_tier": "major",
    "claim_ids": ["C5"],
    "direction": "weakens",
    "anchors": [
        {"exact_quote": "minimum of three major bibliographic citation databases", "location": "Section 3.4.4 Search strategy", "source_kind": "text", "file_path": "parsed/paper.md"},
        {"exact_quote": "A detailed search strategy for at least one of the major databases searched must be appended.", "location": "Appendix I Search strategy, Section 4 Review Appendices", "source_kind": "appendix", "file_path": "parsed/paper.md"},
        {"exact_quote": "strategy for at least one database should be included as an appendix to the protocol.", "location": "Section 2.5 Search strategy", "source_kind": "text", "file_path": "parsed/paper.md"},
        {"exact_quote": "Clear documentation of the search strategy is a vital component of the scientific validity of any", "location": "Section 3.4.4 Search strategy", "source_kind": "text", "file_path": "parsed/paper.md"}
    ],
    "math_or_logic_trace": "Let the Section 3.4.4 minimum be 3 databases and the Appendix I minimum be 1 database. Shortfall = 3 - 1 = 2 databases. Any final report appending exactly 1 full strategy passes Appendix I (1 >= 1) and fails Section 3.4.4 (1 < 3). No priority or superseding rule is stated. The Section 2.5 at-least-one rule applies to the protocol appendix, a different stage from the final review governed by Section 3.4.4 and Appendix I, so it does not resolve which final-report minimum applies.",
    "verification_script": script2,
    "verification_stdout": out2,
    "related_flag_ids": []
}

submission = {
    "new_tickets": [ticket1, ticket2],
    "clean_audit_summary": None,
    "checks_performed": [
        "Checked the chapter for reported statistical tests, effect estimates, p-values and sample sizes: none are reported, and Table 11.1 (scoping review frameworks) and the Appendix data extraction template contain no empirical study data, so no statcheck, GRIM or table-arithmetic replication was applicable.",
        "Triaged the deterministic forensics output: zero flags were raised across statcheck, GRIM, table math, sample drift, p-value density, retractions, prompt injection, seeded RNG and matrix checks, consistent with the absence of quantitative results.",
        "Cross-checked the quality-assessment statements in Section 1.2 against the implications-for-practice instructions in Sections 3.3.7, 3.7.1 and 3.7.4, and verified the grading contradiction with a standalone script.",
        "Cross-checked every stated minimum number of appended full search strategies in Section 2.5 (protocol), Section 3.4.4 (final report) and Appendix I (required appendices), and verified the 3-versus-1 conflict with a standalone script (difference of 2 databases).",
        "Checked PCC congruence, the three-step search description, extraction and presentation categories, title and authorship requirements, and the Appendix extraction template against Sections 2.4-2.7 and 3.4.3-3.4.5; apart from the two tickets opened, remaining wording and numbering irregularities do not change any requirement, so no further tickets were opened.",
        "Verified every EvidenceAnchor quote character-for-character against the chapter text before submission."
    ]
}

out_path = root/"analysis/pkt_b69fd4668f58_submission.json"
out_path.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n")
print(f"Wrote {out_path}")
print(out1)
print(out2)
