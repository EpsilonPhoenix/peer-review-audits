import json, subprocess, sys

SCRIPT_A = r'''
# Standalone check. All numbers are hardcoded from the paper text cited in the ticket:
# Executive summary / Results Section 3.1.4 regional 2022 levels (GtC, GtCO2):
# China (3.1, 11.4), EU (0.8, 2.8), USA (1.4, 5.1), India (0.8, 2.9), Rest of world (4.2, 15.4).
# Stated global fossil 2022 including cement carbonation: 10.0 GtC (36.6 GtCO2), +1.0% (0.1% to 1.9%).
# Table 1 conversion: 1 GtC = 3.664 GtCO2. Table 6 footnote: fossil excluding cement carbonation in 2022 = 10.2 GtC.
conv = 3.664
regions_gtC = [3.1, 0.8, 1.4, 0.8, 4.2]
regions_gtCO2 = [11.4, 2.8, 5.1, 2.9, 15.4]
global_gtC = 10.0
global_gtCO2 = 36.6
growth_pct = [-0.9, -0.8, 1.5, 6.0, 1.7]
# 2021 shares in the same order as the regions above: China 31%, EU 8%, USA 14%, India 7%, rest of world 41%
shares_2021_pct = [31, 8, 14, 7, 41]

def dual_interval(gtc, gtco2):
    lo = max(gtc - 0.05, (gtco2 - 0.05) / conv)
    hi = min(gtc + 0.05, (gtco2 + 0.05) / conv)
    return lo, hi

print(f"Quoted regional sum = {sum(regions_gtC):.1f} GtC and {sum(regions_gtCO2):.1f} GtCO2")
print(f"Stated global total = {global_gtC:.1f} GtC and {global_gtCO2:.1f} GtCO2")
# If each GtCO2 value is rounded to the nearest 0.1, the true regional sum is at least 0.05 below each quoted value subtracted:
co2_sum_lo = sum(regions_gtCO2) - 5 * 0.05
co2_global_hi = global_gtCO2 + 0.05
print(f"GtCO2 rounding check: regional sum >= {co2_sum_lo:.2f}, global <= {co2_global_hi:.2f}, gap = {co2_sum_lo - co2_global_hi:.2f} GtCO2")
reg_lo = 0.0
reg_hi = 0.0
for c, co in zip(regions_gtC, regions_gtCO2):
    lo, hi = dual_interval(c, co)
    reg_lo += lo
    reg_hi += hi
g_lo, g_hi = dual_interval(global_gtC, global_gtCO2)
print(f"Dual GtC/GtCO2 rounding intervals: regional sum = [{reg_lo:.3f}, {reg_hi:.3f}] GtC")
print(f"Dual GtC/GtCO2 rounding intervals: stated global = [{g_lo:.3f}, {g_hi:.3f}] GtC")
print(f"Gap between lowest regional sum and highest stated global = {reg_lo - g_hi:.3f} GtC")
print(f"Table 6 gross fossil value excluding cement carbonation for 2022 = 10.2 GtC, which lies in the regional interval [{reg_lo:.3f}, {reg_hi:.3f}]")
weighted = sum(s * g for s, g in zip(shares_2021_pct, growth_pct)) / 100
print(f"Growth-rate check with quoted 2021 shares: weighted 2022 growth = {weighted:.3f}% (stated global +1.0%)")
print("Conclusion: the growth rates aggregate correctly, but the printed regional levels sum to a gross-like total near 10.2-10.3 GtC, not to the stated net global 10.0 GtC (36.6 GtCO2).")
'''.strip() + "\n"

