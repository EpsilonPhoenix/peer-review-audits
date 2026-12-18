import json, pathlib
root = pathlib.Path('/tmp/apr-swarm-work/paper_1db316287e0c/data/papers/10_1136_bmj_2023_077310_c6eeefb54c')
text = (root/'parsed/paper.md').read_text(encoding='utf-8')

def slice_anchor(start, end):
    i = text.find(start)
    assert i!=-1, f"start not found: {start!r}"
    assert text.find(start, i+1)==-1, f"start not unique: {start!r}"
    j = text.find(end, i)
    assert j!=-1, f"end not found after start: {end!r} for {start!r}"
    return text[i:j+len(end)]

def anchor(start,end,location):
    return {"exact_quote": slice_anchor(start,end), "location": location, "source_kind": "text"}

# --- GRADE anchors ---
a_grade_abstract = anchor("22 pooled analyses were rated as low quality",
                          "four rated as moderate quality.",
                          "Abstract, Results")
a_grade_discussion = anchor("approximately 29% of the pooled analyses remained unchanged",
                            "upgraded to a",
                            "Discussion, Principal findings")
# extend discussion anchor to include moderate rating phrase: redo slice longer
a_grade_discussion = anchor("Using GRADE assessments, which initially assign observational epidemiological studies as",
                            "owing to a dose-response gradient (fig 4).",
                            "Discussion, Principal findings")

# --- Heterogeneity anchors ---
a_het_results = anchor("We found evidence of moderate (I2=50-74.9%) to high (I2",
                       "of the 45 discrete pooled analyses, respectively (supplementary table G).",
                       "Results, Results of syntheses")
a_het_discussion = anchor("As previously noted, moderate to high levels of heterogeneity were observed across 45% of pooled analyses.",
                          "As previously noted, moderate to high levels of heterogeneity were observed across 45% of pooled analyses.",
                          "Discussion, Principal findings")

# --- Summed N anchors ---
a_sum_results = anchor("The sum total number of participants included across the pooled analyses was",
                       "Supplementary table F details",
                       "Results, Study characteristics")
# trim trailing phrase: slice above includes start of next sentence; shorten by direct slice to number end
# Find a cleaner version: use start to the closing paren of range, but range garbled with refs; keep up to "was" + number via custom:
i = text.find("The sum total number of participants included across the pooled analyses was")
j = text.find(").", i)
a_sum_results = {"exact_quote": text[i:j+1], "location": "Results, Study characteristics", "source_kind": "text"}

a_sum_discussion = anchor("encompassing a total population of",
                          "participants and spanning seven health parameters",
                          "Discussion, Principal findings")
a_pair_cvd = anchor("Pooled analyses from six cohorts showed direct associations between greater ultra-processed food exposure and higher risks of incident cardiovascular disease events",
                    "non-dose-response risk ratio 1.35, 1.18 to 1.54; class III; very low),43",
                    "Results, Cardiovascular health")
a_pair_t2d = anchor("The combined analysis of seven cohorts showed direct associations between greater exposure to ultra-processed foods and higher risk of incident type 2 diabetes",
                    "non-dose-response odds ratio 1.40, 1.23 to 1.59; class II; very low).47",
                    "Results, Metabolic health")

# --- Cross-sectional anchors ---
a_xs_anxiety = anchor("Examining data from two to four cross sectional designs, we found evidence supporting direct associations",
                      "as well as anxiety outcomes (odds ratio 1.48, 1.37 to 1.59; class I; low).50",
                      "Results, Mental health")
a_xs_combined = anchor("We observed similar associations in separate assessments of prevalent combined common mental disorder outcomes across six cross sectional designs",
                       "(odds ratio 1.53, 1.43 to 1.63; class I; low)50",
                       "Results, Mental health")
a_classI_abstract = anchor("convincing evidence (class I) supported direct associations between greater ultra-processed food exposure and higher risks of incident cardiovascular disease related mortality",
                           "and combined common mental disorder outcomes (odds ratio 1.53, 1.43 to 1.63; low).",
                           "Abstract, Results")

