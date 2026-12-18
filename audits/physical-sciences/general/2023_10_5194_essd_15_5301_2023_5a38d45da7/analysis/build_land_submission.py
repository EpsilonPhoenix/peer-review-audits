import json, subprocess, pathlib
root = pathlib.Path('/tmp/apr-swarm-work/paper_100cc9670ec2/data/papers/10_5194_essd_15_5301_2023_5a38d45da7')
def script_and_stdout(name):
    p = root/'analysis'/name
    txt = p.read_text()
    out = subprocess.run(['python3', str(p)], capture_output=True, text=True, check=True).stdout
    # verifier typically compares stripped stdout; store without trailing newline
    return txt, out.strip()
s1,o1 = script_and_stdout('verify_land_north_iav.py')
s2,o2 = script_and_stdout('verify_land_tropical_ocean.py')
s3,o3 = script_and_stdout('verify_land_o2_ocean.py')

tickets=[
{
 "violation_type":"impossible_statistic",
 "severity":"low",
 "title":"Northern land year-to-year variability is printed as a backwards range and the two ranges do not overlap",
 "headline":"The northern land year-to-year swing numbers are written backwards and are not actually similar.",
 "impact_tier":"minor",
 "claim_ids":["C2"],
 "direction":"weakens",
 "summary":"Section 3.8.2 says atmospheric inversions and the land models estimate similar year-to-year swings over northern land, averaging 1990-2022. In the same sentence the inversion swings are 0.28-0.35 billion tonnes of carbon per year, while the land-model swings are printed as 0.8-0.64. The second range is written from high to low, and even after sorting it (0.64-0.80) it does not overlap the inversion range at all: the closest ends are 0.35 and 0.64, a gap of 0.29. The midpoints are 0.315 and 0.72, a factor of about 2.3 apart. One of the printed ranges, or the word similar, must therefore be wrong. This concerns only the description of year-to-year variability in the northern extra-tropics; the average land sink in Table 7 is not affected.",
 "anchors":[
   {"exact_quote":"Inversions generally estimate similar interannual variations (IAVs)","location":"Section 3.8.2, North","source_kind":"text","file_path":"parsed/paper.md"},
   {"exact_quote":"over land to DGVMs (0.28–0.35 vs. 0.8–0.64 Gt C yr−1,","location":"Section 3.8.2, North","source_kind":"text","file_path":"parsed/paper.md"}
 ],
 "math_or_logic_trace":"Printed DGVM range 0.8-0.64 has its first endpoint larger than its second (0.8 > 0.64), unlike a low-high range. Sorted, the ranges are [0.28,0.35] and [0.64,0.80]. Overlap test: max(0.28,0.64)=0.64 > min(0.35,0.80)=0.35, so there is no overlap; gap = 0.64-0.35 = 0.29 Gt C yr-1. Midpoints: (0.28+0.35)/2=0.315 and (0.8+0.64)/2=0.72; ratio 0.72/0.315=2.29, contradicting similar in the same sentence.",
 "verification_script":s1,
 "verification_stdout":o1,
 "related_flag_ids":[]
},
{
 "violation_type":"impossible_statistic",
 "severity":"low",
 "title":"Tropical inversion ocean flux lies below its own printed range and the three latitude bands miss the global ocean total",
 "headline":"A tropical ocean flux outside its own range makes the regional pieces miss the global total.",
 "impact_tier":"minor",
 "claim_ids":["C2"],
 "direction":"weakens",
 "summary":"Section 3.8.2 quotes the tropical atmospheric-inversion ocean flux for 2013-2022 as -0.3, with its range given as -0.1 to 0.8 billion tonnes of carbon per year. A central estimate cannot sit 0.2 below the bottom of its own range. The northern piece in the same section is 1.2 and the southern piece is 1.5, so the three pieces add to 2.4, not to the global inversion ocean sink of 3.0 quoted in Section 3.8.1 - a shortfall of 0.6 that rounding to one decimal place cannot explain (at most 0.15). A tropical value of +0.3 would sit inside the printed range and make the pieces sum to exactly 3.0, suggesting a sign error. The tropics are near neutral either way, and the global budget tables are unchanged, so the impact is minor.",
 "anchors":[
   {"exact_quote":"[0.2, 0.3] Gt C yr−1), and inversion systems (−0.3 [−0.1,","location":"Section 3.8.2, Tropics","source_kind":"text","file_path":"parsed/paper.md"},
   {"exact_quote":"0.8] Gt C yr−1) all indicate an approximately neutral tropical","location":"Section 3.8.2, Tropics","source_kind":"text","file_path":"parsed/paper.md"},
   {"exact_quote":"inversion systems (1.2 [0.7, 1.4] Gt C yr−1) produce consistent estimates of the ocean sink. Thus, the difference mainly","location":"Section 3.8.2, North","source_kind":"text","file_path":"parsed/paper.md"},
   {"exact_quote":"flux in the f CO2 products (1.6 [1.3, 1.7 Gt C] yr−1) and inversion estimates (1.5 [1.3, 1.9] Gt C yr−1) is slightly higher","location":"Section 3.8.2, South","source_kind":"text","file_path":"parsed/paper.md"},
   {"exact_quote":"symbols). Atmospheric inversions (3.0 [2.4, 4.1] Gt C yr−1)","location":"Section 3.8.1, Net atmosphere-to-ocean fluxes","source_kind":"text","file_path":"parsed/paper.md"}
 ],
 "math_or_logic_trace":"Range check: -0.3 < -0.1, so the central value is 0.2 Gt C yr-1 below the lower bound of its own range. Regional sum: 1.2 + (-0.3) + 1.5 = 2.4 vs global 3.0; mismatch 0.6. One-decimal rounding can move each of the three regional values by at most 0.05, so the true sum lies within 0.15 of 2.4 (at most 2.55), still below the lowest value that rounds to 3.0 (2.95). With +0.3 instead: 1.2+0.3+1.5=3.0 exactly and +0.3 lies inside [-0.1,0.8]. By contrast the land-model, ocean-model and fCO2 regional pieces in the same section sum to their global values within rounding, isolating the problem to this printed tropical value.",
 "verification_script":s2,
 "verification_stdout":o2,
 "related_flag_ids":[]
},
{
 "violation_type":"table_arithmetic_error",
 "severity":"low",
 "title":"The oxygen-based ocean sink is 3.5 in the Section 3.8.1 text but 3.3 in Table 6, and only 3.3 fits the section's own total",
 "headline":"The text and Table 6 give different values for the same oxygen-based ocean uptake.",
 "impact_tier":"minor",
 "claim_ids":["C2"],
 "direction":"weakens",
 "summary":"For 2013-2022, Section 3.8.1 says the independent atmospheric-oxygen constraint suggests an ocean sink of 3.5 plus or minus 0.6 billion tonnes of carbon per year. Table 6 lists the same oxygen-based ocean sink as 3.3 plus or minus 0.5. The two central values differ by 0.2 and their one-decimal rounding intervals, 3.25-3.35 and 3.45-3.55, do not overlap, so rounding cannot reconcile them. The table value is the one that fits the rest of the section: the oxygen net land flux is 1.2 (Table 5 and Section 3.8.1), and 1.2 plus 3.3 equals the stated oxygen total of 4.5, whereas 1.2 plus 3.5 equals 4.7. The qualitative point - oxygen supports a larger ocean sink than the ocean models alone - is unchanged, so the impact is minor.",
 "anchors":[
   {"exact_quote":"(3.5 ± 0.6 Gt C yr−1), more consistent with the f CO2 products and atmospheric inversions. We caution that the riverine","location":"Section 3.8.1, Net atmosphere-to-ocean fluxes","source_kind":"text","file_path":"parsed/paper.md"},
   {"exact_quote":"| Atmospheric O2 | – | – | – | 2 ± 0.6 | 2.6 ± 0.5 | 3.3 ± 0.5 | – |","location":"Table 6, Atmospheric O2 row, 2013-2022 column","source_kind":"table","file_path":"parsed/paper.md"},
   {"exact_quote":"inverse models trading land for ocean fluxes in their solution. The independent constraint on the net atmosphere-tosurface flux based on atmospheric O2 is 4.5 ± 1.0 Gt C yr−1","location":"Section 3.8.1, Global sinks and spread of estimates","source_kind":"text","file_path":"parsed/paper.md"},
   {"exact_quote":"independent constraint based on atmospheric O2 is significantly lower, 1.2±0.8 Gt C yr−1, although its relatively high","location":"Section 3.8.1, Net atmosphere-to-land fluxes","source_kind":"text","file_path":"parsed/paper.md"}
 ],
 "math_or_logic_trace":"Difference: 3.5-3.3=0.2 Gt C yr-1. Rounding intervals [3.25,3.35) and [3.45,3.55) are disjoint (gap 0.10), and the uncertainties also differ (0.5 vs 0.6), so the two statements cannot be roundings of one number. Cross-check with the section total: oxygen land 1.2 + Table 6 ocean 3.3 = 4.5, exactly the stated oxygen total 4.5 +/- 1.0; oxygen land 1.2 + text ocean 3.5 = 4.7, contradicting that total. Hence the text value 3.5 is the outlier.",
 "verification_script":s3,
 "verification_stdout":o3,
 "related_flag_ids":[]
}
]

