import json, subprocess, sys, os, textwrap
ROOT = "/tmp/apr-swarm-work/paper_96b63133b114/data/papers/10_1186_s41239_021_00282_x_8ba61a1b97"

rows = []
for tid in ["table_6", "table_7", "table_8", "table_9", "table_10", "table_11", "table_12"]:
    d = json.load(open(os.path.join(ROOT, f"parsed/tables/{tid}.json")))
    for r in d["rows"]:
        if len(r) >= 8 and r[3].strip() != "":
            rows.append(r[:8])
assert len(rows) == 282, len(rows)

def pn(s):
    s = s.strip().replace(",", "")
    try:
        return int(s)
    except Exception:
        return None

sample_sizes = [pn(r[4]) for r in rows]
disciplines = [r[6].strip() for r in rows]

script_survey_grades = '''# Section 3.2.4.2 text and Appendix G data-collection crosstabulation (n = 282 studies).
N = 282
total_grades = 21
survey_and_grades = 14
print(f"Studies using student grades at all: {total_grades} ({total_grades/N*100:.1f}%)")
print(f"Studies using both surveys and student grades: {survey_and_grades} ({survey_and_grades/N*100:.1f}%)")
print(f"Section 3.2.4.2 reports the combined category as 21 (7.4%), overstating it by {total_grades - survey_and_grades} studies")
'''

script_interviews = '''# Section 3.2.4.2 text and Appendix G data-collection list and crosstabulation (n = 282 studies).
N = 282
semi_structured = 41
not_specified = 10
in_depth = 3
expert = 1
pairwise_overlaps_among_interview_types = [0, 0, 0, 0, 0, 0]
total_interview_studies = semi_structured + not_specified + in_depth + expert
survey_semi = 16
survey_not_specified = 6
survey_in_depth = 2
survey_expert = 0
combined_survey_interviews = survey_semi + survey_not_specified + survey_in_depth + survey_expert
print(f"Semi-structured interviews only: {semi_structured} ({semi_structured/N*100:.1f}%)")
print(f"All interview types combined (41 + 10 + 3 + 1, pairwise overlaps all zero): {total_interview_studies} ({total_interview_studies/N*100:.1f}%)")
print(f"Surveys combined with any interview type: {survey_semi} + {survey_not_specified} + {survey_in_depth} + {survey_expert} = {combined_survey_interviews} ({combined_survey_interviews/N*100:.1f}%)")
print("The text gives interviews as 14.5%, which equals the semi-structured count alone, although its combined surveys-plus-interviews figure of 24 aggregates the interview subtypes.")
'''

script_not_mentioned = '''# Appendix H analysis-methods list and crosstabulation (n = 282 studies).
N = 282
not_mentioned_total = 23
overlap_qualitative = 6
overlap_descriptive = 15
overlap_inferential = 1
descriptive_total = 227
print(f"Not explicitly mentioned/described: {not_mentioned_total} ({not_mentioned_total/N*100:.1f}%)")
print(f"Also counted under qualitative analysis: {overlap_qualitative}")
print(f"Also counted under descriptive statistics: {overlap_descriptive} ({overlap_descriptive/not_mentioned_total*100:.1f}% of the not-mentioned group)")
print(f"Also counted under inferential statistics: {overlap_inferential}")
print(f"Descriptive statistics total: {descriptive_total}; removing the 15 overlapping not-mentioned studies would leave {descriptive_total - overlap_descriptive} ({(descriptive_total - overlap_descriptive)/N*100:.1f}%), still the largest category.")
'''

