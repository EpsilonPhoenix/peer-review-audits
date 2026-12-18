import json
from pathlib import Path

root = Path("/tmp/apr-swarm-work/paper_1d5bc6672869/data/papers/10_1016_j_tate_2021_103425_a793421cdf")

def heredoc(script_name):
    code = (root / "analysis" / script_name).read_text(encoding="utf-8")
    return "python3 - << 'PY'\n" + code.rstrip() + "\nPY"

submission = {
    "challenged_responses": [
        {
            "ticket_id": "tkt_ad301b5a8510",
            "decision": "DEFENDED",
            "rationale": (
                "I accept two parts of the meta-review: available-case fits reproduce the reported nulls, "
                "and dashes in Table 2 plus a generic missing-data caution mean 'silently'/'never tells' "
                "overstated the disclosure, so the original major framing does not stand. What the cited "
                "passages still do not supply is any per-test denominator. The Discussion refers only to "
                "too few studies for 'certain' analyses; it never identifies that age rested on 8 studies "
                "(2,981 teachers), experience on 9 (5,056), or percentage female on 11 (6,032), while the "
                "Results presents the four tests as one blanket verdict -- and mislabels that verdict's "
                "outcome as 'burnout dimensions' inside the job-satisfaction paragraph. New evidence from "
                "a different location reinforces the point: the Sample Characteristics averages of 37.8 "
                "years, 12.1 years' experience and 68.9% female, printed straight after the 6,678-teacher "
                "total, are unweighted means of only the reporting studies (teacher-weighted values over "
                "those same subsets are 38.39, 12.92 and 72.95), again with no subset size attached. "
                "Defended, therefore, only as a narrowed reporting flaw: readers must rebuild Table 2 to "
                "learn how thin each non-moderation test was."
            ),
            "anchors": [
                {
                    "exact_quote": ".34) did not moderate the relationships between burnout dimensions and intentions to quit.",
                    "location": "Results: Moderator Analysis (Job Satisfaction)",
                    "source_kind": "text",
                },
                {
                    "exact_quote": "total of 6,678 teachers were recruited. They were on average 37.8 years old, 68.9% female,",
                    "location": "Results: Sample Characteristics (Job Satisfaction)",
                    "source_kind": "text",
                },
                {
                    "exact_quote": "and had 12.1 years of experience. Out of the 14 samples, five samples recruited teachers",
                    "location": "Results: Sample Characteristics (Job Satisfaction)",
                    "source_kind": "text",
                },
                {
                    "exact_quote": "analyses. Whereas two effect sizes are required for meta-analytic aggregation, a greater",
                    "location": "Discussion: Job Satisfaction and Intentions to Quit",
                    "source_kind": "text",
                },
                {
                    "exact_quote": "number of effect sizes will provide more accurate effect size estimates and therefore more",
                    "location": "Discussion: Job Satisfaction and Intentions to Quit",
                    "source_kind": "text",
                },
            ],
            "verification_command": {
                "command": heredoc("r3_check_tkt_ad301b5a8510.py"),
                "working_subdir": "analysis",
                "expected_exit_code": 0,
                "observed_summary": (
                    "All Table 2 studies: k=14, N=6678. Age available k=8/14, N=2981, simple mean 37.82, "
                    "teacher-weighted 38.39, paper reports 37.8; experience available k=9/14, N=5056, simple "
                    "mean 12.15, teacher-weighted 12.92, paper reports 12.1; pct_female available k=11/14, "
                    "N=6032, simple mean 68.91, teacher-weighted 72.95, paper reports 68.9. Conclusion: "
                    "reported averages match unweighted available-case means; no subset k/N is stated next "
                    "to the 6,678-teacher total or the moderator tests."
                ),
            },
        },
        {
            "ticket_id": "tkt_672b7eade2a5",
            "decision": "DEFENDED",
            "rationale": (
                "I accept the meta-reviewer's correction that 'arithmetic error' was the wrong label: the "
                "listed Table 4 counts match Table 2, and the at-least-two-effects rule together with the "
                "Sample Characteristics prose explains why a single primary-school study and unclear cases "
                "were not analysed subgroups. Defended only in the residual form the meta-review itself "
                "identifies, the table still neither reconciles nor signals its own partial coverage. "
                "Results sends readers to Table 4 for an overview of subgroup effect counts, yet its "
                "domain rows sum to 10 effects and 5,331 teachers (71.4% of effects, 79.8% of teachers) "
                "against the Table 3 total of 14 and 6,678, with no Primary, Unclear, total or footnote "
                "row; country rows likewise stop at 13 effects and 6,468 teachers with no unclear-country "
                "row. Prose elsewhere accounts for the missing studies by count alone, but Table 4 gives "
                "no in-table marker and no teacher N for the omitted domain cases (165+498+191+493=1,347, "
                "rebuilt from Table 2). That is a minor presentation and reconciliation flaw, not wrong "
                "listed counts and not a threat to the subgroup conclusions."
            ),
            "anchors": [
                {
                    "exact_quote": "| Other countries | 7 | 2844 |",
                    "location": "Table 4",
                    "source_kind": "table",
                },
                {
                    "exact_quote": "| Tertiary | 3 | 995 |",
                    "location": "Table 4",
                    "source_kind": "table",
                },
                {
                    "exact_quote": "| Mixed | 2 | 1420 |",
                    "location": "Table 4",
                    "source_kind": "table",
                },
                {
                    "exact_quote": ".25]; Mixed = -.51 [-.87, .21]). See Table 4 for an overview of the number of effects.",
                    "location": "Results: Moderator Analysis (Job Satisfaction)",
                    "source_kind": "text",
                },
                {
                    "exact_quote": "calculate a meta-analytic effect; Higgins et al., 2019; Lipsey & Wilson, 2001).",
                    "location": "Method: Meta-Analytic Procedure",
                    "source_kind": "text",
                },
            ],
            "verification_command": {
                "command": heredoc("r3_check_tkt_672b7eade2a5.py"),
                "working_subdir": "analysis",
                "expected_exit_code": 0,
                "observed_summary": (
                    "Table 3 total k=14, N=6678. Table 4 country rows k=13 (92.9%), N=6468 (96.9%), omitted "
                    "N=210; domain rows k=10 (71.4%), N=5331 (79.8%); prose reaches k=14 only by adding "
                    "primary k=1 + unclear k=3 (domain) or unclear k=1 (country), which have no Table 4 "
                    "rows; omitted domain teachers 165+498+191+493=1347 matches the Table 4 shortfall. "
                    "Conclusion: prose explains the identities of the missing studies, but Table 4 rows "
                    "remain partial and do not sum to the Table 3 total."
                ),
            },
        },
    ],
    "meta_ticket_decisions": [],
}

out = root / "analysis" / "pkt_8d674308b657_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(out)
print(json.dumps({"challenged": [r["ticket_id"] + ":" + r["decision"] for r in submission["challenged_responses"]], "meta": submission["meta_ticket_decisions"]}, indent=2))
