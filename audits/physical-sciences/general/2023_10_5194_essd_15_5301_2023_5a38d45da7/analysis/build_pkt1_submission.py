import json, subprocess, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
def script_and_stdout(name):
    p = root / "analysis" / name
    code = p.read_text(encoding="utf-8")
    out = subprocess.run(["python3", str(p)], capture_output=True, text=True, check=True).stdout
    return code, out

def ticket(script_name, **kw):
    code, out = script_and_stdout(script_name)
    kw["verification_script"] = code
    kw["verification_stdout"] = out
    return kw

tickets = []

tickets.append(ticket("check_mass_percent.py",
    violation_type="math_derivation_error",
    severity="low",
    title="Atmospheric carbon mass increase is 50%, not 48%",
    headline="The stated rise in atmospheric carbon mass is understated by about two percentage points.",
    impact_tier="minor",
    claim_ids=["C1"],
    direction="neutral",
    summary="Section 3.5.1 says the mass of carbon in the atmosphere increased by 48% from 590 Gt C in 1750 to 886 Gt C in 2022. Those two masses imply a 50.2% increase, and the concentrations quoted in the same paragraph, about 278 ppm in 1750 and 417.07 ppm in 2022, imply a 50.0% increase. The masses themselves are consistent with the conversion in Table 1, so this is a wrong percentage in the text rather than a wrong budget value. It does not change the 2022 atmospheric growth rate or the budget partitioning.",
    anchors=[
        {"exact_quote": "atmosphere increased by 48 % from 590 Gt C in 1750 to", "location": "Section 3.5.1, Historical period 1850-2022", "source_kind": "text"},
        {"exact_quote": "886 Gt C in 2022.", "location": "Section 3.5.1, Historical period 1850-2022", "source_kind": "text"},
        {"exact_quote": "417.07 ± 0.1 ppm in", "location": "Section 3.5.1, Historical period 1850-2022", "source_kind": "text"},
    ],
    math_or_logic_trace="Percentage increase from the stated masses: (886-590)/590*100 = 50.17%. Percentage increase from the stated concentrations: (417.07-278)/278*100 = 50.03%. Both round to 50%, not the stated 48%. Rounding of 590 and 886 to the nearest whole Gt C cannot move the result to 48%.",
))

tickets.append(ticket("check_total_uncertainty.py",
    violation_type="math_derivation_error",
    severity="low",
    title="2022 total-emissions uncertainty differs between the abstract and Table 7",
    headline="The abstract understates the uncertainty on 2022 total emissions.",
    impact_tier="minor",
    claim_ids=["C1"],
    direction="weakens",
    summary="The abstract gives total 2022 anthropogenic emissions as 11.1 ± 0.8 Gt C per year and, in the same parenthesis, 40.7 ± 3.2 Gt CO2 per year. Table 7 gives the same total as 11.1 ± 0.9 Gt C per year. Combining the fossil uncertainty of ±0.5 and land-use uncertainty of ±0.7 in quadrature gives 0.86, which rounds to 0.9, and 3.2 Gt CO2 divided by the Table 1 factor 3.664 also gives 0.87 Gt C. The abstract value of 0.8 is therefore the inconsistent one. The central estimate of 11.1 is unaffected.",
    anchors=[
        {"exact_quote": "for a total anthropogenic CO2 emission (including the cement carbonation sink) of 11.1 ± 0.8 Gt C yr−1", "location": "Abstract", "source_kind": "text"},
        {"exact_quote": "(40.7±3.2 Gt CO2 yr−1)", "location": "Abstract", "source_kind": "text"},
        {"exact_quote": "11.1 ± 0.9", "location": "Table 7, Total emissions row, 2022 column", "source_kind": "table"},
    ],
    math_or_logic_trace="Quadrature: sqrt(0.5^2 + 0.7^2) = 0.8602, rounding to 0.9 Gt C. Conversion: 0.8 * 3.664 = 2.931 Gt CO2, not the stated 3.2; conversely 3.2 / 3.664 = 0.8734 Gt C, rounding to 0.9 Gt C, matching Table 7.",
))