# Discipline script with embedded study-list discipline strings (Appendix A, in listing order)
disc_repr = ",\n    ".join(repr(s) for s in disciplines)
script_disciplines = '''# Table 6 discipline totals versus a recount of the study-by-study list in Appendix A (n = 282).
# DISCIPLINES below are the 282 discipline entries from Appendix A, in listing order.
# Codes: H&W Health & Welfare; NSM Natural Science, Maths & Statistics; N/S not specified (Unclear);
# Edu Education; A&H Arts & Humanities; Eng Engineering; B Business; SSci Social Sciences; ICT; Ag Agriculture; Other.
N = 282
DISCIPLINES = [
    ''' + disc_repr + '''
]
from collections import Counter
counts = Counter()
for entry in DISCIPLINES:
    for token in entry.split(","):
        counts[token.strip()] += 1
print(f"Studies in list: {len(DISCIPLINES)}")
print(f"Social Sciences (SSci) in study list: {counts['SSci']} ({counts['SSci']/N*100:.1f}%) versus Table 6: 26 (9.2%)")
print(f"Other in study list: {counts['Other']} ({counts['Other']/N*100:.1f}%) versus Table 6: 2 (0.7%)")
print(f"All other Table 6 counts match the list: H&W={counts['H&W']}, NSM={counts['NSM']}, N/S={counts['N/S']}, Edu={counts['Edu']}, A&H={counts['A&H']}, Eng={counts['Eng']}, B={counts['B']}, ICT={counts['ICT']}, Ag={counts['Ag']}")
'''

size_repr = ", ".join("None" if v is None else str(v) for v in sample_sizes)
script_samples = '''# Appendix E sample-size bands versus a recount of the per-study participant numbers in Appendix A (282 studies).
# SAMPLE_SIZES below are the 282 participant numbers from Appendix A, in listing order; None means the list gives no clear number.
N = 282
SAMPLE_SIZES = [''' + size_repr + ''']
def band(n):
    if n is None:
        return "Not clear"
    if n <= 25:
        return "1-25"
    if n <= 50:
        return "26-50"
    if n <= 100:
        return "51-100"
    if n <= 200:
        return "101-200"
    if n <= 300:
        return "201-300"
    if n <= 400:
        return "301-400"
    return "More than 400"
from collections import Counter
recount = Counter(band(n) for n in SAMPLE_SIZES)
appendix_e = {"1-25": 46, "26-50": 28, "51-100": 49, "101-200": 44, "201-300": 19, "301-400": 21, "More than 400": 71, "Not clear": 4}
for label in ["1-25", "26-50", "51-100", "101-200", "201-300", "301-400", "More than 400", "Not clear"]:
    print(f"{label}: recount of Appendix A list = {recount[label]} versus Appendix E = {appendix_e[label]} (difference {recount[label] - appendix_e[label]:+d})")
print(f"Totals: recount = {sum(recount.values())}, Appendix E = {sum(appendix_e.values())}")
'''

script_setting = '''# Section 3.2.3 education-setting paragraph (corpus of 282 studies).
N = 282
general = 115
department = 61
course_specific = 75
reported_pct_discipline_or_program = 6.4
candidates = [n for n in range(N + 1) if round(n / N * 100, 1) == reported_pct_discipline_or_program]
print(f"Whole-number counts that round to 6.4%: {candidates}")
discipline_or_program = candidates[0]
accounted = general + department + course_specific + discipline_or_program
print(f"Accounted for: {general} + {department} + {course_specific} + {discipline_or_program} = {accounted} of {N} studies ({accounted/N*100:.1f}%)")
print(f"Not assigned to any named category in the paragraph: {N - accounted} studies ({(N - accounted)/N*100:.1f}%)")
print(f"Size order: general {general} > course-specific {course_specific} > department {department}, although the paragraph presents department immediately after general and before the larger course-specific group.")
'''

scripts = {
    "survey_grades": script_survey_grades,
    "interviews": script_interviews,
    "not_mentioned": script_not_mentioned,
    "disciplines": script_disciplines,
    "samples": script_samples,
    "setting": script_setting,
}

stdouts = {}
for key, code in scripts.items():
    p = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
    if p.returncode != 0:
        print(key, "FAILED", p.stderr)
        raise SystemExit(1)
    stdouts[key] = p.stdout.rstrip("\n")
    print(f"--- {key} ---")
    print(p.stdout)

paper = open(os.path.join(ROOT, "parsed/paper.md")).read()
tables_text = ""
for tid in ["table_18", "table_19", "table_20", "table_21", "table_22", "table_3_2"]:
    tables_text += json.load(open(os.path.join(ROOT, f"parsed/tables/{tid}.json")))["raw_text"] + "\n"