submission={
 "new_tickets":tickets,
 "clean_audit_summary":None,
 "checks_performed":[
  "Recomputed Table 7 budget imbalance (fossil plus land-use emissions minus atmospheric growth, ocean sink and land sink) for every column from the 1960s to the 2023 projection: exact for 2013-2022 (-0.4) and 2022 (-0.1), and within 0.1 in the remaining columns, which the table caption attributes to rounding to the nearest 0.1 - no ticket opened for those.",
  "Recomputed Table 5 land-use components (deforestation, forest regrowth, other transitions, peat, wood harvest) against net bookkeeping land-use emissions for all seven periods: differences of at most 0.2 (1960s) and at most 0.1 elsewhere, within the rounding tolerance implied by five components each rounded to 0.1 - no ticket opened.",
  "Recomputed Table 5 net land fluxes as land-model land sink minus bookkeeping emissions (the budget estimate) and minus land-model emissions: agreement within 0.1 in all periods, consistent with the stated rounding - no ticket opened. Also recomputed the residual land sink from fossil emissions plus land-use emissions minus atmospheric growth minus ocean sink and matched Table 5 within 0.1.",
  "Checked uncertainty propagation by quadrature: budget net land flux uncertainty sqrt(0.8^2+0.7^2)=1.06 vs 1.1 printed; fossil-minus-atmospheric 4.5 +/- 0.5 and the residual land constraint 1.6 +/- 0.6 in Section 3.8.1 both reproduce from Table 7 within rounding - no ticket opened. Noted the land-model net flux uncertainty (0.6) is smaller than quadrature of its parts, which is expected when both parts come from the same models, so no ticket opened.",
  "Checked all land percentages against Tables 7 and 8 (2013-2022 shares 88/12, 47/26/31; cumulative land sink 32% of 695; land-borne fraction about 30% in every decade; top three emitters 0.7 of 1.3; forest regrowth offsetting about two-thirds of deforestation; climate reducing the land sink by 0.68, about 20% of 3.3): each is reachable from the printed values within their one-decimal rounding intervals, so no ticket opened.",
  "Checked Section 3.2.2 inventory translation: managed-forest land sink 2.0 subtracted from land-use emissions 1.3 gives a sink near 0.8 as printed in the text and Table 9 (the 0.1 gap from the rounded inputs 1.3-2.0 is inside the rounding interval), close to the inventory sink of 0.7; and reforestation -0.5 plus wood-harvest net +0.2 plus managed-forest sink -2.0 equals the printed forest total -2.3 - no ticket opened.",
  "Cross-checked every land-sink and land-use-emission number quoted in Sections 3.2, 3.7 and 3.8.1 (including 2022 land sink 3.8 +/- 0.8, residual sink 3.7 +/- 1.0, 2023 land sink 2.9, cumulative land sink 225 +/- 55 and cumulative land-use emissions 220 +/- 65) against Tables 5, 7 and 8: all match - no ticket opened for the core budget claims C1-C3.",
  "Summed the three latitude bands in Section 3.8.2 for land fluxes (land models 1.0+0.6+0.05=1.65 vs global 1.7; inversions 1.6+0.03+0.02=1.65 vs 1.6) and for ocean fluxes (ocean models 2.57 vs 2.6; fCO2 products 3.1 vs 3.1), and checked northern and southern land-plus-ocean totals (1.2+1.0=2.2 and 1.2+1.6=2.8 in the north; about 1.5 in the south): all reconcile within rounding except the tropical inversion ocean value, which is ticketed.",
  "Scanned all of Sections 3.2, 3.7 and 3.8 for central values printed outside their own bracketed ranges and for ranges written high-to-low: exactly two cases occur, the tropical inversion ocean value and the northern land variability range, both ticketed.",
  "Reconciled the atmospheric-oxygen lines of evidence in Section 3.8.1 (land 1.2, total 4.5) against Table 5 land and Table 6 ocean values: land and total match the tables, isolating the text ocean value 3.5 as the outlier - ticketed. Also checked the Earth-system-model net surface flux (ocean 2.6 + land 2.4 = 5.0) and the budget net surface flux (2.8+3.3-1.3=4.8 vs 4.9 printed, within rounding) - no ticket opened.",
  "Checked the 2023 fire-emission percentages in Section 3.8.3 against their printed baselines using rounding intervals for the small baseline values (for example Canada 0.5-0.8 against a 0.1 baseline): the quoted percentages lie inside the intervals allowed by rounding, so no ticket opened."
 ]
}
out=root/'analysis/pkt_c9b25dec34fc_submission.json'
out.write_text(json.dumps(submission,indent=2,ensure_ascii=False))
print(out)
print(json.dumps(submission,indent=2,ensure_ascii=False)[:1000])
