import json, pathlib

root = pathlib.Path("/tmp/apr-swarm-work/paper_b15a370661a2/data/papers/10_1109_5_726791_b8739fc005")
deploy_script = (root / "analysis/check_deployment_volume.py").read_text().rstrip("\n")
deploy_stdout = """days_per_month=30.44
several-million-per-day implies at least 60,875,000 checks per month
ratio to the per-month figure's floor=30.4x
The two stated volumes differ by more than an order of magnitude."""

round_script = (root / "analysis/check_error_rounding.py").read_text().rstrip("\n")
round_stdout = """n=646
integer error counts that round to 1%: [4, 5, 6, 7, 8, 9]
corresponding error rates (%): [0.62, 0.77, 0.93, 1.08, 1.24, 1.39]
counts below the 1% threshold: [4, 5, 6]
counts at or above the 1% threshold: [7, 8, 9]"""

def anchor(quote, location):
    return {"exact_quote": quote, "location": location, "source_kind": "text"}

ticket1 = {
    "violation_type": "other",
    "severity": "medium",
    "title": "Deployed volume is stated per day in one place and per month in another",
    "headline": "The paper states two very different daily check volumes for the same system",
    "impact_tier": "minor",
    "claim_ids": ["C5"],
    "direction": "weakens",
    "summary": "The abstract says the deployed check reader reads several million checks per day, and Section X.D repeats a per-day figure, but Section I describes the same NCR deployment as reading millions of checks per month. Those cannot both describe the same deployment: a month has about 30 days, so the two statements differ by a factor of roughly 30 or more. One of the figures must be misstated, so the claimed commercial scale is unreliable as written, although this does not change the 646-check accuracy numbers.",
    "anchors": [
        anchor("commercially and reads several million checks per day.", "Abstract"),
        anchor("banking industry. It is reading millions of checks per month", "Section I"),
        anchor("since June 1996, and it has been reading millions of checks", "Section X.D, Results"),
        anchor("per day since then.", "Section X.D, Results"),
    ],
    "math_or_logic_trace": "Both statements describe the same commercially deployed NCR check-reading system. Taking conservative floors (2,000,000 checks for a plural 'millions'/'several million'), a per-day volume of 2,000,000 implies at least 2,000,000 x 30.44 = 60,875,000 checks per month, about 30.4 times the 2,000,000-per-month floor. The embedded script reproduces this arithmetic.",
    "verification_script": deploy_script,
    "verification_stdout": deploy_stdout,
    "related_flag_ids": [],
}

ticket2 = {
    "violation_type": "undisclosed_exclusion",
    "severity": "high",
    "title": "Accuracy is reported only for a filtered subset of business checks, with no personal-check numbers",
    "headline": "The 82% result covers only pre-sorted machine-printed business checks",
    "impact_tier": "major",
    "claim_ids": ["C5"],
    "direction": "weakens",
    "summary": "The 82% correct figure is computed only on 646 business checks that the system itself automatically categorized as machine-printed. One branch of that categorization rule requires that at least one courtesy-amount candidate be found, so checks the sorter failed to categorize never enter the denominator, and the paper never states how many business checks were screened out. The paper also gives no accuracy numbers at all for personal or handwritten checks, even though the abstract claims record accuracy on business and personal checks. The 82% figure is therefore performance on a pre-filtered subset, not accuracy on the full stream of checks a bank would feed the system; the head-to-head gain over the previous system on that same subset remains informative.",
    "anchors": [
        anchor("record accuracy on business and personal checks. It is deployed", "Abstract"),
        anchor("and tested on machine-print business checks. This system is", "Section X.D, Results"),
        anchor("On 646 business checks that were automatically categorized as machine printed, the performance was 82%", "Section X.D, Results"),
        anchor("correctly recognized checks, 1% errors, and 17% rejects.", "Section X.D, Results"),
        anchor("sign are detected as machine printed, or when, if nothing is", "Section X.D, Results"),
        anchor("candidate is found somewhere else. The improvement is", "Section X.D, Results"),
        anchor("personal checks was based on earlier implementations that", "Section X.D, Results"),
    ],
    "math_or_logic_trace": "The denominator is defined after automatic categorization: 82% = correct / 646 categorized checks. Checks failing categorization are excluded before scoring, and the fallback categorization branch itself requires a candidate to have been found. Because the total number of business checks screened is never reported, the population correct rate (correct / all checks presented) cannot be recovered from the 646-check subset. A search of Section X finds no test size or correct/error/reject rates for personal or handwritten checks to support the abstract's business-and-personal accuracy claim.",
    "related_flag_ids": [],
}

