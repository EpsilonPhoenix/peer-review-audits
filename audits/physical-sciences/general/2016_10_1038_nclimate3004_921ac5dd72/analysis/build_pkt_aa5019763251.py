import json, pathlib, subprocess, sys

ROOT = pathlib.Path("/tmp/apr-swarm-work/paper_d919d21e74ce/data/papers/10_1038_nclimate3004_921ac5dd72")
paper_text = (ROOT / "parsed/paper.md").read_text()

def anchor(exact_quote, location):
    assert exact_quote in paper_text, f"ANCHOR NOT FOUND: {exact_quote!r}"
    return {"exact_quote": exact_quote, "location": location, "source_kind": "text"}

script1 = """# Standalone check for the Figure 3 "other factors" (OF) definition.
# Paper definition (Main Text, OF paragraph; Figure 3 legend):
#   OF = observed local LAI trend - simulated trend from explicitly modeled factors.
# Illustrative counterexample in hundredths of a trend unit (every term same units):
#   true CO2 effect = 6, true climate effect = 4, true OF effect = 0
#   observed trend = 6 + 4 + 0 = 10
# Models understate the modeled drivers: modeled CO2 = 3, modeled climate = 1
#   simulated all-driver trend = 3 + 1 = 4
# Paper residual: OF = 10 - 4 = 6, even though true OF = 0.
true_co2 = 6
true_climate = 4
true_of = 0
observed = true_co2 + true_climate + true_of
modeled_co2 = 3
modeled_climate = 1
simulated = modeled_co2 + modeled_climate
of_residual = observed - simulated
print("observed =", observed)
print("simulated_all_drivers =", simulated)
print("modeled_CO2 =", modeled_co2)
print("modeled_climate =", modeled_climate)
print("true_OF =", true_of)
print("OF_residual_by_paper_definition =", of_residual)
print("OF_residual_is_largest =", of_residual > modeled_co2 > modeled_climate)
"""

script2 = """# Standalone arithmetic check using percentages printed in the paper.
# Main Text: climate dominant for greening = 28.4% of vegetated area.
# Main Text: land-cover change dominant for greening = 9.6%.
# Main Text (OF paragraph): OF dominant = 25.0% (increase), 5.3% (decrease).
# Main Text: browning (decreasing LAI) over less than 4% of vegetated land.
climate_greening = 28.4
lcc_greening = 9.6
of_increase = 25.0
of_decrease = 5.3
browning_upper_bound = 4.0
known_positive_dominant_sum = climate_greening + lcc_greening + of_increase
of_decrease_excess = of_decrease - browning_upper_bound
print("climate_28.4 + LCC_9.6 + OF_increase_25.0 =", round(known_positive_dominant_sum, 1))
print("OF_decrease_5.3 - browning_upper_bound_4.0 =", round(of_decrease_excess, 1))
print("OF_decrease_share_exceeds_browning_bound =", of_decrease > browning_upper_bound)
"""

