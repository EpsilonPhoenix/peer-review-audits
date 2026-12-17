import json, subprocess, sys, pathlib
root = pathlib.Path("/tmp/apr-swarm-work/paper_9d11af763a06/data/papers/10_1093_eurheartj_ehab484_98377651f6")
lines = open(root/"parsed/paper.md", encoding="utf-8").read().splitlines()
def L(n): return lines[n-1].strip()
def span(a,b): return "\n".join(lines[a-1:b])

def run(script):
    p = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(p.stderr)
    return p.stdout

script1 = '''# Table 4 (under-50 range: low- to high-risk) vs Table 5 / Section 3.2.3.6
# (under-50 very-high threshold: >=7.5% 10-year CVD risk), transcribed from the paper.
risk_percent = 8.0
very_high_threshold_under_50 = 7.5
table5_category = "very high" if risk_percent >= very_high_threshold_under_50 else "high or lower"
table4_max_category_under_50 = "high"
print("Example under-50 risk (%):", risk_percent)
print("Category by Table 5 / Section 3.2.3.6:", table5_category)
print("Highest category allowed for under-50s by Table 4:", table4_max_category_under_50)
print("Contradiction confirmed:", table5_category == "very high" and table4_max_category_under_50 != "very high")
'''

script2 = '''# SCORE2 defined/charted age range (40-69 years; lowest chart band 40-44)
# vs risk-estimation recommendation wording ("<70 years", no lower bound),
# and the paper's own caution for ages under 40. Numbers transcribed from the paper.
defined_low_age = 40
defined_high_age = 69
lowest_chart_band = "40-44"
recommendation_wording = "<70 years (no lower age limit stated)"
adult_ages_below_definition = list(range(18, defined_low_age))
print("SCORE2 defined age range:", defined_low_age, "-", defined_high_age)
print("Lowest SCORE2 chart age band:", lowest_chart_band)
print("Recommendation wording:", recommendation_wording)
print("Adult ages covered by the wording but below the defined/charted range:", adult_ages_below_definition)
print("Number of such adult ages:", len(adult_ages_below_definition))
print("Gap confirmed:", len(adult_ages_below_definition) > 0)
'''

script3 = '''# Box 1 defines lifetime benefit as the difference in the age at which there is a
# 50% probability of an event or death (a median difference), while also calling it
# extra CVD-free life-years (an average/mean difference). Counterexample with a
# constant-hazard (exponential) event-free survival distribution, hazard lambda,
# treatment hazard ratio 0.5. This is a valid survival distribution, so if the two
# definitions differ here they are not the same quantity in general.
import math
lam = 0.02
hr = 0.5
median_gain = math.log(2) / (lam * hr) - math.log(2) / lam
mean_gain = 1 / (lam * hr) - 1 / lam
print("Median-age gain (years):", round(median_gain, 2))
print("Mean extra event-free years gained (years):", round(mean_gain, 2))
print("Ratio median gain / mean gain:", round(median_gain / mean_gain, 3))
print("Median difference equals mean extra life-years:", round(median_gain, 6) == round(mean_gain, 6))
'''

