import json, subprocess, sys, pathlib

OUT = pathlib.Path("/tmp/apr-swarm-work/paper_2d9997cae811/data/papers/10_1186_s12874_016_0116_4_e8b260baa9/analysis/pkt_c9265127ebd3_submission.json")

def run(script):
    r = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr)
    return r.stdout.strip()

# --- Scripts (standalone, hardcoded numbers) ---
s_two = """# Abstract and Table 3 (N=494): two-reviewer percentages
n = 494
independent = [167, 133, 108]
verifier = [10, 11, 43]
labels = ["title/abstract screening", "full-text screening", "data charting"]
claimed = [36, 29, 30]
for label, ind, ver, claim in zip(labels, independent, verifier, claimed):
    ind_pct = 100 * ind / n
    combined = ind + ver
    combined_pct = 100 * combined / n
    print(f"{label}: independent-only {ind}/{n} = {ind_pct:.2f}% -> {round(ind_pct)}%; independent+verifier {combined}/{n} = {combined_pct:.2f}% -> {round(combined_pct)}%; claimed in abstract {claim}%; missing if independent-only = {100 - ind_pct:.2f}%")
print("Text missing values are 64% for title/abstract and 71% for full-text, i.e. 100-36 and 100-29, not the independent-only missing values above.")
"""

s_funding = """# Table 1 (N=516) funding counts and Results text claim of 66% reported
total = 516
scoping = 494
other = total - scoping
public = 330
industry = 11
nonsponsored = 25
not_reported = 150
reported = public + industry + nonsponsored
print(f"Table 1 funding counts sum: {public}+{industry}+{nonsponsored}+{not_reported} = {public+industry+nonsponsored+not_reported}")
print(f"Reported funding in Table 1: {reported}/{total} = {100*reported/total:.2f}%")
print(f"Publicly sponsored in Table 1: {public}/{total} = {100*public/total:.2f}%")
print(f"Text claim: funding reported in 66% of the reviews")
min_scoping_reported = reported - other
max_scoping_reported = reported
print(f"Other included articles besides the 494 scoping reviews: {other}")
print(f"If 66% meant 66% of the 494 scoping reviews, that is {0.66*494:.2f} reviews, but at least {min_scoping_reported} and at most {max_scoping_reported} of the 494 must have reported funding given the Table 1 total: {100*min_scoping_reported/494:.2f}% to {100*max_scoping_reported/494:.2f}%. 66% is below the minimum possible value.")
"""

s_patients = """# Table 4 (n=494) target audiences and Results text claim
n = 494
patients = 27
calc = 100 * patients / n
print(f"Table 4: Patients and Community Members 27 (5%)")
print(f"Calculated: 27/494*100 = {calc:.2f}% -> {round(calc)}%")
print(f"Text claim: patients (27%)")
print(f"Difference: 27.00 - {calc:.2f} = {27-calc:.2f} percentage points")
print("The count 27 appears in the text as if it were a percent.")
"""

s_kt = """# Table 2 (n=494) Knowledge Translation and Results text claim
n = 494
both = 15
integrated_only = 28
end_only = 46
print(f"Table 2 both integrated and end-of-grant: {both}/{n} = {100*both/n:.2f}% -> {round(100*both/n)}%")
print(f"Table 2 integrated only: {integrated_only}/{n} = {100*integrated_only/n:.2f}% -> {round(100*integrated_only/n)}%")
print(f"Table 2 end-of-grant only: {end_only}/{n} = {100*end_only/n:.2f}% -> {round(100*end_only/n)}%")
print(f"6% of 494 = {0.06*n:.2f} reviews")
print("Text claim: Six percent reported using both integrated and end-of-grant strategies. That 6% matches the integrated-only row, not the both row (15 reviews, 3%).")
"""

s_flow = """# Results literature-search flow in the text
full_text = 874
excluded_method = 346
excluded_health = 3
excluded_english = 2
included_claimed = 516
remaining = full_text - excluded_method - excluded_health - excluded_english
print(f"{full_text} - {excluded_method} - {excluded_health} - {excluded_english} = {remaining}")
print(f"Claimed included afterwards: {included_claimed}")
print(f"Unexplained difference: {remaining} - {included_claimed} = {remaining-included_claimed}")
"""

