import json

cmd1 = """python3 - << 'PY'
# Hardcoded numbers printed in the paper: USA illustration in Discussion
# (at most 0.21 million retained-area estimate vs 2.1 million whole-country
# predecessor; retained area 0.2-2%) and totals 94 / 220 million.
usa_this = 0.21
usa_previous = 2.1
print(f"USA example: retained area 0.2-2% of country; this-study population <= {usa_this} million vs previous whole-country {usa_previous} million; ratio = {usa_this/usa_previous:.4f} (at most {(usa_this/usa_previous)*100:.1f}% of previous figure, at least {usa_previous/usa_this:.1f}x lower)")
for mean_p in [0.6, 0.7, 0.8, 0.9]:
    print(f"mean kept probability {mean_p:.1f}: unweighted/weighted = {1/mean_p:.4f} (+{(1/mean_p-1)*100:.1f}%); loose-endpoint (220M) unweighted equivalent = {220/mean_p:.2f} million; strict-endpoint (94M) equivalent = {94/mean_p:.2f} million")
print(f"gate discontinuity: 10000 groundwater users in one cell jump from counted 0 at p=0.569 to counted {10000*0.571:.0f} at p=0.571")
PY"""

cmd2 = """python3 - << 'PY'
# Hardcoded printed rounded inputs: totals 94 / 220 million, China 4.3 / 12.1 million,
# South Asia 85-90%, Asia 94%.
strict_total, strict_china = 94.0, 4.3
loose_total, loose_china = 220.0, 12.1
strict_asia = 89.5 + 100*strict_china/strict_total + 0.3
loose_asia = 85.0 + 100*loose_china/loose_total + 3.5
print(f"strict scenario: 89.5 + {100*strict_china/strict_total:.4f} + 0.3 = {strict_asia:.4f}% Asia, rounds to {round(strict_asia)}%")
print(f"loose scenario: 85.0 + {100*loose_china/loose_total:.4f} + 3.5 = {loose_asia:.4f}% Asia, rounds to {round(loose_asia)}%")
print(f"exact-endpoint minima for contrast: strict {90+100*strict_china/strict_total:.4f}%, loose {90+100*loose_china/loose_total:.4f}%")
print("Both printed rounded Asia values (94%) are attainable; treating 90% and 94% as exact scenario values was the invalidating assumption.")
PY"""

def anchor(q, loc):
    return {"exact_quote": q, "location": loc, "source_kind": "text", "file_path": "parsed/paper.md"}

r1_rationale = (
    "Defended on narrower grounds than the R1 arithmetic bounds. The R2 point goes to disclosure of a formula, "
    "but three statements in the paper itself show the formula was then mislabelled and mis-identified. "
    "First, the text calls the score model uncertainty inherent in the vote probabilities, says each tree votes "
    "yes/no for the whole cell from that cell's predictors, and says the cell population was reduced by that "
    "uncertainty; the only bridge to a within-cell contaminated share is finer-scale heterogeneity and the words "
    "'we can take', with no calibration of tree-vote share against sub-cell sampling. Disclosure of an "
    "uncalibrated bridge does not make vote share a measured aquifer fraction, and it conflicts with the plain "
    "labels 'potentially exposed' people and population in risk areas. Second, the 0.57/0.72 gates are not "
    "aquifer-share criteria at all: the paper places them where sensitivity equals specificity, or PPV equals NPV, "
    "on the full point dataset, so a classification-balancing rule for sampled points is reused as an eligibility "
    "rule for residents. Third, the USA illustration in the Discussion gives the gate's paper-internal scale: "
    "retaining 0.2-2% of national area gives at most 0.21 million versus a 2.1 million whole-country predecessor. "
    "The new script likewise shows a material weighted/unweighted gap for every mean kept probability below 1, "
    "not only at the endpoint bound. The flaw is therefore the estimand/identification mismatch, not a "
    "multiplication slip."
)

r2_rationale = (
    "Withdrawn because the R1 proof treated rounded range endpoints as exact scenario values. The invalidating "
    "evidence is the paper's own wording plus the new feasibility calculation in the VerificationCommand: the "
    "global figure is introduced as approximately 94-220 million, Asia is given only as an integer 94%, South "
    "Asia only as an 85-90% range, and China as 4.3-12.1 million, with Tables S4/S5 absent from the workspace "
    "and no sentence in the text pairing each endpoint to a threshold scenario or stating the 94% must hold "
    "exactly in both. Answering R2's rounding objection, the script constructs assignments consistent with "
    "every printed rounded value: strict scenario 89.5% South Asia + 4.5745% China + 0.3% other Asia = "
    "94.3745% Asia (rounds to 94%), and loose scenario 85.0% + 5.5% + 3.5% other Asia = 94.0% Asia; the paper's "
    "Central and Southeast Asian hazard areas make a nonzero other-Asia term in the looser scenario numerically "
    "and geographically possible, though Tables S4/S5 would be needed to know the true values. That feasible "
    "assignment removes the claimed forced contradiction, so the R1 statement that at least one percentage must "
    "be wrong is not established from the printed figures alone. This withdrawal is limited to the "
    "proven-inconsistency claim, not a claim that the regional breakdown is verified."
)

