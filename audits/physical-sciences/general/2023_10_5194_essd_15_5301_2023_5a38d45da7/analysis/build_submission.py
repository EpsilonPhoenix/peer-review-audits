import json, subprocess, pathlib, sys
root = pathlib.Path("/tmp/apr-swarm-work/paper_100cc9670ec2/data/papers/10_5194_essd_15_5301_2023_5a38d45da7")
def script_and_stdout(name):
    p = root / "analysis" / name
    code = p.read_text()
    out = subprocess.run([sys.executable, str(p)], capture_output=True, text=True, check=True).stdout
    return code, out

def anchor(quote, location, kind="text"):
    return {"exact_quote": quote, "location": location, "source_kind": kind, "file_path": "parsed/paper.md"}

trend_code, trend_out = script_and_stdout("verify_trend.py")
trop_code, trop_out = script_and_stdout("verify_tropical.py")
o2_code, o2_out = script_and_stdout("verify_o2.py")
exec_code, exec_out = script_and_stdout("verify_exec.py")

tickets = [
  {
    "violation_type": "non_significant_spin",
    "severity": "medium",
    "title": "Factor of 2.5 since 2010 is not supported within the quoted uncertainties",
    "headline": "The claimed 2.5-fold faster growth of the ocean sink since 2010 is well within its own uncertainty.",
    "impact_tier": "major",
    "claim_ids": ["C4"],
    "direction": "weakens",
    "summary": "Section 3.6.2 reports growth since 2010 of 0.16 ± 0.15 Gt C yr-1 per decade for the ocean biogeochemistry models and 0.42 ± 0.18 Gt C yr-1 per decade for the observation-based fCO2 products, and the executive summary describes this as growth larger by a factor of 2.5. Treating the printed ±1-sigma values as the uncertainties of the two trend estimates, as the paper does for its other budget quantities, the model trend is only about one uncertainty unit above zero, the difference between the trends is 0.26 ± 0.23 Gt C yr-1 per decade (about 1.1 standard errors, two-sided p about 0.27), and an approximate 95% interval for the ratio runs from about 0.35 to 19.8. The since-2002 difference is also only borderline (p about 0.07). The point estimates and the growing mean offset point in the direction of divergence, but a precise 2.5-fold factor since 2010 overstates what the quoted numbers establish; the best-estimate ocean sink itself, which averages the two approaches, is not affected.",
    "anchors": [
      anchor("CO2 sink in the past decade being larger by a factor of 2.5 compared", "Executive summary"),
      anchor("### 0.36 Gt C yr−1 per decade) and by a factor of 2.5 since 2010", "Section 3.6.2"),
      anchor("(GOBMs: 0.16±0.15 Gt C yr−1 per decade; f CO2 products:", "Section 3.6.2"),
      anchor("0.42 ± 0.18 Gt C yr−1 per decade; SOCEAN: 0.29 Gt C yr−1", "Section 3.6.2"),
      anchor("of 2 since 2002 (GOBMs: 0.24 ± 0.07 Gt C yr−1 per decade,", "Section 3.6.2"),
      anchor("f CO2 products: 0.48 ± 0.11 Gt C yr−1 per decade; SOCEAN:", "Section 3.6.2"),
    ],
    "math_or_logic_trace": "Since 2010: ratio of point estimates = 0.42/0.16 = 2.62 (described as 2.5, consistent with rounding of unrounded inputs). Difference = 0.42-0.16 = 0.26 Gt C yr-1 per decade. Combining the quoted 1-sigma uncertainties in quadrature, SE(difference) = sqrt(0.15^2+0.18^2) = 0.234, so z = 0.26/0.234 = 1.11 and two-sided p = 0.267; 95% CI for the difference = 0.26 ± 1.96*0.234 = [-0.20, 0.72], which includes zero. The GOBM trend itself is 0.16/0.15 = 1.07 uncertainty units from zero. A delta-method interval for the ratio, with SE(log ratio) = sqrt((0.15/0.16)^2+(0.18/0.42)^2) = 1.03, gives exp(log(2.62) ± 1.96*1.03) = [0.35, 19.8], which includes 1. Since 2002: difference = 0.24, SE = sqrt(0.07^2+0.11^2) = 0.130, z = 1.84, p = 0.066. The average of the two since-2010 trends, (0.16+0.42)/2 = 0.29, and of the since-2002 trends, (0.24+0.48)/2 = 0.36, matches the quoted best-estimate trends, so the averaging arithmetic is correct; only the precision attached to the ratio is unsupported.",
    "verification_script": trend_code,
    "verification_stdout": trend_out.strip(),
    "related_flag_ids": [],
  },
  {
    "violation_type": "impossible_statistic",
    "severity": "low",
    "title": "Tropical inversion ocean flux lies outside its own reported range and regional values do not sum to the global total",
    "headline": "A tropical ocean flux is printed outside its own range, so the regional pieces do not add up to the global total.",
    "impact_tier": "minor",
    "claim_ids": ["C4"],
    "direction": "weakens",
    "summary": "Section 3.8.2 quotes the tropical (30S-30N) atmospheric-inversion ocean flux for 2013-2022 as -0.3 with a range of -0.1 to 0.8 Gt C yr-1. A central estimate cannot lie below the lower end of its own ensemble range. In the same section the northern and southern inversion ocean fluxes are given as +1.2 and +1.5 Gt C yr-1; with -0.3 for the tropics they sum to 2.4 Gt C yr-1, not the global inversion ocean sink of 3.0 Gt C yr-1 quoted in Table 6 and Section 3.8.1, a mismatch of 0.6 Gt C yr-1 even though the Figure 13 caption states that the sum of the regions differs from the global estimate by less than 0.05 Gt C yr-1. A tropical value of +0.3 would lie inside the quoted range and would make the three regions sum exactly to 3.0, which suggests a sign error. Either way the tropics remain near neutral, so the overall budget conclusion is unchanged.",
    "anchors": [
      anchor("[0.2, 0.3] Gt C yr−1), and inversion systems (−0.3 [−0.1,", "Section 3.8.2, Tropics"),
      anchor("0.8] Gt C yr−1) all indicate an approximately neutral tropical", "Section 3.8.2, Tropics"),
      anchor("inversion systems (1.2 [0.7, 1.4] Gt C yr−1) produce consistent estimates of the ocean sink. Thus, the difference mainly", "Section 3.8.2, North"),
      anchor("flux in the f CO2 products (1.6 [1.3, 1.7 Gt C] yr−1) and inversion estimates (1.5 [1.3, 1.9] Gt C yr−1) is slightly higher", "Section 3.8.2, South"),
      anchor("symbols). Atmospheric inversions (3.0 [2.4, 4.1] Gt C yr−1)", "Section 3.8.1, Net atmosphere-to-ocean fluxes"),
      anchor("global estimate (< 0.05 Gt C yr−1).", "Figure 13 caption"),
    ],
    "math_or_logic_trace": "Central value -0.3 compared with its quoted range [-0.1, 0.8]: -0.3 < -0.1, so the central value is 0.2 Gt C yr-1 below the lower bound of its own min-max range, which is impossible for a mean, median or any ensemble member. Regional sum with the printed sign: 1.2 (north) + (-0.3) (tropics) + 1.5 (south) = 2.4 Gt C yr-1. Quoted global inversion ocean sink: 3.0 Gt C yr-1. Mismatch = |3.0 - 2.4| = 0.6 Gt C yr-1, twelve times the <0.05 Gt C yr-1 regional-sum tolerance stated in the Figure 13 caption, and far larger than can be explained by rounding three values quoted to 0.1 (maximum rounding slack about 0.15). With +0.3 instead of -0.3: 1.2+0.3+1.5 = 3.0 exactly, and +0.3 lies inside [-0.1, 0.8]. The GOBM (1.2-0.03+1.4=2.57, global 2.6) and fCO2-product (1.3+0.2+1.6=3.1, global 3.1) regional sums in the same section check out, isolating the error to the printed tropical inversion sign/value.",
    "verification_script": trop_code,
    "verification_stdout": trop_out.strip(),
    "related_flag_ids": [],
  },
  {
    "violation_type": "other",
    "severity": "low",
    "title": "Atmospheric-oxygen ocean sink is 3.5 in Section 3.8.1 but 3.3 in Table 6",
    "headline": "The text and Table 6 give different values for the same oxygen-based ocean sink.",
    "impact_tier": "minor",
    "claim_ids": ["C4"],
    "direction": "weakens",
    "summary": "Section 3.8.1 states that the independent atmospheric-oxygen constraint suggests a larger 2013-2022 ocean sink of 3.5 ± 0.6 Gt C yr-1, while Table 6 lists the atmospheric-oxygen ocean sink for 2013-2022 as 3.3 ± 0.5 Gt C yr-1. The two central values differ by 0.2 Gt C yr-1 and their rounding intervals ([3.25, 3.35) and [3.45, 3.55)) do not overlap, so they cannot both be roundings of the same number. The Table 6 value is the one consistent with the rest of Section 3.8.1: the oxygen net land flux of 1.2 plus an ocean sink of 3.3 gives the stated total oxygen-constrained net flux of 4.5 Gt C yr-1, whereas 3.5 would give 4.7. The qualitative point that oxygen supports a sink larger than the ocean-model mean is unchanged, so the impact is minor.",
    "anchors": [
      anchor("(3.5 ± 0.6 Gt C yr−1), more consistent with the f CO2 products and atmospheric inversions. We caution that the riverine", "Section 3.8.1, Net atmosphere-to-ocean fluxes", "text"),
      anchor("3.3 ± 0.5", "Table 6, Atmospheric O2 row, 2013-2022 column", "table"),
      anchor("The independent constraint on the net atmosphere-tosurface flux based on atmospheric O2 is 4.5 ± 1.0 Gt C yr−1", "Section 3.8.1"),
    ],
    "math_or_logic_trace": "Table 6 value 3.3 vs text value 3.5: difference = 0.2 Gt C yr-1. A quantity quoted as 3.3 to one decimal lies in [3.25, 3.35) and a quantity quoted as 3.5 lies in [3.45, 3.55); these intervals are disjoint (gap 0.10), so rounding cannot reconcile them, and the uncertainties also differ (0.5 vs 0.6). Cross-check with the stated total: oxygen net land flux 1.2 Gt C yr-1 (Table 5 and Section 3.8.1) + Table 6 ocean 3.3 = 4.5 Gt C yr-1, matching the Section 3.8.1 total of 4.5 ± 1.0; with the text ocean value 3.5 the total would be 4.7, contradicting the same section.",
    "verification_script": o2_code,
    "verification_stdout": o2_out.strip(),
    "related_flag_ids": [],
  },
  {
    "violation_type": "table_arithmetic_error",
    "severity": "low",
    "title": "Executive summary ocean sink for 2013-2022 (2.9) contradicts Tables 6 and 7 (2.8)",
    "headline": "The executive summary quotes a decade ocean sink 0.1 higher than the tables, and only the table value matches its own percentage and budget balance.",
    "impact_tier": "minor",
    "claim_ids": ["C2", "C4"],
    "direction": "weakens",
    "summary": "The executive summary states that the ocean sink was 2.9 ± 0.4 Gt C yr-1 during 2013-2022, representing 26% of total CO2 emissions. Table 7, the GCB2023 row of Table 6 and Section 3.6.2 all give 2.8 ± 0.4 Gt C yr-1 for 2013-2022. With total emissions of 10.9 Gt C yr-1, 2.8 gives 25.7%, which rounds to the stated 26%, whereas 2.9 gives 26.6%, which would round to 27%. The Table 7 budget imbalance of -0.4 Gt C yr-1 also follows from 2.8 (9.6+1.3-(5.2+2.8+3.3) = -0.4), not from 2.9 (-0.5). The 0.1 Gt C yr-1 discrepancy is small relative to the ±0.4 uncertainty and does not change any conclusion, but the summary value is inconsistent with the paper's own tables.",
    "anchors": [
      anchor("was 2.9±0.4 Gt C yr−1 during the decade 2013–2022 (26 % of total", "Executive summary"),
      anchor("the 1960s to 2.8±0.4 Gt C yr−1 during 2013–2022 (Table 7),", "Section 3.6.2"),
      anchor("2.8 ± 0.4", "Table 6, GCB2023 row, 2013-2022 column", "table"),
    ],
    "math_or_logic_trace": "Ocean share with the executive-summary value: 2.9/10.9 = 26.6%, which rounds to 27%, not the 26% printed beside it. Ocean share with the Table 7 value: 2.8/10.9 = 25.7%, which rounds to 26%, matching. Budget imbalance: 9.6+1.3-(5.2+2.8+3.3) = -0.4 Gt C yr-1, matching Table 7; replacing 2.8 with 2.9 gives -0.5. Hence both the percentage and the imbalance in the paper follow 2.8, and 2.9 in the executive summary is inconsistent with Tables 6 and 7 and with Section 3.6.2.",
    "verification_script": exec_code,
    "verification_stdout": exec_out.strip(),
    "related_flag_ids": [],
  },
]