for name,a in [("grade_abstract",a_grade_abstract),("grade_disc",a_grade_discussion),("het_res",a_het_results),("het_disc",a_het_discussion),("sum_res",a_sum_results),("sum_disc",a_sum_discussion),("pair_cvd",a_pair_cvd),("pair_t2d",a_pair_t2d),("xs_anx",a_xs_anxiety),("xs_comb",a_xs_combined),("classI_abs",a_classI_abstract)]:
    print(name, repr(a["exact_quote"][:220]))
    assert a["exact_quote"] in text

grade_script = """# GRADE counts reported in the Abstract, Results: 22 low, 19 very low, 4 moderate, 45 total.
# Discussion definition: observational studies start at low, so 'remained unchanged' means still low.
low = 22
very_low = 19
moderate = 4
total = 45
assert low + very_low + moderate == total
pct_low = 100 * low / total
print(f"GRADE low: {low}/{total} = {pct_low:.1f}%")
print("Discussion claim: approximately 29% remained unchanged")
print(f"Discrepancy: {pct_low:.1f}% - 29% = {pct_low - 29:.1f} percentage points")
"""

het_script = """# Counts reported in Results, Results of syntheses: 13 moderate and 8 high heterogeneity, of 45 analyses.
moderate = 13
high = 8
total = 45
combined = moderate + high
pct = 100 * combined / total
print(f"Moderate plus high heterogeneity: {moderate} + {high} = {combined} of {total}")
print(f"Combined share = {pct:.1f}%")
print("Discussion claim: 45%")
print(f"Discrepancy: {pct:.1f}% - 45% = {pct - 45:.1f} percentage points")
"""

sum_script = """# The same cohorts contribute to both the dose-response and non-dose-response analysis of an outcome.
# Cardiovascular disease events: six cohorts for both analyses (Results, Cardiovascular health).
# Type 2 diabetes: seven cohorts for both analyses (Results, Metabolic health).
# The headline figure is a sum across 45 pooled analyses, so those participants are counted twice in the sum.
pairs = [
    ("cardiovascular disease events", 6, 6),
    ("type 2 diabetes", 7, 7),
]
summed_n = 9888373
total_analyses = 45
for name, k_dose, k_non in pairs:
    print(f"{name}: {k_dose} cohorts in dose-response and {k_non} cohorts in non-dose-response (same cohorts counted in both)")
print(f"Summed participant figure across {total_analyses} pooled analyses: {summed_n}")
print("A sum across overlapping analyses is larger than the number of distinct participants")
"""

xs_script = """# Class I (convincing) analyses and their designs, as stated in Results by outcome.
class_I = [
    ("cardiovascular disease related mortality, non-dose-response", "cohorts"),
    ("type 2 diabetes, dose-response", "cohorts"),
    ("prevalent anxiety", "cross-sectional only"),
    ("prevalent combined common mental disorder", "cross-sectional only"),
]
cross_sectional = [name for name, design in class_I if design == "cross-sectional only"]
print(f"Class I analyses: {len(class_I)}")
print(f"Class I analyses based only on cross-sectional designs: {len(cross_sectional)} of {len(class_I)}")
for name, design in class_I:
    print(f"- {name}: {design}")
"""

