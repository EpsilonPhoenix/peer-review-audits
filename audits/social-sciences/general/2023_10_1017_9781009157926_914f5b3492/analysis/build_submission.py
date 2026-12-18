import json, subprocess, sys, pathlib, re
root = pathlib.Path("/tmp/apr-swarm-work/paper_fd9319044887/data/papers/10_1017_9781009157926_914f5b3492")
paper = (root/"parsed/paper.md").read_text(encoding="utf-8")
def norm(s): return re.sub(r"\s+", " ", s).strip()
paper_n = norm(paper)
def anchor(quote, location):
    assert norm(quote) in paper_n, f"quote not found: {quote!r}"
    return {"exact_quote": quote, "location": location, "source_kind": "text"}

script_food = '''# Numbers hardcoded from Chapter 5, Section 5.3.1 and the Executive Summary.
# Section 5.3.1 pairs each percentage with a Gt amount. Dividing Gt by the
# percentage recovers the 2050 baseline denominator implied by the chapter.
# The textual baseline-source mismatch (Executive Summary vs Figure 5.7 caption)
# is documented in the ticket trace; this script quantifies the food denominator.
sectors = {
    "industry": (28.7, 4.4),
    "food": (44.2, 8.0),
    "land_transport": (66.75, 4.6),
    "buildings": (66.0, 6.8),
}
for name, (pct, gt) in sectors.items():
    implied_baseline = gt / (pct / 100.0)
    print(f"{name}_implied_baseline_Gt={implied_baseline:.2f}")
print(f"food_share_of_implied_baseline_pct={8.0 / (8.0 / 0.442) * 100:.1f}")
'''

script_majority = '''# Numbers hardcoded from Chapter 5, Section 5.3.1.
# A majority means more than 50%. Section 5.3.1 prints sector cuts of
# 28.7% for industry and 44.2% for food in the sentence that claims a
# majority of emissions can be reduced in all sectors.
sectors = {
    "industry": (28.7, 4.4),
    "food": (44.2, 8.0),
    "land_transport": (66.75, 4.6),
    "buildings": (66.0, 6.8),
}
for name, (pct, gt) in sectors.items():
    print(f"{name}_pct={pct} below_or_equal_50={pct <= 50}")
total_gt = sum(gt for _, gt in sectors.values())
total_baseline = sum(gt / (pct / 100.0) for pct, gt in sectors.values())
print(f"combined_four_sector_pct={100.0 * total_gt / total_baseline:.2f}")
print(f"combined_four_sector_is_majority={100.0 * total_gt / total_baseline > 50}")
'''

script_cascade = '''# Numbers hardcoded from Chapter 5, Section 5.3.2 and Figure 5.9.
# Whole-chain losses are printed as 83% (water), 86% (energy) and 87% (steel).
# The steel purchased-products remainder is printed as 47%.
losses_pct = {"water": 83, "energy": 86, "steel": 87}
remaining = {name: 100 - loss for name, loss in losses_pct.items()}
print(f"remaining_pct={remaining}")
print(f"remaining_range_pct={min(remaining.values())}-{max(remaining.values())}")
steel_loss_correct_pct = 100 - 47
print(f"steel_loss_from_47pct_remaining_pct={steel_loss_correct_pct}")
print(f"steel_loss_claimed_pct=57 difference={57 - steel_loss_correct_pct}")
'''

def run_script(code):
    p = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=True)
    return p.stdout.strip()

tickets = []