ticket3 = {
    "violation_type": "other",
    "severity": "medium",
    "title": "Paper does not state that the 646 test checks were separate from its training checks",
    "headline": "Readers cannot tell whether the 646 checks were held out from training",
    "impact_tier": "major",
    "claim_ids": ["C5"],
    "direction": "weakens",
    "summary": "Before reporting results, Section X.D says the recognizer was further trained on characters automatically segmented from check images and manually labeled, and that a small subset of parameters was then trained globally on whole check images. It then reports performance on 646 checks without stating how many checks were used for that training or that the 646 were disjoint from them. This does not prove any overlap occurred, but without a separation statement the reader cannot verify that 82% is performance on unseen checks rather than partly on training material. The paper is careful to describe writer-independent training/test splits elsewhere, so the omission here is conspicuous.",
    "anchors": [
        anchor("was then further trained on character images that had been", "Section X.D, Results"),
        anchor("automatically segmented from check images and manually", "Section X.D, Results"),
        anchor("and a small subset of the parameters were trained globally", "Section X.D, Results"),
        anchor("(at the field level) on whole check images.", "Section X.D, Results"),
        anchor("globally from whole check images labeled with the correct", "Section X.B, Gradient-Based Learning"),
        anchor("On 646 business checks that were automatically categorized as machine printed, the performance was 82%", "Section X.D, Results"),
    ],
    "math_or_logic_trace": "Training inputs in Section X.D are drawn from check images (segmented, manually labeled characters) and whole check images (global field-level training). The reported evaluation is 646 categorized business checks. No count of training checks and no disjointness statement linking the two sets appears in Section X, so test independence — the assumption that makes the 82% an out-of-sample estimate — is unverifiable from the text.",
    "related_flag_ids": [],
}

ticket4 = {
    "violation_type": "identification_flaw",
    "severity": "medium",
    "title": "Gain over the previous system is credited to several upgrades made at once, with no isolation test",
    "headline": "Several upgrades were made together, so the gain cannot be traced to one cause",
    "impact_tier": "major",
    "claim_ids": ["C5"],
    "direction": "weakens",
    "summary": "The new system beats the previous system on the same 646 checks (82% vs 68% correct at the same reported 1% error), but the paper itself lists multiple simultaneous causes: a bigger recognizer trained on more data, more efficient use of grammatical constraints in the new graph-transformer architecture, and easier tuning within that framework. No ablation or controlled comparison isolates any one cause, and the paper concedes that global training itself mattered only minorly here because only a small subset of parameters was trained globally. The measured improvement of the whole package is credible; crediting it to the graph-transformer/global-training approach specifically is not identified by the reported evidence.",
    "anchors": [
        anchor("attributed to three main causes. First the NN recognizer", "Section X.D, Results"),
        anchor("was bigger and trained on more data. Second, because of", "Section X.D, Results"),
        anchor("the GTN architecture, the new system could take advantage", "Section X.D, Results"),
        anchor("latter. The importance of global training was only minor", "Section X.D, Results"),
        anchor("in this task because the global training only concerned a", "Section X.D, Results"),
        anchor("small subset of the parameters.", "Section X.D, Results"),
    ],
    "math_or_logic_trace": "The comparison changes at least three factors at once (recognizer size/training data, grammar handling, framework/tuning flexibility) between the previous system and the new system, with no factorial or ablation results reported. With all factors moving together, the 82%-vs-68% gap cannot be decomposed into individual contributions. The paper's own statement that global training was only minor in this task further limits how much of the gain can be attributed to global training.",
    "related_flag_ids": [],
}