doc_full = json.load(open(os.path.join(ROOT, "parsed/document.json")))["full_text"]

def check_anchor(q):
    ok = (q in paper) or (q in tables_text) or (q in doc_full)
    if not ok:
        print("ANCHOR NOT FOUND:", repr(q[:200]))
    return ok

def A(exact_quote, location, source_kind):
    assert check_anchor(exact_quote), exact_quote[:120]
    return {"exact_quote": exact_quote, "location": location, "source_kind": source_kind}

survey_row = "Survey |  | 234 |  | 6 |  |  | 16 |  |  | 4 |  |  | 14 |  |  | 8 |  |  | 1 |  |  | 6 |  |  | 1 |  |  | 2 |  |  | 0 |  |  | 0 |  | "
survey_header = " | Survey |  |  | FG |  |  | SSI |  |  | D/T |  |  | Grades |  |  | AD |  |  | DB |  |  | I (U) |  |  | FN |  |  | IDI |  |  | OBS |  |  | EI |  | "

tickets = []

tickets.append({
    "violation_type": "table_arithmetic_error",
    "severity": "medium",
    "title": "Combined surveys-and-grades count in Section 3.2.4.2 uses the total for grades alone",
    "headline": "About 14 studies combined surveys with student grades, not 21",
    "impact_tier": "minor",
    "summary": "Section 3.2.4.2 describes the most common combinations of data-collection methods and gives surveys plus student grades as 7.4% (n = 21). Appendix G shows that 21 studies used student grades in total, but only 14 used both surveys and student grades; 14 of 282 is 5.0%. The combined category is still the second most common combination, but its size is overstated by 7 studies.",
    "claim_ids": ["C2"],
    "direction": "weakens",
    "anchors": [
        A("followed by surveys and student grades (7.4%, n\n= 21)", "Section 3.2.4.2 Data collection and analysis", "text"),
        A(survey_header, "Appendix G, crosstabulation of data collection methods", "table"),
        A(survey_row, "Appendix G, crosstabulation of data collection methods, Survey row", "table"),
        A("Student grades | 21", "Appendix G, data collection methods list", "table"),
    ],
    "math_or_logic_trace": "Appendix G total for student grades = 21 studies (21/282 = 7.4%). In the Appendix G crosstabulation, the Survey row entry under Grades is 14, and the Grades row entry under Survey is also 14. The combined surveys-and-grades group is therefore 14 studies, i.e. 14/282 = 5.0%, not 21 studies (7.4%). The text figure reuses the grades-alone total.",
    "verification_script": script_survey_grades,
    "verification_stdout": stdouts["survey_grades"],
    "related_flag_ids": [],
})

tickets.append({
    "violation_type": "table_arithmetic_error",
    "severity": "medium",
    "title": "Interview share in Section 3.2.4.2 counts semi-structured interviews only",
    "headline": "All interview types together cover about one in five studies, not 14.5%",
    "impact_tier": "minor",
    "summary": "Section 3.2.4.2 says studies were followed by interviews at 14.5%. That percentage matches semi-structured interviews alone (41 studies). Appendix G also lists interviews not specified (10), in-depth interviews (3) and expert interviews (1), with no overlaps between interview types in the crosstabulation, giving 55 studies (19.5%) using interviews of some kind. In the same paragraph the combined surveys-plus-interviews figure of 24 does aggregate the subtypes (16 + 6 + 2), so the headline figure is inconsistent with the paper's own combined calculation.",
    "claim_ids": ["C2"],
    "direction": "weakens",
    "anchors": [
        A("followed by interviews\n(14.5%) and students grades (7.4%)", "Section 3.2.4.2 Data collection and analysis", "text"),
        A("Semi-structured interviews | 41", "Appendix G, data collection methods list", "table"),
        A("Interviews (not specified) | 10", "Appendix G, data collection methods list", "table"),
        A("In-depth interviews | 3", "Appendix G, data collection methods list", "table"),
        A("Expert interviews | 1", "Appendix G, data collection methods list", "table"),
        A("surveys and interviews (8.5%, n = 24)", "Section 3.2.4.2 Data collection and analysis", "text"),
        A(survey_row, "Appendix G, crosstabulation of data collection methods, Survey row", "table"),
    ],
    "math_or_logic_trace": "Interview subtypes in Appendix G: 41 + 10 + 3 + 1 = 55 distinct studies (all pairwise overlaps between interview subtypes are zero in the crosstabulation), i.e. 55/282 = 19.5%. The stated 14.5% equals 41/282, the semi-structured subtype alone. Combined surveys-and-interviews in the text is 24 (8.5%); the crosstabulation Survey row gives 16 with semi-structured, 6 with unspecified and 2 with in-depth interviews, totalling 24, confirming that subtypes are aggregated for the combined figure but not for the headline interview share.",
    "verification_script": script_interviews,
    "verification_stdout": stdouts["interviews"],
    "related_flag_ids": [],
})

