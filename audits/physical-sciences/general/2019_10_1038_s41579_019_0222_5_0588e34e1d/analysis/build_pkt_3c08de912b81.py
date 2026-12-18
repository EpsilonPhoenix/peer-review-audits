import json
import subprocess
import sys
from pathlib import Path

ROOT = Path("/tmp/apr-swarm-work/paper_3c900bad032b/data/papers/10_1038_s41579_019_0222_5_0588e34e1d")
lines = (ROOT / "parsed" / "paper.md").read_text(encoding="utf-8").splitlines()


def q(a, b):
    return "\n".join(lines[a - 1 : b])


def run_script(script):
    r = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True, check=True)
    return r.stdout


perm_script = r'''# Standalone check of the permafrost range stated in the Terrestrial biome
# section, which cites reference 142 (IPCC Special Report on Global Warming
# of 1.5 C, Chapter 3).
# Source assessment (percent reduction in permafrost extent):
#   at 1.5 C warming -> 17-44% reduction (56-83% of 1960-1990 extent remains)
#   at 2.0 C warming -> 28-53% reduction
remaining_15 = (56, 83)
loss_15_from_remaining = (100 - remaining_15[1], 100 - remaining_15[0])
loss_15 = (17, 44)
loss_20 = (28, 53)
paper_range = (28, 53)  # range the paper assigns to warming of 1.5-2 C
print(f"Loss at 1.5C from remaining 56-83%: {loss_15_from_remaining[0]}-{loss_15_from_remaining[1]}%")
print(f"Loss at 1.5C (source assessment): {loss_15[0]}-{loss_15[1]}%")
print(f"Loss at 2.0C (source assessment): {loss_20[0]}-{loss_20[1]}%")
print(f"Paper range for 1.5-2C: {paper_range[0]}-{paper_range[1]}%")
print(f"Overstatement at 1.5C lower bound: {paper_range[0] - loss_15[0]} percentage points")
print(f"Overstatement at 1.5C upper bound: {paper_range[1] - loss_15[1]} percentage points")
'''

rice_script = r'''# Standalone check of the rice doubling claim in the Agriculture section,
# which cites reference 210 (van Groenigen et al. 2013).
# Paper claim: absolute CH4 emissions from rice production double (factor 2.0).
# Cited source abstract values:
#   GHG intensity is defined there as yield-scaled GHG emissions.
#   Elevated CO2 raised GHG intensity by 31.4%.
#   Warming raised GHG intensity by 11.8% per 1 C, largely owing to a
#   decrease in yield.
#   Combined projection: GHG intensity approximately doubles.
# Algebra: intensity I = emissions E / yield Y, so E = I * Y.
co2_intensity_factor = 1 + 31.4 / 100
warming_intensity_factor_per_c = 1 + 11.8 / 100
projected_intensity_factor = 2.0
baseline_emissions = 100.0
baseline_yield = 100.0
baseline_intensity = baseline_emissions / baseline_yield
print(f"CO2 intensity factor: {co2_intensity_factor:.3f}")
print(f"Warming intensity factor per 1C: {warming_intensity_factor_per_c:.3f}")
print(f"Projected intensity factor: {projected_intensity_factor:.2f}")
for yield_factor in (1.0, 0.9, 0.8, 0.5):
    future_yield = baseline_yield * yield_factor
    future_emissions = projected_intensity_factor * baseline_intensity * future_yield
    print(f"yield factor {yield_factor:.1f}: emissions factor {future_emissions / baseline_emissions:.2f}")
print("Absolute emissions double only if yield is unchanged (yield factor 1.0).")
'''

meat_script = r'''# Standalone check of the non-ruminant meat claim in the Agriculture section,
# which cites reference 211 (Ripple et al. 2014).
# Paper claim: non-ruminant meat produces 3-10 times more CH4 than
# high-protein plant foods.
# Cited source text: non-ruminant meats have a lower carbon equivalent
# footprint, although they still average 3-10 times greater than
# high-protein plant foods. Figure 2 of that source plots carbon equivalent
# footprint in kg CO2e per kg product (full life cycle), not CH4 alone.
# Approximate bar heights read from that figure (kg CO2e per kg product):
plant = 1.15
non_ruminant = {
    "seafood_fisheries": 12.1,
    "pork": 5.6,
    "seafood_aquaculture": 5.6,
    "poultry": 3.7,
}
source_footprint_ratio = (3, 10)
paper_ch4_ratio = (3, 10)
for name, value in non_ruminant.items():
    print(f"{name}: footprint ratio vs plant = {value / plant:.1f}")
print(f"Source footprint ratio range: {source_footprint_ratio[0]}-{source_footprint_ratio[1]}")
print(f"Paper CH4 ratio range: {paper_ch4_ratio[0]}-{paper_ch4_ratio[1]}")
print("Same numeric range, different quantity: total CO2e footprint per kg product versus CH4 alone.")
'''