s_duration = """# Table 1 header N=516 versus Duration of review rows
header_n = 516
counts = [23, 11, 7, 453]
row_sum = sum(counts)
print(f"Duration counts: {' + '.join(str(c) for c in counts)} = {row_sum}")
for c in counts:
    print(f"{c}/{row_sum} = {100*c/row_sum:.2f}% ; {c}/{header_n} = {100*c/header_n:.2f}%")
print(f"Table percentages 5%, 2%, 1%, 92% match the {row_sum} denominator, not the Table 1 header N={header_n}.")
print(f"453/{row_sum} = {100*453/row_sum:.2f}% -> 92%, whereas 453/{header_n} = {100*453/header_n:.2f}% -> 88%.")
"""

tickets = []

# 1 Two reviewers
tickets.append({
  "violation_type": "table_arithmetic_error",
  "severity": "high",
  "title": "Two-reviewer percentages count a verifier as an independent second reviewer",
  "headline": "The headline dual-review percentages quietly count a verifier-only check as independent dual review, overstating compliance",
  "impact_tier": "major",
  "summary": "The Abstract reports that 36% used two reviewers for selecting citations, 29% for full-text screening and 30% for data charting, and the Results text describes missing independent dual screening as 64% and 71%. Table 3 separates at least two independent reviewers (167, 133 and 108 reviews; 34%, 27% and 22%) from one reviewer plus one verifier (10, 11 and 43 reviews). The abstract percentages only match, for the first two stages, if the verifier group is added to the independent group, and even then data charting is 151/494 = 30.6%, not 30% by normal rounding. Counting a verifier as an independent second reviewer inflates especially data charting, from 22% independent dual charting to a claimed 30%. Compliance was still low under either definition, so the overall need-for-better-reporting conclusion survives, but the size of the gap to the guidance is distorted.",
  "claim_ids": ["C2"],
  "direction": "weakens",
  "anchors": [
    {"exact_quote": "use of a protocol, 36 % used two reviewers for selecting citations for inclusion, 29 % used two reviewers for full-text", "location": "Abstract, Results", "source_kind": "text"},
    {"exact_quote": "screening, 30 % used two reviewers for data charting, and 43 % used a pre-defined charting form.", "location": "Abstract, Results", "source_kind": "text"},
    {"exact_quote": "reviewers | 167 (34 %) | 133 (27 %) | 108 (22 %) |", "location": "Table 3 Review process, at-least-two-independent-reviewers row", "source_kind": "table"},
    {"exact_quote": "verifier | 10 (2 %) | 11 (2 %) | 43 (9 %) |", "location": "Table 3 Review process, one reviewer and one verifier row", "source_kind": "table"},
    {"exact_quote": "reviewers independently screen titles/abstracts (missing", "location": "Results, Scoping review conduct compared with the Joanna Briggs Institute Guidance", "source_kind": "text"},
    {"exact_quote": "in 64 %) and screen full-text articles (missing in 71 %),", "location": "Results, Scoping review conduct compared with the Joanna Briggs Institute Guidance", "source_kind": "text"}
  ],
  "math_or_logic_trace": "Table 3 denominator is 494. Independent-only: 167/494=33.81%->34%, 133/494=26.92%->27%, 108/494=21.86%->22%. Adding the verifier row: (167+10)/494=35.83%->36%, (133+11)/494=29.15%->29%, (108+43)/494=30.57%->31% (abstract says 30%). Independent-only missing: 100-33.81=66.19% and 100-26.92=73.08%, not the text values 64% and 71%, which are 100 minus the abstract (verifier-inclusive) percentages. Hence the abstract and guidance-comparison text do not use the Table 3 independent-reviewer definition they invoke.",
  "verification_script": s_two,
  "verification_stdout": run(s_two),
  "related_flag_ids": []
})