script3 = """# Standalone algebra check for the sequential factorial definitions in Methods:
#   CO2 = S1, climate = S2-S1, nitrogen = S3-S2, land-cover change = S4-S2.
# Illustrative joint response with interactions (trend units, baseline 0):
#   f(CO2, climate, N, LCC) = 5*CO2 + 4*climate + 1*N + 1*LCC
#                             + 6*CO2*climate + 3*N*LCC
# Paper addition order CO2 -> climate -> N / LCC (separate branches):
#   CO2 increment = 5; climate increment = 4 + 6 (interaction) = 10 -> climate ranked first.
# Reversed CO2/climate order: climate first = 4; CO2 second = 5 + 6 = 11 -> CO2 ranked first.
# N and LCC branch increments are 1 each (sum 2), but joint N+LCC adds interaction 3.

def f(co2, climate, n_dep, lcc):
    return 5*co2 + 4*climate + 1*n_dep + 1*lcc + 6*co2*climate + 3*n_dep*lcc

s1 = f(1, 0, 0, 0) - f(0, 0, 0, 0)
s2_minus_s1 = f(1, 1, 0, 0) - f(1, 0, 0, 0)
s3_minus_s2 = f(1, 1, 1, 0) - f(1, 1, 0, 0)
s4_minus_s2 = f(1, 1, 0, 1) - f(1, 1, 0, 0)
joint_all = f(1, 1, 1, 1) - f(0, 0, 0, 0)
reversed_climate_first = f(0, 1, 0, 0) - f(0, 0, 0, 0)
reversed_co2_second = f(1, 1, 0, 0) - f(0, 1, 0, 0)
print("paper_order_CO2_increment_S1 =", s1)
print("paper_order_climate_increment_S2-S1 =", s2_minus_s1)
print("paper_order_dominant_of_CO2_climate =", "climate" if s2_minus_s1 > s1 else "CO2")
print("reversed_climate_first =", reversed_climate_first)
print("reversed_CO2_second =", reversed_co2_second)
print("reversed_order_dominant_of_CO2_climate =", "climate" if reversed_climate_first > reversed_co2_second else "CO2")
print("N_increment_S3-S2 =", s3_minus_s2)
print("LCC_increment_S4-S2 =", s4_minus_s2)
print("sum_paper_increments =", s1 + s2_minus_s1 + s3_minus_s2 + s4_minus_s2)
print("joint_all_drivers_effect =", joint_all)
print("joint_minus_sum_increments =", joint_all - (s1 + s2_minus_s1 + s3_minus_s2 + s4_minus_s2))
"""

def run(script):
    r = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return r.stdout

out1, out2, out3 = run(script1), run(script2), run(script3)
print("===SCRIPT1 STDOUT===\n" + out1)
print("===SCRIPT2 STDOUT===\n" + out2)
print("===SCRIPT3 STDOUT===\n" + out3)

anchors1 = [
    anchor("of the effect of other factors were estimated as a residual, by subtracting the simulated", "Main Text, paragraph beginning 'At the global scale, the observed LAI trend' ('other factors' paragraph)"),
    anchor("trend caused by factors explicitly modeled from the observed local LAI trend. OF", "Main Text, paragraph beginning 'At the global scale, the observed LAI trend' ('other factors' paragraph)"),
    anchor("contributes the most to the observed LAI trend over 25.0% (increase) and 5.3%", "Main Text, 'other factors' paragraph, following sentence on residual definition"),
    anchor("and structure (Section S7) and biases from the remote sensing data sets (Section S6)", "Main Text, 'other factors' paragraph, sentence beginning 'Further, uncertainties'"),
    anchor("can cause a mismatch between simulated and observed LAI trends. Interestingly,", "Main Text, 'other factors' paragraph, sentence on causes of mismatch"),
    anchor("deposition (NDE), land cover change (LCC) and other factors (OF), the latter being", "Figure 3 legend, panel (c) definition of dominant driving factors"),
]

anchors2 = [
    anchor("at 5% significance level. (c) The dominant driving factor is defined as the driving factor", "Figure 3 legend, panels (a)-(c)"),
    anchor("that contributes the most to the increase (or decrease) in LAI in each vegetated grid-", "Figure 3 legend, panel (c) dominant-factor definition"),
    anchor("climate change has dominant contributions to the greening trend over 28.4% of the", "Main Text, paragraph beginning 'Climate change explains about 8.1%'"),
    anchor("LCC is a dominant driver of LAI greening only over 9.6% of the global vegetated area,", "Main Text, paragraph beginning 'LCC is a dominant driver'"),
    anchor("(25%). All 3 LAI data sets also consistently show a decreasing LAI trend (browning)", "Main Text, paragraph beginning 'Trends from the 3 long-term satellite LAI data sets'"),
    anchor("over less than 4% of global vegetated land \u2013 these are observed in Northwest North", "Main Text, paragraph beginning 'Trends from the 3 long-term satellite LAI data sets'"),
    anchor("between models, and may even be opposite in individual model simulations. Overall,", "Main Text, 'Climate change explains about 8.1%' paragraph"),
    anchor("sometimes also in sign. This could be due to differences in model assumptions relating", "Main Text, 'LCC is a dominant driver' paragraph"),
]