SCRIPT_B = r'''
# Standalone check. All numbers are hardcoded from the paper text cited in the ticket:
# Abstract: 2021 total anthropogenic emissions 10.9 +/- 0.8 GtC yr-1 (40.0 +/- 2.9 GtCO2);
# fossil including cement carbonation 9.9 +/- 0.5 GtC yr-1, ELUC 1.1 +/- 0.7 GtC yr-1.
# Results Section 3.3 and Table 6: same 2021 total 10.9 +/- 0.9 GtC (40.0 +/- 3.3 GtCO2).
# Executive summary: 2021 total 11.0 GtC yr-1 (40.2 GtCO2 yr-1).
# Paper conversion (Table 1): 1 GtC = 3.664 GtCO2. Fossil uncertainty is stated as +/-5% (Appendix C1.3).
import math
conv = 3.664
quad_rounded = math.sqrt(0.5**2 + 0.7**2)
efos_unc_5pct = 0.05 * 9.9
quad_5pct = math.sqrt(efos_unc_5pct**2 + 0.7**2)
print(f"Quadrature from rounded components sqrt(0.5^2 + 0.7^2) = {quad_rounded:.3f} GtC/yr, rounds to {round(quad_rounded, 1)}")
print(f"Fossil uncertainty at 5% of 9.9 = {efos_unc_5pct:.3f}; quadrature sqrt({efos_unc_5pct:.3f}^2 + 0.7^2) = {quad_5pct:.3f}, rounds to {round(quad_5pct, 1)}")
print(f"Abstract uncertainty conversion: 0.8 * 3.664 = {0.8*conv:.3f} GtCO2 (printed +/-2.9)")
print(f"Table/Results uncertainty conversion: 0.9 * 3.664 = {0.9*conv:.3f} GtCO2 (printed +/-3.3)")
print(f"Rounded component sum: 9.9 + 1.1 = {9.9+1.1:.1f} GtC/yr")

def dual_interval(gtc, gtco2):
    lo = max(gtc - 0.05, (gtco2 - 0.05) / conv)
    hi = min(gtc + 0.05, (gtco2 + 0.05) / conv)
    return lo, hi

a_lo, a_hi = dual_interval(10.9, 40.0)
e_lo, e_hi = dual_interval(11.0, 40.2)
print(f"Abstract/Table total dual rounding interval = [{a_lo:.3f}, {a_hi:.3f}] GtC/yr")
print(f"Executive-summary total dual rounding interval = [{e_lo:.3f}, {e_hi:.3f}] GtC/yr")
print(f"Gap between the two intervals = {e_lo - a_hi:.3f} GtC/yr")
print("Conclusion: one and the same 2021 total is printed as 10.9 +/- 0.8 (40.0 +/- 2.9) in the Abstract, as 10.9 +/- 0.9 (40.0 +/- 3.3) in Table 6/Results, and as 11.0 (40.2) in the Executive summary; quadrature supports +/-0.9, not +/-0.8.")
'''.strip() + "\n"

SCRIPT_C = r'''
# Standalone text check. The two method statements below are paraphrased in the
# ticket trace from the quoted passages; this script checks that the two
# descriptions that the paper itself gives for EU natural gas in 2022 differ.
methods_section_2_1_2 = (
    "Given the very high uncertainty in European energy markets in 2022, we forego "
    "our usual history-based projection techniques and instead use the year-to-date "
    "growth rate as the full-year growth rate for both coal and natural gas."
)
appendix_C1_5 = (
    "For natural gas, the strong seasonal signal allows the use of the "
    "bias-adjusted Holt-Winters exponential smoothing method."
)
methods_foregoes_history = "forego our usual history-based projection" in methods_section_2_1_2
methods_uses_ytd_for_gas = "year-to-date growth rate as the full-year growth rate for both coal and natural gas" in methods_section_2_1_2
appendix_uses_smoothing_for_gas = ("For natural gas" in appendix_C1_5) and ("exponential smoothing" in appendix_C1_5)
print(f"Methods Section 2.1.2 says history-based techniques are forgone: {methods_foregoes_history}")
print(f"Methods Section 2.1.2 says year-to-date growth is used as the full-year growth for natural gas: {methods_uses_ytd_for_gas}")
print(f"Appendix C1.5 says a Holt-Winters exponential smoothing method is used for natural gas: {appendix_uses_smoothing_for_gas}")
print(f"Descriptions differ: {methods_uses_ytd_for_gas and appendix_uses_smoothing_for_gas}")
print("Conclusion: the main Methods text and Appendix C1.5 describe different EU natural-gas projection methods for 2022, so a reader cannot tell which one produced the printed EU gas change of -10.0%.")
'''.strip() + "\n"

def run(script):
    p = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True)
    if p.returncode != 0:
        raise SystemExit(p.stderr)
    return p.stdout

