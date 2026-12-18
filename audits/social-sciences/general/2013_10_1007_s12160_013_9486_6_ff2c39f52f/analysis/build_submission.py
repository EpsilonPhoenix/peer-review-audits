import json, subprocess, pathlib
root = pathlib.Path("/tmp/apr-swarm-work/paper_da37a6de106d/data/papers/10_1007_s12160_013_9486_6_ff2c39f52f")
def script_and_stdout(name):
    p = root / "analysis" / name
    code = p.read_text(encoding="utf-8")
    out = subprocess.check_output(["python3", str(p)], text=True)
    return code, out.rstrip("\n")

s1, o1 = script_and_stdout("check_ticket1.py")
s2, o2 = script_and_stdout("check_ticket2.py")
s3, o3 = script_and_stdout("check_ticket3.py")
s4, o4 = script_and_stdout("check_ticket4.py")

def anchor(quote, location, kind):
    return {"exact_quote": quote, "location": location, "source_kind": kind}

submission = {
    "new_tickets": [
        {
            "violation_type": "table_arithmetic_error",
            "severity": "high",
            "title": "Round-1 reliability summary and pooled 23-of-26 count do not match Table 3",
            "headline": "The first-round reliability summary miscounts the failures in Table 3, and the headline count hides a first-round failure.",
            "impact_tier": "major",
            "summary": (
                "Table 3 reports 22 adjusted kappa values for round 1. They range from 0.38 to 0.87, not 0.38 to 0.85 as stated in the Results, "
                "and four are below 0.60 (Prompts/cues 0.42, Goal setting behavior 0.56, Tailored personalized message 0.50, and Instruction on how to perform the behavior 0.38), not three. "
                "The Discussion repeats a three-name list of below-0.60 techniques and omits Prompts/cues. The headline that 23 of 26 techniques reached 0.60 also pools two different rounds "
                "(45 descriptions with five coders, then 40 descriptions with six coders and an amended list) without stating a combining rule: 11 techniques have two kappa values, so there are 37 scores in total, "
                "33 of them at or above 0.60. Twenty-three distinct techniques pass only if each technique is judged by its latest (round 2 where available) score; a technique that must pass every reported score gives 22. "
                "Round 2 on its own is clean on this check (all 15 values are 0.60 or above), so the error distorts the first-round evidence rather than overturning the round-2 result."
            ),
            "claim_ids": ["C2"],
            "direction": "weakens",
            "anchors": [
                anchor("Adjusted Kappa scores ranged from 0.38 to 0.85, with three scores below 0.60.", "Results, Steps 5 and 7: reliability testing rounds 1 and 2", "text"),
                anchor("| Pharmacological support [11.1] | 0.87, 0.85 | Non-specific encouragement b | 0.82 | Social comparison [6.2] | 0.90 |", "Table 3 (round 1 value 0.87 is the first value in each round-1-and-2 pair)", "table"),
                anchor("| Prompts/cues [7.1] | 0.42, 0.70 | Tailored personalized message", "Table 3", "table"),
                anchor("below 0.60 (‘Instruction on how to perform the behavior’, ‘Tailored personal message’, and", "Discussion, reliability paragraph", "text"),
                anchor("23 of which achieved Kappa scores of 0.60 or above and met our criteria of a BCT (see", "Results, Steps 5 and 7", "text"),
                anchor("23 had adjusted Kappas of 0.60 or above.", "Abstract, Results", "text"),
            ],
            "math_or_logic_trace": (
                "Round 1 values from Table 3 (11 both-rounds first values plus 11 round-1-only values) give n=22, min 0.38, max 0.87 (Pharmacological support and Demonstration of the behaviour both start with 0.87), "
                "and four values below 0.60. Round 2 values (11 both-rounds second values plus 4 round-2-only) give n=15, range 0.60-0.90, none below 0.60, matching the text for round 2. "
                "Distinct techniques = 11+11+4 = 26, but total scores = 22+15 = 37. Judging each distinct technique by its latest score gives 23 passes and reproduces the headline only under that unstated rule; "
                "Prompts/cues (0.42 then 0.70) is counted as a pass despite a below-0.60 first-round score, and requiring every reported score to be at least 0.60 gives 22 passes (33 of 37 individual scores pass)."
            ),
            "verification_script": s1,
            "verification_stdout": o1,
            "related_flag_ids": [],
        },
        {
            "violation_type": "table_arithmetic_error",
            "severity": "high",
            "title": "The 62 unassessable BCTs figure does not reconcile with the 93-BCT taxonomy and Table 3",
            "headline": "More of the final taxonomy has no reliability evidence than the paper states.",
            "impact_tier": "major",
            "summary": (
                "The Discussion says reliability could not be assessed for 62 techniques. Table 3 assesses 26 distinct techniques across the two rounds, but two of them (Non-specific encouragement and Tailored personalized message) are marked as not in Taxonomy v1, "
                "the Tailored technique also being described in the Discussion as removed from the taxonomy. That leaves 24 techniques in the final 93-technique taxonomy with any reliability assessment, so 69 final techniques have none, not 62. "
                "Even using the headline 26 gives 93-26=67, still not 62; the paper's implied total, 26+62=88, is a list size stated nowhere (the list after round-1 amendments is stated as 86). "
                "Reliability coverage of the final taxonomy is therefore 24 of 93 (25.8%), and only 22 of those 24 reach 0.60 on their latest score, because the headline 23 includes the non-taxonomy Non-specific encouragement. "
                "The paper does acknowledge qualitatively that infrequent techniques could not be assessed, which is why this distorts rather than destroys the conclusion."
            ),
            "claim_ids": ["C5", "C2"],
            "direction": "weakens",
            "anchors": [
                anchor("This resulted in 93 BCTs clustered into 16 groups.", "Abstract, Results", "text"),
                anchor("to assess reliability for the 62 BCTs occurring with low frequency in the 85 coded", "Discussion, reliability paragraph", "text"),
                anchor("a Reliability shown for BCTs observed at least five times; b BCT not in taxonomy v1", "Table 3 footnotes", "footnote"),
                anchor("| Pharmacological support [11.1] | 0.87, 0.85 | Non-specific encouragement b | 0.82 | Social comparison [6.2] | 0.90 |", "Table 3", "table"),
                anchor("‘Tailored personal message’ was a mode of delivery rather than a BCT and therefore", "Discussion, reliability paragraph", "text"),
                anchor("resulting in a list of 86 BCTs.", "Results, Steps 5 and 7 (list size after round-1 amendments)", "text"),
            ],
            "math_or_logic_trace": (
                "Assessed in final taxonomy = 26 Table 3 techniques minus 2 flagged/removed as not in Taxonomy v1 = 24. Unassessed in final taxonomy = 93-24 = 69, which exceeds the stated 62 by 7. "
                "Using the unadjusted headline denominator gives 93-26 = 67, also not 62. The stated pair (26 assessed, 62 unassessed) implies a denominator of 88, whereas the only list size stated for the reliability period is 86 after round 1, "
                "and the final taxonomy is 93 after Step 8 additions that were never reliability-tested. Latest-score passes in the final taxonomy = 23 distinct passes minus 1 pass for the non-taxonomy Non-specific encouragement = 22."
            ),
            "verification_script": s2,
            "verification_stdout": o2,
            "related_flag_ids": [],
        },
        {
            "violation_type": "impossible_statistic",
            "severity": "low",
            "title": "Tailored personalized message kappa of 0.50 cannot arise from the stated calculation with 45 descriptions",
            "headline": "One reported reliability score cannot result from the stated calculation with 45 coded descriptions.",
            "impact_tier": "minor",
            "summary": (
                "The paper uses prevalence- and bias-adjusted kappa (Byrt and colleagues), which for a present/absent judgement equals twice the proportion of agreeing descriptions minus one. "
                "Round 1 double-coded 45 descriptions, so the attainable rounded values step through 0.47 and 0.51 with nothing rounding to 0.50. Every other reported value in Table 3 (21 of 22 round-1 values and all 15 round-2 values) matches an exact agreement count, "
                "but the 0.50 reported for Tailored personalized message has no possible agreement count out of 45. The paper does not describe any averaging over separate coder pairs that could explain an off-grid value. "
                "This is a localised error: the nearest attainable values (0.47 or 0.51) are still below 0.60, and the technique was removed from the taxonomy, so its pass/fail status is unchanged."
            ),
            "claim_ids": ["C2"],
            "direction": "weakens",
            "anchors": [
                anchor("Five members of the study team coded 45 intervention descriptions.", "Methods, Step 5: reliability testing round 1", "text"),
                anchor("prevalence and bias effects [36, 37]. Conventionally, a Kappa of <0.60 is considered poor to", "Methods, Step 7 (adjusted kappa definition)", "text"),
                anchor("| Prompts/cues [7.1] | 0.42, 0.70 | Tailored personalized message", "Table 3", "table"),
                anchor("b | 0.50 |  |  |", "Table 3 (Tailored personalized message row, round-1-only column)", "table"),
            ],
            "math_or_logic_trace": (
                "PABAK = 2*(agreements/45)-1. Enumerating agreements 0..45 and rounding to two decimals gives no 0.50: 33 agreements give 0.4667 (0.47) and 34 give 0.5111 (0.51). "
                "The same enumeration reproduces all 21 other round-1 values uniquely and all 15 round-2 values with denominator 40, confirming the pooled calculation and rounding convention; 0.50 is the sole exception."
            ),
            "verification_script": s3,
            "verification_stdout": o3,
            "related_flag_ids": [],
        },
        {
            "violation_type": "other",
            "severity": "low",
            "title": "Reporting rule states the 40-description round-2 sample for a rule introduced as applying to both rounds",
            "headline": "The written reliability reporting rule cites the wrong number of coded descriptions for the first round.",
            "impact_tier": "minor",
            "summary": (
                "Round 1 coded 45 intervention descriptions and round 2 coded 40. The Methods paragraph that begins by describing both rounds ends with the reporting rule that kappa values are shown only for techniques observed at least five times by either coder in the 40 descriptions. "
                "As written, that denominator can only describe round 2, yet Table 3 includes 11 round-1-only techniques assessable in the 45-description round. The rule therefore misdescribes the round-1 assessability threshold; the Table 3 values themselves are unaffected."
            ),
            "claim_ids": ["C2"],
            "direction": "weakens",
            "anchors": [
                anchor("For both rounds, each intervention description was coded independently by two team", "Methods, Step 7 (both-rounds paragraph)", "text"),
                anchor("BCTs which were observed at least five times by either coder in the 40 intervention", "Methods, Step 7 (reporting rule)", "text"),
                anchor("Five members of the study team coded 45 intervention descriptions.", "Methods, Step 5: reliability testing round 1", "text"),
                anchor("reliability testing. The team coded 40 intervention descriptions using the amended list. The", "Methods, Step 7: reliability testing round 2", "text"),
                anchor("testing 22 BCTs were observed five or more times and therefore could be assessed.", "Results, Steps 5 and 7 (round-1 assessable count)", "text"),
            ],
            "math_or_logic_trace": (
                "Round 1 descriptions = 45 (Step 5 plus 40 in round 2 = the 85 coded descriptions cited in the Discussion). The both-rounds paragraph's rule cites 40, a 5-description mismatch for round 1. "
                "Table 3 round-1 assessable count is 22 = 11 both-rounds + 11 round-1-only, so 11 reported round-1 values necessarily used the 45-description denominator, contradicting the rule as written."
            ),
            "verification_script": s4,
            "verification_stdout": o4,
            "related_flag_ids": [],
        },
    ],
    "clean_audit_summary": (
        "Several reliability checks verified clean: round-2 range and counts (15 values, 0.60-0.90, none below 0.60), the assessable-count union (22 round-1 and 15 round-2 values overlapping in 11 techniques give 26 distinct), "
        "and round-2 coder workload (40 descriptions coded by two people need 80 assignments across six coders each coding 9-14, which is feasible). The single deterministic forensics flag (sample size 37 to 14) was triaged as a false positive: "
        "37 counts techniques with two or more definitions in Step 1 and 14 counts Delphi participants, unrelated units that are not the reliability samples (45 and 40 descriptions coded by five and six team members). "
        "The four tickets above cover the genuine reliability discrepancies found."
    ),
    "checks_performed": [
        "Recounted every Table 3 kappa by column (11 both-rounds pairs, 11 round-1-only, 4 round-2-only) and reproduced round ranges, below-0.60 counts, and distinct-technique unions with a standalone script.",
        "Checked the pooled 23-of-26 headline under latest-score and every-score combining rules (37 total scores; 23 latest passes versus 22 every-score passes) and located the omitted below-0.60 technique (Prompts/cues, 0.42 in round 1).",
        "Reconciled the Discussion's 62 unassessable techniques against the 93-technique final taxonomy and Table 3 footnote b (24 assessed in final taxonomy, 69 unassessed; implied denominator 88 versus stated list of 86).",
        "Tested all 37 reported kappas for attainability under prevalence- and bias-adjusted kappa (2*agreement-1) with denominators 45 (round 1) and 40 (round 2); 36 fit unique agreement counts, Tailored personalized message 0.50 fits none.",
        "Checked the at-least-five-occurrences reporting rule across Methods Steps 5 and 7 (45 versus 40 descriptions, either-coder wording) and the round-1-only techniques it covers.",
        "Verified round-2 coder arithmetic (six coders, 9-14 descriptions each, 80 paired assignments needed) and added-member change from five to six coders between rounds; no inconsistency found.",
        "Checked exact-0.60 scores (Social support general round 1; Persuasive argument round 2) against the paper's operational at-or-above-0.60 pass criterion used in the Results; noted but did not ticket the gap in the cited conventional bands (0.61-0.80 strong).",
        "Triaged forensics flag flg_6f7239e745aa (37 to 14) as a false positive from unrelated counts (definitions in Step 1 versus Delphi participants) and confirmed it does not concern the reliability samples.",
        "Confirmed Goal setting (behavior) [1.1] and Instruction on how to perform a behavior [4.1] appear in the final taxonomy despite round-1 kappas below 0.60 and no round-2 score, while Tailored personalized message was removed.",
    ],
}

out = root / "analysis" / "pkt_5249bc93b223_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"wrote {out} tickets={len(submission['new_tickets'])}")