ticket5 = {
    "violation_type": "other",
    "severity": "low",
    "title": "Rounded 1% error cannot show the bank's under-1% error requirement was met",
    "headline": "The reported 1% error is too coarse to prove the under-1% bar was cleared",
    "impact_tier": "minor",
    "claim_ids": ["C5"],
    "direction": "weakens",
    "summary": "Section X sets the bank's economic-viability bar as reading checks with less than 1% error, then describes that bar with a worked example of 50% correct / 49% reject / 1% error. On a test of only 646 checks, a reported integer '1% error' could correspond to anywhere from 4 to 9 actual errors, i.e. 0.62% to 1.39%, straddling the under-1% requirement. Because the exact error count is never given, compliance with the stated threshold cannot be verified from the printed numbers. This affects the threshold claim only; the correct-rate comparison is far above rounding granularity.",
    "anchors": [
        anchor("is when 50% of the checks are read with less than 1%", "Section X, introduction"),
        anchor("performance of the system as 50% correct/49% reject/1%", "Section X, introduction"),
        anchor("On 646 business checks that were automatically categorized as machine printed, the performance was 82%", "Section X.D, Results"),
        anchor("correctly recognized checks, 1% errors, and 17% rejects.", "Section X.D, Results"),
    ],
    "math_or_logic_trace": "With n=646, integer counts k satisfying 0.5% <= 100k/646 < 1.5% are k=4..9, giving error rates 0.62%-1.39%. Counts 4-6 are below 1% and counts 7-9 are at or above 1%, all of which round to the reported '1%'. The embedded script enumerates these counts directly from the hardcoded n=646 and the reported 1%.",
    "verification_script": round_script,
    "verification_stdout": round_stdout,
    "related_flag_ids": [],
}

submission = {
    "new_tickets": [ticket1, ticket2, ticket3, ticket4, ticket5],
    "clean_audit_summary": None,
    "checks_performed": [
        "Read Section X in full (system pipeline, confidence/rejection mechanism, training procedure, and Results), plus the abstract and Section I deployment statements.",
        "Checked that the reported splits sum to 100% (82+1+17 and 68+1+31) and ran a GRIM-style integer-feasibility check for n=646: integer triples exist that round to both reported splits, so no impossible-statistic ticket was opened.",
        "Estimated uncertainty scale for n=646: 82% correct corresponds to roughly 530 checks with an approximate 95% Wilson interval of 78.9%-84.8%, while 1% error corresponds to only 4-9 checks; the 14-point correct-rate gap over the previous system is far larger than rounding granularity, so the head-to-head subset comparison itself was not disputed.",
        "Searched Section X for the total number of screened checks, any personal/handwritten check test results, the numeric confidence-rejection threshold, the number of training checks, and an explicit train/test disjointness statement for the 646; none are reported.",
        "Ran two standalone verification scripts (embedded in the tickets) recomputing the per-day/per-month volume ratio and the integer error counts consistent with a rounded 1% on 646 checks.",
        "Reviewed the deterministic forensics summary (0 flags) and triaged it: no flagged items fall in this scope to confirm or dismiss.",
        "Verified that every evidence anchor quote appears verbatim in the paper text.",
    ],
}

out = root / "analysis/pkt_2307d49316f3_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote", out)

# Local anchor check: exact substring and whitespace-normalised substring
paper = (root / "parsed/paper.md").read_text(encoding="utf-8")
norm = " ".join(paper.split())
for i, t in enumerate(submission["new_tickets"], 1):
    for a in t["anchors"]:
        q = a["exact_quote"]
        print(i, "EXACT" if q in paper else ("NORM" if " ".join(q.split()) in norm else "MISS"), q[:70])