# 2 Funding
tickets.append({
  "violation_type": "impossible_statistic",
  "severity": "medium",
  "title": "Funding-reported percentage in the text cannot be reconciled with Table 1",
  "headline": "The text says 66% reported funding, but Table 1 implies about 71% reported it and 66% is impossible for the 494 reviews",
  "impact_tier": "minor",
  "summary": "The Results text says funding was reported in 66% of the reviews, with 64% publicly sponsored. Table 1, headed N=516, lists 330 publicly sponsored, 11 industry-sponsored, 25 non-sponsored and 150 not reported, so 366/516 = 70.9% reported some funding status other than not reported. If the 66% were instead meant to describe only the 494 scoping reviews within the 516, it is still impossible: at most 22 of the 516 are other articles, so at least 344 of the 494 scoping reviews must have a reported funding source, at least 69.6%. The error does not overturn the qualitative point that public funding predominated, but the reported-funding proportion is wrong under either denominator.",
  "claim_ids": ["C3"],
  "direction": "weakens",
  "anchors": [
    {"exact_quote": "Most were conducted in North America (53 %) and Europe (38 %). Funding was reported in 66 % of the reviews,", "location": "Results, Study characteristics", "source_kind": "text"},
    {"exact_quote": "with the majority being publicly sponsored (64 %). The", "location": "Results, Study characteristics", "source_kind": "text"},
    {"exact_quote": "(N = 516) |  | Count (%) |", "location": "Table 1 Study characteristics, header", "source_kind": "table"},
    {"exact_quote": "| Funding Sources | Publicly sponsored | 330 (64 %) |", "location": "Table 1 Study characteristics, Funding Sources", "source_kind": "table"},
    {"exact_quote": "|  | Industry-sponsored | 11 (2 %) |", "location": "Table 1 Study characteristics, Funding Sources", "source_kind": "table"},
    {"exact_quote": "|  | Non-sponsored | 25 (5 %) |", "location": "Table 1 Study characteristics, Funding Sources", "source_kind": "table"},
    {"exact_quote": "|  | Funding not reported | 150 (29 %) |", "location": "Table 1 Study characteristics, Funding Sources", "source_kind": "table"},
    {"exact_quote": "that described the development of scoping review methodology, 494 were scoping reviews, and 18 were companion reports. All of the 18 companion reports were", "location": "Results, Literature search (composition of the 516 included articles)", "source_kind": "text"}
  ],
  "math_or_logic_trace": "Table 1: 330+11+25=366 reported funding; 366/516=70.93%. Not reported is 150/516=29.07%, whose complement is 70.93%, not 66%. composition anchor: 516 included = 494 scoping reviews + 18 companion reports + 4 development papers, so other=22. If x of the 494 scoping reviews reported funding, Table 1 total reported 366 implies 366-22 <= x <= 366, i.e. 344<=x<=366, i.e. 69.6% to 74.1% of 494. A claim of 66% of 494 (326 reviews) lies below the minimum possible 344, so it cannot describe either the full Table 1 sample or the 494-review subset consistent with Table 1.",
  "verification_script": s_funding,
  "verification_stdout": run(s_funding),
  "related_flag_ids": []
})

# 3 Patients
tickets.append({
  "violation_type": "table_arithmetic_error",
  "severity": "medium",
  "title": "Patient target-audience percentage in the text confuses the count with the percent",
  "headline": "Patients are described as 27% of target audiences when Table 4 shows 27 reviews, which is 5%",
  "impact_tier": "minor",
  "summary": "In the Knowledge translation activities section the text lists the main target audiences as researchers 89%, healthcare professionals 84%, policy-makers 53%, and patients 27%, citing Table 4. Table 4 (n=494) lists Patients and Community Members as 27 (5%). Twenty-seven is the count, not the percent: 27/494 is 5.5%, rounded to 5% in the table. The text therefore overstates patient/community targeting about five-fold, although this secondary audience result does not drive the paper's main conclusion about reporting guidance.",
  "claim_ids": ["C4"],
  "direction": "weakens",
  "anchors": [
    {"exact_quote": "and policy-makers (53 %), and patients (27 %; Table 4).", "location": "Results, Knowledge translation activities", "source_kind": "text"},
    {"exact_quote": "| Patients and Community Members | 27 (5 %) |", "location": "Table 4 Target audience(s)", "source_kind": "table"},
    {"exact_quote": "(n = 494) | Count (%) |", "location": "Table 4 Target audience(s), header", "source_kind": "table"}
  ],
  "math_or_logic_trace": "27/494*100 = 5.47%, which rounds to the table value 5%. The text value 27% would require about 133 reviews (0.27*494=133.4), not 27. The discrepancy is exactly the count copied into a percent position.",
  "verification_script": s_patients,
  "verification_stdout": run(s_patients),
  "related_flag_ids": []
})

