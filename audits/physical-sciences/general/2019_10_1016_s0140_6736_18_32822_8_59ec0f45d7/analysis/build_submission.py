import json

paper = open("parsed/paper.md").read()

def anchor(quote, location, kind="text"):
    assert quote in paper, quote[:80]
    return {"exact_quote": quote, "location": location, "source_kind": kind, "file_path": "parsed/paper.md"}

def script(name):
    code = open(f"analysis/{name}").read()
    assert "open(" not in code
    return code

s1 = script("check_obesity_2billion.py")
o1 = "\n".join([
    "Implied 2015 world population (billion): 7.407",
    "Share implied by 2 billion with obesity: 27.0%",
    "Highest subgroup obesity prevalence in paper: 14.9%",
    "Maximum possible people with obesity at that rate (billion): 1.104",
    "Claimed minus maximum possible (billion): 0.896",
])
s2 = script("check_cost_3p5trillion.py")
o2 = "\n".join([
    "Implied Africa+Asia GDP from $3.5T = 11% of GDP (trillion dollars): 31.82",
    "Subset cost alone, Africa+Asia undernutrition (trillion dollars): 3.50",
    "Paper's separate obesity-cost estimate (trillion dollars): 2.00",
    "Lower bound for combined global categories (trillion dollars): 5.50",
    "Stated global total, 'up to' (trillion dollars): 3.50",
    "Lower bound minus stated global total (trillion dollars): 2.00",
])
s3 = script("check_carbon_gdp_direction.py")
o3 = "\n".join([
    "Regions (n): 21",
    "Pearson correlation, carbon footprint vs GDP per capita: 0.807",
    "Spearman rank correlation, carbon footprint vs GDP per capita: 0.843",
    "Lowest carbon footprint: East Africa (1.5 tonnes, GDP per capita 2044)",
    "Highest carbon footprint: High-income English-speaking countries (18.5 tonnes, GDP per capita 48617)",
])