tickets = [
    {
        "violation_type": "other",
        "severity": "medium",
        "title": "Table 4 caps under-50 risk at high, but Table 5 and the text define a very-high category under 50",
        "summary": "Table 4 lists apparently healthy people under 50 as low- to high-risk, while Table 5, Section 3.2.3.6 and the risk-estimation recommendations all classify a 10-year cardiovascular risk of at least 7.5% under age 50 as very high risk, for which treatment is recommended rather than merely should be considered. A reader using Table 4 alone would place such a person in a lower category than the guideline's own thresholds require. The thresholds elsewhere are consistent, so this is a localized table inconsistency rather than a change to the main age-specific cut-offs.",
        "headline": "One table says under-50s cannot be at very high risk, while another table says they can",
        "impact_tier": "minor",
        "claim_ids": ["C2", "C3"],
        "direction": "weakens",
        "anchors": [
            {"exact_quote": span(1770,1772), "location": "Table 4, apparently healthy persons under 50 years", "source_kind": "table", "file_path": "parsed/paper.md"},
            {"exact_quote": L(4171), "location": "Section 3.2.3.6, risk estimation under 50 years", "source_kind": "text", "file_path": "parsed/paper.md"},
            {"exact_quote": L(4413), "location": "Recommendations for CVD risk estimation, very-high-risk treatment", "source_kind": "text", "file_path": "parsed/paper.md"},
        ],
        "math_or_logic_trace": "Table 4 states the under-50 range as low- to high-risk (highest category: high). Table 5 and Section 3.2.3.6 state that under-50 risk >=7.5% is very high risk. Example risk 8.0% under age 50 therefore satisfies 8.0 >= 7.5 and is very high by Table 5/text, but very high is outside the Table 4 range. The standalone script hardcodes 8.0, 7.5 and the Table 4 maximum and prints the contradiction as True.",
        "verification_script": script1,
        "verification_stdout": run(script1),
        "related_flag_ids": [],
    },
    {
        "violation_type": "other",
        "severity": "medium",
        "title": "SCORE2 recommendation is written for all ages under 70, but the guideline defines and charts it only from age 40",
        "summary": "Section 3.2.3.2 and Figure 3 define SCORE2 for ages 40 to 69, and the charts start at ages 40-44, yet the risk-estimation recommendation covers everyone under 70 with no lower age limit, and the under-50 treatment thresholds are written without a 40-year floor. The same section warns that predictions under age 40 are likely imprecise and that drug treatment is not usually considered at that age, so the recommendation as written extends a strong risk-estimation recommendation to ages outside its stated and charted range. The 40-69 and 70-and-over thresholds themselves are unchanged.",
        "headline": "The risk chart is recommended below the youngest age it was designed for",
        "impact_tier": "minor",
        "claim_ids": ["C2", "C3"],
        "direction": "weakens",
        "anchors": [
            {"exact_quote": L(1952), "location": "Section 3.2.3.2, SCORE2 definition", "source_kind": "text", "file_path": "parsed/paper.md"},
            {"exact_quote": L(4370), "location": "Recommendations for CVD risk estimation, SCORE2 recommendation", "source_kind": "text", "file_path": "parsed/paper.md"},
            {"exact_quote": L(4187), "location": "Section 3.2.3.6, caution under 40 years", "source_kind": "text", "file_path": "parsed/paper.md"},
            {"exact_quote": L(2500), "location": "Figure 3 caption, SCORE2 age range", "source_kind": "footnote", "file_path": "parsed/paper.md"},
        ],
        "math_or_logic_trace": "Defined/charted range is 40-69 years (lowest chart band 40-44). Recommendation wording is '<70 years' with no lower bound. Adult ages 18-39 inclusive (22 ages) are therefore covered by the recommendation wording but lie below both the definition and the charts. The paper itself states predictions under 40 are likely imprecise and drug treatment is not usually considered then. The standalone script hardcodes 40, 69 and the 40-44 band and enumerates the uncovered adult ages.",
        "verification_script": script2,
        "verification_stdout": run(script2),
        "related_flag_ids": [],
    },
    {
        "violation_type": "math_derivation_error",
        "severity": "low",
        "title": "Lifetime benefit is defined by the median event age but described as extra life-years gained",
        "summary": "Box 1 defines lifetime benefit as the difference between the ages at which a 50% chance of a cardiovascular event or death is reached with and without treatment. That is a difference in median event-free ages, not the expected average number of extra event-free years, which is the area between the survival curves. The same box nevertheless describes the result as extra CVD-free life-years. The direction of benefit is unchanged, but the number communicated to a patient as extra years will not generally equal the expected gain that wording suggests.",
        "headline": "A middle-of-the-road age difference is presented as expected extra years of healthy life",
        "impact_tier": "minor",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "anchors": [
            {"exact_quote": L(4209), "location": "Box 1, lifetime benefit described as extra CVD-free life-years", "source_kind": "text", "file_path": "parsed/paper.md"},
            {"exact_quote": L(4213), "location": "Box 1, lifetime benefit defined by the 50% probability age", "source_kind": "text", "file_path": "parsed/paper.md"},
            {"exact_quote": L(4214), "location": "Box 1, lifetime benefit definition continued", "source_kind": "text", "file_path": "parsed/paper.md"},
        ],
        "math_or_logic_trace": "Median gain and mean gain are different functionals of a survival distribution. Counterexample: constant hazard lam=0.02/year, treatment hazard ratio 0.5. Median gain = ln(2)/(0.02*0.5) - ln(2)/0.02 = 34.66 years. Mean gain = 1/(0.02*0.5) - 1/0.02 = 50.00 years. Ratio = 0.693. Since they differ for this valid distribution, a median-age difference cannot in general be reported as expected extra life-years. The standalone script hardcodes lam and the hazard ratio and prints both quantities.",
        "verification_script": script3,
        "verification_stdout": run(script3),
        "related_flag_ids": [],
    },
]

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": "Apart from the three localized inconsistencies ticketed above, no other substantive verifiable flaw was found in Sections 3.2.1, 3.2.3.2-3.3, Tables 4-6 and Figures 3, 5 and 6. The age-specific SCORE2/SCORE2-OP thresholds in Table 5 match Sections 3.2.3.4-3.2.3.6, the Figure 6 flow chart and the risk-estimation recommendations, and the country lists in the text match Figure 3. The single forensics sample-size flag was triaged and dismissed as a citation-number artefact (see checks_performed).",
    "checks_performed": [
        "Verified Table 5 thresholds are contiguous with no gaps or overlaps in every age column (<50: <2.5, 2.5 to <7.5, >=7.5; 50-69: <5, 5 to <10, >=10; 70 and over: <7.5, 7.5 to <15, >=15) and match Sections 3.2.3.4, 3.2.3.5 and 3.2.3.6, the Figure 6 flow chart bands and the risk-estimation recommendations.",
        "Quantified the threshold jumps at the 50th and 70th birthdays (for example 7.5 to 10 and 10 to 15) and confirmed Section 3.2.3.3 and Figure 5 explicitly acknowledge the discontinuity and ask for flexible application near cut-offs; no ticket opened for this disclosed policy choice.",
        "Cross-checked the four country risk-region lists in Section 3.2.3.2 against the Figure 3 caption (low, moderate, high and very high clusters) and the cited WHO/risk-region sources; the lists match.",
        "Recomputed in-scope relative-risk statements: diabetes about two-fold, smoking under 50 five-fold, rheumatoid arthritis about 50% higher risk matching the 1.5 multiplier, and the low-socioeconomic-status RR 1.76 with 95% CI 1.45-2.14 (geometric mean of the interval 1.76, log-symmetric); all matched. Ethnicity and rheumatoid-arthritis multipliers are worded as relative risks for use around decision thresholds, where Section 3.3 itself warns that absolute-risk effects are generally smaller than independent relative risks; no standalone impossible-risk case occurs within the charted SCORE2 range, so no ticket opened.",
        "Checked the smoking arithmetic in Section 3.2.1.3: a 50% probability of dying due to smoking with an average loss of 10 years implies about 20 years lost per smoking-caused death, internally coherent.",
        "Traced in-scope citations to bibliography titles (references 68 SCORE2, 72 SCORE2-OP, 73 WHO mortality, 74 algorithm equalization, 75-78 lifetime-risk/benefit models, 105 QRISK3, 107 integrating novel risk factors); each matched its claim. Checked figure cross-references: the charts are Figure 3 while Figure 4 is the risk-region map, and the one wrong cross-reference in Section 3.2.3.2 changes no threshold or result, so it was not ticketed.",
        "Inspected Figure 3 age bands (lowest SCORE2 band 40-44; SCORE2-OP bands extending below 70 as a bridge) and the instruction to use the nearest age, BP and non-HDL-C cell; apart from the ticketed lower-age wording, no chart-cell arithmetic contradiction could be verified from the extracted chart text.",
        "Treated the Table 4 chronic-kidney-disease parentheticals as representative examples rather than an exhaustive eGFR/albuminuria partition, and dismissed the extracted particle-size units (rendered as mm/lg) as a text-extraction glyph artefact for micrometres, not a claim in the paper; no tickets opened for either.",
        "Triaged forensics flag flg_04d32d171810 (sample drop 775,385 to 42): dismissed as an artefact, because 775,385 individuals is in the title of reference 42 (Peters et al. diabetes and stroke meta-analysis) and '42 Patients' is reference number 42 followed by the next sentence beginning 'Patients with type 2 DM' in Section 3.2.1.4 - two unrelated places in a guideline with no primary patient sample, not attrition."
    ]
}
out = root/"analysis/pkt_356563abf768_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
print("wrote", out)
for t in tickets:
    print(t["title"])
    print(t["verification_stdout"])