submission = {
    "challenged_responses": [
        {
            "ticket_id": "tkt_73bfdf06a0ba",
            "decision": "DEFENDED",
            "rationale": r1_rationale,
            "anchors": [
                anchor("The uncertainty of the model is inherent in the probabilities themselves, since they", "Results: Random forest modeling"),
                anchor("trees grown. That is, each tree casts a vote of 0 or 1 (‘no’ or ‘yes’ to As >10 μg/L) for each cell", "Results: Random forest modeling"),
                anchor("cell was reduced by the uncertainty of the cell’s prediction, which is justified based on the", "Results: Regions and populations at risk"),
                anchor("much finer scale than that of the 1-km2 resolution of the arsenic hazard map. Since the arsenic", "Results: Regions and populations at risk"),
                anchor("prediction for a cell represents the average outcome for that cell, we can take the modeled", "Results: Regions and populations at risk"),
                anchor("Probability threshold values of 0.57 from the sensitivity-specificity comparison and 0.72 from", "Results: Regions and populations at risk"),
                anchor("the PPV-NPV comparison were found using the full dataset (combined training and test", "Results: Regions and populations at risk"),
                anchor(">10 μg/L using probability cutoffs of (a) 0.57, at which sensitivity and specificity are equal", "Figure 4 caption"),
                anchor("criterion left only 0.2-2% of the area of the country over which to sum the potentially affected", "Discussion"),
                anchor("population (≤0.21 million, this study). In a previous arsenic risk assessment of the USA(31), the", "Discussion"),
                anchor("entire country was used to estimate affected population (2.1 million), that is, not only the", "Discussion"),
            ],
            "verification_command": {
                "command": cmd1,
                "working_subdir": "analysis",
                "expected_exit_code": 0,
                "observed_summary": "USA ratio 0.2100/2.1000 = 0.1000 (at most 10.0%, at least 10.0x lower); mean-kept-probability uplifts +66.7% at 0.6, +42.9% at 0.7, +25.0% at 0.8, +11.1% at 0.9 (loose equivalents 366.67, 314.29, 275.00, 244.44 million); gate jump 0 to 5710 counted for 10000 users moving p=0.569 to 0.571.",
            },
        },
        {
            "ticket_id": "tkt_2c309225fa66",
            "decision": "WITHDRAWN",
            "rationale": r2_rationale,
            "anchors": [
                anchor("The resulting global arsenic risk assessment indicates that approximately 94-220 million", "Results: Regions and populations at risk"),
                anchor("concentrations in groundwater, the vast majority being in Asia (94%). Since groundwater is", "Abstract"),
                anchor("people around the world (of which 85-90% are in South Asia) are potentially exposed to high", "Results: Regions and populations at risk"),
                anchor("affected in the country(21), whereas our estimate is considerably lower at 4.3-12.1 million.", "Discussion"),
                anchor("with most being located in Central, South and Southeast Asia, parts of Africa and North and", "Results: Regions and populations at risk"),
                anchor("Of these, the Central Asian hazard areas are better constrained as evidenced by higher", "Results: Regions and populations at risk"),
            ],
            "verification_command": {
                "command": cmd2,
                "working_subdir": "analysis",
                "expected_exit_code": 0,
                "observed_summary": "Strict feasible assignment 89.5 + 4.5745 + 0.3 = 94.3745% Asia rounds to 94%; loose feasible assignment 85.0 + 5.5000 + 3.5 = 94.0000% Asia rounds to 94%; exact-endpoint minima for contrast are 94.5745% and 95.5000%.",
            },
        },
    ],
    "meta_ticket_decisions": [],
}

out = "/tmp/apr-swarm-work/paper_51922e734367/data/papers/10_1126_science_aba1510_be5d0a48bc/analysis/pkt_9599705be351_submission.json"
with open(out, "w", encoding="utf-8") as f:
    json.dump(submission, f, ensure_ascii=False, indent=2)
print("wrote", out)
