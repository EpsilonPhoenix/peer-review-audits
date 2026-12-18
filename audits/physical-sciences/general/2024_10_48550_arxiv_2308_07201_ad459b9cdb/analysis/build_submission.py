import json, subprocess, pathlib
root = pathlib.Path("/tmp/apr-swarm-work/paper_19c63763dac0/data/papers/10_48550_arxiv_2308_07201_ad459b9cdb")
paper = (root/"parsed/paper.md").read_text()

def run(script_name):
    p = root/"analysis"/script_name
    out = subprocess.run(["/home/epsilon/Desktop/auto-peer-review/.venv/bin/python", str(p)], capture_output=True, text=True, check=True)
    return p.read_text(), out.stdout.strip("\n")

s1, o1 = run("verify_faireval_spin.py")
s2, o2 = run("verify_same_config_conflict.py")
s3, o3 = run("verify_grim_587.py")
for s in (s1,s2,s3):
    assert "open(" not in s and "parsed/" not in s and "read_text" not in s

def anc(quote, location, kind="text"):
    assert quote in paper, f"QUOTE NOT FOUND: {quote!r}"
    return {"exact_quote": quote, "location": location, "source_kind": kind, "file_path": "parsed/paper.md"}

ticket1 = {
  "violation_type": "non_significant_spin",
  "severity": "high",
  "title": "Main FairEval gains are only one to five questions out of 80",
  "headline": "Main gains come down to as few as one question out of 80",
  "impact_tier": "major",
  "summary": "On the 80-question FairEval test, the main gains are only 1 to 5 questions. The paper presents ChatEval as improving on single-agent judging, surpassing the earlier FairEval method, needing diverse roles, and favouring one discussion style over others, but it gives no uncertainty range or paired test. Even if every changed question had moved in ChatEval's favour, none of these headline differences would reach the usual 0.05 significance level, so the claims are stated much more firmly than the evidence allows.",
  "claim_ids": ["C1", "C3", "C4", "C5"],
  "direction": "weakens",
  "anchors": [
    anc("encompasses a collection of 80 open-ended questions originating from a wide array of categories,", "Section 3.2, FairEval benchmark description"),
    anc("method improves the accuracy by 6.2% for ChatGPT and 2.5% for GPT-4; (2) ChatEval surpasses", "Section 3.4, Table 1 results"),
    anc("can significantly improve the performance of evaluation", "Section 4.1, diverse role prompts, Table 3"),
    anc("the one-by-one communication strategy is more effective than other strategies for ChatGPT setting.", "Section 4.2, communication strategies, Table 4"),
    anc("cruciality of diverse role prompt design in the multi-agent debate framework.", "Section 4.1, diverse role prompts, Table 3"),
  ],
  "math_or_logic_trace": "Section 3.2 gives 80 questions, so each question is 1.25 points and the reported one-decimal percentages correspond to integer counts out of 80: Table 1 ChatGPT single-agent 43/80 = 53.8% vs multi-agent 48/80 = 60.0% (net 5); GPT-4 single-agent 49/80 = 61.3% vs multi-agent 51/80 = 63.8% (net 2) and vs FairEval GPT-4 MEC+BPC 50/80 = 62.5% (net 1); Table 3 diverse-role 48 vs same-role 43 (net 5); Table 4 one-by-one 48 vs simultaneous-talk 44 (net 4) and simultaneous-talk vs Table 1 single-agent 43 (net 1); Figure 3 peak 50/80 = 62.5% at 3 roles vs the 2-role default 48 (net 2). For paired binary correctness with a net difference d, the smallest possible number of discordant questions is d, attained only if every change went in ChatEval's favour. The exact two-sided McNemar/sign p-value in that most favourable case is 2 x (1/2)^d (capped at 1): d=5 gives 0.0625, d=4 gives 0.1250, d=2 gives 0.5000 and d=1 gives 1.0000. Any additional balanced discordant questions would move the actual p-value closer to 1, so these are lower bounds. The paper reports no paired counts, test or confidence interval, yet uses 'significantly improve', 'surpasses', 'more effective' and 'cruciality' language. The bound therefore shows the headline differences cannot establish a statistically reliable improvement on this sample; it does not prove the true effect is zero.",
  "verification_script": s1,
  "verification_stdout": o1,
  "related_flag_ids": []
}