anchors3 = [
    anchor("change, to the global vegetation trends: (S1) varying CO2 only, (S2) varying CO2 and", "Methods, factorial simulations paragraph (S1-S4 definitions)"),
    anchor("climate and land cover change. S1, S2-S1, S3-S2 and S4-S2 were used to evaluate the", "Methods, factorial simulations paragraph (S1-S4 definitions)"),
    anchor("Vegetation leaf area changes result from interacting factors, but factorial simulations", "Main Text, paragraph beginning 'Vegetation leaf area changes result from interacting factors'"),
    anchor("considered in isolation given their strong interactions with one another. Previously, a", "Main Text, opening paragraph on interacting drivers"),
]

ticket1 = {
    "violation_type": "identification_flaw",
    "severity": "high",
    "title": "Residual 'other factors' are ranked as if they were a measured driver",
    "summary": "Figure 3 ranks 'other factors' (OF) alongside carbon dioxide fertilization, climate change, nitrogen deposition and land-cover change, and the text reports that OF is the largest contributor over 25.0% of vegetated area for increases and 5.3% for decreases. OF is not simulated or measured directly; it is whatever remains after subtracting the modeled trend from the observed trend. The same paragraph states that model structure and parameterization errors and satellite-data biases can also create a mismatch, so this remainder bundles any real unmodeled effects (management, irrigation, grazing, disturbances and missing processes) together with model error, satellite bias and interaction terms. Ranking that bundle against modeled drivers, and then mapping its positive part tentatively to intensive management and its negative part to missing northern peatlands and wetlands, treats an unexplained remainder as an identified cause. The 25.0% and 5.3% shares are therefore shares where the residual mismatch is largest, not identified shares caused by other factors.",
    "headline": "A leftover mismatch is treated like a real cause of greening or browning",
    "impact_tier": "major",
    "claim_ids": ["C5"],
    "direction": "weakens",
    "anchors": anchors1,
    "math_or_logic_trace": "1) Paper identity: OF = observed local trend - simulated trend from explicitly modeled factors (Main Text OF paragraph; Figure 3 legend calls OF the non-modeled fraction). Hence OF = true unmodeled effect + (modeled-driver error) + (satellite trend bias/error) + (interaction and internal-variability mismatch) by construction. 2) The paper itself states that model parameterization/structure uncertainties and remote-sensing biases can cause a simulated-versus-observed mismatch, so those error terms are admitted components of OF, with no separation or uncertainty propagation reported before OF is ranked in Figure 3c-d. 3) Standalone counterexample (script 1, hundredths of a trend unit): true CO2=6, true climate=4, true OF=0, observed=10; models give CO2=3, climate=1, simulated=4; paper OF=10-4=6, which ranks above both modeled drivers despite true OF being zero. Output: observed=10, simulated=4, OF_residual=6, OF_is_largest=True. 4) Therefore a nonzero, even dominant, OF is fully consistent with zero true other-factor effect; the 25.0% (increase) / 5.3% (decrease) area shares and the management-versus-peatland/wetland regional readings are not identified as causal other-factor shares without an explicit error/bias budget. The word 'tentatively' for positive OF does not fix the Figure 3 ranking or the precise area shares.",
    "verification_script": script1,
    "verification_stdout": out1.rstrip("\n"),
    "related_flag_ids": [],
}