tickets.append({
    "violation_type": "citation_misrepresentation",
    "severity": "medium",
    "title": "Executive Summary puts the food potential on the stated-policy baseline, but Figure 5.7 uses a literature baseline for food",
    "headline": "Food is presented as using the same future baseline as buildings and transport, but its figure uses a different one",
    "impact_tier": "major",
    "claim_ids": ["C1"],
    "direction": "weakens",
    "summary": "The Executive Summary paragraph on provisioning systems says the technical potentials, compared with the 2050 projection of two scenarios consistent with policies announced by national governments until 2020, amount to 6.8 GtCO2 for buildings, 4.6 GtCO2 for land transport and 8.0 GtCO2-eq for food demand. Figure 5.7 instead says food potentials follow the 2050 food baseline presented in peer-reviewed literature, while the two-scenario mean baseline is stated for industry, land transport, aviation and shipping, and buildings. Food is the largest of the three potentials in that paragraph, so presenting it as sharing the other sectors' denominator makes the three numbers and the 40-70% range look directly comparable on a common baseline when the figure caption says they are not described that way for food.",
    "anchors": [
        anchor("potentials compared to the 2050 emissions projection of two scenarios", "Chapter 5 Executive Summary, Provisioning Systems"),
        anchor("consistent with policies announced by national governments until 2020", "Chapter 5 Executive Summary, Provisioning Systems"),
        anchor("amount to 6.8 GtCO2 for building use and construction, 4.6 GtCO2 for", "Chapter 5 Executive Summary, Provisioning Systems"),
        anchor("land transport and 8.0 GtCO2-eq for food demand, and amount to", "Chapter 5 Executive Summary, Provisioning Systems"),
        anchor("in 2050 assessment is based on bottom-up studies and estimated following the 2050 baseline for the food sector presented in peer-reviewed literature (more information in", "Chapter 5, Figure 5.7 caption, panel a (Nutrition)"),
        anchor("SM.2). Baseline is provided by the sectoral mean GHG emissions in 2050 of the two scenarios consistent with policies announced by national governments until 2020. The", "Chapter 5, Figure 5.7 caption, panel b description"),
    ],
    "math_or_logic_trace": "Step 1: the Executive Summary sentence places buildings, land transport and food under one comparison ('compared to the 2050 emissions projection of two scenarios consistent with policies announced...'). Step 2: the Figure 5.7 caption assigns food a different denominator source ('2050 baseline for the food sector presented in peer-reviewed literature') and assigns the two-scenario mean baseline to the panel covering industry, land transport, aviation and shipping, and buildings. Step 3: the verification script recovers the implied food denominator from the chapter's own paired numbers in Section 5.3.1 (8.0 Gt at 44.2% = 18.10 Gt), confirming that a specific food baseline is being used and presented in the headline range, while its stated source conflicts between the summary and the figure caption. This does not by itself change the 8.0 Gt literature estimate, but it distorts comparability of the food potential with the building and land-transport potentials in Claim C1.",
    "verification_script": script_food,
    "verification_stdout": run_script(script_food),
    "related_flag_ids": [],
})

tickets.append({
    "violation_type": "math_derivation_error",
    "severity": "low",
    "title": "Section 5.3.1 calls 28.7% and 44.2% sector cuts a majority of emissions",
    "headline": "Cuts of 29% and 44% are called a majority, but a majority is more than half",
    "impact_tier": "minor",
    "claim_ids": ["C1"],
    "direction": "weakens",
    "summary": "Section 5.3.1 says end-use strategies can help reduce the majority of emissions in all sectors, ranging from 28.7% in industry to 44.2% in food. Both of those cuts are less than half, so the blanket majority wording contradicts the numbers in the same sentence. Buildings at 66% and land transport at 66.75% are above half, but that does not make the claim true for all sectors. The paired percentages and Gt amounts themselves are retained in the chapter; the error is in the majority description of them.",
    "anchors": [
        anchor("strategies can help reduce the majority of emissions, ranging from", "Chapter 5, Section 5.3.1"),
        anchor("28.7% (4.4 GtCO2) emission reductions in the industry sector, to 44.2%", "Chapter 5, Section 5.3.1"),
        anchor("(8.0 GtCO2-eq) in the food sector, to 66.75% (4.6 GtCO2) emission", "Chapter 5, Section 5.3.1"),
        anchor("reductions in the land transport sector, and 66% (6.8 GtCO2) in the", "Chapter 5, Section 5.3.1"),
    ],
    "math_or_logic_trace": "A majority means more than 50%. Industry at 28.7% and food at 44.2% are both below 50%. The script also combines the four paired amounts printed in the sentence (4.4, 8.0, 4.6 and 6.8 Gt at 28.7%, 44.2%, 66.75% and 66%): the implied baselines sum to about 50.62 Gt and the combined cut is 47.01%, also below half. So neither the sector-by-sector reading nor the four-sector combined reading supports 'majority in all sectors' as written.",
    "verification_script": script_majority,
    "verification_stdout": run_script(script_majority),
    "related_flag_ids": [],
})