ticket2 = {
  "violation_type": "other",
  "severity": "high",
  "title": "The same three-agent setup is reported with two different scores",
  "headline": "The same three-agent setup is reported with two different scores",
  "impact_tier": "major",
  "summary": "Table 4 reports 60% accuracy for ChatGPT judging one after another with three agents over two discussion rounds. The text describing Figure 3 reports 62.5% when there are three roles under the same stated setup: ChatGPT on FairEval, one-by-one discussion and two rounds. Both numbers cannot describe the same run, so at least one score or one setup description is wrong. This leaves the communication-style comparison in Table 4 and the role-number curve in Figure 3 unreliable until the authors say which configuration produced which score.",
  "claim_ids": ["C4", "C5"],
  "direction": "weakens",
  "anchors": [
    anc("We experiment with 3 agents and 2 discussion turns with", "Section 4.2, communication strategies experiment setup"),
    anc("otherwise, we choose the FairEval benchmark and ChatGPT as the backbone LLM for the analysis.", "Section 4 introduction, default benchmark and backbone for the analysis"),
    anc("Table 4: Comparing of different communication strategies on FairEval benchmark.", "Table 4 caption", "table"),
    anc("Figure 3: (a) Performance with Increased Different Roles on FairEval Dataset. We adopt one-by-one communication strategy and 2 discussion turns.", "Figure 3 caption, panel (a)"),
    anc("This pattern reaches an apex with an Acc. of 62.5% at role numbers 3 and 4 before declining at role number 5.", "Section 4.3, role numbers and discussion turns, Figure 3"),
  ],
  "math_or_logic_trace": "Section 4 states that, unless otherwise specified, the analysis uses FairEval with ChatGPT. Section 4.2 then specifies Table 4's run as 3 agents, 2 discussion turns, diverse role prompts and the one-by-one strategy, reporting 60% for one-by-one. Figure 3's caption specifies panel (a) as one-by-one with 2 discussion turns, and Section 4.3 reports Acc. 62.5% at role number 3. Role number 3 means 3 agents/roles, so the nominal configuration (ChatGPT, FairEval, one-by-one, 3 agents/roles, 2 turns) is the same, but 62.5% - 60.0% = 2.5 points = 2 questions out of 80 (50 vs 48). Either the Table 4 score, the Figure 3 score, or an undisclosed configuration difference is wrong. Table 4's one-by-one entry (60%, Kappa 0.33) is also numerically identical to the separate 2-agent default in Table 1 and Table 3, which further undermines confidence that the 3-agent entry was transcribed from its own run, although the direct 60% vs 62.5% contradiction is the verifiable point.",
  "verification_script": s2,
  "verification_stdout": o2,
  "related_flag_ids": []
}

ticket3 = {
  "violation_type": "grim_failure",
  "severity": "low",
  "title": "One baseline percentage cannot come from 80 questions",
  "headline": "One baseline percentage cannot come from 80 questions",
  "impact_tier": "minor",
  "summary": "The earlier FairEval method's ChatGPT score is reported as 58.7%, but no whole number of correct answers out of the stated 80 questions rounds to 58.7%. The nearest result is 47 out of 80, which is 58.8% when rounded to one decimal place. Every other FairEval percentage in Tables 1, 3 and 4 does fit a count out of 80, so this looks like a copying or rounding error, or an undisclosed different denominator for that one baseline. The 0.1-point discrepancy does not by itself change the ordering in Table 1, so it is minor on its own.",
  "claim_ids": ["C1"],
  "direction": "weakens",
  "anchors": [
    anc("encompasses a collection of 80 open-ended questions originating from a wide array of categories,", "Section 3.2, FairEval benchmark description"),
    anc("measures the proportion of correctly classified instances out of the total instances", "Section 3.4, definition of accuracy"),
    anc("Table 1: Accuracy (Acc.) and Kappa correlation coefficient (Kap.) of different methods on FairEval", "Table 1 caption", "table"),
    anc("58.7", "Table 1, FairEval ChatGPT MEC+BPC accuracy", "table"),
  ],
  "math_or_logic_trace": "With N=80, one-decimal percentages must come from integer counts k/80. Checking every k from 0 to 80 with half-up rounding to one decimal place: 68.8% <- 55, 76.3% <- 61, 70.0% <- 56, 62.5% <- 50, 53.8% <- 43, 60.0% <- 48, 61.3% <- 49, 63.8% <- 51 and 55.0% <- 44 all have exactly one possible count, but 58.7% has none. The nearest counts are 46/80 = 57.5% and 47/80 = 58.75%, which rounds to 58.8% (half-up and half-even both give 58.8 here). So 58.7% is inconsistent with the stated 80-question denominator used by all neighbouring entries; correcting it to 58.8% would leave ChatEval's 60.0% ahead by about one question, which is why this ticket is minor rather than major.",
  "verification_script": s3,
  "verification_stdout": o3,
  "related_flag_ids": []
}

submission = {
  "new_tickets": [ticket1, ticket2, ticket3],
  "clean_audit_summary": None,
  "checks_performed": [
    "Checked Table 1 arithmetic: 60.0 - 53.8 = 6.2 points and 63.8 - 61.3 = 2.5 points are correct, and the human average (68.8 + 76.3 + 70.0) / 3 = 71.7% is correct.",
    "Converted every percentage in Table 1, Table 3, Table 4 and the Figure 3 text to integer counts out of the stated 80 FairEval questions and checked one-decimal rounding; only the imported 58.7% FairEval ChatGPT value has no possible count.",
    "Checked Kappa plausibility by deriving the implied chance-agreement rate (observed agreement minus Kappa, divided by one minus Kappa) for each Table 1, 3 and 4 row; values cluster around 0.37 to 0.40, consistent with a three-way choice including ties, so no ticket was opened on Kappa alone.",
    "Computed most-favourable exact paired p-values for the headline net differences (1 to 5 questions) in Tables 1, 3 and 4 and Figure 3, and confirmed the paper reports no paired counts, significance test or confidence interval for these comparisons.",
    "Cross-checked the nominal configuration behind Table 4 (Section 4.2: 3 agents, 2 turns, one-by-one) against Figure 3 (Section 4.3 and its caption: one-by-one, 2 turns, 3 roles) and found the reported accuracies differ, 60% vs 62.5%.",
    "Triaged the deterministic forensics report (0 flags) against Tables 1, 3, 4 and Figure 3; no replication code or per-question predictions were available in the workspace to rerun the API-based judging or recover actual discordant-pair counts."
  ]
}

out = root/"analysis/pkt_bd3000861a8d_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n")
print(f"Wrote {out} with {len(submission['new_tickets'])} tickets")
for t in submission["new_tickets"]:
    print(t["title"], "| anchors:", len(t["anchors"]))