tickets.append({
    "violation_type": "other",
    "severity": "medium",
    "title": "Appendix H counts some studies both as not described and under named analysis methods",
    "headline": "Some studies are counted both ways for how their data were analysed",
    "impact_tier": "minor",
    "summary": "Appendix H lists 23 studies whose analysis was not explicitly mentioned or described, and the main text reports the same group as 8.2%. The Appendix H crosstabulation nevertheless also places 15 of those studies under descriptive statistics, 6 under qualitative analysis and 1 under inferential statistics, with no explanation of how a study can be in the not-described group and a named-methods group at the same time. Removing the 15 descriptive-statistics overlaps would still leave descriptive statistics as the largest analysis category, so the main ranking is unchanged.",
    "claim_ids": ["C2"],
    "direction": "weakens",
    "anchors": [
        A("8.2% did not\nexplicitly mention in their report, how they undertook their analysis.", "Section 3.2.4.2 Data collection and analysis", "text"),
        A("Not explicitly mentioned in the article | 23", "Appendix H, data analysis methods list", "table"),
        A(" | QA |  |  | DS |  |  | IS |  |  | CA |  |  | CLU |  |  | N/M |  |  | PA |  |  | MLA |  |  | AHP |  | ", "Appendix H, crosstabulation of data analysis methods, header row", "table"),
        A("N/M | 6 |  |  | 15 |  |  | 1 |  |  | 0 |  |  | 0 |  |  |  | 23 |  | 0 |  |  | 0 |  |  | 0 |  | ", "Appendix H, crosstabulation of data analysis methods, N/M row", "table"),
        A("N/M = Not explicitly described in the study", "Appendix H, crosstabulation note", "table"),
    ],
    "math_or_logic_trace": "Appendix H gives the not-mentioned group as 23 studies (23/282 = 8.2%). Its crosstabulation N/M row reads 6 under QA (qualitative analysis), 15 under DS (descriptive statistics) and 1 under IS (inferential statistics), against a diagonal total of 23. At least 15 of the 23 not-mentioned studies (65.2%) are therefore simultaneously counted as using descriptive statistics. Descriptive statistics total 227; without those 15 overlapping studies it would be 212 (75.2%), still the largest category, so this is a coding-consistency problem rather than a change to the headline ranking.",
    "verification_script": script_not_mentioned,
    "verification_stdout": stdouts["not_mentioned"],
    "related_flag_ids": [],
})

