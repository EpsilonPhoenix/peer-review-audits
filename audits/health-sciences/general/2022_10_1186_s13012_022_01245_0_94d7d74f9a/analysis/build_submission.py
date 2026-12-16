import json, pathlib

root = pathlib.Path("/tmp/apr-swarm-work/paper_dcf7e8039e33/data/papers/10_1186_s13012_022_01245_0_94d7d74f9a")
paper = (root / "parsed/paper.md").read_text(encoding="utf-8")
script = (root / "analysis/verify_table2.py").read_text(encoding="utf-8")
stdout = (
    "Table 2 (Easy for implementation researchers to use, Partially): 57/127 = 44.8819% -> 44.9% (reported 44.8%)\n"
    "Table 2 (Useful for designing implementation strategies, Partially): 33/127 = 25.9843% -> 26.0% (reported 25.9%)\n"
    "Table 2 (Labeled/explained in a way that is easy to understand, Yes): 87/113 = 76.9912% -> 77.0% (reported 76.9%)\n"
    "Table 2 (Recommendations to remove domains constructs, No): 69/96 = 71.8750% -> 71.9% (reported 71.8%)\n"
    "Mismatches found: 4 of 51 reported percentages\n"
)

anchors = [
    {
        "exact_quote": "| Usability | Easy for implementation researchers to use | 64 (50.4) | 57 (44.8) | 2 (1.6) | 4 (3.1) | 127 |",
        "location": "Table 2, Usability row: Easy for implementation researchers to use",
        "source_kind": "table",
        "file_path": "parsed/paper.md",
    },
    {
        "exact_quote": "| Usefulness | Useful for designing implementation strategies | 83 (65.4) | 33 (25.9) | 4 (3.1) | 7 (5.5) | 127 |",
        "location": "Table 2, Usefulness row: Useful for designing implementation strategies",
        "source_kind": "table",
        "file_path": "parsed/paper.md",
    },
    {
        "exact_quote": "| Clarity | Labeled/explained in a way that is easy to understanda | 87 (76.9) | – | 10 (8.8) | 16 (14.2) | 113 |",
        "location": "Table 2, Clarity row: Labeled/explained in a way that is easy to understand",
        "source_kind": "table",
        "file_path": "parsed/paper.md",
    },
    {
        "exact_quote": "| Relevance | Recommendations to remove domains constructsb | 27 (28.1) | – | 69 (71.8) | – | 96 |",
        "location": "Table 2, Relevance row: Recommendations to remove domains constructs",
        "source_kind": "table",
        "file_path": "parsed/paper.md",
    },
]
for a in anchors:
    assert a["exact_quote"] in paper, a["exact_quote"]

# script must have no local file reads
assert "open(" not in script and "parsed/" not in script

submission = {
    "new_tickets": [
        {
            "violation_type": "table_arithmetic_error",
            "severity": "low",
            "title": "Four Table 2 percentages are off by 0.1 percentage point",
            "headline": "Four percentages in Table 2 are rounded the wrong way.",
            "impact_tier": "minor",
            "claim_ids": ["C3"],
            "direction": "neutral",
            "summary": (
                "In Table 2, four percentages do not match their own counts when rounded to one decimal place. "
                "The counts in every row add up correctly to the row total, so the underlying data are consistent; "
                "only the printed percentages are wrong, each by 0.1 percentage point. Three of the errors are in "
                "\"Partially\" or \"No\" cells that the text does not quote. The fourth is the Clarity \"Yes\" cell "
                "(87 of 113), where correct rounding gives 77.0% rather than the printed 76.9%; the text's rounded "
                "summary of 77% is still correct. No conclusion in the paper changes."
            ),
            "anchors": anchors,
            "math_or_logic_trace": (
                "Recomputing each Table 2 percentage as count/row N x 100, rounded half-up to one decimal place: "
                "(1) Easy for implementation researchers, Partially: 57/127 = 44.8819% -> 44.9%, but Table 2 reports 44.8%. "
                "(2) Useful for designing implementation strategies, Partially: 33/127 = 25.9843% -> 26.0%, but Table 2 reports 25.9%. "
                "(3) Labeled/explained in a way that is easy to understand, Yes: 87/113 = 76.9912% -> 77.0%, but Table 2 reports 76.9%. "
                "(4) Recommendations to remove domains constructs, No: 69/96 = 71.8750% -> 71.9%, but Table 2 reports 71.8%. "
                "The other 47 of 51 percentages match correct rounding, so this is not a consistent truncation convention "
                "(for example, 50/127 = 39.3701% is correctly reported as 39.4%, and 104/128 = 81.25% is correctly reported as 81.3%). "
                "Each of the four affected rows consequently sums to 99.9% instead of 100.0% under correct rounding. "
                "All row counts sum exactly to the stated row N, confirming the numerators and denominators are as printed."
            ),
            "verification_script": script,
            "verification_stdout": stdout,
            "related_flag_ids": [],
        }
    ],
    "checks_performed": [
        "Dismissed the sample-size flag as a false positive: the n=10 in the Background counts qualitative studies in Kirk et al.'s cited review (mixed n=13, qualitative n=10), not this study's sample; this study contacted 334 authors, 157 responded and 134 completed, with item denominators of 96-130 in Tables 1 and 2.",
        "Recomputed every Table 1 percentage and total from its counts (projects N=128; settings N=130; uses N=130): all percentages match correct rounding to one decimal place and the project counts sum to 128.",
        "Recomputed all 51 Table 2 percentages from counts and row totals and checked that row counts sum to the row N in all 14 rows: counts all match, but 4 percentages are 0.1 point below correct rounding (ticketed as a minor arithmetic error).",
        "Checked the percentages quoted in the text against exact fractions: 134/334 = 40.1%, 157/334 = 47.0%, 59/376 = 15.7%, 16/59 = 27%, 5/59 = 8%, at least two projects 86/128 = 67.2%, and the Table 2 Yes rates quoted in the text (67%, 81%, 50%, 16%, 77%, 65%) all match rounding of the exact values.",
        "Counted Table 3 by domain (Innovation 8 constructs; Outer Setting 7 constructs + 3 subconstructs; Inner Setting 11 constructs + 10 subconstructs; Individuals 9 Roles + 4 Characteristics; Implementation Process 9 constructs + 6 subconstructs), totalling 48 constructs and 19 subconstructs across 5 domains, matching the text.",
        "Searched the paper for p-values, test statistics and regression coefficients to re-verify; none are reported in this descriptive consensus paper, so inferential-statistic checks had no targets beyond the percentage and count checks above.",
        "Read the Abstract, Methods, Results, Discussion and Limitations for internal consistency of the denominators (376 articles, 334 authors, 59 articles with feedback, 134 survey completers) and the stated update process; no other verifiable arithmetic or sample inconsistencies were found.",
    ],
}

out = root / "analysis/pkt_4094d43b3956_submission.json"
out.write_text(json.dumps(submission, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"Wrote {out}")