ticket2 = {
    "violation_type": "other",
    "severity": "high",
    "title": "Dominant-driver shares cover all vegetated land, not only detected change",
    "summary": "Figure 3c defines the dominant factor as the one contributing most in each vegetated cell, with no stated minimum size, statistical-significance, or model-agreement requirement for that label; in the legend, significance dots are described for the trend panels (a and b), not for the dominant-factor panel (c). The text then interprets the resulting area shares as shares of greening: climate change 28.4%, land-cover change 9.6%, and other factors 25.0% for increases. Those three positive-dominant shares alone sum to 63.0% of all vegetated area, while clearly detected greening is dataset-dependent (25% in GIMMS LAI3g, 43% in GLOBMAP, over 50% in GLASS) and browning is stated as under 4%, yet other factors alone are called dominant for decreases over 5.3% of vegetated area. A largest-of-five label can therefore win in cells whose change is tiny, statistically undetected, or disagreed on by the models \u2014 the paper itself notes climate effects may be opposite across models and land-cover effects can differ in sign. The 28.4%, 9.6% and 25.0% figures are shares of all vegetated land assigned the largest ensemble increment, not shares of detected greening explained.",
    "headline": "Every vegetated area gets a main cause even when its change is not clearly detected",
    "impact_tier": "major",
    "claim_ids": ["C4", "C5"],
    "direction": "weakens",
    "anchors": anchors2,
    "math_or_logic_trace": "1) Figure 3 legend definition: dominant factor = contributor of most to increase/decrease 'in each vegetated grid-cell', i.e. a winner is assigned per vegetated cell; panel (c) states no magnitude, p-value, or inter-model agreement condition (the p<0.05 dot rule is stated for panels a/b trends). 2) Main-text interpretation then calls these winners drivers 'of the greening trend' (climate 28.4%, LCC 9.6%, OF increase 25.0%). 3) Standalone arithmetic (script 2): 28.4 + 9.6 + 25.0 = 63.0% of all vegetated area is already labeled positive-dominant by just three factors, before CO2 and nitrogen deposition are added; and OF decrease-dominant area 5.3% exceeds the paper's stated <4% browning bound by 1.3 percentage points (5.3-4.0=1.3), so decrease-dominant labels cannot be read as detected browning area. Script output: sum=63.0, excess=1.3, exceeds=True. 4) The paper further admits climate effects 'may even be opposite in individual model simulations' and LCC trends differ 'sometimes also in sign', yet no agreement filter is applied to the per-cell winner. Conclusion: shares mix cells with detected and undetected change and with sign-disagreed model increments; they overstate the area whose greening/browning is explained by the named driver. A significance-and-agreement-restricted denominator (or explicit relabeling as 'largest modeled increment, where present') is required.",
    "verification_script": script2,
    "verification_stdout": out2.rstrip("\n"),
    "related_flag_ids": [],
}

ticket3 = {
    "violation_type": "math_derivation_error",
    "severity": "high",
    "title": "Sequential factorial increments assign interaction effects to the later-added driver",
    "summary": "Methods define driver effects sequentially: carbon dioxide from S1, climate from S2-S1, nitrogen deposition from S3-S2, and land-cover change from S4-S2, where S3 and S4 are separate branches that both start from S2. The paper stresses that these drivers interact strongly, yet Figure 3 ranks the sequential increments as if they were independent contributions in each cell. Algebraically, S2-S1 contains the climate main effect plus the carbon-dioxide-by-climate interaction, the nitrogen and land-cover branch increments each contain interactions with drivers already added, and a nitrogen-by-land-cover interaction present in a joint all-driver run appears in neither branch increment. Reversing the addition order moves the interaction to the other driver and can flip which driver is labeled dominant. Without a joint factorial or order-sensitivity analysis, regional labels \u2014 especially climate dominance at high northern latitudes and on the Tibetan Plateau, reported over 28.4% of vegetated area \u2014 are order-dependent allocations rather than unique causal contributions.",
    "headline": "When drivers interact, credit for the joint effect depends on calculation order",
    "impact_tier": "major",
    "claim_ids": ["C4", "C5"],
    "direction": "weakens",
    "anchors": anchors3,
    "math_or_logic_trace": "1) Methods definitions: S1 = CO2 only; S2 = CO2+climate; S3 = CO2+climate+N; S4 = CO2+climate+LCC; effects are S1, S2-S1, S3-S2, S4-S2. S3 and S4 are alternative branches off S2, so no Methods branch adds N and LCC jointly. 2) Paper premise: drivers have 'strong interactions' and leaf-area changes 'result from interacting factors'. Under any interaction, a sequential difference equals that driver's main effect PLUS its interactions with all previously added drivers; the interaction is credited entirely to the later-added driver. 3) Standalone algebra (script 3) with f = 5*CO2 + 4*climate + 1*N + 1*LCC + 6*CO2*climate + 3*N*LCC: paper order gives CO2 increment 5 and climate increment S2-S1 = 10 (dominant: climate); reversed order gives climate-first 4 and CO2-second 11 (dominant: CO2) \u2014 the winner flips. Branch increments S3-S2=1 and S4-S2=1 sum (with 5 and 10) to 17, while the joint all-driver effect is 20; the 3-unit gap is the N-by-LCC interaction credited to neither branch (and, under the paper's residual definition versus an all-driver run, absorbed into 'other factors'). Script output: paper dominant=climate, reversed dominant=CO2, sum_increments=17, joint=20, gap=3. 4) Hence Figure 3c-d dominant labels and shares are functions of the chosen S1->S2->S3/S4 ordering, not uniquely identified driver contributions, whenever interactions are material \u2014 which the paper's own premise asserts.",
    "verification_script": script3,
    "verification_stdout": out3.rstrip("\n"),
    "related_flag_ids": [],
}