# 4 KT both
tickets.append({
  "violation_type": "table_arithmetic_error",
  "severity": "low",
  "title": "Both-types knowledge translation percentage in the text doubles the Table 2 value",
  "headline": "Using both knowledge translation approaches is described as 6% when Table 2 shows 15 reviews, which is 3%",
  "impact_tier": "minor",
  "summary": "The Results text first correctly gives integrated knowledge translation as 6% and end-of-grant as 9%, then says six percent reported using both integrated and end-of-grant strategies. Table 2 lists the combined category Integrated and End-of-grant as 15 (3%), integrated-only as 28 (6%) and end-of-grant-only as 46 (9%) out of 494. The 6% attached to 'both' in the text is the integrated-only percentage, about double the correct 3% for both. Knowledge translation was uncommon under either number, so this localized error does not change the main conclusion.",
  "claim_ids": ["C4"],
  "direction": "weakens",
  "anchors": [
    {"exact_quote": "in 9 % of the reviews. Six percent of the scoping reviews", "location": "Results, Knowledge translation activities", "source_kind": "text"},
    {"exact_quote": "reported using both integrated and end-of-grant knowledge translation strategies. The target audience for the", "location": "Results, Knowledge translation activities", "source_kind": "text"},
    {"exact_quote": "1 (0 %) | Knowledge Integrated and 15 (3 %)", "location": "Table 2 Summary of scoping review methods, Knowledge Translation", "source_kind": "table"},
    {"exact_quote": "Integrated 28 (6 %)", "location": "Table 2 Summary of scoping review methods, Knowledge Translation", "source_kind": "table"}
  ],
  "math_or_logic_trace": "15/494*100=3.04%->3% (both category in Table 2). 28/494*100=5.67%->6% (integrated-only row). 46/494*100=9.31%->9% (end-of-grant-only row). The text assigns the integrated-only 6% to the both category; 6% of 494 is 29.6 reviews, roughly double the table count of 15 for both.",
  "verification_script": s_kt,
  "verification_stdout": run(s_kt),
  "related_flag_ids": []
})

# 5 Flow
tickets.append({
  "violation_type": "table_arithmetic_error",
  "severity": "medium",
  "title": "Literature-search flow in the text leaves seven full-text papers unaccounted for",
  "headline": "The search flow numbers in the text subtract to 523 included papers, not the stated 516",
  "impact_tier": "minor",
  "summary": "The Results text says 874 potentially relevant full-text papers were screened, then lists 346 exclusions for not being a methodology paper or scoping review, 3 for not being related to human health and 2 for not being written in English, and then says 516 papers were included. Those listed exclusions total 351, and 874-351=523, seven more than the stated included total. The included total itself is corroborated elsewhere by its breakdown (494 scoping reviews plus 18 companion reports plus 4 development papers), so this appears to be an incomplete flow accounting in the text rather than a different analytic sample, but seven papers are unexplained by the numbers as written.",
  "claim_ids": ["C1"],
  "direction": "weakens",
  "anchors": [
    {"exact_quote": "After screening 874 potentially relevant full-text papers,", "location": "Results, Literature search", "source_kind": "text"},
    {"exact_quote": "346 were excluded for not being a methodology paper or", "location": "Results, Literature search", "source_kind": "text"},
    {"exact_quote": "scoping review, 3 were excluded for not being related to", "location": "Results, Literature search", "source_kind": "text"},
    {"exact_quote": "human health, and 2 were excluded for not being written", "location": "Results, Literature search", "source_kind": "text"},
    {"exact_quote": "in English. Subsequently, 516 papers were included (full", "location": "Results, Literature search", "source_kind": "text"}
  ],
  "math_or_logic_trace": "874 - 346 - 3 - 2 = 523. The text then states 516 included. 523-516=7 papers are not accounted for by the three exclusion reasons listed in that passage.",
  "verification_script": s_flow,
  "verification_stdout": run(s_flow),
  "related_flag_ids": []
})