tickets.append(ticket("check_cement_excluding.py",
    violation_type="table_arithmetic_error",
    severity="low",
    title="2022 fossil emissions excluding cement carbonation: 10.2 in the abstract but 10.1 in Table 7",
    headline="The abstract and Table 7 give different fossil-emission totals before the cement correction.",
    impact_tier="minor",
    claim_ids=["C1"],
    direction="neutral",
    summary="For 2022 the abstract says fossil emissions were 10.2 Gt C per year when the cement carbonation sink is not included. Table 7, in its footnote, gives 10.1 Gt C per year for the same quantity in 2022, and 10.2 is the Table 7 footnote value for 2023. This also follows from the values in Section 3.1.3: 9.9 including the 0.2 cement sink means 10.1 excluding it. The fossil value including the sink, 9.9, which enters the budget imbalance, is the same everywhere, so no headline result changes.",
    anchors=[
        {"exact_quote": "10.2 ± 0.5 Gt C yr−1 when the cement carbonation sink is not included", "location": "Abstract", "source_kind": "text"},
        {"exact_quote": "10.1 ± 0.5 Gt C yr−1 for 2022", "location": "Table 7 footnote", "source_kind": "footnote"},
        {"exact_quote": "reach 9.9±0.5 Gt C (including the 0.2 Gt C cement carbonation sink) in 2022", "location": "Section 3.1.3, Final year 2022", "source_kind": "text"},
    ],
    math_or_logic_trace="Excluding the sink means adding it back: 9.9 + 0.2 = 10.1 Gt C per year. That matches the Table 7 footnote for 2022 and differs from the abstract figure of 10.2 by 0.1 Gt C per year at the one-decimal precision used for both statements.",
))

tickets.append(ticket("check_ocean_exec.py",
    violation_type="table_arithmetic_error",
    severity="low",
    title="2013-2022 ocean sink is 2.9 in the executive summary but 2.8 in Table 7",
    headline="The executive summary lists a different ten-year ocean uptake than Table 7.",
    impact_tier="minor",
    claim_ids=["C2"],
    direction="neutral",
    summary="The executive summary says the ocean sink was 2.9 Gt C per year during 2013-2022. Table 7 and Section 3.6.2 give 2.8 Gt C per year for that decade, the value used in the budget. With 2.8 the components give the Table 7 imbalance of -0.4 Gt C per year. With 2.9 the imbalance would be -0.5 and the ocean share would be 26.6% rather than the stated 26%. The value 2.9 matches the separate 2023 projection in Table 7, so the decade value in the summary appears to be the inconsistent one. The main partitioning conclusion is unchanged.",
    anchors=[
        {"exact_quote": "was 2.9±0.4 Gt C yr−1 during the decade 2013–2022 (26 % of total", "location": "Executive summary", "source_kind": "text"},
        {"exact_quote": "2.8±0.4 Gt C yr−1 during 2013–2022 (Table 7),", "location": "Section 3.6.2, Recent period 1960-2022", "source_kind": "text"},
    ],
    math_or_logic_trace="Budget identity for 2013-2022: 9.6 + 1.3 - (5.2 + 2.8 + 3.3) = -0.4 with the Table 7 ocean sink, matching Table 7. Substituting 2.9 gives 9.6 + 1.3 - (5.2 + 2.9 + 3.3) = -0.5. Shares of the 10.9 total are 2.8/10.9 = 25.7% and 2.9/10.9 = 26.6%.",
))

tickets.append(ticket("check_bim_sign.py",
    violation_type="math_derivation_error",
    severity="low",
    title="1960-2022 budget imbalance average should be -0.05, not 0.05 Gt C per year",
    headline="The long-term budget imbalance average has the wrong sign.",
    impact_tier="minor",
    claim_ids=["C3"],
    direction="neutral",
    summary="Section 3.9.2 states that the budget imbalance from 1960 to 2022 is -3.0 Gt C over the period, i.e. an average of 0.05 Gt C per year. Dividing -3.0 by the 63 years from 1960 to 2022 inclusive gives -0.0476, which rounds to -0.05, not +0.05. The sign is missing in the stated average. Because the point of the sentence is that the long-term imbalance is near zero, and the magnitude is correct, the conclusion is unaffected.",
    anchors=[
        {"exact_quote": "The budget imbalance from 1960 to 2022 is very small", "location": "Section 3.9.2, Trend and variability in the carbon budget imbalance", "source_kind": "text"},
        {"exact_quote": "(−3.0 Gt C over the period, i.e. average of 0.05 Gt C yr−1)", "location": "Section 3.9.2, Trend and variability in the carbon budget imbalance", "source_kind": "text"},
    ],
    math_or_logic_trace="Years inclusive: 2022 - 1960 + 1 = 63. Average: -3.0 / 63 = -0.0476 Gt C per year, rounding to -0.05 Gt C per year. The paper states +0.05 with no minus sign.",
))