tickets.append({
    "violation_type": "code_table_mismatch",
    "severity": "low",
    "title": "Discipline totals in Table 6 do not match the study-by-study list for two small fields",
    "headline": "Two small discipline totals in Table 6 disagree with the study list",
    "impact_tier": "minor",
    "summary": "Table 6 reports Social Sciences, Journalism and Information in 26 studies and Other in 2 studies. Recounting the discipline entries for all 282 studies in the study-by-study list in Appendix A gives 25 for Social Sciences and 1 for Other (the Barrera et al. study); the other nine Table 6 discipline counts match the list exactly. The two differing fields are small and their percentages would change only slightly (Social Sciences 9.2% to 8.9%, Other 0.7% to 0.4% on the list recount), and the leading disciplines are unaffected.",
    "claim_ids": ["C4"],
    "direction": "weakens",
    "anchors": [
        A("Social Sciences, Journalism & Information | 26 | 9.2", "Table 6, researched disciplines in the corpus", "table"),
        A("Other | 2 | 0.7", "Table 6, researched disciplines in the corpus", "table"),
        A("| Barrera et al. | S & C America | Colombia | S, T, SS | 2,432 | N/S | Edu, Eng, B, SSci, ICT, Other | N/S |", "Appendix A, study-by-study list", "table"),
        A("| Händel et al. | Europe | Germany | S | 1,826 | UG, PG | A&H, NSM, H&W, Eng, B, SSci | D |", "Appendix A, study-by-study list", "table"),
        A("| Watermeyer et al. | Europe | United Kingdom | T | 1148 | - | Edu, A&H, NSM, H&W, Eng, B, ICT, Ag | N/S |", "Appendix A, study-by-study list", "table"),
    ],
    "math_or_logic_trace": "Counting discipline tokens across the 282 Appendix A entries (a study can have several disciplines) gives: Health & Welfare 77, Natural Science/Maths/Statistics 68, not specified 66, Education 45, Arts & Humanities 40, Engineering 30, Business 26, Social Sciences 25, ICT 16, Agriculture 2 and Other 1. Table 6 matches every count except Social Sciences (26 in Table 6 versus 25 in the list) and Other (2 versus 1; only Barrera et al. carries Other in the list). Percentages on a denominator of 282 would be 8.9% and 0.4% on the list recount, versus 9.2% and 0.7% in Table 6.",
    "verification_script": script_disciplines,
    "verification_stdout": stdouts["disciplines"],
    "related_flag_ids": [],
})

tickets.append({
    "violation_type": "code_table_mismatch",
    "severity": "low",
    "title": "Sample-size bands in Appendix E do not match the per-study numbers in Appendix A",
    "headline": "The sample-size band counts disagree with the study list by one study in several bands",
    "impact_tier": "minor",
    "summary": "Appendix E bands the 282 studies by number of participants, and Section 3.2.2 highlights that 25.2% (71 studies) had more than 400 participants. Banding the per-study participant numbers printed in Appendix A instead gives 72 studies with more than 400, 50 with 51-100, 43 with 101-200 and 20 with 301-400, each differing by one study from Appendix E, although both total 282 and the small-study and not-clear counts agree. The large-study share would be 25.5% on the list recount rather than 25.2%, leaving the broad sample-size picture unchanged.",
    "claim_ids": ["C3"],
    "direction": "weakens",
    "anchors": [
        A("51-100 | 49 | 17.4", "Appendix E, number of participants per study", "table"),
        A("101-200 | 44 | 15.6", "Appendix E, number of participants per study", "table"),
        A("301-400 | 21 | 7.4", "Appendix E, number of participants per study", "table"),
        A("More | 71 | 25.2", "Appendix E, number of participants per study", "table"),
        A("25.2% of the studies\ncan be considered large, with more than 400 participants", "Section 3.2.2 Sample focus", "text"),
        A("| Author | Continent | Country | Participants | # Participants | Study level | Discipline | Technology used |", "Appendix A, study-by-study list, header", "table"),
    ],
    "math_or_logic_trace": "Applying the Appendix E bands (1-25, 26-50, 51-100, 101-200, 201-300, 301-400, more than 400, not clear) to the 282 participant numbers in Appendix A gives 46, 28, 50, 43, 19, 20, 72 and 4. Appendix E reports 46, 28, 49, 44, 19, 21, 71 and 4. Four bands differ by exactly one study each (relative differences +1, -1, +1, -1 in band order from 51-100 upward), consistent with two studies falling one band apart between the list and the bands; both sources total 282 studies.",
    "verification_script": script_samples,
    "verification_stdout": stdouts["samples"],
    "related_flag_ids": [],
})

