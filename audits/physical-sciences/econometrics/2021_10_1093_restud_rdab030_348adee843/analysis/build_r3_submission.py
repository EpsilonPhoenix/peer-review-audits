import json

script = open("analysis/verify_r3_pkt07ae.py", encoding="utf-8").read().strip()
assert "'" not in script, "script must contain no single quotes for shell wrapping"
command = "python3 -c '\n" + script + "\n'"

rationale = (
    "DEFENDED in narrowed form. I accept the meta-reviewer's reading that the two quoted "
    "passages speak only of coefficient stability, and that the preferred third column "
    "survives even the wider interval; this response does not repeat the original "
    "major-spin framing. What survives the challenge is the narrower factual core the "
    "meta-review itself concedes arithmetically. First, the defence that null-imposed "
    "intervals are merely an external alternative contradicts passages not cited in "
    "Round 2: Appendix B.2 describes that procedure as having superior finite-sample "
    "performance and better coverage with few shocks, and the Rotemberg-weight "
    "discussion warns that high-leverage residuals biased toward zero produce too "
    "small standard errors, an issue addressed by computing intervals with the null "
    "imposed. Second, the satisfactory-coverage Monte Carlo invoked against the "
    "ticket is benchmarked on the column-3 specification, so it does not settle "
    "finite-sample behaviour for the production-control and industry-fixed-effect "
    "columns, where the first-stage F falls from 123.6 to 63.3 and 27.6. Third, the "
    "combined-control column in Table C4 fails at 5% even on its primary standard "
    "error, and the new calculation below shows the seventh column's widening remains "
    "above 60% using a t(135) critical value (136 SIC3 groups) rather than 1.96, so "
    "the footnoted 30-50% range is not a rounding artefact. Withdrawing would "
    "therefore erase conceded interval, combined-control and footnote-range errors; "
    "the ticket is defended only as that narrowed robustness-significance flaw, with "
    "column 3 explicitly excepted."
)

anchors = [
    {
        "exact_quote": "more substantially, by 30–50%, although more so on the left end, suggesting that much larger effects are not rejected",
        "location": "Section 6.2.4, footnote 47 on null-imposed confidence intervals",
        "source_kind": "footnote",
        "file_path": None,
    },
    {
        "exact_quote": "| Confidence interval with | [-1.059, | [-0.832, | [-0.568, | [-0.637, | [-0.705, | [-0.699, | [-1.207, |",
        "location": "Appendix Table C2, null-imposed confidence interval row (lower bounds)",
        "source_kind": "table",
        "file_path": None,
    },
    {
        "exact_quote": "| the null imposed | -0.396] | -0.309] | -0.028] | -0.018] | -0.002] | 0.002] | 0.122] |",
        "location": "Appendix Table C2, null-imposed confidence interval row (upper bounds)",
        "source_kind": "table",
        "file_path": None,
    },
    {
        "exact_quote": "| Coefficient | -0.200 | -0.293 | -0.241 | -0.232 |",
        "location": "Appendix Table C4, coefficient row, column 4",
        "source_kind": "table",
        "file_path": None,
    },
    {
        "exact_quote": "lt | (0.093) | (0.125) | (0.115) | (0.122) |",
        "location": "Appendix Table C4, standard-error row, column 4",
        "source_kind": "table",
        "file_path": None,
    },
    {
        "exact_quote": "implementation for the alternative inference procedure that may have superior finite-sample performance",
        "location": "Appendix B.2, Null-Imposed Inference Procedure",
        "source_kind": "appendix",
        "file_path": None,
    },
    {
        "exact_quote": "can generate confidence intervals with better coverage in situations with few shocks",
        "location": "Appendix B.2, Null-Imposed Inference Procedure",
        "source_kind": "appendix",
        "file_path": None,
    },
    {
        "exact_quote": "which may lead to underestimation of the residual variance and too small standard errors",
        "location": "Appendix A, discussion of skewed Rotemberg weights and high-leverage shocks",
        "source_kind": "appendix",
        "file_path": None,
    },
    {
        "exact_quote": "This issue can be addressed, for instance, by computing confidence intervals with the null imposed",
        "location": "Appendix A, discussion of skewed Rotemberg weights and high-leverage shocks",
        "source_kind": "appendix",
        "file_path": None,
    },
    {
        "exact_quote": "We base our benchmark data-generating process for SSIV on the specification in column 3 of Table 4.",
        "location": "Appendix A.11, Monte-Carlo simulation design",
        "source_kind": "appendix",
        "file_path": None,
    },
]

submission = {
    "challenged_responses": [
        {
            "ticket_id": "tkt_9bb4ff759d4a",
            "decision": "DEFENDED",
            "rationale": rationale,
            "anchors": anchors,
            "verification_command": {
                "command": command,
                "working_subdir": "analysis",
                "expected_exit_code": 0,
                "observed_summary": "cols6-7 null-imposed CIs include zero (upper bounds 0.002, 0.122) though Table 4 t=-2.248/-2.107; col3 CI [-0.568,-0.028] excludes zero; col7 widening 65.4% (normal crit 1.96) / 63.9% (t135 crit 1.978), both above 50%; Table C4 col4 t=-1.902, normal p=0.0572 > 0.05; col7 F=27.6 below col3 F=123.6. ALL CHECKS PASS.",
            },
        }
    ],
    "meta_ticket_decisions": [],
}

out = "analysis/pkt_07ae3112c110_submission.json"
with open(out, "w", encoding="utf-8") as f:
    json.dump(submission, f, indent=2, ensure_ascii=False)
print(f"wrote {out}")