tickets = [
    {
        "violation_type": "impossible_statistic",
        "severity": "high",
        "title": "Executive summary mislabels the excess-bodyweight total as obesity alone",
        "headline": "The 2-billion figure counts people with excess weight, not obesity alone",
        "impact_tier": "major",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "summary": (
            "The executive summary states that obesity alone affected 2 billion people in 2015. "
            "Elsewhere the paper gives the identical 2-billion figure for excess bodyweight overall, "
            "and describes it as people who are overweight or have obesity. The subgroup obesity rates "
            "the paper itself reports (at most 14.9%, for adult women) also cannot produce 2 billion cases: "
            "that headline count implies about 27% of the 2015 world population had obesity. "
            "The scale of obesity alone is therefore substantially overstated in the summary, although the "
            "paper's wider syndemic argument does not depend on this single number."
        ),
        "anchors": [
            anchor(
                "In 2015, obesity\nwas estimated to affect 2 billion people worldwide.",
                "Executive summary, Changing trends in obesity, undernutrition, and climate change",
            ),
            anchor(
                "excess bodyweight was estimated to affect 2 billion people\nworldwide",
                "Body text, 'Obesity, undernutrition, and climate change cluster in time and place' section",
            ),
            anchor(
                "2 billion people are overweight or have obesity",
                "Body text on food systems driving the obesity pandemic",
            ),
            anchor(
                "increasing to 14∙9% in women\nand 10∙8% in men",
                "Body text, 'Obesity, undernutrition, and climate change cluster in time and place' section",
            ),
            anchor(
                "By 2015, urban\npopulations had grown to an estimated 54% (4 billion)",
                "Body text, urban and rural environments subsection",
            ),
        ],
        "math_or_logic_trace": (
            "Same-estimate relabelling: the 2-billion, 2015 figure is called 'obesity' in the executive summary "
            "but 'excess bodyweight' in the body (same estimate, reference 34), and as 'overweight or have obesity' "
            "in the food-systems discussion, so at most one label can be correct and the body's own labels show it "
            "covers overweight as well as obesity. Bounding check: the paper states 54% of the 2015 world population "
            "was 4 billion urban residents, implying 4 / 0.54 = 7.407 billion people worldwide; 2 billion is 27.0% of "
            "that total. The highest obesity prevalence the paper lists for any subgroup is 14.9% (adult women; girls "
            "5.6%, boys 7.8%, men 10.8%), so even assigning that highest rate to the entire world population gives at "
            "most 7.407 x 0.149 = 1.104 billion people with obesity, 0.896 billion short of the claimed 2 billion. "
            "The bound corroborates the textual contradiction: 2 billion cannot be the obesity-alone count on the "
            "paper's own numbers."
        ),
        "verification_script": s1,
        "verification_stdout": o1,
        "related_flag_ids": [],
    },
    {
        "violation_type": "math_derivation_error",
        "severity": "medium",
        "title": "Same $3.5 trillion annual figure assigned to a regional subset and to a global superset",
        "headline": "The same $3.5 trillion is labelled as both a part and the whole",
        "impact_tier": "major",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "summary": (
            "In the executive summary, undernutrition losses in Africa and Asia alone are put at about $3.5 trillion "
            "a year. In the body, $3.5 trillion a year (at most) is the cost to the whole global economy of "
            "undernutrition plus micronutrient deficiencies plus overweight. A part cannot equal the whole when the "
            "remaining parts are positive, and the paper itself puts obesity costs alone at about $2 trillion a year. "
            "At least one of the two $3.5 trillion labels must therefore be wrong as presented, which distorts the "
            "economic-burden scale quoted for undernutrition."
        ),
        "anchors": [
            anchor(
                "Economic losses attributable to undernutrition are\nequivalent to 11% of the GDP in Africa and Asia, or\napproximately $3∙5 trillion annually.",
                "Executive summary, The economic burden of The Global Syndemic",
            ),
            anchor(
                "costs to the global economy from undernutrition,\nmicronutrient deficiencies, and overweight are up to\n$3∙5 trillion annually",
                "Body text following the stunting and wasting figures from the 2018 Global Nutrition Report",
            ),
            anchor(
                "estimated costs of obesity are about US$2 trillion\nannually",
                "Body text, 'Obesity, undernutrition, and climate change cluster in time and place' section",
            ),
        ],
        "math_or_logic_trace": (
            "Let A = annual undernutrition losses in Africa and Asia = $3.5 trillion (executive summary; this also "
            "implies Africa+Asia GDP of 3.5 / 0.11 = $31.82 trillion). Let B = global annual costs of undernutrition "
            "plus micronutrient deficiencies plus overweight, stated as 'up to $3.5 trillion'. A is a subset of B, so "
            "B >= A = 3.5, with equality only if undernutrition everywhere else and all micronutrient-deficiency costs "
            "were zero. B also includes overweight, for which the paper separately estimates obesity alone at about "
            "$2 trillion a year. Setting those other positive components to zero anyway gives the lower bound "
            "B >= 3.5 + 2.0 = $5.5 trillion, which exceeds the stated 'up to $3.5 trillion' by $2.0 trillion. The two "
            "statements are presented as comparable annual costs with no reconciliation, so the same $3.5 trillion "
            "figure is mis-scoped in at least one place."
        ),
        "verification_script": s2,
        "verification_stdout": o2,
        "related_flag_ids": [],
    },
    {
        "violation_type": "math_derivation_error",
        "severity": "low",
        "title": "Text says carbon footprint falls as GDP rises, but Figure 3 data show the opposite",
        "headline": "Richer regions emit more per person in the paper's own data, not less",
        "impact_tier": "minor",
        "claim_ids": ["C1"],
        "direction": "weakens",
        "summary": (
            "Discussing the regional indicators in Figure 3, the paper states that carbon footprint and GDP are "
            "inversely related. Recomputing from the Figure 3 values for the 21 regions shows the opposite: regions "
            "with higher GDP per capita have higher carbon footprints per person (correlation about +0.81). The "
            "poorest regions emit the least per person and the richest emit the most. The next clause of the sentence "
            "(no region is best on both measures) does describe a real trade-off between low emissions and high GDP, "
            "so this is a localized direction error in wording rather than a finding the conclusions rest on."
        ),
        "anchors": [
            anchor(
                "carbon footprint and GDP are inversely\nrelated to each other, and no country or region is in the\nbest tertile for both indices",
                "Ecological health and wellbeing section discussing Figure 3",
            ),
            anchor(
                "Figure 3: Key Global Outcome indicators by region",
                "Figure 3 caption",
                kind="table",
            ),
        ],
        "math_or_logic_trace": (
            "Using the 21 regional pairs of carbon footprint (tonnes per capita per year) and GDP per capita "
            "(constant 2011 international dollars) printed in Figure 3, the Pearson correlation is +0.807 and the "
            "Spearman rank correlation is +0.843: a strong positive relationship, not an inverse one. Illustrative "
            "extremes: East Africa has the lowest footprint (1.5 tonnes) and a GDP per capita of 2044, while "
            "high-income English-speaking countries have the highest footprint (18.5 tonnes) and the highest GDP "
            "per capita (48617). The stated direction therefore contradicts the values in the very figure cited "
            "for the sentence; what is inverse is desirability (low emissions are favourable, high GDP is "
            "favourable), not the two quantities themselves."
        ),
        "verification_script": s3,
        "verification_stdout": o3,
        "related_flag_ids": [],
    },
]

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Triaged both automated table-sum flags on the regional indicators data: recomputed the column sums (451% for female obesity prevalence and 334% for underweight prevalence across 21 regions) and confirmed each entry is a within-region prevalence, not a share of a whole, so the columns are not expected to sum to 100% — both flags are false positives and no ticket was opened for them.",
        "Cross-checked every repeated headline number in the executive summary against the body (2 billion people, $3.5 trillion, $2 trillion obesity costs at 2.8% of world GDP, $70 billion investment and $850 billion return, more than $5 trillion subsidies versus $5.3 trillion fossil-fuel subsidies plus nearly $0.5 trillion agricultural subsidies) — the subsidy figures are mutually compatible, while the 2-billion and $3.5-trillion figures carry contradictory labels/scopes (tickets 1 and 2).",
        "Recomputed the correlation between carbon footprint per capita and GDP per capita across the 21 Figure 3 regions (Pearson +0.807, Spearman +0.843) to test the stated direction of the relationship (ticket 3).",
        "Verified internal percentage arithmetic elsewhere in the text: 83 of 141 countries is 58.9%, reported as 59%; the urban-population figures (43% = 2.3 billion in 1990, 54% = 4 billion in 2015) imply world populations of 5.35 and 7.41 billion, consistent with the stated shares; 370 million people is about 5% of 7.4 billion.",
        "Checked the scores in the nutrition and physical-activity recommendation tables against the printed key (1 = no effect to 5 = substantial effect): all scores lie within 1-5, so values of 4 are valid and no out-of-range scoring was found.",
        "Counted the nine broad recommendations listed in the executive summary and confirmed the count of nine matches the text.",
        "Checked internal consistency of the emissions shares (agriculture directly 15-23%, livestock alone 12-19% as a subset, food system up to 29% including land conversion and waste) — nested scopes with no contradiction found.",
        "Confirmed the 'no country has reversed its obesity epidemic' statements are qualified in the body (plateau or slight decline in childhood obesity in some high-income countries, but no population-wide decrease), so the summary and body are consistent on that point.",
        "Searched the paper for inferential test statistics, p-values and confidence intervals suitable for statcheck or GRIM-style checks and found none: this is a narrative Commission synthesis citing external estimates, with no replication code or dataset supplied, so those deterministic checks are not applicable and no ticket was invented for the absence of a primary analysis.",
    ],
}

out = "/tmp/apr-swarm-work/paper_95c4307963f0/data/papers/10_1016_s0140_6736_18_32822_8_59ec0f45d7/analysis/pkt_64cdbce4e3f1_submission.json"
with open(out, "w") as f:
    json.dump(submission, f, indent=2, ensure_ascii=False)
print("wrote", out)