tickets.append({
    "violation_type": "other",
    "severity": "low",
    "title": "Education-setting breakdown in Section 3.2.3 accounts for only 269 of 282 studies",
    "headline": "The education-setting breakdown leaves 13 studies unaccounted for",
    "impact_tier": "minor",
    "summary": "Section 3.2.3 breaks studies down by setting as 115 not from a specific course, discipline or department, 61 within a specific department, 75 course-specific, and 6.4% within a discipline or a specific study programme (the only whole number that rounds to 6.4% of 282 is 18). Those groups sum to 269 studies (95.4%), leaving 13 studies (4.6%) with no named setting in the paragraph, and course-specific studies (75) are in fact more common than department studies (61) although the department group is presented first after the general group. The leading general/perceptions group is unaffected.",
    "claim_ids": ["C4"],
    "direction": "weakens",
    "anchors": [
        A("In 40.8% of studies (n = 115), research was conducted with participants who were not sourced\nfrom a specific course, discipline or department, but generally investigated perceptions of\nteaching and learning in Summer 2020, followed by studies within a specific department\n(21.6%, n = 61). Course-specific research accounts for 26.6% (n = 75) of the studies, and 6.4%\nof the studies were conducted within a discipline or a specific study program (5%).", "Section 3.2.3 Discipline and education setting", "text"),
    ],
    "math_or_logic_trace": "115/282 = 40.8%, 61/282 = 21.6% and 75/282 = 26.6%, matching the text. For the final group, 18/282 = 6.4% and no other whole number rounds to 6.4%, so the group contains 18 studies. Total accounted for: 115 + 61 + 75 + 18 = 269 of 282 (95.4%); 13 studies (4.6%) are not assigned to any named category in the paragraph. The size order of the named groups is general (115), course-specific (75), department (61), discipline/programme (18).",
    "verification_script": script_setting,
    "verification_stdout": stdouts["setting"],
    "related_flag_ids": [],
})

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Recomputed every percentage in Sections 3.2.2-3.2.6, Table 6, Table 8 and Appendices D, E, G and H against the corpus denominator of 282 studies; all counts convert to the stated percentages within normal one-decimal rounding except where ticketed.",
        "Summed internally additive breakdowns: approach counts 151 + 46 + 85 = 282; design counts 260 cross-sectional + 15 longitudinal + 7 (quasi-)experimental implied by 2.5% = 282; Appendix E band counts sum to 282; Table 6 percentages are correct for the counts printed in Table 6 itself.",
        "Recounted the 282 study-by-study entries in Appendix A for participant focus (solely students 192, solely teachers 36, students-plus-teachers pair 34, teachers-plus-managers 4, teachers-plus-support 2 all match Section 3.2.2), study level and disciplines, and banded Appendix A participant numbers against Appendix E (discrepancies ticketed).",
        "Checked the participant, data-collection and analysis crosstabulations in Appendices D, G and H for symmetry and against the narrative combined-method and combined-participant figures (surveys-plus-interviews 24 matches the aggregated subtypes; surveys-plus-grades and the not-mentioned analysis overlaps are ticketed).",
        "Verified Table 8 topic-focus percentages for student perceptions (171, 60.6%), impact of the shift (84, 29.8%), teacher perceptions (54, 19.1%), student equipment (38, 13.5%) and course redesign (31, 11.0%) against n/282; no arithmetic flaw found.",
        "Checked Section 3.2.4 background figures: no aims/questions/hypotheses 18.8% implies 53 studies, theoretical framework 30 studies = 10.6%, and missing data-collection date 157 studies = 55.7%, all consistent with a denominator of 282.",
        "Dismissed the two automated forensics flags for this scope: the terminology-list tail sums to 9.2% because it is only the final continuation segment with one-study rows, and the apparent 400-to-262 drop compares the more-than-400 sample-size band threshold in Section 3.2.2 with the explained English-language subset of 262 studies used for the Leximancer analysis in Section 2.7.",
        "Checked the individual participant-discipline percentages in Table 6 and the mutually exclusive unclear-discipline row in Appendix F (unclear overlaps with every named discipline are zero), so no ticket was opened for multi-discipline counting, which the text explicitly allows.",
    ],
}

out = os.path.join(ROOT, "analysis/pkt_e8e5c5de6eca_submission.json")
with open(out, "w") as f:
    json.dump(submission, f, indent=2, ensure_ascii=False)
print("wrote", out, "tickets", len(tickets))