checks = [
  "Recomputed Table 7 budget imbalance BIM = EFOS+ELUC-(GATM+SOCEAN+SLAND) for every column (1960s to 2023 projection): matches within the stated 0.1 rounding tolerance in all periods, and matches exactly for 2013-2022 (-0.4) and 2022 (-0.1) using the Table 7 ocean sink of 2.8.",
  "Recomputed the Table 6 GCB2023 best-estimate ocean sink as the average of the GOBM and fCO2-product ensemble means (Section 2.5.1 rule) for the 1990s, 2000s, 2013-2022 and 2022: agreement within 0.05 Gt C yr-1 in all cases (differences are explainable by rounding to 0.1), and verified the pre-1990 rule (GOBM mean plus half the 1990-2001 offset) reproduces the 1960s-1980s GCB2023 row within rounding.",
  "Checked the quoted mean offsets between GOBM and fCO2-product ensemble means (0.30 in the 1990s, 0.57 in 2013-2022, 0.61 in 2022) against Table 6: all lie inside the intervals implied by rounding the table entries to 0.1, so no inconsistency was opened for these.",
  "Checked the trend arithmetic in Section 3.6.2: since-2002 trends average to the quoted best-estimate trend ((0.24+0.48)/2 = 0.36) and since-2010 trends average to 0.29 ((0.16+0.42)/2 = 0.29); tested the statistical support for the resulting ratios using the quoted ±1-sigma uncertainties, which led to the non-significant-spin ticket.",
  "Recomputed Section 3.8.1 derived quantities from Table 7 (EFOS-GATM, SOCEAN+SLAND-ELUC, SLAND-ELUC, EFOS-GATM-SOCEAN) with quadrature uncertainties: values agree with the text within 0.1 Gt C yr-1, consistent with rounding of unrounded inputs, so no tickets were opened for these; the same reconciliation exposed the atmospheric-oxygen text/table mismatch (3.5 vs 3.3) that is ticketed.",
  "Summed the three latitudinal bands (north, tropics, south) in Section 3.8.2 for GOBM, fCO2-product, inversion and DGVM fluxes and compared with the global values in Tables 5 and 6: all match within rounding and the Figure 13 caption tolerance (<0.05) except the tropical inversion ocean value, which is ticketed.",
  "Summed the five RECCAP-2 ocean basins (Southern, Pacific, Atlantic, Indian, Arctic) in Section 3.8.2 for GOBMs, fCO2 products and inversions: fCO2 products sum exactly to the global 3.1, inversions to 2.9 vs global 3.0, and GOBMs to 2.4 vs global 2.6; the latter two gaps are within cumulative rounding slack for five values quoted to 0.1, so no ticket was opened for the basin sums.",
  "Scanned every central-value-plus-bracket-range statement of the form value [low, high] in the paper for a central value outside its own range: exactly one case occurs, the tropical inversion ocean flux ticketed above.",
  "Checked ocean-borne fractions and decade partitioning percentages in Sections 3.6.1-3.6.2 and 3.8 against Tables 6 and 7 (e.g. 2.8/10.9 = 25.7% -> 26% for 2013-2022; cumulative 180/695 = 25.9% -> 26% since 1850): all match within rounding except the executive-summary 2.9 value, which is ticketed.",
  "Checked the climate-effect percentages in Section 3.6.2 (ocean -0.16 Gt C yr-1 described as -6.7% of the sink; land -0.68 as 20% of SLAND): the land figure matches 0.68/3.3 = 20.6%, and the ocean figure is consistent with a per-model percentage average over the GOBM ensemble rather than a ratio of the printed global means, so no ticket was opened.",
  "Cross-checked the additional lines of evidence in Section 3.8.1 (atmospheric oxygen total 4.5 ± 1.0, ESM net flux 5.0 = ocean 2.6 + land 2.4) against Tables 5 and 6: all reconcile with the table values, confirming that the 3.5 oxygen ocean value in the text, rather than Table 6, is the outlier.",
]

sub = {"new_tickets": tickets, "clean_audit_summary": None, "checks_performed": checks}
out = root / "analysis" / "pkt_76100c4f7a3d_submission.json"
out.write_text(json.dumps(sub, ensure_ascii=False, indent=2))
print(f"wrote {out} with {len(tickets)} tickets")
for t in tickets:
    print(t["title"])
