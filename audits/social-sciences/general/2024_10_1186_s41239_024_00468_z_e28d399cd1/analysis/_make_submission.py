import json

script = r'''# Standalone verification: compares reported percentages/counts in the paper text
# with the theme frequencies in Table 3 and the coded counts in Table 1/Table 2.
# No files are read; all numbers are hardcoded from the paper.

# Table 3 frequencies (paper's own coding summary):
# S1 Immediate and diverse feedback = 5 times
# S2 Perceived unbiased feedback = 4
# S3 Self-assessment = 8
# S4 Student academic integrity = 20
# T1 More diverse and innovative assessment = 10
# T2 Possible poor student development of essential skills = 5
# T3 Teachers Assessment Literacy = 10
# T4 Balancing GenAI and Human assessment = 12
# T5 Teacher beliefs about assessment = 4
# T6 Assessment driven teaching = 5
# I1 New Literacy and Professional Development = 9
# I2 Shifting Educational Focus and Rethinking learning objectives = 3
# I3 Disrupting traditional assessment methods = 14
# I4 Redesigning assessment policies = 5
# I5 More interdisciplinary assessment = 2

# Denominators reported in text:
# "Twenty-seven of the reviewed articles..." (student level) => 27
# "31 reviewed articles..." (teacher level) => 31
# "26 reviewed articles..." (institution level) => 26
# "32 empirical studies" retained total => 32

table3 = {
    "S1": 5, "S2": 4, "S3": 8, "S4": 20,
    "T1": 10, "T2": 5, "T3": 10, "T4": 12, "T5": 4, "T6": 5,
    "I1": 9, "I2": 3, "I3": 14, "I4": 5, "I5": 2,
}

# Reported claims (from paper text) as (label, reported_numerator_or_pct, denominator, reported_text)
checks = [
    ("S1 immediate/diverse feedback (text says 13% of 27)", 13, 27, "percent", table3["S1"]),
    ("S2 perceived unbiased feedback (text says 11% of 27)", 11, 27, "percent", table3["S2"]),
    ("S3 self-assessment (text says 22% of 27)", 22, 27, "percent", table3["S3"]),
    ("S4 academic integrity (text says 54% of reviewed articles; denom 32)", 54, 32, "percent", table3["S4"]),
    ("S4 academic integrity (text says 54% of reviewed articles; denom 27)", 54, 27, "percent", table3["S4"]),
    ("T1 more diverse/innovative assessment (text says 29% of 31)", 29, 31, "percent", table3["T1"]),
    ("T2 poor student development of essential skills (text says 17 of 31)", 17, 31, "count", table3["T2"]),
    ("T4 balancing GenAI and human assessment (text says 26% of 31)", 26, 31, "percent", table3["T4"]),
]

print("Verification of reported theme counts/percentages vs Table 3 frequencies")
print("=" * 72)
mismatches = 0
for label, reported, denom, kind, actual in checks:
    if kind == "percent":
        implied = reported / 100.0 * denom
        actual_pct = actual / denom * 100.0
        ok = abs(implied - actual) < 0.6  # allow small rounding
        print(f"{label}")
        print(f"  reported: {reported}% of {denom} => implied count {implied:.2f}")
        print(f"  Table 3 count: {actual} => {actual_pct:.2f}% of {denom}")
        print(f"  MATCH: {ok}")
    else:
        ok = (reported == actual)
        actual_pct = actual / denom * 100.0
        print(f"{label}")
        print(f"  reported count: {reported} of {denom}")
        print(f"  Table 3 count: {actual} of {denom} ({actual_pct:.2f}%)")
        print(f"  MATCH: {ok}")
    if not ok:
        mismatches += 1
    print()

print(f"Total mismatches: {mismatches} out of {len(checks)} checks")
# Also show the denominators implied by Table 3 totals
print()
print("Context: Table 3 gives S1+S2+S3+S4 frequencies as 5,4,8,20 (sum 37 mentions across 27 articles).")
print("Context: Table 3 gives T1-T6 frequencies as 10,5,10,12,4,5 (sum 46 mentions across 31 articles).")
print("Context: Table 3 gives I1-I5 frequencies as 9,3,14,5,2 (sum 33 mentions across 26 articles).")
'''