# 6 Duration
tickets.append({
  "violation_type": "table_arithmetic_error",
  "severity": "low",
  "title": "Table 1 duration rows use a 494 denominator under a 516 header without saying so",
  "headline": "Table 1 is headed 516 papers, but its duration rows add to 494 and their percentages use 494",
  "impact_tier": "minor",
  "summary": "Table 1 is headed Study Characteristics (N=516), and its year, continent and funding rows each sum to 516. The Duration of review rows, however, are 23, 11, 7 and 453, which sum to 494, and their printed percentages (5%, 2%, 1% and 92%) match a 494 denominator, not 516: for example 453/494=91.7%->92%, whereas 453/516=87.8%->88%. The table does not label that the duration rows cover only the 494 scoping reviews rather than all 516 included articles, so a reader using the stated header would misread the not-reported share by about four percentage points. Duration reporting was rare either way, so the main findings are unaffected.",
  "claim_ids": ["C1", "C3"],
  "direction": "weakens",
  "anchors": [
    {"exact_quote": "(N = 516) |  | Count (%) |", "location": "Table 1 Study characteristics, header", "source_kind": "table"},
    {"exact_quote": "| Duration of review | <6 months | 23 (5 %) |", "location": "Table 1 Study characteristics, Duration of review", "source_kind": "table"},
    {"exact_quote": "|  | 6–12 months | 11 (2 %) |", "location": "Table 1 Study characteristics, Duration of review", "source_kind": "table"},
    {"exact_quote": "|  | >12 months | 7 (1 %) |", "location": "Table 1 Study characteristics, Duration of review", "source_kind": "table"},
    {"exact_quote": "|  | Not reported | 453 (92 %) |", "location": "Table 1 Study characteristics, Duration of review", "source_kind": "table"}
  ],
  "math_or_logic_trace": "23+11+7+453=494, not the header 516 (difference 22, exactly the non-scoping-review articles). Percentages on 494: 23/494=4.66%->5%, 11/494=2.23%->2%, 7/494=1.42%->1%, 453/494=91.70%->92%, matching the printed values. On the header denominator 516 they would be 4.46%, 2.13%, 1.36% and 87.79%. The duration block therefore silently uses a different denominator from the table header.",
  "verification_script": s_duration,
  "verification_stdout": run(s_duration),
  "related_flag_ids": []
})

submission = {
  "new_tickets": tickets,
  "clean_audit_summary": None,
  "checks_performed": [
    "Recomputed every percentage in Tables 1-4 from its printed count and stated denominator (516 for Table 1 header, 494 for Tables 2-4) and checked that mutually exclusive rows sum to their denominator; Table 2 and Table 3 row groups and most Table 1 blocks round correctly, which isolated the duration-row denominator shift.",
    "Compared Abstract and Results-text percentages with Tables 1-4 for the same named quantities, including two-reviewer stages, funding reported, knowledge translation categories and target audiences, and confirmed each mismatch with a standalone calculation.",
    "Checked the literature-search flow arithmetic in the Results text (1525 citations, 874 full-text papers, listed exclusions, 516 included) and reconciled the included total with its stated breakdown.",
    "Triaged the deterministic sample-size flag and dismissed it as a false positive: the smaller number is the over-48 participants at the June 2015 consultation meeting described in the Discussion, not a reduced analytic sample of reviews.",
    "Considered apparent trend and category-labelling issues (yearly counts after 2012, clearly-reported and primary-study subcategories, grey-literature rounding) and did not file them, because the 2014 search year was incomplete (searches to 24 August 2014) and the subcategory labels make those readings definitional rather than demonstrably wrong.",
    "Ran a standalone Python calculation for each filed ticket with the paper's numbers hardcoded, and recorded its printed output in the submission."
  ]
}

OUT.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"wrote {OUT} with {len(tickets)} tickets")
for t in tickets:
    print("---", t["title"])
    print(t["verification_stdout"])