tickets.append(ticket("check_rcb_conversion.py",
    violation_type="math_derivation_error",
    severity="medium",
    title="175 Gt C remaining budget should be 641 Gt CO2 at the paper's conversion factor, not 625",
    headline="The 1.7-degree remaining budget is inconsistent between its carbon and carbon-dioxide figures.",
    impact_tier="minor",
    claim_ids=["C5"],
    direction="weakens",
    summary="Section 4 gives the average remaining carbon budget for 1.7 degrees C as 175 Gt C (625 Gt CO2). The paper's own conversion factor is 3.664, and 175 multiplied by 3.664 is 641.2 Gt CO2, not 625. Conversely, 625 Gt CO2 divided by 3.664 is 170.6 Gt C. The two figures appear to have been averaged separately from rounded source values: (190+155)/2 = 172.5 Gt C, rounded to 175, while (690+560)/2 = 625 Gt CO2. The years statement follows the smaller figure, since 170.6/11.1 = 15.4 years, whereas 175/11.1 = 15.8 years, not the stated about 15 years. The discrepancy is about 4 Gt C, small compared with the large remaining-budget uncertainties the paper emphasizes, so the qualitative conclusion stands, but the paired headline numbers cannot both be correct at the stated precision.",
    anchors=[
        {"exact_quote": "of 75, 175, and 315 Gt C (275, 625, 1150 Gt CO2), respectively, starting from January 2024.", "location": "Section 4, Tracking progress towards mitigation targets", "source_kind": "text"},
        {"exact_quote": "3.664 multiplied by the value in units of gigatonnes of carbon (Gt C).", "location": "Section 2, multiplier for Gt CO2; also Table 1", "source_kind": "text"},
        {"exact_quote": "correspond to about 7, 15, and 28 years,", "location": "Section 4, Tracking progress towards mitigation targets", "source_kind": "text"},
        {"exact_quote": "is estimated to amount to 95, 190, and 325 Gt C (340, 690,", "location": "Section 4, Tracking progress towards mitigation targets, IPCC AR6 update", "source_kind": "text"},
        {"exact_quote": "and 305 Gt C (210, 560, 1110 Gt CO2), significantly smaller", "location": "Section 4, Tracking progress towards mitigation targets, Forster et al. update", "source_kind": "text"},
    ],
    math_or_logic_trace="175 * 3.664 = 641.2 Gt CO2, which is 16.2 Gt CO2 above the stated 625. And 625 / 3.664 = 170.6 Gt C. Years at 2023 emissions of 11.1 Gt C per year: 175/11.1 = 15.77 years for the Gt C figure, but 170.6/11.1 = 15.37 years for the figure implied by 625 Gt CO2, matching the stated about 15 years. Source averages: (190+155)/2 = 172.5 Gt C and (690+560)/2 = 625 Gt CO2, showing the two units were averaged separately from rounded inputs.",
))

submission = {
    "new_tickets": tickets,
    "checks_performed": [
        "Recomputed every budget-imbalance entry in Table 7 from its five components for the 1960s, 1970s, 1980s, 1990s, 2000s, 2013-2022, 2022 and 2023; all match Table 7 within the paper's stated rounding to 0.1 Gt C per year, under which columns need not add exactly.",
        "Recomputed every cumulative row in Table 8 (1750-2022, 1850-2014, 1850-2022, 1960-2022 and 1850-2023): emission totals and imbalances match within the stated rounding to the nearest 5 Gt C; checked that the 1850-2022 imbalance computed from rounded components is 10 Gt C versus the tabulated 15 Gt C, which is within that rounding disclaimer and was not opened as a flaw.",
        "Checked Table 1 conversions (1 ppm = 2.124 Gt C and Gt CO2 = 3.664 x Gt C, i.e. 44.01/12.011) and applied them to atmospheric growth in ppm, fossil and land-use emissions in Gt CO2, and remaining budgets in Gt CO2.",
        "Checked uncertainty propagation by quadrature for total emissions, the combined sinks and the 2022 budget imbalance (sqrt of squared component uncertainties), and checked cumulative uncertainties in Table 8 against the notes in the paper (5% for fossil, 20% for ocean).",
        "Checked all percentage shares quoted for 2013-2022, 1960-2022 and cumulative 1850-2022 partitioning against the rounded Table 7 and Table 8 values; deviations attributable to rounding of unrounded inputs were not opened as flaws.",
        "Checked fossil-emission growth and regional and fuel shares for 2022 and the 2023 projection by share-weighted averaging; these agree with the stated global growth rates within rounding.",
        "Checked the remaining-budget averages (IPCC AR6 update and Forster et al. update) and the years-of-emissions statements in Section 4, and checked the linear net-zero-by-2050 and net-zero-by-2040 cumulative-emission figures (150 and 95 Gt C) against a continuous linear decline from 11.1 Gt C per year; the latter agree.",
        "Checked the airborne fraction (atmospheric growth divided by total emissions) over 1960-2022 from Table 8 (215/485) and the ocean share, both consistent with the stated about 44% and about 25%.",
        "Triaged the deterministic forensics report, which contained no flags, by independent recomputation rather than relying on it.",
    ],
}

out = root / "analysis" / "pkt_1d8d69979f1a_submission.json"
out.write_text(json.dumps(submission, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"wrote {out} with {len(tickets)} tickets")