submission = {
    "new_tickets": [
        {
            "violation_type": "table_arithmetic_error",
            "severity": "medium",
            "title": "Reported theme percentages and counts do not match Table 3 frequencies",
            "summary": (
                "Several percentages/counts reported in the Results text do not match the theme frequencies "
                "shown in Table 3 (and the coded study counts in Table 1/Table 2). Examples: the text reports "
                "13% of 27 for immediate/diverse feedback but Table 3 shows 5 times (18.5% of 27); 11% of 27 for "
                "perceived unbiased feedback but Table 3 shows 4 (14.8%); 22% of 27 for self-assessment but Table 3 "
                "shows 8 (29.6%); 54% of reviewed articles for academic integrity but Table 3 shows 20 (62.5% of 32, "
                "or 74.1% of 27); 29% of 31 for more diverse/innovative assessment but Table 3 shows 10 (32.3%); "
                "17 of 31 for possible poor student development of essential skills but Table 3 shows 5 (16.1%); and "
                "26% of 31 for balancing AI and human assessment but Table 3 shows 12 (38.7%). These mismatches "
                "distort the reported prevalence of key themes, though the qualitative themes themselves remain supported."
            ),
            "headline": "Reported theme percentages in the results do not match the paper's own coding table",
            "impact_tier": "major",
            "claim_ids": ["C2", "C3"],
            "direction": "weakens",
            "anchors": [
                {
                    "exact_quote": "Thirteen percent of the twenty-seven articles revealed that students could get immediate and feedback or preliminary grades and comments from GenAI anytime and anywhere.",
                    "location": "Results and findings, Immediate and diverse feedback",
                    "source_kind": "text",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": "Eleven percent of the twenty-seven reviewed articles suggested that, when compared to",
                    "location": "Results and findings, Perceived unbiased feedback",
                    "source_kind": "text",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": "Twenty-two percent of the twenty-seven reviewed articles demonstrated that GenAI can",
                    "location": "Results and findings, Self-assessment",
                    "source_kind": "text",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": "Fifty-four percent of the reviewed articles highlighted that the emergence of GenAI",
                    "location": "Results and findings, Student academic integrity",
                    "source_kind": "text",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": "According to seventeen of the 31 reviewed articles, teachers are concerned about student overreliance on ChatGPT.",
                    "location": "Results and findings, Possible poor student development of essential skills",
                    "source_kind": "text",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": "Twenty-nine percent of the 31 reviewed articles suggested that more diverse and innovative assessment was needed, which aligns with the previous findings on teacher assessment literacy.",
                    "location": "Results and findings, More diverse and innovative assessment",
                    "source_kind": "text",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": "Twenty-six percent of the 31 reviewed articles encouraged teachers to use GenAI in their",
                    "location": "Results and findings, Balancing GenAI and human assessment",
                    "source_kind": "text",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": "Immediate and diverse feed-\nback (5 times)\nPerceived unbiased feedback\n(4)\nSelf-assessment (8)\nStudent academic integrity\n(20)",
                    "location": "Table 3, row 1 (Topic column)",
                    "source_kind": "table",
                    "file_path": "parsed/tables/table_3.json"
                },
                {
                    "exact_quote": "More diverse and innovative\nassessment (10)\nPossible poor student develop-\nment of essential skills (5)",
                    "location": "Table 3, row 2 (Topic column)",
                    "source_kind": "table",
                    "file_path": "parsed/tables/table_3.json"
                },
                {
                    "exact_quote": "Balancing GenAI and Human\nassessment (12)",
                    "location": "Table 3, row 2 (Topic column)",
                    "source_kind": "table",
                    "file_path": "parsed/tables/table_3.json"
                }
            ],
            "math_or_logic_trace": (
                "Using the paper's own denominators and Table 3 frequencies (which also match counts from Table 1/Table 2): "
                "S1 = 5/27 = 18.52% (text reports 13%, implies ~3.5 articles); "
                "S2 = 4/27 = 14.81% (text reports 11%, implies ~3.0); "
                "S3 = 8/27 = 29.63% (text reports 22%, implies ~5.9); "
                "S4 = 20/32 = 62.50% or 20/27 = 74.07% (text reports 54%, implies ~17.3 of 32 or ~14.6 of 27); "
                "T1 = 10/31 = 32.26% (text reports 29%, implies ~9.0); "
                "T2 = 5/31 = 16.13% (text reports 17 of 31, a count inconsistent with Table 3's 5); "
                "T4 = 12/31 = 38.71% (text reports 26%, implies ~8.1). "
                "The T2 case is the largest absolute count mismatch (reported 17 vs Table 3 count 5)."
            ),
            "verification_script": script,
            "verification_command": None
        }
    ],
    "clean_audit_summary": None,
    "checks_performed": [
        "Verified PRISMA screening counts reported in text (969 retrieved, 58 duplicates, 231 full texts, 32 retained) for internal arithmetic plausibility (969-58=911 screened; 231 full texts read; 32 retained) — no arithmetic contradiction found in the reported numbers.",
        "Counted included studies and coded theme frequencies by parsing Table 1 and Table 2 entries (32 rows total, IDs 1-32 all present) and compared against Table 3 frequencies (S1=5,S2=4,S3=8,S4=20,T1=10,T2=5,T3=10,T4=12,T5=4,T6=5,I1=9,I2=3,I3=14,I4=5,I5=2).",
        "Cross-checked reported percentages/counts in Results text (13%/27, 11%/27, 22%/27, 54% of reviewed articles, 17 of 31, 29%/31, about one-third of 31, 26%/31, 6% of reviewed articles) against Table 3 frequencies and denominators (27 student articles, 31 teacher articles, 26 institution articles, 32 total).",
        "Verified region and discipline summary claims (18 regions, 11 disciplines stated; table count gives 18 regions and 12 unique discipline entries including one N/A) — region count matches; discipline count is borderline depending on N/A/label handling.",
        "Checked year distribution in Table 1/Table 2 (30 in 2023, 1 in 2024, 1 labeled 2023b) against the claim that most articles were published in 2023 — consistent.",
        "Reviewed forensics.json (all checks run, 0 flags) and confirmed no deterministic stat/GRIM/table-math issues were flagged by the parser; performed manual numeric audit instead."
    ]
}

open('/tmp/apr-swarm-work/paper_a472ef1da746/data/papers/10_1186_s41239_024_00468_z_e28d399cd1/analysis/pkt_cb982f4c2957_submission.json','w').write(json.dumps(submission, indent=2, ensure_ascii=False))
print('ok')