tickets.append({
    "violation_type": "math_derivation_error",
    "severity": "low",
    "title": "Resource-cascade percentages in Section 5.3.2 do not complement to 100%",
    "headline": "A 47% remainder is called a 57% loss, but the loss should be 53%",
    "impact_tier": "minor",
    "claim_ids": ["C1"],
    "direction": "neutral",
    "summary": "Section 5.3.2 gives whole-chain losses of 83% for water, 86% for energy and 87% for steel, which leave 17%, 14% and 13% respectively, but the next sentence says only 14% to 17% remains. Figure 5.9's caption correctly gives the low end as 13%. The same section also says 47% of steel inputs end up in purchased products and calls that a 57% loss; 100 minus 47 is 53, not 57. These are localized illustrative cascade errors in Section 5.3.2 and do not change the sector mitigation potentials in Claim C1.",
    "anchors": [
        anchor("delivery systems are substantial, ranging from 83% (water) to 86%", "Chapter 5, Section 5.3.2, Figure 5.9 discussion"),
        anchor("(energy) and 87% (steel) of primary resource inputs (TWI2050 2018).", "Chapter 5, Section 5.3.2, Figure 5.9 discussion"),
        anchor("In other words, only between 14 to 17% of the harnessed primary", "Chapter 5, Section 5.3.2, Figure 5.9 discussion"),
        anchor("aggregate efficiencies of service delivery chains is with 13–17% low. Source: TWI2050 (2018).", "Chapter 5, Figure 5.9 caption"),
        anchor("globally only 47% of primary iron ore extracted and recovered steel", "Chapter 5, Section 5.3.2, steel example"),
        anchor("scrap end up as steel in purchased products, (i.e., a loss of 57%)", "Chapter 5, Section 5.3.2, steel example"),
    ],
    "math_or_logic_trace": "Complements to 100%: water 100-83=17, energy 100-86=14, steel 100-87=13, so the remaining range is 13-17%, not 14-17% (Figure 5.9 caption confirms 13-17%). Steel purchased-products example: if 47% remains, the loss is 100-47=53%, not the printed 57% (a 4 percentage-point arithmetic error). The script prints both calculations from the hardcoded printed percentages.",
    "verification_script": script_cascade,
    "verification_stdout": run_script(script_cascade),
    "related_flag_ids": [],
})

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Recomputed the land-transport product in Section 5.3.1 from the printed central values (5%, 30% and 50%): 1-(0.95x0.70x0.50)=66.75%, matching the printed 66.75%.",
        "Recomputed the buildings product in Section 5.3.1 from the printed values (about 15%, about 20% and 50% inside the printed 30-70% technology range): 66.0%, matching the printed 66%; noted the chapter itself calls these simple-product benchmark approximations whose full values may differ once interactions are counted.",
        "Derived implied 2050 baselines from every paired percentage and Gt amount in Section 5.3.1 (industry 4.4 Gt at 28.7%, food 8.0 Gt at 44.2%, land transport 4.6 Gt at 66.75%, buildings 6.8 Gt at 66%) and checked that the three Executive Summary sectors span 44.2% to 66.75% and combine to 55.0%, inside the headline 40-70% range.",
        "Checked Table 5.1 (Avoid-Shift-Improve options by service) and Table 5.2 (long-term low-demand scenarios) against Claim C1; no total in those tables contradicted the four sector potentials, and spot checks such as the transport scenario falling from 18 Gt to 2 GtCO2-eq matched its printed 89% reduction.",
        "Compared the Executive Summary baseline sentence with the Figure 5.7 caption for food versus industry, land transport and buildings; found the baseline-source mismatch reported in the tickets.",
        "Checked Figure 5.8 (60 household consumption options) and Section 5.3.4 (digitalisation, sharing economy and circular economy) for a verifiable contradiction with the sector potentials in Claim C1; no additional contradiction meeting the evidence standard was found there.",
        "Checked every percentage complement in the Section 5.3.2 resource-cascade discussion and the steel purchased-products example; found the two arithmetic inconsistencies reported in the tickets.",
        "Triaged all 44 deterministic flags before opening tickets: none was a Chapter 5 table supporting Claim C1, and the flagged columns elsewhere were not shares that should sum to 100% (for example yearly values, growth rates and per-option efficiencies), so no ticket was opened from those flags alone.",
    ],
}

out = root/"analysis/pkt_bbabb0372b2b_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
print(f"wrote {out}")
for t in tickets:
    print("---", t["title"][:60])
    print(t["verification_stdout"])