submission = {
    "new_tickets": [ticket1, ticket2, ticket3],
    "clean_audit_summary": None,
    "checks_performed": [
        "Checked the Figure 3 dominant-driver definition against the main-text area shares for climate (28.4%), land-cover change (9.6%), and other factors (25.0% increase, 5.3% decrease), including whether any minimum-size, statistical-significance, or model-agreement threshold is stated for Figure 3 panel (c).",
        "Recomputed area-share arithmetic from numbers printed in the paper: 28.4 + 9.6 + 25.0 = 63.0, and 5.3 - 4.0 = 1.3 percentage points above the stated under-4% browning bound (standalone script in the dominant-driver ticket).",
        "Verified the carbon-dioxide per-100-ppm conversion: 4.7-9.5% for a 46 ppm rise equals 10.2-20.7% per 100 ppm (4.7*100/46 = 10.22; 9.5*100/46 = 20.65), so no ticket was opened on that conversion.",
        "Traced the other-factors residual definition (observed minus simulated) and the paper statement that model uncertainty and satellite biases can also cause a mismatch; tested identification with a zero-true-other-factor counterexample (standalone script in the residual ticket).",
        "Algebraically tested the sequential factorial definitions S1, S2-S1, S3-S2 and S4-S2 under carbon-dioxide-by-climate and nitrogen-by-land-cover interactions, including reversed addition order (standalone script in the factorial-order ticket).",
        "Cross-checked the repeated global climate share (8.1% plus/minus 20.6% in the global attribution paragraph versus 8.1% plus/minus 20.1% in the climate paragraph): a 0.5 percentage-point inconsistency in the uncertainty only; the mean and regional shares are unaffected, so it was treated as an immaterial typo rather than a substantive ticket.",
        "Checked Figure 3 latitude-band wording (15-degree bands from 90 degrees N to 60 degrees S span 150 degrees, i.e. 10 bands) and the regional narratives for the Tibetan Plateau, Southeast China/Eastern United States, and South America against the main text; no additional arithmetic inconsistency was found there. Supplementary figures S10-S13 cited for those narratives are not in the workspace, so pixel-level recomputation was not possible.",
        "Reviewed claims C4-C5 and the forensics summary (0 deterministic flags). No extracted data tables or replication code were available in the workspace, so checks were limited to exact text, number, and logic verification rather than pixel-level recomputation.",
    ],
}

out_path = ROOT / "analysis/pkt_aa5019763251_submission.json"
out_path.write_text(json.dumps(submission, ensure_ascii=False, indent=2) + "\n")
print("WROTE", out_path)
# validate scripts contain no local-read patterns
for t in submission["new_tickets"]:
    s = t["verification_script"]
    for bad in ["open(", "parsed/", "read_text", "json.load", "Path("]:
        assert bad not in s, (bad, t["title"])
print("anchor count:", [len(t["anchors"]) for t in submission["new_tickets"]])