tickets = [
  {
    "violation_type": "math_derivation_error",
    "severity": "medium",
    "title": "Discussion understates share of analyses remaining at low GRADE quality",
    "headline": "Discussion understates how many analyses stayed at low evidence quality",
    "impact_tier": "major",
    "claim_ids": ["C4"],
    "direction": "weakens",
    "anchors": [a_grade_discussion, a_grade_abstract],
    "summary": "In the Discussion the authors say about 29% of analyses remained unchanged after quality rating, meaning they stayed at the starting low rating for observational evidence. The Abstract and the outcome-by-outcome Results give the actual counts: 22 of 45 analyses were low quality, 19 very low and 4 moderate. Twenty-two out of 45 is 49%, not about 29%, so the Discussion summary misstates the quality distribution by about 20 percentage points even though the correct counts appear elsewhere in the paper.",
    "math_or_logic_trace": "GRADE counts in the Abstract are 22 low + 19 very low + 4 moderate = 45 analyses, matching the total. The Discussion states observational studies initially assign low quality and that approximately 29% remained unchanged, i.e. remained low, while a further 9% (4/45 = 8.9%) were upgraded to moderate. The unchanged share implied by the counts is therefore 22/45 = 48.9%, not approximately 29%. The 29% figure would correspond to about 13 of 45 analyses. Independent enumeration of the GRADE label attached to each of the 45 analyses in the Mortality, Cancer, Mental health, Respiratory, Cardiovascular, Gastrointestinal and Metabolic health Results sections also gives 22 low, 19 very low and 4 moderate.",
    "verification_script": grade_script,
    "related_flag_ids": []
  },
  {
    "violation_type": "math_derivation_error",
    "severity": "low",
    "title": "Discussion understates combined moderate-to-high heterogeneity share",
    "headline": "Discussion understates share of analyses with moderate or high inconsistency",
    "impact_tier": "minor",
    "claim_ids": ["C5"],
    "direction": "weakens",
    "anchors": [a_het_discussion, a_het_results],
    "summary": "The Results report moderate heterogeneity in 13 analyses and high heterogeneity in 8 analyses out of 45. Added together that is 21 of 45 analyses, or about 47%. The Discussion instead summarises this as heterogeneity across 45% of analyses, which would be about 20 analyses and does not match the counts given in the Results.",
    "math_or_logic_trace": "Results, Results of syntheses: moderate heterogeneity 13 (29%) and high heterogeneity 8 (18%) of 45 discrete pooled analyses. Combined count = 13 + 8 = 21. Combined share = 21/45 = 46.7%, which rounds to 47%, not 45%. The individual percentages 29% and 18% are themselves correct (13/45 = 28.9% and 8/45 = 17.8%), so the error is only in the combined Discussion summary.",
    "verification_script": het_script,
    "related_flag_ids": []
  },
  {
    "violation_type": "other",
    "severity": "medium",
    "title": "Headline participant total sums overlapping analyses and is presented as a total population",
    "headline": "Headline participant total counts many people more than once",
    "impact_tier": "minor",
    "claim_ids": ["C1"],
    "direction": "weakens",
    "anchors": [a_sum_discussion, a_sum_results, a_pair_cvd, a_pair_t2d],
    "summary": "The paper presents 9,888,373 as the total population encompassed by the review. In the Results this figure is correctly described as a sum across the 45 pooled analyses, and those analyses overlap: for example the same six cohorts contribute to both the dose-response and non-dose-response cardiovascular disease events analyses, and the same seven cohorts contribute to both type 2 diabetes analyses. Adding participant numbers across overlapping analyses counts the same people repeatedly, so 9,888,373 is not the number of distinct participants in the review and overstates the size of the underlying population.",
    "math_or_logic_trace": "Results, Study characteristics describes 9,888,373 as the sum total across pooled analyses. Discussion, Principal findings re-presents the same figure as encompassing a total population of 9,888,373 participants. Overlap is documented within the paper: cardiovascular disease events dose-response and non-dose-response estimates both come from the same six cohorts, and type 2 diabetes dose-response and non-dose-response estimates both come from the same seven cohorts. A sum that adds both analyses therefore counts those participants at least twice; the same issue applies to other paired dose-response/non-dose-response outcomes and to overlapping combined and component outcomes (for example cardiovascular disease events, morbidity and mortality). Hence the summed figure cannot be interpreted as a count of distinct participants.",
    "verification_script": sum_script,
    "related_flag_ids": []
  },
  {
    "violation_type": "identification_flaw",
    "severity": "high",
    "title": "Two convincing mental-health ratings rest only on cross-sectional prevalence data",
    "headline": "Strongest mental-health ratings come only from one-time surveys",
    "impact_tier": "major",
    "claim_ids": ["C2"],
    "direction": "weakens",
    "anchors": [a_xs_anxiety, a_xs_combined, a_classI_abstract],
    "summary": "Two of the four analyses rated as convincing, the highest credibility grade, are for prevalent anxiety and prevalent combined common mental disorder outcomes. Both are based exclusively on cross-sectional studies: anxiety on two to four cross-sectional designs and combined common mental disorder on six cross-sectional designs. In cross-sectional data exposure and outcome are measured at the same time, so the timing of ultra-processed food intake relative to symptoms is unknown and reverse causation cannot be ruled out. Presenting these prevalence associations alongside cohort-based mortality and diabetes findings as convincing evidence, and carrying common mental disorder outcomes into the conclusions as among the strongest evidence, overstates what this design can support.",
    "math_or_logic_trace": "The four class I analyses are: cardiovascular disease related mortality (non-dose-response, cohorts), type 2 diabetes dose-response (cohorts), prevalent anxiety (cross-sectional only, in the two-to-four cross-sectional group in Mental health), and prevalent combined common mental disorder (explicitly across six cross-sectional designs). That is 2 of 4 class I analyses with no prospective or incident-outcome data. Cross-sectional prevalence odds ratios therefore cannot establish that exposure preceded the outcome, unlike the cohort analyses grouped with them under the same convincing label.",
    "verification_script": xs_script,
    "related_flag_ids": []
  }
]

