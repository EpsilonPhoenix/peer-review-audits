import json, subprocess, pathlib
root = pathlib.Path("/tmp/apr-swarm-work/paper_2c179f0c796e/data/papers/10_1007_s10551_019_04177_w_c9d4f4fd02")
paper = (root/"parsed/paper.md").read_text(encoding="utf-8")
script = (root/"analysis/check_r3.py").read_text(encoding="utf-8").strip()
assert "'" not in script, "single quote in script would break shell quoting"
command = "python3 -c '" + script + "'"
res = subprocess.run(command, shell=True, cwd=str(root/"analysis"), capture_output=True, text=True)
print(res.stdout)
print(res.stderr)
assert res.returncode == 0
STDOUT = res.stdout.strip()

def A(q, loc, kind="table"):
    assert q in paper, f"ANCHOR NOT FOUND: {q!r}"
    return {"exact_quote": q, "location": loc, "source_kind": kind, "file_path": "parsed/paper.md"}

anchors = [
    A("− 0.178 (0.184)", "Table 3, Model V constant"),
    A("− 0.161 (0.162)", "Table 3, Model VI constant"),
    A("0.073 (0.019)***", "Table 3, Model VI S21 row"),
    A("− 0.239 (0.182)", "Table 3, Model VIII constant"),
    A("0.014 (0.003)***", "Table 3, Model VIII Slack row"),
    A("0.0005 (0.000)**", "Table 3, E score x slack row"),
    A("0.0005 (0.00)***", "Table 3, G score x slack row"),
    A("− 0.212 (0.186)", "Table 4, Model 9 constant"),
    A("− 0.288 (0.185)", "Table 4, Model 12 constant"),
    A("0.021 (0.012)*", "Table 4, Model 10 GID row"),
    A("Number of observations (n) = 520; number of groups (Multilatinas) = 104", "Table 3 footnote"),
    A("0.069", "Table 1, ROA mean"),
    A("Table 3 shows the results of the random efects regression", "Results text introducing Table 3 as random-effects regressions", "text"),
    A("Table 4 presents the results of the random efects regression", "Results text introducing Table 4 as random-effects regressions", "text"),
    A("introducing the moderating efect as a multiplicative variable", "Methods text describing moderation as a multiplicative term with no centring stated", "text"),
    A("15.38% utilities (S22)", "Text giving sector shares, used as an alternative to the Table 1 S22 mean in robustness check", "text"),
    A("6.73% transportation (S48)", "Text giving sector shares, used as an alternative to the Table 1 S48 mean in robustness check", "text"),
]

rationale = (
    "Agree, after independent recomputation rather than relying on the meta-reviewer's script. Tables 3 and 4 are "
    "described as random-effects regressions on the balanced panel of 104 firms over 2011-2015 (520 firm-years), and "
    "the moderation is described only as a multiplicative term, with no centring stated anywhere. For a balanced "
    "random-effects model with an intercept the residuals still sum to zero, so evaluating the printed coefficients "
    "at the Table 1 sample means - using mean(focal x moderator) = mean(focal)*mean(moderator) + covariance from "
    "Table 1 for the interaction - must reproduce the Table 1 average return on assets of 0.069. It does not: with "
    "full rounding allowances the raw-product predictions are Model V 0.216 [0.127, 0.304], VI 0.261 [0.222, 0.301], "
    "VII 0.107 [0.064, 0.151], VIII 0.176 [0.159, 0.192] in Table 3 and Models 9-12: 0.170 [0.106, 0.234], "
    "0.153 [0.119, 0.187], 0.069 [0.028, 0.109] and 0.158 [0.117, 0.198] in Table 4. Only Models VII and XI, the "
    "latter being the null social-score-by-diversification model, contain 0.069. I widened the meta-reviewer's "
    "rounding allowance for Model VI's environmental coefficient (printed -0.001) and added the (n-1)/n factor for "
    "the sample covariance; the conclusion is unchanged. Substituting the sector shares given in the text for the "
    "Table 1 sector means moves every prediction by at most 0.002. Even granting unstated centring, Models VI, "
    "VIII and 9, 10 and 12 still exclude 0.069 under a centred-product reading and under a fully centred-mains "
    "reading. At least one printed coefficient in each of those six supported moderation models is therefore wrong, "
    "so the headline slack and diversification moderation effects cannot be verified from Tables 3 and 4 as printed."
)

observed_summary = (
    "Standalone recomputation (numbers hardcoded from Tables 1, 3 and 4; generous rounding; (n-1)/n covariance "
    "factor; text sector shares and centred variants also printed) gave: "
    + STDOUT.replace("\n", " | ")
)

submission = {
    "challenged_responses": [],
    "meta_ticket_decisions": [
        {
            "ticket_id": "tkt_9ef761c6e293",
            "decision": "CONSENSUS_FLAW",
            "rationale": rationale,
            "anchors": anchors,
            "verification_command": {
                "command": command,
                "working_subdir": "analysis",
                "expected_exit_code": 0,
                "observed_summary": observed_summary,
            },
        }
    ],
}

out = root/"analysis/pkt_5c770159eab8_submission.json"
out.write_text(json.dumps(submission, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("WROTE", out)