tickets = [
    {
        "violation_type": "table_arithmetic_error",
        "severity": "medium",
        "title": "Printed 2022 regional fossil levels do not add up to the stated global total",
        "headline": "The listed 2022 regional emissions add up to more than the stated global total, so the regional breakdown cannot be reconciled with the headline figure.",
        "impact_tier": "minor",
        "claim_ids": ["C1", "C3"],
        "direction": "weakens",
        "summary": "The paper states global fossil emissions for 2022, including the cement carbonation sink, of 10.0 GtC (36.6 GtCO2), and then lists 2022 levels for China, the EU, the USA, India and the rest of the world. Those five printed regional levels sum to 10.3 GtC (37.6 GtCO2), about 0.3 GtC above the stated global total. Even allowing each printed value its normal one-decimal rounding range, the five regions sum to at least about 10.19 GtC, whereas the stated global total is at most about 10.00 GtC on the same basis. The regional sum instead matches the separate figure for fossil emissions excluding cement carbonation (10.2 GtC in 2022), but the text does not say that the regional levels are on that different basis, and the appendix says the global total is the sum of the regions. The growth rates themselves do aggregate correctly to the stated global increase of about 1.0%, so this does not overturn the global growth conclusion; it means the printed regional levels and the printed global level are not on a reconcilable footing as written.",
        "anchors": [
            {"exact_quote": "10.0 GtC yr−1 (36.6 GtCO2 yr−1), slightly above the 2019 level.", "location": "Executive summary (global fossil emissions for 2022)", "source_kind": "text"},
            {"exact_quote": "0.9 % in China (3.1 GtC, 11.4 GtCO2) and 0.8 % in the European", "location": "Executive summary (2022 regional levels: China and European Union)", "source_kind": "text"},
            {"exact_quote": "Union (0.8 GtC, 2.8 GtCO2) but increased by 1.5 % in the United", "location": "Executive summary (2022 regional levels: European Union and United States)", "source_kind": "text"},
            {"exact_quote": "States (1.4 GtC, 5.1 GtCO2), 6 % in India (0.8 GtC, 2.9 GtCO2), and", "location": "Executive summary (2022 regional levels: United States and India)", "source_kind": "text"},
            {"exact_quote": "1.7 % in the rest of the world (4.2 GtC, 15.4 GtCO2).", "location": "Executive summary (2022 regional level: rest of the world)", "source_kind": "text"},
            {"exact_quote": "The global total is the sum of each of the countries and re-gions.", "location": "Appendix C1.5, World (how the global 2022 total is formed)", "source_kind": "appendix"},
            {"exact_quote": "for 2021, and 10.2 ± 0.5 GtC yr−1 for 2022.", "location": "Table 6 footnote (fossil emissions excluding the cement carbonation sink)", "source_kind": "footnote"},
        ],
        "math_or_logic_trace": "Sum of the five printed regional GtC levels: 3.1 + 0.8 + 1.4 + 0.8 + 4.2 = 10.3 GtC, versus the stated global 10.0 GtC. In GtCO2 the printed regional sum is 11.4 + 2.8 + 5.1 + 2.9 + 15.4 = 37.6 GtCO2 versus the stated 36.6 GtCO2. Rounding to one decimal cannot close the gap: each regional GtCO2 value can be at most 0.05 below its printed value, so the true regional sum is at least 37.35 GtCO2, while the stated global value is at most 36.65 GtCO2, a gap of at least 0.70 GtCO2. Combining both units with the paper's own conversion (1 GtC = 3.664 GtCO2, Table 1) gives a regional-sum range of about 10.19 to 10.33 GtC and a stated-global range of about 9.98 to 10.00 GtC. The regional range does contain 10.2 GtC, the Table 6 footnote value for 2022 fossil emissions excluding cement carbonation, which suggests the regional levels are printed on the gross basis while the adjacent global sentence is explicitly on the including-carbonation basis; the paper does not state that switch. As a control, the regional growth rates weighted by the quoted 2021 shares give (31*-0.9 + 14*1.5 + 8*-0.8 + 7*6 + 41*1.7)/100 = 0.98%, consistent with the stated global +1.0%, so the flaw is in the printed levels/basis, not in the growth-rate arithmetic.",
        "verification_script": SCRIPT_A,
        "verification_stdout": run(SCRIPT_A),
        "related_flag_ids": [],
    },
    {
        "violation_type": "table_arithmetic_error",
        "severity": "low",
        "title": "The same 2021 emissions total is printed with different values and uncertainties in different places",
        "headline": "The paper gives two different uncertainty values, and two slightly different totals, for the same 2021 emissions total.",
        "impact_tier": "minor",
        "claim_ids": ["C1"],
        "direction": "weakens",
        "summary": "One quantity, total anthropogenic CO2 emissions in 2021 including the cement carbonation sink, is reported inconsistently. The Abstract gives 10.9 +/- 0.8 GtC per year (40.0 +/- 2.9 GtCO2). Table 6 and the Results text give the same total as 10.9 +/- 0.9 GtC (40.0 +/- 3.3 GtCO2). The Executive Summary instead gives a 2021 total of 11.0 GtC (40.2 GtCO2), which is the sum of the separately rounded components (9.9 + 1.1) rather than the unrounded total used in the Abstract and Table 6. Combining the component uncertainties in quadrature, as the paper does elsewhere for summed fluxes, gives sqrt(0.5^2 + 0.7^2) = 0.86 GtC per year, which rounds to 0.9 and therefore supports the Table 6 value, not the Abstract value. The differences are small compared with the stated uncertainty and do not change the budget imbalance conclusion, but a reader citing the headline 2021 total cannot tell which printed value to use.",
        "anchors": [
            {"exact_quote": "for a total anthropogenic CO2 emission (including the cement carbonation sink) of 10.9 ± 0.8 GtC yr−1", "location": "Abstract (2021 total anthropogenic emissions)", "source_kind": "text"},
            {"exact_quote": "(40.0 ± 2.9 GtCO2). Also, for 2021, GATM was 5.2 ± 0.2 GtC yr−1 (2.5 ± 0.1 ppm yr−1), SOCEAN was 2.9", "location": "Abstract (2021 total in GtCO2)", "source_kind": "text"},
            {"exact_quote": "reaching 10.9 ± 0.9 GtC (40.0 ± 3.3 GtCO2) in 2021.", "location": "Results, Total anthropogenic emissions (2021 total)", "source_kind": "text"},
            {"exact_quote": "10.9 ± 0.9", "location": "Table 6, Total emissions row, 2021 column", "source_kind": "table"},
            {"exact_quote": "11.0 GtC yr−1 (40.2 GtCO2 yr−1) in 2021", "location": "Executive summary (2021 total anthropogenic emissions)", "source_kind": "text"},
            {"exact_quote": "(9.9 ± 0.5 GtC yr−1 when the cement carbonation sink is included), and ELUC was 1.1 ± 0.7 GtC yr−1,", "location": "Abstract (2021 fossil emissions including cement carbonation, and land-use emissions)", "source_kind": "text"},
        ],
        "math_or_logic_trace": "Direct comparison of the three printed versions of the same 2021 total: Abstract 10.9 +/- 0.8 GtC (40.0 +/- 2.9 GtCO2); Table 6/Results 10.9 +/- 0.9 GtC (40.0 +/- 3.3 GtCO2); Executive Summary 11.0 GtC (40.2 GtCO2). Each GtCO2 uncertainty is the correct conversion of its own GtC uncertainty (0.8*3.664 = 2.93 -> 2.9; 0.9*3.664 = 3.30 -> 3.3), so the conversion is not the issue; the two GtC uncertainties themselves differ. Quadrature of the stated component uncertainties gives sqrt(0.5^2 + 0.7^2) = 0.860 GtC per year, rounding to 0.9 (using the paper's 5% fossil uncertainty, sqrt(0.495^2 + 0.7^2) = 0.857, also 0.9), supporting the Table 6 value. For the level, the Executive Summary value 11.0 equals the sum of the rounded components 9.9 + 1.1, while on a dual GtC/GtCO2 rounding basis the Abstract/Table value implies an unrounded total of about 10.90-10.93 GtC per year and the Executive Summary value implies about 10.96-10.99 GtC per year; the intervals do not overlap.",
        "verification_script": SCRIPT_B,
        "verification_stdout": run(SCRIPT_B),
        "related_flag_ids": [],
    },
    {
        "violation_type": "other",
        "severity": "low",
        "title": "Two incompatible descriptions of the EU natural-gas projection method for 2022",
        "headline": "The European natural-gas projection for 2022 is described in two incompatible ways, so readers cannot tell which method produced the number.",
        "impact_tier": "minor",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "summary": "For the European Union's 2022 fossil emissions projection, the main Methods section says that, because of the very high uncertainty in European energy markets in 2022, the authors forego their usual history-based projection techniques and instead use the year-to-date growth rate as the full-year growth rate for both coal and natural gas. The appendix method description for the same EU 2022 projection instead says that for natural gas the strong seasonal signal allows the use of a bias-adjusted Holt-Winters exponential smoothing method, which is a history-based seasonal forecasting technique. Both statements cannot describe the method actually used for EU natural gas in 2022. The printed EU 2022 result (gas down 10.0%, total down 0.8%) therefore cannot be reproduced or checked from the paper's own method description, although the EU is only about 8% of global fossil emissions, so this does not by itself overturn the global 2022 growth estimate.",
        "anchors": [
            {"exact_quote": "Given the very high uncertainty in European energy markets in 2022, we forego our usual history-based projection", "location": "Methods Section 2.1.2, The 2022 projection (European Union)", "source_kind": "text"},
            {"exact_quote": "techniques and instead use the year-to-date growth rate as", "location": "Methods Section 2.1.2, The 2022 projection (European Union)", "source_kind": "text"},
            {"exact_quote": "the full-year growth rate for both coal and natural gas. EU", "location": "Methods Section 2.1.2, The 2022 projection (European Union coal and natural gas)", "source_kind": "text"},
            {"exact_quote": "For natural gas, the strong seasonal signal allows the", "location": "Appendix C1.5, EU (natural-gas method)", "source_kind": "appendix"},
            {"exact_quote": "use of the bias-adjusted Holt–Winters exponential smoothing method (Chatfield, 1978).", "location": "Appendix C1.5, EU (natural-gas method)", "source_kind": "appendix"},
        ],
        "math_or_logic_trace": "Logic check, no fitted numbers are needed: (1) Methods Section 2.1.2 states the authors forego usual history-based projection techniques for the EU in 2022 and use the year-to-date growth rate as the full-year growth rate for natural gas. (2) Appendix C1.5 states that for EU natural gas they use bias-adjusted Holt-Winters exponential smoothing, a history-based seasonal forecasting method fitted to past seasonal behaviour. Statement (1) says that class of method was not used and gives a different rule (year-to-date growth carried to the full year); statement (2) says such a method was used for exactly the same fuel and year. The two rules will generally give different full-year gas growth rates because the year-to-date rule ignores the remaining months' seasonal pattern while Holt-Winters extrapolates it. Hence the printed EU gas change of -10.0% for 2022 is not reproducible from the paper as written. (The coal descriptions can be read consistently as extending data to August and then carrying the year-to-date rate forward, so this ticket is limited to natural gas.)",
        "verification_script": SCRIPT_C,
        "verification_stdout": run(SCRIPT_C),
        "related_flag_ids": [],
    },
]

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Recomputed every Table 6 row: fossil plus land-use components reproduce each printed total within 0.1 GtC per year (the 2021 components sum to 11.0 against a printed total of 10.9, consistent with the table note that values are rounded to the nearest 0.1), and the budget imbalance recomputed as total minus (atmospheric growth + ocean sink + land sink) matches the printed imbalance within 0.1 GtC per year for all periods from the 1960s to the 2022 projection, consistent with rounding; no Table 6 imbalance flaw was opened.",
        "Recomputed Table 6 total uncertainties by quadrature from the fossil and land-use component uncertainties for every period: all match the printed total uncertainty after rounding except the borderline 2012-2021 decade, where using the exact 5% fossil uncertainty (0.48 rather than the rounded 0.5) for the decadal mean reproduces the printed value, so only the direct Abstract-versus-Table 6 contradiction for 2021 was opened (Ticket 2).",
        "Checked cement carbonation treatment throughout: excluding-minus-including differences in the Table 6 footnote are about 0.2 GtC per year in recent years (2021: 10.1 versus 9.9; 2022: 10.2 versus 10.0), matching the text statement that the sink is currently about 0.2 GtC per year and the stated rise from 0.02 GtC per year in the 1960s to 0.2 GtC per year during 2012-2021; the level/basis mixing for regional 2022 levels is Ticket 1.",
        "Aggregated the 2022 projection both ways: regional growth rates weighted by the quoted 2021 regional shares give +0.98% and fuel growth rates weighted by the quoted 2021 fuel shares give about +0.99%, both consistent with the stated global +1.0% (0.1% to 1.9%); the fuel and regional growth rates therefore pass, while the printed regional levels do not sum to the printed global level (Ticket 1).",
        "Recomputed Table 7 projection errors for 2021: world -0.3, China +0.8, USA +0.6, EU -0.5, India +0.1 and rest of world -1.3 percentage points (projected minus actual), confirming the text statement that the rest-of-world projection was least accurate and off by -1.3%; the USA and rest-of-world actual values fall outside the printed projected ranges, but the paper does not claim that all actual values fall inside those ranges, so no flaw was opened on that basis. The 2022 projected changes and ranges in Table 7 match the Results text for the world and every region.",
        "Checked the 2021 rebound arithmetic including the leap-year adjustment described in the appendix: the raw increase of 0.46 GtC on an implied 2020 level of about 9.44 GtC is about +4.9%, and the stated leap-year adjustment (about +0.3 percentage points when the first year is a leap year) brings it to the printed +5.1%, so the increase, the 5.1% growth rate and the 9.9 GtC level are mutually consistent once the adjustment is applied; no flaw was opened.",
        "Checked share statements for rounding feasibility and opened none: 2021 fuel shares (41+32+22+5+1 = 101%) and regional shares (31+14+8+7+41 = 101%, with the four named regions stated as 59% and the rest as 41%) are both attainable from unrounded shares that round to the printed integers and sum to 100%; cumulative fuel shares for 1850-2021 sum to exactly 100% (46+35+15+3+1); and the cumulative country shares (US 115 GtC stated as 24%, EU 80 GtC as 17%, China 70 GtC as 14% of 465 GtC) are attainable within the nearest-5-GtC rounding stated for the cumulative table.",
        "Recomputed Table 8 cumulative arithmetic: fossil plus land-use components reproduce each printed total within 5 GtC and the printed imbalance differs from the value recomputed from the rounded components by at most 5 GtC in every period, all consistent with the stated rounding to the nearest 5 GtC; cross-period differences between 1850-2021 and 1850-2022 (fossil +10, land-use 0, total +10, atmospheric +5, ocean +5, land 0 GtC) are consistent with the 2022 fluxes (10.0, 1.1, 11.1, 5.3, 2.9 and 3.4 GtC per year) after nearest-5 rounding; fossil uncertainties equal 5% of the cumulative fossil totals (470*0.05 = 23.5, printed +/-25 after rounding). No Table 8 flaw within this scope was opened.",
        "Checked GtC-to-GtCO2 conversions (factor 3.664) and ppm conversions (factor 2.124) for the fossil and total-emission statements in scope: 2021 fossil 9.9 GtC = 36.3 GtCO2, 2022 fossil 10.0 GtC = 36.6 GtCO2, the 2021 increase 0.46 GtC = 1.7 GtCO2, and atmospheric growth 2.46 ppm = 5.2 GtC all match within one-decimal rounding when unrounded inputs are allowed; the remaining carbon budgets pass on the same basis (105 GtC at the 2022 total rate of 11.1 GtC per year is 9.5 years, printed as 9; 200/11.1 = 18.0 years, printed as 18; 335/11.1 = 30.2 years, printed as 30; and the GtCO2 budgets are the same quantities rounded to the nearest 10 GtCO2), so no conversion flaw was opened there.",
        "Triaged the deterministic forensics flags (none reported for this paper) and read Methods Section 2.1, Appendix C1 and Results Sections 3.1 and 3.3 in full: apart from the three tickets proposed, apparent wording slips that do not change any number (for example the Executive Summary sentence describing coal, oil and gas as above their 2021 levels while listing gas at -0.2%, and the appendix remark pairing a fixed 5% fossil uncertainty with a growing percentage uncertainty) were noted but not opened, because no alternative value is given in the paper that would falsify the printed results.",
    ],
}

out = "/tmp/apr-swarm-work/paper_b57311435354/data/papers/10_5194_essd_14_4811_2022_e7e93c4c5a/analysis/pkt_0b0c577a1c83_submission.json"
with open(out, "w", encoding="utf-8") as f:
    json.dump(submission, f, ensure_ascii=False, indent=2)
print("wrote", out)
for t in tickets:
    print(t["title"])
    print(t["verification_stdout"])