submission = {
  "new_tickets": tickets,
  "checks_performed": [
    "Triaged the single sample-size flag and dismissed it as a parser artefact: the 207,291 figure appears in the title of a cited mortality meta-analysis in the reference list, and 373 is the final three digits of the 9,888,373 summed participant figure in the Discussion, not a within-analysis attrition drop; the paper reports no separate 373-participant analysis.",
    "Recomputed every percentage from its underlying counts: 32/45=71.1%, 11/32=34.4%, 13/45=28.9%, 8/45=17.8%, 7/28=25.0%, 9/28=32.1%, 5/28=17.9%, 28/45=62.2%, 39/45=86.7% for combined dietary assessment tools (all correctly rounded in the Results), and 42/45=93.3% with point estimates above 1 and 10/42=23.8% with confidence intervals including the null (matching the 93% and 24% Discussion statements under a denominator of the 42 analyses above 1).",
    "Enumerated all 45 pooled analyses from the Mortality through Metabolic health Results sections and verified the credibility counts (4 class I, 7 class II, 13 class III, 8 class IV, 13 class V), the GRADE counts (22 low, 19 very low, 4 moderate, 0 high), the dose-response count (13) and non-dose-response count (32), and the study-design counts (18 prospective cohort, 15 mixed, 12 cross-sectional, summing to 45).",
    "Recomputed two-sided p-values implied by each reported effect estimate and 95% confidence interval and checked them against the credibility classes: exactly 11 analyses have p<1e-6 on the rounded intervals, and they are exactly the 4 class I plus 7 class II analyses; the 13 class V analyses are exactly the 13 whose confidence intervals include 1, and all 32 class I-IV analyses exclude 1. No class I or II analysis fails the p<1e-6 check and no class III-IV analysis meets it.",
    "Checked effect-estimate centring (estimate versus geometric mean of interval limits) for all 45 analyses; no material mismatch beyond two-decimal rounding was found.",
    "Compared every Discussion percentage in the Principal findings paragraph against the Results counts; this identified the GRADE unchanged-share and combined heterogeneity-share discrepancies reported as tickets, while the class I (9%), class II (16%), class III (29%), class IV (18%) and class V (29%) shares all recompute correctly.",
    "Checked internal consistency of the bias-test denominators: prediction intervals, excess significance and small-study effects are reported for the 28 analyses with at least three original studies, and the stated counts 7/28, 9/28 and 5/28 each recompute correctly; the named outcome lists for these tests and for largest-study significance are described with inclusive wording and do not by themselves prove a miscount, so no ticket was opened on those lists.",
    "Verified that no tables or replication files were present locally to re-run the metaumbrella re-analysis, so pooled estimates could only be audited from the reported estimates, intervals and counts in the text; supplementary tables referenced by the paper were not available in the workspace."
  ]
}

out = root/'analysis/pkt_dbc6a7bb6207_submission.json'
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False)+"\n", encoding='utf-8')
print("wrote", out)
