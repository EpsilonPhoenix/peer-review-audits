import json, subprocess, sys, pathlib

script1 = r'''# Numbers hardcoded from the Abstract and Study 1 / Study 2 Results.
# Abstract: 84 shared beliefs (Study 1) and 44 shared beliefs (Study 2).
# Results: 84 and 44 are summary beliefs, both shared and idiosyncratic.
# Study 1 shared total: 57 after 10 interviews + 2 new at interview 13 = 59.
# Study 2 shared total: stated as 35; cross-check 14 + 9 + 12 = 35.
abstract_study1 = 84
summary_study1 = 84
shared_study1 = 57 + 2
abstract_study2 = 44
summary_study2 = 44
shared_study2 = 35
cross_check_study2 = 14 + 9 + 12
print("Study 1 shared total from Results:", shared_study1)
print("Study 1 abstract overstatement:", abstract_study1 - shared_study1)
print("Study 1 overstatement percent:", round(100 * (abstract_study1 - shared_study1) / shared_study1, 1))
print("Study 2 shared total from Results:", shared_study2)
print("Study 2 construct cross-check 14+9+12:", cross_check_study2)
print("Study 2 abstract overstatement:", abstract_study2 - shared_study2)
print("Study 2 overstatement percent:", round(100 * (abstract_study2 - shared_study2) / shared_study2, 1))
'''

script2 = r'''# Numbers hardcoded from Study 2 Results and General Discussion.
# Results: Normative saturation after 14; Control criterion met after 13,
# with one further Control belief at interview 14.
# Discussion: Normative-only after 13; Control-only after 14.
# Behavioural stop is 15 in both places; no new Behavioural belief after 15,
# and no new Normative belief after interview 11, in the reported sample.
results_stop = {"Behavioural": 15, "Normative": 14, "Control": 13}
discussion_stop = {"Behavioural": 15, "Normative": 13, "Control": 14}
control_new_at = 14
missed_with_results_stops = 1 if results_stop["Control"] < control_new_at else 0
missed_with_discussion_stops = 1 if discussion_stop["Control"] < control_new_at else 0
print("Results stops:", results_stop)
print("Discussion stops:", discussion_stop)
print("Missed beliefs using Results stops:", missed_with_results_stops)
print("Missed beliefs using Discussion stops:", missed_with_discussion_stops)
print("Normative and Control stops are transposed:", results_stop["Normative"] == discussion_stop["Control"] and results_stop["Control"] == discussion_stop["Normative"])
'''

script3 = r'''# Table 1 entries hardcoded from the quotes printed in Table 1.
# Background summary says definitions were consistent and meant no new
# themes, findings, concepts or problems.
# Entry 8 (Wainberg et al.) defines saturation as a sufficient number of
# field observations for specific time periods and days.
# The Table 1 footnote describes a within-participant use that does not
# relate to sample size (entry 5, Hawkins and Abrams, is marked with it).
no_new_definition_rows = [1, 3, 6, 13, 15, 17]
different_definition_rows = {8: "sufficient number of field observations", 5: "within-participant; does not relate to sample size"}
print("Rows with an explicit no-new definition in the quote:", no_new_definition_rows)
print("Rows with a different quoted meaning:", different_definition_rows)
print("Number of different-meaning rows shown in Table 1:", len(different_definition_rows))
'''

script4 = r'''# Numbers hardcoded from Study 2 Results and General Discussion.
# Control beliefs: 11 shared after 10 interviews + 1 further at interview 14 = 12.
# Entire study: 35 shared beliefs in total. One Control belief missed.
control_total = 11 + 1
all_shared_total = 35
missed = 1
pooled_percent = 100 * missed / all_shared_total
control_only_percent = 100 * missed / control_total
print("Control shared total:", control_total)
print("Pooled missed percent (1 of 35):", round(pooled_percent, 2))
print("Control-only missed percent (1 of 12):", round(control_only_percent, 2))
print("Ratio of Control-only rate to pooled rate:", round(control_only_percent / pooled_percent, 2))
'''