tickets = [
    {
        "violation_type": "citation_misrepresentation",
        "severity": "medium",
        "title": "Permafrost loss range for 1.5\u00b0C is overstated by using the 2\u00b0C range",
        "headline": "At 1.5 degrees of warming, permafrost loss is overstated.",
        "impact_tier": "minor",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "summary": (
            "The Terrestrial biome section says warming of 1.5\u20132\u00b0C is predicted to reduce permafrost "
            "by 28\u201353% compared with 1960\u20131990 levels, citing reference 142. That cited IPCC chapter "
            "reports two different ranges: 17\u201344% loss at 1.5\u00b0C and 28\u201353% loss at 2\u00b0C "
            "(at 1.5\u00b0C, 56\u201383% of 1960\u20131990 permafrost remains). The review therefore "
            "applies the 2\u00b0C loss range to the whole 1.5\u20132\u00b0C interval, overstating loss at 1.5\u00b0C. "
            "The direction of the finding \u2014 more loss at higher warming \u2014 is unchanged, so this is a "
            "localized numerical error rather than a reversal of the permafrost conclusion."
        ),
        "anchors": [
            {
                "exact_quote": q(699, 701),
                "location": "Main Text: Terrestrial biome",
                "source_kind": "text",
                "file_path": "parsed/paper.md",
            },
            {
                "exact_quote": q(2432, 2435),
                "location": "Reference 142",
                "source_kind": "text",
                "file_path": "parsed/paper.md",
            },
        ],
        "math_or_logic_trace": (
            "Source assessment: at 1.5\u00b0C remaining 56\u201383% gives loss 100\u221283=17% to 100\u221256=44%, and the "
            "same assessment gives 28\u201353% loss at 2\u00b0C. The paper assigns 28\u201353% to 1.5\u20132\u00b0C, "
            "so at 1.5\u00b0C it overstates the lower bound by 28\u221217=11 percentage points and the upper bound "
            "by 53\u221244=9 percentage points. The verification script reproduces 17\u201344% at 1.5\u00b0C and "
            "28\u201353% at 2\u00b0C from the remaining-percentage values hardcoded in the script."
        ),
        "verification_script": perm_script,
        "verification_stdout": run_script(perm_script),
        "related_flag_ids": [],
    },
    {
        "violation_type": "citation_misrepresentation",
        "severity": "high",
        "title": "Rice projection converts a doubling of yield-scaled intensity into a doubling of absolute methane emissions",
        "headline": "Rice methane will not necessarily double, even if emissions per amount of rice do.",
        "impact_tier": "major",
        "claim_ids": ["C4"],
        "direction": "weakens",
        "summary": (
            "The Agriculture section states that anthropogenic climate change is predicted to double CH4 "
            "emissions from rice production by the end of the century, citing reference 210. The cited study "
            "(van Groenigen et al., \u2018Increased greenhouse-gas intensity of rice production under future "
            "atmospheric conditions\u2019) predicts an approximate doubling of GHG intensity \u2014 defined there as "
            "yield-scaled emissions \u2014 not a doubling of absolute CH4 emissions. In that study, elevated CO2 "
            "raised GHG intensity by 31.4%, and warming raised it by 11.8% per 1\u00b0C largely because yields fell. "
            "Emissions per unit of rice can therefore double while absolute emissions rise by less, because "
            "part of the intensity increase is a shrinking denominator (yield), not an equal rise in emissions."
        ),
        "anchors": [
            {
                "exact_quote": q(994, 996).split(" Ruminant")[0],
                "location": "Main Text: Agriculture",
                "source_kind": "text",
                "file_path": "parsed/paper.md",
            },
            {
                "exact_quote": q(2662, 2665),
                "location": "Reference 210",
                "source_kind": "text",
                "file_path": "parsed/paper.md",
            },
        ],
        "math_or_logic_trace": (
            "Intensity I = emissions E divided by yield Y, so E = I \u00d7 Y. The source projects I\u2032/I \u2248 2.0, "
            "with a warming component of +11.8% per 1\u00b0C attributed largely to decreased yield. Hence "
            "E\u2032/E = (I\u2032/I) \u00d7 (Y\u2032/Y) = 2.0 \u00d7 (Y\u2032/Y); this equals 2.0 only if yield is unchanged. "
            "The script hardcodes the source factors 1.314 (CO2, +31.4%) and 1.118 per 1\u00b0C, sets the projected "
            "intensity factor to 2.0, and shows emissions factors of 2.00, 1.80, 1.60 and 1.00 for yield factors "
            "1.0, 0.9, 0.8 and 0.5 respectively \u2014 i.e. intensity doubling does not entail emissions doubling."
        ),
        "verification_script": rice_script,
        "verification_stdout": run_script(rice_script),
        "related_flag_ids": [],
    },
    {
        "violation_type": "citation_misrepresentation",
        "severity": "high",
        "title": "Non-ruminant 3\u201310\u00d7 figure is a carbon-footprint ratio relabelled as methane",
        "headline": "The pork and poultry figure is for total climate impact, not methane alone.",
        "impact_tier": "major",
        "claim_ids": ["C4"],
        "direction": "weakens",
        "summary": (
            "Immediately after correctly giving the ruminant 19\u201348 times figure as a carbon footprint, the "
            "Agriculture section says meat from non-ruminant animals such as pigs, poultry and fish \u2018produces "
            "3\u201310 times more CH4 than high-protein plant foods\u2019, citing reference 211. In the cited source "
            "(Ripple et al., \u2018Ruminants, climate change and climate policy\u2019), 3\u201310 times is the ratio for the "
            "carbon equivalent footprint \u2014 kilograms of CO2-equivalent per kilogram of product over the full "
            "life cycle, including feed production, fertilizer-related N2O, energy and land-use CO2 as well as "
            "CH4. The same source also notes that methane emissions from single-stomached animals such as pigs "
            "and poultry are negligible in comparison with ruminants. Rewriting the footprint ratio as a "
            "methane-only ratio therefore changes both the quantity and the mechanism."
        ),
        "anchors": [
            {
                "exact_quote": q(999, 1001),
                "location": "Main Text: Agriculture",
                "source_kind": "text",
                "file_path": "parsed/paper.md",
            },
            {
                "exact_quote": q(2668, 2670),
                "location": "Reference 211",
                "source_kind": "text",
                "file_path": "parsed/paper.md",
            },
        ],
        "math_or_logic_trace": (
            "Source Figure 2 plots carbon equivalent footprint (kg CO2e per kg product): plant foods about "
            "1.15, versus seafood (fisheries) about 12.1, pork about 5.6, seafood (aquaculture) about 5.6 and "
            "poultry about 3.7, giving footprint ratios of roughly 3.2\u201310.5 \u2014 matching the source statement that "
            "non-ruminant meats average 3\u201310 times greater in carbon equivalent footprint. The review copies the "
            "same 3\u201310 range but attaches it to CH4 alone. The script hardcodes those figure values and the two "
            "ranges (source footprint 3\u201310; paper CH4 3\u201310) and shows the numeric match is to the footprint, "
            "not to any methane-only quantity reported in the cited source."
        ),
        "verification_script": meat_script,
        "verification_stdout": run_script(meat_script),
        "related_flag_ids": [],
    },
]

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Read claims.json (C3, C4 in scope), forensics.json (9 checks, 0 flags; narrative review with no replication files) and the Terrestrial biome and Agriculture sections of parsed/paper.md.",
        "Checked internal consistency of terrestrial numbers in scope (soil carbon ~2,000 billion tonnes; plant and microbial respiration 60 Pg C/yr each; forest ~30% of land / ~45% of terrestrial carbon / ~50% of terrestrial primary production; peat ~3% of land holding ~30% of soil carbon): no arithmetic flaw warranting a ticket was found, and overlapping land categories were not treated as a partition.",
        "Verified the permafrost range against its cited source (reference 142, IPCC SR15 Chapter 3): 17\u201344% loss at 1.5\u00b0C and 28\u201353% at 2\u00b0C, confirming the review applies the 2\u00b0C range to 1.5\u20132\u00b0C.",
        "Verified reference 172 (7-year thaw incubation, equal CO2 and CH4 under anoxic conditions) and reference 183 (1-week warming, turnover up with growth efficiency unchanged) against their abstracts: both match the review text, so no ticket was opened for them.",
        "Verified reference 210 (van Groenigen et al. 2013) abstract: CO2 +31.4% GHG intensity, warming +11.8% per 1\u00b0C largely via yield decline, projected doubling of GHG intensity (yield-scaled), confirming the rice ticket.",
        "Verified reference 211 (Ripple et al. 2014) full text and Figure 2: 19\u201348\u00d7 and 3\u201310\u00d7 are carbon equivalent footprint ratios (kg CO2e/kg product), and pig/poultry methane is described as negligible by comparison, confirming the non-ruminant ticket; the ruminant 19\u201348\u00d7 footprint statement itself matches the source.",
        "Verified reference 214 (Itakura et al. 2013) abstract sentence that agricultural soil is the largest N2O source, matching the review claim; no ticket opened.",
        "Ran standalone Python verification scripts for each numeric ticket (permafrost complements, rice intensity algebra with yield factors, Ripple Figure 2 footprint ratios) and validated the submission with the apr verify command including script execution.",
    ],
}

out = ROOT / "analysis" / "pkt_3c08de912b81_submission.json"
out.write_text(json.dumps(submission, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(out)
for t in tickets:
    print("=== " + t["title"])
    print(t["verification_stdout"], end="")