def run_script(s):
    r = subprocess.run([sys.executable, "-c", s], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr)
    return r.stdout.rstrip("\n")

tickets = [
    {
        "violation_type": "other",
        "severity": "high",
        "title": "Abstract mislabels all summary beliefs as shared beliefs in both studies",
        "headline": "Abstract calls all 84 and 44 beliefs shared, but many were mentioned by only one person.",
        "impact_tier": "major",
        "claim_ids": ["C1", "C5"],
        "direction": "weakens",
        "summary": "The Abstract says Study 1 identified 84 shared beliefs and Study 2 reported 44 shared beliefs. The Results sections say 84 and 44 are the totals of all summary beliefs, shared and idiosyncratic combined, where an idiosyncratic belief was mentioned by only one participant. The shared totals are lower: Study 1 had 57 shared beliefs after 10 interviews plus 2 new at interview 13, for 59 in total, and Study 2 had 35 shared beliefs in total. Readers relying on the Abstract therefore get a shared-belief pool inflated by 25 beliefs in Study 1 and by 9 beliefs in Study 2.",
        "anchors": [
            {"exact_quote": "identified 84 shared beliefs of 14 general medical practitioners", "location": "Abstract", "source_kind": "text"},
            {"exact_quote": "Eighty-four summary beliefs (both shared and idiosyncratic) were", "location": "Study 1 Results", "source_kind": "text"},
            {"exact_quote": "reported 44 shared beliefs about taking genetic testing", "location": "Abstract", "source_kind": "text"},
            {"exact_quote": "Forty-four summary beliefs (both shared and idiosyncratic) were", "location": "Study 2 Results", "source_kind": "text"},
            {"exact_quote": "yielded 57 shared beliefs and there were no new shared beliefs in interviews 11 or 12.", "location": "Study 1 Results", "source_kind": "text"},
            {"exact_quote": "there were two new shared beliefs at interview 13", "location": "Study 1 Results", "source_kind": "text"},
            {"exact_quote": "The total number of shared beliefs elicited in the study was 35.", "location": "Study 2 Results", "source_kind": "text"}
        ],
        "math_or_logic_trace": "Study 1: shared total = 57 shared after 10 interviews + 2 new shared at interview 13 = 59. The Abstract figure of 84 exceeds this by 84 - 59 = 25 beliefs, i.e. 42.4% above the shared total, and equals the Results total that explicitly includes idiosyncratic beliefs mentioned by only one participant. Study 2: shared total is stated as 35 (cross-check from construct totals: 14 Behavioural + 9 Normative + 12 Control = 35). The Abstract figure of 44 exceeds this by 44 - 35 = 9 beliefs, i.e. 25.7% above the shared total, and again equals the Results total including idiosyncratic beliefs. The error is therefore a mislabelling of the belief category, repeated for both studies, not a rounding difference.",
        "verification_script": script1,
        "verification_stdout": run_script(script1),
        "related_flag_ids": []
    },
    {
        "violation_type": "other",
        "severity": "medium",
        "title": "General Discussion transposes Study 2 Normative and Control stopping interviews",
        "headline": "Discussion swaps the Normative and Control stopping interviews for Study 2.",
        "impact_tier": "minor",
        "claim_ids": ["C5"],
        "direction": "weakens",
        "summary": "In the Study 2 Results, Normative saturation was reached after 14 interviews, while the Control criterion was met after 13 interviews and one further Control belief then appeared at interview 14. The General Discussion reverses these two stopping points, saying a Normative-only study would have stopped after 13 interviews and a Control-only study after 14 interviews. That reversed version also contradicts the next sentence in the Discussion, because stopping Control sampling after interview 14 would have included the interview-14 Control belief, so zero beliefs would have been missed on that account rather than one. The one-missed-belief statement matches the Results stopping points, not the Discussion stopping points.",
        "anchors": [
            {"exact_quote": "of the stopping criterion thus suggests that construct saturation was reached after 14", "location": "Study 2 Results, Normative beliefs", "source_kind": "text"},
            {"exact_quote": "met after 13 interviews, but if interviewing had ceased at that point, one further Control", "location": "Study 2 Results, Control beliefs", "source_kind": "text"},
            {"exact_quote": "belief would have been missed (at interview 14).", "location": "Study 2 Results, Control beliefs", "source_kind": "text"},
            {"exact_quote": "have ceased sampling after 15 interviews; a study to investigate only Normative beliefs", "location": "General Discussion", "source_kind": "text"},
            {"exact_quote": "would have ceased sampling after 13 interviews; and a study to investigate only Control", "location": "General Discussion", "source_kind": "text"},
            {"exact_quote": "beliefs would have ceased sampling after 14 interviews. If this had occurred, one shared", "location": "General Discussion", "source_kind": "text"}
        ],
        "math_or_logic_trace": "Results stopping points: Behavioural 15, Normative 14, Control 13. Discussion stopping points: Behavioural 15, Normative 13, Control 14. The Normative and Control values are exactly transposed. The missed Control belief occurred at interview 14, so missed = 1 when the Control stop is 13 (Results) and missed = 0 when the Control stop is 14 (Discussion). No new Normative belief after interview 11 is reported, so the transposition does not create a Normative miss either way. Hence the Discussion paragraph is internally inconsistent: its stated stopping points imply 0 missed beliefs, while its stated result is 1 missed belief.",
        "verification_script": script2,
        "verification_stdout": run_script(script2),
        "related_flag_ids": []
    },
    {
        "violation_type": "citation_misrepresentation",
        "severity": "medium",
        "title": "Table 1 review summary overstates consistency of saturation definitions",
        "headline": "Review summary calls saturation definitions consistent, but Table 1 quotes show different meanings.",
        "impact_tier": "minor",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "summary": "The Background says the definitions in the reviewed papers were consistent and meant that no new themes, findings, concepts or problems were evident. Table 1 itself quotes exceptions to that summary. One entry defines saturation as a sufficient number of field observations for specific time periods and days, which is a coverage criterion rather than a no-new-themes criterion. A Table 1 footnote also describes a within-participant use of the term, where the interviewee had said all they wanted to say, and notes that this type does not relate to sample size. The blanket consistency statement therefore overgeneralises the very quotations presented as the review evidence, even though the broader point that stopping decisions were often unclear remains supported.",
        "anchors": [
            {"exact_quote": "consistent; data saturation meant that no new themes, findings, concepts or problems", "location": "Background, review of Social Science and Medicine papers", "source_kind": "text"},
            {"exact_quote": "Saturation (i.e., a sufficient number of field observations) was reached for specific time periods of the", "location": "Table 1, entry 8", "source_kind": "table"},
            {"exact_quote": "a This paper appeared to use this term as a within-participant term, i.e., the interviewer felt that it was appropriate to end the interview because", "location": "Table 1 footnote", "source_kind": "footnote"},
            {"exact_quote": "This type of saturation is important but, as it does not relate to sample size,", "location": "Table 1 footnote", "source_kind": "footnote"}
        ],
        "math_or_logic_trace": "The Background claim is universal in form: definitions were consistent and meant no new themes, findings, concepts or problems. A single quoted counterexample defeats a universal consistency claim, and Table 1 supplies two kinds of exception: entry 8 defines saturation by a sufficient number of field observations for time periods and days, and the Table 1 footnote describes a within-participant meaning that the authors themselves say does not relate to sample size. These exceptions do not change the count of papers mentioning saturation, but they mean the summarised definition does not accurately describe all of the quoted definitions.",
        "verification_script": script3,
        "verification_stdout": run_script(script3),
        "related_flag_ids": []
    },
    {
        "violation_type": "math_derivation_error",
        "severity": "medium",
        "title": "Pooled 3 percent missed-belief figure masks the Control-only miss rate",
        "headline": "The 3% missed-belief figure pools other belief types and hides a larger Control-only miss rate.",
        "impact_tier": "major",
        "claim_ids": ["C5"],
        "direction": "weakens",
        "summary": "The General Discussion assesses construct-level stopping using three single-construct hypothetical studies, then reports that one missed belief out of the total of 35 shared beliefs, or 3%, would have been missed. The one missed belief was a Control belief. In the Control-only hypothetical study that the paragraph itself poses, the relevant pool is the 12 shared Control beliefs in Study 2 (11 after 10 interviews plus the one at interview 14), so the miss rate for that hypothetical study is 1 of 12, or 8.3%, not 1 of 35. Pooling Behavioural and Normative beliefs that a Control-only study would not be investigating dilutes the miss rate nearly threefold. The paragraph then compares this pooled belief percentage with a per-study 5% significance criterion, which mixes a percentage of beliefs missed with a probability per study.",
        "anchors": [
            {"exact_quote": "analysis sample had yielded 11 shared Control beliefs. The criteria for saturation were", "location": "Study 2 Results, Control beliefs", "source_kind": "text"},
            {"exact_quote": "belief would have been missed (at interview 14).", "location": "Study 2 Results, Control beliefs", "source_kind": "text"},
            {"exact_quote": "In all, 14 shared behavioural beliefs were elicited.", "location": "Study 2 Results, Behavioural beliefs", "source_kind": "text"},
            {"exact_quote": "belief from the sample interviewed (out of the total of 35), or 3%, would have been", "location": "General Discussion", "source_kind": "text"},
            {"exact_quote": "(in the same way that the 0.05 significance criterion for quantitative studies allows that a", "location": "General Discussion", "source_kind": "text"},
            {"exact_quote": "Type 1 error may be made in approximately 5% of studies). We therefore suggest that", "location": "General Discussion", "source_kind": "text"}
        ],
        "math_or_logic_trace": "Pooled calculation as printed: 1 missed / 35 total shared beliefs = 2.86%, rounded to 3%. Control-only calculation for the hypothetical Control study posed in the same paragraph: Control total = 11 shared Control beliefs after 10 interviews + 1 further Control belief at interview 14 = 12; missed rate = 1 / 12 = 8.33%. Ratio: 8.33 / 2.86 = 2.92, so pooling understates the affected construct miss rate by nearly a factor of three. Separately, 5% Type 1 error is a probability per study of a false positive decision, whereas 3% here is a share of beliefs missed; the two percentages have different denominators and are not directly comparable measures of stopping-rule error.",
        "verification_script": script4,
        "verification_stdout": run_script(script4),
        "related_flag_ids": []
    }
]

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Recounted Table 1: 18 rows, matching the 18 papers said to mention data saturation, and verified June 2006 to September 2007 inclusive is a 16-month window.",
        "Compared every number in the Abstract against the Results sections, including the 84 and 44 belief totals, the Study 1 shared total (57 plus 2 at interview 13), and the Study 2 shared total of 35 with its construct cross-check (14 plus 9 plus 12).",
        "Checked Study 2 construct stopping interviews in the Results (Behavioural 15, Normative 14, Control 13) against the General Discussion hypothetical stopping points and simulated the missed-belief count under both sets of stopping points.",
        "Read all 18 Table 1 quotations and the Table 1 footnote against the Background claim that definitions were consistent and meant no new themes, findings, concepts or problems.",
        "Recomputed the General Discussion missed-belief percentage as 1 of 35 and, for the Control-only hypothetical study posed in the same paragraph, as 1 of 12 Control beliefs (11 plus 1 at interview 14).",
        "Checked the Guest et al. figures as reported in the Background and General Discussion (97% of important codes within the first 12 interviews) and found those two reports consistent with each other.",
        "Reviewed the deterministic forensics summary (9 checks, 0 flags); the paper reports no inferential p-values for the saturation rule, so statcheck-style recomputation did not apply beyond the counts checked above."
    ]
}

out = pathlib.Path(__file__).with_name("pkt_b6b7e73986e4_submission.json")
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n")
print(out)
for t in tickets:
    print("---", t["title"])
    print(t["verification_stdout"])
